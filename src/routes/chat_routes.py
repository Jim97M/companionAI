from fastapi import APIRouter
from pydantic import BaseModel
from src.model.chatbot import Chatbot

router = APIRouter()
chatbot = Chatbot()  # initialize once

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat(request: ChatRequest):
    response = chatbot.respond(request.message)
    return {"response": response}
