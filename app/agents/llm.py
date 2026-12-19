
from langchain_ollama import ChatOllama


def get_llm():

    llm = ChatOllama(
        model="qwen2.5:7b-instruct",
        temperature=0
    )

    return llm
