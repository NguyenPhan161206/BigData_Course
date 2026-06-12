# BÀI TẬP BUỔI 01
## Chủ đề: Nền tảng & Sự tiến hóa của Big Data

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vấn đáp cá nhân nhanh (3–5 phút/SV).
> Bài tập này được thiết kế để luyện tập đúng trọng tâm kiểm tra, giúp sinh viên làm quen với việc giải thích khái niệm bản chất, phân biệt các kiến trúc dữ liệu và phân tích các bài toán thực tế.

### Mục tiêu học thuật
- **[CLO1]**: Nhớ và giải thích được định nghĩa Big Data và 3 đặc trưng cốt lõi (Volume, Velocity, Variety) bằng ví dụ doanh nghiệp thực tế tại Việt Nam.
- **[CLO2]**: Phân biệt được sự khác nhau căn bản giữa RDBMS (OLTP), Data Warehouse (OLAP) và Data Lake.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| GDP World Dataset | Tải trực tiếp từ URL public thông qua thư viện Pandas | Khám phá dữ liệu, lọc thông tin, trực quan hóa xu hướng tăng trưởng bằng biểu đồ đường |

### Thiết lập môi trường
```python
# Cài đặt các thư viện cần thiết nếu chưa có
# !pip install pandas matplotlib
import pandas as pd
import matplotlib.pyplot as plt
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── data/         ← Thư mục chứa dữ liệu tải về (nếu có)
├── notebooks/    ← Thư mục chạy Jupyter Notebook hoặc file script python
└── output/       
    └── figures/  ← Lưu trữ biểu đồ kết quả tại đây
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Phân biệt khái niệm dữ liệu cấu trúc (structured), bán cấu trúc (semi-structured) và phi cấu trúc (unstructured). Nêu 1 ví dụ cụ thể cho mỗi loại trong hoạt động kinh doanh của sàn thương mại điện tử Shopee.

2. *(R/U)* Tại sao thuộc tính "Velocity" (Tốc độ) của Big Data lại tạo ra thách thức lớn đối với các cơ sở dữ liệu quan hệ (RDBMS) truyền thống? Hãy giải thích cơ chế ghi log và cập nhật chỉ mục (index) khiến RDBMS bị nghẽn khi đối mặt với luồng dữ liệu giao dịch liên tục tốc độ cao.

3. *(R/U)* So sánh mục đích sử dụng và đối tượng người dùng chính của hai hệ thống: Hệ quản trị cơ sở dữ liệu quan hệ (RDBMS - phục vụ OLTP) và Kho dữ liệu (Data Warehouse - phục vụ OLAP).

4. *(R/U)* Giải thích khái niệm "Schema-on-Write" (Định hình khi ghi) của Data Warehouse và "Schema-on-Read" (Định hình khi đọc) của Data Lake. Điểm khác biệt này ảnh hưởng như thế nào đến tốc độ nạp dữ liệu (data ingestion) ban đầu vào hệ thống?

5. *(R/U)* Mô tả 3 đặc trưng cốt lõi (Volume - Thể tích, Velocity - Tốc độ, Variety - Đa dạng) của Big Data thông qua trường hợp hoạt động của ứng dụng ví điện tử MoMo tại Việt Nam.

6. *(R/U)* Một sinh viên nhận định: "Data Lake là giải pháp công nghệ tiên tiến hơn nên sẽ thay thế hoàn toàn cho Data Warehouse trong mọi doanh nghiệp hiện đại." Nhận định này đúng hay sai? Hãy giải thích khái quát lý do dựa trên nhu cầu báo cáo và phân tích của doanh nghiệp.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

7. *(Ap)* Thực hành tải và khám phá dữ liệu GDP thế giới bằng Python/Pandas. Điền vào phần `# TODO` để đọc dữ liệu trực tiếp từ URL và hiển thị thông tin cơ bản:

   ```python
   import pandas as pd

   # URL chứa bộ dữ liệu GDP
   url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"

   # TODO: Đọc dữ liệu từ URL sử dụng pandas và gán vào biến df
   df = ___

   # TODO: Hiển thị 5 dòng đầu tiên của bảng dữ liệu
   ___

   # TODO: In ra tổng số dòng và số cột của bộ dữ liệu
   print(f"Số dòng: {___}, Số cột: {___}")
   ```

   *Kết quả kỳ vọng:* DataFrame được tải thành công, hiển thị đúng cấu trúc các cột (Country Name, Country Code, Year, Value) và in ra số dòng là 11507, số cột là 4.

8. *(Ap)* Viết mã Python để lọc ra dữ liệu GDP của riêng Việt Nam từ năm 2000 đến 2016, sau đó tính giá trị GDP trung bình trong giai đoạn này:

   ```python
   # TODO: Lọc dữ liệu có cột "Country Name" là "Vietnam" và "Year" từ 2000 đến 2016
   df_vn = df[(df['Country Name'] == 'Vietnam') & (df['Year'] >= 2000) & (df['Year'] <= 2016)]

   # TODO: Tính GDP trung bình (cột "Value") của Việt Nam trong giai đoạn này
   mean_gdp = ___
   print(f"GDP trung bình của Việt Nam (2000-2016): {mean_gdp:,.2f} USD")
   ```

   *Kết quả kỳ vọng:* Giá trị trung bình được tính chính xác (khoảng 102 tỷ USD).

9. *(Ap)* Sử dụng Pandas để đếm số lượng quốc gia/vùng lãnh thổ duy nhất có trong bộ dữ liệu GDP này và kiểm tra xem cột dữ liệu nào có chứa giá trị trống (null):

   ```python
   # TODO: Đếm số lượng giá trị duy nhất trong cột "Country Name"
   num_countries = ___
   print(f"Số lượng quốc gia/vùng lãnh thổ: {num_countries}")

   # TODO: Kiểm tra số lượng dòng bị thiếu dữ liệu (null) ở mỗi cột
   null_summary = ___
   print(null_summary)
   ```

10. *(Ap)* Vẽ biểu đồ đường thể hiện sự tăng trưởng GDP của Việt Nam từ năm 1980 đến 2016. Lưu ý thiết lập đầy đủ tiêu đề, nhãn trục và lưu file vào thư mục `../output/figures/vietnam_gdp.png`:

    ```python
    # Lọc dữ liệu Việt Nam từ năm 1980 đến 2016
    df_vn_trend = df[(df['Country Name'] == 'Vietnam') & (df['Year'] >= 1980) & (df['Year'] <= 2016)]

    plt.figure(figsize=(10, 6))

    # TODO: Vẽ biểu đồ đường với trục X là cột "Year", trục Y là cột "Value"
    plt.plot(___, ___, marker='o', color='blue', label='GDP Vietnam')

    # Thiết lập tiêu đề và nhãn trục
    plt.title("Biểu đồ tăng trưởng GDP Việt Nam (1980 - 2016)", fontsize=14)
    plt.xlabel("Năm")
    plt.ylabel("GDP (USD)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    # TODO: Lưu biểu đồ vào đường dẫn '../output/figures/vietnam_gdp.png'
    plt.savefig(___)
    plt.show()
    ```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

11. *(An/Ev)* Dựa vào biểu đồ GDP Việt Nam vừa vẽ ở câu 10, hãy nhận xét về xu hướng tăng trưởng. Tại sao dữ liệu lịch sử dạng này (được cập nhật theo năm) lại chỉ được coi là dữ liệu truyền thống phục vụ phân tích (OLAP) chứ không phải là Big Data về mặt Velocity?

12. *(An/Ev)* Tình huống doanh nghiệp: Chuỗi siêu thị Bách Hóa Xanh muốn lưu trữ toàn bộ dữ liệu hóa đơn giao dịch của hàng triệu khách hàng trong 5 năm qua để chạy các báo cáo phân tích doanh thu hàng tháng và hành vi tiêu dùng định kỳ. Hãy đề xuất doanh nghiệp nên sử dụng RDBMS, Data Warehouse hay Data Lake để tối ưu hóa chi phí lưu trữ và hiệu năng truy vấn. Lập luận rõ lý do cho sự lựa chọn đó.

13. *(An/Ev)* Giả sử Bách Hóa Xanh quyết định nâng cấp chiến lược: Họ muốn lắp đặt camera giám sát tại tất cả cửa hàng để nhận diện khuôn mặt khách hàng, phân tích biểu cảm và hành vi của họ theo thời gian thực ngay khi họ đứng trước quầy kệ nhằm điều chỉnh chương trình khuyến mãi tức thời. Tình huống này làm thay đổi đặc trưng dữ liệu như thế nào về mặt Variety và Velocity? Kiến trúc đề xuất ở câu 12 có còn đáp ứng được bài toán mới này không?

14. *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa tính nhất quán dữ liệu (Data Consistency/Governance) và tính linh hoạt (Flexibility) khi so sánh giữa kiến trúc Data Warehouse (Schema-on-Write) và Data Lake (Schema-on-Read).

15. *(An/Ev)* Hiện tượng "Data Swamp" (Đầm lầy dữ liệu) là gì? Hãy chỉ ra 2 nguyên nhân cốt lõi dẫn đến việc một Data Lake bị biến thành Data Swamp trong các doanh nghiệp hiện nay và đề xuất cách ngăn ngừa ở góc độ quản lý.

16. *(An/Ev)* Một công ty khởi nghiệp công nghệ tài chính (Fintech) tại Việt Nam muốn xây dựng hệ thống tự động đánh giá điểm tín dụng khách hàng dựa trên: lịch sử giao dịch ngân hàng (cấu trúc), lịch sử cuộc gọi chăm sóc khách hàng (âm thanh phi cấu trúc) và các bình luận công khai trên mạng xã hội (văn bản bán cấu trúc). Hãy so sánh sự phù hợp của Data Warehouse và Data Lake trong việc lưu trữ các nguồn dữ liệu đa dạng này của công ty Fintech.

17. *(An/Ev)* Phân tích tác động của đặc trưng "Variety" đến chi phí xử lý dữ liệu. Tại sao việc thu thập và phân tích dữ liệu phi cấu trúc (như hình ảnh từ camera giám sát) lại đòi hỏi tài nguyên tính toán và chi phí công nghệ cao hơn nhiều lần so với dữ liệu có cấu trúc dạng bảng?

18. *(An/Ev)* Đọc đoạn code Python tối ưu hóa bộ nhớ sau và giải thích tại sao khi xử lý tệp dữ liệu lớn (CSV hàng chục GB), việc sử dụng tham số `chunksize` trong Pandas lại là một kỹ thuật bắt buộc đối với các nhà phân tích dữ liệu để tránh lỗi tràn bộ nhớ (Out of Memory - OOM):

    ```python
    import pandas as pd
    
    # Đọc tệp lớn theo từng khối (chunk) gồm 10,000 dòng mỗi lần
    chunk_iterator = pd.read_csv('../data/large_dataset.csv', chunksize=10000)
    
    for chunk in chunk_iterator:
        # Thực hiện tính toán và lọc dữ liệu trên từng khối nhỏ
        # để giải phóng bộ nhớ RAM liên tục
        pass
    ```

19. *(An/Ev)* Lập luận phản biện: Một giám đốc tài chính (CFO) đề xuất cắt giảm toàn bộ ngân sách đầu tư cho dự án Data Lake vì cho rằng doanh nghiệp chỉ cần các báo cáo tài chính hàng tháng lấy từ Data Warehouse hiện tại là đủ. Hãy đóng vai Trưởng bộ phận Dữ liệu (Chief Data Officer) để thuyết phục CFO giữ lại dự án Data Lake bằng cách nêu ra 2 giá trị kinh doanh thực tế mà Data Warehouse không thể mang lại.

20. *(An/Ev)* Đánh giá tính khả thi: Đối với một doanh nghiệp nhỏ hoặc vừa (SME) ở Việt Nam có tổng số lượng bản ghi giao dịch khách hàng dưới 100,000 dòng, việc xây dựng một hệ thống Big Data (như Hadoop cluster hay Data Lake quy mô lớn) có thực sự mang lại hiệu quả kinh tế (ROI) không? Tại sao?

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và code của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 01 môn Big Data với chủ đề "Nền tảng & Sự tiến hóa của Big Data".
Hình thức kiểm tra trên lớp sẽ là Vấn đáp cá nhân nhanh (3–5 phút/SV).

[Dán phần trả lời các câu hỏi và code chạy thực tế của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Độ chính xác và chiều sâu của các câu trả lời lý thuyết (đặc biệt là khả năng phân biệt RDBMS, Data Warehouse và Data Lake).
2. Code Python/Pandas chạy đúng và cho ra kết quả trùng khớp với kết quả kỳ vọng không.
3. Lập luận trong phần phân tích tình huống thực tế doanh nghiệp Việt Nam có logic và thực tế không.

Cuối cùng, hãy đóng vai Giảng viên để đặt cho tôi 2 câu hỏi phản biện ngắn mà bạn cho rằng Giảng viên sẽ hỏi trực tiếp tôi trên lớp khi nhìn vào bài làm này.
```
