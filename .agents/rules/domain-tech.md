---
trigger: model_decision
description: "Áp dụng khi dịch sách kỹ thuật về Kiến trúc hệ thống (System Design), Hệ thống phân tán và Mạng máy tính (Computer Networks)."
---

# Quy tắc dịch thuật System Design & Computer Networks

1. **Từ điển bắt buộc:** Luôn đối chiếu thuật ngữ tại @[Từ điển Hệ thống & Mạng](../../glossaries/system-network.md).
2. **Nguyên tắc "Giữ nguyên thuật ngữ kỹ thuật chuẩn":**
   - Không cố dịch sang tiếng Việt các thuật ngữ mà giới kỹ sư phần mềm Việt Nam luôn dùng nguyên bản tiếng Anh: *Latency, Throughput, Bandwidth, Payload, Socket, Packet, Frame, Thread, Deadlock, Race Condition, Cache Hit/Miss, Sharding, Replication, API Gateway, Reverse Proxy, CDN, DNS, TCP/IP, UDP, Handshake*.
   - Các khái niệm kiến trúc có thể dịch kèm gốc ở lần đầu: *tính nhất quán cuối cùng (eventual consistency)*, *khả năng chịu lỗi (fault tolerance)*, *điểm lỗi đơn lẻ (single point of failure - SPOF)*, *kiểm soát tắc nghẽn (congestion control)*.
3. **Động từ kỹ thuật:** Dịch chuẩn xác hành động hệ thống (*serialize* -> tuần tự hóa, *parse* -> phân tích cú pháp, *route* -> định tuyến, *throttle* -> điều tiết lưu lượng).
4. **Chính xác về mặt kỹ thuật:**
   - Phân biệt rõ *Concurrency* (xử lý đồng thời) và *Parallelism* (xử lý song song); *Authentication* (xác thực) và *Authorization* (phân quyền); *Encryption* (mã hóa hai chiều) và *Hashing* (băm một chiều).
   - Giữ nguyên tên giao thức, thuật toán, cấu trúc dữ liệu và tên biến/hàm.
