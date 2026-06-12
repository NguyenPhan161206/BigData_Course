# BÀI TẬP BUỔI 05
## Chủ đề: Quản lý tài nguyên YARN & Tính toán MapReduce

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vẽ sơ đồ dòng chạy của một job MapReduce trên YARN + Giải thích log execution.
> Bài tập này được thiết kế để luyện tập đúng trọng tâm kiểm tra.

### Mục tiêu học thuật
- [CLO1 (Nhớ)]: Chỉ ra được chức năng của các thành phần quản lý tài nguyên YARN (ResourceManager, NodeManager, ApplicationMaster, Container).
- [CLO3 (Vận dụng)]: Đọc và phân tích được log thực thi, theo dõi tiến độ chạy job và chẩn đoán lỗi cơ bản của job MapReduce trên YARN.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Shakespeare Text (Sample) | Tải từ: https://raw.githubusercontent.com/brunoklein99/deep-learning-playground/master/shakespeare.txt | Làm tệp tin đầu vào để chạy job MapReduce đếm từ (Word Count) |

### Thiết lập môi trường qua Docker
Chúng ta tiếp tục sử dụng cụm Hadoop đã dựng ở Buổi 04. Hãy đảm bảo các container `namenode`, `datanode1`, `datanode2` vẫn đang hoạt động ổn định.

---

## PHẦN 1: TƯ DUY LẬP TRÌNH HÀM VÀ KHÁI NIỆM (Remember / Understand)

1. *(R/U)* Lập trình hàm (Functional Programming) là gì? Giải thích ngắn gọn cách hoạt động của hai hàm `map()` và `filter()` trong Python.
2. *(R/U)* Trong YARN, sự khác biệt về vai trò giữa ResourceManager và NodeManager là gì? NodeManager báo cáo thông tin gì định kỳ cho ResourceManager?
3. *(R/U)* Container trong YARN là gì? Nó có gì khác so với một Docker Container thô mà bạn đang chạy trên máy tính?
4. *(R/U)* Hãy giải thích nhiệm vụ của ApplicationMaster. Tại sao mỗi job chạy trên cụm Hadoop lại có một ApplicationMaster riêng biệt?

---

## PHẦN 2: THỰC HÀNH CHẠY JOB MAPREDUCE TRÊN YARN (Apply)

Hãy khởi động cụm Hadoop (nếu chưa chạy) và chuẩn bị dữ liệu bằng cách tải tệp tin `shakespeare.txt` về máy vật lý của bạn. Sau đó thực hiện các câu hỏi thực hành sau:

5. *(Ap)* Viết câu lệnh HDFS CLI để tạo thư mục `/user/bigdata/input` trên HDFS.
6. *(Ap)* Viết lệnh để tải tệp `shakespeare.txt` từ máy vật lý của bạn lên thư mục `/user/bigdata/input` trên HDFS.
7. *(Ap)* Để chạy job MapReduce đếm từ mẫu (Word Count) đi kèm trong thư viện Hadoop, chúng ta sử dụng tệp jar có sẵn. Viết lệnh chạy job MapReduce Word Count này trên container `namenode` với dữ liệu đầu vào là `/user/bigdata/input` và đầu ra lưu vào `/user/bigdata/output_wordcount`.
8. *(Ap)* Chạy lệnh kiểm tra danh sách ứng dụng đang chạy hoặc đã hoàn thành trên YARN CLI. Ghi lại câu lệnh và mã ID của ứng dụng (Application ID) vừa chạy.
9. *(Ap)* Viết lệnh để kiểm tra trạng thái chi tiết (status) của Application ID ở câu trên thông qua dòng lệnh YARN CLI.
10. *(Ap)* Viết lệnh HDFS CLI để kiểm tra danh sách các file kết quả đầu ra trong thư mục `/user/bigdata/output_wordcount`. File kết quả thực sự chứa dữ liệu có tên mặc định là gì?
11. *(Ap)* Viết lệnh HDFS CLI để đọc 20 dòng đầu tiên của file kết quả đếm từ để xem các từ xuất hiện nhiều nhất.
12. *(Ap)* Viết lệnh YARN CLI để tải (kill) một ứng dụng đang chạy trên cụm nếu phát hiện nó bị treo hoặc tốn quá nhiều thời gian.
13. *(Ap)* Viết lệnh để cấu hình tăng giới hạn bộ nhớ RAM cấp phát tối đa cho một container trong file cấu hình `yarn-site.xml` (nêu tên tham số cấu hình tương ứng).
14. *(Ap)* Đoạn code Python dưới đây mô phỏng hàm Map trong bài toán Word Count. Hãy điền từ khóa vào chỗ trống (`# TODO`) để hoàn thiện việc tách từ và trả về cặp key-value dạng tuple `(word, 1)`:

```python
def mock_map(line):
    words = line.strip().split()
    results = []
    for word in words:
        # Làm sạch từ (bỏ dấu câu, chuyển chữ thường)
        cleaned_word = word.strip(".,!?\"'()[]:;").lower()
        if cleaned_word:
            # TODO: Thêm cặp (key, value) vào danh sách results
            results.append((___, ___))
    return results

# Kiểm tra hàm
print(mock_map("Dữ liệu lớn dữ liệu"))
# Kết quả kỳ vọng: [('dữ', 1), ('liệu', 1), ('lớn', 1), ('dữ', 1), ('liệu', 1)]
```

---

## PHẦN 3: PHÂN TÍCH LOG VÀ SỰ CỐ HIỆU NĂNG (Analyze / Evaluate)

15. *(An/Ev)* Hãy đọc và giải thích ý nghĩa của đoạn log thực thi sau đây của một job MapReduce:
    ```text
    2026-06-07 16:02:11 INFO mapreduce.Job: Running job: job_1717750800000_0001
    2026-06-07 16:02:22 INFO mapreduce.Job: Job job_1717750800000_0001 running in uber mode : false
    2026-06-07 16:02:25 INFO mapreduce.Job:  map 0% reduce 0%
    2026-06-07 16:02:35 INFO mapreduce.Job:  map 50% reduce 0%
    2026-06-07 16:02:45 INFO mapreduce.Job:  map 100% reduce 0%
    2026-06-07 16:02:50 INFO mapreduce.Job:  map 100% reduce 33%
    2026-06-07 16:02:55 INFO mapreduce.Job:  map 100% reduce 100%
    2026-06-07 16:02:58 INFO mapreduce.Job: Job job_1717750800000_0001 completed successfully
    ```
    Tại sao tiến trình Reduce chỉ bắt đầu chạy (từ 0% lên 33%) khi tiến trình Map đã hoàn thành 100%? Giải thích sự phụ thuộc logic này.
16. *(An/Ev)* Đọc đoạn log lỗi sau từ ResourceManager:
    ```text
    2026-06-07 16:10:45 WARN org.apache.hadoop.yarn.server.resourcemanager.scheduler.fair.FairScheduler: 
    Queue root.default is out of resources. Requested resource <memory:2048, vCores:1> but active resources are <memory:16384, vCores:8> out of max resources <memory:16384, vCores:8>.
    ```
    Hãy phân tích: Lỗi này báo hiệu điều gì xảy ra với hàng đợi (Queue) mặc định của YARN? Nếu có một job mới gửi lên, YARN sẽ xử lý thế nào đối với job đó trong tình trạng này?
17. *(An/Ev)* Giả sử một DataNode bị chết giữa chừng khi đang chạy dở một task Map của job. YARN ApplicationMaster sẽ làm thế nào để phát hiện ra sự cố này? YARN có bắt đầu chạy lại toàn bộ job từ đầu hay không, hay nó sẽ xử lý thế nào để đảm bảo tính chịu lỗi (Fault Tolerance)?
18. *(An/Ev)* Phân tích ý nghĩa của tham số "Speculative Execution" (Thực thi đầu cơ) trong YARN. Tại sao trong một số trường hợp, YARN lại chủ động chạy 2 bản sao của cùng một task Map trên 2 máy chủ khác nhau và lấy kết quả của máy chạy nhanh hơn? Việc này mang lại trade-off gì về tài nguyên mạng và CPU của toàn cụm?
19. *(An/Ev)* Hãy phân tích sự khác biệt về mặt kiến trúc và cơ chế phân phối dữ liệu giữa Spark Executor và YARN Container. Tại sao Spark lại chạy nhanh hơn nhờ giữ các Executor hoạt động liên tục (Daemon processes) thay vì cơ chế khởi tạo và hủy bỏ Container liên tục của MapReduce sau mỗi task?
20. *(An/Ev)* Bạn được giao nhiệm vụ viết một job MapReduce để phân tích dữ liệu log hành vi người dùng (quy mô 10TB) trên ứng dụng MoMo nhằm tìm ra 10 tài khoản có số lượng giao dịch chuyển tiền nhiều nhất. Hãy phác thảo sơ đồ quy trình xử lý dữ liệu: Hàm Map sẽ làm nhiệm vụ gì? Giai đoạn Shuffle & Sort sẽ gom các bản ghi theo key nào? Hàm Reduce sẽ thực hiện phép tính gì? Vẽ sơ đồ minh họa quy trình.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Hãy copy toàn bộ câu trả lời bài tập của bạn và gửi cho AI với prompt sau để được đánh giá nhanh:

```text
Tôi vừa hoàn thành bài tập thực hành Buổi 05 môn Big Data với chủ đề "Quản lý tài nguyên YARN & Tính toán MapReduce".
Hình thức kiểm tra trên lớp sẽ là vẽ sơ đồ dòng chạy MapReduce và giải thích log execution.

Dưới đây là bài làm của tôi:
[DÁN BÀI LÀM CỦA BẠN VÀO ĐÂY]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Tính chính xác của các cú pháp lệnh YARN CLI ở Phần 2.
2. Sự logic và chính xác của hàm Map giả định viết bằng Python.
3. Độ sâu sắc trong việc giải thích log và phân tích các cơ chế chịu lỗi, lập lịch của YARN ở Phần 3.

Cuối cùng, hãy đưa ra 1 câu hỏi phỏng vấn trực tiếp hóc búa liên quan đến lỗi "GC overhead limit exceeded" hoặc "YARN Memory Allocation Overhead" mà giảng viên có thể dùng để kiểm tra tôi khi lên lớp.
```
