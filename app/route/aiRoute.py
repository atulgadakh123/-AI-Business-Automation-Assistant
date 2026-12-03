
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.ai.chat import chatbot_response

chat = APIRouter(prefix="/chatbot", tags=["AI Chatbot"])


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1)


@chat.post("/ask")
def ask_chatbot(data: ChatRequest):

    response = chatbot_response(data.question)

    if response.startswith("Error:"):
        raise HTTPException(status_code=500, detail=response)

    return {
        "question": data.question,
        "answer": response
    }
