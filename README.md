<div align="center">

<img src="https://raw.githubusercontent.com/team-Aing/Obot-client/main/public/brand/mark.svg" alt="OBot" width="92" />

<h1>OBot Chatbot</h1>

<p><b>OBot 사용법을 안내하는 챗봇, "OBot 도우미"</b></p>

<p>
<a href="https://obot.https.gsmsv.site"><b>Website</b></a> ·
<a href="https://github.com/team-Aing/Obot-Server"><b>Obot-Server</b></a> ·
<a href="https://github.com/team-Aing/Obot-client"><b>Obot-client</b></a>
</p>

<p>
<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.12" />
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/uv-DE5FE9?style=flat&logo=uv&logoColor=white" alt="uv" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white" alt="Docker" />
</p>

<a href="https://obot.https.gsmsv.site"><img src="https://raw.githubusercontent.com/team-Aing/Obot-client/main/src/app/opengraph-image.png" alt="OBot: 데이터 파일 하나로, 레포에 챗봇을." width="800" /></a>

</div>

<br/>

## 소개

[OBot](https://obot.https.gsmsv.site)은 데이터 파일을 올리면 RAG 챗봇 코드를 만들어 GitHub 레포에 PR로 보내 주는 서비스입니다.
이 레포는 **OBot으로 직접 만든 챗봇**입니다. `obot_rag/`는 OBot이 PR로 보낸 코드이고, OBot 웹의 "OBot 도우미"가 이 챗봇으로 답합니다.

```mermaid
flowchart LR
    A["OBot 웹<br/>OBot 도우미"] --> B["OBot Server<br/>POST /guide/chat"]
    B --> C["이 챗봇<br/>POST /obot/bots/obot/chat"]
```

<br/>

## 실행

[uv](https://docs.astral.sh/uv/)가 필요합니다. Python 3.12를 씁니다.

```bash
cp .env.example .env   # 사용할 키를 채운다
uv sync
uv run uvicorn app.main:app --reload
```

- 챗봇 테스트 화면: http://localhost:8000/
- 서버 상태: http://localhost:8000/health
- 챗봇 상태: http://localhost:8000/obot/health
- API 문서: http://localhost:8000/docs

### 환경 변수

| 변수 | 필수 | 설명 |
|---|:---:|---|
| `OBOT_EMBED_KEY` | O | OBot 임베딩 키. 질문을 검색할 때 씁니다 |
| `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` / `GEMINI_API_KEY` / `OBOT_LLM_KEY` | 넷 중 하나 | 답변 LLM 키. 여러 개를 넣으면 왼쪽부터 먼저 쓰입니다. 운영은 `OBOT_LLM_KEY`를 씁니다 |

> [!TIP]
> 키는 OBot의 **나의 RAG** 상세 화면에서 복사합니다. `.env`는 커밋하지 마세요.

<br/>

## API

| Method | Endpoint | 설명 |
|:---:|---|---|
| `POST` | `/obot/bots/obot/chat` | OBot 도우미에게 질문 |
| `POST` | `/obot/rag/obot-rag/chat` | 안내 문서만으로 질문 |
| `GET` | `/obot/health` | 키 설정 여부, 사용 중인 LLM, 문서와 봇 목록 |

```bash
curl -X POST http://localhost:8000/obot/bots/obot/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "엑셀 파일도 올릴 수 있나요?"}'
```

`history`(이전 대화, 최대 20개, 각 1,000자)와 `top_k`(검색할 조각 수, 1–20)도 보낼 수 있습니다. 질문은 1,000자까지입니다.

<br/>

## 구조

```
app/main.py                  # FastAPI 앱
app/index.html               # 챗봇 테스트 화면
obot_rag/                    # OBot이 PR로 만든 챗봇 코드
├── bots/obot.md             #   도우미의 시스템 프롬프트
└── data/obot-rag/           #   안내 문서와 검색 인덱스
smoke_test.py                # 실행 중인 서버 점검
```

<br/>

## 답변 내용 바꾸기

- **안내 문서:** OBot의 나의 RAG에서 문서를 교체하고 **변경사항 PR 보내기**를 누른 뒤 머지합니다. 문서와 인덱스가 짝이 맞아야 하므로 `obot_rag/data/`를 손으로 고치지 마세요.
- **말투와 규칙:** 시스템 프롬프트는 `obot_rag/bots/obot.md`에 있습니다. 여기서만 고치면 다음에 OBot이 보내는 봇 PR이 덮어쓸 수 있으니, OBot의 봇 수정 화면에도 똑같이 반영하세요.

<br/>

## 배포

`Dockerfile`로 빌드합니다. 키는 이미지에 넣지 않고 배포 환경의 환경 변수로 설정합니다.
포트는 `PORT`(기본 8000)를 따릅니다.

```bash
docker build -t obot-chatbot .
docker run --env-file .env -p 8000:8000 obot-chatbot
uv run smoke_test.py http://localhost:8000   # 배포 후에는 배포 주소로 실행
```

> [!IMPORTANT]
> **이 레포는 자동 배포되지 않습니다.** 머지한 뒤 운영 서버의 `Obot-chatbot` 폴더에서 최신 코드를 받고 `docker compose up -d --build`를 실행해야 반영됩니다. `docker-compose.yml`은 서버에만 있습니다.
