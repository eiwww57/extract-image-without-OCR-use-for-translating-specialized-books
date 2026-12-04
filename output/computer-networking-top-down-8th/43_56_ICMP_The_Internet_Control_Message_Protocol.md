cung cấp cơ chế nhân bản dữ liệu (Replication) và điều phối giữa các phiên bản, đồng thời cung cấp cho các ứng dụng phía trên và thiết bị mạng phía dưới trừu tượng hóa về lõi dịch vụ tập trung theo nghĩa logic.

- **Trừu tượng hóa và giao thức hướng nam (southbound abstractions and protocols).** Các trừu tượng hóa hướng nam che giấu tính không đồng nhất của các host, liên kết, bộ chuyển mạch và giao thức bên dưới, cho phép lõi phân tán vừa không phụ thuộc thiết bị vừa không phụ thuộc giao thức. Do trừu tượng hóa này, giao diện hướng nam bên dưới lõi phân tán về mặt logic nằm cao hơn so với bộ điều khiển chuẩn ở Hình 5.14 hay bộ điều khiển ODL ở Hình 5.17.

## 5.6 ICMP: Giao thức thông điệp điều khiển Internet (Internet Control Message Protocol, ICMP)

Giao thức thông điệp điều khiển Internet (Internet Control Message Protocol, ICMP), được quy định trong [RFC 792], được host và Router dùng để trao đổi thông tin tầng mạng với nhau. Cách dùng điển hình nhất của ICMP là báo lỗi. Ví dụ, khi chạy phiên HTTP, bạn có thể từng gặp thông báo lỗi như “Destination network unreachable”. Thông báo đó xuất phát từ ICMP. Ở một thời điểm nào đó, một Router IP không tìm được đường đi tới host được chỉ định trong yêu cầu HTTP của bạn. Router đó tạo và gửi một thông điệp ICMP về host của bạn để báo lỗi.

ICMP thường được coi là một phần của IP, nhưng về kiến trúc nó nằm ngay trên IP, vì các thông điệp ICMP được mang bên trong datagram IP. Tức là thông điệp ICMP được mang như tải trọng dữ liệu (Payload) IP, giống như phân đoạn TCP hoặc UDP được mang như Payload IP. Tương tự, khi một host nhận datagram IP có giao thức tầng trên là ICMP (số giao thức tầng trên bằng 1), host demultiplex nội dung datagram sang ICMP, cũng như khi demultiplex nội dung datagram sang TCP hoặc UDP.

Các thông điệp ICMP có trường type và code, và chứa tiêu đề gói tin (Header) cùng 8 byte đầu của datagram IP đã khiến thông điệp ICMP được tạo ra (để bên gửi xác định datagram gây lỗi). Một số loại thông điệp ICMP được chọn lọc được trình bày ở Hình 5.19.

Lưu ý rằng thông điệp ICMP không chỉ dùng để báo hiệu điều kiện lỗi. Chương trình ping nổi tiếng gửi thông điệp ICMP type 8 code 0 tới host được chỉ định. Host đích, khi thấy yêu cầu echo, trả về thông điệp ICMP echo reply type 0 code 0. Hầu hết hiện thực TCP/IP hỗ trợ máy chủ ping trực tiếp trong hệ điều hành; tức máy chủ không phải là một tiến trình. Chương 11 của [Stevens 1990] cung cấp mã nguồn cho chương trình khách ping. Chương trình khách phải có khả năng ra lệnh cho hệ điều hành tạo thông điệp ICMP type 8 code 0.

Một thông điệp ICMP thú vị khác là thông điệp source quench. Thông điệp này hiếm khi được dùng trong thực tế. Mục đích ban đầu của nó là thực hiện kiểm soát tắc nghẽn — cho phép một Router bị tắc nghẽn gửi thông điệp ICMP source quench tới một host để buộc

host đó giảm tốc độ truyền của mình. Chúng ta đã thấy ở Chương 3 rằng TCP có cơ chế kiểm soát tắc nghẽn riêng hoạt động ở tầng vận chuyển, và các bit Thông báo tắc nghẽn tường minh (Explicit Congestion Notification) có thể được thiết bị tầng mạng dùng để báo hiệu tắc nghẽn. Ở Chương 1, chúng ta đã giới thiệu chương trình Traceroute, cho phép bạn lần theo một tuyến đường từ một host tới bất kỳ host nào khác trên thế giới. Thú vị là, Traceroute được hiện thực bằng các thông điệp ICMP. Để xác định tên và địa chỉ của các Router giữa nguồn và đích, Traceroute ở phía nguồn gửi một chuỗi datagram IP thông thường tới đích. Mỗi datagram mang một phân đoạn UDP với số cổng UDP khó xảy ra. Datagram đầu tiên có TTL bằng 1, datagram thứ hai bằng 2, thứ ba bằng 3, và cứ thế. Nguồn cũng bật bộ đếm thời gian cho từng datagram. Khi datagram thứ *n* tới Router thứ *n*, Router thứ *n* nhận thấy TTL của datagram vừa hết hạn. Theo quy tắc của giao thức IP, Router hủy datagram và gửi thông điệp cảnh báo ICMP về nguồn (type 11 code 0). Thông điệp cảnh báo này gồm tên Router và địa chỉ IP của nó. Khi thông điệp ICMP quay về nguồn, nguồn lấy thời gian vòng (round-trip time) từ bộ đếm thời gian cùng tên và địa chỉ IP của Router thứ *n* từ thông điệp ICMP.

Làm sao nguồn Traceroute biết khi nào dừng gửi phân đoạn UDP? Hãy nhớ rằng nguồn tăng trường TTL cho mỗi datagram gửi đi. Vì vậy, một trong các datagram cuối cùng sẽ tới tận host đích. Vì datagram này chứa phân đoạn UDP với số cổng khó xảy ra, host đích

![Hình 5.19](images/fig_5_19.png)

*Hình 5.19 ♦ Các loại thông điệp ICMP*

Nhãn trên hình: ICMP Type; Code; Description.

| ICMP Type | Code | Description |
| :--- | :--- | :--- |
| 0 | 0 | echo reply (phản hồi ping) |
| 3 | 0 | mạng đích không tới được (destination network unreachable) |
| 3 | 1 | host đích không tới được (destination host unreachable) |
| 3 | 2 | giao thức đích không tới được (destination protocol unreachable) |
| 3 | 3 | cổng đích không tới được (destination port unreachable) |
| 3 | 6 | không biết mạng đích (destination network unknown) |
| 3 | 7 | không biết host đích (destination host unknown) |
| 4 | 0 | source quench (kiểm soát tắc nghẽn) |
| 8 | 0 | echo request (yêu cầu ping) |
| 9 | 0 | quảng bá Router (router advertisement) |
| 10 | 0 | khám phá Router (router discovery) |
| 11 | 0 | TTL đã hết hạn (TTL expired) |
| 12 | 0 | tiêu đề IP lỗi (IP header bad) |