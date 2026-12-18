
"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""

from don_thuoc import (
    make_book,
    add_order,
    orders_of,
    top_medicine,
    cancel_order
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu chính."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")

                order_code = add_order(book, phone, items)

                print("Đã tạo đơn: " + order_code)

            elif choice == "2":
                phone = input("Số điện thoại: ")

                # Kiểm tra khách có đơn trước khi hiện menu phụ.
                order_list = orders_of(book, phone)

                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub_choice = input("Chọn: ").strip()

                if sub_choice == "1":
                    print("Các đơn: " + ", ".join(order_list))

                elif sub_choice == "2":
                    medicine, quantity = top_medicine(book, phone)

                    print(
                        "Mua nhiều nhất: "
                        + medicine
                        + " ("
                        + str(quantity)
                        + ")"
                    )

                else:
                    print("Lỗi: Lựa chọn không hợp lệ")

            elif choice == "3":
                order_code = input("Mã đơn: ")

                phone = cancel_order(book, order_code)

                print("Đã hủy đơn " + order_code.strip().upper())
                print("Khách hàng: " + phone)

            elif choice == "4":
                print("Số đơn hiện có: " + str(len(book["orders"])))
                print("Kết thúc chương trình.")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ")

        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
