# PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG (Q1–Q6)

---

## Câu 1: Phân biệt dữ liệu cấu trúc, bán cấu trúc, phi cấu trúc — Ví dụ Shopee

| Loại dữ liệu | Đặc điểm | Ví dụ tại Shopee |
|---|---|---|
| **Cấu trúc (Structured)** | Dạng bảng, hàng và cột cố định, có schema rõ ràng, dễ truy vấn SQL | Bảng `orders` (order_id, user_id, product_id, price, quantity, created_at) trong cơ sở dữ liệu giao dịch |
| **Bán cấu trúc (Semi-structured)** | Có cấu trúc nhưng linh hoạt, schema tự mô tả (self-describing), không cố định số lượng trường | File JSON/XML chứa thông tin sản phẩm từ API đối tác (thuộc tính sản phẩm thay đổi theo danh mục) |
| **Phi cấu trúc (Unstructured)** | Không có cấu trúc xác định trước, lưu dạng nhị phân, cần xử lý đặc biệt để trích xuất thông tin | Hình ảnh sản phẩm, video review hàng, bình luận văn bản tự do của khách hàng |

---

## Câu 2: Velocity tạo thách thức với RDBMS như thế nào?

Thuộc tính **Velocity** (tốc độ) của Big Data tạo ra thách thức lớn cho RDBMS truyền thống vì:

- **Cơ chế ghi log (Write-ahead Logging - WAL):** Mỗi giao dịch đều phải ghi vào transaction log trước khi commit để đảm bảo ACID. Với luồng giao dịch tốc độ cao, WAL trở thành nút thắt cổ chai (bottleneck) do I/O đĩa liên tục.
- **Cập nhật chỉ mục (Index):** Mỗi lần INSERT/UPDATE, RDBMS phải cập nhật B-tree index tương ứng. Với hàng triệu giao dịch mỗi giây, chi phí duy trì index tăng theo cấp số nhân, gây suy giảm hiệu năng ghi.
- **Khoá bảng/hàng (Locking):** Cơ chế locking để đảm bảo tính nhất quán (consistency) khiến các giao dịch phải xếp hàng chờ đợi, không thể scale ngang (horizontal scaling).
- **ACID overhead:** Đảm bảo Atomicity, Consistency, Isolation, Durability cho từng giao dịch tạo ra chi phí tính toán lớn, không phù hợp với luồng dữ liệu đến liên tục tốc độ cao như log cảm biến hay giao dịch real-time.

---

## Câu 3: So sánh RDBMS (OLTP) và Data Warehouse (OLAP)

| Tiêu chí | RDBMS (OLTP) | Data Warehouse (OLAP) |
|---|---|---|
| **Mục đích chính** | Xử lý giao dịch hằng ngày (INSERT, UPDATE, DELETE) | Phân tích & báo cáo tổng hợp (SELECT, GROUP BY, aggregation) |
| **Đối tượng người dùng** | Nhân viên tác nghiệp (giao dịch viên, nhập đơn hàng, kho vận) | Nhà phân tích, quản lý, lãnh đạo ra quyết định |
| **Khối lượng dữ liệu** | GB → vài TB, dữ liệu hiện tại | TB → PB, dữ liệu lịch sử nhiều năm |
| **Cấu trúc** | Schema chuẩn hóa (3NF), nhiều bảng | Schema phi chuẩn hóa (Star/Snowflake), ít bảng hơn |
| **Tần suất truy vấn** | Cao (ngàn/giao dịch/giây), ngắn | Thấp hơn, nhưng truy vấn phức tạp, quét nhiều dữ liệu |
| **Ví dụ** | MySQL, PostgreSQL, SQL Server, Oracle | ClickHouse, Snowflake, Google BigQuery, Amazon Redshift |

---

## Câu 4: Schema-on-Write (DW) vs Schema-on-Read (Data Lake)

| Tiêu chí | Schema-on-Write (Data Warehouse) | Schema-on-Read (Data Lake) |
|---|---|---|
| **Cơ chế** | Dữ liệu phải được định dạng, làm sạch, mapping vào schema trước khi ghi vào hệ thống | Dữ liệu được lưu nguyên trạng thái thô (raw), schema được áp dụng khi đọc/ truy vấn sau này |
| **Tốc độ nạp dữ liệu ban đầu** | **Chậm hơn** — cần ETL (Extract-Transform-Load) tốn thời gian: kiểm tra kiểu dữ liệu, chuẩn hóa, loại bỏ trùng lặp, enforce constraint | **Nhanh hơn nhiều** — chỉ cần ELT (Extract-Load-Transform): copy dữ liệu thô vào kho lưu trữ, không cần xử lý trước |
| **Hệ quả** | Phù hợp cho dữ liệu có cấu trúc, cần chất lượng cao; không linh hoạt với dữ liệu mới | Phù hợp cho dữ liệu đa dạng (cấu trúc, bán cấu trúc, phi cấu trúc); cho phép khám phá sau |

---

## Câu 5: 3Vs của Big Data qua ví dụ MoMo

1. **Volume (Khối lượng):** MoMo có hơn 30 triệu người dùng, xử lý hàng triệu giao dịch mỗi ngày (nạp tiền, chuyển tiền, thanh toán hóa đơn, mua thẻ). Tổng dung lượng lưu trữ giao dịch lịch sử lên đến hàng chục TB.
2. **Velocity (Tốc độ):** Vào giờ cao điểm (Tết, Black Friday), MoMo phải xử lý hàng chục ngàn giao dịch/giây theo thời gian thực (real-time). Dữ liệu log giao dịch, log ứng dụng, cảnh báo bảo mật được sinh ra liên tục.
3. **Variety (Đa dạng):** Dữ liệu MoMo bao gồm:
   - **Cấu trúc:** bảng giao dịch, số dư tài khoản, lịch sử nạp/rút
   - **Bán cấu trúc:** log JSON từ mobile app và backend API
   - **Phi cấu trúc:** ảnh CMND/CCCD khi đăng ký (KYC), ghi âm tổng đài CSKH, bình luận khách hàng trên mạng xã hội

---

## Câu 6: Nhận định "Data Lake sẽ thay thế hoàn toàn Data Warehouse" — Đúng hay Sai?

**Sai.** Data Warehouse và Data Lake phục vụ **hai mục đích khác nhau** và bổ sung cho nhau, không phải thay thế:

| Khía cạnh | Data Warehouse | Data Lake |
|---|---|---|
| **Độ tin cậy của dữ liệu** | Cao (đã qua ETL, chuẩn hóa, có governance) | Thấp hơn (dữ liệu thô, có thể nhiễu, trùng lặp) |
| **Tốc độ truy vấn báo cáo** | Nhanh, ổn định (đã tối ưu cho OLAP) | Chậm hơn nếu không có catalog/metadata quản lý |
| **Phù hợp cho** | Báo cáo tài chính, KPI định kỳ, dashboard quản trị | Khám phá dữ liệu mới, machine learning, lưu trữ rẻ |
| **Người dùng điển hình** | Nhà phân tích kinh doanh, quản lý | Data scientist, kỹ sư dữ liệu |

**Kết luận:** Doanh nghiệp hiện đại cần **cả hai** — Data Lake lưu trữ rẻ, linh hoạt cho mọi loại dữ liệu; Data Warehouse cung cấp dữ liệu sạch, đáng tin cậy cho báo cáo và ra quyết định. Kiến trúc phổ biến hiện nay là **Lakehouse** (hợp nhất cả hai).
