import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

# Load .env from the project root (one level above app/)
load_dotenv(BASE_DIR.parent / ".env")

DB_PATH = os.getenv("TC_DB_PATH", str(BASE_DIR.parent / "tcanalyzer.db"))

GROQ_API_URL = os.getenv(
    "GROQ_API_URL",
    "https://api.groq.com/openai/v1/chat/completions",
)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


USER_AGENT = "TCAnalyzer/1.0 (academic project)"
MAX_RESPONSE_BYTES = 2 * 1024 * 1024
MAX_FILE_BYTES = 2 * 1024 * 1024
REQUEST_TIMEOUT = 20.0
MAX_CONCURRENT_AI_CALLS = 4

DISCLAIMER = (
    "This analysis is AI-generated, intended for informational purposes only, "
    "and does not constitute legal advice."
)
