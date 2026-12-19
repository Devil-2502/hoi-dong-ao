# Changelog

## 1.1.0 — 2026-12-19

### Thêm mới
- **Lưu phiếu chấm:** sau mỗi buổi luyện trực tiếp (kể cả buổi dừng sớm, khi đó không có điểm), phiếu chấm được lưu vào `<project>/.hoi-dong-ao/phieu-cham-YYYY-MM-DD.md`. Lần sau skill đọc phiếu của đúng project đó và hỏi lại những phần còn yếu.
- **Bộ kiểm thử:** 8 tình huống (29 tiêu chí, tác giả tự chạy và chấm) trong `evals/` chạy trên 3 project mẫu có cài sẵn lỗi (API thiếu khóa đồng thời, A* dùng heuristic không admissible, notebook có số liệu lệch báo cáo), cùng unit test cho script quét project trong `tests/`.
- Ví dụ mới trong `examples/`: web (tiếng Việt), phân tích dữ liệu, A* (tiếng Anh), một đoạn luyện trực tiếp.

### Sửa lỗi
- Chế độ tiếng Anh giờ dịch cả tên giám khảo, nhãn độ khó và tiêu đề, không còn lẫn tiếng Việt.
- Notebook được trích theo `In [n]` hoặc tiêu đề cell, giống những gì sinh viên thấy trong Jupyter, thay vì số thứ tự cell dễ nhầm.
- Dừng buổi luyện khi trả lời dưới 3 câu: không cho điểm, đưa ý chính của các câu đã hỏi và lưu lại để lần sau hỏi tiếp.
- Script quét project đếm cả số dòng code trong notebook, cảnh báo khi có repo lồng nhau.
- Mô tả skill rõ hơn: thêm các cách nói thường gặp ("hỏi xoáy", "bắt bẻ", "luyện tiếp", viva) và loại trừ các yêu cầu không phải luyện bảo vệ (viết báo cáo, làm slide, sửa lỗi, phỏng vấn xin việc).

## 1.0.0 — 2026-12-18

- Bản đầu tiên: hội đồng 3 giám khảo, chế độ luyện trực tiếp và bộ câu hỏi, hỗ trợ đồ án nhóm, tiếng Việt và tiếng Anh.
