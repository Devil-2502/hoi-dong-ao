# Bộ câu hỏi bảo vệ dự kiến — Dự đoán giá thuê căn hộ

**Loại đồ án:** đồ án phân tích dữ liệu · **Tài liệu đã đọc:** `Rent_Prediction.ipynb` (4 cell code, 4 cell markdown), `report.md`, `rent.csv`

---

## Chủ tịch hội đồng

### 1. Mục tiêu của đồ án là gì, và ai sẽ dùng kết quả?  `Cơ bản`
- **Vì sao hỏi:** cell tiêu đề "Dự đoán giá thuê căn hộ" nêu mục tiêu dự đoán `price_million`; báo cáo mục 4 nói mô hình "có thể dùng để định giá căn hộ cho người thuê".
- **Ý chính:** dự đoán giá thuê theo tháng từ 3 đặc trưng; nói rõ phạm vi dữ liệu (400 căn, 3 biến).

### 2. Báo cáo ghi R² = 0.62, nhưng notebook in ra `R2 test: 0.238`. Con số nào đúng?  `Khó`
- **Vì sao hỏi:** `report.md` mục 3 so với output `In [3]`.
- **Ý chính:** phải nhận con số trong notebook là kết quả thật; giải thích nguồn gốc 0.62 (lần chạy cũ, nhầm tập train?) và sửa báo cáo. Đây là lỗi mất điểm nặng nhất nếu hội đồng phát hiện trước.

### 3. Kết luận viết diện tích "gây ra" giá thuê cao nhất. Hồi quy tuyến tính có chứng minh được quan hệ nhân quả không?  `Vận dụng`
- **Vì sao hỏi:** cell "Kết luận" và báo cáo mục 4.
- **Ý chính:** không; hồi quy chỉ cho thấy liên hệ khi giữ các biến khác cố định. Nên viết "có liên hệ mạnh nhất".

## Phản biện kỹ thuật

### 4. Ở `In [2]` (mục "Chuẩn hóa và chia dữ liệu"), em `fit_transform` StandardScaler trên toàn bộ X rồi mới chia train/test. Vấn đề là gì?  `Khó`
- **Vì sao hỏi:** rò rỉ dữ liệu: thông tin trung bình và độ lệch chuẩn của tập test đã lọt vào bước tiền xử lý.
- **Ý chính:** phải chia trước, `fit` scaler trên train, `transform` cho test; tốt nhất dùng `Pipeline`. Với hồi quy tuyến tính, ảnh hưởng tới điểm số nhỏ, nhưng sai về quy trình.

### 5. Hồi quy tuyến tính thông thường có cần chuẩn hóa dữ liệu không?  `Vận dụng`
- **Vì sao hỏi:** `In [2]` chuẩn hóa nhưng mô hình ở `In [3]` là `LinearRegression`.
- **Ý chính:** không cần cho dự đoán; chuẩn hóa chỉ giúp so sánh độ lớn hệ số (`In [4]`). Nếu dùng để so sánh hệ số thì phải nói rõ.

### 6. Báo cáo nói "dữ liệu đã sạch", nhưng `describe()` ở `In [1]` có giá thấp nhất là -6.57 triệu. Em xử lý giá trị âm thế nào?  `Vận dụng`
- **Vì sao hỏi:** output `In [1]` (`min` của `price_million` = -6.57) so với báo cáo mục 1.
- **Ý chính:** giá thuê âm là vô lý, phải kiểm tra và loại hoặc sửa; nêu cách phát hiện và số dòng bị ảnh hưởng.

### 7. Giá cao nhất là 67.34 trong khi 75% dữ liệu dưới 13.44. Các điểm cực đại ảnh hưởng thế nào tới mô hình?  `Vận dụng`
- **Vì sao hỏi:** output `In [1]`.
- **Ý chính:** ngoại lai kéo đường hồi quy và làm R² thấp; nên xem phần dư, thử mô hình bền với ngoại lai, hoặc biến đổi log.

### 8. MAE 4.22 triệu (`In [3]`) nghĩa là gì so với giá trung bình 10.07 triệu?  `Vận dụng`
- **Ý chính:** sai số trung bình khoảng 40% giá trung bình, quá lớn để định giá; mâu thuẫn với kết luận "đủ tốt".

### 9. Em chọn `test_size=0.2`, `random_state=42`. Nếu đổi `random_state` thì R² có đổi không?  `Khó`
- **Vì sao hỏi:** `In [2]`; chỉ có một lần chia.
- **Ý chính:** có; nên dùng cross-validation để có kết quả ổn định và khoảng dao động.

### 10. Hệ số ở `In [4]` cho `bedrooms` là 1.74. Em diễn giải con số này thế nào khi dữ liệu đã chuẩn hóa?  `Vận dụng`
- **Ý chính:** tăng một độ lệch chuẩn số phòng ngủ thì giá dự đoán tăng khoảng 1.74 triệu, khi giữ các biến khác cố định; không phải "thêm một phòng".

### 11. Em có kiểm tra các giả định của hồi quy tuyến tính không?  `Vận dụng`
- **Ý chính:** tuyến tính, phần dư phân phối đều, không có đa cộng tuyến nặng; notebook chưa có biểu đồ phần dư, nên thừa nhận và đề xuất bổ sung.

### 12. Có so sánh với một mô hình cơ sở (baseline) không?  `Vận dụng`
- **Ý chính:** chưa có; nên so với dự đoán bằng trung bình hoặc trung vị để biết mô hình có hơn đoán mò không.

## Ứng dụng thực tế

### 13. Một chủ nhà nhập căn 50 m², 2 phòng ngủ, cách trung tâm 3 km. Em có dám báo giá cho họ không?  `Vận dụng`
- **Ý chính:** chỉ nên đưa khoảng giá kèm sai số; với R² 0.238 và MAE 4.22 triệu thì chưa đáng tin.

### 14. Dữ liệu chỉ có 3 đặc trưng. Những yếu tố nào quan trọng mà đồ án bỏ qua?  `Cơ bản`
- **Ý chính:** nội thất, tầng, tiện ích, năm xây, khu vực; giải thích R² thấp một phần do thiếu đặc trưng.

### 15. Dữ liệu lấy từ đâu và thời điểm nào?  `Cơ bản`
- **Vì sao hỏi:** cả notebook và báo cáo không nêu nguồn của `rent.csv`.
- **Ý chính:** phải nói được nguồn, thời gian thu thập và giới hạn đại diện.

---

## Điểm yếu cần chuẩn bị trước

1. **R² trong báo cáo (0.62) không khớp notebook (0.238).** Sửa báo cáo theo kết quả thật trước buổi bảo vệ.
2. **Chuẩn hóa trước khi chia dữ liệu** (`In [2]`). Sửa bằng `Pipeline` và chạy lại.
3. **Giá âm và ngoại lai** (`In [1]`) trong khi báo cáo nói dữ liệu sạch. Thêm bước làm sạch.
4. **Kết luận nhân quả và "đủ tốt để định giá"** không được kết quả ủng hộ. Viết lại kết luận thận trọng.
5. **Chỉ một lần chia, không có baseline.** Thêm cross-validation và baseline.
