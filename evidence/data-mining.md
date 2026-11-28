# Đào data — cách đếm và kết quả

## 1. Cách đếm — viết TRƯỚC khi chạy

- Data dùng: `data/bai_bao.csv` — 23 bài báo điện tử công khai, đăng 25–27/11/2026, nhóm gom thành 3 tập (T1 mưa lớn miền Trung, T2 Hậu Hoàng thông báo mắc ung thư, T3 ông Trump yêu cầu điều tra số liệu GDP).
- Đếm gì: số bài **chỉ dẫn lại** một nguồn gốc chung (thuật lại cùng một phát ngôn/bài đăng, dẫn chung một bản tin, hoặc ghi "theo …/dẫn …") thay vì tự ghi nhận · trên tập: cả 23 bài · lọc gì: không lọc.
- **Mẫu số là gì:** tổng số bài có trích đoạn trong 3 tập (23).
- Script: `python evidence/count.py` (dùng chính các công cụ `doc_tap_bai`, `nhom_chu_de`, `kiem_dang_lai` của bản chạy thử).

## 2. Đọc trước, đếm sau

Đã đọc cả 23 dòng và cột ghi chú người gom điền. Các kiểu thấy được:
- Nhiều báo cùng thuật lại một bài đăng cá nhân hoặc một phát ngôn, không có ghi nhận riêng (T2, T3).
- Hai báo cùng dẫn một bản tin dự báo khí tượng (T1-02, T1-03).
- Báo tự ghi nhận tại chỗ, có chi tiết riêng (T1-04, T1-05).
- Báo ghi rõ "dẫn" một báo khác ngay ở tên nguồn (T2-06 dẫn Tiền Phong, T2-09 dẫn Sức khỏe Cộng đồng).

## 3. Kết quả

| Đếm gì | x / N | % | Ghi chú |
|---|---|---|---|
| Bài chỉ dẫn lại một nguồn gốc chung | 21/23 | 91% | chỉ T1-04, T1-05 là tự ghi nhận |
| Chủ đề có ≥ 5 bài nhưng chỉ 1 nguồn gốc độc lập | 2/4 | — | T2 (10 bài), T3 (8 bài); mẫu nhỏ, không suy rộng |

## 4. ≥5 ví dụ cụ thể

1. T2-01…T2-10: 10 báo đưa tin Hậu Hoàng mắc ung thư máu, đều thuật lại bài đăng cá nhân; VnExpress (T2-02) ghi "bước đầu nhận chẩn đoán" — không bài nào là xác nhận y khoa độc lập.
2. T3-01…T3-08: 8 báo trong và ngoài nước đưa việc ông Trump yêu cầu điều tra số liệu GDP; VnExpress (T3-03) lưu ý ông Trump không đưa ra bằng chứng cho cáo buộc.
3. T1-02 (Tuổi Trẻ Online) và T1-03 (Thanh Niên): cùng dự báo "có nơi trên 600mm", dẫn chung bản tin khí tượng — là dự báo, không phải lượng mưa đã đo.
4. T2-06: tên nguồn ghi "aFamily (dẫn Tiền Phong)".
5. T1-04 (Thanh Niên) và T1-05 (Tuổi Trẻ Online): cùng sự việc ngập ở Quảng Ngãi 25/11 nhưng mỗi báo có ghi nhận riêng — 2 nguồn độc lập.

## 4b. Trích nguyên văn từ bài gốc (đối chiếu 28/11/2026)

| Mã | Báo | Câu nguyên văn |
|---|---|---|
| T3-03 | VnExpress | “Lãnh đạo Mỹ không đưa ra căn cứ hay bằng chứng cho những cáo buộc này.” |
| T3-04 | Báo Thanh Hóa | “Tuy nhiên, ông không đưa ra bằng chứng chứng minh cáo buộc này.” |
| T2-01 | Dân Trí | “Tối 26/11, YouTuber, ca sĩ Hậu Hoàng thông báo cô mắc bệnh ung thư máu.” |
| T2-02 | VnExpress | “Theo nguồn tin của VnExpress, YouTuber Hậu Hoàng nhập viện Huyết học - Truyền máu Trung ương (Hà Nội) hôm 24/11.” |
| T1-02 | Tuổi Trẻ Online | “Trung tâm Dự báo khí tượng thủy văn quốc gia phát đi bản tin cảnh báo về đợt mưa lớn diện rộng” |
| T1-04 | Thanh Niên | “Một số đoạn ngập sâu, phương tiện di chuyển chậm, có xe bị chết máy khi cố vượt qua vùng nước ngập.” |

Phát hiện khi đối chiếu: T2-02 có nguồn tin riêng của VnExpress, khác các bài T2 còn lại chỉ thuật lại thông báo cá nhân. Giữ nguyên số đếm 21/23 theo cách đếm đã ghi trước; nếu tính T2-02 là nguồn riêng thì là 20/23 (87%).

## 5. Giới hạn của data

Data cho thấy **hiện tượng** (nhiều bài đăng ≠ nhiều nguồn), không cho biết người làm nội dung có thực sự mất thời gian hay chọn nhầm vì nó. 23 bài, 3 tập do nhóm chọn — lệch về tin nóng có một nguồn gốc. Cột ghi chú do người gom điền, có thể chủ quan.
→ Kiểm lại bằng phỏng vấn ≥3 người làm nội dung thật (bộ câu hỏi ở `evidence/research-plan.md`), trước CP3.

## 6. Đếm lại sau sửa bộ gom ở CP4 (28/11/2026)

Bản CP3 ở mục 3 giữ nguyên kết quả lịch sử 2/4 nhóm. Sau sửa B01, `python3 evidence/count.py` vẫn cho **21/23 bài dẫn lại (91%)**, nhưng tạo **5 nhóm**: T1-01 riêng, T1-02/T1-03 cùng dự báo dài hạn, T1-04/T1-05 cùng ghi nhận ngập, một nhóm T2 và một nhóm T3. Vì vậy chỉ số theo nhóm hiện là **2/5 nhóm** có ≥5 bài và một nguồn gốc.

Đây là thay đổi mẫu số do cách gom trong code, không phải thu thập thêm dữ liệu hoặc sửa cột ghi chú để khớp output. Giới hạn nguồn riêng T2-02 ở mục 4b vẫn giữ nguyên.
