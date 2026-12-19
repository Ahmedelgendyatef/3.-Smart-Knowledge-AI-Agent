from app.rag.document_loader import load_document
from app.rag.text_splitter import split_documents
from app.rag.vector_store import get_vector_store


def index_document(file_path: str):

    documents = load_document(file_path)

    chunks = split_documents(documents)

    vector_store = get_vector_store()

    vector_store.add_documents(chunks)

    return len(chunks)


def search_documents(query: str, k: int = 3):

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results
