import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
API_KEY = os.getenv("API_KEY", "dev-key")
