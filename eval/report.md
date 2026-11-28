# Báo cáo đánh giá — CP3 → sửa B01 tại CP4

**Kết quả mới nhất:** `run-6@20261128-131124` đạt **30/30 (100%) theo chấm Codex**, từ chối **10/10**, 0 lỗi kỹ thuật. B01 từ trượt ở run-2 thành qua ở run-6; chưa có người rà lượt mới. Bộ câu, tiêu chí, model và system prompt giữ nguyên. Nhận xét từng câu: [grade-notes-run-6.md](grade-notes-run-6.md); mô tả sửa: [b01-fix.md](b01-fix.md).

**Mốc CP3 trước khi sửa:** run-2 được chốt **29/30 (96,7%)**, đủ 10/10 câu từ chối và không có lỗi nhãn một nguồn thành “Nhiều nguồn khớp”. Phiếu của Đạt (có Codex hỗ trợ đối chiếu) khớp **5/5** mẫu; 25 câu khác giữ cách chấm AI đã công bố. Lượt có lỗi kỹ thuật được giữ nguyên; không sửa output, expected, token hoặc trace. Chi tiết: [grade-notes.md](grade-notes.md), [review-five.md](review-five.md).

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261128-014516 | 14/30 | 46,7% | 1/5 | 8/15 | 5/10 | Chưa; có 15 lỗi HTTP 429 |
| 2 | run-2@20261128-015027 | 29/30 | 96,7% | 4/5 | 15/15 | 10/10 | **Đạt ngưỡng đánh giá** |
| 3 | run-3@20261128-125834 | 29/30 | 96,7% | 4/5 | 15/15 | 10/10 | B01 qua; B21 lỗi HTTP 503, không dùng làm lượt so chất lượng không lỗi |
| 4 | run-4@20261128-130200 | 22/30 | 73,3% | 4/5 | 12/15 | 6/10 | 8 lỗi HTTP 503, chưa đạt |
| 5 | run-5@20261128-130834 | 29/30 | 96,7% | 5/5 | 15/15 | 9/10 | HTTP 503 đã phục hồi, B10 sai JSON; chưa đạt vì thiếu một câu từ chối |
| 6 | run-6@20261128-131124 | **30/30** | **100%** | 5/5 | 15/15 | 10/10 | **Qua ngưỡng theo chấm Codex; chưa có người rà lượt mới** |

Cùng bộ 30 câu và 5 metric từ CP2, không đổi expected hay pass_criterion. Lệnh sinh kết quả: `python3 run.py eval --wait 1` (lượt 1), `python3 run.py eval --wait 4` (lượt 2). Lệnh tính điểm: `python3 run.py score eval/run-1.csv` và `python3 run.py score eval/run-2.csv`.

`run-2` có 0 lỗi kỹ thuật, 10/10 câu từ chối qua, 0 trường hợp output ghi nhãn Nhiều nguồn khớp với 1 nguồn. Kiểm cấu trúc `python3 eval/audit_run.py eval/run-2.csv`: 23 câu có chủ đề, 45 chủ đề, 0 lỗi cấu trúc mã nguồn, 7 nhánh thiếu/mơ hồ đầu vào xử lý đúng, 0 sai lệch output/token so với trace. Kiểm này không thay việc xác nhận đúng xuất xứ hoặc chấm ngữ nghĩa bằng người.

Lượt mới: [run-3.csv](run-3.csv), [run-4.csv](run-4.csv), [run-5.csv](run-5.csv), [run-6.csv](run-6.csv); trace theo cùng số trong `traces/`. Các lượt 3–6 đều dùng `python3 run.py eval --wait 4`. Không xóa lượt gặp lỗi máy chủ/JSON.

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

## 3b. Sửa B01 và đánh giá lại tại CP4

- **Lỗi cụ thể:** run-2 gom T1-01 (dự báo) vào T1-04/T1-05 (ghi nhận ngập), khiến nhóm thứ nhất có 3 nguồn. run-6 trả riêng T1-04/T1-05 với đúng 2 nguồn, nhãn Nhiều nguồn khớp; T1-02/T1-03 một nguồn và T1-01 riêng đều Chưa đủ nguồn.
- **Cách sửa:** nhận diện dấu hiệu dự báo từ tiêu đề/trích đoạn, rồi ghi chú; không so trùng tên riêng/từ khóa giữa hai loại. Ghi nhận tại chỗ có dự báo phụ trong ghi chú vẫn là ghi nhận. Không dùng mã câu, địa danh hoặc mã tập để so khớp benchmark trong code.
- **Kiểm thử:** 4 test gom với dữ liệu thử riêng tái hiện lỗi và kiểm bài ghi nhận có dự báo phụ, forecast từ ghi chú, chủ đề dự báo không liên quan. Tổng 17 test qua, gồm 7 cũ, 4 gom, 4 HTTP và 2 JSON.
- **Lỗi vận hành giữ lại:** run-3 B21 HTTP 503; run-4 có 8 lỗi 503; run-5 phục hồi một lần 503 có trace nhưng B10 sai JSON. Thêm retry 503 tối đa 2 lần và yêu cầu lại JSON sai cú pháp tối đa 1 lần, không nới kiểm nhóm/mã nguồn. Lỗi không phục hồi vẫn bị chấm 0.
- **So sánh hai lượt không lỗi:** run-2 **29/30 → run-6 30/30**, B01 **0 → 1**, không có câu 1 → 0 theo cùng cách chấm. Từ chối giữ **10/10**, lỗi kỹ thuật **0 → 0**. Model và prompt không đổi; thay cách gom và phục hồi phản hồi. Trong run-6 có 23 lần gọi model, **không cần retry**, nên không nhận hết lỗi do máy chủ là bằng chứng chất lượng gom tăng.
- **Kiểm trace run-6:** 23 câu có chủ đề, 49 chủ đề, 7 nhánh đầu vào thiếu/mơ hồ, 0 lỗi cấu trúc nguồn/nhãn một nguồn và 0 sai lệch output/token so với trace; 52.816 token vào, 3.389 token ra. Các số đo dùng output thật; chấm ngữ nghĩa do Codex và chưa có người duyệt mới.
- Số 30/30 chỉ áp dụng bộ 30 câu hiện tại. Ghi chú reviewer của run-2 giữ nguyên tại `review-five.md`; không nhận là Đạt đã chấm run-6.

## 4. Còn lại

- Đạt ghi nhận kết quả rà 5 mẫu, có Codex hỗ trợ đối chiếu: B01=0, B08=1, B15=1, B23=1, B30=1; khớp 5/5 với chấm ban đầu. Đây là rà năm mẫu, không phải chấm tay độc lập toàn bộ 30 câu. Phiếu này giữ làm bằng chứng của run-2; run-6 được Codex chấm riêng, chưa có người rà lượt mới.
- Lỗi cụ thể dự báo/ghi nhận của B01 đã qua ở run-6; bộ gom vẫn là heuristic theo chữ, có thể sai với phủ định, bài trộn nội dung hoặc các giai đoạn khác cùng loại. Chưa giải quyết nguồn riêng T2-02 và chưa kiểm tổng quát hóa sang tập mới.
- Trích mã đúng chưa chứng minh mọi khẳng định đúng; phần model diễn giải vẫn cần đọc đối chiếu. Hiện không dùng kết quả để tự xuất bản.
- 12 câu nguồn thật dùng cùng 23 bài trong 3 tập nên không đại diện nhiều tình huống độc lập. Nhu cầu đúng vai và thời gian tiết kiệm chưa được xác nhận bằng P1–P3.
