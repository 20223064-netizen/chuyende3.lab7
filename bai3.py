import pandas as pd

# 1. Đọc dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# 2. Tính điểm trung bình (nếu chưa có)
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# 3. Hàm xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "A"
    elif diem >= 7.0:
        return "B"
    elif diem >= 5.5:
        return "C"
    elif diem >= 4.0:
        return "D"
    else:
        return "F"

# 4. Tạo cột XepLoai
df["XepLoai"] = df["DiemTB"].apply(xep_loai)

# 5. In kết quả
print(df[["MaSV", "HoTen", "DiemTB", "XepLoai"]])
