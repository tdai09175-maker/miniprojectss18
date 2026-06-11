def display_orders(order_list):
    if len(order_list) == 0:
        print("\nDanh sach don hang rong!")
        return

    print("\n================ DANH SACH DON HANG ================")
    print(f"{'Ma HD':<10}{'Ten Dai Ly':<30}{'Gia Tri(VND)':>20}{'Trang Thai':>15}")
    print("-" * 75)

    for order in order_list:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<30}"
            f"{order['price']:>20,}"
            f"{order['status']:>15}"
        )


def add_order(order_list):
    while True:
        order_id = input("Nhap ma don hang: ").strip()

        if order_id != "":
            break

        print("Ma don hang khong duoc de trong!")

    for order in order_list:
        if order["id"].lower() == order_id.lower():
            print("ERR-01: Ma don hang da ton tai!")
            return

    while True:
        agency_name = input("Nhap ten dai ly: ").strip()

        if agency_name != "":
            break

        print("Ten dai ly khong duoc de trong!")

    while True:
        try:
            order_price = int(input("Nhap gia tri don hang: "))

            if order_price > 0:
                break

            print("Gia tri don hang phai lon hon 0!")

        except ValueError:
            print("Vui long nhap so nguyen hop le!")

    order_list.append(
        {
            "id": order_id,
            "name": agency_name,
            "price": order_price,
            "status": "Unpaid",
        }
    )

    print("Them moi don hang thanh cong!")


def update_payment_status(order_list):
    order_id = input("Nhap ma don hang can cap nhat: ").strip()

    for order in order_list:
        if order["id"].lower() == order_id.lower():

            if order["status"] == "Paid":
                print("ERR-04: Don hang da thanh toan truoc do!")
                return

            order["status"] = "Paid"
            print("Cap nhat trang thai thanh toan thanh cong!")
            return

    print("ERR-03: Khong tim thay ma don hang!")


def calculate_revenue(order_list):
    total_revenue = 0

    for order in order_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    discount_percent = 0

    if total_revenue >= 100000000:
        discount_percent = 5

    discount_amount = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_amount


def show_menu():
    print("\n========== HE THONG QUAN LY DON HANG DAI LY ==========")
    print("1. Xem danh sach don hang")
    print("2. Tao moi don hang")
    print("3. Cap nhat trang thai thanh toan")
    print("4. Tinh tong doanh thu va chiet khau")
    print("5. Thoat chuong trinh")
    print("=====================================================")


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid",
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid",
        },
    ]

    while True:
        show_menu()

        try:
            choice = int(input("Nhap lua chon cua ban: "))

            if choice == 1:
                display_orders(orders)

            elif choice == 2:
                add_order(orders)

            elif choice == 3:
                update_payment_status(orders)

            elif choice == 4:
                total_revenue, discount_percent, discount_amount = (
                    calculate_revenue(orders)
                )

                print("\n========== BAO CAO DOANH THU ==========")
                print(f"Tong doanh thu thuc te : {total_revenue:,.0f} VND")
                print(f"Ty le chiet khau       : {discount_percent}%")
                print(f"Tien chiet khau        : {discount_amount:,.0f} VND")

            elif choice == 5:
                print("Cam on ban da su dung he thong!")
                break

            else:
                print("Lua chon khong hop le!")

        except ValueError:
            print("Vui long nhap mot so nguyen tu 1 den 5!")


main()