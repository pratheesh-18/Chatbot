from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.external_generator import external_answer

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

@router.post("/externalChat")
def chat(data: ChatRequest):

    answer = external_answer(
        data.question
    )

    return {
        "text": answer,
        "sender":"bot"
    }