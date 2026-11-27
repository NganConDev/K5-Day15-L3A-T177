# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Hoàn thiện hồ sơ CP1 | Codex | Rà README; chuyển khung về gốc; soạn canvas, thẻ đề F, phân công dự kiến, giả thuyết và kế hoạch kiểm; chạy kiểm có sẵn | Cần rà phạm vi, mẫu thẻ đề BTC và phân công; chưa ghi nhận đã được nhóm duyệt | Nguyễn Nam Khánh điều phối; mỗi thành viên rà phần mình |
| Câu hỏi phỏng vấn dự kiến CP1 | Codex | Soạn câu hỏi về hành vi gần nhất trong `evidence/research-plan.md`, kèm cách ghi bằng chứng ngược | Cần rà câu dẫn dắt và hỏi người thật; chưa tạo biên bản hoặc trích dẫn | Nguyễn Thị Hương Giang |
| Thiết kế và code bản chạy thử CP2 | Claude Code | Hỗ trợ soạn nháp sơ đồ §4, kịch bản §5–§6, metric, câu thử từ chối/tấn công và code workflow | Nhóm duyệt và chốt metric, chuẩn "đạt"; chạy `run.py check` và `eval --try` | Nguyễn Nam Khánh |
| Prompt / thiết kế lời gọi mô hình | | | | |
| Đào data (viết script đếm, gợi ý nhãn) | | | Kiểm tay __ dòng, khớp __ | |
| Rà câu hỏi phỏng vấn / khảo sát | | Chỉ rà câu dẫn dắt | | |
| Mở rộng benchmark CP3 lên 30 câu | Codex | Giữ B01–B13; soạn B14–B20 từ mã bài trong data thật, B21–B30 là kịch bản tự viết; ghi AI soạn trong `source`, bổ sung độ phủ và cập nhật số câu | Đã kiểm cấu trúc, mã nguồn và việc giữ câu gốc bằng lệnh; Đạt phụ trách rà nội dung/cách chấm, chưa ghi nhận rà độc lập hay kết quả chạy cho câu mới | Vũ Quốc Đạt |
| Sinh data `synthetic` (nếu có) | | | Seed __ · kiểm tay __ dòng | |
| Chấm cột `pass` bằng LLM (nếu có) | | | Kiểm tra thủ công __ câu thử, khớp __/__ | |
| Slide, văn bản | | | | |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
