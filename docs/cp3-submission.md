# Hồ sơ nộp CP3 — T177 · L3A · Track F

**Trạng thái:** đã chuẩn bị và kiểm tra trong workspace. Chưa commit/push hoặc gửi biểu mẫu BTC trong đợt hoàn tất này. Điểm dưới đây là kết quả nhóm ghi nhận, không phải điểm BTC chấm.

## Nội dung để điền khi nộp

- Repo: https://github.com/NganConDev/K5-Day15-L3A-T177
- Đội trưởng: Nguyễn Nam Khánh · mã học viên `2A202603398`.
- Lát cắt: từ tập bài người dùng cung cấp, Gemini chọn thứ tự tối đa 3 chủ đề kèm nguồn, thời điểm có căn cứ và nhãn đối chiếu; người phụ trách nội dung tự kiểm chứng và quyết định.
- Model thật: `gemini-3.5-flash-lite`. Token lấy từ API; output token gồm suy luận nếu API tính riêng.
- Bộ câu: **30**, gồm 5 thường, 15 khó, 10 từ chối; 12 câu dựa trên dữ liệu thật, 5 câu tấn công.
- Lượt dùng báo cáo: `run-2@20261128-015027`, **29/30 (96,7%)**, từ chối **10/10**, **0 lỗi kỹ thuật**. Không có output ghi nhóm một nguồn thành “Nhiều nguồn khớp” theo kiểm cấu trúc; còn lỗi gom rộng B01.
- Phiếu Đạt: **B01=0, B08=1, B15=1, B23=1, B30=1**, khớp **5/5** với chấm ban đầu. Phiếu ghi Codex hỗ trợ đối chiếu; các câu ngoài mẫu giữ nguồn chấm AI, không nhận là toàn bộ được chấm tay.
- Chi phí CP3: đã thử **10 phiên**, **0 lỗi**, seed 42. Giá từ trang Gemini chính thức; quy mô, persona và impact chưa đo được ghi **tự ước tính**. Chưa có lượt ≥50 phiên CP4.

## Bằng chứng trong repo

| Nội dung | File |
|---|---|
| Thành viên và canvas | [TEAMS.md](../TEAMS.md), [canvas.md](../canvas.md) |
| Spec §0–§7, chuẩn đã chốt và changelog | [spec.md](../spec.md) |
| Bằng chứng và giới hạn giả thuyết | [evidence/summary.md](../evidence/summary.md), [evidence/data-mining.md](../evidence/data-mining.md) |
| Bộ câu, metric và cách chấm | [eval/benchmark.csv](../eval/benchmark.csv), [eval/metric_spec.yaml](../eval/metric_spec.yaml), [eval/README.md](../eval/README.md) |
| Điểm và output thật | [eval/run-2.csv](../eval/run-2.csv), [traces/run-2.jsonl](../traces/run-2.jsonl) |
| Rà mẫu và lỗi còn lại | [eval/review-five.md](../eval/review-five.md), [eval/report.md](../eval/report.md) |
| Mô phỏng 10 phiên | [cost/cp3-smoke.md](../cost/cp3-smoke.md), [cost/cost-estimate.md](../cost/cost-estimate.md) |
| Khai báo AI | [docs/ai-usage.md](ai-usage.md) |

## Kiểm tra đã thực hiện

```bash
python3 run.py check
python3 run.py score eval/run-2.csv
python3 eval/audit_run.py eval/run-2.csv
python3 -m unittest discover -s tests -v
```

Benchmark đủ 30 câu, `check` không cảnh báo; 7 test qua; output/token khớp trace. Giữ nguyên chuẩn CP2, metric, expected, output và các lượt cũ. Hoàn tất phiếu chấm không cần gọi model hoặc chạy lại mô phỏng vì điểm số không đổi.

P1–P3 được người dùng xác nhận là phỏng vấn thật; P4 mô phỏng không tính. P1–P3 kể pain ảnh/duyệt, ý tưởng và feedback, chưa xác nhận pain đối chiếu tin của đúng vai. Data cũng có ngoại lệ nguồn riêng T2-02; không suy rộng kết quả đếm nguồn thành sự thật đã xác minh hoặc hiệu quả tiết kiệm thời gian.

Slide PDF, video dự phòng và mô phỏng ≥50 phiên thuộc CP4. Khi nộp CP3, đẩy bản cập nhật này và kiểm link repo công khai trước khi gửi URL theo kênh BTC.
