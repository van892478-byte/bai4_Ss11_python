# Dữ liệu ban đầu
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    match choice:
        case '1':
            print("\n--- DANH SÁCH SẢN PHẨM ---")
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for i, p in enumerate(product_list, 1):
                    if p['quantity'] == 0:
                        status = "Hết hàng"
                    elif p['quantity'] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")
                    
        case '2':
            print("\n--- BÁN HÀNG ---")
            target_id = input("- Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            
            target_product = None
            for p in product_list:
                if p['product_id'] == target_id:
                    target_product = p
                    break
                    
            if not target_product:
                print("[Lỗi] Không tìm thấy sản phẩm cần bán!")
            else:
                qty_str = input("- Nhập số lượng khách mua: ").strip()
                
                if not (qty_str.isdigit() and int(qty_str) > 0):
                    print("[Lỗi] Số lượng mua không hợp lệ! Vui lòng nhập số nguyên dương.")
                else:
                    buy_qty = int(qty_str)
                    if buy_qty > target_product['quantity']:
                        print(f"[Lỗi] Số lượng trong kho không đủ để bán! (Chỉ còn {target_product['quantity']} sản phẩm)")
                    else:
                        target_product['quantity'] -= buy_qty
                        target_product['sold'] += buy_qty
                        total_payment = buy_qty * target_product['price']
                        
                        print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {total_payment} VND")
                        
        case '3':
            print("\n--- NHẬP KHO ---")
            target_id = input("- Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            
            target_product = None
            for p in product_list:
                if p['product_id'] == target_id:
                    target_product = p
                    break
                    
            if not target_product:
                print("[Lỗi] Không tìm thấy sản phẩm cần Nhập kho!")
            else:
                qty_str = input("- Nhập số lượng nhập thêm: ").strip()
                
                if not (qty_str.isdigit() and int(qty_str) > 0):
                    print("[Lỗi] Số lượng Nhập kho không hợp lệ! Vui lòng nhập số nguyên dương.")
                else:
                    add_qty = int(qty_str)
                    target_product['quantity'] += add_qty
                    print(f"Nhập kho thành công! Tồn kho hiện tại của '{target_product['product_name']}': {target_product['quantity']}")
                    
        case '4':
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            max_sold = 0
            best_seller_name = ""
            
            for i, p in enumerate(product_list, 1):
                rev = p['price'] * p['sold']
                total_revenue += rev
                
                print(f"{i}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {rev}")
                
                if p['sold'] > max_sold:
                    max_sold = p['sold']
                    best_seller_name = p['product_name']
            if total_revenue == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller_name}")
                
        case '5':
            print("\nThoát chương trình. Hẹn gặp lại!")
            break
            
        case _:
            print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")