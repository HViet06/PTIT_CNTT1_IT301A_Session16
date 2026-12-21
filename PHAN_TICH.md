# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem giỏ | Không có | Danh sách SKU và số lượng | Giỏ rỗng |
| Thêm sản phẩm | Chuỗi SKU x số lượng | SKU và số lượng mới | Sai định dạng, tổng vượt 50 |
| Bỏ sản phẩm | SKU | Số lượng đã bỏ | Giỏ không có SKU |
| Dán nhiều dòng | Các dòng cách nhau dấu chấm phẩy | Số dòng đã gộp | Có dòng sai thì giỏ không đổi |
| Đo bộ nhớ | Danh sách n | Kích thước list, set, dict | Không có |
| Thoát | Lựa chọn 6 | Thông báo kết thúc | Lựa chọn ngoài 1-6 |

### Các trường hợp bẫy

- SKU dài từ 4 đến 10 ký tự, chỉ gồm chữ và số.
- SKU được chuyển thành chữ hoa để tránh trùng do khác kiểu viết.
- Số lượng phải từ 1 đến 50.
- Nếu thêm sản phẩm khiến tổng số lượng vượt 50 thì từ chối và giữ nguyên giỏ.
- Dòng rỗng hoặc sai định dạng phải báo lỗi.
- Khi dán nhiều dòng, phải kiểm tra toàn bộ trước khi cập nhật giỏ.
- SKU đã có trong giỏ được cộng số lượng nhưng không thay đổi vị trí.

## 2. Luồng chương trình

### Thêm sản phẩm
1. Nhận chuỗi sản phẩm.
2. Kiểm tra định dạng SKU và số lượng.
3. Chuyển SKU thành chữ hoa.
4. Kiểm tra tổng số lượng nếu SKU đã tồn tại.
5. Nếu tổng vượt 50 thì báo lỗi.
6. Nếu hợp lệ, cập nhật dict giỏ hàng.

### Bỏ sản phẩm
1. Chuẩn hóa SKU thành chữ hoa.
2. Kiểm tra SKU có trong giỏ.
3. Nếu không có thì báo lỗi.
4. Nếu có thì lưu số lượng, xóa SKU khỏi dict và trả về số lượng.

### Dán nhiều dòng
1. Tách chuỗi theo dấu chấm phẩy.
2. Phân tích và kiểm tra tất cả các dòng.
3. Tạo một dict tạm để tính số lượng sau khi gộp.
4. Kiểm tra giới hạn 50 cho từng SKU.
5. Nếu có lỗi, không thay đổi giỏ ban đầu.
6. Nếu tất cả hợp lệ, cập nhật giỏ theo thứ tự xuất hiện lần đầu.

### Đo bộ nhớ
1. Tạo list chứa n SKU.
2. Tạo set từ list.
3. Tạo dict với n SKU khác nhau.
4. Dùng sys.getsizeof() đo vùng chứa.
5. Trả về bảng kết quả.

## 3. Số đo bộ nhớ trên máy

Kết quả tham khảo theo Python 3.13:

| n | list (byte) | set (byte) | dict (byte) |
|---|---:|---:|---:|
| 1.000 | 8856 | 32984 | 26032 |
| 10.000 | 85176 | 524504 | 207616 |
| 100.000 | 800984 | 4194520 | 3844864 |

Lưu ý: Kết quả thực tế phụ thuộc phiên bản Python và môi trường chạy.

## 4. Dict so với list các cặp

### Dict
- Lưu SKU làm khóa và số lượng làm giá trị.
- Kiểm tra SKU tồn tại trung bình O(1).
- Thêm hoặc cập nhật sản phẩm trung bình O(1).
- Dict giữ thứ tự thêm khóa từ Python 3.7.
- Khi cập nhật SKU cũ, vị trí ban đầu không thay đổi.

### List các cặp
- Phải duyệt từng phần tử để tìm SKU trùng.
- Mỗi lần thêm có độ phức tạp O(n).
- Với giỏ có nhiều sản phẩm, thời gian tìm kiếm tăng theo số lượng phần tử.

Vì vậy dict phù hợp hơn với giỏ hàng có nhiều sản phẩm và thường xuyên thêm sản phẩm trùng.

## 5. Đánh đổi bộ nhớ và tốc độ

Theo bảng đo, set và dict đều sử dụng nhiều bộ nhớ hơn list.

Ở n = 100.000:
- Set tốn khoảng 5,24 lần bộ nhớ list.
- Dict tốn khoảng 4,80 lần bộ nhớ list.

Tuy nhiên, dict cho phép tìm kiếm và cập nhật SKU trung bình O(1), thay vì phải duyệt list O(n).

Với giỏ hàng sỉ có hàng nghìn sản phẩm và nhiều lần thêm trùng, việc sử dụng thêm bộ nhớ để đổi lấy tốc độ là hợp lý.