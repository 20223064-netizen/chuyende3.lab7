import pandas as pd
import numpy as np

# Đọc dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# Tính lại DiemTB nếu chưa có
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# --- Bài 15: Tạo cột KetQua ---
df["KetQua"] = np.where(df["DiemTB"] >= 4.0, "Do", "Truot")

# Thống kê số lượng đỗ/trượt theo lớp
so_luong = pd.crosstab(df["Lop"], df["KetQua"])
print("=== SỐ LƯỢNG ĐỖ/TRƯỢT THEO LỚP ===")
print(so_luong)

# Thống kê tỷ lệ (%) đỗ/trượt theo lớp
ty_le = pd.crosstab(df["Lop"], df["KetQua"], normalize="index") * 100
print("\n=== TỶ LỆ ĐỖ/TRƯỢT THEO LỚP (%) ===")
print(ty_le.round(2))
