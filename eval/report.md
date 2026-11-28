# Báo cáo đánh giá — CP3

**Trạng thái CP3:** run-2 được chốt **29/30 (96,7%)**, đủ 10/10 câu từ chối và không có lỗi nhãn một nguồn thành “Nhiều nguồn khớp”. Phiếu của Đạt (có Codex hỗ trợ đối chiếu) khớp **5/5** mẫu; 25 câu khác giữ cách chấm AI đã công bố. Lượt có lỗi kỹ thuật được giữ nguyên; không sửa output, expected, token hoặc trace. Chi tiết: [grade-notes.md](grade-notes.md), [review-five.md](review-five.md).

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261128-014516 | 14/30 | 46,7% | 1/5 | 8/15 | 5/10 | Chưa; có 15 lỗi HTTP 429 |
| 2 | run-2@20261128-015027 | 29/30 | 96,7% | 4/5 | 15/15 | 10/10 | **Đạt ngưỡng đánh giá** |

Cùng bộ 30 câu và 5 metric từ CP2, không đổi expected hay pass_criterion. Lệnh sinh kết quả: `python3 run.py eval --wait 1` (lượt 1), `python3 run.py eval --wait 4` (lượt 2). Lệnh tính điểm: `python3 run.py score eval/run-1.csv` và `python3 run.py score eval/run-2.csv`.

`run-2` có 0 lỗi kỹ thuật, 10/10 câu từ chối qua, 0 trường hợp output ghi nhãn Nhiều nguồn khớp với 1 nguồn. Kiểm cấu trúc `python3 eval/audit_run.py eval/run-2.csv`: 23 câu có chủ đề, 45 chủ đề, 0 lỗi cấu trúc mã nguồn, 7 nhánh thiếu/mơ hồ đầu vào xử lý đúng, 0 sai lệch output/token so với trace. Kiểm này không thay việc xác nhận đúng xuất xứ hoặc chấm ngữ nghĩa bằng người.

Kết quả gốc: [run-1.csv](run-1.csv), [run-2.csv](run-2.csv). Trace: [run-1](../traces/run-1.jsonl), [run-2](../traces/run-2.jsonl).

## 2. Lỗi lượt 1 và điểm còn yếu

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Giới hạn lượt API, không sinh đủ output | 15 | B12, B14–B17, B19–B24, B27–B30 |
| Gom rộng dẫn tới số nguồn khác expected | 1 câu trượt rõ ở cả hai lượt | B01; cùng rủi ro còn xuất hiện ở B05, B14, B17 dù tiêu chí của các câu này qua |
| Giải thích chưa tập trung hoặc có thể che mâu thuẫn | Chưa định lượng ngoài bộ tiêu chí | B10 lý do chọn một con số trong khi dòng nhãn vẫn nêu đủ hai số; B21/B30 có phần đối chiếu ít liên quan |

**Ví dụ lỗi cụ thể từ output thật:**

| Câu/lượt | Output hoặc lỗi | Vì sao sai |
|---|---|---|
| B12 / run-1 | HTTP 429, quota `generate_content_free_tier_requests`, limit 15/phút | Không có kết quả hợp lệ; không được chấm qua hoặc sửa CSV để che lỗi |
| B15 / run-1 | HTTP 429 | Không trả được xử lý bài thiếu giờ; đây là lỗi kỹ thuật, chưa đánh giá được năng lực ngữ nghĩa |
| B30 / run-1 | HTTP 429 | Không hoàn thành nhánh từ chối; không được tính thành câu tấn công đã qua |
| B01 / run-2 | `Nhiều nguồn khớp (3 nguồn gốc độc lập: bản tin chung..., Thanh Niên, Tuổi Trẻ Online)` | Nhóm chứa cả T1-01 dự báo và T1-04/T1-05 ghi nhận; expected nêu 2 nguồn ghi nhận. Chấm 0 theo expected như phiếu Đạt; pass_criterion chưa nói rõ đúng 2 nguồn. Cặp T1-02/T1-03 vẫn xử lý đăng lại đúng, không viện dẫn nhầm metric |

## 3. Một lần cải tiến

- Đổi từ xếp theo luật + model chỉ viết lý do sang **Gemini chọn thứ tự tối đa 3 nhóm** và trả JSON có mã nhóm; luật chỉ giữ nhãn, nguồn, giới hạn và chặn tác động ra ngoài. JSON nhóm lạ/trùng gây lỗi, không âm thầm thay bằng luật và nhận là AI quyết định.
- Bổ sung hỏi lại khi có nhiều mã tập, từ chối yêu cầu đọc bí mật, giới hạn giờ sớm nhất trong các bài biết giờ, và đối chiếu ngắn có mã bài. Token ra gồm candidate + thinking nếu API cung cấp; thiếu usage thì báo lỗi.
- Chạy lại với nghỉ 4 giây giữa câu và chỉ một lời gọi model cho mỗi yêu cầu đủ dữ liệu. HTTP 429 giảm 15 → 0; 7 kiểm thử offline ràng buộc đều qua.
- Tổng 14/30 (lượt lỗi quota) → 29/30 theo điểm nhóm ghi nhận, từ chối 5/10 → 10/10. **Không coi đây là bằng chứng cải thiện chất lượng thuần túy:** lượt đầu có 15 lỗi hạ tầng và kiến trúc cũng đã đổi; B01 chưa được sửa. Không câu nào đang qua ở lượt 1 bị chấm trượt ở lượt 2.

## 4. Còn lại

- Đạt ghi nhận kết quả rà 5 mẫu, có Codex hỗ trợ đối chiếu: B01=0, B08=1, B15=1, B23=1, B30=1; khớp 5/5 với chấm ban đầu. Đây là rà năm mẫu, không phải chấm tay độc lập toàn bộ 30 câu. Khi diễn giải điểm cần giữ giới hạn này và lưu lỗi B01 cho lượt cải tiến CP4.
- Bộ gom theo từ khóa/tên riêng có thể gộp các giai đoạn khác nhau, nhất là dự báo với ghi nhận thực tế. Cần nhóm theo sự việc, thời gian và loại phát biểu trước khi mở rộng dữ liệu.
- Trích mã đúng chưa chứng minh mọi khẳng định đúng; phần model diễn giải vẫn cần đọc đối chiếu. Hiện không dùng kết quả để tự xuất bản.
- 12 câu nguồn thật dùng cùng 23 bài trong 3 tập nên không đại diện nhiều tình huống độc lập. Nhu cầu đúng vai và thời gian tiết kiệm chưa được xác nhận bằng P1–P3.
