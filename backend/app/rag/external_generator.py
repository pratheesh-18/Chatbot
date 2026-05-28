from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

from google.genai import types

def external_answer(question):

    prompt = f"""
    You are a helpful AI assistant.

    Answer the question clearly using the search tool.
    

    IMPORTANT:
    - Provide 3 to 4 sources or reference links at the end of your response.
    -Dont give large text give a 5 to 8 line para as they understand and readable easily .to minimize token usage 
    - Format references as plain URLs on new lines so they are easy to extract.

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[{"google_search": {}}]
        )
    )

    return response.text