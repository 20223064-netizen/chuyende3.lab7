import pandas as pd
import numpy as np

# 1. Đọc file CSV
try:
    df = pd.read_csv("diem_sinhvien.csv", encoding='utf-8')
except:
    df = pd.read_csv("diem_sinhvien.csv", encoding='latin1')

print("=== 1. 5 DÒNG ĐẦU ===")
print(df.head(), "\n")

print("=== 2. 5 DÒNG CUỐI ===")
print(df.tail(), "\n")

print("=== 3. THÔNG TIN CẤU TRÚC DỮ LIỆU ===")
print(df.info(), "\n")

print("=== 4. THỐNG KÊ MÔ TẢ ===")
print(df.describe())

