
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, RemoveMessage
from langgraph.checkpoint.memory import InMemorySaver

from app.agents.llm import get_llm
from app.agents.tools import search_knowledge_base
from app.agents.prompts import RAG_PROMPT


memory = InMemorySaver()


agent = create_agent(
    model=get_llm(),
    tools=[search_knowledge_base],
    checkpointer=memory,
    system_prompt="""
    You are Smart Knowledge AI Agent.

    Always call search_knowledge_base before answering.

    Use the conversation history included in the user's message
    to understand references and follow-up questions.

    Convert follow-up questions into clear search queries
    using the conversation context.

    Do not answer using your general knowledge.
    """
)


def answer_question(question: str, thread_id: str = "default"):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    previous_state = agent.get_state(config)

    previous_messages = previous_state.values.get("messages", [])

    history_parts = []

    for message in previous_messages:

        if message.type == "human":
            role = "User"

        elif message.type == "ai" and not message.tool_calls:
            role = "Assistant"

        else:
            continue

        content = message.content

        if isinstance(content, str):
            history_parts.append(f"{role}: {content}")

    chat_history = "\n".join(history_parts)

    agent_question = f"""
    Conversation History:
    {chat_history}

    Current Question:
    {question}

    Use the conversation history to understand the current question.
    Search the knowledge base using a clear query that includes
    the missing subject from the conversation.
    """

    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": agent_question}
            ]
        },
        config=config
    )

    retrieved_content = ""

    sources = set()

    tool_message = next(
        (
            message
            for message in reversed(result["messages"])
            if getattr(message, "name", None) == "search_knowledge_base"
        ),
        None
    )

    if tool_message:

        retrieved_content = tool_message.content

        for line in retrieved_content.splitlines():

            if line.startswith("Source:"):
                sources.add(line.replace("Source:", "").strip())

    if not retrieved_content.strip():

        final_answer = (
            "I could not find relevant information "
            "in the uploaded documents."
        )

    else:

        chain = RAG_PROMPT | get_llm()

        response = chain.invoke({
            "context": retrieved_content,
            "question": question,
            "chat_history": chat_history
        })

        final_answer = response.content

    last_message = result["messages"][-1]

    agent.update_state(
        config,
        {
            "messages": [
                RemoveMessage(id=last_message.id),
                AIMessage(content=final_answer)
            ]
        }
    )

    return {
        "answer": final_answer,
        "sources": list(sources)
    }
