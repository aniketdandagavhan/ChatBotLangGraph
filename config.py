import os
from dotenv import load_dotenv

load_dotenv()  # optional if you want .env support

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Model settings
MODEL_NAME = "gemini-2.0-flash"
TEMPERATURE = 0.3
