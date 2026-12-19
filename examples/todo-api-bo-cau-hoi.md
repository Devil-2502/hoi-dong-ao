# Bộ câu hỏi bảo vệ dự kiến — Todo API

**Loại đồ án:** Đồ án giữa kỳ môn Lập trình Web · **Chế độ:** đồ án nhóm (3 người)
**Phạm vi hỏi:** phần của em, `store.py` (lưu trữ dữ liệu), cùng vài câu về chỗ ghép với `app.py`.
**Lưu ý:** project không có lịch sử git hay bảng phân công, nên phạm vi dựa trên lời em nói. Nếu em làm thêm phần nào khác thì báo để hỏi lại.

Cách dùng: tự trả lời thành tiếng trước khi xem "Ý chính".

---

## Chủ tịch hội đồng

### 1. Vì sao nhóm lưu dữ liệu bằng file JSON thay vì một cơ sở dữ liệu như SQLite?  `Cơ bản`
- **Vì sao hỏi:** `store.py` dòng 4 và 14–16: toàn bộ dữ liệu nằm trong một file `data.json`.
- **Ý chính:** đơn giản, không cần cài đặt; đổi lại không có giao dịch, không có khóa, phải đọc ghi cả file mỗi lần. Nói được khi nào phải chuyển sang database.

### 2. Phần store.py của em chịu trách nhiệm gì trong hệ thống?  `Cơ bản`
- **Vì sao hỏi:** mở đầu để xem em có nắm ranh giới giữa tầng lưu trữ và tầng API (`app.py` chỉ gọi `store.*`).
- **Ý chính:** cung cấp các hàm `load`, `save`, `add_todo`, `complete_todo`, `delete_todo`; `app.py` lo kiểm tra đầu vào và trả HTTP.

### 3. README ghi "xử lý đồng thời an toàn". Em dựa vào đâu để khẳng định điều này?  `Khó`
- **Vì sao hỏi:** README dòng 8 so với `store.py`: mọi hàm đều đọc file, sửa, rồi ghi lại (ví dụ dòng 28–36) mà không có khóa, trong khi `app.py` dòng 37 chạy `threaded=True`.
- **Ý chính:** thừa nhận chưa an toàn. Hai request cùng lúc có thể cùng `load()` bản cũ, rồi bản ghi sau đè bản ghi trước, mất dữ liệu (lost update). Nêu cách sửa: khóa (`threading.Lock`, khóa file) hoặc chuyển sang SQLite có giao dịch.

---

## Phản biện kỹ thuật

### 4. Em giải thích luồng chạy của `complete_todo` từ dòng 27 đến 38.  `Cơ bản`
- **Vì sao hỏi:** hàm lõi của phần em.
- **Ý chính:** đọc toàn bộ dữ liệu, tìm todo theo id, nếu đã xong thì trả `False`, nếu chưa thì đánh dấu, tăng `done_count` của user, ghi lại file, trả `True`; không tìm thấy thì trả `False`.

### 5. `add_todo` sinh id bằng `len(data["todos"]) + 1` (dòng 21). Chuyện gì xảy ra nếu xóa một todo rồi thêm mới?  `Vận dụng`
- **Vì sao hỏi:** `delete_todo` (dòng 41–44) xóa phần tử khỏi danh sách, làm độ dài giảm.
- **Ý chính:** id bị trùng. Có 3 todo id 1, 2, 3, xóa id 1, thêm mới thì được id 3 lần nữa, hai todo cùng id, và `complete_todo` chỉ đánh dấu cái đầu tiên. Sửa: lưu biến đếm id riêng, hoặc lấy `max(id) + 1`.

### 6. Hai request "hoàn thành" cùng một todo đến gần như cùng lúc. `done_count` có thể bị cộng hai lần không?  `Khó`
- **Vì sao hỏi:** kiểm tra `if todo["done"]` ở dòng 31 dựa trên bản dữ liệu vừa `load()`, không phải trạng thái mới nhất.
- **Ý chính:** có thể. Cả hai cùng đọc `done = False`, cùng cộng, rồi lần ghi sau đè lần trước. Kết quả: số đếm sai hoặc mất một thay đổi khác. Đây là kiểu lỗi check-then-act.

### 7. Hàm `save` (dòng 14–16) ghi đè trực tiếp vào file. Nếu server tắt đột ngột giữa lúc ghi thì sao?  `Khó`
- **Vì sao hỏi:** mở file với chế độ `"w"` sẽ xóa nội dung cũ trước khi ghi.
- **Ý chính:** file có thể bị cắt dở, lần `load()` sau gặp `JSONDecodeError` và toàn bộ API hỏng. Sửa: ghi ra file tạm rồi `os.replace` (ghi nguyên tử).

### 8. Độ phức tạp của `complete_todo` là bao nhiêu? Khi có 100.000 todo thì sao?  `Vận dụng`
- **Vì sao hỏi:** mỗi lần gọi đều đọc và ghi cả file, rồi duyệt tuyến tính (dòng 28–30).
- **Ý chính:** O(n) cho việc tìm kiếm cộng O(n) cho đọc và ghi file; với dữ liệu lớn thì chậm và tốn I/O. Có thể dùng dict theo id hoặc chuyển sang database có chỉ mục.

### 9. Vì sao `load()` trả về dữ liệu mặc định khi file chưa tồn tại (dòng 8–9)? Còn khi file tồn tại nhưng rỗng?  `Vận dụng`
- **Vì sao hỏi:** trường hợp biên của phần lưu trữ.
- **Ý chính:** file chưa có thì khởi tạo cấu trúc rỗng. File rỗng hoặc hỏng thì `json.load` ném lỗi mà code không xử lý, request trả 500.

### 10. `DATA_FILE` đọc từ biến môi trường (dòng 4). Em tận dụng điều này ở đâu?  `Cơ bản`
- **Vì sao hỏi:** test dùng `monkeypatch` để đổi file dữ liệu (`tests/test_store.py` dòng 5 và 12).
- **Ý chính:** để test và môi trường triển khai dùng file riêng, không đụng dữ liệu thật.

### 11. Test hiện có kiểm tra được những gì, và còn thiếu gì?  `Vận dụng`
- **Vì sao hỏi:** `tests/test_store.py` chỉ có 2 test: thêm rồi hoàn thành, và hoàn thành hai lần.
- **Ý chính:** chưa test xóa, chưa test id sau khi xóa (lỗi ở câu 5), chưa test truy cập đồng thời, chưa test file hỏng. Nêu được ít nhất một test sẽ phát hiện lỗi id trùng.

---

## Ứng dụng thực tế

### 12. Hai người dùng thật cùng bấm "thêm việc" một lúc. Em có chắc cả hai việc đều được lưu?  `Vận dụng`
- **Vì sao hỏi:** `add_todo` (dòng 20–23) cũng đọc, sửa, ghi mà không khóa.
- **Ý chính:** không chắc. Hai luồng cùng đọc danh sách cũ, mỗi luồng thêm một việc, lần ghi sau đè lần trước, mất một việc. Hai việc còn có thể nhận cùng một id.

### 13. Muốn chạy nhiều tiến trình server (ví dụ gunicorn 4 worker) thì `threading.Lock` có đủ không?  `Khó`
- **Vì sao hỏi:** câu hỏi xoáy tiếp theo nếu em đề xuất dùng lock ở câu 3.
- **Ý chính:** không đủ, vì lock chỉ có tác dụng trong một tiến trình. Cần khóa ở mức file (`fcntl`/`portalocker`) hoặc dùng database.

### 14. Người dùng có xóa được việc của người khác không?  `Vận dụng`
- **Vì sao hỏi:** `delete_todo` (dòng 41–44) và route xóa (`app.py` dòng 24–27) không kiểm tra `user`.
- **Ý chính:** có, vì không có xác thực hay kiểm tra chủ sở hữu. Với đồ án giữa kỳ có thể chấp nhận, nhưng phải nói được cách bổ sung.

---

## Phần ghép nối với bạn khác

### 15. `app.py` gọi `store.complete_todo` và trả 404 khi nhận `False` (dòng 19–20). Hàm của em trả `False` trong mấy trường hợp, và 404 có đúng cho cả hai không?  `Vận dụng`
- **Vì sao hỏi:** kiểm tra em hiểu hợp đồng giữa phần mình và phần API.
- **Ý chính:** hai trường hợp: không tìm thấy, và đã hoàn thành rồi. Gộp chung thành 404 là chưa chuẩn; việc đã hoàn thành nên trả 409 hoặc 200. Muốn tách thì hàm phải trả kết quả rõ hơn.

### 16. Route `DELETE` luôn trả 204 kể cả khi id không tồn tại. Ai chịu trách nhiệm kiểm tra, phần của em hay phần API?  `Vận dụng`
- **Vì sao hỏi:** `delete_todo` không trả gì, nên `app.py` dòng 26–27 không biết đã xóa được hay chưa.
- **Ý chính:** nêu được ranh giới trách nhiệm; đề xuất `delete_todo` trả `True`/`False` để API phân biệt 204 và 404.

---

## Điểm yếu cần chuẩn bị trước

1. **README nói "xử lý đồng thời an toàn" nhưng code không có khóa** (README dòng 8; `store.py` dòng 20–23, 28–36; `app.py` dòng 37). Nên sửa README cho đúng, hoặc thêm khóa, và chuẩn bị giải thích lỗi lost update.
2. **Id bị trùng sau khi xóa** (`store.py` dòng 21). Sửa nhanh bằng bộ đếm id riêng và thêm test.
3. **Ghi file không nguyên tử** (`store.py` dòng 14–16). Ghi ra file tạm rồi `os.replace`.
4. **Test mỏng:** chỉ có 2 test, chưa có test xóa, test file hỏng hay test đồng thời.
5. **Hàm trả `False` mơ hồ** khiến API trả sai mã lỗi (câu 15–16). Thống nhất với bạn làm `app.py` trước buổi bảo vệ.
