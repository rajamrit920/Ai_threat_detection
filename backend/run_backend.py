#!/usr/bin/env python3
"""
Script to run the FastAPI backend server.
Make sure MongoDB is running on localhost:27017 before starting.
"""
import uvicorn
import sys
import os

# Change to the backend directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_prerequisites():
    """Check if prerequisites are met before starting the server."""
    issues = []
    warnings = []
    
    # Check MongoDB connection
    try:
        from pymongo import MongoClient
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
        client.server_info()
        client.close()
        print("✓ MongoDB connection successful")
    except Exception as e:
        warnings.append(f"MongoDB connection failed: {e}")
        print(f"⚠ Warning: MongoDB connection failed: {e}")
        print("  The server will start but database operations will fail.")
    
    # Check if weapon model file exists
    weapon_model_path = os.path.join("models", "weapon_model", "best.pt")
    if os.path.exists(weapon_model_path):
        print(f"✓ Weapon model file found at {weapon_model_path}")
    else:
        warnings.append(f"Weapon model file not found at {weapon_model_path}")
        print(f"⚠ Warning: Weapon model file not found at {weapon_model_path}")
        print("  Weapon detection endpoints will fail until the model is available.")
    
    # Check if fire/smoke model file exists
    fire_model_path = os.path.join("models", "fire_smoke", "best.pt")
    if os.path.exists(fire_model_path):
        print(f"✓ Fire/Smoke model file found at {fire_model_path}")
    else:
        warnings.append(f"Fire/Smoke model file not found at {fire_model_path}")
        print(f"⚠ Warning: Fire/Smoke model file not found at {fire_model_path}")
        print("  Fire detection endpoints will fail until the model is available.")
    
    # Check required packages
    required_packages = ['fastapi', 'uvicorn', 'ultralytics', 'cv2', 'numpy', 'pymongo']
    missing_packages = []
    for package in required_packages:
        try:
            if package == 'cv2':
                __import__('cv2')
            else:
                __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"✗ {package} is NOT installed")
    
    if missing_packages:
        issues.append(f"Missing packages: {', '.join(missing_packages)}")
        print(f"\n❌ Error: Missing required packages. Please install them:")
        print(f"   pip install {' '.join(missing_packages)}")
        return False
    
    if warnings:
        print(f"\n⚠ {len(warnings)} warning(s) found, but server will start anyway.")
    
    return True

if __name__ == "__main__":
    print("=" * 60)
    print("Backend Server Startup Check")
    print("=" * 60)
    
    if not check_prerequisites():
        print("\n❌ Prerequisites check failed. Please fix the issues above.")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Starting Backend Server...")
    print("=" * 60)
    print("\nServer will be available at http://localhost:8000")
    print("API docs available at http://localhost:8000/docs")
    print("Health check available at http://localhost:8000/health")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        uvicorn.run(
            "main:app",
            host="0.0.0.0",
            port=8000,
            reload=True
        )
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
    except Exception as e:
        print(f"\n\n❌ Error starting server: {e}")
        sys.exit(1)

