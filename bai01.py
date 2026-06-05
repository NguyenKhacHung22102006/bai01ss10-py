cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT SYSTEM =====")
    print("1. Xem chi tiết giỏ hàng và tính tổng tiền")
    print("2. Thêm sản phẩm / cộng dồn")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")
    if choice == "1":
        print("\n--- CHI TIẾT GIỎ HÀNG ---")
        print(f"{'STT':<5} | {'Mã SP':<6} | {'Tên':<25} | {'SL':<3} | {'Đơn giá':<12} | {'Thành tiền':<15}")
        print("-" * 80)
        total_qty = 0
        total_price = 0
        for i, item in enumerate(cart_items, 1):
            ma, ten, sl, gia = item
            thanh_tien = sl * gia
            total_qty += sl
            total_price += thanh_tien
            print(f"{i:<5} | {ma:<6} | {ten:<25} | {sl:<3} | {gia:>12,}đ | {thanh_tien:>15,}đ")
        print("-" * 80)
        print(f" Tổng số lượng: {total_qty}")
        print(f" Tổng tiền: {total_price:,}đ")

    elif choice == "2":
        ma = input("Nhập mã sản phẩm: ")
        ten = input("Nhập tên sản phẩm: ")
        sl = int(input("Nhập số lượng: "))
        gia = int(input("Nhập đơn giá: "))

        found = False
        for item in cart_items:
            if item[0] == ma:
                item[2] += sl  
                found = True
                print(" Đã cộng dồn số lượng!")
                break

        if not found:
            cart_items.append([ma, ten, sl, gia])
            print(" Đã thêm sản phẩm mới!")
    elif choice == "3":
        code = input("Nhập mã sản phẩm cần sửa: ")
        for item in cart_items:
            if item[0] == code:
                new_sl = int(input("Nhập số lượng mới: "))
                item[2] = new_sl
                print(" Đã cập nhật!")
                break
        else:
            print(" Không tìm thấy sản phẩm")
    elif choice == "4":
        code = input("Nhập mã sản phẩm muốn xóa:")
        for i, item in enumerate(cart_items):
            if item[0] == code:
                del cart_items[i]
                print(" Đã xóa sản phẩm!")
                break
        else:
            print(" Không tìm thấy sản phẩm")
    elif choice == "5":
        print("\n--- THOÁT ---")