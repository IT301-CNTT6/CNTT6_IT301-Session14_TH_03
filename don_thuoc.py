
"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re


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


def check_phone(phone_text):
    """Chuẩn hóa và kiểm tra số điện thoại."""
    phone = "".join(phone_text.split())

    if (
        len(phone) != 10
        or not phone.isascii()
        or not phone.isdigit()
        or not phone.startswith("0")
    ):
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    return phone


def parse_items(text):
    """Chuyển chuỗi thuốc thành list (mã thuốc, số lượng)."""
    items = []
    seen = set()

    # Tách các dòng thuốc bằng dấu phẩy.
    parts = text.split(",")

    for part in parts:
        line = part.strip()

        # Kiểm tra mã thuốc và số lượng.
        match = re.fullmatch(
            r"([A-Za-z0-9]{2,8})\s*[xX]\s*([0-9]+)",
            line
        )

        if match is None:
            raise ValueError("Dòng thuốc sai dạng: " + line)

        medicine = match.group(1).upper()
        quantity_text = match.group(2)

        if not quantity_text.isascii():
            raise ValueError("Dòng thuốc sai dạng: " + line)

        quantity = int(quantity_text)

        if quantity < 1 or quantity > 10:
            raise ValueError("Dòng thuốc sai dạng: " + line)

        # Kiểm tra thuốc trùng, không phân biệt hoa thường.
        if medicine in seen:
            raise ValueError("Thuốc lặp trong đơn: " + medicine)

        seen.add(medicine)
        items.append((medicine, quantity))

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = check_phone(phone_text)

    # Kiểm tra toàn bộ thuốc trước khi cấp mã đơn.
    items = parse_items(items_text)

    order_code = "DT" + str(book["next"]).zfill(4)

    # Lưu thông tin đơn hàng.
    book["orders"][order_code] = {
        "phone": phone,
        "items": items
    }

    # Lưu mã đơn vào danh sách của khách.
    if phone not in book["by_phone"]:
        book["by_phone"][phone] = []

    book["by_phone"][phone].append(order_code)

    # Chỉ tăng mã sau khi tạo đơn thành công.
    book["next"] += 1

    return order_code


def orders_of(book, phone_text):
    """Trả danh sách mã đơn của khách theo thứ tự tạo."""
    phone = check_phone(phone_text)

    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError("Khách " + phone + " chưa có đơn")

    return book["by_phone"][phone].copy()


def top_medicine(book, phone_text):
    """Tìm thuốc mua nhiều nhất; bằng nhau lấy thuốc xuất hiện trước."""
    phone = check_phone(phone_text)

    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError("Khách " + phone + " chưa có đơn")

    totals = {}

    # Chỉ duyệt các đơn của khách đang tra cứu.
    for order_code in book["by_phone"][phone]:
        order = book["orders"][order_code]

        for medicine, quantity in order["items"]:
            if medicine not in totals:
                totals[medicine] = 0

            totals[medicine] += quantity

    # Dict giữ thứ tự xuất hiện; chỉ thay khi lớn hơn.
    best_medicine = None
    best_quantity = 0

    for medicine, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_code = order_text.strip().upper()

    if order_code not in book["orders"]:
        raise ValueError("Không có đơn " + order_code)

    # Lấy thông tin khách trước khi xóa đơn.
    phone = book["orders"][order_code]["phone"]

    # Xóa đơn khỏi dict orders.
    del book["orders"][order_code]

    # Xóa mã đơn khỏi danh sách của khách.
    book["by_phone"][phone].remove(order_code)

    # Xóa khách nếu không còn đơn.
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
