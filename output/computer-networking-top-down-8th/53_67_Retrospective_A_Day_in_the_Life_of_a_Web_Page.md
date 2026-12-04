Một kiến trúc lai điện/quang (electrical/optical) dùng để nối các container được mô tả trong [Farrington 2010]. Một xu hướng quan trọng khác là các nhà cung cấp đám mây lớn ngày càng tự xây dựng hoặc tùy biến gần như mọi thứ trong trung tâm dữ liệu của họ, gồm card mạng, Switch, Router, TOR, phần mềm và giao thức mạng [Greenberg 2015; Singh 2015]. Một xu hướng khác, do Amazon tiên phong, là cải thiện độ tin cậy bằng “vùng sẵn sàng (availability zones),” về cơ bản nhân bản các trung tâm dữ liệu riêng biệt ở các tòa nhà lân cận khác nhau. Nhờ đặt các tòa nhà gần nhau (cách vài kilômét), dữ liệu giao dịch có thể được đồng bộ giữa các trung tâm dữ liệu trong cùng một vùng sẵn sàng trong khi vẫn cung cấp khả năng chịu lỗi (fault tolerance) [Amazon 2014]. Chắc chắn sẽ còn nhiều đổi mới hơn nữa trong thiết kế trung tâm dữ liệu.

# 6.7 Hồi cứu: Một ngày trong đời một yêu cầu trang Web

Giờ chúng ta đã học tầng liên kết trong chương này, cùng tầng mạng, tầng vận chuyển và tầng ứng dụng ở các chương trước, hành trình đi xuống ngăn xếp giao thức đã hoàn tất! Ngay từ đầu cuốn sách (Mục 1.1), chúng tôi viết “phần lớn cuốn sách này xoay quanh các giao thức mạng máy tính,” và trong năm chương đầu, bạn chắc chắn thấy điều đó là đúng! Trước khi bước vào các chương theo chủ đề ở phần hai của cuốn sách, chúng tôi muốn kết thúc hành trình xuống ngăn xếp giao thức bằng cách nhìn các giao thức đã học theo cách tích hợp, toàn diện. Một cách để có cái nhìn “bức tranh lớn” như vậy là xác định vô số (thật nhiều!) giao thức tham gia vào việc đáp ứng ngay cả yêu cầu đơn giản nhất: tải xuống một trang Web. Hình 6.32 minh họa bối cảnh của chúng ta: sinh viên Bob cắm laptop vào Switch Ethernet của trường và tải một trang Web (ví dụ trang chủ của www.google.com). Như ta đã biết, có rất nhiều việc diễn ra “ẩn bên dưới” để đáp ứng yêu cầu tưởng chừng đơn giản này. Bài lab Wireshark cuối chương này xem xét các tệp trace chứa nhiều gói tin trong các tình huống tương tự chi tiết hơn.

## 6.7.1 Bắt đầu: DHCP, UDP, IP và Ethernet

Giả sử Bob khởi động laptop rồi cắm vào cáp Ethernet nối tới Switch Ethernet của trường, Switch này lại nối tới Router của trường, như Hình 6.32. Router trường nối tới một ISP; trong ví dụ này là comcast.net. Trong ví dụ, comcast.net cung cấp dịch vụ DNS cho trường; do đó máy chủ DNS nằm trong mạng Comcast chứ không phải mạng trường. Ta giả sử máy chủ DHCP chạy trong Router, như thường gặp. Khi Bob mới cắm laptop vào mạng, anh ấy chưa làm được gì (ví dụ tải trang Web) nếu chưa có địa chỉ IP. Vì vậy, hành động liên quan mạng đầu tiên mà laptop của Bob thực hiện là chạy giao thức cấp phát IP động (DHCP) để nhận địa chỉ IP cùng thông tin khác từ máy chủ DHCP cục bộ:

1. Hệ điều hành trên laptop của Bob tạo thông điệp yêu cầu DHCP (Mục 4.3.3) và đặt thông điệp này trong một phân đoạn (Segment) UDP (Mục 3.3) với cổng đích 67 (máy chủ DHCP) và cổng nguồn 68 (máy khách DHCP). Phân đoạn UDP sau đó được đặt trong một gói tin IP (Mục 4.3.1) với địa chỉ IP đích quảng bá (255.255.255.255) và địa chỉ IP nguồn 0.0.0.0, vì laptop của Bob chưa có địa chỉ IP.

2. Gói tin IP chứa thông điệp yêu cầu DHCP được đặt trong một khung dữ liệu Ethernet (Mục 6.4.2). Khung Ethernet có địa chỉ MAC đích FF:FF:FF:FF:FF:FF để khung được quảng bá tới mọi thiết bị nối với Switch (hy vọng gồm cả máy chủ DHCP); địa chỉ MAC nguồn của khung là địa chỉ của laptop Bob, 00:16:D3:23:68:8A.

3. Khung Ethernet quảng bá chứa yêu cầu DHCP là khung đầu tiên laptop Bob gửi tới Switch Ethernet. Switch quảng bá khung đến trên mọi cổng ra, gồm cổng nối tới Router.

![Hình 6.32](images/fig_6_32.png)

*Hình 6.32 ♦ Một ngày trong đời một yêu cầu trang Web: Bối cảnh mạng và các hành động*

00:22:6B:45:1F:1B 68.85.2.1 00:16:D3:23:68:8A 68.85.2.101 comcast.net DNS server 68.87.71.226

www.google.com Web server 64.233.169.105 School network 68.80.2.0/24

Comcast’s network 68.80.0.0/13

Google’s network 64.233.160.0/19 1–7 8–13 18–24 14–17

4. Router nhận khung Ethernet quảng bá chứa yêu cầu DHCP trên giao diện có địa chỉ MAC 00:22:6B:45:1F:1B và gói tin IP được trích từ khung Ethernet. Địa chỉ IP đích quảng bá của gói tin cho biết gói tin IP này phải được xử lý bởi giao thức tầng trên tại nút này, nên tải trọng dữ liệu (Payload) của gói tin (một phân đoạn UDP) được phân kênh (demultiplexing) lên UDP, và thông điệp yêu cầu DHCP được trích từ phân đoạn UDP. Máy chủ DHCP giờ đã có thông điệp yêu cầu DHCP.

5. Giả sử máy chủ DHCP chạy trong Router có thể cấp phát địa chỉ IP trong khối CIDR (Mục 4.3.3) 68.85.2.0/24. Trong ví dụ này, mọi địa chỉ IP dùng trong trường đều nằm trong khối địa chỉ của Comcast. Giả sử máy chủ DHCP cấp địa chỉ 68.85.2.101 cho laptop Bob. Máy chủ DHCP tạo thông điệp DHCP ACK (Mục 4.3.3) chứa địa chỉ IP này, cùng địa chỉ IP của máy chủ DNS (68.87.71.226), địa chỉ IP của Router cổng mặc định (default gateway router) (68.85.2.1) và khối mạng con (Subnet) (68.85.2.0/24) (tương đương “mặt nạ mạng (network mask)”). Thông điệp DHCP được đặt trong phân đoạn UDP, đặt trong gói tin IP, rồi trong khung Ethernet. Khung Ethernet có địa chỉ MAC nguồn là giao diện Router nối mạng nội bộ (00:22:6B:45:1F:1B) và địa chỉ MAC đích là laptop Bob (00:16:D3:23:68:8A).

6. Khung Ethernet chứa DHCP ACK được Router gửi (đơn hướng) tới Switch. Vì Switch tự học (Mục 6.4.3) và trước đó đã nhận khung Ethernet (chứa yêu cầu DHCP) từ laptop Bob, Switch biết chỉ chuyển khung có đích 00:16:D3:23:68:8A ra cổng dẫn tới laptop Bob.

7. Laptop Bob nhận khung Ethernet chứa DHCP ACK, trích gói tin IP từ khung Ethernet, trích phân đoạn UDP từ gói tin IP, và trích thông điệp DHCP ACK từ phân đoạn UDP. Máy khách DHCP của Bob ghi lại địa chỉ IP và địa chỉ IP máy chủ DNS. Nó cũng ghi địa chỉ cổng mặc định vào bảng chuyển tiếp IP (Mục 4.1). Laptop Bob sẽ gửi mọi gói tin có địa chỉ đích ngoài mạng con 68.85.2.0/24 tới cổng mặc định. Tại thời điểm này, laptop Bob đã khởi tạo các thành phần mạng và sẵn sàng xử lý việc lấy trang Web. (Lưu ý chỉ hai bước DHCP cuối trong bốn bước trình bày ở Chương 4 là thực sự cần thiết.)

## 6.7.2 Tiếp tục khởi động: DNS và ARP

Khi Bob gõ URL của www.google.com vào trình duyệt Web, anh ấy bắt đầu chuỗi sự kiện dài sẽ cuối cùng khiến trang chủ Google hiển thị trên trình duyệt. Trình duyệt Web của Bob bắt đầu bằng việc tạo một Socket TCP (Mục 2.7) dùng để gửi yêu cầu HTTP (Mục 2.2) tới www.google.com. Để tạo Socket, laptop Bob cần biết địa chỉ IP của www.google.com. Ta đã học ở Mục 2.5 rằng hệ thống phân giải tên miền (DNS) được dùng để cung cấp dịch vụ dịch tên sang địa chỉ IP.

8. Hệ điều hành trên laptop Bob tạo thông điệp truy vấn DNS (Mục 2.5.3), đặt chuỗi “www.google.com” vào phần câu hỏi của thông điệp DNS. Thông điệp DNS này được đặt trong phân đoạn UDP với cổng đích 53 (máy chủ DNS). Phân đoạn UDP được đặt trong gói tin IP với địa chỉ IP đích 68.87.71.226 (địa chỉ máy chủ DNS trả về trong DHCP ACK ở bước 5) và địa chỉ IP nguồn 68.85.2.101.

9. Laptop Bob đặt gói tin chứa thông điệp truy vấn DNS trong khung Ethernet. Khung này sẽ được gửi (đích ở tầng liên kết) tới Router cổng mặc định trong mạng trường. Tuy nhiên, dù laptop Bob biết địa chỉ IP của Router cổng mặc định trường (68.85.2.1) qua thông điệp DHCP ACK ở bước 5 ở trên, nó chưa biết địa chỉ MAC của Router cổng mặc định. Để lấy địa chỉ MAC của Router cổng mặc định, laptop Bob cần dùng giao thức ARP (Mục 6.4.1).

10. Laptop Bob tạo thông điệp truy vấn ARP với địa chỉ IP đích 68.85.2.1 (cổng mặc định), đặt thông điệp ARP trong khung Ethernet với địa chỉ đích quảng bá (FF:FF:FF:FF:FF:FF) và gửi khung Ethernet tới Switch; Switch chuyển khung tới mọi thiết bị nối, gồm Router cổng mặc định.

11. Router cổng mặc định nhận khung chứa thông điệp truy vấn ARP trên giao diện nối mạng trường và thấy địa chỉ IP đích 68.85.2.1 trong thông điệp ARP khớp địa chỉ IP của giao diện đó. Router cổng mặc định chuẩn bị phản hồi ARP, cho biết địa chỉ MAC 00:22:6B:45:1F:1B của nó tương ứng địa chỉ IP 68.85.2.1. Nó đặt thông điệp phản hồi ARP trong khung Ethernet với địa chỉ đích 00:16:D3:23:68:8A (laptop Bob) và gửi khung tới Switch; Switch chuyển khung tới laptop Bob.

12. Laptop Bob nhận khung chứa thông điệp phản hồi ARP và trích địa chỉ MAC của Router cổng mặc định (00:22:6B:45:1F:1B) từ thông điệp phản hồi ARP.

13. Laptop Bob giờ (cuối cùng!) có thể đặt địa chỉ khung Ethernet chứa truy vấn DNS tới địa chỉ MAC của Router cổng mặc định. Lưu ý gói tin IP trong khung này có địa chỉ IP đích 68.87.71.226 (máy chủ DNS), trong khi khung có địa chỉ đích 00:22:6B:45:1F:1B (Router cổng mặc định). Laptop Bob gửi khung này tới Switch; Switch chuyển khung tới Router cổng mặc định.

## 6.7.3 Tiếp tục khởi động: Định tuyến nội miền tới máy chủ DNS

14. Router cổng mặc định nhận khung và trích gói tin IP chứa truy vấn DNS. Router tra địa chỉ đích của gói tin này (68.87.71.226) và từ bảng chuyển tiếp xác định gói tin phải gửi tới Router ngoài cùng bên trái trong mạng Comcast ở Hình 6.32. Gói tin IP được đặt trong khung tầng liên kết phù hợp với liên kết nối Router trường với Router Comcast ngoài cùng bên trái, rồi khung được gửi qua liên kết đó.

15. Router ngoài cùng bên trái trong mạng Comcast nhận khung, trích gói tin IP, kiểm tra địa chỉ đích (68.87.71.226) và từ bảng chuyển tiếp xác định giao diện ra để chuyển tiếp gói tin về phía máy chủ DNS; bảng đã được điền bởi giao thức nội miền của Comcast (như RIP, OSPF hoặc IS-IS, Mục 5.3) cùng giao thức liên miền của Internet, BGP (Mục 5.4).

16. Cuối cùng gói tin IP chứa truy vấn DNS tới máy chủ DNS. Máy chủ DNS trích thông điệp truy vấn DNS, tra tên www.google.com trong cơ sở dữ liệu DNS (Mục 2.5) và tìm bản ghi tài nguyên DNS chứa địa chỉ IP (64.233.169.105) của www.google.com (giả sử hiện đang nằm trong bộ nhớ đệm (Cache) của máy chủ DNS). Nhắc lại dữ liệu được đệm này có nguồn từ máy chủ DNS uy quyền (Mục 2.5.2) của google.com. Máy chủ DNS tạo thông điệp phản hồi DNS chứa ánh xạ tên máy chủ–địa chỉ IP, đặt thông điệp phản hồi DNS trong phân đoạn UDP, phân đoạn trong gói tin IP có đích là laptop Bob (68.85.2.101). Gói tin này được chuyển tiếp ngược qua mạng Comcast tới Router trường và từ đó, qua Switch Ethernet, tới laptop Bob.

17. Laptop Bob trích địa chỉ IP của máy chủ www.google.com từ thông điệp DNS. Cuối cùng, sau rất nhiều việc, laptop Bob sẵn sàng liên hệ máy chủ www.google.com!

## 6.7.4 Tương tác client–server Web: TCP và HTTP

18. Giờ laptop Bob đã có địa chỉ IP của www.google.com, nó có thể tạo Socket TCP (Mục 2.7) dùng để gửi thông điệp HTTP GET (Mục 2.2.3) tới www.google.com. Khi Bob tạo Socket TCP, TCP trên laptop Bob trước hết phải thực hiện bắt tay ba bước (Three-way Handshake) (Mục 3.5.6) với TCP trên www.google.com. Laptop Bob tạo phân đoạn TCP SYN với cổng đích 80 (cho HTTP), đặt phân đoạn TCP trong gói tin IP với địa chỉ IP đích 64.233.169.105 (www.google.com), đặt gói tin trong khung với địa chỉ MAC đích 00:22:6B:45:1F:1B (Router cổng mặc định) và gửi khung tới Switch.

19. Các Router trong mạng trường, mạng Comcast và mạng Google chuyển tiếp gói tin chứa TCP SYN về phía www.google.com, dùng bảng chuyển tiếp trong mỗi Router, như ở các bước 14–16 ở trên. Nhắc lại các mục bảng chuyển tiếp Router điều khiển chuyển gói tin qua liên kết liên miền giữa mạng Comcast và Google được xác định bởi giao thức BGP (Chương 5).

20. Cuối cùng gói tin chứa TCP SYN tới www.google.com. Thông điệp TCP SYN được trích từ gói tin và phân kênh lên Socket chào mừng (welcome socket) gắn với cổng 80. Một Socket kết nối (Mục 2.7) được tạo cho kết nối TCP giữa máy chủ HTTP Google và laptop Bob. Phân đoạn TCP SYNACK (Mục 3.5.6) được tạo, đặt trong gói tin có đích là laptop Bob, rồi cuối cùng đặt trong khung tầng liên kết phù hợp với liên kết nối www.google.com với Router hop đầu của nó.

21. Gói tin chứa phân đoạn TCP SYNACK được chuyển tiếp qua mạng Google, Comcast và trường, cuối cùng tới bộ điều khiển Ethernet trên laptop Bob. Gói tin được phân kênh trong hệ điều hành lên Socket TCP tạo ở bước 18, Socket chuyển sang trạng thái đã kết nối.

22. Với Socket trên laptop Bob giờ (cuối cùng!) sẵn sàng gửi byte tới www.google.com, trình duyệt Bob tạo thông điệp HTTP GET (Mục 2.2.3) chứa URL cần lấy. Thông điệp HTTP GET được ghi vào Socket; thông điệp GET trở thành tải trọng của phân đoạn TCP. Phân đoạn TCP được đặt trong gói tin, gửi và chuyển tới www.google.com như ở các bước 18–20 ở trên.

23. Máy chủ HTTP tại www.google.com đọc thông điệp HTTP GET từ Socket TCP, tạo thông điệp phản hồi HTTP (Mục 2.2), đặt nội dung trang Web được yêu cầu vào phần thân của thông điệp phản hồi HTTP, và gửi thông điệp vào Socket TCP.

24. Gói tin chứa thông điệp phản hồi HTTP được chuyển tiếp qua mạng Google, Comcast và trường, và tới laptop Bob. Chương trình trình duyệt Web của Bob đọc phản hồi HTTP từ Socket, trích HTML của trang Web từ phần thân phản hồi HTTP, và cuối cùng (cuối cùng!) hiển thị trang Web!

Kịch bản trên đã đi qua rất nhiều mảng mạng! Nếu bạn hiểu hầu hết hoặc toàn bộ ví dụ trên, bạn cũng đã đi được quãng đường dài kể từ khi lần đầu đọc Mục 1.1, nơi chúng tôi viết “phần lớn cuốn sách này xoay quanh các giao thức mạng máy tính” và bạn có thể đã tự hỏi giao thức thực sự là gì! Dù ví dụ trên có vẻ chi tiết, chúng tôi đã lược bỏ nhiều giao thức bổ sung có thể có (ví dụ NAT chạy trên Router cổng mặc định trường, truy cập không dây vào mạng trường, giao thức bảo mật để truy cập mạng trường hoặc mã hóa phân đoạn hay gói tin, giao thức quản trị mạng), và các cân nhắc (bộ nhớ đệm Web, phân cấp DNS) mà người ta gặp trên Internet công cộng. Chúng tôi sẽ đề cập nhiều chủ đề này và hơn nữa ở phần hai cuốn sách. Cuối cùng, ta lưu ý ví dụ trên là cái nhìn tích hợp, toàn diện nhưng cũng rất “cơ học” về nhiều giao thức đã học ở phần đầu. Ví dụ tập trung nhiều hơn vào “làm thế nào” hơn “vì sao.” Để có cái nhìn rộng hơn, mang tính suy ngẫm về thiết kế giao thức mạng nói chung, bạn có thể đọc lại “Các nguyên tắc kiến trúc của Internet” ở Mục 4.5 và các tài liệu tham khảo ở đó.