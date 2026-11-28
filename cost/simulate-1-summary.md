# Tóm tắt mô phỏng simulate-1@20261128-131940

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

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
