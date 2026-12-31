
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")

# Gmail configuration
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"

MAX_EMAILS = 5

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing from .env")
