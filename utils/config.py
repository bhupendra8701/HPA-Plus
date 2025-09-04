
import os
from pathlib import Path
from dotenv import load_dotenv

#load .env
BASE_DIR = Path(__file__).resolve().parent.parent
dotenv_path = BASE_DIR / ".env"

load_dotenv(dotenv_path)

# Load env vrbl
URL = os.getenv("HPA_URL")
USER = os.getenv("HPA_USER")
PASS = os.getenv("HPA_PASS")
