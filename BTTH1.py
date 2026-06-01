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

choice = 0

while choice != 5:
    print()
    print("="*45)
    print(f"{'SHOPEE CART MANAGEMENT':>30}")
    print("="*45)
    print("1. Xem chi tiết giỏ hàng & tính tổng")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của 1 sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("="*45)
    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    match choice:
        # CHỨC NĂNG 1:
        case 1:
            print("\n--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{'STT':<10} | {'Mã SP':<10} | {'Tên Sản Phẩm':<20} | {'SL':<5} | {'Đơn giá':<15} | {'Thành Tiền':<10}")
            print('-'*90)

            total_quantity = 0
            total_spend = 0

            for index, product in enumerate(cart_items, start = 1):
                product_id = product["id"]
                product_name = product["name"]
                product_quantity = product["number"]
                price = product["price"]

                into_monney = price * product_quantity

                total_quantity += product_quantity
                total_spend += into_monney

                print(f"{index:<10} | {product_id:<10} | {product_name:<20} | {product_quantity:<5} | {price:<15,}đ | {into_monney:<10,}đ")
            
            print("-"*90)
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"=> TỔNG TIỀN THANH TOÁN: {total_spend:,}")

        #CHỨC NĂNG 2:
        case 2:
            while True:
                product_id = input("\nNhập mã sẩn phẩm: ").strip().upper()
                if not product_id:
                    print("Mã sản phẩm không được để trống!")
                else: 
                    break

            for product in cart_items:
                if product_id == product["id"]:
                    print(f"Mã sản phẩm đã tồn tại: {product['name']}, giá: {product['price']}")
                    while True:
                        product_quantity = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                        if product_quantity <= 0:
                            print("Giá sản phẩm không hợp lệ! Vui lòng nhập lại")
                        else: 
                            break
                    # Cộng dồn vào số lượng cũ
                    product["number"] += product_quantity
                    print(f"cộng dồn thành công! Số lượng mới: {product['number']}")
                    break
                
            else: 
                product_name = input("Nhập tên sản phẩm: ").strip()   
                while True:
                    product_quantity = int(input("Nhập số lượng sản phẩm: "))
                    if product_quantity <= 0:
                        print("Số lượng sản phẩm không hợp lệ! Vui lòng nhập lại")
                    else:
                        break
                
                while True:
                    price = int(input("Nhập giá sản phẩm: "))
                    if price <= 0:
                        print("Đơn giá sản phẩm không hợp lệ! Vui lòng nhập lại")
                    else:
                        break
                
                new_product = {
                    "id": product_id,
                    "name": product_name,
                    "number": product_quantity,
                    "price": price
                }

                cart_items.append(new_product)
        
        # CHỨC NĂNG 3:
        case 3:
            while True:
                product_id = input("Nhập mã sản phẩm: ").strip().upper()
                if not product_id:
                    print("Mã sản phẩm không được để trống!")
                else: 
                    break
            
            for product in cart_items:
                if product_id == product["id"]:
                    while True:
                        product_quantity = int(input("Nhập số lượng mới cần thay đổi: "))
                        if not product_quantity or product_quantity <= 0:
                            print("Số lượng mới không hợp lệ! Vui lòng nhập lại")
                        else:
                            break
                    
                    product["number"] == product_quantity
                    print("Cập nhật sản phẩm thành công!")
                
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng!")
        
        # CHỨC NĂNG 4:
        case 4:
            while True:
                product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
                if not product_id:
                    print("Mã sản phẩm không được để trống!")
                else:
                    break
            
            for product in cart_items:
                if product_id == product["id"]:
                    cart_items.remove(product)
                    print("Xóa sản phẩm thành công!")
            
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng!")
            
        # CHỨC NĂNG 5:
        case 5:
            print("Thoát chương trình!")
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại lựa chọn")
            

