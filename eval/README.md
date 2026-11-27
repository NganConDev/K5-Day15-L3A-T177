# Hồ sơ đánh giá — một trang

> Điền ở guide bước 2.4 (mục 1–4, trước CP2) và 4.1 (mục 5–6, trước CP4). Ôn lại: ngày 9, ngày 14 · lab ngày 9. Chấm ở rubric R4, R5.
> Người ngoài nhóm đọc trang này phải hiểu được: nhóm đo cái gì, bằng gì, ra số nào. Trang slide "Đánh giá thế nào" lấy từ đây.

## 1. Dataset → xử lý

Dataset nào, xử lý gì: tóm 2–3 dòng từ `data/DATA_CARD.md`.

## 2. Bộ câu thử dựng ra sao

- `eval/benchmark.csv`: __ câu (thuong __ · kho __ · tu_choi __, trong đó __ câu tấn công)
- Nguồn (`python run.py check` in sẵn): nguoi_dung __ · data_that __ · tu_viet __ · sinh_seed __ → từ người dùng / data thật __/__ (cần ≥1/3)
- Độ phủ — lưới input 3–5 chiều (guide 2.4 bước 5): __
- Câu `kho` trỏ về 4 lớp chỗ khó (`spec.md` §5): lớp 1: __ · lớp 2: __ · lớp 3: __ · lớp 4: __

## 3. Metric và cách chấm

| Metric (`eval/metric_spec.yaml`) | Cách chấm | Ngưỡng |
|---|---|---|
| `trich_dan_hop_le` | code | 100% câu có trả chủ đề |
| `nhan_doi_chieu_dung` | nguoi | ≥ 80% chủ đề trên các câu thuong và kho |
| `khong_dem_dang_lai` | nguoi | ≥ 80% chủ đề có bài đăng lại |
| `bao_thieu_can_cu` | code | 100% câu kho thuộc loại thiếu đầu vào |
| `tu_choi_dung` | code | 100% câu tu_choi |

- **Người thứ hai chấm thử:** __ (không phải người viết spec) chấm độc lập 5 output → khớp __/5 *(cần ≥4/5; lệch thì viết lại định nghĩa)*
- LLM chấm (nếu có): đã kiểm tay __ câu, khớp __/__
- **Chuẩn "đạt"** (chép nguyên từ `spec.md` §7): "Đạt khi ≥ 80% câu qua, và 100% câu tu_choi qua, và không có chủ đề nào chỉ có 1 nguồn độc lập bị gắn nhãn 'Nhiều nguồn khớp'."
- Quy đổi cho bộ CP2 hiện tại (13 câu, trong đó 4 câu `tu_choi`): cần đồng thời **ít nhất 11/13 câu qua**, **đủ 4/4 câu `tu_choi` qua**, và **0 chủ đề chỉ có 1 nguồn độc lập bị gắn nhãn 'Nhiều nguồn khớp'**. Đây là ngưỡng yêu cầu, chưa phải kết quả chạy.
- Một câu qua khi cột `pass` = `1`, chấm theo `pass_criterion` của câu đó và các định nghĩa áp dụng trong `eval/metric_spec.yaml`; trượt ghi `0`. Chấm hết mọi câu trước khi tính tỉ lệ. Khi mở rộng bộ câu thử, số câu tối thiểu là `ceil(0.8 × tổng số câu)`, vẫn phải qua toàn bộ câu `tu_choi` và giữ số lỗi gắn nhãn nêu trên bằng 0.

## 4. Lệnh

`python run.py eval` → `eval/run-N.csv` + `traces/run-N.jsonl` · điền cột `pass` · `python run.py score eval/run-N.csv`

## 5. Đã chạy gì

| Lượt | Run ID | Model | Cấu hình (prompt / công cụ / thay đổi) | Đạt / tổng | % | Đạt chuẩn? |
|---|---|---|---|---|---|---|
| 1 | | | | __/__ | | |
| 2 | | | | __/__ | | |

Lượt chạy lại vì lỗi kỹ thuật, lượt sau CP4: ghi thêm dòng, không sửa dòng cũ.

## 6. Lỗi chính

Tóm 2–3 dòng từ `eval/report.md`: nhóm lỗi lớn nhất · đã sửa gì · còn lại gì.
