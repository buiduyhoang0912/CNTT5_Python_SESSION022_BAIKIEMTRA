import logging
from tabulate import tabulate

logging.basicConfig(
    filename="product_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

product_db = [
    {"product_id": "P01", "product_name": "Coca Cola", "price": 15000, "quantity": 15},
    {"product_id": "P02", "product_name": "Pepsi", "price": 12000, "quantity": 20},
    {"product_id": "P03", "product_name": "Sprite", "price": 20000, "quantity": 18}
]

def is_empty(string_input):
    return string_input == ""

def find_product_index(product_id, products):
    for i in range(len(products)):
        if products[i]['product_id'].upper() == product_id.upper():
            return i
    return -1

def display_products(products):
    if not products:
        print("Chưa có sản phẩm nào.")
        return

    sorted_products = sorted(products, key=lambda x: x['price'], reverse=True)
    
    table_data = []
    for index, prod in enumerate(sorted_products, start=1):
        table_data.append({
            "STT": index,
            "ID": prod["product_id"],
            "TÊN SẢN PHẨM": prod["product_name"],
            "GIÁ": prod["price"],
            "SỐ LƯỢNG": prod["quantity"]
        })
        
    print("\n===== DANH SÁCH SẢN PHẨM (GIÁ GIẢM DẦN) =====")
    print(tabulate(table_data, headers="keys", tablefmt="grid"))
    logging.info("User viewed product list.")

def add_product(products):
    print("\n--- THÊM SẢN PHẨM MỚI ---")
    
    while True:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        if is_empty(product_id):
            print("Không được để trống mã sản phẩm!")
            continue
        if find_product_index(product_id, products) != -1:
            print("Mã đã tồn tại! Vui lòng nhập lại.")
            logging.warning(f"Duplicate product ID {product_id}")
            return
        break

    while True:
        product_name = input("Nhập tên sản phẩm: ").strip().title()
        if is_empty(product_name):
            print("Không được để trống tên sản phẩm!")
            continue
        break

    while True:
        price_input = input("Nhập giá sản phẩm: ").strip()
        if is_empty(price_input):
            print("Không được để trống giá!")
            continue
        try:
            price = int(price_input)
            if price <= 0:
                print("Giá phải lớn hơn 0.")
                continue
        except ValueError:
            print("Giá phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input")
            continue
        break

    while True:
        quantity_input = input("Nhập số lượng sản phẩm: ").strip()
        if is_empty(quantity_input):
            print("Không được để trống số lượng!")
            continue
        try:
            quantity = int(quantity_input)
            if quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue
        except ValueError:
            print("Số lượng phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid quantity input")
            continue
        break

    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }
    products.append(new_product)
    print(f"Thêm thành công sản phẩm {product_id}!")
    logging.info(f"Added new product {product_id}")

def update_product(products):
    print("\n--- CẬP NHẬT THÔNG TIN SẢN PHẨM ---")
    product_id = input("Nhập mã sản phẩm cần sửa: ").strip()
    
    index = find_product_index(product_id, products)
    
    if index == -1:
        print("Không tìm thấy sản phẩm.")
        logging.warning(f"Product {product_id.upper()} not found")
        return

    print(f"-> Đang sửa sản phẩm: {products[index]['product_name']}")
    
    while True:
        new_name = input("Nhập tên mới: ").strip().title()
        if is_empty(new_name):
            print("Không được để trống tên!")
            continue
        break
        
    while True:
        new_price_input = input("Nhập giá mới: ").strip()
        try:
            new_price = int(new_price_input)
            if new_price <= 0:
                print("Giá phải lớn hơn 0.")
                continue
        except ValueError:
            print("Giá phải là số. Vui lòng nhập lại.")
            continue
        break

    while True:
        new_quantity_input = input("Nhập số lượng mới: ").strip()
        try:
            new_quantity = int(new_quantity_input)
            if new_quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue
        except ValueError:
            print("Số lượng phải là số. Vui lòng nhập lại.")
            continue
        break

    products[index]['product_name'] = new_name
    products[index]['price'] = new_price
    products[index]['quantity'] = new_quantity
    
    print("Cập nhật thành công.")
    logging.info(f"Updated product {products[index]['product_id']}")

if __name__ == "__main__":
    choice = 0 
    while choice != "4":
        print(
            """
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm
3. Cập nhật sản phẩm
4. Thoát
====================================="""
        )
        choice = input("Chọn chức năng: ").strip()
        
        match choice:
            case "1":
                display_products(product_db)
            case "2":
                add_product(product_db)
            case "3":
                update_product(product_db)
            case "4":
                print("Cảm ơn bạn đã sử dụng chương trình.")
                logging.info("System closed.")
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")
