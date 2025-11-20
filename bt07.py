products = { "A": 120, "B": 80, "C": 300, "D": 50 }

print(f"Danh sách ban đầu: {products}")
print("-" * 30)

san_pham_can_xoa = []

for ten, gia in products.items():
    if gia < 100:
        san_pham_can_xoa.append(ten)

for ten in san_pham_can_xoa:
    del products[ten]

print(f"1. Danh sách sau khi xóa (giá < 100): {products}")

products["E"] = 150

print(f"2. Danh sách sau khi thêm 'E': {products}")

so_luong = len(products)
print(f"3. Tổng số lượng sản phẩm hiện tại: {so_luong}")