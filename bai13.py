import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("diem_sinhvien.csv")

# --- Bắt buộc phải tính DiemTB trước ---
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

# Tạo cột xếp hạng trong từng lớp
df["XepHangTrongLop"] = df.groupby("Lop")["DiemTB"].rank(
    ascending=False,   # Điểm cao -> hạng 1
    method="dense"     # Không bỏ số hạng
)

# In kết quả
print(
    df[["HoTen", "Lop", "DiemTB", "XepHangTrongLop"]]
    .sort_values(["Lop", "XepHangTrongLop"])
)
