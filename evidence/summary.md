# Tổng hợp bằng chứng pain — bản CP3

## 1. Nguồn đã dùng và phạm vi kết luận

| Nguồn | Trạng thái | File |
|---|---|---|
| Đào dữ liệu | 23 bài, có script đếm lại và ≥5 ví dụ; nguồn chính cho hiện tượng nhiều bài cùng nguồn gốc | [data-mining.md](data-mining.md), [count.py](count.py) |
| Phỏng vấn | P1–P3 được người dùng xác nhận là phỏng vấn thật trong phiên hoàn thiện ngày 28/11; ba vai khác nhau, không gộp thành 3 người đúng vai phụ trách chọn tin | [P1](interviews/P1.md), [P2](interviews/P2.md), [P3](interviews/P3.md) |
| Mô phỏng | P4 là phỏng vấn mô phỏng, loại khỏi mọi số người/phát ngôn thực địa | [P4](interviews/P4.md) |
| Khảo sát | Chưa thực hiện | Không có kết quả để tính |

Xác nhận P1–P3 là thật sửa thông tin cũ trong summary; không sửa nội dung biên bản và không nhận các số trong P4 là số đo.

## 2. Số chính

- Dữ liệu: **21/23 bài (91%)** chỉ dẫn lại một nguồn gốc chung theo ghi chú và cách đếm trong `data-mining.md`; **2/4 nhóm chủ đề** có ≥5 bài nhưng chỉ một nguồn gốc. Mẫu nhóm tự chọn, không đại diện toàn thị trường.
- Phỏng vấn ghi nhận các pain khác nhau, chưa có biên bản nào mô tả một lần cụ thể phát hiện chủ đề muộn hoặc chọn nhầm vì đếm nguồn độc lập. Đây là **chưa ghi nhận**, không phải bằng chứng người đó không bao giờ gặp pain.

| Mã | Vai | Pain được kể | Tần suất theo biên bản | Thời gian lần gần nhất | Giới hạn |
|---|---|---|---|---|---|
| P1 | Quản lý fanpage cửa hàng | Tìm ảnh và chờ duyệt | Khoảng 20 bài/tháng | Khoảng 75 phút/bài | Toàn quy trình chuẩn bị bài, chưa tách thời gian chọn/kiểm nguồn |
| P2 | Creator video TikTok | Lưu ý tưởng và sửa hook | 12 video/tháng | Khoảng 150 phút/video | Bao gồm quay/dựng, không phải thời gian đối chiếu nguồn |
| P3 | Creator freelance | Feedback và phiên bản | Khoảng 8 brief/tháng, tương đương 24 bài ngắn | Khoảng 180 phút/brief | Chưa tính chờ feedback; không nhân 180 phút với 24 bài |

Không cộng tần suất giữa các vai hoặc dùng tổng thời gian sản xuất làm thời gian sẽ tiết kiệm bởi lát cắt.

## 3. Ví dụ và trích dẫn có nguồn

Ba trích dẫn dưới là nguyên văn theo biên bản đã được xác nhận thật:

1. “Có ý tưởng rồi mà tìm ảnh với chờ duyệt mới là đoạn kéo dài nhất.” — [P1](interviews/P1.md).
2. “Tao hay nghĩ được hook lúc đang lướt, nhưng tới lúc làm thì không nhớ mình lưu nó ở đâu.” — [P2](interviews/P2.md).
3. “Tao không ngại viết lại, chỉ sợ sửa xong rồi lại không biết bản nào khách chốt.” — [P3](interviews/P3.md).

Năm ví dụ dưới trỏ đúng dòng trong [data/bai_bao.csv](../data/bai_bao.csv); trích đoạn trong tập có cả tóm lược nên không coi toàn bộ là trích nguyên văn từ báo:

4. T1-02/T1-03 cùng dự báo giai đoạn 27–30/11 và dẫn một bản tin khí tượng; hai tòa soạn không tự thành hai nguồn dự báo độc lập.
5. T1-04/T1-05 cùng tin ngập ngày 25/11 nhưng ghi chú mô tả ghi nhận riêng tại hiện trường; cần phân biệt với bài chỉ dẫn lại.
6. T2-06 có tên nguồn aFamily dẫn Tiền Phong; giờ hiển thị không chứng minh giờ đăng thông báo cá nhân.
7. T2-01/T2-02/T2-03 thuật lại cùng thông báo; thông tin giải thích bệnh chung trong T2-04 không phải xác nhận y khoa độc lập cho cá nhân.
8. T3-01/T3-03/T3-04 đều thuật lại yêu cầu điều tra và điều chỉnh ước tính; cáo buộc và việc điều chỉnh số liệu không tự chứng minh làm giả.

URL, thời điểm và ghi chú từng ví dụ ở dòng CSV tương ứng; cách đếm ở `data-mining.md`. Trong đợt CP3 này chưa kiểm lại toàn văn của 23 URL.

## 4. Các nguồn có khớp nhau không

Data hỗ trợ hiện tượng nhiều bài không đồng nghĩa nhiều nguồn gốc. Phỏng vấn P1–P3 hỗ trợ các pain tìm ảnh/duyệt, quản lý ý tưởng và feedback; chưa xác nhận chi phí đối chiếu nguồn của đúng vai chọn tin. Hai kết quả trả lời hai câu khác nhau; không dùng data bài báo để suy ra người dùng mất bao nhiêu phút.

## 5. Kết luận và quyết định

Giả thuyết CP1 **chưa đạt điều kiện xác nhận 2 trong 3 người đúng vai**. Cách giải thích khác (khâu duyệt, công cụ phân tán) xuất hiện rõ trong P1–P3. Nhóm tạm giữ lát cắt kiểm/xếp nguồn để thử tính khả thi trên tập dữ liệu có sẵn; chưa tuyên bố đã xác nhận nhu cầu hoặc tiết kiệm thời gian.

Impact đúng lát cắt và quy mô dùng thử ở `spec.md` §2 và `cost/personas.yaml` là **tự ước tính**, cần thay bằng số đo khi hỏi được người trực tiếp chọn/đối chiếu tin. Không đổi giả thuyết gốc cho khớp kết quả.

## Lịch hẹn

Chưa có lịch hẹn mới được xác nhận trong phiên CP3; không điền giả.
