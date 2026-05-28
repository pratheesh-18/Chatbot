from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_answer(context, question):

    prompt = f"""
   You are an intelligent RAG AI assistant.

Your task is to answer the user's question ONLY using the provided context.

Instructions:

1. Read the context carefully.
2. Answer only from context when possible
3. If partial information exists, provide the available details
4. Explain in a detailed and structured manner
5.If the answer is not available in the context, reply:
  "I could not find the answer in the uploaded documents.can i use external knowledge yes or no ?"
 6.Keep the answer concise and relevant.
7. Use bullet points when needed.
8. use imojis at the beginning of each sentence only the context is available.
9. Do not mention the word "context".

    Context:
    {context}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text