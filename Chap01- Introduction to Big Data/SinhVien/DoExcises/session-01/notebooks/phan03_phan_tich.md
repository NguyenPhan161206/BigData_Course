# PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN (Q11–Q20)

---

## Câu 11: Nhận xét xu hướng GDP Việt Nam & tại sao không phải Big Data về Velocity?

**Nhận xét xu hướng:** GDP Việt Nam tăng trưởng liên tục và mạnh mẽ từ 1980 đến 2016, đặc biệt tăng tốc sau Đổi Mới (1986) và gia nhập WTO (2007). Giai đoạn 1980–1990 tăng trưởng chậm, sau 2000 tăng trưởng bùng nổ (từ ~30 tỷ USD lên hơn 200 tỷ USD năm 2016).

**Tại sao không phải Big Data về Velocity?**
- Dữ liệu được cập nhật **theo năm** (1 giá trị/năm/quốc gia), tức tần suất rất thấp.
- Velocity của Big Data đề cập đến dữ liệu được sinh ra với **tốc độ cực nhanh** (giây, mili giây) như giao dịch tài chính, log cảm biến, clickstream.
- Dữ liệu GDP là dữ liệu **truyền thống phục vụ OLAP** (phân tích lịch sử, báo cáo định kỳ), không hề tạo áp lực về tốc độ xử lý hay lưu trữ.

---

## Câu 12: Đề xuất kiến trúc cho Bách Hóa Xanh

**Đề xuất: Data Warehouse (kho dữ liệu).**

| Lý do | Giải thích |
|---|---|
| **Truy vấn phân tích định kỳ** | Báo cáo doanh thu tháng, hành vi tiêu dùng cần truy vấn tổng hợp (aggregation) trên dữ liệu lịch sử — đây là thế mạnh của OLAP/DW |
| **Dữ liệu có cấu trúc** | Hóa đơn giao dịch là dữ liệu dạng bảng (cấu trúc) với schema rõ ràng, phù hợp với Schema-on-Write của DW |
| **Hiệu năng truy vấn** | DW tối ưu hóa cho SELECT/aggregation nhanh trên dữ liệu lớn, nhanh hơn nhiều so với RDBMS |
| **Chi phí** | Rẻ hơn Data Lake nếu chỉ lưu dữ liệu có cấu trúc (không cần lưu trữ đa dạng); Data Lake sẽ dư thừa so với nhu cầu hiện tại |

> **RDBMS (OLTP)** không phù hợp vì chạy báo cáo tổng hợp trên TB dữ liệu sẽ làm nghẽn hệ thống giao dịch. **Data Lake** là "overkill" nếu chỉ có dữ liệu hóa đơn có cấu trúc.

---

## Câu 13: Nâng cấp chiến lược Bách Hóa Xanh — thêm camera giám sát

**Thay đổi về đặc trưng dữ liệu:**

| Đặc trưng | Trước (câu 12) | Sau khi thêm camera |
|---|---|---|
| **Variety** | Chỉ có dữ liệu có cấu trúc (hóa đơn) | Tăng đột biến: thêm dữ liệu **phi cấu trúc** (video, hình ảnh) → yêu cầu lưu trữ đa dạng |
| **Velocity** | Dữ liệu tĩnh (hóa đơn cuối ngày) | Tăng mạnh: luồng video **thời gian thực** từ camera tại tất cả cửa hàng, cần xử lý real-time |

**Kiến trúc đề xuất ở câu 12 (Data Warehouse) không còn đáp ứng được** vì:
- DW không lưu được dữ liệu phi cấu trúc (video, ảnh) — yêu cầu Schema-on-Write.
- DW không xử lý được luồng dữ liệu real-time — DW sinh ra cho batch processing hàng ngày/tháng.
- **Giải pháp:** Kiến trúc kết hợp **Data Lake** (lưu video thô, ảnh) + **Stream processing** (Apache Kafka/Flink xử lý real-time) + **DW** (lưu kết quả phân tích đã tổng hợp).

---

## Câu 14: Trade-off giữa Consistency và Flexibility

| Khía cạnh | Data Warehouse (Schema-on-Write) | Data Lake (Schema-on-Read) |
|---|---|---|
| **Data Consistency** | **Cao** — dữ liệu được kiểm tra, chuẩn hóa và có governance ngay từ khi ghi | **Thấp** — dữ liệu thô có thể trùng lặp, thiếu, nhiễu; consistency phải xử lý sau |
| **Flexibility** | **Thấp** — khó thay đổi schema, mất công ETL lại nếu có nguồn dữ liệu mới | **Cao** — có thể lưu bất kỳ định dạng nào, schema áp dụng linh hoạt khi cần |
| **Trade-off** | Đánh đổi tính linh hoạt để lấy độ tin cậy và chất lượng dữ liệu | Đánh đổi chất lượng dữ liệu và governance để lấy sự linh hoạt và tốc độ nạp |

**Kết luận:** Không có kiến trúc nào "tốt hơn" tuyệt đối — tùy bài toán, doanh nghiệp cần cân nhắc: báo cáo tài chính cần consistency cao (chọn DW), còn khám phá dữ liệu mới cần flexibility (chọn Data Lake).

---

## Câu 15: Data Swamp — Nguyên nhân và giải pháp

**Data Swamp (Đầm lầy dữ liệu):** Là hiện tượng Data Lake trở nên hỗn loạn, không thể khai thác được vì thiếu quản lý.

**2 nguyên nhân cốt lõi:**
1. **Không có metadata catalog / data governance:** Không ghi chú nguồn gốc, ý nghĩa, chất lượng dữ liệu → người dùng không biết dữ liệu nào đáng tin cậy, dẫn đến không dám dùng.
2. **Không có cơ chế kiểm soát chất lượng (data quality):** Dữ liệu thô được đổ vào không qua kiểm tra, tồn tại dữ liệu rác (trùng lặp, lỗi thời, format sai) → tích tụ theo thời gian.

**Cách ngăn ngừa (góc độ quản lý):**
- Thiết lập **Data Catalog** với metadata bắt buộc cho mỗi dataset (nguồn, ngày nhập, người chịu trách nhiệm, schema dự kiến).
- Xây dựng **Data Governance Committee** — quy định rõ ai được đọc/ghi, quy trình phê duyệt dữ liệu mới.
- Áp dụng **chính sách vòng đời dữ liệu (data lifecycle):** dữ liệu nào không có ai dùng trong 6 tháng → đánh giá lại hoặc xóa.

---

## Câu 16: Fintech đánh giá tín dụng — DW hay Data Lake?

| Nguồn dữ liệu | Loại | Lưu vào | Lý do |
|---|---|---|---|
| Lịch sử giao dịch ngân hàng | Cấu trúc (bảng) | **Data Warehouse** | Dữ liệu có schema rõ ràng, cần truy vấn phân tích nhanh (aggregation, scoring) |
| Lịch sử cuộc gọi CSKH | Phi cấu trúc (âm thanh) | **Data Lake** | DW không lưu được file âm thanh; DL lưu raw, sau đó dùng NLP/speech-to-text trích xuất |
| Bình luận mạng xã hội | Bán cấu trúc (văn bản) / Phi cấu trúc | **Data Lake** | Dữ liệu dạng text tự do, format không cố định, cần xử lý đặc biệt (sentiment analysis) |

**Kết luận:** Data Lake phù hợp hơn cho bài toán Fintech vì tính đa dạng dữ liệu (Variety) — DW chỉ xử lý tốt dữ liệu có cấu trúc. Kiến trúc tối ưu: **Data Lake làm nền tảng chính** + **DW lưu feature đã xử lý cho scoring**.

---

## Câu 17: Tác động của Variety đến chi phí xử lý

| Loại dữ liệu | Chi phí xử lý | Lý do |
|---|---|---|
| **Dữ liệu có cấu trúc (bảng)** | Thấp | Đã có schema, có thể dùng SQL, index, compression; CPU/RAM tối thiểu |
| **Dữ liệu phi cấu trúc (hình ảnh, video)** | **Cao hơn nhiều lần** | Cần decode nhị phân → chạy model AI/DL (CNN) → tốn GPU/TPU; dung lượng lớn hơn 100–1000 lần so với dữ liệu bảng |

**Giải thích chi tiết (ví dụ camera giám sát):**
- 1 ảnh 1080p ≈ 2–5 MB, 1 video 1 giờ ≈ 5–10 GB.
- Để phân tích: phải chạy model computer vision (YOLO, ResNet) trên GPU → chi phí điện năng, phần cứng cao.
- Dữ liệu bảng: 1 triệu dòng văn bản chỉ vài trăm MB, có thể xử lý trên CPU với Pandas/SQL.

---

## Câu 18: Giải thích `chunksize` trong Pandas

Khi xử lý file CSV hàng chục GB, **RAM không đủ để chứa toàn bộ dữ liệu** → lỗi OOM (Out of Memory).

**Cách `chunksize` giải quyết:**
- `pd.read_csv('file.csv', chunksize=10000)` trả về iterator, không load toàn bộ file vào RAM.
- Mỗi iteration chỉ đọc **10,000 dòng** (~vài MB), xử lý xong giải phóng RAM.
- Xử lý theo từng khối (chunk) tuần tự → RAM chỉ cần đủ cho 1 chunk, không phải toàn bộ dataset.

**Tương tự khái niệm "chia để trị" (divide and conquer) trong Big Data — cũng là nguyên lý của MapReduce.**

---

## Câu 19: Phản biện với CFO — giữ lại dự án Data Lake

> Kính thưa CFO, tôi xin trình bày 2 giá trị kinh doanh thực tế mà Data Warehouse không thể mang lại:

1. **Khả năng khai thác dữ liệu phi cấu trúc (ví dụ: cảm xúc khách hàng từ social media, hình ảnh sản phẩm đối thủ):** Data Lake cho phép doanh nghiệp thu thập và phân tích dữ liệu từ Facebook, TikTok, ghi âm tổng đài — những nguồn dữ liệu mà DW không thể lưu trữ. Đây là lợi thế cạnh tranh trực tiếp.

2. **Chi phí lưu trữ rẻ hơn 10–20 lần so với DW cho cùng dung lượng:** Data Lake sử dụng lưu trữ đối tượng (Object Storage) giá rẻ (S3, GCS). DW chi phí cao do yêu cầu hiệu năng truy vấn. Với dữ liệu cần giữ lâu dài (5–10 năm) nhưng không cần truy vấn thường xuyên, Data Lake tiết kiệm chi phí vượt trội.

---

## Câu 20: Đánh giá tính khả thi cho SME Việt Nam

**Không mang lại hiệu quả kinh tế (ROI thấp).** Lý do:

| Yếu tố | SME (<100,000 bản ghi) | Doanh nghiệp lớn (hàng triệu bản ghi) |
|---|---|---|
| **Khối lượng dữ liệu** | 100,000 dòng = Excel/MySQL xử lý tốt | Hàng TB–PB → cần hệ thống phân tán |
| **Chi phí hạ tầng** | Hadoop cluster, Data Lake → chi phí cao (thuê kỹ sư, server, cloud) | ROI dương vì quy mô lớn |
| **Độ phức tạp** | Big Data stack phức tạp hơn nhiều so với nhu cầu | Cần thiết để giải quyết bài toán lớn |

**Khuyến nghị cho SME:**
- Dùng **RDBMS (MySQL/PostgreSQL)** cho giao dịch hằng ngày.
- Dùng **Google Sheets / Excel** cho báo cáo đơn giản.
- Khi dữ liệu vượt ngưỡng vài triệu bản ghi → mới nâng cấp lên **Data Warehouse cloud** (BigQuery, Redshift) — không cần Hadoop/Data Lake ngay.
- Khi có dữ liệu phi cấu trúc (ảnh, video, log) → mới xem xét Data Lake.
