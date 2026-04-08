import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# Tính lại DiemTB nếu chưa có
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# --- Bài 14: Sinh viên có điểm cao nhất từng lớp ---
idx = df.groupby("Lop")["DiemTB"].idxmax()
sv_max = df.loc[idx, ["HoTen", "Lop", "DiemTB"]]

print("=== SINH VIÊN CÓ ĐIỂM CAO NHẤT TỪNG LỚP ===")
print(sv_max)
