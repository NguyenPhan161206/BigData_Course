# BÀI TẬP BUỔI 04
## Chủ đề: Kiến trúc lưu trữ phân tán Hadoop HDFS

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vấn đáp nhanh về cơ chế chịu lỗi + Demo chạy các lệnh HDFS CLI cơ bản trên Terminal.
> Bài tập này được thiết kế để luyện tập đúng trọng tâm kiểm tra.

### Mục tiêu học thuật
- [CLO1 (Nhớ)]: Nêu được các thành phần chính và cơ chế chịu lỗi của HDFS.
- [CLO3 (Vận dụng)]: Sử dụng được các câu lệnh CLI của HDFS để quản lý tệp tin, kiểm tra metadata và cấu hình Replication Factor.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Vietnam Stock Exchange (Sample) | Tải từ: https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv (Sử dụng tạm file dữ liệu mẫu này đại diện cho file log/giao dịch để đẩy lên HDFS) | Đưa vào HDFS, phân chia block và kiểm tra cơ chế lưu trữ phân tán |

### Thiết lập môi trường qua Docker
Chúng ta sử dụng một cụm Hadoop đơn giản gồm 1 NameNode và 2 DataNode chạy trên Docker. Hãy tạo file `docker-compose.yml` trong thư mục làm việc của bạn:

```yaml
version: '3'

services:
  namenode:
    image: bde2020/hadoop-namenode:2.0.0-hadoop3.2.1-java8
    container_name: namenode
    restart: always
    ports:
      - "9870:9870"
      - "9000:9000"
    environment:
      - CLUSTER_NAME=test
    env_file:
      - ./hadoop.env
    volumes:
      - ./data/namenode:/hadoop/dfs/name

  datanode1:
    image: bde2020/hadoop-datanode:2.0.0-hadoop3.2.1-java8
    container_name: datanode1
    restart: always
    environment:
      - SERVICE_PRECONDITION="namenode:9000"
    env_file:
      - ./hadoop.env
    volumes:
      - ./data/datanode1:/hadoop/dfs/data

  datanode2:
    image: bde2020/hadoop-datanode:2.0.0-hadoop3.2.1-java8
    container_name: datanode2
    restart: always
    environment:
      - SERVICE_PRECONDITION="namenode:9000"
    env_file:
      - ./hadoop.env
    volumes:
      - ./data/datanode2:/hadoop/dfs/data
```

Để cấu hình Hadoop, hãy tạo thêm file `hadoop.env` cùng cấp với file `docker-compose.yml`:
```text
CORE_CONF_fs_defaultFS=hdfs://namenode:9000
hdfs-site.xml_dfs_replication=2
hdfs-site.xml_dfs_blocksize=1048576
```
*(Lưu ý: Chúng ta cố tình cấu hình block size rất nhỏ = 1MB (1048576 bytes) để dễ quan sát việc chia block của các file dữ liệu nhỏ).*

---

## PHẦN 1: KHÁI NIỆM & CHUẨN BỊ (Remember / Understand)

1. *(R/U)* Tại sao NameNode lại lưu giữ toàn bộ Metadata (thông tin thư mục, tên file, danh sách block và vị trí của chúng) trên bộ nhớ RAM thay vì ghi xuống ổ cứng? Lợi ích và rủi ro của việc này là gì?
2. *(R/U)* HDFS sử dụng cơ chế Write Once, Read Many (WORM). Hãy giải thích tại sao cơ chế này lại giúp đơn giản hóa việc quản lý nhất quán dữ liệu phân tán.
3. *(R/U)* secondary NameNode có nhiệm vụ gì? Tại sao nó không thể thay thế NameNode chính ngay lập tức khi NameNode chính bị lỗi?
4. *(R/U)* Khi một DataNode bị lỗi vật lý (ví dụ: hỏng ổ cứng hoặc mất điện), làm thế nào NameNode phát hiện ra và NameNode sẽ làm gì với các block dữ liệu nằm trên DataNode đó để khôi phục trạng thái an toàn?

---

## PHẦN 2: THỰC HÀNH CÂU LỆNH CLI HDFS (Apply)

Hãy khởi động Docker stack Hadoop bằng lệnh:
```bash
docker compose up -d
```
Sau đó thực hiện các câu hỏi thực hành sau:

5. *(Ap)* Viết lệnh shell để kiểm tra xem container `namenode` đã khởi động thành công và đang lắng nghe cổng 9870 hay chưa.
6. *(Ap)* Viết lệnh HDFS CLI để liệt kê (list) tất cả các tệp tin và thư mục đang có tại thư mục gốc (`/`) của HDFS.
7. *(Ap)* Viết lệnh để tạo một thư mục mới có đường dẫn `/user/bigdata/data` trên HDFS.
8. *(Ap)* Tải file `sample.csv` (dung lượng ~60KB) về máy vật lý của bạn. Viết lệnh HDFS CLI để tải (upload) file này từ máy vật lý (thông qua container namenode) lên thư mục `/user/bigdata/data` vừa tạo trên HDFS.
9. *(Ap)* Viết lệnh HDFS CLI để hiển thị nội dung của file `sample.csv` vừa tải lên HDFS trực tiếp trên Terminal mà không cần tải file về máy.
10. *(Ap)* Viết lệnh HDFS CLI để xem thông tin chi tiết về dung lượng và hệ số nhân bản của file `sample.csv` trên HDFS. Ghi lại kết quả hiển thị (đặc biệt là cột chỉ số nhân bản).
11. *(Ap)* Viết lệnh HDFS CLI để thay đổi hệ số nhân bản (Replication Factor) của file `sample.csv` từ mặc định thành 1. Ghi lại câu lệnh.
12. *(Ap)* Viết lệnh HDFS CLI để tải (download) file `sample.csv` từ HDFS về thư mục `/tmp` bên trong container `namenode` và đặt tên mới là `downloaded_sample.csv`.
13. *(Ap)* Viết lệnh HDFS CLI để xem dung lượng đĩa đã sử dụng và còn trống của toàn bộ cụm HDFS (lệnh báo cáo trạng thái hệ thống).
14. *(Ap)* Viết lệnh HDFS CLI để xóa file `sample.csv` khỏi HDFS. Làm thế nào để kiểm tra xem file đã thực sự bị xóa hay chưa?

---

## PHẦN 3: PHÂN TÍCH VÀ PHỤC HỒI SỰ CỐ (Analyze / Evaluate)

15. *(An/Ev)* Giả sử bạn tải một file dữ liệu lớn có dung lượng 3.5MB lên cụm HDFS đã cấu hình block size là 1MB ở trên. Hãy phân tích:
    - File này sẽ được chia thành bao nhiêu block trên HDFS?
    - Nếu hệ số nhân bản (Replication Factor) là 2, tổng dung lượng lưu trữ thực tế chiếm dụng trên toàn bộ các DataNode là bao nhiêu?
16. *(An/Ev)* Chạy lệnh sau để kiểm tra thông tin chi tiết các block của file dữ liệu vừa tải lên HDFS (thay thế đường dẫn file tương ứng của bạn):
    ```bash
    docker exec -it namenode hdfs fsck /user/bigdata/data/sample.csv -files -blocks -locations
    ```
    Hãy đọc kết quả và phân tích: Block đó có mã ID là gì? Nó đang được lưu trữ thực tế tại các DataNode nào (datanode1 hay datanode2)?
17. *(An/Ev)* Mô phỏng sự cố DataNode bị chết: Hãy chạy lệnh `docker stop datanode1` để tắt một DataNode đi. Sau đó ngay lập tức chạy lại lệnh kiểm tra tệp tin `hdfs fsck` ở Câu 16.
    - Trạng thái của file hiển thị là gì? (Có bị lỗi Under-replicated blocks không?)
    - Bạn có còn đọc được nội dung của file từ client hay không? Giải thích tại sao.
18. *(An/Ev)* Sau khi tắt `datanode1` khoảng 10 phút (hoặc giảm thời gian timeout cấu hình), hãy quan sát log của `namenode`. NameNode sẽ làm gì để đưa hệ số nhân bản của file quay trở lại bằng 2 khi chỉ còn `datanode2` hoạt động? Nếu lúc này bạn khởi động lại `datanode1` (`docker start datanode1`), hiện tượng gì sẽ xảy ra với các block bị dư thừa (Over-replicated blocks)?
19. *(An/Ev)* Hãy phân tích sự khác nhau giữa lệnh `hdfs dfs -rm` và `hdfs dfs -rm -skipTrash`. Trong môi trường sản xuất của doanh nghiệp, tại sao tuyệt đối không nên dùng tham số `-skipTrash` cho các tác vụ dọn dẹp dữ liệu tự động hàng ngày?
20. *(An/Ev)* Giả sử NameNode bị mất điện đột ngột và file log ghi giao dịch (`edits log`) chưa kịp đồng bộ với file ảnh hệ thống (`fsimage`). Cơ chế ghi log giao dịch liên tục (Write-Ahead Log) của HDFS bảo vệ tính nhất quán dữ liệu như thế nào khi hệ thống khởi động lại? secondary NameNode đóng vai trò gì trong việc rút ngắn thời gian khởi động lại này?

---

### Hướng dẫn tự chấm điểm (dùng AI)

Hãy copy toàn bộ câu trả lời bài tập của bạn và gửi cho AI với prompt sau để được đánh giá nhanh:

```text
Tôi vừa hoàn thành bài tập thực hành Buổi 04 môn Big Data với chủ đề "Kiến trúc lưu trữ phân tán Hadoop HDFS".
Hình thức kiểm tra trên lớp sẽ là vấn đáp nhanh về cơ chế chịu lỗi và demo chạy lệnh CLI.

Dưới đây là bài làm của tôi:
[DÁN BÀI LÀM CỦA BẠN VÀO ĐÂY]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Tính chính xác của các cú pháp lệnh HDFS CLI ở Phần 2.
2. Khả năng phân tích tính toán số lượng block và dung lượng thực tế ở Phần 3.
3. Sự hiểu biết sâu sắc về cơ chế khôi phục lỗi (Heartbeat, Over/Under replication, edits log/fsimage).

Cuối cùng, hãy đưa ra 1 câu hỏi phỏng vấn trực tiếp hóc búa liên quan đến việc NameNode bị hỏng ổ đĩa chứa fsimage và cách cứu dữ liệu mà giảng viên có thể dùng để kiểm tra tôi.
```
