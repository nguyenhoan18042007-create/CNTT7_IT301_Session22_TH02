"""Số vé bán theo khoảng ngày của Galaxy Cinema: mảng cộng dồn, mỗi câu hỏi một phép trừ."""


def make_sales():
    """Có sẵn. Số vé bán mỗi ngày trong 14 ngày gần nhất (ngày 1 là phần tử đầu)."""
    return [120, 95, 80, 150, 210, 340, 310, 130, 90, 85, 160, 230, 360, 330]


def check_day(text, days):
    """Có sẵn. Ngày là số nguyên từ 1 đến days; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= days:
        raise ValueError("Ngày phải là số nguyên từ 1 đến %d" % days)
    return int(t)


def build_prefix(sales):
    """Mảng cộng dồn có số 0 ở đầu: prefix[i] là tổng vé của i ngày đầu."""
    prefix = [0]
    for i in range(len(sales)):
        prefix.append(prefix[-1] + sales[i])
    return prefix


def tickets_between(prefix, first, last):
    """Tổng vé từ ngày first đến ngày last (ngày tính từ 1, gồm cả hai đầu) bằng MỘT phép trừ. first > last thì báo lỗi."""
    if first > last:
        raise ValueError(f"Khoảng ngày không hợp lệ: {first} - {last}")
    return prefix[last] - prefix[first - 1]


def average_between(prefix, first, last):
    """Số vé trung bình mỗi ngày từ ngày first đến ngày last, làm tròn 1 chữ số thập phân."""
    total = tickets_between(prefix, first, last)
    return round(total / (last - first + 1), 1)


def add_day(sales, prefix, text):
    """Thêm số vé của ngày mới (số nguyên từ 0 đến 100000) vào cuối sales và cập nhật prefix bằng MỘT lần append. Trả số thứ tự của ngày vừa thêm."""
    text = text.strip()
    try:
        if not text.isdecimal():
            raise ValueError
        count = int(text)
        if not 0 <= count <= 100000:
            raise ValueError
    except ValueError:
        raise ValueError("Số vé phải là số nguyên từ 0 đến 100000") from None

    sales.append(count)
    prefix.append(prefix[-1] + count)
    return len(sales)
