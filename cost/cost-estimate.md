# Ước tính chi phí — bản CP3

## 1. Persona, quy mô và nguồn

Cấu hình ở [personas.yaml](personas.yaml). Quy mô thử 5/20/50 người, tỉ lệ persona 50%/30%/20%, tần suất 8/22/44 phiên/tháng và số lượt 1/1/2 là **tự ước tính**, chưa phải hành vi đo được của người trực tiếp chọn tin. Không lấy số người của lớp học hoặc số sản phẩm nội dung trong P1–P3 làm số khách hàng.

Giá Standard trả tiền được đọc từ [bảng chính thức Gemini](https://ai.google.dev/gemini-api/docs/pricing) ngày 28/11/2026: Flash-Lite 3.5 vào $0,30/ra $2,50 và Hydrogen 4 vào $1,50/ra $7,50 trên 1 triệu token, output gồm token suy luận. Không dùng miễn phí để suy ra chi phí vận hành bằng 0. Chưa tính thuế, hạ tầng, thu thập dữ liệu và thời gian duyệt.

## 2. Lượt đã đo

Đã chạy 10 phiên, seed 42, 0 lỗi, bằng `gemini-3.5-flash-lite`; chi tiết từng phiên và bảng khung sinh ở [cp3-smoke.md](cp3-smoke.md). Trace/CSV `simulate-try` giữ cục bộ theo quy định của khung; đây chưa phải lượt ≥50 phiên CP4.

Tỉ lệ task thành công dùng tính là 29/30 từ run-2, **điểm nhóm ghi nhận, phiếu của Đạt khớp 5/5 mẫu với Codex hỗ trợ đối chiếu**. Token đo thật từ API; tỉ lệ đạt và chi phí/task cần rà lại sau khi có người duyệt.

## 3. Kết quả

| Mô hình áp giá | Chi phí/phiên | Chi phí/task thành công | Tháng thấp (5) | Cơ sở (20) | Cao (50) |
|---|---:|---:|---:|---:|---:|
| Flash-Lite 3.5, model thực đo | khoảng $0,0011 | khoảng $0,0011 | $0,1032 | $0,4128 | $1,03 |
| Hydrogen 4, chỉ áp giá lên cùng token | khoảng $0,0046 | khoảng $0,0048 | $0,4470 | $1,79 | $4,47 |

Không dùng dòng Hydrogen làm bằng chứng tốc độ/chất lượng hoặc hóa đơn thực của model đó. Tokenizer, suy luận và output của model khác có thể làm chi phí thật khác mô phỏng.

## 4. Đáng làm không và phần tiếp theo

Chi phí token trong kịch bản nhỏ thấp, nhưng chưa thể kết luận lợi ích lớn hơn chi phí tổng vì thời gian tiết kiệm và nhu cầu đúng vai chưa đo. Giả định công sức 20 phút/phiên trong spec §2 và mục tiêu giảm 5 phút đều là tự ước tính, không phải kết quả thử người dùng.

10 phiên chưa có mẫu persona nhiều ca, nên khung dùng trung bình chung cho phần đó; chưa đại diện workload. CP4 cần chạy ≥50 phiên và rà độ phủ persona, duyệt điểm đánh giá, đo thêm thời gian thật, rồi mới chốt chi phí/task và quy mô áp dụng. Chưa quy đổi VND khi chưa kiểm tỷ giá.
