# Tổng hợp bằng chứng pain — bản CP3

## 1. Nguồn đã dùng và phạm vi kết luận

| Nguồn | Trạng thái | File |
|---|---|---|
| Đào dữ liệu | **Đạt ngưỡng:** 23 bài báo công khai, có script đếm lại, ≥5 ví dụ và 6 trích dẫn nguyên văn đã đối chiếu với bài gốc | [data-mining.md](data-mining.md), [count.py](count.py) |
| Phỏng vấn | **P1–P3 là phỏng vấn người thật**, theo xác nhận của người dùng ngày 28/11; P1–P3 là ba vai khác nhau. P4 là mô phỏng và không tính | [P1](interviews/P1.md), [P2](interviews/P2.md), [P3](interviews/P3.md), [P4](interviews/P4.md) |
| Khảo sát | Chưa thực hiện | — |

P1–P3 được giữ nguyên nội dung biên bản; không thêm người, câu trả lời hoặc trích dẫn. P4 bị loại khỏi số người và mọi kết luận thực địa.

## 2. Số chính

- Dữ liệu: **21/23 bài (91%)** chỉ dẫn lại một nguồn gốc chung theo cách đếm trong `data-mining.md`; **2/4 nhóm chủ đề ở CP3** có ≥5 bài nhưng chỉ một nguồn gốc; khi sửa bộ gom ở CP4, mẫu số thành **5 nhóm**, nên là **2/5**. Tổng bài dẫn lại không đổi; lịch sử và cách đếm ở `data-mining.md` §6. Mẫu nhóm tự chọn, không đại diện toàn thị trường.
- P1: quản lý fanpage kể việc tìm ảnh và chờ duyệt; khoảng **20 bài/tháng**, khoảng **75 phút** cho lần gần nhất, gồm cả chuẩn bị bài và chờ duyệt.
- P2: creator TikTok kể việc quản lý ý tưởng và sửa hook; **12 video/tháng**, khoảng **150 phút** cho video gần nhất, gồm quay và dựng.
- P3: creator freelance kể việc theo dõi feedback và phiên bản; khoảng **8 brief/tháng, 24 bài ngắn**, khoảng **180 phút/brief**, chưa tính thời gian chờ feedback.
- Ba biên bản thật không mô tả một lần cụ thể phát hiện chủ đề tin muộn hoặc nhầm bài đăng lại là nguồn độc lập. Vì vậy chúng chưa xác nhận pain đúng vai của lát cắt; toàn thời gian sản xuất cũng không được dùng làm thời gian tiết kiệm của giải pháp.

| Mã | Vai | Pain được kể | Tần suất theo biên bản | Thời gian lần gần nhất | Giới hạn |
|---|---|---|---|---|---|
| P1 | Quản lý fanpage cửa hàng | Tìm ảnh và chờ duyệt | Khoảng 20 bài/tháng | Khoảng 75 phút/bài | Chưa tách thời gian tìm/đối chiếu nguồn |
| P2 | Creator video TikTok | Lưu ý tưởng và sửa hook | 12 video/tháng | Khoảng 150 phút/video | Bao gồm quay/dựng, không phải đối chiếu nguồn |
| P3 | Creator freelance | Feedback và phiên bản | Khoảng 8 brief/tháng, 24 bài ngắn | Khoảng 180 phút/brief | Chưa tính chờ feedback; không nhân 180 phút với 24 bài |

## 3. Trích dẫn nguyên văn và ví dụ (có nguồn)

Ba câu dưới là nguyên văn trong biên bản phỏng vấn thật:

1. “Có ý tưởng rồi mà tìm ảnh với chờ duyệt mới là đoạn kéo dài nhất.” — [P1](interviews/P1.md).
2. “Tao hay nghĩ được hook lúc đang lướt, nhưng tới lúc làm thì không nhớ mình lưu nó ở đâu.” — [P2](interviews/P2.md).
3. “Tao không ngại viết lại, chỉ sợ sửa xong rồi lại không biết bản nào khách chốt.” — [P3](interviews/P3.md).

Sáu câu dưới chép nguyên văn từ bài gốc, đối chiếu ngày 28/11/2026; URL ở cột `link` của dòng tương ứng trong [data/bai_bao.csv](../data/bai_bao.csv):

4. “Lãnh đạo Mỹ không đưa ra căn cứ hay bằng chứng cho những cáo buộc này.” — VnExpress, T3-03.
5. “Tuy nhiên, ông không đưa ra bằng chứng chứng minh cáo buộc này.” — Báo Thanh Hóa, T3-04.
6. “Tối 26/11, YouTuber, ca sĩ Hậu Hoàng thông báo cô mắc bệnh ung thư máu.” — Dân Trí, T2-01.
7. “Theo nguồn tin của VnExpress, YouTuber Hậu Hoàng nhập viện Huyết học - Truyền máu Trung ương (Hà Nội) hôm 24/11.” — VnExpress, T2-02.
8. “Trung tâm Dự báo khí tượng thủy văn quốc gia phát đi bản tin cảnh báo về đợt mưa lớn diện rộng” — Tuổi Trẻ Online, T1-02.
9. “Một số đoạn ngập sâu, phương tiện di chuyển chậm, có xe bị chết máy khi cố vượt qua vùng nước ngập.” — Thanh Niên, T1-04.

Ví dụ bổ sung: T2-06 ghi nguồn “aFamily (dẫn Tiền Phong)”; T1-04/T1-05 cùng tin ngập 25/11 nhưng mỗi báo ghi nhận riêng. Trong đợt CP3 chưa kiểm lại toàn văn của mọi URL ngoài các câu trích đã nêu.

## 4. Các nguồn có khớp nhau không

Data xác nhận hiện tượng nhiều bài đăng không đồng nghĩa nhiều nguồn gốc. Data cũng cho thấy chỗ khó: T2-02 có **nguồn tin riêng** của VnExpress, nên không phải mọi bài T2 đều chỉ thuật lại cùng một bài đăng; cách nhận diện bằng dấu hiệu chữ có thể gom quá tay. P1–P3 hỗ trợ các pain ảnh/duyệt, ý tưởng và feedback; chưa hỗ trợ chi phí đối chiếu nguồn của đúng vai chọn tin. Hai nguồn vì vậy chỉ khớp một phần.

## 5. Kết luận và quyết định

Giả thuyết CP1 (≥2/3 người đúng vai kể được một lần cụ thể) **chưa được xác nhận**, vì P1–P3 là người thật nhưng không phải đúng vai phụ trách chọn/đối chiếu tin và không kể ví dụ phù hợp với điều kiện đó. Data đạt ngưỡng cho hiện tượng mà lát cắt xử lý; nhóm giữ lát cắt để thử tính khả thi trên tập dữ liệu sẵn có và ghi rõ nhu cầu, thời gian tiết kiệm chưa được xác nhận. Impact ở `spec.md` §2 và `cost/personas.yaml` là **tự ước tính**.

## Lịch hẹn

Chưa có lịch hẹn mới được xác nhận trong phiên CP3; không điền giả.
