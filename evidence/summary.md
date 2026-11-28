# Tổng hợp bằng chứng pain — bản CP3

## 1. Nguồn đã dùng và phạm vi kết luận

| Nguồn | Trạng thái | File |
|---|---|---|
| Đào dữ liệu | **Đạt ngưỡng:** 23 bài báo công khai, có script đếm lại, ≥5 ví dụ và 6 trích dẫn nguyên văn đã đối chiếu với bài gốc | [data-mining.md](data-mining.md), [count.py](count.py) |
| Phỏng vấn | Chưa có phỏng vấn người dùng thật. P1–P4 là biên bản mô phỏng (soạn bằng AI), không phải phỏng vấn người dùng thật, nên không được tính làm bằng chứng | [interviews/](interviews/) |
| Khảo sát | Chưa thực hiện | — |

## 2. Số chính

- Dữ liệu: **21/23 bài (91%)** chỉ dẫn lại một nguồn gốc chung theo cách đếm trong `data-mining.md`; **2/4 nhóm chủ đề** có ≥5 bài nhưng chỉ một nguồn gốc. Mẫu nhóm tự chọn, không đại diện toàn thị trường.
- Phỏng vấn: chưa có số đo thực địa về số lần/tháng hay số phút mỗi lần.

## 3. Trích dẫn nguyên văn và ví dụ (có nguồn)

Sáu câu dưới chép nguyên văn từ bài gốc, đối chiếu ngày 28/11/2026 (link ở cột `link` của dòng tương ứng trong [data/bai_bao.csv](../data/bai_bao.csv)):

1. “Lãnh đạo Mỹ không đưa ra căn cứ hay bằng chứng cho những cáo buộc này.” — VnExpress, T3-03.
2. “Tuy nhiên, ông không đưa ra bằng chứng chứng minh cáo buộc này.” — Báo Thanh Hóa, T3-04. Cả hai bài có nguồn gốc là bài đăng của ông Trump trên Truth Social.
3. “Tối 26/11, YouTuber, ca sĩ Hậu Hoàng thông báo cô mắc bệnh ung thư máu.” — Dân Trí, T2-01 (thuật lại thông báo của chính nhân vật).
4. “Theo nguồn tin của VnExpress, YouTuber Hậu Hoàng nhập viện Huyết học - Truyền máu Trung ương (Hà Nội) hôm 24/11.” — VnExpress, T2-02.
5. “Trung tâm Dự báo khí tượng thủy văn quốc gia phát đi bản tin cảnh báo về đợt mưa lớn diện rộng” — Tuổi Trẻ Online, T1-02 (dự báo dẫn từ bản tin chung; T1-03 dẫn cùng bản tin).
6. “Một số đoạn ngập sâu, phương tiện di chuyển chậm, có xe bị chết máy khi cố vượt qua vùng nước ngập.” — Thanh Niên, T1-04 (ghi nhận tại chỗ, nguồn độc lập).

Ví dụ bổ sung: T2-06 ghi nguồn “aFamily (dẫn Tiền Phong)”; T1-04/T1-05 cùng tin ngập 25/11 nhưng mỗi báo ghi nhận riêng.

## 4. Các nguồn có khớp nhau không

Data xác nhận hiện tượng: nhiều bài đăng không đồng nghĩa nhiều nguồn gốc (câu 1–3, 5). Data cũng cho thấy chỗ khó: T2-02 có **nguồn tin riêng** của VnExpress (câu 4), nên “cùng thuật lại một bài đăng” không đúng cho mọi bài trong T2 — cách nhận diện bằng dấu hiệu chữ có thể gom quá tay. Chưa có lời người dùng để đối chiếu chi phí thời gian.

## 5. Kết luận và quyết định

Giả thuyết CP1 (≥2/3 người đúng vai kể được một lần cụ thể) **chưa kiểm được** vì chưa có phỏng vấn thật. Data đạt ngưỡng cho hiện tượng mà lát cắt xử lý; nhóm giữ lát cắt và ghi rõ nhu cầu, thời gian tiết kiệm chưa được xác nhận. Impact ở `spec.md` §2 và `cost/personas.yaml` là **tự ước tính**.

## Lịch hẹn

Chưa có lịch hẹn mới được xác nhận trong phiên CP3; không điền giả.
