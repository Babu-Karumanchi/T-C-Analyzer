import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = os.getenv("TC_DB_PATH", str(BASE_DIR.parent / "tcanalyzer.db"))

LLM_API_URL = os.getenv("LLM_API_URL", "")
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

USER_AGENT = "TCAnalyzer/1.0 (academic project)"
MAX_RESPONSE_BYTES = 2 * 1024 * 1024
MAX_FILE_BYTES = 2 * 1024 * 1024
REQUEST_TIMEOUT = 20.0
MAX_CONCURRENT_AI_CALLS = 4

DISCLAIMER = (
    "This analysis is AI-generated, intended for informational purposes only, "
    "and does not constitute legal advice."
)