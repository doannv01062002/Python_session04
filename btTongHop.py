def menu():
    print("Menu Quản lý:")
    print("1.Thêm mới sản phẩm.")
    print("2. Hiển thị danh sách sản phẩm.")
    print("3. Tìm kiếm sản phẩm theo mã sản phẩm.")
    print("4. Cập nhật thông tin sản phẩm.")
    print("5. Xóa sản phẩm theo mã sản phẩm.")
    print("0. Thoát chương trình.")

products = []

def get_all():
    for product in products:
        print(product)

def add_product(product):
    products.append(product)

def find_by_id(product_id):
    for product in products:
        if product['id'] == product_id:
            print("Sản phẩm tìm thấy:", product)
            return product
    print("Không tìm thấy sản phẩm với mã:", product_id)
    return None


def update_product(product_id, updated_info):
    product = find_by_id(product_id)
    if product:
        product.update(updated_info)
        return True
    return False

def delete_product(product_id):
    global products
    products = [product for product in products if product['id'] != product_id]

while True:
    menu()
    choice = input("Chọn chức năng (0-5): ")

    if choice == '0':
        print("Thoát chương trình.")
        break
    elif choice == '1':
        print("Vui lòng nhập thông tin sản phẩm mới: ")
        id = input("Mã sản phẩm: ")
        name = input("Tên sản phẩm: ")
        quantity = input("Số lượng: ")
        price = input("Giá sản phẩm: ")

        product = {
            "id": id,
            "name":name,
            "quantity": quantity,
            "price": price
        }

        add_product(product)
    elif choice == '2':
        print("Danh sách sản phẩm:")
        get_all()
    elif choice == '3':
        print("Nhập mã sản phẩm cần tìm: ")
        search_id = input("Mã sản phẩm: ")
        product = find_by_id(search_id)
    elif choice == '4':
        print("Vui lòng nhập thông tin sản phẩm mới: ")
        id = input("Mã sản phẩm: ")
        name = input("Tên sản phẩm: ")
        quantity = input("Số lượng: ")
        price = input("Giá sản phẩm: ")

        product = {
            "id": id,
            "name":name,
            "quantity": quantity,
            "price": price
        }
        update_product(id, product)
    elif choice == '5':
        print("Nhập mã sản phẩm cần xóa: ")
        delete_id = input("Mã sản phẩm: ")
        delete_product(delete_id)
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
