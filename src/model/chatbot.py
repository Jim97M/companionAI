import os, random, joblib
from sqlalchemy import create_engine
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv()

class Chatbot:
    def __init__(self):
        # Load just the trained intent pipeline
        bundle = joblib.load("models/intent_pipeline.joblib")
        self.intent_pipe = bundle["pipeline"]
        self.intents = bundle["intents"]

        # DB connection
        self.engine = create_engine(os.getenv("DATABASE_URL"))
        self.greeted = False  # Track if first greeting was sent

    
    def get_first_name(self):
        query = text("SELECT username FROM users LIMIT 1")  # wrap in text()
        with self.engine.connect() as conn:
            result = conn.execute(query).fetchone()
        return result[0] if result else "there"
    
    def respond(self, text):
        if not self.greeted:
            name = self.get_first_name()
            self.greeted = True
            return f"Hi {name} Welcome! How may I help you?"

        # Use the trained intent pipeline
        label = self.intent_pipe.predict([text])[0]
        if label in self.intents and "responses" in self.intents[label]:
            return random.choice(self.intents[label]["responses"])

        # fallback
        return "Sorry, I didn’t quite understand that."
