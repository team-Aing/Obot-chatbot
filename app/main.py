from fastapi import FastAPI

app = FastAPI(title="OBot Chatbot")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
