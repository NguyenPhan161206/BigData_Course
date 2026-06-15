# PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG (Q1–Q4)

---

## Câu 1: Phân biệt On-premise và Public Cloud

| Tiêu chí | On-premise | Public Cloud |
|---|---|---|
| **Định nghĩa** | Doanh nghiệp tự đầu tư, vận hành hạ tầng (server, storage, network) tại chỗ | Sử dụng hạ tầng của nhà cung cấp bên thứ ba (AWS, GCP, Azure) qua Internet |
| **Chi phí đầu tư** | Capex cao (mua sắm thiết bị, datacenter, làm mát, bảo trì) | Opex linh hoạt (trả theo用量 - pay-as-you-go) |
| **Khả năng mở rộng** | Hạn chế — phải mua sắm, lắp đặt thêm thiết bị (tốn tuần-tháng) | Co giãn tức thì — scale up/down theo nhu cầu (tốn phút-giây) |
| **Bảo mật & Kiểm soát** | Cao — doanh nghiệp tự quản lý toàn bộ, phù hợp dữ liệu nhạy cảm | Phụ thuộc vào SLA nhà cung cấp; một số ngành (tài chính, viễn thông) bị ràng buộc pháp lý |
| **Bảo trì** | Tự đảm nhận (nâng cấp phần cứng, vá lỗi bảo mật, thay thế linh kiện) | Nhà cung cấp chịu trách nhiệm (managed service) |

**Ưu điểm lớn nhất:**
- **On-premise:** Kiểm soát tuyệt đối dữ liệu nhạy cảm, tuân thủ quy định pháp lý (data residency).
- **Public Cloud:** Khả năng mở rộng linh hoạt, không cần vốn đầu tư ban đầu lớn, phù hợp xử lý khối lượng dữ liệu biến động.

**Nhược điểm lớn nhất:**
- **On-premise:** Chi phí đầu tư ban đầu cao, khó mở rộng nhanh khi dữ liệu tăng đột biến.
- **Public Cloud:** Chi phí vận hành lâu dài có thể cao hơn nếu không tối ưu; vendor lock-in; lo ngại về data sovereignty.

---

## Câu 2: Edge Computing và Edge-to-AI

**Edge Computing (Tính toán biên):** Là mô hình xử lý dữ liệu tại gần nơi dữ liệu được sinh ra (thiết bị đầu cuối, gateway, thiết bị IoT) thay vì gửi toàn bộ lên Cloud trung tâm.

**Edge-to-AI:** Xu hướng chạy mô hình AI/ML trực tiếp trên thiết bị Edge (Edge AI), chỉ gửi kết quả phân tích hoặc dữ liệu tóm tắt lên Cloud.

**Tại sao Edge Computing cần thiết trong IoT thay vì đẩy toàn bộ dữ liệu thô lên Cloud?**
1. **Băng thông (Bandwidth):** Camera 4K ghi 24/7 tạo ra hàng TB dữ liệu/ngày — gửi toàn bộ lên Cloud sẽ quá tải băng thông mạng và tốn kém.
2. **Độ trễ (Latency):** Ứng dụng cần phản hồi tức thì (phanh tự động trên xe tự hành, cảnh báo đột nhập) — gửi lên Cloud rồi nhận kết quả mất ~100ms–1s, không đáp ứng yêu cầu real-time (<10ms).
3. **Chi phí:** Băng thông, lưu trữ Cloud, compute cho xử lý video thô tốn kém hơn nhiều so với xử lý tại Edge.
4. **Quyền riêng tư (Privacy):** Dữ liệu nhạy cảm (khuôn mặt, biển số xe) xử lý tại chỗ giảm rủi ro lộ thông tin.

---

## Câu 3: ACID Transactions

**ACID** là bộ tính chất đảm bảo độ tin cậy của giao dịch (transaction) trong cơ sở dữ liệu:

| Tính chất | Ý nghĩa |
|---|---|
| **A — Atomicity (Tính nguyên tử)** | Transaction được thực thi hoàn toàn hoặc không gì cả (all-or-nothing). Nếu một bước thất bại, toàn bộ transaction rollback về trạng thái ban đầu. |
| **C — Consistency (Tính nhất quán)** | Dữ liệu luôn ở trạng thái hợp lệ trước và sau transaction. Mọi ràng buộc (constraint, trigger, foreign key) đều được thỏa mãn. |
| **I — Isolation (Tính cô lập)** | Các transaction đồng thời không can thiệp lẫn nhau. Kết quả thực thi tuần tự (serializable) phải giống với thực thi đồng thời. |
| **D — Durability (Tính bền vững)** | Sau khi transaction commit, dữ liệu được ghi vĩnh viễn (thường xuống đĩa hoặc replicate), không mất ngay cả khi hệ thống tắt đột ngột. |

---

## Câu 4: Kiến trúc Data Lakehouse

**Data Lakehouse** là kiến trúc dữ liệu kết hợp ưu điểm của Data Lake (lưu trữ rẻ, linh hoạt, đa dạng dữ liệu) và Data Warehouse (hỗ trợ ACID transaction, Schema Enforcement, Query Optimization).

**Nó giải quyết hai nhược điểm cốt lõi của mô hình "Data Lake kết hợp Data Warehouse tách rời":**

1. **ACID Transactions:** Data Lake truyền thống không hỗ trợ ACID → khi nhiều tiến trình đọc/ghi đồng thời, xảy ra dirty read, partial write, mất nhất quán. Lakehouse thêm metadata layer (Delta Lake, Apache Iceberg, Apache Hudi) để quản lý transaction log, đảm bảo ACID.

2. **Schema Enforcement & Governance:** Data Lake không kiểm soát schema → dễ xảy ra "Data Swamp" (đầm lầy dữ liệu) với dữ liệu rác, thiếu metadata. Lakehouse áp dụng schema-on-write cho dữ liệu có cấu trúc (tương tự DW) trong khi vẫn giữ schema-on-read cho dữ liệu phi cấu trúc. Kết quả: dữ liệu đáng tin cậy cho business intelligence (DW-like) nhưng vẫn linh hoạt cho data science (Lake-like).

**So sánh trực tiếp:**

| Yếu tố | Data Lake + DW rời rạc | Data Lakehouse |
|---|---|---|
| Hạ tầng | 2 hệ thống riêng biệt (chi phí vận hành cao, ETL phức tạp) | 1 hệ thống thống nhất (single platform) |
| ACID | Không (Data Lake) | Có (transaction log) |
| Schema | Schema-on-Read (Data Lake) | Schema-on-Read + Schema-on-Write |
| Dữ liệu hỗ trợ | Cấu trúc + bán cấu trúc + phi cấu trúc | Cấu trúc + bán cấu trúc + phi cấu trúc |
| Chi phí lưu trữ | Thấp (object storage) | Thấp (object storage) |
