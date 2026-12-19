
# Smart Knowledge AI Agent

An intelligent document assistant that allows users to upload PDF and TXT files and ask questions about their content.

## Features

- Upload PDF and TXT documents.
- Extract and split document text into chunks.
- Generate embeddings using Hugging Face.
- Store and retrieve document embeddings using ChromaDB.
- Answer questions using Retrieval-Augmented Generation (RAG).
- AI Agent with LangChain tool calling.
- Conversation memory.
- Display document sources with answers.
- Local LLM inference using Ollama and Qwen 2.5.
- FastAPI backend and Streamlit frontend.

## Technologies

- Python 3.13
- LangChain
- LangGraph
- Ollama
- Qwen 2.5 7B Instruct
- Hugging Face Sentence Transformers
- ChromaDB
- FastAPI
- Streamlit

## Requirements

- Python 3.13
- Ollama
- Git (optional)

## Installation

1. Clone or download the project.
2. Install Ollama and download the model:

```bash
ollama pull qwen2.5:7b-instruct
```

3. Install uv:

```bash
pip install uv
```

4. Install project dependencies:

```bash
uv sync
```

## Run the Application

Run the following file from the project folder:

```text
run_project.bat
```

Or start the backend:

```bash
uv run uvicorn app.main:app --reload --reload-dir app
```

Start the frontend in another terminal:

```bash
uv run streamlit run frontend/app.py
```

## How It Works

1. The user uploads a PDF or TXT document.
2. The system extracts the document text.
3. Text is divided into smaller chunks.
4. Hugging Face generates embeddings.
5. ChromaDB stores the embeddings.
6. The AI Agent receives the user's question.
7. The Agent uses the retrieval tool to search relevant document chunks.
8. The LLM generates an answer based on the retrieved context.
9. The system displays the answer and its sources.

## Project Structure

```text
Smart-Knowledge-AI-Agent/
├── app/
│   ├── agents/
│   ├── api/
│   ├── core/
│   └── rag/
├── frontend/
│   └── app.py
├── data/
│   ├── uploads/
│   └── chroma_db/
├── requirements.txt
├── pyproject.toml
├── uv.lock
└── run_project.bat
```

## Author

Smart Knowledge AI Agent - University Project
