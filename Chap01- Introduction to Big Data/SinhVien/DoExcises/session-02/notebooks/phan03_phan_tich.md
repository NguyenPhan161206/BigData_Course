# PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN (Q9–Q20)

---

## Câu 9: Nguyên lý Columnar Storage vs Row-oriented Storage

**Kết quả thực nghiệm:**
- Parquet nhỏ hơn CSV nhiều lần về dung lượng.
- Parquet đọc nhanh hơn CSV đáng kể.

**Giải thích nguyên lý:**

| Đặc điểm | CSV (Row-oriented) | Parquet (Columnar) |
|---|---|---|
| **Cách lưu trữ** | Dữ liệu được lưu theo từng hàng: các trường của cùng một bản ghi nằm liền nhau trên đĩa | Dữ liệu được lưu theo từng cột: giá trị của cùng một cột nằm liền nhau trên đĩa |
| **Nén dữ liệu** | Khó nén — vì mỗi cột có kiểu dữ liệu khác nhau, các giá trị liền kề không đồng nhất | Nén hiệu quả — các giá trị cùng kiểu, thường có tính tương đồng cao (cùng miền giá trị) → áp dụng dictionary encoding, run-length encoding |
| **Đọc dữ liệu** | Phải đọc toàn bộ hàng kể cả khi chỉ cần vài cột — gây lãng phí I/O | Chỉ đọc các cột cần thiết (column projection) — giảm I/O đĩa đáng kể |

**Cụ thể:** Nếu bảng có 10 cột nhưng truy vấn chỉ cần 2 cột, CSV phải đọc toàn bộ 10 cột, Parquet chỉ đọc 2 cột → tiết kiệm ~80% I/O.

---

## Câu 10: Phân tích thiết kế — WinMart 30,000 camera

| Tiêu chí | Phương án A (Thuần Cloud) | Phương án B (Edge-to-AI) |
|---|---|---|
| **Băng thông (Bandwidth)** | **Cực kỳ cao** — 30,000 camera × 4K × 24/7 = hàng trăm TB/ngày dữ liệu video thô, gây nghẽn mạng | **Cực kỳ thấp** — chỉ gửi metadata (~vài KB/camera/phút) như "số người: 25, thời gian: 14:30" |
| **Độ trễ (Latency)** | **Cao** — gửi video > Cloud > xử lý AI > gửi kết quả về (~200ms–1s), không đáp ứng real-time | **Thấp** — xử lý AI ngay tại Edge (ms), chỉ gửi kết quả lên Cloud |
| **Chi phí hạ tầng** | **Rất tốn kém** — băng thông mạng (thuê line tốc độ cao), lưu trữ Cloud (PB video), compute (GPU hours cho video analytics) | **Tiết kiệm** — Edge device giá rẻ, băng thông tối thiểu, lưu trữ chỉ text |
| **Bảo mật & Quyền riêng tư** | **Rủi ro cao** — video khuôn mặt khách hàng gửi qua Internet, lưu trên Cloud, dễ bị lộ thông tin | **An toàn hơn** — video xử lý tại chỗ, chỉ số liệu thống kê ẩn danh được gửi lên Cloud |

**Kết luận:** Phương án B (Edge-to-AI) vượt trội về cả 4 tiêu chí. Đây là lý do Edge Computing bùng nổ trong các hệ thống IoT quy mô lớn.

---

## Câu 11: Tại sao ACID cần thiết trong Data Lakehouse?

**Vấn đề khi Data Lake không hỗ trợ ACID:**

Giả sử hai tiến trình chạy đồng thời:
- **Tiến trình A (ETL):** Ghi đè (overwrite) một partition dữ liệu với dữ liệu mới.
- **Tiến trình B (Analytics):** Đọc dữ liệu từ cùng partition đó.

**Kịch bản lỗi trong Data Lake truyền thống:**
1. Tiến trình A bắt đầu ghi — xóa partition cũ.
2. Tiến trình B đọc — thấy partition trống hoặc bị ghi dở dang → **dirty read** (dữ liệu sai lệch).
3. Nếu tiến trình A bị crash giữa chừng (ví dụ mất điện), partition ở trạng thái "rác" — một phần dữ liệu cũ bị xóa, dữ liệu mới chưa ghi xong → **partial write.**

**Trong Data Lakehouse (có ACID):**
- Transaction log ghi nhận trạng thái trước/sau mỗi lần ghi.
- Tiến trình B chỉ thấy snapshot nhất quán trước khi tiến trình A bắt đầu (isolation).
- Nếu A crash, transaction log không commit → rollback về trạng thái cũ (atomicity).
- Dữ liệu không bao giờ ở trạng thái "rác" (consistency).

---

## Câu 12: Tư vấn Hybrid Cloud cho tập đoàn viễn thông

**Bối cảnh:** Dữ liệu lịch sử cuộc gọi hàng trăm PB, lo ngại bảo mật thông tin quốc gia khi lưu trên Public Cloud nước ngoài.

**Đề xuất mô hình Hybrid Cloud:**

| Layer | Hạ tầng | Lý do |
|---|---|---|
| **Dữ liệu nhạy cảm** (CDR cuộc gọi, thông tin thuê bao, vị trí) | **On-premise / Private Cloud tại Việt Nam** | Tuân thủ luật An ninh mạng và Nghị định về data residency — dữ liệu không được phép ra khỏi biên giới |
| **Dữ liệu đã phi định danh (anonymized)** + kết quả phân tích | **Private Cloud** (có thể dùng HDFS hoặc MinIO on-prem) | Vẫn cần bảo mật nhưng không yêu cầu khắt khe bằng raw CDR |
| **Compute cho AI/ML, batch processing đỉnh cao** | **Public Cloud (elastic burst)** | Khi cần mở rộng quy mô tính toán đột xuất (training model, cuối tháng/quý), dùng Public Cloud với dữ liệu đã mã hóa |
| **Kết nối** | **Private link / VPN / Direct Connect** | Đường truyền riêng, mã hóa end-to-end giữa on-prem và Cloud |

**Lợi ích:**
- Dữ liệu nhạy cảm không bao giờ rời khỏi datacenter Việt Nam.
- Vẫn tận dụng được sức mạnh compute của Public Cloud khi cần mở rộng.
- Chi phí tối ưu vì on-prem xử lý workload ổn định, Cloud xử lý peak.

---

## Câu 13: Time Travel trong Data Lakehouse

**Cơ chế:** Dựa trên **transaction log** (Delta Log / Avro schema registry):
- Mỗi lần ghi dữ liệu (INSERT, UPDATE, DELETE) được ghi vào transaction log dưới dạng "commit" với timestamp và version number.
- Dữ liệu gốc không bị xóa — mỗi version là một snapshot riêng biệt (copy-on-write hoặc merge-on-read).
- Khi truy vấn "Time Travel", hệ thống đọc snapshot tương ứng với version/timestamp được chỉ định.

**Lợi ích cho đối soát dữ liệu tài chính:**
- Phát hiện báo cáo tuần trước sai lệch → có thể **quay ngược thời gian** (time-travel) xem dữ liệu gốc tại thời điểm báo cáo được tạo.
- So sánh dữ liệu hiện tại với dữ liệu quá khứ để xác định nguyên nhân sai lệch (do ETL lỗi, do nguồn dữ liệu thay đổi, hay do người dùng chỉnh sửa).
- Đáp ứng yêu cầu kiểm toán (audit trail) — mọi thay đổi đều được ghi lại không thể xóa.

---

## Câu 14: Public Cloud giúp CGV MVP nhanh với chi phí thấp

| Yếu tố | Public Cloud (Serverless, Managed DB) | On-premise |
|---|---|---|
| **Chi phí đầu tư ban đầu** | $0 — không cần mua server, không cần thuê datacenter | Rất cao — mua server, switch, UPS, làm mát, thuê chỗ đặt |
| **Thời gian triển khai** | Phút-giờ — deploy serverless function, managed database, API gateway | Tuần-tháng — chờ mua sắm, lắp đặt, cấu hình |
| **Khả năng mở rộng** | Auto-scale — không cần dự đoán trước capacity | Fixed — phải dự đoán trước, thừa thì lãng phí, thiếu thì mất cơ hội |
| **Chi phí thử nghiệm (MVP)** | Chỉ trả cho lượng compute thực tế dùng (vài trăm USD/tháng) | Phải đầu tư full capacity ngay từ đầu (hàng chục ngàn USD) |
| **Rủi ro thất bại** | Thấp — tắt dịch vụ khi không dùng nữa, không mất vốn đầu tư | Cao — thiết bị đã mua không dùng được cho mục đích khác |

**Kết luận:** Public Cloud cho phép CGV thử nghiệm ý tưởng với **chi phí thất bại cực thấp** (fail fast, fail cheap), điều mà On-premise không thể cạnh tranh.

---

## Câu 15: Vai trò của Metadata Layer trong Data Lakehouse

**Metadata Layer** (lớp siêu dữ liệu) trong Lakehouse là một transaction log tập trung (ví dụ: Delta Log của Delta Lake, Avro file của Apache Iceberg) ghi lại:

- Schema của mỗi bảng.
- Danh sách các file dữ liệu thuộc từng partition/version.
- Thống kê (statistics) của mỗi cột (min, max, null count, distinct count).
- Lịch sử thay đổi (transaction history).

**Tại sao Metadata Layer giúp Lakehouse giống RDBMS?**

1. **Query Optimization (Tối ưu hóa truy vấn):** Nhờ statistics lưu trong metadata, query engine có thể:
   - **Pruning (tỉa partition):** Chỉ đọc các file chứa dữ liệu trong khoảng điều kiện WHERE (ví dụ: WHERE year=2024 → chỉ đọc partition year=2024).
   - **Data skipping:** Bỏ qua các file mà statistics cho thấy không chứa dữ liệu phù hợp.
   - Tương tự index trong RDBMS nhưng ở cấp độ file.

2. **Schema Enforcement (Kiểm soát cấu trúc lúc ghi):** Khi ghi dữ liệu, metadata layer kiểm tra schema đầu vào có khớp với schema đã đăng ký không → từ chối nếu không khớp. Giống như CHECK CONSTRAINT trong SQL.

| Tính năng | Data Lake thường | Data Lakehouse (nhờ Metadata Layer) |
|---|---|---|
| Schema enforcement | Không | Có |
| Query optimization | Không (quét toàn bộ) | Có (partition pruning, data skipping) |
| ACID transactions | Không | Có |
| Time travel | Không | Có |

---

## Câu 16: Rủi ro Vendor Lock-in và giải pháp

**Vendor Lock-in (Phụ thuộc nhà cung cấp):** Khi doanh nghiệp xây dựng toàn bộ hệ thống trên dịch vụ độc quyền của một Cloud duy nhất (VD: AWS Glue + Athena + Redshift Spectrum + S3), việc chuyển đổi sang Cloud khác hoặc về on-prem gần như không thể do:

- Định dạng dữ liệu độc quyền (Redshift nén riêng).
- API và query engine đặc thù (Athena/Presto khác BigQuery khác Synapse).
- Lock-in về tooling, pipeline, permission model.
- Chi phí đào tạo lại nhân sự khi chuyển đổi.

**Giải pháp: Sử dụng Open Formats và Open Table Formats:**

| Lớp | Giải pháp mở (Open) | Thay vì vendor-proprietary |
|---|---|---|
| **Lưu trữ** | Parquet, ORC, Avro (open columnar formats) | Redshift nén riêng, Snowflake nén riêng |
| **Table format** | Delta Lake, Apache Iceberg, Apache Hudi (open source) | Không có |
| **Query engine** | Trino, SparkSQL, DuckDB (multi-engine) | Athena (AWS-only), BigQuery (GCP-only) |
| **Object storage** | S3-compatible (MinIO, Ceph) — có thể chạy on-prem hoặc multi-cloud | S3 (AWS-only) |

Khi tất cả đều dùng open formats, doanh nghiệp có thể chạy cùng dữ liệu trên nhiều engine/Cloud khác nhau → **zero lock-in.**

---

## Câu 17: Xe tự hành / Camera giao thông thông minh

**Phải xử lý tại Edge (bắt buộc độ trễ thấp — latency-critical):**

| Tác vụ | Thời gian phản hồi tối đa | Lý do |
|---|---|---|
| **Phát hiện chướng ngại vật** (xe, người đi bộ, ổ gà) | <10ms | Hệ thống phanh/kích hoạt túi khí không thể chờ Cloud response |
| **Nhận diện đèn giao thông, biển báo** | <50ms | Quyết định dừng/đi trong tích tắc |
| **Đếm phương tiện, phát hiện vượt đèn đỏ** | <100ms | Cần cảnh báo tức thì hoặc điều khiển đèn giao thông thích ứng |
| **Cảnh báo nguy hiểm (xe đi ngược chiều)** | <50ms | Nguy hiểm tính mạng |

**Nên đưa về Cloud (xử lý batch/lịch sử):**

| Tác vụ | Yêu cầu thời gian | Lý do |
|---|---|---|
| **Phân tích luồng giao thông tổng thể** | Giờ/ngày | Cần tổng hợp dữ liệu nhiều nút giao để tối ưu timing đèn |
| **Train mô hình AI (model training)** | Giờ/ngày | Cần GPU/TPU mạnh, nhiều dữ liệu — không thể chạy trên Edge |
| **Báo cáo thống kê vi phạm** | Ngày/tuần | Xử lý batch không cần real-time |
| **Lưu trữ lịch sử lâu dài** | Không giới hạn | Dùng cho điều tra, quy hoạch đô thị |

**Nguyên tắc:** Bất kỳ tác vụ nào yêu cầu phản hồi trong thời gian **<100ms** và liên quan đến an toàn tính mạng → phải chạy tại Edge.

---

## Câu 18: Schema Drift và Schema Enforcement trong Data Lakehouse

**Schema Drift (trôi dạt schema) trong Data Lake truyền thống:**
- Nguồn dữ liệu thay đổi schema mà không báo trước (VD: thêm cột "discount" vào file CSV, đổi kiểu dữ liệu từ string→int, xóa cột).
- Pipeline ETL đọc file → gặp schema không mong đợi → crash (hoặc tệ hơn: âm thầm sinh dữ liệu sai).
- Data Lake thường không có cơ chế chặn — "garbage in, garbage out".

**Data Lakehouse giải quyết bằng Schema Enforcement:**
1. **Schema validation khi ghi (write-time):** Mỗi lần ghi dữ liệu, Lakehouse kiểm tra schema của dữ liệu mới khớp với schema đã đăng ký trong metadata layer:
   - Nếu thừa cột → có thể cấu hình: từ chối (FAIL) hoặc tự động thêm cột (MERGE).
   - Nếu thiếu cột → gán NULL hoặc từ chối.
   - Nếu sai kiểu dữ liệu → tự động cast (nếu an toàn) hoặc báo lỗi.
2. **Schema evolution (tiến hóa schema) có kiểm soát:** Thay đổi schema được ghi lại trong transaction log dưới dạng một "schema version" mới. Dữ liệu cũ vẫn đọc được với schema cũ → **backward compatibility.**

| Khả năng | Data Lake | Data Lakehouse |
|---|---|---|
| Phát hiện schema thay đổi | Không | Có (tự động hoặc cấu hình) |
| Ngăn dữ liệu rác | Không | Có (FAIL nếu không khớp) |
| Tương thích ngược (backward compat) | Không | Có (schema evolution versioning) |

---

## Câu 19: Ngân hàng đối soát giao dịch — có cần Data Lakehouse?

**Kết luận:** Data Warehouse truyền thống có thể **đủ đáp ứng** cho bài toán hiện tại, nhưng Data Lakehouse mang lại **lợi thế chiến lược.**

**Luận điểm ủng hộ Data Warehouse (đủ dùng):**
- Dữ liệu giao dịch thẻ tín dụng đã có **cấu trúc chặt chẽ** (schema cố định: transaction_id, card_no, amount, timestamp, merchant_id, status) — Data Warehouse xử lý xuất sắc.
- **Khối lượng:** Hàng triệu giao dịch/ngày (~GB) — DW truyền thống (PostgreSQL, ClickHouse) xử lý tốt.
- **Truy vấn đối soát:** JOIN, GROUP BY, date range filter — đây là thế mạnh của DW (OLAP).

**Luận điểm ủng hộ Data Lakehouse (tầm nhìn dài hạn):**
1. **Dữ liệu đa dạng:** Ngân hàng không chỉ có giao dịch — còn có hình ảnh check掃 (scan séc), log chat CSKH, dữ liệu CRM phi cấu trúc. Lakehouse lưu được tất cả trên một nền tảng.
2. **Machine Learning:** Phát hiện gian lận (fraud detection) cần lưu trữ feature store + training data lịch sử — Data Lakehouse cung cấp single source of truth.
3. **Chi phí lưu trữ lịch sử:** Ngân hàng phải giữ dữ liệu giao dịch 5-10 năm theo luật. Object storage của Lakehouse rẻ hơn nhiều so với DW truyền thống.

> **Khuyến nghị:** Ngân hàng có thể bắt đầu với DW cho đối soát hằng ngày, nhưng nên đầu tư Lakehouse song song cho các use case dữ liệu đa dạng và ML.

---

## Câu 20: Phản biện — "Kiến thức kiến trúc dữ liệu không còn quan trọng?"

**Phản đối nhận định.** Dưới đây là các lập luận:

**1. Tối ưu chi phí:**
- Serverless/Managed services tiện lợi nhưng rất dễ tốn kém nếu không hiểu kiến trúc (VD: scan toàn bộ bảng Petabyte thay vì partition pruning → hóa đơn $10,000 thay vì $10).
- Chi phí Cloud là chi phí vận hành lớn thứ hai sau nhân sự ở nhiều doanh nghiệp — kiến trúc sư dữ liệu giỏi có thể tiết kiệm 30-50% chi phí Cloud.

**2. Performance:**
- "Xào nấu sẵn" (managed) không đồng nghĩa với tối ưu. Data modeling, partitioning, indexing, caching vẫn là kỹ năng cốt lõi. Một truy vấn SQL viết kém trên billion-row table vẫn chạy hàng giờ trên BigQuery.

**3. Lock-in và di chuyển:**
- SaaS "ăn liền" dễ dùng nhưng khó rời. Khi doanh nghiệp muốn multi-cloud hoặc về on-prem vì lý do chi phí/pháp lý, nếu không có kiến thức kiến trúc, họ sẽ bị mắc kẹt vĩnh viễn.

**4. Debug và xử lý sự cố:**
- Managed service vẫn có lỗi (outage, data corruption, performance degradation). Không hiểu kiến trúc hạ tầng → không thể debug → doanh nghiệp mất dữ liệu hoặc downtime.

> **Kết luận:** SaaS/Serverless giúp giảm tải vận hành (undifferentiated heavy lifting), nhưng kiến thức kiến trúc dữ liệu và tối ưu hóa hạ tầng vẪN là kỹ năng quan trọng nhất của Data Engineer — nó quyết định **chi phí, hiệu năng, độ tin cậy và tính linh hoạt** của hệ thống.
