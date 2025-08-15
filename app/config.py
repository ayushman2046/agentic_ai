import os
from dotenv import load_dotenv

load_dotenv() 

class Config:
    DEBUG = False

    # LLM Config
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

class DevConfig(Config):
    DEBUG = True
    # MongoDB Config
    
    MONGO_DATABASE_NAME = os.getenv("MONGO_DATABASE_NAME", "agentic_ai_db")
    # MONGO_DATABASE_USERNAME = os.getenv("MONGO_DATABASE_USERNAME", "")
    # MONGO_DATABASE_PASSWORD = os.getenv("MONGO_DATABASE_PASSWORD", "")
    MONGO_DATABASE_HOST = os.getenv("MONGO_DATABASE_HOST", "localhost")
    MONGO_DATABASE_PORT = int(os.getenv("MONGO_DATABASE_PORT", 27017))