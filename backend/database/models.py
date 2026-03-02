from datetime import datetime

def threat_detection_schema(threat_type, class_name, confidence, bbox, image_id, source):
    return {
        "timestamp": datetime.utcnow(),
        "source": source,
        "threat_type": threat_type,
        "class": class_name,
        "confidence": confidence,
        "bbox": bbox,
        "image_id": image_id,
        "status": "pending"
    }

def manual_threat_schema(threat_description):
    return {
        "timestamp": datetime.utcnow(),
        "threat_description": threat_description,
        "source": "manual_input",
        "status": "pending",
        "type": "manual"
    }

def alert_schema(detection_id, alert_text):
    return {
        "detection_id": detection_id,
        "timestamp": datetime.utcnow(),
        "message": alert_text,
        "status": "sent"
    }

def user_schema(name, email, password_hash):
    return {
        "name": name,
        "email": email,
        "password_hash": password_hash,
        "role": "admin",
        "created_at": datetime.utcnow()
    }
