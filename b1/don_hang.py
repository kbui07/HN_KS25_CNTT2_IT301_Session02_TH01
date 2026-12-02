
"""Nghiệp vụ danh sách đơn giao trong ngày GHTK."""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    total = 0

    for order in orders:
        total += order[3]

    return len(orders), total


def find_order(orders, code):
    code = code.strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1

        if order[0].upper() == code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    code = code.strip().upper()
    name = name.strip()
    district = district.strip()

    if not code:
        raise ValueError("Mã đơn không được để trống")

    for order in orders:
        if order[0].upper() == code:
            raise ValueError(f"Mã đơn {code} đã tồn tại")

    if not name:
        raise ValueError("Người nhận không được để trống")

    if not district:
        raise ValueError("Quận không được để trống")

    cod_text = cod_text.strip()

    if not cod_text.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    cod = int(cod_text)

    new_order = [code, name, district, cod]
    orders.append(new_order)

    return new_order


def count_by_district(orders, district):
    district = district.strip().casefold()
    count = 0

    for order in orders:
        if order[2].strip().casefold() == district:
            count += 1

    return count
