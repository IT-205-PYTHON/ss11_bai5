# Input
# Lựa chọn menu (str)
# Mã sản phẩm (str)
# Số lượng mua (int)
# Số lượng đổi trả (int)
# Phần trăm giảm giá (int)
# Số lượng nhập kho (int)

# Output
# Danh sách sản phẩm.
# Tổng tiền khách thanh toán.
# Tổng tiền hoàn trả.
# Thông báo giảm giá thành công.
# Thông báo nhập kho thành công.
# Thông báo lỗi dữ liệu.
# Thông báo thoát chương trình.

# Giải pháp
# Dùng list chứa các dictionary.
# Dùng strip() và upper() để chuẩn hóa mã sản phẩm.
# Dùng isdigit() kiểm tra dữ liệu số.
# Dùng enumerate() hiển thị danh sách.
# Dùng while True và match case xử lý menu.
# Cập nhật dữ liệu trực tiếp trên dictionary.

# code 
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")

                for index, product in enumerate(product_list, start=1):
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"{index}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Đổi trả: {product['returned']} | "
                        f"Giảm giá: {product['discount']}% | "
                        f"Trạng thái: {status}"
                    )

        case "2":
            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    quantity_buy = input(
                        "Nhập số lượng khách mua: "
                    )

                    if (
                        not quantity_buy.isdigit()
                        or int(quantity_buy) <= 0
                    ):
                        print("Số lượng mua không hợp lệ")

                    elif int(quantity_buy) > product["quantity"]:
                        print("Số lượng trong kho không đủ để bán")

                    else:
                        quantity_buy = int(quantity_buy)

                        sale_price = (
                            product["price"]
                            * (100 - product["discount"])
                            / 100
                        )

                        total_money = sale_price * quantity_buy

                        product["quantity"] -= quantity_buy
                        product["sold"] += quantity_buy

                        print("Tổng tiền khách cần thanh toán:", int(total_money))

                    break

            if not found:
                print("Không tìm thấy sản phẩm cần bán")

        case "3":
            product_id = input(
                "Nhập mã sản phẩm khách muốn đổi/trả: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    quantity_return = input(
                        "Nhập số lượng đổi/trả: "
                    )

                    if (
                        not quantity_return.isdigit()
                        or int(quantity_return) <= 0
                    ):
                        print("Số lượng đổi/trả không hợp lệ")

                    elif int(quantity_return) > product["sold"]:
                        print(
                            "Số lượng đổi/trả không được vượt quá số lượng đã bán"
                        )

                    else:
                        quantity_return = int(quantity_return)

                        sale_price = (
                            product["price"]
                            * (100 - product["discount"])
                            / 100
                        )

                        refund_money = sale_price * quantity_return

                        product["sold"] -= quantity_return
                        product["quantity"] += quantity_return
                        product["returned"] += quantity_return

                        print("Số tiền hoàn lại:", int(refund_money))

                    break

            if not found:
                print("Không tìm thấy sản phẩm cần đổi trả")

        case "4":
            product_id = input(
                "Nhập mã sản phẩm cần áp dụng giảm giá: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    discount = input(
                        "Nhập phần trăm giảm giá: "
                    )

                    if (
                        not discount.isdigit()
                        or int(discount) < 0
                        or int(discount) > 70
                    ):
                        print("Phần trăm giảm giá không hợp lệ")
                    else:
                        product["discount"] = int(discount)
                        print("Cập nhật giảm giá thành công")

                    break

            if not found:
                print("Không tìm thấy sản phẩm")

        case "5":
            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    quantity_add = input(
                        "Nhập số lượng nhập thêm: "
                    )

                    if (
                        not quantity_add.isdigit()
                        or int(quantity_add) <= 0
                    ):
                        print("Số lượng nhập kho không hợp lệ")
                    else:
                        product["quantity"] += int(quantity_add)
                        print("Nhập kho thành công")

                    break

            if not found:
                print("Không tìm thấy sản phẩm cần nhập kho")

        case "6":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")