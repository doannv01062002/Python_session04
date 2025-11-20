products = { "A": 120, "B": 80, "C": 300, "D": 50 }

print(f"Dữ liệu gốc: {products}")
print("-" * 30)

if "A" in products:
    print(f"1. Sản phẩm 'A' có tồn tại. Giá là: {products['A']}")
else:
    print("1. Sản phẩm 'A' đã bị xóa.")

danh_sach_sap_xep = sorted(products.items(), key=lambda x: x[1])

dict_sap_xep = dict(danh_sach_sap_xep)
print(f"2. Danh sách sau khi sắp xếp giá tăng dần: {dict_sap_xep}")

tong_gia = sum(products.values())
print(f"3. Tổng giá trị các sản phẩm: {tong_gia}")

keys_can_xoa = []
for ten, gia in products.items():
    if gia > 200:
        keys_can_xoa.append(ten)

for ten in keys_can_xoa:
    del products[ten]

print(f"4. Danh sách sau khi xóa sản phẩm giá > 200: {products}")