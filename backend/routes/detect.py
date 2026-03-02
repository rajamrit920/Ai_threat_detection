from fastapi import APIRouter, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from inference.weapon_model import WeaponModel
from inference.fire_model import FireModel

router = APIRouter(prefix="/detect", tags=["Threat Detection"])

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

@router.post("/weapon")
async def detect_weapon(file: UploadFile = File(...)):
    model = get_weapon_model()
    result = model.predict(file)
    return result

@router.post("/fire")
async def detect_fire(file: UploadFile = File(...)):
    model = get_fire_model()
    result = model.predict(file)
    return result

# Real-time detection endpoint for continuous frame processing
@router.post("/realtime")
async def detect_realtime(file: UploadFile = File(...)):
    """
    Real-time detection endpoint optimized for continuous frame processing.
    Accepts frames from webcam feed and returns structured detection results.
    Detects both weapons and fire/smoke.
    """
    import tempfile
    import os
    
    # Save uploaded file temporarily
    file_content = await file.read()
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
    tmp.write(file_content)
    tmp.close()
    
    try:
        # Run both detections on the same frame
        weapon_model = get_weapon_model()
        fire_model = get_fire_model()
        
        # Read the image for both models
        import cv2
        import numpy as np
        img = cv2.imread(tmp.name)
        
        if img is None:
            return {
                "boxes": [],
                "weapon_boxes": [],
                "fire_boxes": [],
                "timestamp": None,
                "model": "combined_realtime",
                "count": 0,
                "has_weapon": False,
                "has_fire": False,
                "has_threats": False
            }
        
        # Run weapon detection
        weapon_detections = weapon_model.predict_frame(img)
        
        # Run fire detection
        fire_detections = fire_model.predict_frame(img)
        
        # Combine results
        all_boxes = []
        for det in weapon_detections:
            all_boxes.append({**det, "threat_type": "weapon"})
        
        for det in fire_detections:
            all_boxes.append({**det, "threat_type": "fire_smoke"})
        
        from datetime import datetime
        return {
            "boxes": all_boxes,
            "weapon_boxes": weapon_detections,
            "fire_boxes": fire_detections,
            "timestamp": datetime.now().isoformat(),
            "model": "combined_realtime",
            "count": len(all_boxes),
            "has_weapon": len(weapon_detections) > 0,
            "has_fire": len(fire_detections) > 0,
            "has_threats": len(all_boxes) > 0
        }
    finally:
        # Clean up temp file
        if os.path.exists(tmp.name):
            os.unlink(tmp.name)
