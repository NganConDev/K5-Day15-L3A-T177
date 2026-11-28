# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Hoàn thiện hồ sơ CP1 | Codex | Rà README; chuyển khung về gốc; soạn canvas, thẻ đề F, phân công dự kiến, giả thuyết và kế hoạch kiểm; chạy kiểm có sẵn | Cần rà phạm vi, mẫu thẻ đề BTC và phân công; chưa ghi nhận đã được nhóm duyệt | Nguyễn Nam Khánh điều phối; mỗi thành viên rà phần mình |
| Câu hỏi phỏng vấn dự kiến CP1 | Codex | Soạn câu hỏi về hành vi gần nhất trong `evidence/research-plan.md`, kèm cách ghi bằng chứng ngược | Cần rà câu dẫn dắt và hỏi người thật; chưa tạo biên bản hoặc trích dẫn | Nguyễn Thị Hương Giang |
| Thiết kế và code bản chạy thử CP2 | Claude Code | Hỗ trợ soạn nháp sơ đồ §4, kịch bản §5–§6, metric, câu thử từ chối/tấn công và code workflow | Nhóm duyệt và chốt metric, chuẩn "đạt"; chạy `run.py check` và `eval --try` | Nguyễn Nam Khánh |
| AI core và nối Gemini CP3 | Codex | REST generateContent, token usage gồm thinking; Gemini chọn thứ tự JSON, kiểm nhóm/mã nguồn và hỏi lại đầu vào mơ hồ; thêm kiểm thử offline | Đã chạy API thật và 7 kiểm thử; người dùng cần rà thiết kế và lỗi B01 còn lại | Nguyễn Nam Khánh |
| Tổng hợp bằng chứng CP3 | Codex | Chạy lại count.py; trích ví dụ từ dữ liệu và biên bản, ghi nhận bằng chứng ngược | P1–P3 là phỏng vấn người thật; P4 là mô phỏng và không tính bằng chứng; 6 trích dẫn báo được đối chiếu nguyên văn với bài gốc ngày 28/11 | Nguyễn Thị Hương Giang |
| Rà câu hỏi phỏng vấn / khảo sát | | Chỉ rà câu dẫn dắt | | |
| Mở rộng benchmark CP3 lên 30 câu | Codex | Giữ B01–B13; soạn B14–B20 từ mã bài trong data thật, B21–B30 là kịch bản tự viết; ghi AI soạn trong `source`, bổ sung độ phủ và cập nhật số câu | Đã kiểm cấu trúc, mã nguồn và việc giữ câu gốc bằng lệnh; Đạt phụ trách rà nội dung/cách chấm, đã có run-1/run-2; Phiếu Đạt khớp 5/5 mẫu, Codex hỗ trợ đối chiếu; không nhận là chấm tay toàn bộ | Vũ Quốc Đạt |
| Dữ liệu synthetic trong phiên CP3 | Không sinh thêm | Giữ nguyên 14 bài mẫu, không bổ sung người hay trả lời phỏng vấn giả | Có nhãn synthetic trong data card; không tính vào bằng chứng pain | Vũ Quốc Đạt |
| Chấm cột pass CP3 | Codex | Chấm đủ 30 câu từng lượt theo expected, pass_criterion và metric, chỉ sửa pass/ghi_chu; ghi rõ tác giả AI | Phiếu Đạt trong review-five.md khớp 5/5 mẫu, có Codex hỗ trợ đối chiếu; 25 câu còn lại giữ nguồn chấm AI, điểm nhóm ghi nhận 29/30 | Vũ Quốc Đạt |
| Sửa gom dự báo ở CP4 | Codex | Tách dự báo trước khi so tên riêng/từ khóa; thử lại có giới hạn khi HTTP 503 hoặc JSON sai cú pháp, giữ mọi lần gọi trong trace; thêm 10 test với dữ liệu thử riêng; giữ benchmark và kết quả cũ | 17 test offline qua; lượt mới chấm từ output thật và ghi nguồn AI, chưa nhận là Đạt đã duyệt lượt mới | Nguyễn Nam Khánh, Vũ Quốc Đạt |
| Mô phỏng chi phí CP4 đủ 50 phiên | Codex | Chạy simulate với seed 42 và rate-from run-6; kiểm đếm/usage từng session so trace, tính lại giá và cập nhật báo cáo | 50 phiên/58 lượt, 0 lỗi phiên; giữ 5 HTTP503 phục hồi trong trace; persona/quy mô tự ước tính, tỷ lệ task dùng chấm AI run-6; chưa gọi Hydrogen | Chu Thân Nhất |
| Văn bản và chi phí CP3 | Codex | Điền spec, báo cáo, persona tự ước tính, giá có nguồn và chạy 10 phiên thật; không viết slide CP4 | Giá đọc từ trang Gemini chính thức; persona/quy mô và mục tiêu thời gian chưa xác minh, đã ghi nhãn; điểm dùng tính chi phí là 29/30 đã chốt | Chu Thân Nhất |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
