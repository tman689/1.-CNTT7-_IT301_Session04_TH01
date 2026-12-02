"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return

    # Đánh số thứ tự từ 1 bằng đệ quy để không dùng vòng lặp
    def print_items(items, index):
        if not items:
            return
        print(f"{index}. {money(items[0])}")
        print_items(items[1:], index + 1)

    print_items(bills, 1)
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def _parse_positive_int(raw_text):
    """Chuyển chuỗi nhập thành số nguyên dương (>= 1), trả về None nếu không hợp lệ."""
    cleaned = raw_text.strip()
    if not cleaned or cleaned.startswith("+") or "_" in cleaned:
        return None
    try:
        value = int(cleaned)
    except ValueError:
        return None
    if value <= 0:
        return None
    return value


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    raw_threshold = input("Ngưỡng (đồng): ")
    threshold = _parse_positive_int(raw_threshold)
    if threshold is None:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            raw_amount = input("Số tiền hóa đơn (đồng): ")
            try:
                added_amount = add_bill(bills, raw_amount)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                new_points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(added_amount)}. Điểm mới: {new_points}.")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            max_bill = largest(bills)
            if max_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(max_bill)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()