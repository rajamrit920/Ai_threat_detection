from pymongo import MongoClient
import gridfs
import os

# MongoDB connection with error handling
try:
    # Allow MongoDB URI to be set via environment variable
    mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
    # Test connection
    client.server_info()
    db = client["threat_detection"]
    # GridFS for images
    fs = gridfs.GridFS(db)
    _mongodb_connected = True
except Exception as e:
    print(f"Warning: MongoDB connection failed: {e}")
    print("Backend will start but database operations will fail.")
    client = None
    db = None
    fs = None
    _mongodb_connected = False

def save_frame_to_gridfs(image_bytes, filename):
    """Store image/video frame in GridFS."""
    if not _mongodb_connected or fs is None:
        raise Exception("MongoDB is not connected. Please start MongoDB and restart the backend.")
    file_id = fs.put(image_bytes, filename=filename)
    return str(file_id)

def get_frame_from_gridfs(file_id):
    """Retrieve image by file_id."""
    if not _mongodb_connected or fs is None:
        raise Exception("MongoDB is not connected. Please start MongoDB and restart the backend.")
    from bson import ObjectId
    # Convert string to ObjectId if needed
    if isinstance(file_id, str):
        file_id = ObjectId(file_id)
    file_obj = fs.get(file_id)
    return file_obj.read()
