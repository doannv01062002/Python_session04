scores = {"An": 8, "Bình": 9, "Châu": 7}

ds_khoa = list(scores.keys())
print(f"Danh sách khóa: {ds_khoa}")

ds_gia_tri = list(scores.values())
print(f"Danh sách giá trị: {ds_gia_tri}")

ds_cap = list(scores.items())
print(f"Danh sách cặp khóa-giá trị: {ds_cap}")