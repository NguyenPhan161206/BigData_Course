"""
PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG (Q7-Q10)
Chủ đề: Nền tảng & Sự tiến hóa của Big Data
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# === Đường dẫn ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
FIGURES_DIR = os.path.join(BASE_DIR, "..", "output", "figures")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(FIGURES_DIR, exist_ok=True)

# =============================================
# CÂU 7: Đọc dữ liệu GDP từ URL và khám phá
# =============================================
print("=" * 60)
print("CÂU 7: Tải và khám phá dữ liệu GDP thế giới")
print("=" * 60)

url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"

# TODO: Đọc dữ liệu từ URL sử dụng pandas và gán vào biến df
df = pd.read_csv(url)

# Lưu vào thư mục data
df.to_csv(os.path.join(DATA_DIR, "gdp.csv"), index=False)
print(f"  -> Đã lưu dữ liệu vào {os.path.join(DATA_DIR, 'gdp.csv')}")

# TODO: Hiển thị 5 dòng đầu tiên của bảng dữ liệu
print("\n5 dòng đầu tiên:")
print(df.head())

# TODO: In ra tổng số dòng và số cột của bộ dữ liệu
print(f"\nSố dòng: {df.shape[0]}, Số cột: {df.shape[1]}")

# =============================================
# CÂU 8: Lọc dữ liệu GDP Việt Nam (2000-2016)
# =============================================
print("\n" + "=" * 60)
print("CÂU 8: Lọc GDP Việt Nam từ 2000 đến 2016")
print("=" * 60)

# TODO: Lọc dữ liệu có cột "Country Name" là "Vietnam" và "Year" từ 2000 đến 2016
df_vn = df[(df["Country Name"] == "Viet Nam") & (df["Year"] >= 2000) & (df["Year"] <= 2016)]

# TODO: Tính GDP trung bình (cột "Value") của Việt Nam trong giai đoạn này
mean_gdp = df_vn["Value"].mean()
print(f"\nGDP trung bình của Việt Nam (2000-2016): {mean_gdp:,.2f} USD")

# =============================================
# CÂU 9: Đếm quốc gia và kiểm tra null
# =============================================
print("\n" + "=" * 60)
print("CÂU 9: Đếm quốc gia duy nhất và kiểm tra null")
print("=" * 60)

# TODO: Đếm số lượng giá trị duy nhất trong cột "Country Name"
num_countries = df["Country Name"].nunique()
print(f"Số lượng quốc gia/vùng lãnh thổ: {num_countries}")

# TODO: Kiểm tra số lượng dòng bị thiếu dữ liệu (null) ở mỗi cột
null_summary = df.isnull().sum()
print(null_summary)

# =============================================
# CÂU 10: Vẽ biểu đồ GDP Việt Nam (1980-2016)
# =============================================
print("\n" + "=" * 60)
print("CÂU 10: Vẽ biểu đồ tăng trưởng GDP Việt Nam")
print("=" * 60)

# Lọc dữ liệu Việt Nam từ năm 1980 đến 2016
df_vn_trend = df[(df["Country Name"] == "Viet Nam") & (df["Year"] >= 1980) & (df["Year"] <= 2016)]

plt.figure(figsize=(10, 6))

# TODO: Vẽ biểu đồ đường với trục X là cột "Year", trục Y là cột "Value"
plt.plot(df_vn_trend["Year"], df_vn_trend["Value"], marker="o", color="blue", label="GDP Viet Nam")

# Thiết lập tiêu đề và nhãn trục
plt.title("Biểu đồ tăng trưởng GDP Việt Nam (1980 - 2016)", fontsize=14)
plt.xlabel("Năm")
plt.ylabel("GDP (USD)")
plt.grid(True)
plt.legend()
plt.tight_layout()

# TODO: Lưu biểu đồ vào đường dẫn '../output/figures/vietnam_gdp.png'
figure_path = os.path.join(FIGURES_DIR, "vietnam_gdp.png")
plt.savefig(figure_path)
print(f"  -> Đã lưu biểu đồ vào {figure_path}")
plt.show()
