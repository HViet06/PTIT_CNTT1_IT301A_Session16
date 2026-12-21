"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ."""

import sys
import re


def parse_line(text):
    """Phân tích một dòng sản phẩm thành (SKU in hoa, số lượng)."""
    line = text.strip()

    # Kiểm tra SKU và số lượng
    match = re.fullmatch(r"([A-Za-z0-9]{4,10})\s+x([0-9]+)", line)

    if not match:
        raise ValueError(f"Dòng sản phẩm sai dạng: {line}")

    sku = match.group(1).upper()
    quantity = int(match.group(2))

    if quantity < 1 or quantity > 50:
        raise ValueError(f"Dòng sản phẩm sai dạng: {line}")

    return sku, quantity


def add_item(cart, text):
    """Thêm sản phẩm vào giỏ, gộp SKU trùng và giữ thứ tự."""
    sku, quantity = parse_line(text)

    # Tính số lượng mới
    new_quantity = cart.get(sku, 0) + quantity

    if new_quantity > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

    # Cập nhật dict, khóa cũ giữ nguyên vị trí
    cart[sku] = new_quantity

    return sku, new_quantity


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ và trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()

    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    quantity = cart[sku]
    del cart[sku]

    return quantity


def merge_lines(cart, pasted):
    """Gộp nhiều dòng; kiểm tra hết trước khi cập nhật giỏ."""
    parts = pasted.split(";")

    # Tạo giỏ tạm để tránh thay đổi giỏ thật khi có lỗi
    temp_cart = cart.copy()

    for part in parts:
        sku, quantity = parse_line(part)

        new_quantity = temp_cart.get(sku, 0) + quantity

        if new_quantity > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

        temp_cart[sku] = new_quantity

    # Chỉ cập nhật giỏ thật khi tất cả dòng hợp lệ
    cart.clear()
    cart.update(temp_cart)

    return len(parts)


def memory_report(sizes):
    """Đo kích thước vùng chứa list, set và dict."""
    rows = []

    for n in sizes:
        # Tạo n SKU khác nhau
        skus = [f"HS{i:06d}" for i in range(n)]

        # Tạo ba cấu trúc chứa cùng dữ liệu
        sku_set = set(skus)
        sku_dict = dict.fromkeys(skus, 1)

        # Chỉ đo vùng chứa, không tính các chuỗi
        list_size = sys.getsizeof(skus)
        set_size = sys.getsizeof(sku_set)
        dict_size = sys.getsizeof(sku_dict)

        rows.append((n, list_size, set_size, dict_size))

    return rows