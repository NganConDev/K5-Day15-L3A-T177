# Bằng chứng thử mô phỏng chi phí CP3

Đây là **10 phiên chạy thử**, không phải lượt đủ ≥50 phiên CP4. Bản khung ignore các file `simulate-try*`; trang này giữ số liệu tổng hợp để reviewer xem được trong repo.

- Lệnh: `python3 run.py simulate --try --wait 4 --rate-from eval/run-2.csv`.
- Run ID: `simulate-try@20261128-015622`.
- Model thực đo: `gemini-3.5-flash-lite`; seed 42; không đổi file CSV/trace do khung sinh.
- Tỉ lệ 29/30 lấy từ run-2 là **điểm nhóm ghi nhận, phiếu Đạt khớp 5/5 mẫu với Codex hỗ trợ đối chiếu**; chi phí/task vẫn là ước tính theo lượt 10 phiên.

| Phiên | Persona | Lượt | Token vào | Token ra | Lỗi |
|---|---|---:|---:|---:|---|
| S001 | chon_chu_de_hang_ngay | 1 | 2042 | 136 | Không |
| S002 | chon_chu_de_hang_ngay | 1 | 2414 | 195 | Không |
| S003 | theo_doi_thinh_thoang | 1 | 2460 | 86 | Không |
| S004 | chon_chu_de_hang_ngay | 1 | 2442 | 129 | Không |
| S005 | theo_doi_thinh_thoang | 1 | 2471 | 112 | Không |
| S006 | theo_doi_thinh_thoang | 1 | 2448 | 80 | Không |
| S007 | theo_doi_thinh_thoang | 1 | 2436 | 207 | Không |
| S008 | chon_chu_de_hang_ngay | 1 | 2442 | 145 | Không |
| S009 | theo_doi_thinh_thoang | 1 | 2442 | 129 | Không |
| S010 | theo_doi_thinh_thoang | 1 | 2071 | 182 | Không |

## Tóm tắt do khung sinh

# Tóm tắt mô phỏng simulate-try@20261128-015622

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| theo_doi_thinh_thoang | 6 | 1 | 2388 | 133 | 1.0 | 4.0 |
| chon_chu_de_hang_ngay | 4 | 1 | 2335 | 151 | 1.0 | 5.5 |
| nhieu_ca_noi_dung | 0 | 2 | — | — | — | — |

Tỉ lệ đạt dùng để tính: 29/30 (97%) — lượt run-2@20261128-015027

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (5 người) | Chi phí / tháng — cơ sở (20 người) | Chi phí / tháng — cao (50 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0011 | $0.0011 | $0.0011 | $0.1032 | $0.4128 | $1.03 | $0.0206 |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0046 | $0.0048 | $0.0048 | $0.4470 | $1.79 | $4.47 | $0.0894 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.0) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/10.


## Dấu kiểm file gốc cục bộ

- `cost/simulate-try.csv`: SHA-256 `caf52bdff7e327f4e5bbd0ad7486e39f8c6bcd3303a7fc764395a224e85615de`.
- `cost/simulate-try-summary.md`: SHA-256 `40466e699122853c73745ddd054db173fce161c79985fc0b87e341fec958a286`.
- `traces/simulate-try.jsonl`: SHA-256 `92d94a0e3d20693fd85b70b3fe4d0fb64a48afd0d0ecba63a0f628b127125559`.

Giới hạn: seed 42 trong 10 phiên chỉ rơi vào hai persona, persona nhiều ca chưa được lấy mẫu. Khung dùng chi phí trung bình thay cho persona chưa xuất hiện; kịch bản tháng chưa được xác thực. Giá model Hydrogen chỉ áp trên cùng token của Flash-Lite, chưa chạy Hydrogen hay đo chất lượng của nó. Các số quy mô/tần suất đều tự ước tính.
