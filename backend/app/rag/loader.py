import os
import pandas as pd

from langchain_core.documents import Document

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
    CSVLoader
)

def load_document(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    try:

        # PDF
        if extension == ".pdf":
            loader = PyPDFLoader(file_path)
            documents = loader.load()

        # DOCX
        elif extension == ".docx":
            loader = Docx2txtLoader(file_path)
            documents = loader.load()

        # TXT
        elif extension == ".txt":
            loader = TextLoader(file_path, encoding="utf-8")
            documents = loader.load()

        # CSV
        elif extension == ".csv":
            loader = CSVLoader(file_path)
            documents = loader.load()

        # Excel
        elif extension in [".xlsx", ".xls"]:

            df = pd.read_excel(file_path)

            text = df.to_string(index=False)

            documents = [
                Document(page_content=text)
            ]

        else:
            raise ValueError(f"Unsupported file type: {extension}")

        if not documents:
            raise ValueError("No content found")

        print(f"Loaded {len(documents)} documents")

        return documents

    except Exception as e:
        print("Document Loading Error:", str(e))
        raise Exception(f"Failed to load document: {str(e)}")