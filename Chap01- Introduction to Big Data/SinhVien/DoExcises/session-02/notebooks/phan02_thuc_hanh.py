"""
PHẦN 2: THỰC HÀNH KỸ THUẬT (Q5-Q8)
Chủ đề: So sánh hiệu năng CSV vs Parquet — Columnar Storage trong Data Lakehouse
"""

import pandas as pd
import time
import os

# === Đường dẫn ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "..", "output")
FIGURES_DIR = os.path.join(OUTPUT_DIR, "figures")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(FIGURES_DIR, exist_ok=True)

# =============================================
# CÂU 5: Chuyển đổi dữ liệu GDP sang Parquet
# =============================================
print("=" * 60)
print("CÂU 5: Chuyển đổi DataFrame sang định dạng Parquet")
print("=" * 60)

# Đọc dữ liệu gốc từ URL
url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
df = pd.read_csv(url)
print(f"  -> Đã tải dữ liệu: {df.shape[0]} dòng, {df.shape[1]} cột")

# Lưu DataFrame dưới dạng tệp Parquet (tên file lưu là 'gdp.parquet')
parquet_path = os.path.join(DATA_DIR, "gdp.parquet")
df.to_parquet(parquet_path)
print(f"  -> Đã lưu tệp Parquet tại: {parquet_path}")

# =============================================
# CÂU 6: Đo thời gian đọc CSV vs Parquet
# =============================================
print("\n" + "=" * 60)
print("CÂU 6: So sánh thời gian đọc CSV vs Parquet")
print("=" * 60)

# Lưu tệp CSV local để đo thời gian đọc từ đĩa
csv_path = os.path.join(DATA_DIR, "gdp.csv")
df.to_csv(csv_path, index=False)

# Đo thời gian đọc CSV từ đĩa
start = time.time()
df_csv = pd.read_csv(csv_path)
time_csv = time.time() - start

# Đo thời gian đọc tệp Parquet từ đĩa
start = time.time()
df_parquet = pd.read_parquet(parquet_path)
time_parquet = time.time() - start

print(f"  Thời gian đọc tệp CSV:    {time_csv:.6f} giây")
print(f"  Thời gian đọc tệp Parquet: {time_parquet:.6f} giây")
print(f"  Chênh lệch: Parquet nhanh hơn {time_csv / time_parquet:.2f} lần" if time_parquet > 0 else "")

# =============================================
# CÂU 7: So sánh dung lượng lưu trữ
# =============================================
print("\n" + "=" * 60)
print("CÂU 7: So sánh dung lượng tệp CSV vs Parquet")
print("=" * 60)

# Lấy kích thước tệp tính bằng KB
size_csv = os.path.getsize(csv_path) / 1024
size_parquet = os.path.getsize(parquet_path) / 1024

print(f"  Dung lượng tệp CSV:    {size_csv:.2f} KB")
print(f"  Dung lượng tệp Parquet: {size_parquet:.2f} KB")
print(f"  Parquet nhỏ hơn {size_csv / size_parquet:.2f} lần")

# =============================================
# CÂU 8: Truy vấn cột cụ thể trên Parquet
# =============================================
print("\n" + "=" * 60)
print("CÂU 8: Column projection — chỉ đọc cột cần thiết từ Parquet")
print("=" * 60)

# Chỉ đọc đúng 2 cột "Country Name" và "Value" từ tệp Parquet
# mà không cần nạp các cột còn lại vào RAM
df_subset = pd.read_parquet(parquet_path, columns=["Country Name", "Value"])
print(df_subset.head())

print("\n" + "=" * 60)
print("HOÀN THÀNH PHẦN 2: THỰC HÀNH KỸ THUẬT")
print("=" * 60)
