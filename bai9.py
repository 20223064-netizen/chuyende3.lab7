import pandas as pd

# Nếu bạn đã có df từ bài trước thì bỏ đoạn này
data = {
    "MaSV": ["SV01", "SV02", "SV03", "SV04", "SV05"],
    "HoTen": ["Nguyen Van A", "Tran Thi B", "Le Van C", "Pham Thi D", "Hoang Van E"],
    "GioiTinh": ["Nam", "Nu", "Nam", "Nu", "Nam"],
    "Lop": ["CT1", "CT1", "CT2", "CT2", "CT1"],
    "ChuyenNganh": ["CNTT", "CNTT", "KTPM", "CNTT", "KTPM"],
    "DiemTB": [7.5, 8.0, 6.8, 9.1, 5.9]
}

df = pd.DataFrame(data)

# --- BÀI 9 ---
baocao = df.groupby(["Lop", "GioiTinh"])["DiemTB"].agg(
    SoLuong="count",
    TrungBinh="mean",
    CaoNhat="max",
    ThapNhat="min"
)

print("=== BÁO CÁO THEO LỚP VÀ GIỚI TÍNH ===")
print(baocao)
