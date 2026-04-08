import pandas as pd

# 1. Đọc dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# 2. Tính điểm trung bình
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# 3. In kết quả
print(df[["MaSV", "HoTen", "DiemQT", "DiemGK", "DiemCK", "DiemTB"]])
