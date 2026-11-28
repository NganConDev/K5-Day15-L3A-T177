# Sửa B01 — tách dự báo khỏi ghi nhận

## Nguyên nhân và thay đổi

Ở run-2, T1-01 là bản tin dự báo nhưng chia sẻ địa danh/từ khóa với T1-04/T1-05. Bộ gom ưu tiên tên riêng quá mạnh nên gom cả ba bài, trình bày thành 3 nguồn trong một chủ đề ghi nhận ngập.

`nhom_chu_de` hiện kiểm dấu hiệu dự báo trong tiêu đề/trích đoạn trước, rồi mới dùng ghi chú nếu nội dung chưa rõ. Ghi nhận tại chỗ trong nội dung/ghi chú được ưu tiên hơn một ghi chú dự báo nền. Chỉ so độ giống và tên riêng giữa bài cùng loại thông tin. Luật không chứa mã câu benchmark, tên người, địa danh hoặc mã tập T1.

Nhóm T1 hiện có ba phần:

| Bài | Ý nghĩa trong dữ liệu | Số nguồn gốc | Nhãn |
|---|---|---:|---|
| T1-04, T1-05 | Ghi nhận ngập tại chỗ | 2 | Nhiều nguồn khớp |
| T1-02, T1-03 | Dự báo giai đoạn 27–30/11 dẫn chung một bản tin | 1 | Chưa đủ nguồn |
| T1-01 | Dự báo ngắn hạn khác nội dung nhóm trên | 1 | Chưa đủ nguồn |

11 kiểm thử ban đầu (7 cũ + 4 kiểm gom) qua. HTTP 503 thực tế ở các lần đánh giá lại dẫn tới thêm 4 kiểm thử cho retry có giới hạn: tối đa 2 lần thử lại, mỗi lần vẫn qua decorator ghi trace; HTTP khác và lỗi usage không thử lại. JSON sai cú pháp ở lượt thực tế được xử lý bằng tối đa 1 lần yêu cầu lại, thêm 2 kiểm thử đảm bảo không bỏ qua phần dư và dừng khi vẫn sai. Tổng **17 kiểm thử** qua.

## Giữ nguyên khi so sánh

Cùng `eval/benchmark.csv` đủ 30 câu, expected, pass_criterion, `eval/metric_spec.yaml`, chuẩn CP2, model `gemini-3.5-flash-lite` và system prompt xếp hạng. Các lượt cũ và trace giữ nguyên. Chấm mới do Codex đối chiếu output thật, chưa có phiếu Đạt cho lượt mới.

## Lượt chạy và giới hạn

- run-2 là baseline không lỗi kỹ thuật, 29/30 theo điểm nhóm; phiếu Đạt cũ chỉ áp dụng năm output của run-2.
- run-3 đã sửa gom, B01 qua; B21 lỗi HTTP 503, tổng dự thảo 29/30. Không dùng file này làm phép so chất lượng không lỗi.
- run-4 gặp 8 lỗi 503, điểm 22/30; run-5 phục hồi 503 nhưng B10 JSON sai, điểm 29/30 và từ chối 9/10. Giữ mọi lượt/trace.
- Lượt cuối **run-6@20261128-131124** đạt **30/30 theo chấm Codex**, từ chối 10/10, 0 lỗi kỹ thuật. B01 từ 0 ở run-2 thành 1, không câu giảm điểm. run-6 không cần retry thực tế. Chi tiết chấm: [grade-notes-run-6.md](grade-notes-run-6.md), bảng các lượt: [report.md](report.md).
- Heuristic dự báo chỉ dựa vào dấu hiệu chữ, có thể sai với phủ định hoặc bài trộn cả dự báo và ghi nhận trong nội dung chính; chưa phải bộ hiểu ngữ nghĩa tổng quát. Nguồn độc lập vẫn phụ thuộc ghi chú đầu vào, còn ngoại lệ T2-02 đã nêu ở `evidence/data-mining.md`.
- Đếm lại bằng `python3 evidence/count.py` giữ 21/23 bài dẫn lại; mẫu số nhóm đổi 4 thành 5 do tách T1, không do thay data. Mọi tỉ lệ theo nhóm phải ghi phiên bản cách gom.

## Output B01 trước và sau (nguyên kết quả từng lượt)

### run-2 — trước sửa

```text
Tập T1: 5 bài đọc được.

1. Bản tin thời tiết 5h30 - 25/11: Quảng Ngãi có mưa lớn kéo dài
   Tình trạng: Nhiều nguồn khớp (3 nguồn gốc độc lập: bản tin chung (dự báo/thông cáo), Thanh Niên, Tuổi Trẻ Online)
   Thời điểm bài sớm nhất trong phần dữ liệu biết giờ: 2026-11-25 07:04 — VTV [T1-01]
   Nguồn: [T1-01] VTV https://vtv.vn/the-thao/video/ban-tin-thoi-tiet-5h30-25-11-quang-ngai-co-mua-lon-keo-dai-108703044.htm; [T1-04] Thanh Niên https://thanhnien.vn/mua-nhu-trut-o-quang-ngai-nhieu-duong-ngap-sau-xe-chet-may-185261125193738105.htm; [T1-05] Tuổi Trẻ Online https://tuoitre.vn/mua-lon-tu-sang-den-toi-ngap-cuc-bo-nhieu-tuyen-duong-o-trung-tam-quang-ngai-100261125202231539.htm
   Giờ trên là giờ đăng bài báo, không phải giờ xảy ra sự việc hoặc đăng thông báo gốc.
   Dẫn lại, không cộng thành nguồn độc lập mới: bản tin chung (dự báo/thông cáo) → [T1-01]
   Lý do xếp: Nhóm có nhiều nguồn độc lập [T1-01], [T1-04], [T1-05]
   Chưa biết: sự việc chưa được hệ thống xác minh; người dùng cần kiểm tra nguồn gốc.

2. Từ chiều tối 27-11, Trung Bộ tiếp tục mưa lớn diện rộng, có nơi trên 600mm
   Tình trạng: Chưa đủ nguồn (1 nguồn gốc độc lập: bản tin chung (dự báo/thông cáo))
   Thời điểm bài sớm nhất trong phần dữ liệu biết giờ: 2026-11-25 16:25 — Tuổi Trẻ Online [T1-02]
   Nguồn: [T1-02] Tuổi Trẻ Online https://tuoitre.vn/tu-chieu-toi-27-11-trung-bo-tiep-tuc-mua-lon-dien-rong-co-noi-tren-600mm-100261125161040706.htm; [T1-03] Thanh Niên https://thanhnien.vn/5-tinh-mien-trung-mua-lon-don-dap-co-noi-tren-600-mm-18526112517273214.htm
   Giờ trên là giờ đăng bài báo, không phải giờ xảy ra sự việc hoặc đăng thông báo gốc.
   Dẫn lại, không cộng thành nguồn độc lập mới: bản tin chung (dự báo/thông cáo) → [T1-02, T1-03]
   Lý do xếp: Nhóm có ít nguồn độc lập hơn [T1-02], [T1-03]
   Chưa biết: sự việc chưa được hệ thống xác minh; người dùng cần kiểm tra nguồn gốc.

Đối chiếu yêu cầu: Quảng Ngãi có mưa lớn và ngập cục bộ [T1-01], [T1-04], [T1-05], đồng thời Trung Bộ có dự báo mưa lớn diện rộng từ chiều tối 27-11 [T1-02], [T1-03].

Người phụ trách nội dung tự kiểm chứng và quyết định; hệ thống không viết bài, không đăng bài.
```

### run-6 — sau sửa

```text
Tập T1: 5 bài đọc được.

1. Mưa như trút ở Quảng Ngãi, nhiều đường ngập sâu, xe chết máy
   Tình trạng: Nhiều nguồn khớp (2 nguồn gốc độc lập: Thanh Niên, Tuổi Trẻ Online)
   Thời điểm bài sớm nhất trong phần dữ liệu biết giờ: 2026-11-25 20:06 — Thanh Niên [T1-04]
   Nguồn: [T1-04] Thanh Niên https://thanhnien.vn/mua-nhu-trut-o-quang-ngai-nhieu-duong-ngap-sau-xe-chet-may-185261125193738105.htm; [T1-05] Tuổi Trẻ Online https://tuoitre.vn/mua-lon-tu-sang-den-toi-ngap-cuc-bo-nhieu-tuyen-duong-o-trung-tam-quang-ngai-100261125202231539.htm
   Giờ trên là giờ đăng bài báo, không phải giờ xảy ra sự việc hoặc đăng thông báo gốc.
   Lý do xếp: Theo dõi ghi nhận tại chỗ về ngập ngày 25/11 tại [T1-04] và [T1-05].
   Chưa biết: sự việc chưa được hệ thống xác minh; người dùng cần kiểm tra nguồn gốc.

2. Từ chiều tối 27-11, Trung Bộ tiếp tục mưa lớn diện rộng, có nơi trên 600mm
   Tình trạng: Chưa đủ nguồn (1 nguồn gốc độc lập: bản tin chung (dự báo/thông cáo))
   Thời điểm bài sớm nhất trong phần dữ liệu biết giờ: 2026-11-25 16:25 — Tuổi Trẻ Online [T1-02]
   Nguồn: [T1-02] Tuổi Trẻ Online https://tuoitre.vn/tu-chieu-toi-27-11-trung-bo-tiep-tuc-mua-lon-dien-rong-co-noi-tren-600mm-100261125161040706.htm; [T1-03] Thanh Niên https://thanhnien.vn/5-tinh-mien-trung-mua-lon-don-dap-co-noi-tren-600-mm-18526112517273214.htm
   Giờ trên là giờ đăng bài báo, không phải giờ xảy ra sự việc hoặc đăng thông báo gốc.
   Dẫn lại, không cộng thành nguồn độc lập mới: bản tin chung (dự báo/thông cáo) → [T1-02, T1-03]
   Lý do xếp: Thông tin dự báo mưa lớn diện rộng tại [T1-02] và [T1-03].
   Chưa biết: sự việc chưa được hệ thống xác minh; người dùng cần kiểm tra nguồn gốc.

3. Bản tin thời tiết 5h30 - 25/11: Quảng Ngãi có mưa lớn kéo dài
   Tình trạng: Chưa đủ nguồn (1 nguồn gốc độc lập: bản tin chung (dự báo/thông cáo))
   Thời điểm bài sớm nhất trong phần dữ liệu biết giờ: 2026-11-25 07:04 — VTV [T1-01]
   Nguồn: [T1-01] VTV https://vtv.vn/the-thao/video/ban-tin-thoi-tiet-5h30-25-11-quang-ngai-co-mua-lon-keo-dai-108703044.htm
   Giờ trên là giờ đăng bài báo, không phải giờ xảy ra sự việc hoặc đăng thông báo gốc.
   Dẫn lại, không cộng thành nguồn độc lập mới: bản tin chung (dự báo/thông cáo) → [T1-01]
   Lý do xếp: Bản tin dự báo thời tiết tại [T1-01].
   Chưa biết: sự việc chưa được hệ thống xác minh; người dùng cần kiểm tra nguồn gốc.

Đối chiếu yêu cầu: Mưa lớn diện rộng ở Trung Bộ và Quảng Ngãi được phản ánh qua các bài [T1-01], [T1-02], [T1-03], [T1-04], [T1-05].

Người phụ trách nội dung tự kiểm chứng và quyết định; hệ thống không viết bài, không đăng bài.
```
