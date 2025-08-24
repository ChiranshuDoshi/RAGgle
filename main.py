from langchain_community.document_loaders import PyPDFDirectoryLoader
from Config import DATA_PATH
from splitter import split_documents
from langchain.vectorstores.chroma import Chroma
from embedding import get_embedding_function
from langchain.vectorstores.chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.schema.document import Document

CHROMA_PATH="chroma"
DATA_PATH="data"

def load_documents():
    document_loader = PyPDFDirectoryLoader(DATA_PATH)
    return document_loader.load()

doc = load_documents()
lis = split_documents(documents=doc)
print(lis)

db= Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=get_embedding_function()
)

def add_to_chroma(chunks: list[Document]):
    db=Chroma(
        persist_directory=Chroma_Path, embedding_function=get_embedding_function()

    )
    db.add_documents(new_chunks, ids=new_chunk_ids)
    db.persist

def split_documents(documents: list[Document]):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=80,
        length_function=len,
        is_separator_regex=False,
    
    )
    return text_splitter.split_documents(documents)