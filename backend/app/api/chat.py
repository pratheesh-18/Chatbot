from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.pipeline import ask_question

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

@router.post("/chat")
def chat(data: ChatRequest):

    answer = ask_question(
        data.question
    )

    return {
        "text": answer,
        "sender":"bot"
    }