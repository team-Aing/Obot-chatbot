# Obot-chatbot

OBot 사용법을 안내하는 챗봇 서버 (FastAPI)

## 실행

[uv](https://docs.astral.sh/uv/)가 필요합니다.

```bash
cp .env.example .env   # 사용할 키를 채운다
uv sync
uv run uvicorn app.main:app --reload
```

- 챗봇 테스트 화면: http://localhost:8000/
- 서버 상태: http://localhost:8000/health
- API 문서: http://localhost:8000/docs

## 배포

`Dockerfile`로 빌드합니다. 키는 이미지에 넣지 않고 배포 환경의 환경 변수로 설정합니다.
포트는 `PORT`(기본 8000)를 따릅니다.

```bash
docker build -t obot-chatbot .
docker run --env-file .env -p 8000:8000 obot-chatbot
uv run smoke_test.py http://localhost:8000   # 배포 후에는 배포 주소로 실행
```

## 챗봇 추가

OBot에서 이 레포를 골라 PR을 만들고 머지하면 `obot_rag/`와 챗봇 라우터가 추가됩니다.
머지한 뒤 `uv sync`를 다시 실행하고 서버를 재시작하세요.

- 챗봇 상태: `GET /obot/health`
- 질문하기: `POST /obot/bots/{봇 slug}/chat`
