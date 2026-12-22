
import os
from pathlib import Path
from dotenv import load_dotenv

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# API configuration
API_KEY = os.getenv("NEWS_API_KEY")
BASE_URL = "https://newsapi.org/v2/everything"

# Data directories
DATA_DIR = BASE_DIR / "data"
EXPORT_DIR = DATA_DIR / "exports"

HISTORY_FILE = DATA_DIR / "news_history.json"

# Create directories
DATA_DIR.mkdir(exist_ok=True)
EXPORT_DIR.mkdir(exist_ok=True)

# Default settings
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

if not API_KEY:
    raise ValueError(
        "NEWS_API_KEY missing. Please configure your .env file."
    )
