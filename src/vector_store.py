from src.embedding import embedding
from langchain_chroma import Chroma
from langchain_core.documents import Document

def create_vector_store(chunks):
    documents = [
        Document(page_content=chunk) for chunk in chunks
    ]
    db = Chroma.from_documents(documents, embedding)
    return db



