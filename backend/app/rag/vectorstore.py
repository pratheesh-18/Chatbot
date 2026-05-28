from langchain_community.vectorstores import Chroma
from app.rag.embedding import embedding_model

DB_PATH = "chroma_db"

def create_vectorStore(chunks):

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model
    )

    db.add_documents(chunks)

    return db