# BÀI TẬP BUỔI 02
## Chủ đề: Các xu hướng công nghệ Big Data hiện đại

> **🎯 Hình thức kiểm tra trên lớp buổi này:** So sánh trade-off công nghệ và phản biện kiến trúc.
> Bài tập này tập trung vào việc đánh giá khả năng hiểu bản chất các mô hình hạ tầng (Cloud, Edge, Hybrid) và tư duy thiết kế kiến trúc hiện đại (Data Lakehouse, ACID Transactions) thông qua các bài toán thực tế của doanh nghiệp.

### Mục tiêu học thuật
- **[CLO2]**: Phân biệt được sự khác biệt giữa On-premise và Public Cloud, giải thích được khi nào doanh nghiệp nên chọn mô hình nào.
- **[CLO3]**: Giải thích được khái niệm Edge Computing và Edge-to-AI, mô tả được luồng dữ liệu từ thiết bị đầu cuối lên Cloud.
- **[CLO3]**: Giải thích được kiến trúc Data Lakehouse, lý giải tại sao nó khắc phục được điểm yếu của Data Lake truyền thống.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| GDP World Dataset | Tải trực tiếp từ URL public thông qua thư viện Pandas | Chuyển đổi định dạng sang Parquet để so sánh hiệu năng lưu trữ và tốc độ truy xuất dữ liệu |

### Thiết lập môi trường
```python
# Cài đặt các thư viện cần thiết nếu chưa có
# !pip install pandas pyarrow matplotlib
import pandas as pd
import time
import os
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

1. *(R/U)* Phân biệt mô hình hạ tầng On-premise (tự vận hành tại doanh nghiệp) và Public Cloud (đám mây công cộng). Ưu và nhược điểm lớn nhất của từng mô hình khi lưu trữ dữ liệu lớn là gì?

2. *(R/U)* Định nghĩa về Edge Computing (Tính toán biên) và xu hướng Edge-to-AI. Hãy giải thích tại sao Edge Computing lại cần thiết trong các ứng dụng IoT (Internet of Things) thay vì đẩy toàn bộ dữ liệu thô trực tiếp lên Cloud trung tâm.

3. *(R/U)* Khái niệm ACID Transactions trong cơ sở dữ liệu là gì? Hãy viết tắt và giải thích ngắn gọn ý nghĩa của từng tính chất (Atomicity, Consistency, Isolation, Durability).

4. *(R/U)* Kiến trúc Data Lakehouse là gì? Nó giải quyết hai nhược điểm cốt lõi nào của mô hình dữ liệu kết hợp lỗi thời: "Data Lake truyền thống kết hợp Data Warehouse tách rời"?

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT

5. *(Ap)* Thực hành so sánh hiệu năng lưu trữ và tốc độ đọc/ghi giữa định dạng tệp CSV (truyền thống) và định dạng tệp Parquet (dạng cột - Columnar Storage, nền tảng lưu trữ của Data Lakehouse). Điền vào phần `# TODO` để chuyển đổi DataFrame dữ liệu GDP thế giới sang định dạng Parquet:

   ```python
   import pandas as pd
   import time
   import os

   # Đọc dữ liệu gốc từ URL
   df = pd.read_csv("https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv")

   # TODO: Lưu DataFrame dưới dạng tệp Parquet (tên file lưu là 'gdp.parquet')
   df.to_parquet('___')
   ```

   *Kết quả kỳ vọng:* Tệp `gdp.parquet` được tạo thành công trong thư mục làm việc.

6. *(Ap)* Viết mã Python để đo thời gian đọc tệp CSV từ đĩa so với tệp Parquet và in kết quả so sánh:

   ```python
   # Lưu tệp CSV local để đo thời gian đọc từ đĩa
   df.to_csv('gdp.csv', index=False)

   # Đo thời gian đọc CSV từ đĩa
   start = time.time()
   df_csv = pd.read_csv("gdp.csv")
   time_csv = time.time() - start

   # TODO: Đo thời gian đọc tệp Parquet 'gdp.parquet' từ đĩa
   start = time.time()
   df_parquet = ___
   time_parquet = time.time() - start

   print(f"Thời gian đọc tệp CSV: {time_csv:.6f} giây")
   print(f"Thời gian đọc tệp Parquet: {time_parquet:.6f} giây")
   ```

   *Kết quả kỳ vọng:* Thời gian đọc tệp Parquet nhanh hơn nhiều so với tệp CSV.

7. *(Ap)* Viết mã Python để so sánh dung lượng lưu trữ trên đĩa cứng (file size) của tệp CSV và tệp Parquet:

   ```python
   # TODO: Lấy kích thước tệp 'gdp.csv' và 'gdp.parquet' tính bằng KB
   size_csv = os.path.getsize('gdp.csv') / 1024
   size_parquet = os.path.getsize('___') / 1024

   print(f"Dung lượng tệp CSV: {size_csv:.2f} KB")
   print(f"Dung lượng tệp Parquet: {size_parquet:.2f} KB")
   ```

   *Kết quả kỳ vọng:* Tệp Parquet có kích thước nhỏ hơn đáng kể so với tệp CSV nhờ cơ chế nén theo cột (Columnar Compression).

8. *(Ap)* Viết mã Python để thực hiện truy vấn chọn cột cụ thể trên tệp Parquet và giải thích tại sao cơ chế lưu trữ dạng cột (Columnar Storage) của Parquet lại giúp tối ưu hiệu năng trong trường hợp này:

   ```python
   # TODO: Chỉ đọc đúng 2 cột "Country Name" và "Value" từ tệp Parquet 'gdp.parquet' mà không cần nạp các cột còn lại vào RAM
   df_subset = pd.read_parquet('gdp.parquet', columns=['___', '___'])
   print(df_subset.head())
   ```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

9. *(An/Ev)* Dựa trên kết quả thực nghiệm về thời gian đọc ở câu 6 và dung lượng tệp ở câu 7, hãy giải thích nguyên lý hoạt động của định dạng lưu trữ dạng cột (Columnar Storage) so với dạng dòng (Row-oriented Storage) của CSV dẫn đến sự chênh lệch hiệu năng đó.

10. *(An/Ev)* Tình huống thiết kế: Chuỗi cửa hàng bán lẻ WinMart có 3,000 cửa hàng trên toàn quốc. Mỗi cửa hàng được trang bị 10 camera thông minh để giám sát lượng khách hàng. Hãy phân tích và so sánh 2 phương án thiết kế hệ thống phân tích camera:
    - **Phương án A (Thuần Cloud):** Đẩy toàn bộ luồng video thô từ 30,000 camera lên Public Cloud trung tâm để chạy các mô hình AI nhận diện khuôn mặt và đếm người.
    - **Phương án B (Edge-to-AI):** Chạy mô hình AI đếm người trực tiếp tại các thiết bị xử lý biên (Edge devices) ở từng cửa hàng, sau đó chỉ gửi số liệu thống kê dạng số (VD: "Cửa hàng X có 25 người tại khung giờ Y") lên Cloud trung tâm.
    Hãy phân tích sự đánh đổi (trade-off) về mặt băng thông mạng (bandwidth), độ trễ (latency), chi phí hạ tầng và tính bảo mật của 2 phương án.

11. *(An/Ev)* Phân tích sự cần thiết của tính chất ACID Transactions trong kiến trúc Data Lakehouse. Nếu một Data Lake thông thường (chỉ lưu trữ các tệp Parquet thô trên S3 hoặc HDFS) không hỗ trợ ACID, điều gì sẽ xảy ra khi một hệ thống phân tích đang đọc dữ liệu trong khi một tiến trình ETL khác đang ghi đè/cập nhật dữ liệu vào cùng thư mục đó?

12. *(An/Ev)* Một tập đoàn viễn thông lớn tại Việt Nam (quy mô dữ liệu lịch sử cuộc gọi lên tới hàng trăm Petabytes) lo ngại các quy định nghiêm ngặt về bảo mật thông tin quốc gia khi lưu trữ dữ liệu trên Public Cloud của các nhà cung cấp nước ngoài. Hãy đóng vai trò Kiến trúc sư dữ liệu để tư vấn mô hình Hybrid Cloud nhằm cân bằng giữa tính bảo mật dữ liệu nhạy cảm và tính linh hoạt tính toán khi cần mở rộng quy mô.

13. *(An/Ev)* Tính năng "Time Travel" (Truy vấn lịch sử/Truy vết thời gian) trong Data Lakehouse hoạt động dựa trên cơ chế nào và mang lại lợi ích gì cho việc đối soát dữ liệu tài chính của doanh nghiệp khi phát hiện báo cáo của tuần trước có sai lệch?

14. *(An/Ev)* Một chuỗi rạp chiếu phim (như CGV) muốn thử nghiệm hệ thống đề xuất phim cá nhân hóa theo thời gian thực trên ứng dụng di động. Hãy giải thích tại sao việc sử dụng các dịch vụ Public Cloud (Serverless, Managed Database) lại giúp doanh nghiệp này nhanh chóng thử nghiệm (MVP) với chi phí ban đầu thấp hơn nhiều so với việc tự xây dựng hạ tầng On-premise.

15. *(An/Ev)* Metadata Layer (Lớp siêu dữ liệu) trong cấu trúc Data Lakehouse đóng vai trò gì? Tại sao lớp này lại giúp Data Lakehouse thực hiện được việc tối ưu hóa truy vấn (Query Optimization) và thực thi kiểm soát cấu trúc dữ liệu lúc ghi (Schema Enforcement) tương tự như một RDBMS?

16. *(An/Ev)* Phân tích rủi ro "Vendor Lock-in" (Phụ thuộc nhà cung cấp) khi một doanh nghiệp quyết định xây dựng toàn bộ hệ thống Big Data trên các dịch vụ độc quyền (proprietary) của một nhà cung cấp Public Cloud duy nhất. Hãy đề xuất giải pháp thiết kế sử dụng các định dạng mở (open formats) để giảm thiểu rủi ro này.

17. *(An/Ev)* Phân tích mô hình hoạt động của xe tự hành hoặc hệ thống camera giao thông thông minh đô thị tại Việt Nam: Phần xử lý nào bắt buộc phải chạy ở Edge (biên) và phần xử lý nào nên đưa về Cloud trung tâm? Hãy lập luận dựa trên yếu tố thời gian phản hồi quyết định (độ trễ cứu mạng).

18. *(An/Ev)* Trong Data Lake truyền thống, hiện tượng "Schema Drift" hoặc dữ liệu rác không kiểm soát dễ dàng làm hỏng các đường ống dẫn dữ liệu (data pipelines). Data Lakehouse giải quyết triệt để vấn đề này bằng tính năng "Schema Enforcement" như thế nào?

19. *(An/Ev)* Một ngân hàng muốn thực hiện đối soát giao dịch thẻ tín dụng định kỳ vào cuối mỗi ngày. Dữ liệu giao dịch có cấu trúc chặt chẽ và lưu trong các hệ thống OLTP. Ngân hàng này có thực sự cần thiết phải xây dựng Data Lakehouse không, hay một Data Warehouse truyền thống là đủ đáp ứng? Giải thích lý do.

20. *(An/Ev)* Lập luận phản biện: Có ý kiến cho rằng "Với sự phát triển của Public Cloud và các giải pháp Big Data dạng dịch vụ ăn liền (SaaS), doanh nghiệp chỉ cần tập trung vào phân tích kinh doanh, còn kiến thức về kiến trúc dữ liệu và tối ưu hóa hạ tầng không còn quan trọng." Bạn đồng ý hay phản đối nhận định này? Hãy đưa ra lập luận bảo vệ quan điểm của bạn.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và code của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 02 môn Big Data với chủ đề "Các xu hướng công nghệ Big Data hiện đại".
Hình thức kiểm tra trên lớp sẽ là So sánh trade-off công nghệ và phản biện kiến trúc.

[Dán phần trả lời các câu hỏi và code chạy thực tế của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Sự chính xác trong việc phân tích các khái niệm Cloud, Edge và cấu trúc Data Lakehouse.
2. Code so sánh hiệu năng giữa CSV và Parquet chạy đúng cấu trúc và đạt kết quả mong muốn.
3. Khả năng lập luận phản biện và giải quyết các case study thiết kế hệ thống gắn liền với bối cảnh kinh doanh thực tế tại Việt Nam.

Cuối cùng, hãy đóng vai Giảng viên để đặt cho tôi 2 câu hỏi tình huống hóc búa để thử thách khả năng chọn lựa kiến trúc dữ liệu của tôi.
```
