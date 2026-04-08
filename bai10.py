import pandas as pd

# Nếu df đã được tạo từ các bài trước thì không cần đoạn này
data = {
    "MaSV": ["SV01", "SV02", "SV03", "SV04", "SV05"],
    "HoTen": ["Nguyen Van A", "Tran Thi B", "Le Van C", "Pham Thi D", "Hoang Van E"],
    "GioiTinh": ["Nam", "Nu", "Nam", "Nu", "Nam"],
    "Lop": ["CT1", "CT1", "CT2", "CT2", "CT1"],
    "ChuyenNganh": ["CNTT", "CNTT", "KTPM", "CNTT", "KTPM"],
    "DiemTB": [7.5, 8.0, 6.8, 9.1, 5.9],
    "XepLoai": ["B", "B", "C", "A", "C"]
}

df = pd.DataFrame(data)

# --- BÀI 10 ---
pivot1 = pd.pivot_table(
    df,
    index="Lop",
    columns="XepLoai",
    values="MaSV",
    aggfunc="count",
    fill_value=0
)

print("=== PIVOT TABLE THEO LỚP VÀ XẾP LOẠI ===")
print(pivot1)
