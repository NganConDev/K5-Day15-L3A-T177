> Giờ, mốc, luật, rubric: xem `README.md`, `02-guide.md`, `03-rubric.md` trong repo đề (bộ đề BTC phát).

# T177 — Chọn chủ đề nội dung có căn cứ

**Lớp L3A · Track F (Làn khác).** Hỗ trợ một người phụ trách nội dung chọn chủ đề trong ngày từ tập bài/đường dẫn kèm nội dung họ cung cấp: AI đề xuất tối đa 3 chủ đề có căn cứ, kèm nguồn, thời điểm có trong dữ liệu và tình trạng đối chiếu; người dùng kiểm tra và quyết định.

**Thành viên, lớp, track:** xem [TEAMS.md](TEAMS.md). **Điền TEAMS.md đúng format**: khi chấm và đánh giá, BTC quét file này để ghép điểm cho từng người.

*Lát cắt = phần nhỏ nhất làm xong được trong hackathon: một người dùng · một việc · một quyết định AI · một kết quả.*

---

## Hồ sơ CP1

- Repo nhóm: [K5-Day15-L3A-T177](https://github.com/NganConDev/K5-Day15-L3A-T177). README, `run.py` và TEAMS nằm ngay thư mục gốc.
- [Canvas 7 dòng và thẻ đề Track F do nhóm tự soạn](canvas.md): người dùng, pain, giả thuyết, lát cắt, mức tự động và phân công dự kiến có tên. Chưa có mẫu thẻ đề Track F của BTC trong repo để đối chiếu.
- [TEAMS.md](TEAMS.md): 4 thành viên, mã học viên, vai trò và phần việc dự kiến.
- [Giả thuyết trước khi thu thập](evidence/hypothesis.md) và [kế hoạch kiểm](evidence/research-plan.md): kế hoạch kiểm đã ghi trước thu thập; cập nhật CP3: P1–P3 là phỏng vấn thật, P4 là mô phỏng, bằng chứng dựa trên đào data, xem evidence/summary.md.
- `spec.md` §0–§2 ghi giả định và kế hoạch đo ban đầu; tiếp tục hoàn thiện thiết kế và metric tại CP2.
- **Trạng thái bản chạy thử:** workflow xếp chủ đề của nhóm đã triển khai trong `codebase/`; model Gemini được nối cục bộ qua `.env` (file này bị ignore, không commit). Đã chạy hai lượt 30 câu có trace; run-2 không lỗi kỹ thuật, điểm nhóm ghi nhận 29/30; phiếu Đạt khớp 5/5 mẫu, có Codex hỗ trợ đối chiếu.
- **Trước khi nộp link:** kiểm repo Public bằng cửa sổ ẩn danh, xác nhận đã mời thành viên qua Settings → Collaborators, đẩy bản CP1 lên GitHub rồi nộp URL theo kênh BTC. Chưa xác minh được quyền truy cập công khai; chưa có xác nhận lời mời hoặc biên nhận nộp bài trong repo.

---

## Hồ sơ CP3 — 28/11/2026

- **AI thật:** Gemini `gemini-3.5-flash-lite` chọn thứ tự tối đa 3 nhóm; nhãn và nguồn giữ bằng luật. Có 7 kiểm thử offline về thứ tự AI, JSON, nguồn, bí mật và token.
- **Benchmark:** 30 câu (5 thường, 15 khó, 10 từ chối), 12 câu nguồn data thật và 5 tấn công. `python3 run.py check` không cảnh báo.
- **Đã chạy thật:** [run-1](eval/run-1.csv) có 15 lỗi quota, chấm 14/30 do lỗi quota; [run-2](eval/run-2.csv) 0 lỗi kỹ thuật, **29/30 (96,7%) theo điểm nhóm ghi nhận**, từ chối 10/10, 0 nhãn một nguồn bị nâng lên Nhiều nguồn khớp. B01 vẫn trượt do gom rộng và đếm nguồn khác expected. [Báo cáo](eval/report.md), [hồ sơ đánh giá](eval/README.md), trace trong `traces/`.
- **Bằng chứng/spec:** [summary](evidence/summary.md) đạt ngưỡng bằng đào data (21/23 bài dẫn lại nguồn chung, 6 trích dẫn nguyên văn từ bài gốc); P1–P3 là phỏng vấn thật; P4 là mô phỏng và không tính. [spec.md](spec.md) §0–§7 đã điền; số impact, quy mô và persona chưa đo được ghi rõ **tự ước tính**.
- **Chi phí:** đã thử 10 phiên, 0 lỗi, theo giá Standard chính thức, chỉ đo Flash-Lite; [bằng chứng CP3](cost/cp3-smoke.md). Ở mốc CP3 chưa có mẫu persona nhiều ca; lượt 50 phiên CP4 hiện đã có, xem phần chi phí bên dưới.
- **Hồ sơ CP3 đã hoàn thiện cục bộ:** phiếu của Đạt có Codex hỗ trợ đối chiếu khớp 5/5 mẫu; cách chấm toàn bộ được ghi trong hồ sơ đánh giá. Đây là kết quả nhóm, chưa phải xác nhận chấm của BTC. Bản cập nhật này chưa commit/push hoặc nộp link; PDF slide, video dự phòng và mô phỏng ≥50 phiên thuộc CP4.
- **Thông tin để nộp:** [docs/cp3-submission.md](docs/cp3-submission.md) có model, điểm, run ID, giới hạn và đường dẫn bằng chứng.

Chạy lại từ thư mục gốc:

```bash
python3 run.py check
python3 -m unittest discover -s tests -v
python3 run.py eval --wait 4
# Chấm pass theo chuẩn, không sửa output/expected; thay N bằng lượt vừa tạo:
python3 run.py score eval/run-N.csv
python3 eval/audit_run.py eval/run-N.csv
python3 run.py simulate --try --wait 4 --rate-from eval/run-N.csv
```

`.env` chỉ ở máy, không commit. Bản chạy thử CLI: `python3 run.py`, nhập mã tập T1/T2/T3 hoặc MAU1–MAU3. Các lệnh API cần mạng và quota Gemini; mỗi lần chạy eval/simulate sẽ phát sinh lời gọi thật. Chuẩn CP2 và metric giữ nguyên; không sửa expected cho khớp output.

## Sửa B01 và đánh giá lại cho CP4 — 28/11/2026

Đã tách dự báo khỏi ghi nhận trước khi gom bài theo tên riêng/từ khóa. [run-6](eval/run-6.csv) cùng bộ 30 câu, cùng model/prompt đạt **30/30 (100%) theo chấm Codex**, đủ **10/10 câu từ chối**, **0 lỗi kỹ thuật**; B01 **0 → 1**, không câu giảm điểm so với run-2. Lượt mới chưa có người rà; phiếu Đạt ở CP3 chỉ áp dụng run-2.

Có 17 test offline qua. Retry quá tải HTTP503 và JSON sai cú pháp đều có giới hạn và giữ trace; run-6 không cần dùng retry. run-3/run-4/run-5 có lỗi trung gian được giữ nguyên. [Báo cáo](eval/report.md), [chấm từng câu](eval/grade-notes-run-6.md), [B01 trước/sau](eval/b01-fix.md), [trace](traces/run-6.jsonl).

Kết quả chỉ trên bộ hiện tại. Sau sửa B01 đã chạy đủ 50 phiên chi phí với run-6, xem phần dưới. PDF slide và video dự phòng CP4 chưa thực hiện trong đợt mô phỏng này; dữ liệu 10 phiên CP3 được giữ riêng.

## Mô phỏng chi phí CP4 — 50 phiên

Đã chạy **50 phiên / 58 lượt hỏi**, seed 42, đủ ba persona **26/16/8 phiên**, **0 lỗi phiên cuối cùng**. Trace giữ 5 lần HTTP503 đã phục hồi. Token API đo được: **115.550 vào / 6.981 ra**, 9 lượt dừng trước khi gọi model.

Áp giá Standard Flash-Lite 3.5: cả 50 phiên **$0.0521175**, bình quân **$0.00104235/phiên**. Chi phí/task quy đổi từ **run-6 30/30 do Codex chấm**, chưa có người rà lượt mới; không nhận là tỷ lệ thành công thực tế 100%. Với quy mô **tự ước tính** 5/20/50 người, chi phí token tháng khoảng **$0.1289 / $0.5156 / $1.2891**.

Kết quả gốc: [CSV 50 phiên](cost/simulate-1.csv), [summary](cost/simulate-1-summary.md), [trace](traces/simulate-1.jsonl). [Báo cáo chi phí](cost/cost-estimate.md) ghi nguồn giá, cách tính, lỗi phục hồi và giới hạn. Dòng Hydrogen trong summary chỉ áp giá trên token đo từ Flash-Lite, chưa chạy model thứ hai.

Lệnh: `python3 run.py simulate --wait 4 --rate-from eval/run-6.csv`. Phần mô phỏng 50 phiên đã có; PDF slide, video dự phòng và nộp bản cập nhật vẫn chưa thực hiện trong đợt này.

## Nhóm làm gì, khung làm gì

| Nhóm quyết định và viết | Khung làm sẵn (không cần sửa) |
|---|---|
| Người dùng, pain, bằng chứng, impact (`evidence/`, `spec.md` §1–§2) | — |
| Hình dạng giải pháp, công cụ, prompt, luồng (`spec.md` §4, `codebase/agent.py`, `tools.py`, `ai.py`) | Ghi mọi lần gọi model / công cụ vào trace, cộng token (`codebase/tracing.py`) |
| Bộ câu thử, metric, chuẩn "đạt" (`eval/benchmark.csv`, `eval/metric_spec.yaml`, `spec.md` §7) | Kiểm đủ cột, đủ câu `kho` / `tu_choi`, đủ ≥1/3 câu từ người dùng / data thật (`run.py check`) |
| Chấm cột `pass` theo metric spec | Chạy cả bộ một lệnh, có run ID, model, token từng câu (`run.py eval`) · tính % đạt (`run.py score`) |
| Persona, số người dùng thật, giá model (`cost/personas.yaml`) | Sinh ~50 phiên, chạy thật qua bản chạy thử, tính chi phí / phiên, / task thành công, / tháng 3 kịch bản (`run.py simulate`) |

*Ví dụ track A (ví dụ cỡ, không phải lời giải):* nhóm viết công cụ `search_lesson` tra bài pre-class đã đánh mã đoạn, luồng "tra đoạn → model trả lời kèm mã đoạn, không có thì nói không có", metric "mọi khẳng định có mã đoạn đúng", persona "ôn dồn trước kiểm tra". Khung chạy 25 câu thử ra `run-1.csv`, nhóm chấm `pass`, `score` in % đạt; `simulate` chạy 50 phiên ra chi phí / task thành công cho hai model.

## Chạy trong 3 phút

Bộ khung cần **Python 3.10 trở lên** (Python 3.9 có sẵn trên macOS vẫn chạy được, chỉ in một dòng nhắc). **Không cần `pip install`.**

**Bước 1 — Mở cửa sổ lệnh ngay trong thư mục repo**

| Windows (PowerShell) | macOS |
|---|---|
| Mở thư mục repo bằng File Explorer → bấm vào thanh địa chỉ → gõ `powershell` → Enter | Mở **Terminal** (Cmd + Space, gõ "Terminal") → gõ `cd ` (có dấu cách) → kéo thả thư mục repo vào → Enter |

Gõ `dir` (Windows) hoặc `ls` (macOS / Linux): thấy `run.py` và `README.md` là đang đứng đúng chỗ.

**Bước 2 — Kiểm Python và chạy thử**

| Việc | Windows (PowerShell) | macOS / Linux |
|---|---|---|
| Kiểm Python | `python --version` (không được thì `py --version`) | `python3 --version` |
| Chạy bản chạy thử (chế độ giả, chưa gọi model) | `python run.py` | `python3 run.py` |
| Kiểm bộ câu thử | `python run.py check` | `python3 run.py check` |
| Tạo file `.env` để nối model | `copy .env.example .env` | `cp .env.example .env` |

- Windows: gõ `python` mà mở Microsoft Store hoặc báo không có lệnh → dùng `py`. Chưa có Python: cài từ python.org, **tick "Add python.exe to PATH"**, mở lại PowerShell.
- macOS: báo `command not found: python` là bình thường → dùng `python3`.
- `python run.py` in ra "[câu trả lời giả — chưa nối model] …" là khung chạy đúng. Nối model thật: [docs/connect-model.md](docs/connect-model.md).

Trong README này lệnh viết là `python …`; máy nhóm cần `python3` hay `py` thì gõ thay.

## Lệnh

| Lệnh | Làm gì |
|---|---|
| `python run.py` | Chạy bản chạy thử (gõ đầu vào, nhận kết quả, kèm số lần gọi model / token) |
| `python run.py check` | Kiểm `eval/benchmark.csv` (6 cột, số câu, `kho` / `tu_choi`, mã `source`, ô trống, dòng mẫu) `eval/metric_spec.yaml` (≥3 metric điền đủ) và `TEAMS.md` (đúng format để BTC quét). Chỉ cảnh báo, không sửa file |
| `python run.py eval --try` | **Thử nối model:** chạy 3 câu đầu (`--try 5` = 5 câu) → `eval/run-try.csv`. Thấy "Nối model được" là xong. Không tính là một lượt |
| `python run.py eval` | Chạy cả bộ qua `codebase/agent.py` → `eval/run-1.csv` (lần sau `run-2.csv`…) + `traces/run-1.jsonl`. Mỗi dòng có run ID, model, số lần gọi model / công cụ, token. Model còn giả → chỉ ghi `run-mock.csv`; mọi câu lỗi → `run-error.csv`; Ctrl+C → `run-stopped.csv` — đều **không** được đánh số |
| `python run.py eval --fake` | Thử riêng bộ chạy, không gọi agent → `eval/run-fake.csv` |
| `python run.py score eval/run-1.csv` | Sau khi điền cột `pass` (1 / 0): in % đạt tổng và theo `type`. Còn ô trống → "CHƯA CHẤM XONG", không in % |
| `python run.py simulate --try` | Thử mô phỏng chi phí 10 phiên (làm trước CP3) → `cost/simulate-try.csv` |
| `python run.py simulate` | Mô phỏng chi phí khi dùng thật theo `cost/personas.yaml` (≥50 phiên) → `cost/simulate-N.csv` + `cost/simulate-N-summary.md` |
| `python run.py simulate --rate-from eval/run-2.csv` | Như trên, lấy tỉ lệ đạt từ đúng lượt chỉ định. Không ghi thì khung lấy lượt `run-N` mới nhất đã chấm, cùng model, và ghi rõ đã lấy lượt nào trong bản tóm tắt |

Gói miễn phí báo hết lượt: thêm `--wait 4` sau `eval` hoặc `simulate` (nghỉ 4 giây giữa hai lượt gọi). Sửa CSV bằng Excel: *File → Save As → CSV UTF-8*; Google Sheets: *Tệp → Tải xuống → CSV*.

**Lượt có lỗi kỹ thuật** (cột `error` có chữ): không sửa tay file đó, chạy lại thành lượt mới và ghi vào bảng các lượt ở `eval/README.md`. Không xoá file lượt nào.

Nhóm dùng stack khác (Node, Streamlit, notebook…): sửa hàm `run_app()` trong `run.py` để `python run.py` vẫn chạy được bản chạy thử, và giữ `answer()` trong `codebase/agent.py` để `eval`, `simulate` chạy được.

## Bản chạy thử — viết ở đâu

| File | Viết gì | Bước guide |
|---|---|---|
| `codebase/agent.py` | `answer(text)` — luồng chính, đúng hình dạng ở `spec.md` §4. Khung có sẵn một workflow 2 bước *ví dụ* | 3.2 |
| `codebase/tools.py` | Công cụ của bài toán, mỗi công cụ một hàm có `@tool` | 2.2, 3.2 |
| `codebase/ai.py` | `call_model(system, user)` — chỗ duy nhất gọi model. Chưa điền `.env` thì chạy **chế độ giả** | 3.3 |

- **Trước CP2:** để chế độ giả, công cụ trả dữ liệu giả — `python run.py` đi hết luồng là đủ.
- **Trước CP3:** nối model thật theo [docs/connect-model.md](docs/connect-model.md), `eval --try` thấy token > 0 rồi mới `eval`.
- Bộ chạy gửi **nguyên ô `input`** của câu thử vào `answer(text)`. Dữ liệu nền (bài học, thông báo, lịch…) để trong `data/`, đọc qua công cụ.

## Phần nào thật, phần nào giả

| Thành phần | Thật / Giả | Ghi chú |
|---|---|---|
| Lời gọi AI ở quyết định trung tâm | **Thật tại CP3** | Gemini `gemini-3.5-flash-lite`; token lấy từ `usageMetadata`; key chỉ ở `.env` cục bộ |
| Công cụ và workflow của nhóm | **Đã triển khai** | `doc_tap_bai` → `nhom_chu_de` → `kiem_dang_lai` → Gemini chọn thứ tự nhóm và viết lý do JSON; luật giữ nhãn/nguồn, người dùng chọn cuối cùng |
| Bằng chứng pain | **Data thật và P1–P3 thật; nhu cầu đúng vai chưa xác nhận** | 21/23 bài dẫn lại nguồn chung; P1–P3 kể pain ảnh/duyệt, ý tưởng và feedback; P4 mô phỏng |

## Dùng AI vào việc gì

2–3 dòng (bắt buộc): nhóm dùng công cụ AI nào để làm gì, người kiểm lại phần nào. Chi tiết: [docs/ai-usage.md](docs/ai-usage.md). Coding agent đọc [AGENTS.md](AGENTS.md).

Nhóm dùng Codex để rà yêu cầu CP1/CP3, chuẩn hóa canvas, đề xuất phân công, viết giả thuyết và kế hoạch phỏng vấn, sắp xếp repo và kiểm bằng lệnh có sẵn.
Nguyễn Nam Khánh phụ trách rà lại phạm vi và phân công với nhóm trước khi nộp; thành viên tự kiểm phần việc mang tên mình. Bằng chứng, trích dẫn và kết quả đo chỉ được bổ sung từ nguồn thực tế.
Model Gemini chọn thứ tự nhóm chủ đề và viết lý do/đối chiếu trong workflow; P1–P3 trong `evidence/interviews/` là phỏng vấn người thật; P4 là mô phỏng và không dùng làm bằng chứng; trích dẫn báo được chép nguyên văn từ bài gốc. Chi tiết: [docs/ai-usage.md](docs/ai-usage.md).

## File mẫu — điền ở bước nào

| File | Điền ở bước guide | Mốc |
|---|---|---|
| `TEAMS.md` | 1.0 | CP1 · **đúng format**, BTC quét khi chấm |
| `canvas.md` | 1.4 | CP1, cập nhật CP2 |
| `evidence/hypothesis.md` | 1.1 | trước khi tìm bằng chứng |
| `evidence/data-mining.md` · `evidence/interviews/TEMPLATE.md` → `P1.md`… · `evidence/survey/TEMPLATE.md` | 1.2 | bắt đầu sau Zoom, xong CP3 |
| `evidence/summary.md` | 1.2 | CP3 |
| `spec.md` | §0–§2: 1.1–1.3 · §3–§5: 2.1–2.3 · §7: 2.4 · §8: 4.2 · §10: suốt | §7 chốt CP2 · §0–§7 CP3 · đủ CP4 |
| `data/DATA_CARD.md` | 2.4 | bản đầu CP2 |
| `eval/benchmark.csv` · `eval/metric_spec.yaml` | 2.4 | ≥10 câu + metric chốt CP2 · 20–30 câu CP3 |
| `codebase/` | 3.2, 3.3 | khung CP2 · AI thật CP3 |
| `eval/report.md` · `eval/README.md` | 4.1 (README mục 1–4 từ 2.4) | CP4 |
| `cost/personas.yaml` · `cost/cost-estimate.md` | 4.2 | thử 10 phiên CP3 · đủ CP4 |
| `validation/log.md` *(bonus)* | 4.3 | CP4 |
| `slides/outline.md` → `demo-slides.pdf` | 5.1 | CP4 |
| `reflection/TEMPLATE.md` → `reflection/<ten>.md` | 5.3 | 23:59 Thứ Bảy 28/11 |
| `AGENTS.md` · `docs/ai-usage.md` | khi dùng coding agent / AI | suốt |

## Bảy hạng mục bắt buộc — nằm ở file nào

| # | Hạng mục | File |
|---|---|---|
| 1 | Bằng chứng pain | `evidence/` (tổng hợp ở `evidence/summary.md`) |
| 2 | Impact có số | `spec.md` §2 |
| 3 | Thiết kế giải pháp | `spec.md` §4 |
| 4 | Bản chạy thử làm trọn lát cắt | `codebase/` · lệnh ở mục "Lệnh" |
| 5 | Định nghĩa "tốt" + bộ câu thử | `data/DATA_CARD.md` · `eval/` |
| 6 | Mô phỏng chi phí khi dùng thật | `cost/` |
| 7 | Slide + demo + video dự phòng | Mốc CP4: `demo-slides.pdf` ở thư mục gốc · video chưa có |
| + | *Bonus:* người dùng thử | `validation/log.md` |
