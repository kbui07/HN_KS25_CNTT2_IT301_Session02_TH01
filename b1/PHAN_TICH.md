
# PHÂN TÍCH VÀ THIẾT KẾ: GHTK DAILY ORDERS CLI

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem danh sách | Danh sách đơn | Danh sách từng đơn, tổng số đơn và tổng tiền | Danh sách rỗng: Danh sách đơn đang trống |
| 2. Thêm đơn | Mã, người nhận, quận, tiền thu hộ | Thêm đơn vào cuối danh sách | Mã trống, mã trùng, tên trống, quận trống hoặc tiền không hợp lệ đều báo ValueError |
| 3. Tra cứu | Mã đơn | Thông tin đơn và số lần so sánh | Không tìm thấy thì in thông báo và số lần so sánh |
| 4. Đếm theo quận | Tên quận | Số đơn thuộc quận | Tên quận trống: Lỗi: Quận không được để trống |
| Menu | Số từ 1 đến 5 | Thực hiện chức năng tương ứng | Nhập abc, 7, 2.5 hoặc Enter đều báo lựa chọn không hợp lệ |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn bằng make_orders()
2. Hiển thị menu chính
3. Nhận lựa chọn của người dùng
4. Nếu chọn 1, duyệt danh sách và tính tổng tiền thu hộ
5. Nếu chọn 2, nhận thông tin đơn, kiểm tra dữ liệu rồi thêm vào cuối danh sách
6. Nếu chọn 3, tìm kiếm tuần tự theo mã đơn và đếm số lần so sánh
7. Nếu chọn 4, đếm số đơn theo quận
8. Nếu chọn 5, thông báo kết thúc chương trình
9. Nếu lựa chọn không hợp lệ, thông báo lỗi và quay lại menu

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---:|---:|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

- Tốt nhất: 1 lần so sánh
- Xấu nhất: n lần so sánh
- Danh sách rỗng: 0 lần so sánh

## 4. Big-O

| Chức năng | Big-O | Lý do |
|---|---|---|
| Xem danh sách và tổng tiền | O(n) | Duyệt toàn bộ danh sách để in và tính tổng |
| Thêm đơn mới | O(n) | Phải kiểm tra mã trùng bằng cách duyệt danh sách |
| Tra cứu đơn | O(n) | Có thể phải duyệt toàn bộ danh sách |
| Đếm đơn theo quận | O(n) | Duyệt toàn bộ danh sách để đếm |
