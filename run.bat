@echo off
setlocal
cd /d "%~dp0"

call conda activate .\venv
if errorlevel 1 (
    echo [ERROR] Could not activate conda env "venv".
    echo Run this from Anaconda Prompt, or check: conda env list
    pause
    exit /b 1
)

python -c "from app.config import GROQ_API_KEY; import sys; sys.exit(0 if GROQ_API_KEY else 1)"
if errorlevel 1 (
    echo [ERROR] GROQ_API_KEY is not set. Check your .env file.
    pause
    exit /b 1
)

uvicorn app.main:app --reload
endlocal
pause