from fastapi import FastAPI
from src.routes.chat_routes import router as chat_router

app = FastAPI()

# Register routes
app.include_router(chat_router, prefix="/api")

# Run with: uvicorn app:app --reload
