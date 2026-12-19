# Báo cáo: Dự đoán giá thuê căn hộ

## 1. Dữ liệu
Bộ dữ liệu gồm 400 căn hộ với 3 đặc trưng: diện tích (m²), số phòng ngủ, khoảng cách tới trung tâm (km). Dữ liệu đã sạch, không cần tiền xử lý thêm.

## 2. Phương pháp
Chuẩn hóa dữ liệu bằng StandardScaler, chia 80/20, huấn luyện hồi quy tuyến tính.

## 3. Kết quả
Mô hình đạt **R² = 0.62** trên tập test, MAE khoảng 4.2 triệu đồng.

## 4. Kết luận
Diện tích là yếu tố gây ra giá thuê cao nhất. Mô hình có thể dùng để định giá căn hộ cho người thuê.
