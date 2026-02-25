import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL")
FRONTEND_URL = os.getenv("FRONTEND_URL", "*")