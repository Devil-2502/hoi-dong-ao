# Bộ câu hỏi bảo vệ dự kiến — Sokoban: Tìm kiếm trạng thái (Task 1 đơn agent)

**Loại đồ án:** Đồ án giữa kỳ môn Nhập môn Trí tuệ Nhân tạo · **Phạm vi hỏi:** phần lõi tìm kiếm đơn agent (`Problem.py`, `Node.py`, `SearchAlgorithms.py`, `heuristics.py`)

Cách dùng: tự trả lời thành tiếng từng câu trước khi xem "Ý chính". Đừng học thuộc nguyên văn.

---

## Chủ tịch hội đồng

### 1. Trạng thái (state) của bài toán em biểu diễn thế nào, và vì sao chọn cách đó?  `Cơ bản`
- **Vì sao hội đồng hỏi:** `Problem.py` dòng 11 — `initial_state = (agent_pos, frozenset(box_positions))`. Đây là quyết định thiết kế quan trọng nhất của bài.
- **Ý chính cần có:**
  - State = vị trí agent + tập vị trí hộp; tường và đích là phần cố định của bài toán, không nằm trong state.
  - Dùng `frozenset` để state hash được, bỏ vào `explored` (set) được.
  - Thứ tự các hộp không quan trọng vì các hộp giống nhau.

### 2. Chi phí lời giải của em đo bằng gì: số bước đi hay số lần đẩy hộp?  `Vận dụng`
- **Vì sao hội đồng hỏi:** `step_cost` (dòng 81–82) luôn trả về 1 cho mọi hành động, kể cả bước đi không đẩy hộp.
- **Ý chính cần có:**
  - Cost = tổng số bước di chuyển của agent, nên "tối ưu" ở đây là ít bước đi nhất, không phải ít lần đẩy nhất.
  - Nếu đề yêu cầu tối ưu theo số lần đẩy thì phải đổi `step_cost` và heuristic tương ứng.

### 3. So sánh kết quả UCS và A* trong `experiment_results.csv`, em rút ra kết luận gì?  `Cơ bản`
- **Vì sao hội đồng hỏi:** map 5 hộp: UCS mở 2754 node, A* chỉ 549 node, cả hai cùng cost 14.
- **Ý chính cần có:**
  - Cả hai cùng cost → A* vẫn tối ưu (nhờ heuristic admissible).
  - A* mở rộng ít hơn khoảng 5 lần nhờ heuristic định hướng; khoảng cách càng lớn khi map càng nhiều hộp.
  - Phải nói được giới hạn: chỉ có 5 map nhỏ, nên chưa đủ để kết luận cho map lớn.

---

## Phản biện kỹ thuật

### 4. Em giải thích heuristic trong `heuristics.py`: nó tính gì và tính trước những gì?  `Cơ bản`
- **Vì sao hội đồng hỏi:** `make_heuristic` (dòng 20–28) dùng `build_distance_maps` — BFS từ mỗi đích.
- **Ý chính cần có:**
  - BFS từ từng ô đích trên các ô sàn, lưu khoảng cách đến mọi ô (tính một lần, trước khi tìm kiếm).
  - h(state) = tổng, với mỗi hộp, khoảng cách tới đích gần nhất.
  - Chi phí mỗi lần gọi h chỉ là O(số hộp × số đích), không phải BFS lại.

### 5. Chứng minh heuristic của em admissible.  `Khó`
- **Vì sao hội đồng hỏi:** README nói heuristic "tự định nghĩa"; `test_admissibility.py` chỉ kiểm thử, không chứng minh.
- **Ý chính cần có:**
  - Mỗi lần đẩy chỉ dời được **một** hộp đi **một** ô, và mỗi lần đẩy tốn ít nhất 1 bước.
  - Hộp cần ít nhất `dist(hộp, đích gần nhất)` lần đẩy; khoảng cách BFS trên sàn không lớn hơn khoảng cách đẩy thật (đẩy còn bị ràng buộc thêm).
  - Cộng lại cho mọi hộp, nên h ≤ số bước thật còn lại.
  - Nhiều hộp có thể cùng nhắm vào một đích, nhưng điều đó chỉ làm h **nhỏ hơn**, nên vẫn admissible.

### 6. Heuristic này có consistent không?  `Khó`
- **Vì sao hội đồng hỏi:** có file `test_consistency.py`, nên hội đồng sẽ hỏi lý thuyết đằng sau.
- **Ý chính cần có:**
  - Bước đi không đẩy: h không đổi, cost = 1, nên h(n) ≤ 1 + h(n′).
  - Bước đẩy: chỉ một hộp đổi vị trí một ô, nên khoảng cách của nó thay đổi tối đa 1; min theo đích cũng thay đổi tối đa 1.
  - Vì vậy h(n) ≤ c + h(n′). Consistent nên A* graph search không cần mở lại node.

### 7. Trong `graph_search`, vì sao em kiểm tra `node.state in explored` **sau khi** pop ra mà không chỉ kiểm tra lúc thêm vào?  `Vận dụng`
- **Vì sao hội đồng hỏi:** `SearchAlgorithms.py` dòng 21–25 và dòng 30–31: một state có thể nằm trong frontier nhiều lần.
- **Ý chính cần có:**
  - Đây là kiểu "lazy deletion": cho phép trùng trong heap, lấy bản có priority nhỏ nhất ra trước, các bản sau bị bỏ qua.
  - Kiểm tra goal **lúc pop** (dòng 26) chứ không phải lúc sinh con, như vậy mới đảm bảo tối ưu cho UCS/A*.
  - Đánh đổi: frontier lớn hơn, nhưng code đơn giản, không cần cấu trúc decrease-key.

### 8. `next(counter)` trong tuple đẩy vào heap để làm gì? Nếu bỏ đi thì sao?  `Vận dụng`
- **Vì sao hội đồng hỏi:** dòng 14 và 35: `(priority, next(counter), node)`.
- **Ý chính cần có:**
  - Khi hai phần tử bằng priority, Python sẽ so sánh phần tử tiếp theo; `Node` không định nghĩa `__lt__`, nên chương trình sẽ báo lỗi `TypeError`.
  - Counter vừa phá thế hòa, vừa tạo thứ tự FIFO giữa các node cùng priority.

### 9. Với map ví dụ của đề, A* của em mở rộng khoảng 89 nghìn node. Vì sao nhiều vậy, và em giảm bằng cách nào?  `Khó`
- **Vì sao hội đồng hỏi:** khi chạy GUI trên `maps/example_map.txt`, A* mở rộng khoảng 89.000 node, nhiều hơn hẳn 5 map thực nghiệm.
- **Ý chính cần có:**
  - Không có **phát hiện deadlock**: hộp bị đẩy vào góc không phải đích vẫn được mở rộng tiếp. BFS trong heuristic tính khoảng cách đi bộ, nên vẫn cho hộp kẹt góc một giá trị hữu hạn.
  - State chứa vị trí agent chính xác, nên cùng một bố cục hộp sinh ra rất nhiều state chỉ khác chỗ agent đứng.
  - Cách giảm: đánh dấu trước các ô chết (dead squares); chuẩn hóa vị trí agent về vùng có thể đi tới; heuristic mạnh hơn, ví dụ ghép cặp hộp–đích tối ưu (matching).

### 10. Độ phức tạp không gian trạng thái của bài toán này là bao nhiêu?  `Vận dụng`
- **Vì sao hội đồng hỏi:** README có phần thực nghiệm độ phức tạp nhưng không nêu cận lý thuyết.
- **Ý chính cần có:**
  - Với F ô sàn và k hộp: khoảng F × C(F, k) state, tăng theo hàm mũ khi k tăng.
  - Bộ nhớ của graph search tỉ lệ với số state đã thăm, vì `explored` giữ hết.

---

## Ứng dụng thực tế

### 11. Số liệu thời gian trong `experiment_results.csv` có nhiều dòng `0.0000` giây. Kết quả này có tin được không?  `Vận dụng`
- **Vì sao hội đồng hỏi:** cột Time (s) bằng 0.0000 ở cả hai thuật toán trên map 1 hộp, và ở A* trên map 2 hộp, 3 hộp.
- **Ý chính cần có:**
  - Map quá nhỏ nên thời gian dưới độ phân giải của đồng hồ đo; con số này không dùng để so sánh được.
  - Nên dùng `time.perf_counter()`, chạy lặp nhiều lần lấy trung bình, và so sánh bằng số node mở rộng (không phụ thuộc máy).

### 12. `test_admissibility.py` kiểm tra bao nhiêu trạng thái, trên map nào? Như vậy đã đủ để kết luận chưa?  `Vận dụng`
- **Vì sao hội đồng hỏi:** file chỉ dùng `map_1box.txt` và tối đa 20 state (dòng 20).
- **Ý chính cần có:**
  - Kiểm thử chỉ tìm được **phản ví dụ**, không chứng minh được; 20 state trên 1 hộp là rất ít.
  - Kết luận "admissible" phải dựa trên chứng minh ở câu 5; test chỉ là bằng chứng bổ sung.
  - Có thể mở rộng sang map nhiều hộp và lấy mẫu state ngẫu nhiên.

### 13. Nếu file map sai định dạng (số hộp khác số đích, thiếu agent), chương trình xử lý thế nào?  `Cơ bản`
- **Vì sao hội đồng hỏi:** `Problem.py` dòng 13 và 38 dùng `assert`.
- **Ý chính cần có:**
  - `assert` sẽ dừng chương trình kèm thông báo, nhưng có thể bị tắt khi chạy với `python -O`.
  - Ứng dụng thật nên raise exception rõ ràng (`ValueError`) và báo lỗi thân thiện trên GUI.

### 14. Nếu map lớn cỡ 20×20 với 8 hộp thì chương trình còn chạy được không? Em sẽ làm gì?  `Khó`
- **Ý chính cần có:**
  - Graph search giữ toàn bộ `explored` trong RAM, nên sẽ hết bộ nhớ hoặc chạy rất lâu.
  - Hướng xử lý: phát hiện deadlock, heuristic mạnh hơn, IDA* để giảm bộ nhớ, hoặc chấp nhận lời giải không tối ưu (weighted A*, greedy).

---

## Điểm yếu cần chuẩn bị trước

1. **Không phát hiện deadlock** (`heuristics.py` dòng 22–26 tính khoảng cách đi bộ, không xét góc chết). Hội đồng gần như chắc chắn hỏi vì sao map ví dụ mở rộng tới khoảng 89 nghìn node.
   → Nếu còn thời gian: thêm hàm đánh dấu ô chết (góc tường không phải đích) và loại các state đẩy hộp vào đó. Nếu không kịp, hãy chủ động nói đây là hướng cải tiến.
2. **Số liệu thời gian thiếu tin cậy** (`experiment_results.csv`, nhiều dòng 0.0000).
   → Đo lại bằng `time.perf_counter()` với nhiều lần lặp, hoặc nói rõ là chỉ so sánh bằng số node mở rộng.
3. **Bằng chứng admissible còn mỏng** (`test_admissibility.py`: 1 map, 20 state).
   → Thuộc lập luận chứng minh ở câu 5–6; đây là điểm cộng lớn nếu trả lời trơn tru.
4. **"Tối ưu" theo số bước đi, không theo số lần đẩy** (`step_cost`).
   → Biết nói rõ tiêu chí tối ưu, tránh bị bắt bẻ khi hội đồng hỏi "lời giải ít lần đẩy nhất chưa?".
5. **Dùng `assert` để kiểm tra input** (`Problem.py` dòng 13, 38).
   → Câu dễ ghi điểm: biết `assert` có thể bị tắt và đề xuất dùng exception.
