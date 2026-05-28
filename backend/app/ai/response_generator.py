import os
import json
from google import genai
from dotenv import load_dotenv
from app.ai.prompts import RESPONSE_PROMPT

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_natural_response(question: str, db_result: list) -> str:

    db_result_str = json.dumps(db_result, indent=2, default=str)
    
    prompt = RESPONSE_PROMPT.format(question=question, db_result=db_result_str)
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text.strip()
