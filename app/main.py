from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from obot_rag.router import router as obot_router

app = FastAPI(title="OBot Chatbot")
app.include_router(obot_router)


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(Path(__file__).parent / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
