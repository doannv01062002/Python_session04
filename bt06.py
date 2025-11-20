student = {
    "name": "Lan",
    "scores": {
        "math": 9,
        "english": 8,
        "history": 7
    }
}

print("--- THÔNG TIN SINH VIÊN ---")
print(f"Tên: {student['name']}")

diem_anh = student["scores"]["english"]
print(f"Điểm môn English: {diem_anh}")

danh_sach_diem = student["scores"]

tong_diem = sum(danh_sach_diem.values())
so_luong_mon = len(danh_sach_diem)

diem_trung_binh = tong_diem / so_luong_mon

print(f"Điểm trung bình: {diem_trung_binh:.2f}")