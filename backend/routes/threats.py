from fastapi import APIRouter, UploadFile, File, Response
from pydantic import BaseModel
from database.db import db, save_frame_to_gridfs, get_frame_from_gridfs
from database.models import threat_detection_schema, manual_threat_schema
from inference.weapon_model import WeaponModel
from inference.fire_model import FireModel
import tempfile
import os
import cv2
import numpy as np

router = APIRouter(prefix="/threats", tags=["Threats"])

# Lazy initialization to prevent startup errors
weapon_model = None
fire_model = None

def get_weapon_model():
    global weapon_model
    if weapon_model is None:
        try:
            weapon_model = WeaponModel()
        except Exception as e:
            raise Exception(f"Failed to load weapon model: {str(e)}")
    return weapon_model

def get_fire_model():
    global fire_model
    if fire_model is None:
        try:
            fire_model = FireModel()
        except Exception as e:
            raise Exception(f"Failed to load fire model: {str(e)}")
    return fire_model

@router.post("/detect")
async def save_detection(image: UploadFile, threat_type: str, class_name: str, confidence: float, bbox: list):
    img_bytes = await image.read()

    # save in GridFS
    file_id = save_frame_to_gridfs(img_bytes, image.filename)

    # insert detection record
    doc = threat_detection_schema(
        threat_type=threat_type,
        class_name=class_name,
        confidence=confidence,
        bbox=bbox,
        image_id=file_id,
        source="camera_1"
    )
    result = db.threat_detections.insert_one(doc)

    return {"status": "saved", "detection_id": str(result.inserted_id)}

@router.post("/process-video")
async def process_video(video: UploadFile = File(...)):
    """
    Process uploaded video: extract frames at 4fps and detect weapons AND fire/smoke
    First passes through weapon model, then fire/smoke model
    Saves annotated frames with bounding boxes from both models to GridFS
    """
    # Save video temporarily
    video_ext = os.path.splitext(video.filename)[1] or '.mp4'
    tmp_video = tempfile.NamedTemporaryFile(delete=False, suffix=video_ext)
    
    try:
        # Read video content
        video_content = await video.read()
        tmp_video.write(video_content)
        tmp_video.close()
        
        # Load both models
        weapon_model = get_weapon_model()
        fire_model = get_fire_model()
        
        # Process video once, running both models on each frame
        cap = cv2.VideoCapture(tmp_video.name)
        if not cap.isOpened():
            raise ValueError("Could not open video file")
        
        video_fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        frame_skip = max(1, int(video_fps / 4))
        
        combined_detections = []
        annotated_frame_ids = []
        all_boxes = []
        frame_number = 0
        processed_count = 0
        has_weapon = False
        has_fire = False
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Process every nth frame (for 4fps)
            if frame_number % frame_skip == 0:
                try:
                    # Step 1: Run weapon detection on this frame
                    weapon_detections = weapon_model.predict_frame(frame)
                    
                    # Step 2: Run fire/smoke detection on the same frame
                    fire_detections = fire_model.predict_frame(frame)
                    
                    # Debug logging (can be removed later)
                    if frame_number % (frame_skip * 10) == 0:  # Log every 10th processed frame
                        print(f"Frame {frame_number}: Weapons={len(weapon_detections)}, Fire/Smoke={len(fire_detections)}")
                    
                    # Check if we have any detections
                    if weapon_detections or fire_detections:
                        has_weapon = has_weapon or len(weapon_detections) > 0
                        has_fire = has_fire or len(fire_detections) > 0
                        
                        # Draw bounding boxes from both models
                        annotated_frame = frame.copy()
                        if weapon_detections:
                            annotated_frame = weapon_model.draw_bounding_boxes(annotated_frame, weapon_detections)
                        if fire_detections:
                            annotated_frame = fire_model.draw_bounding_boxes(annotated_frame, fire_detections)
                        
                        # Encode annotated frame as JPEG
                        _, buffer = cv2.imencode('.jpg', annotated_frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
                        frame_bytes = buffer.tobytes()
                        
                        # Save to GridFS
                        timestamp = frame_number / video_fps
                        filename = f"combined_frame_{frame_number}_{int(timestamp)}s.jpg"
                        frame_id = save_frame_to_gridfs(frame_bytes, filename)
                        annotated_frame_ids.append({
                            "frame_id": frame_id,
                            "frame_number": frame_number,
                            "timestamp": timestamp
                        })
                        
                        # Combine all detections with threat type
                        for detection in weapon_detections:
                            all_boxes.append({
                                **detection,
                                "threat_type": "weapon",
                                "frame_number": frame_number,
                                "timestamp": timestamp,
                                "frame_image_id": frame_id
                            })
                        
                        for detection in fire_detections:
                            all_boxes.append({
                                **detection,
                                "threat_type": "fire_smoke",
                                "frame_number": frame_number,
                                "timestamp": timestamp,
                                "frame_image_id": frame_id
                            })
                        
                        combined_detections.append({
                            "frame_number": frame_number,
                            "timestamp": timestamp,
                            "weapon_detections": weapon_detections,
                            "fire_detections": fire_detections
                        })
                    
                    processed_count += 1
                except Exception as e:
                    import traceback
                    print(f"Error processing frame {frame_number}: {str(e)}")
                    traceback.print_exc()
                    # Continue processing other frames even if one fails
            
            frame_number += 1
        
        cap.release()
        
        # Check if any threats were detected
        has_threats = has_weapon or has_fire
        
        # Save to MongoDB if any threats detected
        if has_threats:
            threat_summary = []
            if has_weapon:
                threat_summary.append(f"{len([b for b in all_boxes if b.get('threat_type') == 'weapon'])} weapon(s)")
            if has_fire:
                threat_summary.append(f"{len([b for b in all_boxes if b.get('threat_type') == 'fire_smoke'])} fire/smoke detection(s)")
            
            doc = manual_threat_schema(f"Video analysis detected {', '.join(threat_summary)}")
            doc["source"] = "video_upload"
            doc["video_filename"] = video.filename
            doc["threat_type"] = "combined"
            doc["has_weapon"] = has_weapon
            doc["has_fire"] = has_fire
            doc["detections"] = all_boxes
            doc["annotated_frame_ids"] = annotated_frame_ids
            doc["total_frames"] = total_frames
            doc["processed_frames"] = len(combined_detections)
            db.threat_detections.insert_one(doc)
        
        # Debug summary
        weapon_count = len([b for b in all_boxes if b.get('threat_type') == 'weapon'])
        fire_count = len([b for b in all_boxes if b.get('threat_type') == 'fire_smoke'])
        print(f"Video processing complete: {weapon_count} weapon detections, {fire_count} fire/smoke detections")
        
        return {
            "status": "processed",
            "has_weapon": has_weapon,
            "has_fire": has_fire,
            "has_threats": has_threats,
            "detections": all_boxes,
            "weapon_detections": weapon_count,
            "fire_detections": fire_count,
            "annotated_frame_ids": annotated_frame_ids,
            "total_frames": total_frames,
            "processed_frames": len(combined_detections),
            "video_fps": video_fps,
            "extraction_fps": 4
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
    finally:
        # Clean up temp file
        if os.path.exists(tmp_video.name):
            os.unlink(tmp_video.name)

@router.post("/process-image")
async def process_image(image: UploadFile = File(...)):
    """
    Process uploaded image: detect weapons AND fire/smoke
    First passes through weapon model, then fire/smoke model
    Saves annotated image with bounding boxes from both models to GridFS
    """
    try:
        # Read image content
        image_content = await image.read()
        
        # Convert to numpy array
        nparr = np.frombuffer(image_content, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            return {
                "status": "error",
                "message": "Invalid image file"
            }
        
        # Step 1: Run weapon detection
        weapon_model = get_weapon_model()
        weapon_detections = weapon_model.predict_frame(img)
        
        # Step 2: Run fire/smoke detection
        fire_model = get_fire_model()
        fire_detections = fire_model.predict_frame(img)
        
        # Step 3: Draw bounding boxes from both models
        annotated_img = img.copy()
        if weapon_detections:
            annotated_img = weapon_model.draw_bounding_boxes(annotated_img, weapon_detections)
        if fire_detections:
            annotated_img = fire_model.draw_bounding_boxes(annotated_img, fire_detections)
        
        # Encode annotated image as JPEG
        _, buffer = cv2.imencode('.jpg', annotated_img, [cv2.IMWRITE_JPEG_QUALITY, 85])
        annotated_bytes = buffer.tobytes()
        
        # Save to GridFS
        filename = f"combined_annotated_{image.filename}"
        frame_id = save_frame_to_gridfs(annotated_bytes, filename)
        
        # Combine all detections with threat type
        all_boxes = []
        for detection in weapon_detections:
            all_boxes.append({
                **detection,
                "threat_type": "weapon",
                "frame_number": 0,
                "timestamp": 0.0,
                "frame_image_id": frame_id
            })
        
        for detection in fire_detections:
            all_boxes.append({
                **detection,
                "threat_type": "fire_smoke",
                "frame_number": 0,
                "timestamp": 0.0,
                "frame_image_id": frame_id
            })
        
        # Check if any threats detected
        has_weapon = len(weapon_detections) > 0
        has_fire = len(fire_detections) > 0
        has_threats = has_weapon or has_fire
        
        # Save to MongoDB if any threats detected
        if has_threats:
            threat_summary = []
            if has_weapon:
                threat_summary.append(f"{len(weapon_detections)} weapon(s)")
            if has_fire:
                threat_summary.append(f"{len(fire_detections)} fire/smoke detection(s)")
            
            doc = manual_threat_schema(f"Image analysis detected {', '.join(threat_summary)}")
            doc["source"] = "image_upload"
            doc["image_filename"] = image.filename
            doc["threat_type"] = "combined"
            doc["has_weapon"] = has_weapon
            doc["has_fire"] = has_fire
            doc["detections"] = all_boxes
            doc["annotated_frame_ids"] = [{
                "frame_id": frame_id,
                "frame_number": 0,
                "timestamp": 0.0
            }]
            doc["total_frames"] = 1
            doc["processed_frames"] = 1
            db.threat_detections.insert_one(doc)
        
        return {
            "status": "processed",
            "has_weapon": has_weapon,
            "has_fire": has_fire,
            "has_threats": has_threats,
            "detections": all_boxes,
            "weapon_detections": len(weapon_detections),
            "fire_detections": len(fire_detections),
            "annotated_frame_ids": [{
                "frame_id": frame_id,
                "frame_number": 0,
                "timestamp": 0.0
            }],
            "total_frames": 1,
            "processed_frames": 1,
            "extraction_fps": 0
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@router.get("/frame/{frame_id}")
async def get_frame_image(frame_id: str):
    """Retrieve annotated frame image from GridFS"""
    try:
        image_bytes = get_frame_from_gridfs(frame_id)
        return Response(content=image_bytes, media_type="image/jpeg")
    except Exception as e:
        return Response(
            content=f"Error retrieving frame: {str(e)}",
            status_code=404,
            media_type="text/plain"
        )

@router.post("/process-video-fire")
async def process_video_fire(video: UploadFile = File(...)):
    """
    Process uploaded video: extract frames at 4fps and detect fire/smoke using fire_smoke model
    Saves annotated frames with bounding boxes to GridFS
    """
    # Save video temporarily
    video_ext = os.path.splitext(video.filename)[1] or '.mp4'
    tmp_video = tempfile.NamedTemporaryFile(delete=False, suffix=video_ext)
    
    try:
        # Read video content
        video_content = await video.read()
        tmp_video.write(video_content)
        tmp_video.close()
        
        # Process video at 4fps
        model = get_fire_model()
        result = model.process_video(tmp_video.name, fps=4)
        
        # Flatten detections and save annotated frames
        all_boxes = []
        annotated_frame_ids = []
        
        for frame_result in result["all_detections"]:
            frame_number = frame_result["frame_number"]
            timestamp = frame_result["timestamp"]
            detections = frame_result["detections"]
            annotated_frame = frame_result["annotated_frame"]
            
            # Encode annotated frame as JPEG
            _, buffer = cv2.imencode('.jpg', annotated_frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
            frame_bytes = buffer.tobytes()
            
            # Save to GridFS
            filename = f"fire_frame_{frame_number}_{int(timestamp)}s.jpg"
            frame_id = save_frame_to_gridfs(frame_bytes, filename)
            annotated_frame_ids.append({
                "frame_id": frame_id,
                "frame_number": frame_number,
                "timestamp": timestamp
            })
            
            # Add to flattened detections
            for detection in detections:
                all_boxes.append({
                    **detection,
                    "frame_number": frame_number,
                    "timestamp": timestamp,
                    "frame_image_id": frame_id
                })
        
        # Save to MongoDB if fire/smoke detected
        if result["has_fire"]:
            doc = manual_threat_schema(f"Video analysis detected {len(all_boxes)} fire/smoke detection(s)")
            doc["source"] = "video_upload"
            doc["video_filename"] = video.filename
            doc["threat_type"] = "fire_smoke"
            doc["detections"] = all_boxes
            doc["annotated_frame_ids"] = annotated_frame_ids
            doc["total_frames"] = result["total_frames"]
            doc["processed_frames"] = result["processed_frames"]
            db.threat_detections.insert_one(doc)
        
        return {
            "status": "processed",
            "has_fire": result["has_fire"],
            "detections": all_boxes,
            "annotated_frame_ids": annotated_frame_ids,
            "total_frames": result["total_frames"],
            "processed_frames": result["processed_frames"],
            "video_fps": result["video_fps"],
            "extraction_fps": result["extraction_fps"]
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
    finally:
        # Clean up temp file
        if os.path.exists(tmp_video.name):
            os.unlink(tmp_video.name)

@router.post("/process-image-fire")
async def process_image_fire(image: UploadFile = File(...)):
    """
    Process uploaded image: detect fire/smoke using fire_smoke model
    Saves annotated image with bounding boxes to GridFS
    """
    try:
        # Read image content
        image_content = await image.read()
        
        # Convert to numpy array
        nparr = np.frombuffer(image_content, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            return {
                "status": "error",
                "message": "Invalid image file"
            }
        
        # Run detection
        model = get_fire_model()
        detections = model.predict_frame(img)
        
        # Draw bounding boxes
        annotated_img = model.draw_bounding_boxes(img, detections)
        
        # Encode annotated image as JPEG
        _, buffer = cv2.imencode('.jpg', annotated_img, [cv2.IMWRITE_JPEG_QUALITY, 85])
        annotated_bytes = buffer.tobytes()
        
        # Save to GridFS
        filename = f"annotated_fire_{image.filename}"
        frame_id = save_frame_to_gridfs(annotated_bytes, filename)
        
        # Flatten detections
        all_boxes = []
        for detection in detections:
            all_boxes.append({
                **detection,
                "frame_number": 0,
                "timestamp": 0.0,
                "frame_image_id": frame_id
            })
        
        # Save to MongoDB if fire/smoke detected
        if len(detections) > 0:
            doc = manual_threat_schema(f"Image analysis detected {len(detections)} fire/smoke detection(s)")
            doc["source"] = "image_upload"
            doc["image_filename"] = image.filename
            doc["threat_type"] = "fire_smoke"
            doc["detections"] = all_boxes
            doc["annotated_frame_ids"] = [{
                "frame_id": frame_id,
                "frame_number": 0,
                "timestamp": 0.0
            }]
            doc["total_frames"] = 1
            doc["processed_frames"] = 1
            db.threat_detections.insert_one(doc)
        
        return {
            "status": "processed",
            "has_fire": len(detections) > 0,
            "detections": all_boxes,
            "annotated_frame_ids": [{
                "frame_id": frame_id,
                "frame_number": 0,
                "timestamp": 0.0
            }],
            "total_frames": 1,
            "processed_frames": 1,
            "extraction_fps": 0
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@router.get("/all")
async def get_all_threats():
    """Get all threats from MongoDB, sorted by timestamp (newest first)"""
    threats = list(db.threat_detections.find().sort("timestamp", -1))
    
    # Convert ObjectId to string for JSON serialization
    for threat in threats:
        threat["_id"] = str(threat["_id"])
        # Convert datetime to ISO string if it's a datetime object
        if "timestamp" in threat and hasattr(threat["timestamp"], "isoformat"):
            threat["timestamp"] = threat["timestamp"].isoformat()
        elif "timestamp" in threat and isinstance(threat["timestamp"], str):
            # Already a string, keep it as is
            pass
    
    return threats
