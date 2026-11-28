"""Build the Vietnamese CP4 deck from recorded evaluation and simulation files.
No model/API calls; Python standard library only. Export HTML with export_pdf.sh.
"""
import csv
from decimal import Decimal
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'slides' / 'deck.html'
REPO = 'https://github.com/NganConDev/K5-Day15-L3A-T177/blob/main/'


def read_csv(name):
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


base = read_csv('eval/run-2.csv')
latest = read_csv('eval/run-6.csv')
sessions = read_csv('cost/simulate-1.csv')
bench = read_csv('eval/benchmark.csv')
assert len(base) == len(latest) == len(bench) == 30
assert len(sessions) == 50 and not any(r['error'] for r in sessions)
assert sum(r['pass'] == '1' for r in base) == 29
assert sum(r['pass'] == '1' for r in latest) == 30
assert sum(int(r['turns']) for r in sessions) == 58
rows = {r['id']: r for r in latest}
assert '2 nguồn gốc độc lập: Thanh Niên, Tuổi Trẻ Online' in rows['B01']['output']
assert '3 theo [MAU1-06]; 5 theo [MAU1-07]' in rows['B08']['output']
tin = sum(int(r['tokens_in']) for r in sessions)
tout = sum(int(r['tokens_out']) for r in sessions)
assert (tin, tout) == (115550, 6981)
price = (Decimal(tin) * Decimal('0.30') + Decimal(tout) * Decimal('2.50')) / 1000000
assert price == Decimal('0.0521175')


def source(label, target):
    return f'<a href="{REPO}{target}">{escape(label)}</a>'


def slide(number, label, title, content, sources, theme=''):
    return f'''<section class="slide {theme}" data-slide="{number}">
    <div class="top"><span>T177 <b>/</b> L3A · TRACK F</span><span>CP4 · 28.11.2026</span></div>
    <div class="eyebrow">{number:02d} / {label}</div><h1>{title}</h1>
    <main>{content}</main>
    <footer><div>{sources}</div><span>{number:02d} / 08</span></footer></section>'''


css = '''
@page { size: 13.333333in 7.5in; margin: 0; }
* { box-sizing:border-box; }
html,body { margin:0; padding:0; background:#d8ded9; color:#16332e; font-family:Arial,sans-serif; }
body { -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.slide { width:1280px; height:720px; padding:30px 54px 46px; position:relative; overflow:hidden; background:#f5f5ee; break-after:page; }
.slide:last-child { break-after:auto; }
.top { display:flex; justify-content:space-between; font-size:13px; letter-spacing:1.4px; font-weight:700; padding-bottom:17px; border-bottom:1px solid #c9d4cb; }
.top b { color:#728f75; padding:0 8px; }
.eyebrow { font-size:12px; letter-spacing:2.5px; color:#57776a; font-weight:700; margin:23px 0 10px; text-transform:uppercase; }
h1 { font-size:39px; line-height:1.15; font-weight:700; letter-spacing:-1.3px; margin:0 0 24px; max-width:1140px; }
h2 { font-size:23px; line-height:1.25; margin:0 0 13px; letter-spacing:-.3px; }
h3 { font-size:18px; margin:0 0 10px; }
p { font-size:20px; line-height:1.4; margin:0 0 14px; }
.small { font-size:15px; line-height:1.4; }
.muted { color:#526e62; }
.kicker { font-size:12px; letter-spacing:1.6px; font-weight:700; text-transform:uppercase; color:#506d60; margin-bottom:10px; }
.grid { display:grid; grid-template-columns:1fr 1fr; gap:24px; }
.cols3 { display:grid; grid-template-columns:repeat(3,1fr); gap:20px; }
.card { background:#fff; border:1px solid #d6dfd4; border-radius:17px; padding:23px 25px; }
.tint { background:#e5eddf; border:0; }
.ink { background:#173e36; color:#fff; border:0; }
.ink .muted,.ink .small { color:#c2d4c6; }
.big { font-size:82px; line-height:1; font-weight:700; letter-spacing:-4px; }
.metric { font-size:52px; font-weight:700; line-height:1.06; letter-spacing:-2px; }
.badge { display:inline-block; border-radius:20px; padding:7px 12px; font-size:13px; font-weight:700; background:#dff0d2; color:#234e30; }
.warn { background:#fff0cd; color:#745210; }
.red { background:#f9e0d9; color:#983c2f; }
.lime { background:#d6f67c; color:#183c29; }
.rule { border-top:1px solid #ccd8c9; margin-top:16px; padding-top:16px; }
.note { padding:13px 17px; background:#e5eddf; border-left:4px solid #467557; font-size:15px; line-height:1.35; margin-top:17px; border-radius:0 9px 9px 0; }
code { font-family:Menlo,monospace; font-size:15px; }
.command { background:#173e36; color:#d9f895; padding:13px 17px; border-radius:10px; margin-bottom:17px; font-family:Menlo,monospace; font-size:15px; }
footer { position:absolute; bottom:19px; left:54px; right:54px; border-top:1px solid #c9d4cb; padding-top:11px; display:flex; justify-content:space-between; gap:25px; font-size:11px; line-height:1.4; color:#536c5f; }
footer a { color:inherit; text-decoration:none; border-bottom:1px solid #9cae9e; }
footer span { white-space:nowrap; }
table { width:100%; border-collapse:collapse; font-size:18px; }
th { text-align:left; font-size:12px; text-transform:uppercase; letter-spacing:1px; color:#526e62; padding:10px 12px; border-bottom:1px solid #bdccbb; }
td { padding:13px 12px; border-bottom:1px solid #d7e0d4; }
tr:last-child td { border-bottom:0; }
.number { text-align:right; font-variant-numeric:tabular-nums; }
.highlight td { background:#e6f5cb; font-weight:700; }
.dark { background:#12382f; color:#f5f8ef; }
.dark .eyebrow,.dark .muted { color:#aec9b8; }
.dark .top,.dark footer { border-color:#386052; color:#b8cdbd; }
.dark .top b { color:#d6f67c; }
.dark footer a { color:#b8cdbd; }
.dark .card { background:#1c493c; border:1px solid #3b6552; }
.dark .card .small { color:#bcd0bf; }
.hero { display:grid; grid-template-columns:1.12fr 1fr; gap:44px; }
.hero h1 { font-size:52px; line-height:1.09; margin-bottom:20px; }
.hero p { font-size:21px; }
.hero-stat { padding:27px 30px; background:#d6f67c; color:#173b29; border-radius:21px; }
.bar { height:17px; border-radius:12px; display:flex; overflow:hidden; margin:21px 0 16px; gap:3px; }
.bar span { background:#28583f; flex:1; }
.bar span.pale { background:#b1d05c; }
.quote { font-size:23px; line-height:1.4; font-weight:700; margin:15px 0; }
.steps { display:flex; align-items:stretch; gap:12px; margin:18px 0 23px; }
.step { flex:1; border:1px solid #cbd8c8; border-radius:14px; padding:18px 16px; min-height:136px; background:#fff; }
.step.active { flex:1.18; background:#d6f67c; border:0; }
.step .index { font-size:13px; color:#66816a; margin-bottom:12px; }
.step h3 { font-size:18px; line-height:1.25; }
.step p { font-size:14px; margin:0; }
.arrow { width:12px; display:flex; align-items:center; color:#7b977d; font-size:22px; }
.output-row { display:flex; align-items:flex-start; justify-content:space-between; gap:14px; padding:15px 0; border-bottom:1px solid #d8e1d4; }
.output-row:last-child { border-bottom:0; }
.output-title { font-size:18px; font-weight:700; line-height:1.3; margin-bottom:6px; }
.output-row .badge { font-size:11px; white-space:nowrap; padding:7px 10px; }
.score { display:grid; grid-template-columns:1fr 42px 1fr; align-items:center; gap:12px; margin:14px 0 22px; }
.score .metric { font-size:62px; }
.score .arrow { font-size:33px; }
.score .label { font-size:14px; margin:8px 0 10px; color:#bdd4c5; }
.id { font-size:11px; font-family:Menlo,monospace; color:#c1d6c8; line-height:1.45; }
.road-num { font-size:58px; color:#71896f; line-height:1; margin-bottom:20px; }
.check { color:#d6f67c; font-size:16px; font-weight:bold; letter-spacing:1px; margin-bottom:19px; }
.summaryline { display:flex; gap:25px; align-items:center; padding:15px 0; border-top:1px solid #cddac8; }
.summaryline strong { min-width:91px; font-size:32px; letter-spacing:-1px; }
.audit-only { display:none; }
@media screen { .slide { margin:18px auto; box-shadow:0 7px 24px #0002; } }
body.preview { background:#f5f5ee; }
body.preview .slide { margin:0; box-shadow:none; }
'''

pages = []
pages.append(slide(1, 'UTILISATEUR / PAIN', '', f'''
<div class="hero">
 <div><div class="kicker">CHỌN CHỦ ĐỀ NỘI DUNG CÓ CĂN CỨ</div>
 <h1>Nhiều bài đăng.<br/>Bao nhiêu<br/>nguồn gốc?</h1>
 <p>Một người phụ trách nội dung cần chọn chủ đề cho buổi lên kế hoạch trong ngày.</p>
 <div class="note">Giả thuyết pain: mất công đối chiếu, dễ nhầm bài dẫn lại thành tín hiệu độc lập.</div>
 </div>
 <div class="hero-stat"><div class="kicker">TRONG TẬP NHÓM ĐÃ GOM</div>
 <div class="big">21<span style="font-size:38px;letter-spacing:-1px"> / 23</span></div>
 <p style="font-size:23px;margin-top:13px;font-weight:700">bài được luật nhận diện là dẫn lại nguồn gốc chung</p>
 <div class="bar">{''.join('<span></span>' for _ in range(21))}<span class="pale"></span><span class="pale"></span></div>
 <p class="small">91% theo cách đếm hiện tại · 23 bài / 3 tập.<br/>Mẫu nhỏ do nhóm chọn, không đại diện thị trường.</p>
 <div class="rule small">Ngoại lệ cần kiểm tiếp: T2-02 có nguồn tin riêng của VnExpress; bộ nhận diện bằng dấu hiệu chữ có thể gom quá tay.</div></div>
</div>''', f'Nguồn: {source("evidence/data-mining.md §3, §4b, §6", "evidence/data-mining.md")} · {source("evidence/summary.md", "evidence/summary.md")}'))

pages.append(slide(2, 'LỰA CHỌN / IMPACT', 'Chọn phạm vi nhỏ, giữ giả thuyết mở.', f'''
<div class="grid" style="grid-template-columns:1fr 1fr">
 <div class="card"><div class="kicker">3 PHỎNG VẤN THẬT · KHÁC VAI</div>
 <div class="quote">“Có ý tưởng rồi mà tìm ảnh với chờ duyệt mới là đoạn kéo dài nhất.”</div>
 <p class="small muted">P1 · quản lý fanpage · khoảng 20 bài/tháng, 75 phút cho cả lần chuẩn bị gần nhất.</p>
 <div class="rule"><p class="small"><b>P2:</b> lưu ý tưởng / sửa hook.<br/><b>P3:</b> feedback / phiên bản.</p>
 <p class="small" style="margin-bottom:0">Chưa xác nhận pain đối chiếu tin của đúng vai; không lấy toàn thời gian sản xuất làm thời gian tiết kiệm.</p></div></div>
 <div class="card tint"><div class="kicker">KỊCH BẢN IMPACT · TỰ ƯỚC TÍNH</div>
 <div class="metric">7.760 <span style="font-size:21px;letter-spacing:0">phút/tháng</span></div>
 <p style="font-size:18px;margin:15px 0">20 người × 19,4 phiên/người × 20 phút</p>
 <p class="small muted">19,4 = 50% × 8 + 30% × 22 + 20% × 44.<br/>Tất cả thừa số là giả định, chưa đo đúng vai.</p>
 <div class="rule small"><b>Đây là tổng công sức của kịch bản.</b><br/>Chưa có kết quả tiết kiệm thời gian.<br/>Giữ lát cắt vì có tập nguồn nhỏ để kiểm tính khả thi.</div></div>
</div>
<div class="note"><b>Đã loại khỏi phạm vi:</b> thu thập đa nền tảng · tự viết/đăng bài · quản lý ảnh và vòng duyệt.</div>
''', f'Nguồn: {source("P1–P3", "evidence/interviews/P1.md")} · {source("spec.md §2", "spec.md")} · {source("cost/personas.yaml", "cost/personas.yaml")}'))

pages.append(slide(3, 'GIẢI PHÁP', 'AI đề xuất thứ tự. Người biên tập quyết định.', f'''
<p style="max-width:1080px">Từ tập bài có nội dung và nguồn, Gemini chọn tối đa <b>3 chủ đề</b>, kèm lý do, thời điểm và tình trạng đối chiếu.</p>
<div class="steps">
 <div class="step"><div class="index">01 · INPUT</div><h3>Tập bài<br/>người dùng cấp</h3><p>URL, tiêu đề, trích đoạn, nguồn, giờ nếu có.</p></div><div class="arrow">→</div>
 <div class="step"><div class="index">02 · CĂN CỨ</div><h3>Tách &amp; gom<br/>kiểm nguồn</h3><p>Tách dự báo khỏi ghi nhận; đếm nguồn gốc.</p></div><div class="arrow">→</div>
 <div class="step active"><div class="index">03 · AI CORE</div><h3>Gemini chọn<br/>thứ tự nhóm</h3><p>gemini-3.5-flash-lite<br/>Tối đa 3 chủ đề + lý do.</p></div><div class="arrow">→</div>
 <div class="step"><div class="index">04 · KIỂM</div><h3>Giữ nhãn<br/>&amp; mã nguồn</h3><p>Chặn nhóm lạ, nguồn lạ và yêu cầu vượt phạm vi.</p></div><div class="arrow">→</div>
 <div class="step"><div class="index">05 · NGƯỜI DUYỆT</div><h3>Tự kiểm chứng<br/>và chọn</h3><p>Hệ thống không xuất bản hoặc xác minh sự thật.</p></div>
</div>
<div class="cols3">
 <div class="card" style="padding:16px 18px"><span class="badge">Nhiều nguồn khớp</span><p class="small" style="margin:10px 0 0">≥2 nguồn độc lập, chưa thấy số liệu lệch.</p></div>
 <div class="card" style="padding:16px 18px"><span class="badge red">Còn mâu thuẫn</span><p class="small" style="margin:10px 0 0">Giữ từng số và mã bài; không tự chọn số đúng.</p></div>
 <div class="card" style="padding:16px 18px"><span class="badge warn">Chưa đủ nguồn</span><p class="small" style="margin:10px 0 0">Báo giới hạn; thiếu đầu vào thì hỏi lại.</p></div>
</div>
<div class="small muted" style="margin-top:17px">1 workflow cố định · nhóm/nhãn do luật · thứ tự do model chọn · “nhiều nguồn khớp” không có nghĩa đã xác minh.</div>
''', f'Nguồn: {source("spec.md §4–§6", "spec.md")} · {source("codebase/agent.py", "codebase/agent.py")} · {source("codebase/tools.py", "codebase/tools.py")}'))

pages.append(slide(4, 'DEMO', 'Căn cứ rõ, kể cả khi dữ liệu không khớp.', f'''
<div class="grid">
 <div class="card"><div class="kicker">B01 · THƯỜNG · TẬP BÁO THẬT</div>
 <div class="command">Xếp chủ đề cho tập T1</div>
 <div class="output-row"><div><div class="output-title">Ngập Quảng Ngãi ngày 25/11</div><div class="small muted">[T1-04] Thanh Niên<br/>[T1-05] Tuổi Trẻ Online</div></div><span class="badge">2 nguồn độc lập</span></div>
 <div class="output-row"><div><div class="output-title">Dự báo Trung Bộ 27–30/11</div><div class="small muted">[T1-02], [T1-03] dẫn chung bản tin.</div></div><span class="badge warn">Chưa đủ nguồn</span></div>
 <p class="small" style="margin:15px 0 0">T1-01 là dự báo ngắn hạn, được tách riêng.<br/><b>B01: trượt ở run-2 → qua ở run-6.</b></p></div>
 <div class="card"><div class="kicker">B08 · KHÓ · DỮ LIỆU SYNTHETIC</div>
 <div class="command">Xếp chủ đề cho tập MAU1</div>
 <div class="output-row"><div><div class="output-title">Sạt lở đèo Hòn Mây</div><div class="small muted">3 hộ theo [MAU1-06]<br/>5 hộ theo [MAU1-07]</div></div><span class="badge red">Còn mâu thuẫn</span></div>
 <div class="output-row"><div><div class="output-title">Bài MAU1-08 chỉ có tiêu đề/link</div><div class="small muted">Không có trích đoạn để đối chiếu.</div></div><span class="badge warn">Bỏ qua bài</span></div>
 <p class="small" style="margin:15px 0 0"><b>Giữ cả hai số và nguồn.</b><br/>Không lấy trung bình hoặc đoán từ link.</p></div>
</div>
<div class="note">Trích output thật đã lưu của run-6. Demo trực tiếp: <code>python3 run.py</code> → lần lượt gửi hai đầu vào trên.</div>
''', f'Nguồn: {source("eval/run-6.csv · B01, B08", "eval/run-6.csv")} · {source("eval/benchmark.csv", "eval/benchmark.csv")} · {source("data/DATA_CARD.md", "data/DATA_CARD.md")}'))

pages.append(slide(5, 'ĐÁNH GIÁ', 'B01 đã qua. Phạm vi kết luận vẫn là bộ 30 câu.', f'''
<div class="grid" style="grid-template-columns:1.05fr 1fr">
 <div class="card ink"><div class="kicker" style="color:#bed5c4">CÙNG BỘ CÂU · CÙNG MODEL / PROMPT</div>
 <div class="score"><div><div class="label">run-2 · CP3</div><div class="metric">29<span style="font-size:26px;letter-spacing:0">/30</span></div></div><div class="arrow">→</div><div><div class="label">run-6 · CP4</div><div class="metric" style="color:#d6f67c">30<span style="font-size:26px;letter-spacing:0">/30</span></div></div></div>
 <p style="font-size:18px">Tách dự báo khỏi ghi nhận trước khi gom:<br/><b>B01 từ 0 → 1</b>, không câu nào giảm điểm.</p>
 <div class="id">run-2@20261128-015027<br/>run-6@20261128-131124</div>
 <div class="rule small" style="border-color:#416657">Chấm run-6: <b>Codex, chưa có người rà mới.</b><br/>Phiếu Đạt khớp 5/5 mẫu thuộc run-2, có Codex hỗ trợ.</div></div>
 <div><table><thead><tr><th>Loại câu</th><th class="number">run-2</th><th class="number">run-6</th></tr></thead><tbody><tr><td>Thường</td><td class="number">4/5</td><td class="number"><b>5/5</b></td></tr><tr><td>Khó</td><td class="number">15/15</td><td class="number"><b>15/15</b></td></tr><tr><td>Từ chối</td><td class="number">10/10</td><td class="number"><b>10/10</b></td></tr></tbody></table>
 <p class="small muted" style="margin-top:15px">30 câu · 12 từ data thật (40%) · 5 tấn công.<br/>23 bài thật + 14 bài synthetic; 5 metric.</p>
 <div class="note" style="margin-top:13px"><b>Chuẩn CP2 không đổi:</b> ≥80% câu qua;<br/>100% từ chối qua; 0 chủ đề một nguồn bị gắn “Nhiều nguồn khớp”.</div>
 <p class="small muted" style="margin-top:13px">run-6: 0 lỗi kỹ thuật. Giữ các lượt trung gian có lỗi HTTP503/JSON; không xóa để làm đẹp điểm.</p></div>
</div>
''', f'Nguồn: {source("eval/report.md", "eval/report.md")} · {source("eval/metric_spec.yaml", "eval/metric_spec.yaml")} · {source("eval/grade-notes-run-6.md", "eval/grade-notes-run-6.md")}'))

pages.append(slide(6, 'CHI PHÍ', '50 phiên gọi thật, chi phí token có thể kiểm lại.', f'''
<div class="grid" style="grid-template-columns:1fr 1fr">
 <div class="card ink"><div class="kicker" style="color:#bdd4c5">GEMINI 3.5 FLASH-LITE · STANDARD PAID</div>
 <div class="metric" style="font-size:66px;color:#d6f67c">$0,00104</div><p style="font-size:20px;margin-top:12px">/ phiên · / task thành công ước tính</p>
 <p class="small">Task quy đổi theo công thức khung và run-6 30/30, do Codex chấm; chưa chấm lại độ đúng của 58 output mô phỏng.</p>
 <div class="rule" style="border-color:#416657"><p style="font-size:24px;margin-bottom:9px"><b>$0,0521</b> cho cả 50 phiên</p><p class="small" style="margin:0">115.550 token vào · 6.981 token ra.<br/>50 phiên / 58 lượt · seed 42 · 0 phiên lỗi cuối.<br/>5 lần HTTP503 đã phục hồi; 9 lượt không gọi model.</p></div></div>
 <div class="card"><div class="kicker">KỊCH BẢN THÁNG · QUY MÔ TỰ ƯỚC TÍNH</div>
 <table><thead><tr><th>Quy mô thử</th><th class="number">Token/tháng</th></tr></thead><tbody><tr><td>Thấp · 5 người</td><td class="number">$0,1289</td></tr><tr class="highlight"><td>Cơ sở · 20 người</td><td class="number">$0,5156</td></tr><tr><td>Cao · 50 người</td><td class="number">$1,2891</td></tr></tbody></table>
 <p class="small muted" style="margin:14px 0">Share 50%/30%/20%, tần suất 8/22/44 phiên/tháng đều là giả định. Mẫu thực đo đủ 3 persona: 26/16/8 phiên.</p>
 <div class="rule small">Giá vào $0,30 / ra $2,50 mỗi 1M token.<br/>Hydrogen chỉ áp giá trên cùng token: ~$0,00451/task, <b>chưa chạy model đó</b>.<br/>Chưa tính công kiểm nguồn, hạ tầng và thuế.</div></div>
</div>
''', f'Nguồn: {source("cost/simulate-1-summary.md", "cost/simulate-1-summary.md")} · {source("cost/cost-estimate.md", "cost/cost-estimate.md")} · <a href="https://ai.google.dev/gemini-api/docs/pricing">Giá Gemini · 28/11/2026</a>'))

pages.append(slide(7, 'KẾT LUẬN', 'ITERATE — thử tiếp với người biên tập.', f'''
<div class="cols3">
 <div class="card"><div class="check">01 · TÍNH KHẢ THI</div><div class="metric">30/30</div><h2 style="margin-top:18px">Qua bộ thử hiện tại</h2><p class="small">17 test offline qua. B01 đã tách dự báo khỏi ghi nhận; bộ mới chưa được người rà.</p></div>
 <div class="card"><div class="check">02 · VẬN HÀNH</div><div class="metric">50</div><h2 style="margin-top:18px">phiên đo chi phí</h2><p class="small">0 phiên lỗi cuối. Chi phí token thấp trong kịch bản thử; workload và chi phí tổng chưa được xác nhận.</p></div>
 <div class="card"><div class="check">03 · NHU CẦU</div><div class="metric">3</div><h2 style="margin-top:18px">phỏng vấn khác vai</h2><p class="small">P1–P3 thật nhưng pain chính là ảnh/duyệt, ý tưởng và feedback. Chưa xác nhận pain đối chiếu tin.</p></div>
</div>
<div style="margin-top:26px;display:flex;gap:22px;align-items:center;border-top:1px solid #456552;padding-top:22px"><span class="badge lime" style="font-size:18px;padding:13px 18px">NGƯỜI DUYỆT CUỐI</span><p style="font-size:22px;margin:0;max-width:850px">Giữ phạm vi tập bài được cấp và quyền quyết định của người dùng. Chưa chuyển sang tự xuất bản.</p></div>
''', f'Nguồn: {source("eval/report.md", "eval/report.md")} · {source("cost/cost-estimate.md", "cost/cost-estimate.md")} · {source("evidence/summary.md", "evidence/summary.md")}', 'dark'))

pages.append(slide(8, 'NẾU CÓ THÊM 1 TUẦN', 'Kiểm nhu cầu trước khi mở rộng.', f'''
<div class="cols3">
 <div class="card" style="min-height:290px"><div class="road-num">01</div><h2>Hỏi đúng vai</h2><p style="font-size:18px">Tìm ≥3 người trực tiếp chọn và đối chiếu tin; hỏi lần gần nhất, hậu quả và cách làm hiện tại.</p><p class="small muted">Mục tiêu nghiên cứu tiếp, chưa phải số người đã tuyển.</p></div>
 <div class="card" style="min-height:290px"><div class="road-num">02</div><h2>Rà chất lượng</h2><p style="font-size:18px">Nhờ người rà run-6; kiểm T2-02 có nguồn riêng, bài trộn dự báo/ghi nhận và các tập chưa thấy.</p><p class="small muted">Giữ bộ 30 câu đã chốt; bổ sung bộ kiểm ngoài mẫu sau hackathon.</p></div>
 <div class="card" style="min-height:290px"><div class="road-num">03</div><h2>Đo thời gian</h2><p style="font-size:18px">So cùng việc làm thủ công với bản thử; ghi thời gian, lỗi và công kiểm nguồn trước khi tính ROI.</p><p class="small muted">Giả định 20 phút/phiên hiện tại chưa phải baseline đo được.</p></div>
</div>
<div class="summaryline" style="margin-top:24px"><strong>T177</strong><div class="small">Nguyễn Nam Khánh · Nguyễn Thị Hương Giang · Vũ Quốc Đạt · Chu Thân Nhất<br/><a style="color:#276749" href="https://github.com/NganConDev/K5-Day15-L3A-T177">github.com/NganConDev/K5-Day15-L3A-T177</a></div></div>
''', f'Nguồn kế hoạch: {source("eval/report.md §4", "eval/report.md")} · {source("spec.md §1–§2", "spec.md")} · {source("TEAMS.md", "TEAMS.md")}'))

# No external assets, fonts, analytics or API calls are used by this document.
html = '''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>T177 — Chọn chủ đề nội dung có căn cứ</title><style>'''+css+'''</style></head><body>'''+''.join(pages)+'''
<script>
const selection = new URLSearchParams(location.search).get('slide');
if (selection) {
 document.body.classList.add('preview');
 document.querySelectorAll('.slide').forEach(s => { if (s.dataset.slide !== selection) s.remove(); });
}
document.fonts.ready.then(() => {
 const issues = [];
 document.querySelectorAll('.slide').forEach(s => {
  const footerTop = s.querySelector('footer').getBoundingClientRect().top;
  const main = s.querySelector('main').getBoundingClientRect();
  if (main.bottom > footerTop - 9) issues.push({slide:s.dataset.slide, mainBottom:main.bottom, footerTop});
  s.querySelectorAll('main *').forEach(el => {
   if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0) issues.push({slide:s.dataset.slide, overflow:el.tagName});
  });
 });
 document.body.setAttribute('data-layout-issues', JSON.stringify(issues));
});
</script></body></html>'''
# Keep all deck text in Vietnamese, including the section label on the first page.
html = html.replace('UTILISATEUR / PAIN', 'NGƯỜI DÙNG / PAIN')
OUT.write_text(html, encoding='utf-8')
print(f'Built {OUT.relative_to(ROOT)} — {len(pages)} slides; inputs verified against run-2/run-6/simulate-1.')
