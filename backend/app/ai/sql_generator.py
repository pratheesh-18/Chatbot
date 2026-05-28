import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from app.ai.prompts import SCHEMA_PROMPT

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_sql(question: str) -> str:
    prompt = f"{SCHEMA_PROMPT}\n\nUser Question: {question}\n\nSQL Query:"
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    sql = response.text.strip()
    
   
    if sql.startswith("```sql"):
        sql = sql[6:]
    if sql.startswith("```"):
        sql = sql[3:]
    if sql.endswith("```"):
        sql = sql[:-3]
        
    return sql.strip()
