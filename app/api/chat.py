
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agents.agent import answer_question


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    question: str
    thread_id: str = "default"


@router.post("/ask")
async def chat(request: ChatRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:

        result = answer_question(
            request.question,
            thread_id=request.thread_id
        )

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"],
            "thread_id": request.thread_id
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
