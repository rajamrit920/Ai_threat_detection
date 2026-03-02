"""
Generate Technical Documentation HTML for MAJOR Threat Detection System
Can be converted to PDF using Chrome or WeasyPrint
"""
from datetime import datetime
import os

def create_technical_documentation_html():
    """Create comprehensive technical documentation HTML"""
    
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>MAJOR Threat Detection System - Technical Documentation</title>
    <style>
        @page {{
            margin: 1in;
            size: letter;
        }}
        body {{
            font-family: 'Segoe UI', 'Arial', sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
        }}
        .title-page {{
            text-align: center;
            padding: 100px 20px;
        }}
        .title-page h1 {{
            font-size: 36px;
            color: #1a237e;
            margin-bottom: 20px;
        }}
        .title-page h2 {{
            font-size: 24px;
            color: #3949ab;
            margin-bottom: 40px;
        }}
        h1 {{
            color: #1a237e;
            border-bottom: 3px solid #283593;
            padding-bottom: 10px;
            margin-top: 40px;
            page-break-before: always;
        }}
        h1:first-of-type {{
            page-break-before: auto;
        }}
        h2 {{
            color: #283593;
            border-bottom: 2px solid #3949ab;
            padding-bottom: 5px;
            margin-top: 30px;
        }}
        h3 {{
            color: #3949ab;
            margin-top: 20px;
            font-size: 16px;
        }}
        code {{
            background-color: #f5f5f5;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 0.9em;
            border: 1px solid #ddd;
        }}
        pre {{
            background-color: #f5f5f5;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            border-left: 4px solid #283593;
            border: 1px solid #ddd;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 0.85em;
            line-height: 1.4;
        }}
        pre code {{
            background: none;
            padding: 0;
            border: none;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
            font-size: 0.9em;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }}
        th {{
            background-color: #283593;
            color: white;
            font-weight: bold;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        tr:nth-child(odd) {{
            background-color: white;
        }}
        .toc {{
            background-color: #f5f5f5;
            padding: 20px;
            border-radius: 5px;
            margin: 20px 0;
        }}
        .toc ul {{
            list-style-type: none;
            padding-left: 0;
        }}
        .toc li {{
            padding: 5px 0;
        }}
        .toc a {{
            color: #283593;
            text-decoration: none;
        }}
        .toc a:hover {{
            text-decoration: underline;
        }}
        .architecture-box {{
            background-color: #e3f2fd;
            border-left: 4px solid #2196f3;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }}
        .flow-diagram {{
            background-color: #fff3e0;
            border-left: 4px solid #ff9800;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
            font-family: monospace;
            white-space: pre-line;
        }}
        ul, ol {{
            margin-left: 20px;
        }}
        li {{
            margin-bottom: 8px;
        }}
        .page-break {{
            page-break-before: always;
        }}
        .highlight {{
            background-color: #fff9c4;
            padding: 2px 4px;
            border-radius: 3px;
        }}
    </style>
</head>
<body>
    <!-- Title Page -->
    <div class="title-page page-break">
        <h1>MAJOR Threat Detection System</h1>
        <h2>Technical Documentation</h2>
        <p style="font-size: 14px; color: #666; margin-top: 40px;">
            Generated: {datetime.now().strftime('%B %d, %Y')}
        </p>
    </div>

    <!-- Table of Contents -->
    <div class="page-break">
        <h1>Table of Contents</h1>
        <div class="toc">
            <ul>
                <li><a href="#executive-summary">1. Executive Summary</a></li>
                <li><a href="#tech-stack">2. Technology Stack</a></li>
                <li><a href="#system-architecture">3. System Architecture</a></li>
                <li><a href="#backend-architecture">4. Backend Architecture</a></li>
                <li><a href="#frontend-architecture">5. Frontend Architecture</a></li>
                <li><a href="#api-endpoints">6. Data Flow & API Endpoints</a></li>
                <li><a href="#database-schema">7. Database Schema</a></li>
                <li><a href="#ml-integration">8. Machine Learning Integration</a></li>
                <li><a href="#component-details">9. Component Details</a></li>
                <li><a href="#deployment">10. Deployment & Configuration</a></li>
            </ul>
        </div>
    </div>

    <!-- 1. Executive Summary -->
    <div class="page-break" id="executive-summary">
        <h1>1. Executive Summary</h1>
        <p>
            The MAJOR Threat Detection System is a comprehensive security solution that uses 
            deep learning (YOLO) to detect weapons in images and videos. The system features 
            a modern React-based frontend with a tactical HUD design and a FastAPI backend 
            that processes media files, extracts frames, and performs real-time weapon detection.
        </p>
        
        <h2>1.1 Key Features</h2>
        <ul>
            <li><strong>Video and Image Processing:</strong> Upload and analyze video files (MP4, AVI, MOV) and images (JPG, PNG)</li>
            <li><strong>Frame Extraction:</strong> Automatic frame extraction at 4fps from video files using OpenCV</li>
            <li><strong>High-Confidence Detection:</strong> Only processes detections with confidence score > 0.7</li>
            <li><strong>Annotated Frame Storage:</strong> Saves frames with bounding boxes drawn to MongoDB GridFS</li>
            <li><strong>Real-time Threat Logging:</strong> MongoDB database for threat persistence and retrieval</li>
            <li><strong>Class Name Correction:</strong> Automatic swapping of gun↔knife class names to correct training errors</li>
            <li><strong>Responsive UI:</strong> Dark mode tactical interface with real-time updates</li>
        </ul>

        <h2>1.2 System Overview</h2>
        <div class="architecture-box">
            <p><strong>Architecture Type:</strong> Client-Server (REST API)</p>
            <p><strong>Frontend:</strong> React 19.2.1 + Vite 7.2.4 (Port 5173)</p>
            <p><strong>Backend:</strong> FastAPI + Python (Port 8000)</p>
            <p><strong>Database:</strong> MongoDB + GridFS (Port 27017)</p>
            <p><strong>ML Model:</strong> YOLO (Ultralytics) - best.pt</p>
        </div>
    </div>

    <!-- 2. Technology Stack -->
    <div class="page-break" id="tech-stack">
        <h1>2. Technology Stack</h1>
        
        <h2>2.1 Frontend Stack</h2>
        <table>
            <thead>
                <tr>
                    <th>Technology</th>
                    <th>Version/Package</th>
                    <th>Purpose</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>React</strong></td>
                    <td>19.2.1</td>
                    <td>UI Framework for building interactive components</td>
                </tr>
                <tr>
                    <td><strong>React Router DOM</strong></td>
                    <td>7.10.0</td>
                    <td>Client-side routing and navigation</td>
                </tr>
                <tr>
                    <td><strong>Vite</strong></td>
                    <td>7.2.4</td>
                    <td>Build tool, dev server, and bundler</td>
                </tr>
                <tr>
                    <td><strong>TypeScript</strong></td>
                    <td>5.9.3</td>
                    <td>Type safety and enhanced development experience</td>
                </tr>
                <tr>
                    <td><strong>Material-UI</strong></td>
                    <td>7.3.5</td>
                    <td>UI component library</td>
                </tr>
                <tr>
                    <td><strong>React Icons</strong></td>
                    <td>5.5.0</td>
                    <td>Icon library (Font Awesome, etc.)</td>
                </tr>
                <tr>
                    <td><strong>Framer Motion</strong></td>
                    <td>12.23.25</td>
                    <td>Animation library for smooth UI transitions</td>
                </tr>
                <tr>
                    <td><strong>Axios</strong></td>
                    <td>1.13.2</td>
                    <td>HTTP client for API requests</td>
                </tr>
            </tbody>
        </table>

        <h2>2.2 Backend Stack</h2>
        <table>
            <thead>
                <tr>
                    <th>Technology</th>
                    <th>Purpose</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Python 3.x</strong></td>
                    <td>Programming language</td>
                </tr>
                <tr>
                    <td><strong>FastAPI</strong></td>
                    <td>Modern web framework for building REST APIs</td>
                </tr>
                <tr>
                    <td><strong>Uvicorn</strong></td>
                    <td>ASGI server for running FastAPI application</td>
                </tr>
                <tr>
                    <td><strong>Ultralytics YOLO</strong></td>
                    <td>Object detection model framework (YOLOv8/v11)</td>
                </tr>
                <tr>
                    <td><strong>OpenCV (cv2)</strong></td>
                    <td>Computer vision library for image/video processing</td>
                </tr>
                <tr>
                    <td><strong>NumPy</strong></td>
                    <td>Numerical operations and array processing</td>
                </tr>
                <tr>
                    <td><strong>PyMongo</strong></td>
                    <td>MongoDB driver for Python</td>
                </tr>
                <tr>
                    <td><strong>GridFS</strong></td>
                    <td>MongoDB file storage system for large files</td>
                </tr>
                <tr>
                    <td><strong>Pydantic</strong></td>
                    <td>Data validation using Python type annotations</td>
                </tr>
            </tbody>
        </table>

        <h2>2.3 Database & Storage</h2>
        <ul>
            <li><strong>MongoDB:</strong> NoSQL database for threat records and metadata</li>
            <li><strong>GridFS:</strong> File storage system for annotated images and video frames</li>
            <li><strong>Database Name:</strong> threat_detection</li>
            <li><strong>Main Collection:</strong> threat_detections</li>
        </ul>
    </div>

    <!-- 3. System Architecture -->
    <div class="page-break" id="system-architecture">
        <h1>3. System Architecture</h1>
        
        <h2>3.1 High-Level Architecture</h2>
        <div class="architecture-box">
            <p><strong>Frontend (React + Vite)</strong></p>
            <ul>
                <li>Runs on: <code>http://localhost:5173</code></li>
                <li>Handles user interface, file uploads, and visualization</li>
                <li>Communicates with backend via REST API</li>
                <li>Uses React Router for client-side navigation</li>
            </ul>
            
            <p><strong>Backend (FastAPI + Python)</strong></p>
            <ul>
                <li>Runs on: <code>http://localhost:8000</code></li>
                <li>Processes images/videos, runs ML inference</li>
                <li>Manages database operations</li>
                <li>Handles file storage via GridFS</li>
            </ul>
            
            <p><strong>Database (MongoDB)</strong></p>
            <ul>
                <li>Runs on: <code>mongodb://localhost:27017</code></li>
                <li>Stores threat records and metadata</li>
                <li>GridFS stores annotated images</li>
            </ul>
            
            <p><strong>ML Model (YOLO)</strong></p>
            <ul>
                <li>Model file: <code>backend/models/weapon_model/best.pt</code></li>
                <li>Processes frames at 4fps</li>
                <li>Confidence threshold: 0.7</li>
                <li>Class swapping: gun↔knife</li>
            </ul>
        </div>

        <h2>3.2 System Architecture Diagram</h2>
        <div class="flow-diagram">
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND (React)                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ ThreatInput  │  │ Detection    │  │ ThreatLogs   │     │
│  │ Component    │  │ Output       │  │ Page         │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │              │
│         └──────────────────┴──────────────────┘          │
│                            │                                 │
│                    HTTP REST API                            │
└────────────────────────────┼─────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│              BACKEND (FastAPI + Python)                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ threats.py   │  │ weapon_model │  │ db.py        │     │
│  │ (Routes)     │  │ (YOLO)       │  │ (MongoDB)    │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │              │
│         └──────────────────┴──────────────────┘          │
│                            │                                 │
│                    best.pt Model                             │
└────────────────────────────┼─────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│              DATABASE (MongoDB + GridFS)                    │
│  ┌──────────────┐              ┌──────────────┐           │
│  │ threat_      │              │ GridFS       │           │
│  │ detections   │              │ (Images)     │           │
│  │ Collection   │              │              │           │
│  └──────────────┘              └──────────────┘           │
└─────────────────────────────────────────────────────────────┘
        </div>

        <h2>3.3 Data Flow Diagram</h2>
        <div class="flow-diagram">
<b>Video/Image Upload Flow:</b>

1. User uploads file via ThreatInput component
   │
   ▼
2. Frontend sends POST request to /threats/process-video or /threats/process-image
   │
   ▼
3. Backend saves file temporarily
   │
   ▼
4. For videos: Extract frames at 4fps using OpenCV
   │
   ▼
5. Each frame/image passed to YOLO model (best.pt)
   │
   ▼
6. Model returns detections (filtered by confidence > 0.7)
   │
   ▼
7. Bounding boxes drawn on frames with swapped class names
   │
   ▼
8. Annotated frames saved to GridFS
   │
   ▼
9. Threat records saved to MongoDB
   │
   ▼
10. Response sent back to frontend with detection results
   │
   ▼
11. Frontend displays results in DetectionOutput component
   │
   ▼
12. Threat Logs page fetches all threats from /threats/all
        </div>
    </div>

    <!-- 4. Backend Architecture -->
    <div class="page-break" id="backend-architecture">
        <h1>4. Backend Architecture</h1>
        
        <h2>4.1 Directory Structure</h2>
        <pre><code>backend/
├── main.py                    # FastAPI app, CORS, route registration
├── routes/
│   ├── detect.py              # /detect/* endpoints (weapon, fire, realtime)
│   ├── threats.py              # /threats/* endpoints (process-video, process-image, all, frame)
│   └── llm_chat.py            # /llm/* endpoints (LLM integration)
├── inference/
│   ├── weapon_model.py        # WeaponModel class, YOLO wrapper, frame processing
│   └── fire_model.py          # FireModel class (future implementation)
├── database/
│   ├── db.py                  # MongoDB connection, GridFS operations
│   ├── models.py              # Database schemas (threat_detection_schema, manual_threat_schema)
│   └── users.py               # User management (if implemented)
└── models/
    └── weapon_model/
        └── best.pt            # Trained YOLO model file</code></pre>

        <h2>4.2 Core Backend Components</h2>
        
        <h3>main.py</h3>
        <ul>
            <li>FastAPI application initialization</li>
            <li>CORS middleware configuration (allows localhost:5173 and localhost:5195)</li>
            <li>Route registration (detect, threats, llm)</li>
            <li>Health check endpoint (<code>/health</code>)</li>
        </ul>

        <h3>weapon_model.py (WeaponModel Class)</h3>
        <p><strong>Key Methods:</strong></p>
        <ul>
            <li><code>__init__()</code>: Loads YOLO model, builds class swap mapping</li>
            <li><code>predict(file)</code>: Processes single image file</li>
            <li><code>predict_frame(frame)</code>: Processes numpy array frame (filters confidence > 0.7)</li>
            <li><code>draw_bounding_boxes()</code>: Draws bounding boxes on frames</li>
            <li><code>process_video()</code>: Extracts frames at 4fps, processes each frame</li>
            <li><code>swap_class_name()</code>: Swaps gun↔knife class names</li>
        </ul>
        <p><strong>Configuration Constants:</strong></p>
        <ul>
            <li><code>CONFIDENCE_THRESHOLD = 0.7</code> (only detections above this are processed)</li>
            <li><code>SWAP_MAP = {{"gun": "knife", "knife": "gun"}}</code></li>
        </ul>

        <h3>threats.py (API Routes)</h3>
        <ul>
            <li><code>POST /threats/process-video</code>: Upload video, extract frames at 4fps, detect weapons</li>
            <li><code>POST /threats/process-image</code>: Upload image, detect weapons</li>
            <li><code>GET /threats/all</code>: Retrieve all threat records from MongoDB</li>
            <li><code>GET /threats/frame/{{frame_id}}</code>: Retrieve annotated frame image from GridFS</li>
        </ul>

        <h3>db.py (Database Operations)</h3>
        <ul>
            <li><strong>MongoDB Connection:</strong> <code>mongodb://localhost:27017/threat_detection</code></li>
            <li><code>save_frame_to_gridfs()</code>: Stores images in GridFS, returns file_id</li>
            <li><code>get_frame_from_gridfs()</code>: Retrieves images from GridFS by file_id</li>
        </ul>
    </div>

    <!-- 5. Frontend Architecture -->
    <div class="page-break" id="frontend-architecture">
        <h1>5. Frontend Architecture</h1>
        
        <h2>5.1 Directory Structure</h2>
        <pre><code>frontend/frontend-vite/
├── src/
│   ├── App.jsx                # Main app, React Router setup
│   ├── main.tsx               # Entry point
│   ├── pages/
│   │   ├── LoginPage.jsx      # Login interface
│   │   ├── HomeDashboard.jsx  # Main dashboard
│   │   ├── ThreatLogs.jsx      # Full threat logs page
│   │   ├── LLMHistory.jsx     # LLM chat history
│   │   └── Settings.jsx       # System settings
│   ├── components/
│   │   ├── Sidebar.jsx        # Navigation sidebar
│   │   ├── ThreatInput.jsx    # Video/image upload component
│   │   ├── DetectionOutput.jsx # Detection results display
│   │   ├── StatusPanel.jsx    # System status indicators
│   │   ├── ThreatLogPreview.jsx # Recent threats preview
│   │   └── LLMExplanationBox.jsx # LLM input/output
│   ├── utils/
│   │   └── api.js             # API utility functions
│   └── styles/
│       ├── dashboard.css     # Main dashboard styles
│       ├── ThreatInput.css    # Upload component styles
│       └── [other CSS files]
└── package.json               # Dependencies</code></pre>

        <h2>5.2 Component Hierarchy</h2>
        <pre><code>App.jsx (React Router)
├── LoginPage.jsx
├── HomeDashboard.jsx
│   ├── Sidebar.jsx
│   ├── StatusPanel.jsx
│   ├── ThreatInput.jsx → onThreatSubmit()
│   ├── DetectionOutput.jsx ← threat prop
│   ├── LLMExplanationBox.jsx
│   └── ThreatLogPreview.jsx → fetches /threats/all
├── ThreatLogs.jsx
│   ├── Sidebar.jsx
│   └── Threat list → fetches /threats/all
├── LLMHistory.jsx
└── Settings.jsx</code></pre>

        <h2>5.3 Key Frontend Components</h2>
        
        <h3>ThreatInput.jsx</h3>
        <ul>
            <li>Accepts video and image files</li>
            <li>Shows file preview (video player or image)</li>
            <li>Uploads to <code>/threats/process-video</code> or <code>/threats/process-image</code></li>
            <li>Calls <code>onThreatSubmit</code> callback with results</li>
            <li>Displays processing status</li>
        </ul>

        <h3>DetectionOutput.jsx</h3>
        <ul>
            <li>Displays detection results with radar animation</li>
            <li>Shows alert banner when weapons detected</li>
            <li>Lists detections grouped by class</li>
            <li>Displays confidence scores and frame information</li>
            <li>Auto-hides alert after 10 seconds</li>
        </ul>

        <h3>ThreatLogs.jsx</h3>
        <ul>
            <li>Fetches all threats from <code>/threats/all</code></li>
            <li>Displays annotated frame images in grid layout</li>
            <li>Shows threat details, timestamps, confidence</li>
            <li>Auto-refreshes every 5 seconds</li>
            <li>Handles backend offline gracefully</li>
        </ul>

        <h3>api.js (Utility)</h3>
        <ul>
            <li>Centralized API configuration (<code>API_BASE_URL</code>)</li>
            <li><code>apiFetch()</code> function with error handling</li>
            <li>Detects backend offline status</li>
            <li>Handles connection errors gracefully</li>
        </ul>
    </div>

    <!-- 6. API Endpoints -->
    <div class="page-break" id="api-endpoints">
        <h1>6. Data Flow & API Endpoints</h1>
        
        <h2>6.1 Complete API Endpoint List</h2>
        <table>
            <thead>
                <tr>
                    <th>Method</th>
                    <th>Endpoint</th>
                    <th>Purpose</th>
                    <th>Request</th>
                    <th>Response</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>GET</td>
                    <td><code>/health</code></td>
                    <td>Health check</td>
                    <td>None</td>
                    <td><code>{{"status": "ok"}}</code></td>
                </tr>
                <tr>
                    <td>POST</td>
                    <td><code>/threats/process-video</code></td>
                    <td>Process video file</td>
                    <td>multipart/form-data (video)</td>
                    <td>Detection results + frame IDs</td>
                </tr>
                <tr>
                    <td>POST</td>
                    <td><code>/threats/process-image</code></td>
                    <td>Process image file</td>
                    <td>multipart/form-data (image)</td>
                    <td>Detection results + frame ID</td>
                </tr>
                <tr>
                    <td>GET</td>
                    <td><code>/threats/all</code></td>
                    <td>Get all threats</td>
                    <td>None</td>
                    <td>Array of threat objects</td>
                </tr>
                <tr>
                    <td>GET</td>
                    <td><code>/threats/frame/{{frame_id}}</code></td>
                    <td>Get annotated frame</td>
                    <td>frame_id in URL</td>
                    <td>JPEG image</td>
                </tr>
                <tr>
                    <td>POST</td>
                    <td><code>/detect/weapon</code></td>
                    <td>Detect weapons (legacy)</td>
                    <td>multipart/form-data (image)</td>
                    <td>Detection boxes</td>
                </tr>
                <tr>
                    <td>POST</td>
                    <td><code>/detect/fire</code></td>
                    <td>Detect fire (legacy)</td>
                    <td>multipart/form-data (image)</td>
                    <td>Detection boxes</td>
                </tr>
            </tbody>
        </table>

        <h2>6.2 Request/Response Examples</h2>
        
        <h3>POST /threats/process-video Request:</h3>
        <pre><code>Content-Type: multipart/form-data
Body: video file (MP4, AVI, MOV, etc.)</code></pre>

        <h3>POST /threats/process-video Response:</h3>
        <pre><code>{{
  "status": "processed",
  "has_weapon": true,
  "detections": [
    {{
      "x1": 100.5,
      "y1": 200.3,
      "x2": 300.7,
      "y2": 400.9,
      "confidence": 0.85,
      "class_name": "knife",
      "frame_number": 120,
      "timestamp": 5.0,
      "frame_image_id": "507f1f77bcf86cd799439011"
    }}
  ],
  "annotated_frame_ids": [
    {{
      "frame_id": "507f1f77bcf86cd799439011",
      "frame_number": 120,
      "timestamp": 5.0
    }}
  ],
  "total_frames": 600,
  "processed_frames": 150,
  "video_fps": 30.0,
  "extraction_fps": 4
}}</code></pre>
    </div>

    <!-- 7. Database Schema -->
    <div class="page-break" id="database-schema">
        <h1>7. Database Schema</h1>
        
        <h2>7.1 MongoDB Collections</h2>
        <ul>
            <li><strong>Database:</strong> <code>threat_detection</code></li>
            <li><strong>Main Collection:</strong> <code>threat_detections</code></li>
        </ul>

        <h2>7.2 Threat Detection Document Schema</h2>
        <table>
            <thead>
                <tr>
                    <th>Field</th>
                    <th>Type</th>
                    <th>Description</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><code>_id</code></td>
                    <td>ObjectId</td>
                    <td>MongoDB document ID</td>
                </tr>
                <tr>
                    <td><code>timestamp</code></td>
                    <td>DateTime</td>
                    <td>When threat was detected/created</td>
                </tr>
                <tr>
                    <td><code>source</code></td>
                    <td>String</td>
                    <td>Source: 'video_upload', 'image_upload', 'manual_input'</td>
                </tr>
                <tr>
                    <td><code>threat_description</code></td>
                    <td>String</td>
                    <td>Description of threat (for manual inputs)</td>
                </tr>
                <tr>
                    <td><code>type</code></td>
                    <td>String</td>
                    <td>Type: 'manual' (for manual/video/image inputs)</td>
                </tr>
                <tr>
                    <td><code>status</code></td>
                    <td>String</td>
                    <td>Status: 'pending', 'active', 'resolved'</td>
                </tr>
                <tr>
                    <td><code>video_filename</code></td>
                    <td>String</td>
                    <td>Original video filename (if video)</td>
                </tr>
                <tr>
                    <td><code>image_filename</code></td>
                    <td>String</td>
                    <td>Original image filename (if image)</td>
                </tr>
                <tr>
                    <td><code>detections</code></td>
                    <td>Array</td>
                    <td>Array of detection objects with bbox, confidence, class</td>
                </tr>
                <tr>
                    <td><code>annotated_frame_ids</code></td>
                    <td>Array</td>
                    <td>Array of {{"frame_id", "frame_number", "timestamp"}}</td>
                </tr>
                <tr>
                    <td><code>total_frames</code></td>
                    <td>Number</td>
                    <td>Total frames in video (if video)</td>
                </tr>
                <tr>
                    <td><code>processed_frames</code></td>
                    <td>Number</td>
                    <td>Frames processed (if video)</td>
                </tr>
            </tbody>
        </table>

        <h2>7.3 Detection Object Schema</h2>
        <table>
            <thead>
                <tr>
                    <th>Field</th>
                    <th>Type</th>
                    <th>Description</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><code>x1, y1, x2, y2</code></td>
                    <td>Float</td>
                    <td>Bounding box coordinates</td>
                </tr>
                <tr>
                    <td><code>confidence</code></td>
                    <td>Float</td>
                    <td>Detection confidence (0.0-1.0, filtered > 0.7)</td>
                </tr>
                <tr>
                    <td><code>class_name</code></td>
                    <td>String</td>
                    <td>Class name (swapped: gun↔knife)</td>
                </tr>
                <tr>
                    <td><code>class_id</code></td>
                    <td>Integer</td>
                    <td>Original class ID from model</td>
                </tr>
                <tr>
                    <td><code>frame_number</code></td>
                    <td>Integer</td>
                    <td>Frame number in video (0 for images)</td>
                </tr>
                <tr>
                    <td><code>timestamp</code></td>
                    <td>Float</td>
                    <td>Timestamp in seconds</td>
                </tr>
                <tr>
                    <td><code>frame_image_id</code></td>
                    <td>String</td>
                    <td>GridFS file ID for annotated frame</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- 8. ML Integration -->
    <div class="page-break" id="ml-integration">
        <h1>8. Machine Learning Integration</h1>
        
        <h2>8.1 YOLO Model Configuration</h2>
        <ul>
            <li><strong>Model File:</strong> <code>backend/models/weapon_model/best.pt</code></li>
            <li><strong>Framework:</strong> Ultralytics YOLO (YOLOv8/v11)</li>
            <li><strong>Input Size:</strong> 640x640 pixels (auto-resized by YOLO)</li>
            <li><strong>Classes:</strong> gun, knife (with swapping applied)</li>
            <li><strong>Confidence Threshold:</strong> 0.7 (only detections above this are processed)</li>
        </ul>

        <h2>8.2 Detection Pipeline</h2>
        <div class="flow-diagram">
1. <b>Input:</b> Video file or image file
   │
   ▼
2. <b>Preprocessing:</b>
   - Video: Extract frames at 4fps using OpenCV
   - Image: Decode to numpy array
   │
   ▼
3. <b>Inference:</b> Pass frame/image to YOLO model
   │
   ▼
4. <b>Post-processing:</b>
   - Filter detections by confidence > 0.7
   - Swap class names (gun↔knife)
   - Extract bounding box coordinates
   │
   ▼
5. <b>Annotation:</b> Draw bounding boxes on frames
   │
   ▼
6. <b>Storage:</b> Save annotated frames to GridFS
   │
   ▼
7. <b>Database:</b> Save threat records to MongoDB
        </div>

        <h2>8.3 Class Name Swapping</h2>
        <p>
            Due to training data labeling errors, the model's predictions are swapped:
        </p>
        <ul>
            <li>Model predicts 'gun' → System displays 'knife'</li>
            <li>Model predicts 'knife' → System displays 'gun'</li>
        </ul>
        <p>This is handled in the WeaponModel class using <code>SWAP_MAP</code> constant.</p>
    </div>

    <!-- 9. Component Details -->
    <div class="page-break" id="component-details">
        <h1>9. Component Details</h1>
        
        <h2>9.1 Backend Component Flow</h2>
        <div class="flow-diagram">
<b>Video Processing Flow:</b>

1. User uploads video → ThreatInput.jsx
   │
   ▼
2. POST /threats/process-video → threats.py
   │
   ▼
3. Save video to temp file
   │
   ▼
4. weapon_model.process_video() → weapon_model.py
   │
   ▼
5. OpenCV extracts frames at 4fps
   │
   ▼
6. For each frame:
   a. weapon_model.predict_frame() → YOLO inference
   b. Filter confidence > 0.7
   c. Swap class names
   d. Draw bounding boxes
   e. Save annotated frame to GridFS
   │
   ▼
7. Save threat record to MongoDB
   │
   ▼
8. Return response to frontend
        </div>

        <h2>9.2 Frontend Component Communication</h2>
        <p><strong>State Management:</strong></p>
        <ul>
            <li><code>HomeDashboard.jsx</code> maintains <code>submittedThreat</code> state</li>
            <li><code>ThreatInput</code> calls <code>onThreatSubmit()</code> with detection results</li>
            <li><code>DetectionOutput</code> receives <code>threat</code> prop and displays results</li>
            <li><code>ThreatLogPreview</code> and <code>ThreatLogs</code> fetch from <code>/threats/all</code> independently</li>
        </ul>
        
        <p><strong>API Communication:</strong></p>
        <ul>
            <li>All API calls go through <code>utils/api.js</code></li>
            <li><code>apiFetch()</code> handles errors and backend offline detection</li>
            <li><code>API_BASE_URL</code>: <code>http://localhost:8000</code> (configurable via env)</li>
        </ul>
    </div>

    <!-- 10. Deployment -->
    <div class="page-break" id="deployment">
        <h1>10. Deployment & Configuration</h1>
        
        <h2>10.1 Backend Setup</h2>
        <p><strong>Requirements:</strong></p>
        <ul>
            <li>Python 3.8+</li>
            <li>MongoDB running on localhost:27017</li>
            <li>YOLO model file at <code>backend/models/weapon_model/best.pt</code></li>
        </ul>
        
        <p><strong>Installation:</strong></p>
        <pre><code>pip install fastapi uvicorn ultralytics opencv-python numpy pymongo gridfs pydantic</code></pre>
        
        <p><strong>Run Server:</strong></p>
        <pre><code>cd backend
uvicorn main:app --reload --port 8000</code></pre>

        <h2>10.2 Frontend Setup</h2>
        <p><strong>Requirements:</strong></p>
        <ul>
            <li>Node.js 16+</li>
            <li>npm or yarn</li>
        </ul>
        
        <p><strong>Installation:</strong></p>
        <pre><code>cd frontend/frontend-vite
npm install</code></pre>
        
        <p><strong>Run Development Server:</strong></p>
        <pre><code>npm run dev
(Runs on http://localhost:5173)</code></pre>

        <h2>10.3 Environment Configuration</h2>
        <ul>
            <li><strong>Backend Port:</strong> 8000 (configurable in uvicorn command)</li>
            <li><strong>Frontend Port:</strong> 5173 (configurable in vite.config.js)</li>
            <li><strong>MongoDB:</strong> <code>mongodb://localhost:27017/threat_detection</code></li>
            <li><strong>API URL:</strong> Set <code>VITE_API_URL</code> in frontend .env file (defaults to http://localhost:8000)</li>
        </ul>

        <h2>10.4 Key Configuration Constants</h2>
        <p><strong>Backend (weapon_model.py):</strong></p>
        <ul>
            <li><code>CONFIDENCE_THRESHOLD = 0.7</code></li>
            <li><code>SWAP_MAP = {{"gun": "knife", "knife": "gun"}}</code></li>
            <li>Frame extraction: 4fps (in <code>process_video()</code>)</li>
        </ul>
        
        <p><strong>Frontend (api.js):</strong></p>
        <ul>
            <li><code>API_BASE_URL = 'http://localhost:8000'</code> (or from env)</li>
        </ul>
    </div>

    <!-- Conclusion -->
    <div class="page-break">
        <h1>Conclusion</h1>
        <p>
            The MAJOR Threat Detection System is a modern, full-stack application combining 
            deep learning with a responsive web interface. The architecture separates concerns 
            clearly between frontend presentation, backend processing, and database storage. 
            The system is designed for scalability and maintainability, with clear API contracts 
            and modular component design.
        </p>
        <p>
            Key strengths of the system include:
        </p>
        <ul>
            <li>High-confidence detection filtering (only > 0.7 confidence)</li>
            <li>Efficient frame processing at 4fps</li>
            <li>Automatic class name correction (gun↔knife swap)</li>
            <li>Comprehensive threat logging with annotated images</li>
            <li>Modern React frontend with dark mode tactical design</li>
            <li>Scalable MongoDB + GridFS storage solution</li>
        </ul>
        <p>
            For questions or issues, refer to the codebase documentation or contact the 
            development team.
        </p>
    </div>

</body>
</html>"""
    
    # Save HTML file
    filename = "MAJOR_Threat_Detection_Technical_Documentation.html"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"HTML file created successfully: {filename}")
    print(f"\nTo convert to PDF, you can:")
    print(f"1. Open the HTML file in Chrome/Edge")
    print(f"2. Press Ctrl+P → Save as PDF")
    print(f"\nOr run this command if Chrome is installed:")
    print(f'chrome --headless --disable-gpu --print-to-pdf="MAJOR_Threat_Detection_Technical_Documentation.pdf" "{filename}"')
    print(f"\nOr use your existing generate_pdf.bat script (modify it to point to this HTML file)")
    
    return filename

if __name__ == "__main__":
    create_technical_documentation_html()

