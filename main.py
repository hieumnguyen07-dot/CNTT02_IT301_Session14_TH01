"""Chương trình menu dòng lệnh thẻ thành viên WinMart. Chạy: python main.py"""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel, normalize_phone


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def _clean_phone_display(raw_phone):
    return normalize_phone(raw_phone.strip())


def main():
    members = make_members()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "6":
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break

        if choice not in ("1", "2", "3", "4", "5"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
            continue

        try:
            if choice == "1":
                phone_input = input("Số điện thoại: ")
                points = find_member(members, phone_input)
                phone = _clean_phone_display(phone_input)
                print(f"Thành viên {phone}: {points} điểm")
            elif choice == "2":
                phone_input = input("Số điện thoại: ")
                phone = register(members, phone_input)
                print(f"Đã đăng ký {phone}, điểm: 0")
            elif choice == "3":
                phone_input = input("Số điện thoại: ")
                amount_text = input("Số tiền hóa đơn: ")
                earned, total = add_points(members, phone_input, amount_text)
                print(f"Cộng {earned} điểm. Tổng: {total} điểm")
            elif choice == "4":
                phone_input = input("Số điện thoại: ")
                points_text = input("Số điểm muốn đổi: ")
                remaining = redeem(members, phone_input, points_text)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            elif choice == "5":
                phone_input = input("Số điện thoại: ")
                removed = cancel(members, phone_input)
                phone = _clean_phone_display(phone_input)
                print(f"Đã hủy thẻ {phone} ({removed} điểm bị hủy)")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
