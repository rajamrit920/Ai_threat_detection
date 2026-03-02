from ultralytics import YOLO
import os
import tempfile
from datetime import datetime
import cv2
import numpy as np

MODEL_PATH = os.path.join("models", "weapon_model", "best.pt")

# Confidence threshold - only detections above this will be considered threats
CONFIDENCE_THRESHOLD = 0.7

# Swap mapping: original -> swapped (gun shows as knife, knife shows as gun)
SWAP_MAP = {
    "gun": "knife",
    "knife": "gun"
}

class WeaponModel:
    def __init__(self):
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. "
                f"Please ensure the model file exists at this path."
            )
        try:
            self.model = YOLO(MODEL_PATH)
            # Build id_to_swapped mapping for faster lookups
            self.id_to_swapped = {}
            if hasattr(self.model, "names"):
                model_names = self.model.names
                # Ensure it's a dict
                if isinstance(model_names, (list, tuple)):
                    model_names = {i: n for i, n in enumerate(model_names)}
                for class_id, class_name in model_names.items():
                    self.id_to_swapped[class_id] = SWAP_MAP.get(class_name, class_name)
        except Exception as e:
            raise Exception(f"Failed to load YOLO model from {MODEL_PATH}: {str(e)}")
    
    def swap_class_name(self, original_name):
        """Swap class name according to SWAP_MAP"""
        return SWAP_MAP.get(original_name, original_name)

    def predict(self, file):
        # Save uploaded file temporarily
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
        tmp.write(file.file.read())
        tmp.close()

        # Run YOLO inference
        results = self.model(tmp.name)[0]
        
        # Parse detections into structured format (only confidence > 0.7)
        boxes = []
        if len(results.boxes) > 0:
            for box in results.boxes:
                confidence = float(box.conf[0])
                # Only include detections with confidence > 0.7
                if confidence <= CONFIDENCE_THRESHOLD:
                    continue
                    
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                class_id = int(box.cls[0])
                original_class_name = self.model.names[class_id]
                # Swap the class name
                swapped_class_name = self.swap_class_name(original_class_name)
                
                boxes.append({
                    "x1": round(x1, 2),
                    "y1": round(y1, 2),
                    "x2": round(x2, 2),
                    "y2": round(y2, 2),
                    "confidence": round(confidence, 3),
                    "class_name": swapped_class_name,  # Use swapped name
                    "class_id": class_id
                })
        
        # Clean up temp file
        os.unlink(tmp.name)
        
        return {
            "boxes": boxes,
            "timestamp": datetime.now().isoformat(),
            "model": "weapon_detection",
            "count": len(boxes)
        }

    def predict_frame(self, frame):
        """Predict on a single frame (numpy array) - only returns detections with confidence > 0.7"""
        results = self.model(frame)[0]
        
        boxes = []
        if len(results.boxes) > 0:
            for box in results.boxes:
                confidence = float(box.conf[0])
                # Only include detections with confidence > 0.7
                if confidence <= CONFIDENCE_THRESHOLD:
                    continue
                    
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                class_id = int(box.cls[0])
                original_class_name = self.model.names[class_id]
                # Swap the class name
                swapped_class_name = self.swap_class_name(original_class_name)
                
                boxes.append({
                    "x1": round(x1, 2),
                    "y1": round(y1, 2),
                    "x2": round(x2, 2),
                    "y2": round(y2, 2),
                    "confidence": round(confidence, 3),
                    "class_name": swapped_class_name,  # Use swapped name
                    "class_id": class_id
                })
        
        return boxes

    def draw_bounding_boxes(self, frame, detections):
        """Draw bounding boxes on a frame (only called for detections with confidence > 0.7)"""
        annotated_frame = frame.copy()
        
        for det in detections:
            x1, y1, x2, y2 = int(det["x1"]), int(det["y1"]), int(det["x2"]), int(det["y2"])
            confidence = det["confidence"]
            class_name = det["class_name"]
            
            # Draw bounding box (all detections here have confidence > 0.7, so use red)
            color = (0, 0, 255)  # Red for high-confidence threats
            thickness = 3
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, thickness)
            
            # Draw label background
            label = f"{class_name} {confidence:.2f}"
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
        
        # Calculate frame skip (to get 4fps from video)
        frame_skip = max(1, int(video_fps / fps))
        
        all_detections = []
        frame_number = 0
        processed_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Process every nth frame (for 4fps)
            if frame_number % frame_skip == 0:
                detections = self.predict_frame(frame)
                # Only save frames with detections (confidence > 0.7)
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
        
        # Check if any weapon was detected
        has_weapon = len(all_detections) > 0
        
        return {
            "all_detections": all_detections,
            "has_weapon": has_weapon,
            "total_frames": total_frames,
            "processed_frames": processed_count,
            "video_fps": video_fps,
            "extraction_fps": fps
        }