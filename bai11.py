import pandas as pd

# Đọc dữ liệu (nếu trước đó đã có df thì không cần dòng này)
df = pd.read_csv("diem_sinhvien.csv")

# Bài 11: Crosstab theo lớp và giới tính
bang_cheo = pd.crosstab(df["Lop"], df["GioiTinh"])

print("=== BẢNG CHÉO LỚP - GIỚI TÍNH ===")
print(bang_cheo)
