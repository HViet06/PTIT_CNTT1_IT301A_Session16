# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Tạo đơn | Số điện thoại, chuỗi thuốc | Mã đơn DTxxxx | Sai số điện thoại, sai dòng thuốc, thuốc lặp |
| Tra danh sách đơn | Số điện thoại | Danh sách mã đơn theo thứ tự tạo | Khách chưa có đơn |
| Thuốc mua nhiều nhất | Số điện thoại | Mã thuốc và tổng số lượng | Khách chưa có đơn |
| Hủy đơn | Mã đơn | Số điện thoại khách được hủy | Không có đơn tương ứng |

### Các trường hợp bẫy

- Số điện thoại phải có 10 chữ số và bắt đầu bằng 0. Bỏ khoảng trắng trước khi kiểm tra.
- Mã thuốc dài từ 2 đến 8 ký tự, chỉ gồm chữ cái và chữ số.
- Số lượng phải từ 1 đến 10.
- Không cho phép dòng thuốc rỗng hoặc thiếu ký tự `x`.
- Mã thuốc không phân biệt chữ hoa, chữ thường.
- Thuốc trùng trong một đơn phải báo lỗi.
- Đơn lỗi không được tăng mã đơn tiếp theo.
- Khi hủy hết đơn của khách, tra cứu khách đó phải báo chưa có đơn.
- Hủy lại đơn đã hủy phải báo không có đơn.

## 2. Luồng chương trình

### Tạo đơn
1. Chuẩn hóa số điện thoại bằng cách bỏ khoảng trắng.
2. Kiểm tra số điện thoại.
3. Tách chuỗi thuốc theo dấu phẩy.
4. Kiểm tra định dạng từng dòng và số lượng.
5. Dùng set kiểm tra thuốc trùng.
6. Sau khi dữ liệu hợp lệ, tạo mã đơn.
7. Lưu đơn vào dict orders.
8. Dùng setdefault để thêm mã đơn vào dict by_phone.

### Tra cứu theo khách
1. Chuẩn hóa số điện thoại.
2. Dùng by_phone.get(phone) để lấy danh sách mã đơn.
3. Nếu không có đơn thì báo lỗi.
4. Nếu chọn danh sách đơn thì trả về danh sách mã đơn.
5. Nếu chọn thuốc mua nhiều nhất thì cộng số lượng từng thuốc bằng dict.
6. Duyệt dict tổng số lượng để tìm thuốc có số lượng lớn nhất. Nếu bằng nhau giữ thuốc xuất hiện trước.

### Hủy đơn
1. Chuẩn hóa mã đơn thành chữ hoa.
2. Kiểm tra mã đơn có tồn tại không.
3. Lấy số điện thoại khách.
4. Xóa đơn khỏi orders.
5. Xóa mã đơn khỏi danh sách của khách trong by_phone.
6. Trả về số điện thoại khách.

### Menu
1. In menu chính.
2. Nhận lựa chọn từ người dùng.
3. Gọi chức năng tương ứng.
4. Nếu có lỗi dữ liệu, in thông báo lỗi và tiếp tục menu.
5. Nếu chọn 4, kết thúc chương trình.

## 3. Hai dict sau từng thao tác

Ban đầu, make_book() tạo ba đơn:

| Thao tác | orders | by_phone |
|---|---|---|
| Ban đầu | DT0001: 0912345678, PARA x2, VITC x1; DT0002: 0987654321, AMOX x1; DT0003: 0912345678, VITC x3 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002] |
| Tra cứu danh sách khách 0912345678 | Không đổi | Không đổi |
| Tra thuốc mua nhiều nhất | Không đổi | Không đổi |
| Tạo đơn lỗi thuốc lặp | Không đổi | Không đổi |
| Tạo đơn lỗi định dạng | Không đổi | Không đổi |
| Tạo đơn AMOX x2 cho 0987654321 | Thêm DT0004: 0987654321, AMOX x2 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002, DT0004] |
| Tra khách 0900000000 | Không đổi | Không đổi |
| Hủy DT0003 | Xóa DT0003 | 0912345678: [DT0001]; 0987654321: [DT0002, DT0004] |
| Hủy DT0001 | Xóa DT0001 | 0987654321: [DT0002, DT0004] |
| Hủy DT0009 | Không đổi | Không đổi |
| Tra khách 0912345678 | Không đổi | Không đổi |

Lưu ý: Các thao tác tra cứu hoặc dữ liệu lỗi không làm thay đổi hai dict.

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

### Vì sao tạo mã đơn sau khi kiểm tra dữ liệu?

Nếu tạo mã đơn trước khi kiểm tra, dữ liệu sai sẽ làm mã đơn bị nhảy số và tạo ra khoảng trống.

Vì vậy phải kiểm tra số điện thoại, định dạng thuốc, số lượng và thuốc trùng trước. Chỉ khi tất cả dữ liệu hợp lệ mới sử dụng book["next"] để tạo mã đơn và tăng biến next.

### Độ phức tạp

- Tra cứu bằng dict by_phone: trung bình O(1) để lấy danh sách mã đơn.
- Lấy toàn bộ đơn của một khách có k đơn: O(k).
- Duyệt list toàn bộ N đơn để tìm khách: O(N).

Vì vậy, sử dụng dict giúp tra cứu theo khách nhanh hơn, không cần duyệt toàn bộ đơn thuốc của chuỗi nhà thuốc.