from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.analyzers.llm import LLMAnalyzer
from app.config import DB_PATH, MAX_FILE_BYTES
from app.fetchers.web import FetchBlocked, FetchError, WebFetcher
from app.repository import Repository
from app.schemas import AnalyzeRequest
from app.services import run_analysis

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="T&C Analyzer")

repo = Repository(DB_PATH)
fetcher = WebFetcher()

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.on_event("startup")
async def startup_event():
    await repo.init()


@app.get("/")
async def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/analyze")
async def analyze(request: AnalyzeRequest):
    try:
        analyzer = LLMAnalyzer()

        if request.url:
            report = await run_analysis(
                repo=repo,
                fetcher=fetcher,
                analyzer=analyzer,
                source_type="url",
                source_url=request.url,
                raw_text=None,
            )
        else:
            report = await run_analysis(
                repo=repo,
                fetcher=fetcher,
                analyzer=analyzer,
                source_type="text",
                source_url=None,
                raw_text=request.text,
            )

        return report

    except FetchBlocked as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    except FetchError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/analyze/file")
async def analyze_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="File name is required.")

    allowed = (".txt", ".md", ".text")
    if not file.filename.lower().endswith(allowed):
        raise HTTPException(
            status_code=415,
            detail="Only .txt, .md and .text files are supported.",
        )

    data = await file.read(MAX_FILE_BYTES + 1)

    if len(data) > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="File is too large.")

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HTTPException(
            status_code=400,
            detail="File must be UTF-8 encoded text.",
        ) from exc

    if not text.strip():
        raise HTTPException(status_code=400, detail="File is empty.")

    try:
        analyzer = LLMAnalyzer()
        report = await run_analysis(
            repo=repo,
            fetcher=fetcher,
            analyzer=analyzer,
            source_type="file",
            source_url=None,
            raw_text=text,
        )
        return report

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.get("/api/reports")
async def list_reports():
    return await repo.list_reports()


@app.get("/api/reports/{analysis_id}")
async def get_report(analysis_id: int):
    report = await repo.get_report(analysis_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found.")
    return report