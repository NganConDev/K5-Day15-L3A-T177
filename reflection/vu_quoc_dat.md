# Reflection — Vũ Quốc Đạt

1. Vai trò + phần mình làm:
   Mình phụ trách chấm và đánh giá kết quả trong nhóm 4 người làm T177 (Track F, chọn chủ đề nội dung có căn cứ). Mình điền cột `pass` cho run-2 theo `eval/metric_spec.yaml` và lập phiếu chấm, kết quả nhóm ghi nhận là 29/30 (96,7%), từ chối đúng 10/10. Phần việc nằm ở `eval/run-2.csv`, `eval/README.md` và `eval/report.md`, commit `[mã commit]`. [Bổ sung nếu còn làm thêm phần khác.]

2. AI hỗ trợ mình thế nào:
   Mình dùng Codex để đối chiếu phiếu chấm của mình với chuẩn: lấy 5 mẫu chấm lại, kết quả khớp 5/5. Codex cũng chấm run-6 (30/30), nhưng lượt này chưa có người rà nên mình không nhận đó là tỷ lệ thành công thực tế. Mình tự kiểm lại những chỗ AI dễ nhầm: số nguồn đếm được so với expected, nhãn "Nhiều nguồn khớp" có bị nâng sai không, và các câu từ chối. [Thêm một chỗ cụ thể mà mình phải sửa lại output của Codex hoặc Gemini.]

3. Một câu thử trượt của nhóm và mình học được gì từ nó:
   Câu B01 trượt ở run-2 vì workflow gom bài theo tên riêng và từ khóa quá rộng, nên số nguồn đếm khác expected. Nhóm sửa luồng (tách dự báo khỏi ghi nhận trước khi gom), chạy lại thì B01 từ 0 lên 1 và không câu nào giảm điểm. Mình học được là khi chấm không được sửa expected cho khớp output, và phải giữ cả các lượt lỗi (run-1 có 15 lỗi quota) để số liệu trung thực.