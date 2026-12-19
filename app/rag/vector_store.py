from langchain_chroma import Chroma
from app.rag.embeddings import get_embeddings


def get_vector_store():

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="smart_knowledge",
        embedding_function=embeddings,
        persist_directory="./data/chroma_db"
    )

    return vector_store
