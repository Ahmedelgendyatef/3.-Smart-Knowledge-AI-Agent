
from langchain.tools import tool
from app.rag.retriever import search_documents


@tool
def search_knowledge_base(query: str) -> str:
    """Search the uploaded documents for information relevant to the user's question."""

    documents = search_documents(query, k=3)

    if not documents:
        return "No relevant information was found in the uploaded documents."

    results = []

    for document in documents:
        source = document.metadata.get("source", "Unknown")
        page = document.metadata.get("page", "N/A")

        results.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}"
        )

    return "\n\n".join(results)
