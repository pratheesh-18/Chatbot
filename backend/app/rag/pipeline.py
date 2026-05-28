from app.rag.retriever import get_retriever
from app.rag.generator import generate_answer


GENERAL_RESPONSES = {
    "hi": "Hello 👋 How can I help you today?",
    "hello": "Hi 👋 What would you like to know?",
    "good morning": "Good morning ☀️ How can I assist you?",
    "good afternoon": "Good afternoon 😊",
    "good evening": "Good evening 🌙",
    "how are you": "I'm doing great 😊 How can I help you?",
    "who are you": "I am your AI RAG assistant.",
    "thanks": "You're welcome 😊",
    "thank you": "Happy to help 😊"
}

def ask_question(question):
    question_lower = question.strip().lower()
    if question_lower in GENERAL_RESPONSES:
        
        return GENERAL_RESPONSES[question_lower]
        
   
    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = "\n\n".join([doc.page_content for doc in docs])

    answer = generate_answer(
        context,
        question
    )

    return answer
    