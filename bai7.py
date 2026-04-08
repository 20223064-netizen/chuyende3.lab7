import pandas as pd

# --- Đọc dữ liệu ---
df = pd.read_csv("diem_sinhvien.csv")

# --- Tính lại điểm trung bình ---
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# --- Hàm xếp loại ---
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

# --- Bài 7: GroupBy theo giới tính ---
tb_theo_gt = df.groupby("GioiTinh")["DiemTB"].mean()

print("=== ĐIỂM TB THEO GIỚI TÍNH ===")
print(tb_theo_gt)
