from fastapi import FastAPI
from obot_rag.router import router as obot_router

app = FastAPI(title="OBot Chatbot")
app.include_router(obot_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
