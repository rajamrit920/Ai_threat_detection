"""
Generate Technical Documentation PDF for MAJOR Threat Detection System
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from datetime import datetime
import os

def create_technical_documentation():
    """Create comprehensive technical documentation PDF"""
    
    # Create PDF document
    filename = "MAJOR_Threat_Detection_Technical_Documentation.pdf"
    doc = SimpleDocTemplate(filename, pagesize=letter,
                          rightMargin=72, leftMargin=72,
                          topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    story = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a237e'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#283593'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#3949ab'),
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )
    
    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Code'],
        fontSize=9,
        fontName='Courier',
        leftIndent=20,
        rightIndent=20,
        backColor=colors.HexColor('#f5f5f5'),
        borderColor=colors.HexColor('#cccccc'),
        borderWidth=1,
        borderPadding=5
    )
    
    normal_style = styles['Normal']
    normal_style.fontSize = 11
    normal_style.leading = 14
    
    # Title Page
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("MAJOR Threat Detection System", title_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Technical Documentation", styles['Title']))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')}", styles['Normal']))
    story.append(PageBreak())
    
    # Table of Contents
    story.append(Paragraph("Table of Contents", heading1_style))
    toc_items = [
        "1. Executive Summary",
        "2. Technology Stack",
        "3. System Architecture",
        "4. Backend Architecture",
        "5. Frontend Architecture",
        "6. Data Flow & API Endpoints",
        "7. Database Schema",
        "8. Machine Learning Integration",
        "9. Component Details",
        "10. Deployment & Configuration"
    ]
    for item in toc_items:
        story.append(Paragraph(item, normal_style))
        story.append(Spacer(1, 0.1*inch))
    story.append(PageBreak())
    
    # 1. Executive Summary
    story.append(Paragraph("1. Executive Summary", heading1_style))
    story.append(Paragraph(
        "The MAJOR Threat Detection System is a comprehensive security solution that uses "
        "deep learning (YOLO) to detect weapons in images and videos. The system features "
        "a modern React-based frontend with a tactical HUD design and a FastAPI backend "
        "that processes media files, extracts frames, and performs real-time weapon detection.",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("<b>Key Features:</b>", normal_style))
    features = [
        "• Video and image upload with weapon detection",
        "• Frame extraction at 4fps from video files",
        "• Confidence threshold filtering (>0.7)",
        "• Annotated frame storage with bounding boxes",
        "• Real-time threat logging and visualization",
        "• MongoDB database for threat persistence",
        "• GridFS for image storage",
        "• Class name swapping (gun↔knife correction)"
    ]
    for feature in features:
        story.append(Paragraph(feature, normal_style))
    story.append(PageBreak())
    
    # 2. Technology Stack
    story.append(Paragraph("2. Technology Stack", heading1_style))
    
    story.append(Paragraph("2.1 Frontend Stack", heading2_style))
    frontend_stack = [
        ["Technology", "Version/Package", "Purpose"],
        ["React", "19.2.1", "UI Framework"],
        ["React Router DOM", "7.10.0", "Client-side routing"],
        ["Vite", "7.2.4", "Build tool & dev server"],
        ["TypeScript", "5.9.3", "Type safety"],
        ["Material-UI", "7.3.5", "UI components"],
        ["React Icons", "5.5.0", "Icon library"],
        ["Framer Motion", "12.23.25", "Animations"],
        ["Axios", "1.13.2", "HTTP client"]
    ]
    frontend_table = Table(frontend_stack, colWidths=[2*inch, 2*inch, 3*inch])
    frontend_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
    ]))
    story.append(frontend_table)
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("2.2 Backend Stack", heading2_style))
    backend_stack = [
        ["Technology", "Purpose"],
        ["Python 3.x", "Programming language"],
        ["FastAPI", "Web framework & API"],
        ["Uvicorn", "ASGI server"],
        ["Ultralytics YOLO", "Object detection model"],
        ["OpenCV (cv2)", "Image/video processing"],
        ["NumPy", "Numerical operations"],
        ["PyMongo", "MongoDB driver"],
        ["GridFS", "Large file storage"],
        ["Pydantic", "Data validation"]
    ]
    backend_table = Table(backend_stack, colWidths=[2.5*inch, 4.5*inch])
    backend_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
    ]))
    story.append(backend_table)
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("2.3 Database & Storage", heading2_style))
    story.append(Paragraph(
        "• <b>MongoDB:</b> NoSQL database for threat records and metadata<br/>"
        "• <b>GridFS:</b> File storage system for annotated images and frames<br/>"
        "• <b>Collections:</b> threat_detections (main collection)",
        normal_style
    ))
    story.append(PageBreak())
    
    # 3. System Architecture
    story.append(Paragraph("3. System Architecture", heading1_style))
    story.append(Paragraph(
        "The system follows a client-server architecture with clear separation between "
        "frontend presentation and backend processing.",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("3.1 High-Level Architecture", heading2_style))
    arch_text = """
    <b>Frontend (React + Vite)</b><br/>
    • Runs on: http://localhost:5173<br/>
    • Handles user interface, file uploads, and visualization<br/>
    • Communicates with backend via REST API<br/><br/>
    
    <b>Backend (FastAPI + Python)</b><br/>
    • Runs on: http://localhost:8000<br/>
    • Processes images/videos, runs ML inference<br/>
    • Manages database operations<br/><br/>
    
    <b>Database (MongoDB)</b><br/>
    • Runs on: mongodb://localhost:27017<br/>
    • Stores threat records and metadata<br/>
    • GridFS stores annotated images<br/><br/>
    
    <b>ML Model (YOLO)</b><br/>
    • Model file: backend/models/weapon_model/best.pt<br/>
    • Processes frames at 4fps<br/>
    • Confidence threshold: 0.7
    """
    story.append(Paragraph(arch_text, normal_style))
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("3.2 Data Flow Diagram", heading2_style))
    flow_text = """
    <b>Video/Image Upload Flow:</b><br/>
    1. User uploads file via ThreatInput component<br/>
    2. Frontend sends POST request to /threats/process-video or /threats/process-image<br/>
    3. Backend saves file temporarily<br/>
    4. For videos: Extract frames at 4fps using OpenCV<br/>
    5. Each frame/image passed to YOLO model (best.pt)<br/>
    6. Model returns detections (filtered by confidence > 0.7)<br/>
    7. Bounding boxes drawn on frames with swapped class names<br/>
    8. Annotated frames saved to GridFS<br/>
    9. Threat records saved to MongoDB<br/>
    10. Response sent back to frontend with detection results<br/>
    11. Frontend displays results in DetectionOutput component<br/>
    12. Threat Logs page fetches all threats from /threats/all
    """
    story.append(Paragraph(flow_text, normal_style))
    story.append(PageBreak())
    
    # 4. Backend Architecture
    story.append(Paragraph("4. Backend Architecture", heading1_style))
    
    story.append(Paragraph("4.1 Directory Structure", heading2_style))
    backend_structure = """
    backend/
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
            └── best.pt            # Trained YOLO model file
    """
    story.append(Paragraph(f"<pre>{backend_structure}</pre>", code_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("4.2 Core Backend Components", heading2_style))
    
    story.append(Paragraph("<b>main.py</b>", normal_style))
    story.append(Paragraph(
        "• FastAPI application initialization<br/>"
        "• CORS middleware configuration<br/>"
        "• Route registration (detect, threats, llm)<br/>"
        "• Health check endpoint (/health)",
        normal_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>weapon_model.py (WeaponModel Class)</b>", normal_style))
    story.append(Paragraph(
        "• <b>__init__():</b> Loads YOLO model, builds class swap mapping<br/>"
        "• <b>predict(file):</b> Processes single image file<br/>"
        "• <b>predict_frame(frame):</b> Processes numpy array frame (filters confidence > 0.7)<br/>"
        "• <b>draw_bounding_boxes():</b> Draws bounding boxes on frames<br/>"
        "• <b>process_video():</b> Extracts frames at 4fps, processes each frame<br/>"
        "• <b>swap_class_name():</b> Swaps gun↔knife class names<br/>"
        "• <b>CONFIDENCE_THRESHOLD:</b> 0.7 (only detections above this are processed)",
        normal_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>threats.py (API Routes)</b>", normal_style))
    story.append(Paragraph(
        "• <b>POST /threats/process-video:</b> Upload video, extract frames, detect weapons<br/>"
        "• <b>POST /threats/process-image:</b> Upload image, detect weapons<br/>"
        "• <b>GET /threats/all:</b> Retrieve all threat records from MongoDB<br/>"
        "• <b>GET /threats/frame/{frame_id}:</b> Retrieve annotated frame image from GridFS",
        normal_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>db.py (Database Operations)</b>", normal_style))
    story.append(Paragraph(
        "• <b>MongoDB Connection:</b> mongodb://localhost:27017/threat_detection<br/>"
        "• <b>save_frame_to_gridfs():</b> Stores images in GridFS, returns file_id<br/>"
        "• <b>get_frame_from_gridfs():</b> Retrieves images from GridFS by file_id",
        normal_style
    ))
    story.append(PageBreak())
    
    # 5. Frontend Architecture
    story.append(Paragraph("5. Frontend Architecture", heading1_style))
    
    story.append(Paragraph("5.1 Directory Structure", heading2_style))
    frontend_structure = """
    frontend/frontend-vite/
    ├── src/
    │   ├── App.jsx                # Main app, React Router setup
    │   ├── main.tsx               # Entry point
    │   ├── pages/
    │   │   ├── LoginPage.jsx      # Login interface
    │   │   ├── HomeDashboard.jsx  # Main dashboard
    │   │   ├── ThreatLogs.jsx     # Full threat logs page
    │   │   ├── LLMHistory.jsx     # LLM chat history
    │   │   └── Settings.jsx       # System settings
    │   ├── components/
    │   │   ├── Sidebar.jsx        # Navigation sidebar
    │   │   ├── ThreatInput.jsx     # Video/image upload component
    │   │   ├── DetectionOutput.jsx # Detection results display
    │   │   ├── StatusPanel.jsx    # System status indicators
    │   │   ├── ThreatLogPreview.jsx # Recent threats preview
    │   │   └── LLMExplanationBox.jsx # LLM input/output
    │   ├── utils/
    │   │   └── api.js             # API utility functions
    │   └── styles/
    │       ├── dashboard.css      # Main dashboard styles
    │       ├── ThreatInput.css    # Upload component styles
    │       └── [other CSS files]
    └── package.json               # Dependencies
    """
    story.append(Paragraph(f"<pre>{frontend_structure}</pre>", code_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("5.2 Component Hierarchy", heading2_style))
    component_hierarchy = """
    App.jsx (React Router)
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
    └── Settings.jsx
    """
    story.append(Paragraph(f"<pre>{component_hierarchy}</pre>", code_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("5.3 Key Frontend Components", heading2_style))
    
    story.append(Paragraph("<b>ThreatInput.jsx</b>", normal_style))
    story.append(Paragraph(
        "• Accepts video and image files<br/>"
        "• Shows file preview<br/>"
        "• Uploads to /threats/process-video or /threats/process-image<br/>"
        "• Calls onThreatSubmit callback with results",
        normal_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>DetectionOutput.jsx</b>", normal_style))
    story.append(Paragraph(
        "• Displays detection results with radar animation<br/>"
        "• Shows alert banner when weapons detected<br/>"
        "• Lists detections grouped by class<br/>"
        "• Displays confidence scores and frame information",
        normal_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>ThreatLogs.jsx</b>", normal_style))
    story.append(Paragraph(
        "• Fetches all threats from /threats/all<br/>"
        "• Displays annotated frame images<br/>"
        "• Shows threat details, timestamps, confidence<br/>"
        "• Auto-refreshes every 5 seconds",
        normal_style
    ))
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>api.js (Utility)</b>", normal_style))
    story.append(Paragraph(
        "• Centralized API configuration (API_BASE_URL)<br/>"
        "• apiFetch() function with error handling<br/>"
        "• Detects backend offline status<br/>"
        "• Handles connection errors gracefully",
        normal_style
    ))
    story.append(PageBreak())
    
    # 6. Data Flow & API Endpoints
    story.append(Paragraph("6. Data Flow & API Endpoints", heading1_style))
    
    story.append(Paragraph("6.1 Complete API Endpoint List", heading2_style))
    api_endpoints = [
        ["Method", "Endpoint", "Purpose", "Request", "Response"],
        ["GET", "/health", "Health check", "None", "{status: 'ok'}"],
        ["POST", "/threats/process-video", "Process video file", "multipart/form-data (video)", "Detection results + frame IDs"],
        ["POST", "/threats/process-image", "Process image file", "multipart/form-data (image)", "Detection results + frame ID"],
        ["GET", "/threats/all", "Get all threats", "None", "Array of threat objects"],
        ["GET", "/threats/frame/{frame_id}", "Get annotated frame", "frame_id in URL", "JPEG image"],
        ["POST", "/detect/weapon", "Detect weapons (legacy)", "multipart/form-data (image)", "Detection boxes"],
        ["POST", "/detect/fire", "Detect fire (legacy)", "multipart/form-data (image)", "Detection boxes"],
        ["POST", "/detect/realtime", "Real-time detection", "multipart/form-data (image)", "Detection boxes"]
    ]
    api_table = Table(api_endpoints, colWidths=[0.8*inch, 2.2*inch, 2*inch, 1.5*inch, 1.5*inch])
    api_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
        ('FONTSIZE', (0, 1), (-1, -1), 8)
    ]))
    story.append(api_table)
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("6.2 Request/Response Examples", heading2_style))
    
    story.append(Paragraph("<b>POST /threats/process-video Request:</b>", normal_style))
    story.append(Paragraph(
        "Content-Type: multipart/form-data<br/>"
        "Body: video file (MP4, AVI, MOV, etc.)",
        code_style
    ))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("<b>POST /threats/process-video Response:</b>", normal_style))
    response_example = """{
  "status": "processed",
  "has_weapon": true,
  "detections": [
    {
      "x1": 100.5,
      "y1": 200.3,
      "x2": 300.7,
      "y2": 400.9,
      "confidence": 0.85,
      "class_name": "knife",
      "frame_number": 120,
      "timestamp": 5.0,
      "frame_image_id": "507f1f77bcf86cd799439011"
    }
  ],
  "annotated_frame_ids": [
    {
      "frame_id": "507f1f77bcf86cd799439011",
      "frame_number": 120,
      "timestamp": 5.0
    }
  ],
  "total_frames": 600,
  "processed_frames": 150,
  "video_fps": 30.0,
  "extraction_fps": 4
}"""
    story.append(Paragraph(f"<pre>{response_example}</pre>", code_style))
    story.append(PageBreak())
    
    # 7. Database Schema
    story.append(Paragraph("7. Database Schema", heading1_style))
    
    story.append(Paragraph("7.1 MongoDB Collections", heading2_style))
    story.append(Paragraph(
        "<b>Database:</b> threat_detection<br/>"
        "<b>Main Collection:</b> threat_detections",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("7.2 Threat Detection Document Schema", heading2_style))
    schema_fields = [
        ["Field", "Type", "Description"],
        ["_id", "ObjectId", "MongoDB document ID"],
        ["timestamp", "DateTime", "When threat was detected/created"],
        ["source", "String", "Source: 'video_upload', 'image_upload', 'manual_input'"],
        ["threat_description", "String", "Description of threat (for manual inputs)"],
        ["type", "String", "Type: 'manual' (for manual/video/image inputs)"],
        ["status", "String", "Status: 'pending', 'active', 'resolved'"],
        ["video_filename", "String", "Original video filename (if video)"],
        ["image_filename", "String", "Original image filename (if image)"],
        ["detections", "Array", "Array of detection objects with bbox, confidence, class"],
        ["annotated_frame_ids", "Array", "Array of {frame_id, frame_number, timestamp}"],
        ["total_frames", "Number", "Total frames in video (if video)"],
        ["processed_frames", "Number", "Frames processed (if video)"]
    ]
    schema_table = Table(schema_fields, colWidths=[2*inch, 1.5*inch, 3.5*inch])
    schema_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
    ]))
    story.append(schema_table)
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("7.3 Detection Object Schema", heading2_style))
    detection_fields = [
        ["Field", "Type", "Description"],
        ["x1, y1, x2, y2", "Float", "Bounding box coordinates"],
        ["confidence", "Float", "Detection confidence (0.0-1.0, filtered > 0.7)"],
        ["class_name", "String", "Class name (swapped: gun↔knife)"],
        ["class_id", "Integer", "Original class ID from model"],
        ["frame_number", "Integer", "Frame number in video (0 for images)"],
        ["timestamp", "Float", "Timestamp in seconds"],
        ["frame_image_id", "String", "GridFS file ID for annotated frame"]
    ]
    det_table = Table(detection_fields, colWidths=[2*inch, 1.5*inch, 3.5*inch])
    det_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
    ]))
    story.append(det_table)
    story.append(PageBreak())
    
    # 8. Machine Learning Integration
    story.append(Paragraph("8. Machine Learning Integration", heading1_style))
    
    story.append(Paragraph("8.1 YOLO Model Configuration", heading2_style))
    story.append(Paragraph(
        "• <b>Model File:</b> backend/models/weapon_model/best.pt<br/>"
        "• <b>Framework:</b> Ultralytics YOLO (YOLOv8/v11)<br/>"
        "• <b>Input Size:</b> 640x640 pixels (auto-resized by YOLO)<br/>"
        "• <b>Classes:</b> gun, knife (with swapping applied)<br/>"
        "• <b>Confidence Threshold:</b> 0.7 (only detections above this are processed)",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("8.2 Detection Pipeline", heading2_style))
    pipeline_steps = """
    1. <b>Input:</b> Video file or image file
    2. <b>Preprocessing:</b> 
       - Video: Extract frames at 4fps using OpenCV
       - Image: Decode to numpy array
    3. <b>Inference:</b> Pass frame/image to YOLO model
    4. <b>Post-processing:</b>
       - Filter detections by confidence > 0.7
       - Swap class names (gun↔knife)
       - Extract bounding box coordinates
    5. <b>Annotation:</b> Draw bounding boxes on frames
    6. <b>Storage:</b> Save annotated frames to GridFS
    7. <b>Database:</b> Save threat records to MongoDB
    """
    story.append(Paragraph(pipeline_steps, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("8.3 Class Name Swapping", heading2_style))
    story.append(Paragraph(
        "Due to training data labeling errors, the model's predictions are swapped:<br/>"
        "• Model predicts 'gun' → System displays 'knife'<br/>"
        "• Model predicts 'knife' → System displays 'gun'<br/><br/>"
        "This is handled in the WeaponModel class using SWAP_MAP constant.",
        normal_style
    ))
    story.append(PageBreak())
    
    # 9. Component Details
    story.append(Paragraph("9. Component Details", heading1_style))
    
    story.append(Paragraph("9.1 Backend Component Flow", heading2_style))
    backend_flow = """
    <b>Video Processing Flow:</b><br/>
    1. User uploads video → ThreatInput.jsx
    2. POST /threats/process-video → threats.py
    3. Save video to temp file
    4. weapon_model.process_video() → weapon_model.py
    5. OpenCV extracts frames at 4fps
    6. For each frame:
       a. weapon_model.predict_frame() → YOLO inference
       b. Filter confidence > 0.7
       c. Swap class names
       d. Draw bounding boxes
       e. Save annotated frame to GridFS
    7. Save threat record to MongoDB
    8. Return response to frontend
    """
    story.append(Paragraph(backend_flow, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("9.2 Frontend Component Communication", heading2_style))
    frontend_flow = """
    <b>State Management:</b><br/>
    • HomeDashboard.jsx maintains submittedThreat state
    • ThreatInput calls onThreatSubmit() with detection results
    • DetectionOutput receives threat prop and displays results
    • ThreatLogPreview and ThreatLogs fetch from /threats/all independently
    
    <b>API Communication:</b><br/>
    • All API calls go through utils/api.js
    • apiFetch() handles errors and backend offline detection
    • API_BASE_URL: http://localhost:8000 (configurable via env)
    """
    story.append(Paragraph(frontend_flow, normal_style))
    story.append(PageBreak())
    
    # 10. Deployment & Configuration
    story.append(Paragraph("10. Deployment & Configuration", heading1_style))
    
    story.append(Paragraph("10.1 Backend Setup", heading2_style))
    backend_setup = """
    <b>Requirements:</b><br/>
    • Python 3.8+<br/>
    • MongoDB running on localhost:27017<br/>
    • YOLO model file at backend/models/weapon_model/best.pt<br/><br/>
    
    <b>Installation:</b><br/>
    pip install fastapi uvicorn ultralytics opencv-python numpy pymongo gridfs pydantic<br/><br/>
    
    <b>Run Server:</b><br/>
    cd backend<br/>
    uvicorn main:app --reload --port 8000
    """
    story.append(Paragraph(backend_setup, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("10.2 Frontend Setup", heading2_style))
    frontend_setup = """
    <b>Requirements:</b><br/>
    • Node.js 16+<br/>
    • npm or yarn<br/><br/>
    
    <b>Installation:</b><br/>
    cd frontend/frontend-vite<br/>
    npm install<br/><br/>
    
    <b>Run Development Server:</b><br/>
    npm run dev<br/>
    (Runs on http://localhost:5173)
    """
    story.append(Paragraph(frontend_setup, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("10.3 Environment Configuration", heading2_style))
    story.append(Paragraph(
        "• <b>Backend Port:</b> 8000 (configurable in uvicorn command)<br/>"
        "• <b>Frontend Port:</b> 5173 (configurable in vite.config.js)<br/>"
        "• <b>MongoDB:</b> mongodb://localhost:27017/threat_detection<br/>"
        "• <b>API URL:</b> Set VITE_API_URL in frontend .env file (defaults to http://localhost:8000)",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("10.4 Key Configuration Constants", heading2_style))
    config_constants = """
    <b>Backend (weapon_model.py):</b><br/>
    • CONFIDENCE_THRESHOLD = 0.7<br/>
    • SWAP_MAP = {"gun": "knife", "knife": "gun"}<br/>
    • Frame extraction: 4fps (in process_video())<br/><br/>
    
    <b>Frontend (api.js):</b><br/>
    • API_BASE_URL = 'http://localhost:8000' (or from env)
    """
    story.append(Paragraph(config_constants, normal_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Conclusion
    story.append(Paragraph("Conclusion", heading1_style))
    story.append(Paragraph(
        "The MAJOR Threat Detection System is a modern, full-stack application combining "
        "deep learning with a responsive web interface. The architecture separates concerns "
        "clearly between frontend presentation, backend processing, and database storage. "
        "The system is designed for scalability and maintainability, with clear API contracts "
        "and modular component design.",
        normal_style
    ))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(
        "For questions or issues, refer to the codebase documentation or contact the "
        "development team.",
        normal_style
    ))
    
    # Build PDF
    doc.build(story)
    print(f"PDF generated successfully: {filename}")
    return filename

if __name__ == "__main__":
    try:
        create_technical_documentation()
    except ImportError:
        print("Error: reportlab library not installed.")
        print("Please install it using: pip install reportlab")
    except Exception as e:
        print(f"Error generating PDF: {e}")





