"""UI demo cho CP4 — chạy local, chỉ dùng thư viện chuẩn.

Chạy:  python3 demo_ui.py        (mở http://localhost:8000)
Yêu cầu: file .env có MODEL_PROVIDER=gemini + key (xem docs/connect-model.md).
Không commit .env. Không sửa khung eval/simulate.
"""
import html
import json
import os
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "codebase"))
import tracing  # noqa: E402
from agent import answer  # noqa: E402

B01 = "Xếp chủ đề cho tập T1"
B08 = "Xếp chủ đề cho tập MAU1"

PAGE = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>T177 — Demo chọn chủ đề có căn cứ</title>
<style>
body{font-family:Arial,sans-serif;background:#f5f5ee;color:#16332e;margin:0;padding:24px}
.wrap{max-width:960px;margin:0 auto}
.top{display:flex;justify-content:space-between;font-size:13px;font-weight:700;letter-spacing:1px;color:#57776a}
h1{font-size:30px;margin:8px 0 4px}.sub{color:#526e62;margin:0 0 16px}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}
button{border:0;border-radius:10px;padding:10px 16px;font-size:15px;font-weight:700;cursor:pointer;background:#173e36;color:#fff}
button.alt{background:#d6f67c;color:#173b29}button:disabled{opacity:.5}
textarea{width:100%;min-height:64px;font-size:15px;padding:10px;border-radius:10px;border:1px solid #c9d4cb}
.card{background:#fff;border:1px solid #d6dfd4;border-radius:14px;padding:18px;margin-top:14px;white-space:pre-wrap;font-size:15px;line-height:1.5}
.meta{font-size:13px;color:#526e62;margin-top:8px}
.badge{display:inline-block;border-radius:12px;padding:3px 10px;font-size:12px;font-weight:700;background:#dff0d2}
.spin{color:#745210;font-weight:700}
</style></head><body><div class="wrap">
<div class="top"><span>T177 / L3A · TRACK F</span><span>DEMO CP4</span></div>
<h1>Chọn chủ đề nội dung có căn cứ</h1>
<p class="sub">AI đề xuất thứ tự · người biên tập quyết định · không tự xuất bản.</p>
<div class="btns">
<button class="alt" onclick="fill('B01')">B01 · tập T1 (báo thật)</button>
<button class="alt" onclick="fill('B08')">B08 · tập MAU1 (synthetic)</button>
<button onclick="send()">Chạy ▶</button>
</div>
<textarea id="q" placeholder="Gõ yêu cầu, vd: Xếp chủ đề cho tập T1"></textarea>
<div class="meta" id="stat">Chưa chạy. Máy demo cần file .env có key Gemini.</div>
<div class="card" id="out">Kết quả hiện ở đây.</div>
<script>
const preset = {B01: __B01__, B08: __B08__};
function fill(k){document.getElementById('q').value = preset[k]; send();}
async function send(){
 const q = document.getElementById('q').value.trim();
 if(!q) return;
 const out = document.getElementById('out'), stat = document.getElementById('stat');
 out.innerHTML = '<span class="spin">Đang gọi model…</span>'; stat.textContent = 'Đang chạy…';
 try{
  const r = await fetch('/api', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({text:q})});
  const d = await r.json();
  if(!r.ok) throw new Error(d.error || ('HTTP '+r.status));
  out.textContent = d.output;
  stat.innerHTML = 'Model: <b>'+d.summary.models.join(', ')+'</b> · gọi model '+d.summary.model_calls
   +' · công cụ '+d.summary.tool_calls+' · token vào '+d.summary.tokens_in+' / ra '+d.summary.tokens_out;
 }catch(e){ out.textContent = '[lỗi] ' + e.message; stat.textContent = 'Lỗi — kiểm tra .env / mạng / quota.'; }
}
</script></div></body></html>"""
PAGE = PAGE.replace("__B01__", json.dumps(B01)).replace("__B08__", json.dumps(B08))


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if urllib.parse.urlparse(self.path).path in ("/", "/index.html"):
            self._send(200, PAGE, "text/html")
        else:
            self._send(404, "Không có trang này", "text/plain")

    def do_POST(self):
        if urllib.parse.urlparse(self.path).path != "/api":
            self._send(404, json.dumps({"error": "sai đường dẫn"}), "application/json")
            return
        try:
            n = int(self.headers.get("Content-Length") or 0)
            text = json.loads(self.rfile.read(n).decode("utf-8") or "{}").get("text", "")
        except Exception as exc:
            self._send(400, json.dumps({"error": "JSON sai: %s" % exc}), "application/json")
            return
        if not text.strip():
            self._send(400, json.dumps({"error": "thiếu yêu cầu"}), "application/json")
            return
        tracing.begin("demo-ui")
        try:
            res = answer(text.strip())
        except Exception as exc:  # noqa: BLE001 — hiện lỗi để người demo thấy
            tracing.end()
            self._send(200, json.dumps({"error": "%s: %s" % (type(exc).__name__, exc)}),
                       "application/json")
            return
        summary, _ = tracing.end()
        out = res.get("output", "") if isinstance(res, dict) else str(res)
        self._send(200, json.dumps({"output": out, "summary": summary}), "application/json")


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print("Demo T177: mở http://localhost:%d  (Ctrl+C để dừng)" % port)
    print("Câu mẫu: 1) %s   2) %s" % (html.unescape(B01), html.unescape(B08)))
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
