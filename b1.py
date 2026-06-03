cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

while True:
    print("=" * 40)
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một số sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("=" * 40)

    menu = input("Mời bạn chọn chức năng (1-5): ")
    print()

    match menu:
        case "1":
            total_money = 0
            count_quantity = 0
            numberical_order = 0

            print("--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{"STT":<5} | {"Mã SP":<5} | {"Tên sản phẩm":<20} | {"SL":<5} | {"Đơn giá":<12}  | {"Thành tiền":<12}")
            for item in cart_items:
                money_product = f"{item["price"]:,}"
                total_bill = f"{(item["number"] * item["price"]):,}"
                
                numberical_order += 1
                print(f"{numberical_order:<5} | {item["id"]:<5} | {item["name"]:<20} | {item["number"]:<5} | {money_product:<12}đ | {total_bill:<12}đ")

                count_quantity += item["number"]
                total_money += (item["number"] * item["price"])

            print("=" * 80)
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {count_quantity}")
            print(f"=> TỔNG TIỀN THANH TOÁN: {total_money:,}đ")
            print()
        case "2":
            found = False
            user_id_prd = input("Nhập mã sản phẩm: ").strip().upper()

            for item in cart_items:
                if (item["id"] == user_id_prd):
                    found = True
                    user_qty_prd = input("Nhập số lượng: ").strip()

                    if (not user_qty_prd.isdigit() or int(user_qty_prd) <= 0):
                        print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                        print()
                        break

                    user_qty_prd = int(user_qty_prd)
                    item["number"] += user_qty_prd
                    print("Cập nhật thành công")
                    break

            if (not found):
                user_name_prd = input("Nhập tên sản phẩm: ").strip()
                user_qty_prd = input("Nhập số lượng: ").strip()

                if (not user_qty_prd.isdigit() or int(user_qty_prd) <= 0):
                    print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                    print()
                    continue

                user_price_prd = input("Nhập đơn giá: ").strip()

                if (not user_price_prd.isdigit() or int(user_price_prd) < 0):
                    print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                    print()
                    continue
                
                user_qty_prd = int(user_qty_prd)
                user_price_prd = int(user_price_prd)
                cart_items.append({"id": user_id_prd, "name": user_name_prd, "number": user_qty_prd, "price": user_price_prd})
                print("Thêm thành công")

            print()
        case "3":
            found = False
            user_in_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

            for item in cart_items:
                if (item["id"] == user_in_id):
                    found = True
                    break

            if (not found):
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            else:
                user_in_qty = input("Nhập số lượng tồn kho: ")

                if (not user_in_qty.isdigit() or int(user_in_qty) <= 0):
                    print("Hệ thống phải báo lỗi và không thực hiện thao tác.")
                else:
                    item["number"] = int(user_in_qty)
                    print("Cập nhật sản phẩm thành công")
            print()
        case "4":
            found = False
            user_id_prd = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

            for item in cart_items:
                if (item["id"] == user_id_prd):
                    found = True

                    cart_items.remove(item)
                    print("Xóa sản phẩm thành công")
                    break

            if (not found):
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            print()
        case "5":
            print("Thoát chương trình")
            print()
            break
        case _:
            print("Lựa chọn không hợp lệ")