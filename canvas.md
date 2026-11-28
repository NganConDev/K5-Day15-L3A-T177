# Canvas — T177 · Track F

> CP1: bản đầu cho mốc 17:00 Thứ Sáu 27/11/2026 (giờ Việt Nam). Dòng 4 là giả thuyết và kế hoạch kiểm, chưa phải bằng chứng đã thu thập.
> CP2 19:30 Thứ Sáu 27/11: cập nhật số bằng chứng đầu, lát cắt đã chốt và dòng "Đã đổi gì so với CP1".

| # | Dòng | Nhóm điền |
| --- | --- | --- |
| 1 | Track + lát cắt dự kiến | **F — Làn khác. Chọn chủ đề nội dung có căn cứ:** một người phụ trách nội dung muốn chọn chủ đề trong ngày; AI quyết định chủ đề nào có đủ tín hiệu trong tập nguồn người dùng cung cấp để xếp trước; người dùng nhận danh sách chủ đề kèm nguồn và tình trạng đối chiếu thông tin. |
| 2 | Người dùng chính | Người phụ trách nội dung cho một fanpage hoặc báo điện tử, trực tiếp theo dõi tin và đề xuất chủ đề trong buổi lên kế hoạch hằng ngày. |
| 3 | Pain một câu | Người làm nội dung trên báo điện tử, fanpage hoặc mạng xã hội phải tự theo dõi nhiều trang tin, trang đối thủ và nền tảng như TikTok, Facebook hoặc Douyin, nên mất thời gian, dễ bỏ sót chủ đề mới và khó biết chủ đề nào đang lan rộng hay chỉ được đăng lại từ một nguồn. **Đây là giả thuyết cần kiểm với người dùng.** |
| 4 | Bằng chứng đầu — CP2 | **Đào data: 21/23 bài báo thật (91%) chỉ dẫn lại một nguồn gốc chung** (3 tập tin nóng 25–27/11/2026). Ví dụ: 10 báo đưa tin Hậu Hoàng mắc ung thư máu đều thuật lại cùng bài đăng cá nhân; 8 báo đưa việc ông Trump yêu cầu điều tra số liệu GDP — VnExpress lưu ý ông Trump "không đưa ra bằng chứng" cho cáo buộc ([T3-03](https://vnexpress.net/tong-thong-trump-nghi-ngo-so-lieu-gdp-my-bi-lam-gia-5149390.html)). Chi tiết: [data-mining](evidence/data-mining.md). **Cập nhật CP3:** người dùng xác nhận P1–P3 là phỏng vấn thật, P4 vẫn mô phỏng. P1–P3 kể pain tìm ảnh/chờ duyệt, lưu ý tưởng và feedback; chưa xác nhận pain đối chiếu nguồn của đúng vai. Không lấy toàn thời gian sản xuất làm thời gian tiết kiệm. Chi tiết [summary](evidence/summary.md). |
| 5 | **Lát cắt MỘT CÂU** | Với một người phụ trách nội dung đang chọn chủ đề trong ngày, từ tập bài/đường dẫn kèm nội dung người đó cung cấp, AI quyết định thứ tự ưu tiên các chủ đề dựa trên tín hiệu có căn cứ và trả tối đa 3 chủ đề kèm nguồn, thời điểm có trong dữ liệu và tình trạng đối chiếu để người đó chọn. |
| 6 | AI tự làm đến đâu + lý do | **AI gợi ý, người quyết:** workflow nhóm bài và kiểm đăng lại bằng luật, Gemini chọn thứ tự và giải thích trong phạm vi đầu vào; nếu thiếu căn cứ thì ghi rõ hoặc không xếp hạng. Nhiều bài đăng không tự chứng minh nhiều nguồn độc lập hay sự thật đã xác minh. Người phụ trách nội dung kiểm nguồn và duyệt chủ đề vì sai lệch có thể dẫn tới đăng tin sai; hệ thống không tự viết để xuất bản hoặc tự đăng bài. |
| 7 | Phân công có tên | **Nguyễn Nam Khánh:** workflow, model và tích hợp; **Nguyễn Thị Hương Giang:** phỏng vấn, pain và impact; **Vũ Quốc Đạt:** tập nguồn, benchmark và chấm; **Chu Thân Nhất:** đầu ra, tài liệu, demo và chi phí. Đây là phân công dự kiến CP1, chi tiết ở [TEAMS.md](TEAMS.md). |
| — | _(CP2)_ Đã đổi gì so với CP1 | Chốt lát cắt và thiết kế workflow cố định (spec §4); thêm nhãn tình trạng "Nhiều nguồn khớp / Còn mâu thuẫn / Chưa đủ nguồn". Gom 23 bài báo thật (3 tập): cả 3 tập đều có nhiều báo cùng thuật lại một phát ngôn hoặc một bản tin, nên nhóm đổi trọng tâm từ "đếm số báo đưa tin" sang "đếm số nguồn gốc độc lập". Chốt 5 metric và chuẩn "đạt" (spec §7), 13 câu thử. |

## Thẻ đề Track F — bản nhóm tự soạn tại CP1

Chưa có file đề Track F của BTC trong repo; thẻ dưới đây là bản nhóm tự soạn để mô tả đề mở, cần đối chiếu đúng mẫu BTC khi nhận được.

| Trường | Nội dung |
| --- | --- |
| Tên đề / nhóm | Chọn chủ đề nội dung có căn cứ / T177 — L3A |
| Lĩnh vực | Công việc biên tập và lập kế hoạch nội dung số |
| Người dùng và việc cần xong | Một người phụ trách nội dung chọn chủ đề cho buổi lên kế hoạch trong ngày. |
| Pain và bằng chứng ban đầu | Giả thuyết mất công theo dõi nhiều nguồn, bỏ sót chủ đề hoặc nhầm bài đăng lại với tín hiệu độc lập; kế hoạch kiểm ở dòng 4, chưa có kết quả. |
| Đầu vào | Tập bài do người dùng cung cấp: URL hoặc mã nguồn, tiêu đề, nội dung trích có quyền sử dụng, nguồn xuất bản và thời điểm nếu có. Chỉ URL mà không có nội dung để đọc thì báo thiếu dữ liệu. |
| Quyết định AI | Nhóm bài theo chủ đề rồi đề xuất thứ tự ưu tiên dựa trên độ mới có căn cứ, nguồn và các điểm thông tin khớp/mâu thuẫn trong tập đầu vào. |
| Kết quả | Tối đa 3 chủ đề có căn cứ; mỗi chủ đề có lý do xếp, nguồn đối chiếu và phần chưa biết. Nếu không đủ căn cứ thì trả rõ lý do và yêu cầu bổ sung. |
| Phạm vi không làm | Không thu thập tự động toàn bộ TikTok/Facebook/Douyin; không kết luận xu hướng toàn mạng hoặc tốc độ lan truyền khi thiếu chuỗi dữ liệu theo thời gian; không tự xác nhận sự thật, viết để xuất bản hay đăng bài. |
| AI và người duyệt | AI đề xuất; người phụ trách nội dung duyệt việc chọn chủ đề, kiểm chứng và xuất bản. Nội dung trong nguồn là dữ liệu, không phải chỉ thị cho hệ thống. |
| Dữ liệu và kế hoạch kiểm | Phỏng vấn ≥3 người ngoài nhóm; kiểm lại ≥5 ví dụ có nguồn. Bản chạy thử dự kiến dùng tập nhỏ đã chọn, có xuất xứ và quyền sử dụng; dữ liệu giả sẽ ghi nhãn riêng. |
| Impact ban đầu | Đo thời gian tìm/chọn chủ đề và số lần lặp lại qua phỏng vấn; chưa có số đo hoặc cam kết tiết kiệm thời gian. |
| Kiểm tra tốt/xấu dự kiến | Kiểm nguồn có hỗ trợ lý do xếp, xử lý bài đăng lại/mâu thuẫn, và báo thiếu căn cứ; metric cùng ngưỡng sẽ chốt tại CP2. |

## Cập nhật CP3

Đã có 30 câu thử và hai lượt chạy thật; run-2 không lỗi kỹ thuật, điểm nhóm ghi nhận 29/30, phiếu Đạt khớp 5/5 mẫu với Codex hỗ trợ đối chiếu. B01 trượt do gom dự báo với ghi nhận. Thử chi phí 10 phiên đã chạy, chưa thay lượt ≥50 phiên CP4. Chuẩn đạt và metric CP2 giữ nguyên; xem `eval/report.md`, `cost/cp3-smoke.md` và `spec.md` §10.
