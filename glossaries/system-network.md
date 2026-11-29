# Từ điển thuật ngữ System Design & Computer Networks

> **Quy tắc áp dụng cho Agent:**
> - **Lần đầu xuất hiện trong chương:** Dùng cụm từ tiếng Việt kèm thuật ngữ gốc tiếng Anh trong ngoặc đơn (ví dụ: *tính nhất quán cuối cùng (eventual consistency)*), trừ các mục ghi chú "Giữ nguyên tiếng Anh".
> - **Từ lần thứ hai trở đi:** Dùng nhất quán cụm từ ở cột **Cách xử lý chuẩn**.

---

## Phần 1: Kiến trúc Hệ thống & Hệ thống phân tán (System Design)

| Thuật ngữ gốc | Cách xử lý chuẩn | Quy tắc & Ghi chú ngữ cảnh |
| :--- | :--- | :--- |
| **Scalability** | Khả năng mở rộng | Dùng chung cho khả năng chịu tải tăng thêm của hệ thống |
| **Horizontal Scaling (Scale Out)** | Mở rộng theo chiều ngang | Thêm nhiều máy chủ / nút mạng (nodes) mới |
| **Vertical Scaling (Scale Up)** | Mở rộng theo chiều dọc | Nâng cấp phần cứng (CPU, RAM) trên một máy chủ hiện có |
| **Load Balancer** | Bộ cân bằng tải (Load Balancer) | Giữ nguyên *Load Balancer* từ lần thứ 2 |
| **Latency** | Độ trễ (Latency) | Thời gian một yêu cầu đi và phản hồi; giữ nguyên *Latency* ở ngữ cảnh đo lường |
| **Throughput** | Thông lượng (Throughput) | Lượng dữ liệu hoặc số yêu cầu (RPS/TPS) xử lý trên một đơn vị thời gian |
| **Availability** | Tính sẵn sàng | Thời gian hệ thống hoạt động liên tục không gián đoạn (uptime) |
| **Fault Tolerance** | Khả năng chịu lỗi | Hệ thống vẫn chạy bình thường khi có thành phần gặp sự cố |
| **Single Point of Failure (SPOF)** | Điểm lỗi đơn lẻ (SPOF) | Dùng viết tắt *SPOF* từ lần thứ 2 |
| **Caching / Cache Hit & Miss** | Bộ nhớ đệm (Cache) / Cache Hit & Miss | Giữ nguyên *Cache Hit* và *Cache Miss* trong toàn bài |
| **Content Delivery Network (CDN)** | Mạng phân phối nội dung (CDN) | Dùng viết tắt *CDN* từ lần thứ 2 |
| **Database Sharding** | Phân mảnh cơ sở dữ liệu (Sharding) | Giữ nguyên *Sharding* hoặc *Shard* từ lần thứ 2 |
| **Replication** | Nhân bản dữ liệu (Replication) | Phân biệt *Master-Slave* (Chính - Phụ) hoặc *Leader-Follower* |
| **CAP Theorem** | Định lý CAP | Gồm *Consistency* (Tính nhất quán), *Availability* (Tính sẵn sàng), *Partition Tolerance* (Khả năng chịu phân vùng mạng) |
| **Eventual Consistency** | Tính nhất quán cuối cùng | Trái nghĩa với *tính nhất quán mạnh (strong consistency)* |
| **Idempotency** | Tính lũy đẳng (Idempotency) | Thực hiện một thao tác nhiều lần nhưng kết quả vẫn không đổi |
| **Message Queue** | Hàng đợi thông điệp (Message Queue) | Giữ nguyên *Message Queue* hoặc *Message Broker* từ lần thứ 2 |
| **Rate Limiting** | Giới hạn tần suất yêu cầu (Rate Limiting) | Giữ nguyên *Rate Limiting* từ lần thứ 2 |
| **Reverse Proxy** | Proxy ngược (Reverse Proxy) | Giữ nguyên *Reverse Proxy* từ lần thứ 2 |
| **Microservices** | Kiến trúc vi dịch vụ (Microservices) | Giữ nguyên *Microservices* từ lần thứ 2; đối lập với *kiến trúc nguyên khối (Monolithic)* |
| **Deadlock & Race Condition** | Tắc nghẽn (Deadlock) & Tranh chấp điều kiện (Race Condition) | Giữ nguyên *Deadlock* và *Race Condition* từ lần thứ 2 |

---

## Phần 2: Mạng máy tính & Giao thức (Computer Networks)

| Thuật ngữ gốc | Cách xử lý chuẩn | Quy tắc & Ghi chú ngữ cảnh |
| :--- | :--- | :--- |
| **Packet / Frame / Segment** | Gói tin (Packet) / Khung dữ liệu (Frame) / Phân đoạn (Segment) | Dùng đúng cấp độ tầng mạng (Layer 2: Frame, Layer 3: Packet, Layer 4: Segment) |
| **Bandwidth** | Băng thông (Bandwidth) | Dung lượng truyền tải tối đa của đường truyền |
| **Routing / Router** | Định tuyến / Bộ định tuyến (Router) | Giữ nguyên *Router* khi nói về thiết bị phần cứng |
| **Switching / Switch** | Chuyển mạch / Bộ chuyển mạch (Switch) | Giữ nguyên *Switch* khi nói về thiết bị tầng 2 |
| **Socket** | Socket | Giữ nguyên tiếng Anh trong toàn bài (điểm cuối giao tiếp hai chiều) |
| **Payload** | Tải trọng dữ liệu (Payload) | Giữ nguyên *Payload* từ lần thứ 2 (phần dữ liệu thực tế tách biệt với Header) |
| **Header** | Tiêu đề gói tin (Header) | Giữ nguyên *Header* từ lần thứ 2 |
| **Three-way Handshake** | Bắt tay ba bước (Three-way Handshake) | Quy trình thiết lập kết nối TCP (SYN, SYN-ACK, ACK) |
| **Congestion Control** | Kiểm soát tắc nghẽn | Cơ chế điều tiết lượng gói tin đi vào mạng của TCP |
| **Flow Control** | Kiểm soát luồng | Cơ chế đảm bảo bên gửi không làm tràn bộ đệm của bên nhận |
| **Multiplexing / Demultiplexing** | Dồn kênh / Phân kênh | Kỹ thuật gộp nhiều luồng dữ liệu qua một kết nối vật lý |
| **DNS (Domain Name System)** | Hệ thống phân giải tên miền (DNS) | Dùng viết tắt *DNS* từ lần thứ 2 |
| **DHCP** | Giao thức cấp phát IP động (DHCP) | Dùng viết tắt *DHCP* từ lần thứ 2 |
| **NAT (Network Address Translation)** | Biên dịch địa chỉ mạng (NAT) | Dùng viết tắt *NAT* từ lần thứ 2 |
| **Subnet / Subnet Mask** | Mạng con (Subnet) / Mặt nạ mạng con (Subnet Mask) | Giữ nguyên *Subnet* từ lần thứ 2 |
| **Firewall** | Tường lửa (Firewall) | Hệ thống kiểm soát lưu lượng mạng ra/vào |
| **VPN (Virtual Private Network)** | Mạng riêng ảo (VPN) | Dùng viết tắt *VPN* từ lần thứ 2 |
| **TLS/SSL Handshake** | Bắt tay bảo mật TLS/SSL | Quy trình trao đổi khóa và xác thực chứng chỉ mã hóa |
| **Encapsulation / Decapsulation** | Đóng gói dữ liệu / Mở gói dữ liệu | Quá trình thêm hoặc gỡ bỏ Header qua các tầng mô hình OSI / TCP-IP |
| **Throughput vs. Goodput** | Thông lượng (Throughput) và Thông lượng hữu ích (Goodput) | *Goodput* chỉ tính phần dữ liệu ứng dụng thực sự nhận được (trừ Header và gói tin gửi lại) |
| **Packet Loss & Jitter** | Mất gói tin (Packet Loss) & Biến thiên độ trễ (Jitter) | Giữ nguyên *Packet Loss* và *Jitter* trong các đoạn phân tích hiệu năng |
