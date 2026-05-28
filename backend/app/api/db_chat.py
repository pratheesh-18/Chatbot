from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.auth.dependencies import get_current_user
from app.db.models import Student
from app.ai.sql_generator import generate_sql
from app.services.query_executor import execute_user_query
from app.ai.response_generator import generate_natural_response

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    text: str
    sender: str = "bot"

@router.post("/dbChat", response_model=ChatResponse)
def database_chat(request: ChatRequest, current_user: Student = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    The protected endpoint for database AI queries.
    Only accessible with a valid JWT token.
    """
    try:
      
        sql_query = generate_sql(request.question)
        db_results = execute_user_query(db, sql_query, current_user.student_id)
        if not db_results:
            return {"text": "I could not find the answer in your records.can i use external knowledge yes or no ?", "sender": "bot","found":"false"}

        final_answer = generate_natural_response(request.question, db_results)
        
        return {"text": final_answer, "sender": "bot","found":"true"}
        
    except Exception as e:
        
        print(f"Error in /dbChat: {str(e)}")
       
        return {"text": "I could not find the answer in your records.can i use external knowledge yes or no ?", "sender": "bot","found":"false"}
