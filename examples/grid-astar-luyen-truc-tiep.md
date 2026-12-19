# Ví dụ: luyện trực tiếp rồi dừng sớm (đồ án mẫu grid-astar)

Sinh viên trả lời một câu rồi gõ "dừng". Vì dưới 3 câu trả lời nên hội đồng không cho điểm, chỉ đưa ý chính và lưu lại để lần sau hỏi tiếp.

---

**[Chủ tịch hội đồng]** Chào em. Em tóm tắt trong 1–2 phút: bài toán, cách em giải và kết quả chính.

> **Sinh viên:** Dạ em dùng heuristic Manhattan vì nó dễ tính ạ.

**[Phản biện kỹ thuật]** Em nói dùng Manhattan vì dễ tính. Trong `astar.py` dòng 5, danh sách `MOVES` có cả 4 hướng chéo, và mỗi bước ở dòng 27 đều tốn chi phí 1. Với cách đi như vậy, heuristic Manhattan có còn là admissible không?

> **Sinh viên:** dừng

**[Chủ tịch hội đồng]** Buổi luyện dừng ở đây. Em mới trả lời 1 câu, chưa đủ để chấm điểm, nên hội đồng không cho điểm lần này.

Ý chính của các câu đã hỏi:

1. **Tóm tắt đồ án:** nêu bài toán (tìm đường trên lưới có vật cản, đi 8 hướng), thuật toán (A* với hàng đợi ưu tiên `heapq`, heuristic Manhattan), và kết quả (độ dài đường đi, số node mở rộng trên 3 bản đồ). Câu trả lời "dùng Manhattan vì dễ tính" chưa phải là tóm tắt và chưa nói lý do đúng để chọn heuristic.
2. **Manhattan có admissible không:** không. Khi đi chéo tốn 1 bước, khoảng cách thật tối thiểu là `max(|dr|, |dc|)` (khoảng cách Chebyshev), còn Manhattan là `|dr| + |dc|`, lớn hơn khi đi chéo được. Heuristic vượt quá chi phí thật thì A* không còn đảm bảo tìm đường ngắn nhất, nên câu "luôn tìm được đường đi ngắn nhất" trong README (dòng 6) chưa đúng. Sửa: dùng Chebyshev trong `heuristics.py`.

Hội đồng đã lưu buổi này (không có điểm) vào `grid-astar/.hoi-dong-ao/phieu-cham-2026-12-19.md`. Khi nào muốn luyện tiếp, em nói "luyện tiếp", hội đồng sẽ hỏi tiếp từ chỗ này.
