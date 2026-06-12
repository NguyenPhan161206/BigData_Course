# BÀI TẬP BUỔI 03
## Chủ đề: Quy trình xử lý & Hệ sinh thái Big Data

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Trắc nghiệm nhanh (Quiz) nhận diện khái niệm + Demo khởi động môi trường Docker.
> Bài tập này được thiết kế để luyện tập đúng trọng tâm kiểm tra.

### Mục tiêu học thuật
- [CLO2 (Hiểu)]: Phân biệt được các dạng xử lý dữ liệu lớn (Batch vs Stream) và các thành phần cốt lõi trong hệ sinh thái Hadoop/Spark.
- [CLO3 (Vận dụng)]: Sử dụng được công cụ Docker Compose để thiết lập và kiểm tra trạng thái hoạt động của cụm Hadoop/Spark stack cơ bản.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Vietnam Stock Exchange | Tải file mẫu nhỏ từ: https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv (dùng tạm dataset nhỏ để kiểm tra kết nối và mount dữ liệu vào container) | Đọc và ghi dữ liệu kiểm tra kết nối |

### Thiết lập môi trường
Trước khi bắt đầu, hãy đảm bảo bạn đã cài đặt:
1. Docker Desktop (dành cho Windows/macOS) hoặc Docker Engine (dành cho Linux).
2. Công cụ dòng lệnh Git.

### Cấu trúc thư mục làm việc
```
bigdata-labs/
├── docker-compose.yml    ← File cấu hình Docker Stack
├── data/                 ← Lưu trữ dữ liệu thô
│   └── raw/
│       └── sample.csv    ← Tải dataset mẫu về đây
└── output/               ← Kết quả đầu ra
    └── processed/
```

---

## PHẦN 1: KHÁI NIỆM NỀN TẢNG (Remember / Understand)

1. *(R/U)* Hãy giải thích sự khác biệt cốt lõi về mặt thời gian phản hồi (latency) và cách thu thập dữ liệu giữa Batch Processing và Stream Processing.
2. *(R/U)* Cho kịch bản sau: Một ngân hàng muốn phát hiện giao dịch rút tiền bất thường từ thẻ tín dụng của khách hàng để lập tức khóa thẻ. Kịch bản này nên áp dụng Batch hay Stream Processing? Tại sao?
3. *(R/U)* Giải thích vai trò của 3 thành phần chính trong Apache Hadoop: HDFS làm gì? YARN làm gì? MapReduce làm gì?
4. *(R/U)* Tại sao Apache Spark lại xử lý dữ liệu nhanh hơn gấp nhiều lần so với MapReduce truyền thống? Hãy giải thích khái niệm "In-memory computing" (tính toán trong bộ nhớ RAM).

---

## PHẦN 2: THỰC HÀNH CÔNG CỤ & DOCKER (Apply)

Để thiết lập cụm Hadoop/Spark phục vụ học tập, chúng ta sử dụng Docker thay vì cài đặt thủ công. Dưới đây là nội dung file `docker-compose.yml` mẫu để chạy Spark Standalone đơn giản:

```yaml
version: '3.8'

services:
  spark-master:
    image: bitnami/spark:3.5.0
    container_name: spark-master
    environment:
      - SPARK_MODE=master
      - SPARK_RPC_AUTHENTICATION_ENABLED=no
    ports:
      - "8080:8080"
      - "7077:7077"
    volumes:
      - ./data:/opt/bitnami/spark/data
      - ./output:/opt/bitnami/spark/output

  spark-worker:
    image: bitnami/spark:3.5.0
    container_name: spark-worker
    environment:
      - SPARK_MODE=worker
      - SPARK_MASTER_URL=spark://spark-master:7077
      - SPARK_WORKER_CORES=2
      - SPARK_WORKER_MEMORY=2G
      - SPARK_RPC_AUTHENTICATION_ENABLED=no
    volumes:
      - ./data:/opt/bitnami/spark/data
      - ./output:/opt/bitnami/spark/output
```

Hãy thực hiện các bước sau và trả lời các câu hỏi:

5. *(Ap)* Viết lệnh shell để tạo cấu trúc thư mục `data/raw` và `output/processed` bằng Terminal (Linux/macOS) hoặc Command Prompt (Windows).
6. *(Ap)* Viết lệnh shell để khởi động cụm Docker Spark ở chế độ chạy ngầm (detached mode) dựa trên file `docker-compose.yml` ở trên.
7. *(Ap)* Lệnh nào trong Docker được dùng để kiểm tra danh sách các container đang chạy và trạng thái sức khỏe của chúng? Hãy chạy lệnh và ghi lại kết quả.
8. *(Ap)* Sau khi khởi động thành công, hãy truy cập giao diện quản trị Web UI của Spark Master. Địa chỉ URL mặc định trên trình duyệt là gì? Chụp lại màn hình hoặc ghi lại số lượng "Alive Workers" hiển thị trên giao diện.
9. *(Ap)* Viết lệnh để truy cập vào shell terminal bên trong container `spark-master`.
10. *(Ap)* Viết lệnh để xem file logs của container `spark-master` nhằm kiểm tra xem có lỗi nào xảy ra trong quá trình khởi động hay không.
11. *(Ap)* Sử dụng công cụ `curl` để tải file dữ liệu mẫu từ URL: `https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv` và lưu vào thư mục `data/raw/sample.csv`. Viết câu lệnh bạn đã dùng.
12. *(Ap)* Viết lệnh shell để sao chép file `sample.csv` từ máy vật lý của bạn vào trực tiếp thư mục `/opt/bitnami/spark/data/` trong container `spark-master` (giả sử không dùng cơ chế mount volume).
13. *(Ap)* Lệnh nào dùng để dừng và xóa bỏ hoàn toàn các container, network được tạo bởi file `docker-compose.yml` trên?
14. *(Ap)* Đoạn code Python dưới đây được dùng để khởi tạo SparkSession trong container. Hãy điền từ khóa thích hợp vào chỗ trống (`# TODO`) để cấu hình kết nối tới Spark Master:

```python
from pyspark.sql import SparkSession

# TODO: Điền Spark Master URL thích hợp thay thế cho ___
spark = SparkSession.builder \
    .master("___") \
    .appName("TestSession") \
    .getOrCreate()

print("Spark Session Created Successfully!")
```

---

## PHẦN 3: PHÂN TÍCH VÀ PHẢN BIỆN (Analyze / Evaluate)

15. *(An/Ev)* Đọc đoạn log sau từ container Spark Worker:
    ```text
    2026-06-07 14:15:32 INFO Worker: Connecting to master spark://spark-master:7077...
    2026-06-07 14:15:42 WARN Worker: Failed to connect to master spark://spark-master:7077 (Attempt 1 of 10)
    ```
    Hãy phân tích nguyên nhân tại sao Worker không thể kết nối đến Master. Nêu ít nhất 2 lỗi cấu hình mạng hoặc container có thể dẫn tới log cảnh báo này.
16. *(An/Ev)* Nếu bạn thay đổi cấu hình `SPARK_WORKER_MEMORY=2G` thành `SPARK_WORKER_MEMORY=16G` trên một máy tính cá nhân chỉ có 8G RAM vật lý, điều gì sẽ xảy ra khi bạn chạy lệnh khởi động Docker? Giải thích cơ chế quản lý tài nguyên của Docker và hệ điều hành trong trường hợp này.
17. *(An/Ev)* Một doanh nghiệp bán lẻ trực tuyến tại Việt Nam chạy báo cáo tính toán doanh thu của từng mặt hàng theo tháng. Báo cáo này quét qua 500 triệu dòng dữ liệu giao dịch trong 3 năm qua. Theo bạn, tác vụ này thuộc loại xử lý Batch hay Stream? Tại sao sử dụng Spark cho tác vụ này lại kinh tế hơn việc dùng một RDBMS truyền thống?
18. *(An/Ev)* Phân tích trade-off khi quyết định dịch chuyển hệ thống Big Data từ On-Premises (tự dựng cụm máy chủ vật lý tại doanh nghiệp) lên Public Cloud (AWS/GCP/Azure). Dưới góc độ một startup công nghệ tài chính vừa thành lập, phương án nào tối ưu hơn và tại sao?
19. *(An/Ev)* Trong một Big Data Pipeline, tại sao giai đoạn Ingestion (Thu thập) thường phải sử dụng các công cụ đệm như Apache Kafka thay vì đẩy trực tiếp dữ liệu thô từ ứng dụng di động vào hệ thống lưu trữ HDFS? Điều gì sẽ xảy ra vào khung giờ cao điểm (như sự kiện Black Friday) nếu không có lớp đệm này?
20. *(An/Ev)* Bạn được giao thiết kế một đường ống dữ liệu (Big Data Pipeline) cho một hệ thống camera thông minh giám sát giao thông tại TP. Hồ Chí Minh nhằm phát hiện xe vượt đèn đỏ thời gian thực và tổng hợp lưu lượng xe theo giờ. Hãy lập luận và vẽ sơ đồ khối phân bổ: phần nào của hệ thống cần dùng Stream Processing, phần nào cần dùng Batch Processing.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Hãy copy toàn bộ câu trả lời bài tập của bạn và gửi cho AI với prompt sau để được đánh giá nhanh:

```text
Tôi vừa hoàn thành bài tập thực hành Buổi 03 môn Big Data với chủ đề "Quy trình xử lý & Hệ sinh thái Big Data".
Hình thức kiểm tra trên lớp sẽ là trắc nghiệm nhanh và demo chạy Docker.

Dưới đây là bài làm của tôi:
[DÁN BÀI LÀM CỦA BẠN VÀO ĐÂY]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Độ chính xác của các câu lệnh Docker và CLI.
2. Sự hiểu rõ bản chất sự khác biệt giữa Batch và Stream.
3. Lập luận phân tích các kịch bản lỗi và kiến trúc hệ thống ở Phần 3.

Cuối cùng, hãy đưa ra 1 câu hỏi phỏng vấn hóc búa liên quan đến cấu hình Docker và kết nối container mà giảng viên có thể hỏi tôi khi kiểm tra demo trên lớp.
```
