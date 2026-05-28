from langchain_community.vectorstores import Chroma
from app.rag.embedding import embedding_model

DB_PATH = "chroma_db"

def get_retriever():

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model
    )

    retriever = db.as_retriever(
        search_kwargs={"k": 6}
    )

    return retriever