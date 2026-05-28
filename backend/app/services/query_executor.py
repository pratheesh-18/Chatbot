from sqlalchemy import text
from sqlalchemy.orm import Session
from app.services.sql_validator import validate_sql_is_safe

def execute_user_query(db: Session, sql: str, user_id: int) -> list:
    """
    Validates and executes the AI generated SQL using the authenticated user_id.
    """
    
    validate_sql_is_safe(sql)
    
    
    result = db.execute(text(sql), {"user_id": user_id})
    
    columns = result.keys()
    rows = result.fetchall()
    
    output = [dict(zip(columns, row)) for row in rows]
    
    return output
