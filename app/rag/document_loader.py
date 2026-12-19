
from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document


def load_document(file_path: str) -> list[Document]:

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    file_extension = path.suffix.lower()

    documents = []

    if file_extension == ".pdf":

        reader = PdfReader(str(path))

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            if text.strip():
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": path.name,
                            "page": page_number
                        }
                    )
                )

    elif file_extension == ".txt":

        text = path.read_text(encoding="utf-8")

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": path.name
                    }
                )
            )

    else:
        raise ValueError("Only PDF and TXT files are supported.")

    if not documents:
        raise ValueError("The document is empty or contains no extractable text.")

    return documents
