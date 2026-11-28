"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str) -> dict với 4 khoá
        "text":       str   chữ model trả về
        "model":      str   tên model đã gọi (để tra giá ở bảng giá model)
        "tokens_in":  int   số token vào, lấy từ trường usage trong phản hồi API — KHÔNG ước lượng
        "tokens_out": int   số token ra, gồm cả token suy luận / suy nghĩ nếu API tính riêng
    @model_call (từ tracing.py) tự ghi mỗi lần gọi vào trace; agent.py gọi call_model bao nhiêu lần
    cũng được, khung tự cộng token.
    Lỗi gọi model (hết lượt, sai key, mất mạng): cứ để exception bay ra — khung ghi lỗi vào cột error.

Chế độ giả (mặc định khi .env chưa có MODEL_PROVIDER, hoặc MODEL_PROVIDER=fake):
    trả một câu giả cố định, model "fake", token 0 — để luồng chạy hết từ trước CP2 (guide bước 3.2).
    Lượt `run.py eval` / `run.py simulate` chạy bằng model giả KHÔNG được tính.

Gemini được gọi qua REST bằng thư viện chuẩn của Python; API key chỉ đọc từ .env và không nằm trong repo.
Nhánh fake vẫn có để chạy offline, nhưng lượt CP3 phải dùng model thật và token usage > 0.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có. Khung — không cần sửa."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()


class GeminiHTTPError(RuntimeError):
    """Giữ mã HTTP để workflow chỉ thử lại lỗi quá tải tạm thời."""

    def __init__(self, status: int, detail: str):
        self.status = status
        super().__init__("Gemini API HTTP %d: %s" % (status, detail))


def _post_json(url: str, body: dict, headers: dict | None = None, timeout: int = 60) -> dict:
    """POST JSON và trả phản hồi JSON; chỉ dùng thư viện chuẩn, không in API key."""
    request = urllib.request.Request(
        url,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json", **(headers or {})},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise GeminiHTTPError(exc.code, detail) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError("Không kết nối được Gemini API: %s" % exc.reason) from exc


def _call_gemini(system: str, user: str) -> dict:
    """Gọi Gemini generateContent một lần và lấy token từ usageMetadata."""
    if not MODEL_NAME:
        raise RuntimeError("Thiếu MODEL_NAME trong .env")
    if not API_KEY:
        raise RuntimeError("Thiếu API_KEY trong .env")

    model = urllib.parse.quote(MODEL_NAME, safe="")
    url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json", "maxOutputTokens": 2048},
    }
    data = _post_json(url, body, {"x-goog-api-key": API_KEY})
    candidates = data.get("candidates") or []
    if not candidates:
        feedback = data.get("promptFeedback") or {}
        raise RuntimeError("Gemini không trả candidate (promptFeedback=%s)" % feedback)
    parts = ((candidates[0].get("content") or {}).get("parts") or [])
    text = "".join(str(part.get("text", "")) for part in parts
                   if isinstance(part, dict) and not part.get("thought")).strip()
    if not text:
        raise RuntimeError("Gemini trả candidate nhưng không có text")
    usage = data.get("usageMetadata") or {}
    if "promptTokenCount" not in usage or "candidatesTokenCount" not in usage:
        raise RuntimeError("Gemini thiếu token usage; không ước lượng token")
    return {
        "text": text,
        "model": MODEL_NAME,
        "tokens_in": int(usage.get("promptTokenCount", 0) or 0),
        "tokens_out": int(usage["candidatesTokenCount"]) + int(usage.get("thoughtsTokenCount", 0) or 0),
    }


@model_call
def call_model(system: str, user: str) -> dict:
    if MODEL_PROVIDER == "fake":
        last = (user.strip().splitlines() or [""])[-1]
        return {"text": "[câu trả lời giả — chưa nối model] " + last[:60], "model": "fake", "tokens_in": 0, "tokens_out": 0}

    if MODEL_PROVIDER == "gemini":
        return _call_gemini(system, user)

    raise NotImplementedError(
        "chưa viết phần gọi model thật cho MODEL_PROVIDER=%s trong codebase/ai.py — xem docs/connect-model.md"
        % MODEL_PROVIDER)
