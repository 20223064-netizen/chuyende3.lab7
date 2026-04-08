import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# --- Tính lại DiemTB để chắc chắn có ---
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# --- Xếp loại ---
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

df["XepLoai"] = df["DiemTB"].apply(xep_loai)

# --- Bài 5: Thống kê tần suất ---
print("=== THỐNG KÊ GIỚI TÍNH ===")
print(df["GioiTinh"].value_counts())

print("\n=== THỐNG KÊ LỚP ===")
print(df["Lop"].value_counts())

print("\n=== THỐNG KÊ CHUYÊN NGÀNH ===")
print(df["ChuyenNganh"].value_counts())

print("\n=== THỐNG KÊ XẾP LOẠI ===")
print(df["XepLoai"].value_counts())
