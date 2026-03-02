from ultralytics import YOLO
import os
import tempfile
from datetime import datetime
import cv2
import numpy as np

MODEL_PATH = os.path.join("models", "fire_smoke", "best.pt")

# Confidence threshold - only detections above this will be considered threats
CONFIDENCE_THRESHOLD = 0.30  # Fire/smoke detections with confidence >= 0.30 (30%) will be detected

class FireModel:
    def __init__(self):
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. "
                f"Please ensure the model file exists at this path."
            )
        try:
            self.model = YOLO(MODEL_PATH)
        except Exception as e:
            raise Exception(f"Failed to load YOLO model from {MODEL_PATH}: {str(e)}")

    def predict(self, file):
        """Predict fire/smoke in an uploaded image file."""
        # Save uploaded file temporarily
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
        tmp.write(file.file.read())
        tmp.close()

        try:
            # Run YOLO inference
            results = self.model(tmp.name)[0]
            
            # Parse detections into structured format (only confidence >= 0.30)
            boxes = []
            if len(results.boxes) > 0:
                for box in results.boxes:
                    confidence = float(box.conf[0])
                    # Only include detections with confidence >= 0.30 (30% or higher)
                    if confidence < CONFIDENCE_THRESHOLD:
                        continue
                        
                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    class_id = int(box.cls[0])
                    class_name = self.model.names[class_id]
                    
                    boxes.append({
                        "x1": round(x1, 2),
                        "y1": round(y1, 2),
                        "x2": round(x2, 2),
                        "y2": round(y2, 2),
                        "confidence": round(confidence, 3),
                        "class_name": class_name,
                        "class_id": class_id
                    })
            
            return {
                "boxes": boxes,
                "timestamp": datetime.now().isoformat(),
                "model": "fire_smoke_detection",
                "count": len(boxes),
                "has_fire": any(box["class_name"].lower() in ["fire", "smoke"] for box in boxes)
            }
        finally:
            # Clean up temp file
            if os.path.exists(tmp.name):
                os.unlink(tmp.name)

    def predict_frame(self, frame):
        """Predict on a single frame (numpy array) - only returns detections with confidence >= 0.30"""
        results = self.model(frame)[0]
        
        boxes = []
        total_detections = 0
        filtered_detections = 0
        
        if len(results.boxes) > 0:
            for box in results.boxes:
                confidence = float(box.conf[0])
                total_detections += 1
                
                # Only include detections with confidence >= 0.30 (30% or higher)
                if confidence < CONFIDENCE_THRESHOLD:
                    filtered_detections += 1
                    continue
                    
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                
                boxes.append({
                    "x1": round(x1, 2),
                    "y1": round(y1, 2),
                    "x2": round(x2, 2),
                    "y2": round(y2, 2),
                    "confidence": round(confidence, 3),
                    "class_name": class_name,
                    "class_id": class_id
                })
        
        # Debug: Log if we filtered out low-confidence detections
        if total_detections > 0 and filtered_detections > 0:
            print(f"Fire model: {filtered_detections}/{total_detections} detections filtered (confidence < {CONFIDENCE_THRESHOLD})")
        
        return boxes

    def draw_bounding_boxes(self, frame, detections):
        """Draw bounding boxes on a frame with color coding for fire/smoke"""
        annotated_frame = frame.copy()
        
        for det in detections:
            x1, y1, x2, y2 = int(det["x1"]), int(det["y1"]), int(det["x2"]), int(det["y2"])
            confidence = det["confidence"]
            class_name = det["class_name"].lower()
            
            # Color coding: Red for fire, Orange for smoke
            if "fire" in class_name:
                color = (0, 0, 255)  # Red for fire
            elif "smoke" in class_name:
                color = (0, 165, 255)  # Orange for smoke
            else:
                color = (0, 255, 255)  # Yellow for other detections
            
            thickness = 3
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, thickness)
            
            # Draw label background
            label = f"{det['class_name']} {confidence:.2f}"
            (text_width, text_height), baseline = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )
            cv2.rectangle(
                annotated_frame,
                (x1, y1 - text_height - 10),
                (x1 + text_width, y1),
                color,
                -1
            )
            
            # Draw label text
            cv2.putText(
                annotated_frame,
                label,
                (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )
        
        return annotated_frame

    def process_video(self, video_path, fps=4):
        """
        Process video and extract frames at specified FPS
        Returns all detections from all frames with annotated frame images
        """
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise ValueError("Could not open video file")
        
        # Get video properties
        video_fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Calculate frame skip (to get specified fps from video)
        frame_skip = max(1, int(video_fps / fps))
        
        all_detections = []
        frame_number = 0
        processed_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Process every nth frame (for specified fps)
            if frame_number % frame_skip == 0:
                detections = self.predict_frame(frame)
                # Only save frames with detections (confidence > threshold)
                if detections:
                    # Draw bounding boxes on frame
                    annotated_frame = self.draw_bounding_boxes(frame, detections)
                    
                    all_detections.append({
                        "frame_number": frame_number,
                        "timestamp": frame_number / video_fps,
                        "detections": detections,
                        "annotated_frame": annotated_frame  # Store the annotated frame
                    })
                processed_count += 1
            
            frame_number += 1
        
        cap.release()
        
        # Check if any fire/smoke was detected
        has_fire = len(all_detections) > 0
        
        return {
            "all_detections": all_detections,
            "has_fire": has_fire,
            "total_frames": total_frames,
            "processed_frames": processed_count,
            "video_fps": video_fps,
            "extraction_fps": fps
        }
