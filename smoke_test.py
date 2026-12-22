"""실행 중인 서버 점검: uv run smoke_test.py [URL]. 실패하면 0이 아닌 코드로 끝난다."""

import json
import sys
import urllib.error
import urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000").rstrip("/")


def call(path: str, body: dict | None = None) -> tuple[int, str]:
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(BASE + path, data, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def check(name: str, ok: bool, detail: str = "") -> None:
    print("OK  " if ok else "FAIL", name, detail)
    if not ok:
        sys.exit(1)


status, text = call("/")
check("테스트 화면", status == 200 and "<form" in text, f"HTTP {status}")

status, text = call("/obot/health")
check("상태 확인", status == 200, f"HTTP {status}")
health = json.loads(text)
check("키와 봇 설정", bool(health["embedding_key"] and health["llm"] and health["bots"]), text)

for bot in health["bots"]:
    path = f"/obot/bots/{bot}/chat"
    status, text = call(path, {"message": ""})
    check(f"{bot}: 빈 질문 거절", status == 422, f"HTTP {status}")
    history = []
    for question in ("엑셀 파일도 올릴 수 있나요?", "그럼 어떤 형식으로 바꿔야 하나요?"):
        status, text = call(path, {"message": question, "history": history})
        check(f"{bot}: {question}", status == 200 and bool(json.loads(text)["answer"]), text[:300])
        answer = json.loads(text)["answer"][:1000]
        history += [{"role": "user", "content": question}, {"role": "assistant", "content": answer}]
