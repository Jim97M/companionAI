from fastapi import FastAPI
from src.routes.chat_routes import router as chat_router
from src.routes.conversation_routes import router as conversation_router

app = FastAPI()

# Register routes
app.include_router(chat_router, prefix="/api/chat", tags=["Chat"])
app.include_router(conversation_router, prefix="/api/conversations", tags=["Conversations"])

# Run with: uvicorn app:app --reload
