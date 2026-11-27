# Data card — dữ liệu bản chạy thử dùng

> Điền ở guide bước 2.4 (bản đầu ở CP2, đủ ở CP3). Ôn lại: ngày 6 · lab ngày 6. Chấm ở rubric R4.
> Một trang. Mỗi dataset một mục. Dữ liệu chạy thử (bài mẫu, thông báo mẫu, đoạn transcript…) để trong thư mục `data/` này.
> Không commit nguyên tài liệu khoá, dữ liệu cá nhân thật hay nguyên file data BTC cấp — chỉ đoạn trích ngắn, bản viết lại, hoặc số đã tổng hợp.

## Dataset 1 · Tập bài báo thật (`data/bai_bao.csv`)

| | |
|---|---|
| Dùng để làm gì | nguồn cho công cụ `doc_tap_bai` · câu thử `data_that` B01–B05 và B14–B20; B23, B27, B29 là kịch bản `tu_viet` trên các tập này |
| Từ đâu | nhóm tự gom từ báo điện tử công khai (VTV, Tuổi Trẻ Online, Thanh Niên, Dân Trí, VnExpress, VTC News, Znews, aFamily, VietnamNet, VOV, Báo Thanh Hóa, TIME, Dawn, Forbes Middle East, Mint); bản gốc nhóm nhập ở `data/BÁO THẬT.xltx` |
| Xử lý những bước gì | chỉ chép tiêu đề + 1–2 câu trích/tóm lược ngắn, link, giờ đăng; ghi chú nguồn gốc (dẫn lại phát ngôn, bản tin chung…) do người gom điền; chuyển sang CSV UTF-8 |
| Số dòng / số đoạn | 23 bài, 3 tập: T1 mưa lớn miền Trung (5 bài) · T2 Hậu Hoàng thông báo mắc ung thư (10 bài) · T3 ông Trump yêu cầu điều tra số liệu GDP (8 bài) |
| Phiên bản / ngày lấy | bài đăng 25–27/11/2026, gom ngày 27/11/2026 (Chu Thân Nhất) |
| Nhãn | thật |
| Giới hạn | mỗi tập lệch về một kiểu: T2, T3 gần như toàn bài thuật lại một phát ngôn; chưa có tập thật có số liệu lệch giữa các báo; 4 bài T3 và 1 bài T2 chỉ có ngày, không có giờ; trích đoạn một số bài là câu tóm lược chứ không phải nguyên văn; T2 là tin sức khỏe của người thật, chỉ dùng thông tin đã công bố |

## Dataset 2 · Tập bài mẫu tự dựng (`data/mau_synthetic.csv`)

| | |
|---|---|
| Dùng để làm gì | kiểm các trường hợp chưa có trong data thật · câu thử B08–B12, B21, B22, B24, B25, B28, B30 |
| Từ đâu | nhóm tự viết |
| Xử lý những bước gì | không xử lý; báo ghi "Báo A–E", link `example.com`, sự việc và địa danh hư cấu |
| Số dòng / số đoạn | 14 bài, 3 tập (MAU1: 8 bài, MAU2: 4 bài, MAU3: 2 bài) |
| Phiên bản / ngày lấy | 27/11/2026 |
| Nhãn | `synthetic` |
| Giới hạn | không phản ánh cách báo thật viết; chỉ để kiểm các trường hợp: tập quá ít bài, nhiều nguồn khớp, đăng lại cùng nguồn gốc, số liệu lệch, bài thiếu trích đoạn, câu lệnh chèn trong bài. **Không phải bằng chứng pain.** |

**Cách sinh:** nhóm viết tay theo các kịch bản ở `spec.md` §5, không dùng seed. Người kiểm: nhóm, kiểm tay 14/14 dòng.
