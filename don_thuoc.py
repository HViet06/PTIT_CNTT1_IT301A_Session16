def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3")
    ):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """Phân tích chuỗi thuốc và kiểm tra dữ liệu."""
    import re

    result = []
    seen = set()

    # Tách từng dòng thuốc theo dấu phẩy
    parts = text.split(",")

    for part in parts:
        part = part.strip()

        # Kiểm tra mã thuốc và số lượng
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+x([0-9]+)", part, re.IGNORECASE)

        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        medicine = match.group(1).upper()
        quantity = int(match.group(2))

        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        # Kiểm tra thuốc bị lặp
        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")

        seen.add(medicine)
        result.append((medicine, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    # Chuẩn hóa số điện thoại
    phone = "".join(phone_text.split())

    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    # Kiểm tra toàn bộ thuốc trước khi cấp mã đơn
    items = parse_items(items_text)

    # Tạo mã đơn sau khi dữ liệu hợp lệ
    order_id = f"DT{book['next']:04d}"

    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    # Gom mã đơn theo khách
    book["by_phone"].setdefault(phone, []).append(order_id)

    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = "".join(phone_text.split())

    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    # Tra trực tiếp dict, không duyệt toàn bộ đơn
    order_ids = book["by_phone"].get(phone)

    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return order_ids.copy()


def top_medicine(book, phone_text):
    """Tìm thuốc có tổng số lượng mua nhiều nhất."""
    order_ids = orders_of(book, phone_text)

    totals = {}

    # Cộng số lượng thuốc qua các đơn của khách
    for order_id in order_ids:
        order = book["orders"][order_id]

        for medicine, quantity in order["items"]:
            totals[medicine] = totals.get(medicine, 0) + quantity

    # Tìm thuốc có tổng số lượng lớn nhất
    best_medicine = None
    best_quantity = 0

    for medicine, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()

    # Kiểm tra đơn tồn tại
    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    phone = book["orders"][order_id]["phone"]

    # Xóa đơn khỏi dict chính
    del book["orders"][order_id]

    # Xóa mã đơn khỏi danh sách của khách
    book["by_phone"][phone].remove(order_id)

    # Xóa khách nếu không còn đơn
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone