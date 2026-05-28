from fastapi import APIRouter, UploadFile, File
from app.rag.loader import load_document
from app.rag.splitter import split_documents
from app.rag.vectorstore import create_vectorStore



router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    

    path = f"uploads/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    documents = load_document(path)
    chunks = split_documents(documents)
    create_vectorStore(chunks)

    return {
        "filename": file.filename
    }