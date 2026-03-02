from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.threats import router as threats_router
from routes.llm_chat import router as llm_router
from routes.detect import router as detect_router

app = FastAPI()

# Configure CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5195", "http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Backend server is running"}

# Include all API routes
app.include_router(detect_router)
app.include_router(threats_router)
app.include_router(llm_router)
