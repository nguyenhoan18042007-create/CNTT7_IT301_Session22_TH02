"""Chương trình menu dòng lệnh báo cáo số vé Galaxy Cinema. Chạy: python main.py"""
from doanh_thu_rap import make_sales, check_day, build_prefix, tickets_between, average_between, add_day


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====")
    print("1. Xem số vé từng ngày")
    print("2. Tổng vé trong khoảng ngày")
    print("3. Trung bình trong khoảng ngày")
    print("4. Thêm ngày mới")
    print("5. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_day(input("Từ ngày: "), days)
    return first, check_day(input("Đến ngày: "), days)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần khi bắt đầu."""
    sales = make_sales()
    prefix = build_prefix(sales)
    while True:
        show_menu()
        try:
            match input("Chọn chức năng (1-5): ").strip():
                case "1":
                    for i in range(len(sales)):
                        print(f"Ngày {i + 1}: {sales[i]} vé")
                    print(f"Có {len(sales)} ngày")
                case "2":
                    first, last = ask_range(len(sales))
                    total = tickets_between(prefix, first, last)
                    print(f"Ngày {first} đến {last}: {total} vé")
                case "3":
                    first, last = ask_range(len(sales))
                    average = average_between(prefix, first, last)
                    print(f"Trung bình ngày {first} đến {last}: {average:.1f} vé/ngày")
                case "4":
                    day = add_day(sales, prefix, input("Số vé ngày mới: "))
                    print(f"Đã thêm ngày {day}: {sales[-1]} vé")
                case "5":
                    print(f"Tổng {prefix[-1]} vé trong {len(sales)} ngày. Tạm biệt!")
                    return
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
