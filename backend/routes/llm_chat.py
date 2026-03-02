from fastapi import APIRouter

router = APIRouter(prefix="/chat", tags=["LLM"])

@router.post("/")
async def ask_ai(query: str):
    return {"reply": "LLM not connected yet"}
