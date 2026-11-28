# Ước tính chi phí — bản CP4, 50 phiên

## 1. Kết quả chính

Đã chạy **50 phiên / 58 lượt hỏi**, seed **42**, bằng **gemini-3.5-flash-lite** trên bản sửa B01. **0/50 phiên lỗi cuối cùng**. Đây là mô phỏng gọi API thật, không phải 50 người dùng thực tế hoặc hóa đơn đã thanh toán.

| Số đo | Kết quả |
|---|---:|
| Token vào lấy từ API | 115.550 |
| Token ra, gồm thinking nếu API cung cấp | 6.981 |
| Lần gọi API thành công | 49 |
| Lần gọi HTTP 503 đã phục hồi | 5 |
| Tổng lần gọi API, gồm lần thử lại | 54 |
| Lượt dừng trước khi gọi model | 9/58 |
| Phiên không gọi model | 7/50 |
| Tổng chi phí token có usage, áp giá Standard Flash-Lite | **$0.0521175** |
| Chi phí bình quân / phiên | **$0.00104235** |
| Chi phí / task thành công theo công thức khung | **$0.00104235** |

Tỷ lệ đạt dùng quy đổi task là **30/30 từ `run-6@20261128-131124`**, do Codex chấm, chưa có người rà lượt mới. Mô phỏng này đo token và lỗi vận hành; **không chấm lại độ đúng của 58 output**, không nhận là toàn bộ workload thực tế có tỷ lệ thành công 100%. Giá trị chi phí/task sẽ thay đổi khi tỷ lệ đạt hoặc cách định nghĩa task thay đổi.

## 2. Lệnh, dữ liệu và khả năng chạy lại

```bash
python3 run.py simulate --wait 4 --rate-from eval/run-6.csv
```

- Run ID: **`simulate-1@20261128-131940`**, chạy ngày 28/11/2026, bắt đầu 13:19 giờ Việt Nam.
- Kết quả nguyên do khung sinh: [simulate-1.csv](simulate-1.csv), [simulate-1-summary.md](simulate-1-summary.md), [trace](../traces/simulate-1.jsonl). Không sửa các file này sau khi chạy.
- Cấu hình: [personas.yaml](personas.yaml), `sessions: 50`, seed 42, ba persona; mẫu 26 phiên ít dùng, 16 phiên hằng ngày, 8 phiên nhiều ca. Cả ba persona có mẫu thực đo, không phải dùng trung bình chung thay persona chưa xuất hiện như lần thử 10 phiên.
- Đầu vào lấy ngẫu nhiên từ 20 câu `thuong`/`kho` trong benchmark, có cả tập báo thật và synthetic, có cả đầu vào thiếu/mơ hồ. Chín lượt không gọi model do hỏi lại hoặc thiếu căn cứ, vẫn tính trong tổng workload và làm giảm chi phí bình quân. Persona nhiều ca gồm hai lượt độc lập, chưa mô phỏng lịch sử hội thoại.
- `--rate-from` trỏ đúng [eval/run-6.csv](../eval/run-6.csv), cùng model/bản workflow đang đo; không lấy tỷ lệ của run-2 trước sửa B01.
- Đối chiếu độc lập sau chạy: đủ 50 session và 58 case theo kế hoạch seed 42; tổng `model_calls`, `tool_calls`, token và `tokens_by_model` của từng phiên đều khớp trace. Code, cấu hình và file CP3 giữ nguyên trong suốt lượt chạy.

## 3. Giá và các giả định

Giữ giá đã đọc từ [bảng Gemini chính thức](https://ai.google.dev/gemini-api/docs/pricing) ngày 28/11/2026, **Standard paid / 1 triệu token văn bản**:

| Model áp giá | Vào | Ra, gồm suy luận | Ý nghĩa |
|---|---:|---:|---|
| gemini-3.5-flash-lite | $0.30 | $2.50 | Model được gọi thật trong lượt này |
| gemini-4-hydrogen | $1.50 | $7.50 | Chỉ áp giá lên cùng token của Flash-Lite, chưa chạy model này |

Không dùng giá miễn phí để nhận chi phí vận hành bằng 0. Mô phỏng không bật công cụ Search/Maps hay cache tường minh. Các lần HTTP 503 không có usage nên không ước lượng thêm token cho chúng; trace vẫn giữ đầy đủ lỗi và thời gian thử lại. Con số trên là giá áp cho token đo được, không phải bằng chứng các request lỗi không bao giờ bị tính phí.

Quy mô **5/20/50 người**, share **50%/30%/20%**, tần suất **8/22/44 phiên/người/tháng** và **1/1/2 lượt/phiên** đều **tự ước tính**. Chưa có dữ liệu vận hành của người trực tiếp chọn tin để xác nhận. Không dùng số người lớp học hoặc số sản phẩm nội dung trong P1–P3 làm số khách hàng.

## 4. Bảng do khung sinh

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| theo_doi_thinh_thoang | 26 | 1 | 1998 | 125 | 0.9 | 3.7 |
| chon_chu_de_hang_ngay | 16 | 1 | 1932 | 100 | 1.0 | 3.8 |
| nhieu_ca_noi_dung | 8 | 2 | 4086 | 267 | 1.9 | 7.6 |

Tỉ lệ đạt dùng để tính: 30/30 (100%) — lượt run-6@20261128-131124

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-6.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (5 người) | Chi phí / tháng — cơ sở (20 người) | Chi phí / tháng — cao (50 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0010 | $0.0010 | $0.00090 | $0.1289 | $0.5156 | $1.29 | $0.0258 |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0045 | $0.0045 | $0.0039 | $0.5568 | $2.23 | $5.57 | $0.1114 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.2) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.


Dòng Hydrogen là **đo trên model Flash-Lite, tính giá Hydrogen**; chưa có phép so tốc độ/chất lượng hay số token thật của Hydrogen. Chi phí tháng dùng trọng số persona cấu hình × tần suất/tháng × chi phí/phiên riêng persona; không lấy tần suất mẫu ngẫu nhiên 26/16/8 làm cơ cấu người dùng.

## 5. Diễn giải và giới hạn

- Ở kịch bản cơ sở 20 người, chi phí token Flash-Lite khoảng **$0.5156/tháng**; mức thấp 5 người **$0.1289**, mức cao 50 người **$1.2891**. Áp giá Hydrogen tương ứng khoảng **$0.5568 / $2.2272 / $5.5681**.
- Chưa tính thuế, hạ tầng, thu thập/kiểm nguồn, thời gian biên tập, biến động giá và giới hạn quota. Không quy đổi VND khi chưa kiểm tỷ giá.
- Mục tiêu giảm 5 phút/phiên và tổng công sức ở spec §2 là **tự ước tính**, chưa đo tiết kiệm thực tế. Giá token thấp chưa đủ để kết luận có nhu cầu hay lợi ích lớn hơn chi phí tổng.
- Nguồn và kiểu câu ít, persona giả định, cùng một model được chạy; cần workload người dùng thật và người rà độ đúng trước khi triển khai. Khung dùng tỷ lệ đạt theo từng câu để quy đổi task/phiên nên phiên nhiều lượt cần được đo task thành công riêng khi có dữ liệu thực tế.

## 6. Lịch sử CP3 giữ nguyên

Lượt thử 10 phiên trước sửa B01 dùng run-2 và số token khác, giữ ở [cp3-smoke.md](cp3-smoke.md). Kết quả CP3 không bị ghi đè hoặc gán cho model/workflow hiện tại. Lượt 50 phiên này hoàn thành phần mô phỏng chi phí CP4; PDF slide và video dự phòng là công việc riêng.
