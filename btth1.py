cart = []


def add_product():
    product_id = input("Nhập ID sản phẩm: ")

    for product in cart:
        if product["id"] == product_id:
            print("ID sản phẩm đã tồn tại!")
            return

    name = input("Nhập tên sản phẩm: ")
    quantity = int(input("Nhập số lượng: "))
    price = float(input("Nhập đơn giá: "))

    cart.append({
        "id": product_id,
        "name": name,
        "quantity": quantity,
        "price": price
    })

    print("Thêm sản phẩm thành công!")


def update_quantity():
    product_id = input("Nhập ID sản phẩm cần cập nhật: ")

    for product in cart:
        if product["id"] == product_id:
            new_quantity = int(input("Nhập số lượng mới: "))
            product["quantity"] = new_quantity
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sản phẩm!")


def remove_product():
    product_id = input("Nhập ID sản phẩm cần xóa: ")

    for product in cart:
        if product["id"] == product_id:
            cart.remove(product)
            print("Xóa sản phẩm thành công!")
            return

    print("Không tìm thấy sản phẩm!")


def display_cart():
    if not cart:
        print("Giỏ hàng đang trống!")
        return

    print("\n===== DANH SÁCH SẢN PHẨM =====")

    for product in cart:
        subtotal = product["quantity"] * product["price"]

        print(f"""
ID: {product['id']}
Tên: {product['name']}
Số lượng: {product['quantity']}
Đơn giá: {product['price']:,.0f} VNĐ
Thành tiền: {subtotal:,.0f} VNĐ
        """)


def calculate_total():
    total = 0

    for product in cart:
        total += product["quantity"] * product["price"]

    print(f"Tổng tiền giỏ hàng: {total:,.0f} VNĐ")


while True:
    print("""
========= AMAZON CART MANAGEMENT =========
1. Thêm sản phẩm
2. Cập nhật số lượng
3. Xóa sản phẩm
4. Hiển thị giỏ hàng
5. Tính tổng tiền
0. Thoát
==========================================
""")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        update_quantity()

    elif choice == "3":
        remove_product()

    elif choice == "4":
        display_cart()

    elif choice == "5":
        calculate_total()

    elif choice == "0":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")