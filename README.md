# Obot-chatbot

OBot 사용법을 안내하는 챗봇 서버 (FastAPI)

## 실행

[uv](https://docs.astral.sh/uv/)가 필요합니다.

```bash
cp .env.example .env   # 사용할 키를 채운다
uv sync
uv run uvicorn app.main:app --reload
```

- 서버 상태: http://localhost:8000/health
- API 문서: http://localhost:8000/docs

## 챗봇 추가

OBot에서 이 레포를 골라 PR을 만들고 머지하면 `obot_rag/`와 챗봇 라우터가 추가됩니다.
머지한 뒤 `uv sync`를 다시 실행하고 서버를 재시작하세요.

- 챗봇 상태: `GET /obot/health`
- 질문하기: `POST /obot/bots/{봇 slug}/chat`
