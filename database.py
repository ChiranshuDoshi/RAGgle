from get_embedding_function import get_embedding_function
from langchain.vectorstores.chroma import Chroma

def add_to_chroma(chunks: list[Document]):
    db=Chroma(
        persist_directory=Chroma_Path, embedding_function=get_embedding_function()

    )
    db.add_documents(new_chunks, ids=new_chunk_ids)
    db.persist