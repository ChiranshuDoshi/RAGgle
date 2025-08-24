# rag_backend.py
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from PyPDF2 import PdfReader
import os

CHROMA_PATH = "chroma_db"

embedding_function = OllamaEmbeddings(model="nomic-embed-text")
llm = Ollama(model="gemma3:1b")

def process_pdf(pdf_file):
    """Extract text from PDF and store in Chroma."""
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_text(text)

    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embedding_function)
    db.add_texts(chunks)

    return db

def query_rag(db, query):
    """Answer a query using the RAG pipeline."""
    docs = db.similarity_search(query, k=3)
    context = "\n".join([d.page_content for d in docs])
    prompt = f"Use the following context to answer:\n\n{context}\n\nQuestion: {query}"
    return llm(prompt)
