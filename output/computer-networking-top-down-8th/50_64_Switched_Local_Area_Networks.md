# 6.4 Mạng cục bộ chuyển mạch (Switched Local Area Networks)

hoãn truyền lại khung mini-slot-request của nó sang một khe thời gian trong tương lai. Khi lưu lượng trên kênh thượng nguồn ít, modem cáp có thể thực tế truyền khung dữ liệu trong các khe vốn dành cho khung mini-slot-request (và vì vậy tránh phải chờ gán mini-slot). Mạng truy cập cáp vì thế là ví dụ điển hình về các giao thức truy cập đa truy cập trong thực tế — FDM, TDM, truy cập ngẫu nhiên và khe thời gian được cấp phát tập trung — tất cả trong cùng một mạng!

Sau khi đã đề cập mạng quảng bá và giao thức truy cập đa truy cập ở mục trước, hãy chuyển sự chú ý sang mạng cục bộ chuyển mạch. Hình 6.15 minh họa một mạng cục bộ chuyển mạch nối ba khoa, hai máy chủ và một Router bằng bốn Switch. Vì các Switch này hoạt động ở tầng liên kết, chúng chuyển các khung dữ liệu tầng liên kết (chứ không phải datagram tầng mạng), không nhận biết địa chỉ tầng mạng, và không dùng thuật toán định tuyến như OSPF để xác định đường đi qua mạng Switch tầng 2. Thay vì dùng địa chỉ IP, chúng ta sẽ thấy ngay rằng chúng dùng địa chỉ tầng liên kết để chuyển tiếp khung dữ liệu tầng liên kết qua mạng Switch.

![Hình 6.15](images/fig_6_15.png)

*Hình 6.15 ♦ Mạng tổ chức nối với nhau bằng bốn Switch*

Máy chủ thư

Ra Internet bên ngoài

1 Gbps

1

2

3

4

5

6

1 Gbps

1 Gbps

Kỹ thuật điện Khoa học máy tính 100 Mbps (sợi quang) 100 Mbps (sợi quang) 100 Mbps (sợi quang)

Hỗn hợp 10 Mbps, 100 Mbps, 1 Gbps, cáp Cat 5

Máy chủ Web

Kỹ thuật máy tính

Chúng ta sẽ bắt đầu nghiên cứu LAN chuyển mạch bằng địa chỉ tầng liên kết (Mục 6.4.1). Sau đó xem xét giao thức Ethernet nổi tiếng (Mục 6.4.2). Sau khi xem địa chỉ tầng liên kết và Ethernet, ta sẽ tìm hiểu cách Switch tầng liên kết hoạt động (Mục 6.4.3), rồi thấy (Mục 6.4.4) cách các Switch này thường được dùng để xây LAN quy mô lớn.

## 6.4.1 Địa chỉ tầng liên kết và ARP

Host và Router có địa chỉ tầng liên kết. Bạn có thể thấy điều này đáng ngạc nhiên, khi nhớ lại từ Chương 4 rằng host và Router cũng có địa chỉ tầng mạng. Bạn có thể hỏi: tại sao lại cần địa chỉ ở cả tầng mạng và tầng liên kết? Ngoài mô tả cú pháp và chức năng của địa chỉ tầng liên kết, trong mục này chúng ta hy vọng làm sáng tỏ vì sao hai lớp địa chỉ hữu ích và thực sự không thể thiếu. Chúng ta cũng sẽ đề cập Giao thức phân giải địa chỉ (Address Resolution Protocol, ARP), cung cấp cơ chế dịch địa chỉ IP sang địa chỉ tầng liên kết.

### Địa chỉ MAC

Thực ra không phải host và Router mà là bộ thích nghi (tức giao diện mạng) của chúng mới có địa chỉ tầng liên kết. Một host hoặc Router với nhiều giao diện mạng sẽ có nhiều địa chỉ tầng liên kết gắn với nó, tương tự như cũng có nhiều địa chỉ IP. Tuy nhiên, cần lưu ý quan trọng là Switch tầng liên kết không có địa chỉ tầng liên kết gắn với các giao diện nối tới host và Router. Vì nhiệm vụ của Switch tầng liên kết là chuyển datagram giữa host và Router; Switch làm việc này trong suốt — tức host hoặc Router không cần chủ đích gửi khung dữ liệu tới Switch trung gian. Điều này được minh họa ở Hình 6.16. Địa chỉ tầng liên kết còn được gọi là địa chỉ LAN, địa chỉ vật lý, hoặc địa chỉ MAC. Vì thuật ngữ địa chỉ MAC phổ biến nhất, từ đây ta gọi địa chỉ tầng liên kết là địa chỉ MAC. Với hầu hết LAN (gồm Ethernet và LAN không dây 802.11), địa chỉ MAC dài 6 byte, cho 2^48 địa chỉ MAC có thể. Như Hình 6.16 cho thấy, sáu byte này thường biểu diễn ở hệ thập lục phân, mỗi byte là một cặp số hex. Mặc dù địa chỉ MAC được thiết kế là cố định, hiện có thể đổi địa chỉ MAC của bộ thích nghi bằng phần mềm. Tuy nhiên, phần còn lại của mục ta giả định địa chỉ MAC của bộ thích nghi là cố định.

Một tính chất thú vị của địa chỉ MAC là không có hai bộ thích nghi nào trùng địa chỉ. Điều này có vẻ lạ khi bộ thích nghi được sản xuất ở nhiều nước bởi nhiều công ty. Làm sao công ty ở Đài Loan đảm bảo không trùng địa chỉ với công ty ở Bỉ? Câu trả lời là IEEE quản lý không gian địa chỉ MAC. Cụ thể, khi một công ty muốn sản xuất bộ thích nghi, họ mua một khối không gian địa chỉ gồm 2^24 địa chỉ với phí ký hiệu. IEEE cấp khối 2^24 địa chỉ bằng cách cố định 24 bit đầu của địa chỉ MAC và để công ty tạo các tổ hợp duy nhất của 24 bit cuối cho mỗi bộ thích nghi.

Địa chỉ MAC của bộ thích nghi có cấu trúc phẳng (không phân cấp) và không đổi dù bộ thích nghi di chuyển đâu. Một laptop có giao diện Ethernet luôn có cùng địa chỉ MAC, bất kể máy ở đâu. Smartphone có giao diện 802.11 luôn có cùng địa chỉ MAC, bất kể điện thoại ở đâu. Ngược lại, địa chỉ IP có cấu trúc phân cấp (phần mạng và phần host), và địa chỉ IP của host phải đổi khi host di chuyển — tức đổi mạng mà nó gắn vào. Địa chỉ MAC của bộ thích nghi tương tự số an sinh xã hội — cấu trúc phẳng, không đổi dù người đi đâu. Địa chỉ IP tương tự địa chỉ bưu điện — phân cấp và phải đổi mỗi khi người chuyển chỗ. Như một người có thể hữu ích cả địa chỉ bưu điện lẫn số an sinh xã hội, host và giao diện Router hữu ích khi có cả địa chỉ tầng mạng và địa chỉ MAC.

Khi bộ thích nghi muốn gửi một khung dữ liệu tới bộ thích nghi đích, bộ thích nghi gửi chèn địa chỉ MAC đích vào khung rồi đưa khung vào LAN. Như ta sẽ thấy, đôi khi Switch quảng bá khung vào tất cả giao diện. Ta sẽ thấy ở Chương 7 rằng 802.11 cũng quảng bá khung. Vì vậy bộ thích nghi có thể nhận khung không gửi cho nó. Khi nhận khung, bộ thích nghi kiểm tra xem địa chỉ MAC đích trong khung có khớp địa chỉ MAC của chính nó không.

![Hình 6.16](images/fig_6_16.png)

*Hình 6.16 ♦ Mỗi giao diện nối với LAN có một địa chỉ MAC duy nhất*

88-B2-2F-54-1A-0F

5C-66-AB-90-75-B1

1A-23-F9-CD-06-9B

49-BD-D2-C7-56-2A

Nếu khớp, bộ thích nghi trích datagram bên trong và đưa datagram lên ngăn xếp giao thức. Nếu không khớp, bộ thích nghi hủy khung mà không đưa datagram tầng mạng lên. Vì vậy chỉ đích mới bị gián đoạn khi khung được nhận. Tuy nhiên, đôi khi bộ thích nghi gửi muốn mọi bộ thích nghi khác trên LAN nhận và xử lý khung sắp gửi. Khi đó bộ thích nghi gửi chèn địa chỉ quảng bá MAC đặc biệt vào trường địa chỉ đích của khung. Với LAN dùng địa chỉ 6 byte (như Ethernet và 802.11), địa chỉ quảng bá là chuỗi 48 bit 1 liên tiếp (tức FF-FF-FF-FF-FF-FF trong hệ hex).

### Giao thức phân giải địa chỉ (ARP)

Vì có cả địa chỉ tầng mạng (ví dụ địa chỉ IP Internet) và địa chỉ tầng liên kết (địa chỉ MAC), cần dịch giữa chúng. Với Internet, đây là việc của ARP [RFC 826]. Để hiểu nhu cầu giao thức như ARP, xét mạng ở Hình 6.17. Trong ví dụ đơn giản này, mỗi host và Router có một địa chỉ IP và một địa chỉ MAC. Thông thường, địa chỉ IP hiển thị dạng chấm phân đoạn (dotted-decimal).

> **Giữ các tầng độc lập (KEEPING THE LAYERS INDEPENDENT)**
>
> Có nhiều lý do host và giao diện Router có địa chỉ MAC ngoài địa chỉ tầng mạng. Thứ nhất, LAN được thiết kế cho giao thức tầng mạng tùy ý, không chỉ IP và Internet. Nếu bộ thích nghi được gán địa chỉ IP thay vì địa chỉ MAC “trung lập”, bộ thích nghi sẽ khó hỗ trợ giao thức tầng mạng khác (ví dụ IPX hoặc DECnet). Thứ hai, nếu bộ thích nghi dùng địa chỉ tầng mạng thay vì MAC, địa chỉ tầng mạng phải lưu trong RAM bộ thích nghi và cấu hình lại mỗi khi bộ thích nghi di chuyển (hoặc bật nguồn). Một lựa chọn khác là không dùng địa chỉ trong bộ thích nghi và để mỗi bộ thích nghi đưa dữ liệu (thường là datagram IP) của mỗi khung nhận lên ngăn xếp giao thức; tầng mạng kiểm tra địa chỉ tầng mạng khớp. Vấn đề: host bị gián đoạn bởi mọi khung trên LAN, kể cả khung gửi tới host khác trên cùng LAN quảng bá. Tóm lại, để các tầng là khối xây dựng độc lập trong kiến trúc mạng, mỗi tầng cần sơ đồ địa chỉ riêng. Ta đã thấy ba loại địa chỉ: tên host ở tầng ứng dụng, địa chỉ IP ở tầng mạng, và địa chỉ MAC ở tầng liên kết.
>
> **Nguyên tắc trong thực tiễn (PRINCIPLES IN PRACTICE)**

và địa chỉ MAC hiển thị ở hex. Trong thảo luận này ta giả định Switch quảng bá mọi khung — tức khi nhận khung trên một giao diện, Switch chuyển tiếp khung trên mọi giao diện khác. Ở mục sau ta giải thích chính xác hơn cách Switch hoạt động.

Giả sử host có địa chỉ IP 222.222.222.220 muốn gửi datagram IP tới host 222.222.222.222. Trong ví dụ này, nguồn và đích cùng mạng con (subnet) theo nghĩa Mục 4.3.3. Để gửi datagram, nguồn phải cung cấp cho bộ thích nghi không chỉ datagram IP mà còn địa chỉ MAC của đích 222.222.222.222. Bộ thích nghi gửi sẽ đóng gói một khung dữ liệu tầng liên kết chứa địa chỉ MAC đích và gửi khung vào LAN. Câu hỏi quan trọng của mục này: host gửi xác định địa chỉ MAC của host đích có IP 222.222.222.222 như thế nào? Như bạn đoán, nó dùng ARP. Mô-đun ARP trong host gửi nhận bất kỳ địa chỉ IP nào trên cùng LAN làm đầu vào và trả về địa chỉ MAC tương ứng. Trong ví dụ, host gửi 222.222.222.220 cung cấp cho mô-đun ARP địa chỉ IP 222.222.222.222, và mô-đun trả về địa chỉ MAC tương ứng 49-BD-D2-C7-56-2A. Ta thấy ARP phân giải địa chỉ IP thành địa chỉ MAC. Theo nhiều cách nó tương tự DNS (học ở Mục 2.5) phân giải tên host thành địa chỉ IP. Tuy nhiên, khác biệt quan trọng: DNS phân giải tên host cho host ở bất kỳ đâu trên Internet, còn ARP chỉ phân giải địa chỉ IP cho host và giao diện Router trên cùng mạng con. Nếu nút ở California dùng ARP phân giải IP cho nút ở Mississippi, ARP trả về lỗi.

![Hình 6.17](images/fig_6_17.png)

*Hình 6.17 ♦ Mỗi giao diện trên LAN có địa chỉ IP và địa chỉ MAC*

IP:222.222.222.221

IP:222.222.222.220

IP:222.222.222.223

IP:222.222.222.222

5C-66-AB-90-75-B1

1A-23-F9-CD-06-9B

49-BD-D2-C7-56-2A

88-B2-2F-54-1A-0F

A B C

Đã giải thích ARP làm gì, hãy xem nó hoạt động thế nào. Mỗi host và Router có bảng ARP trong bộ nhớ, chứa ánh xạ địa chỉ IP sang địa chỉ MAC. Hình 6.18 cho thấy bảng ARP trong host 222.222.222.220 có thể trông ra sao. Bảng ARP còn có giá trị thời gian sống (time-to-live, TTL) cho biết khi nào mỗi ánh xạ bị xóa khỏi bảng. Lưu ý bảng không nhất thiết có mục cho mọi host và Router trên mạng con; một số chưa từng được thêm, một số đã hết hạn. Thời gian hết hạn điển hình cho một mục là 20 phút kể từ khi mục được đưa vào bảng ARP.

Giả sử host 222.222.222.220 muốn gửi datagram có địa chỉ IP tới host hoặc Router khác trên mạng con đó. Host gửi cần lấy địa chỉ MAC của đích từ địa chỉ IP. Việc này dễ nếu bảng ARP của bên gửi có mục cho nút đích. Nhưng nếu bảng ARP hiện không có mục cho đích? Cụ thể, giả sử 222.222.222.220 muốn gửi datagram tới 222.222.222.222. Khi đó bên gửi dùng giao thức ARP để phân giải địa chỉ. Đầu tiên bên gửi tạo một gói tin đặc biệt gọi là gói tin ARP. Gói tin ARP có nhiều trường, gồm địa chỉ IP và MAC gửi/nhận. Cả gói truy vấn và phản hồi ARP có cùng định dạng. Mục đích gói truy vấn ARP là hỏi mọi host và Router khác trên mạng con để xác định địa chỉ MAC ứng với địa chỉ IP đang được phân giải. Quay lại ví dụ, 222.222.222.220 đưa gói truy vấn ARP cho bộ thích nghi cùng chỉ báo bộ thích nghi gửi gói tới địa chỉ quảng bá MAC FF-FF-FF-FF-FF-FF. Bộ thích nghi đóng gói gói ARP trong khung dữ liệu tầng liên kết, dùng địa chỉ quảng bá làm địa chỉ đích khung, và truyền khung vào mạng con.

Theo phép ví số an sinh xã hội/địa chỉ bưu điện, truy vấn ARP tương đương một người hét trong phòng đầy ô làm việc ở công ty (ví dụ AnyCorp): “Số an sinh xã hội của ai có địa chỉ bưu điện Cubicle 13, Room 112, AnyCorp, Palo Alto, California?” Khung chứa truy vấn ARP được mọi bộ thích nghi khác trên mạng con nhận, và (do địa chỉ quảng bá) mỗi bộ thích nghi đưa gói ARP trong khung lên mô-đun ARP của nó. Mỗi mô-đun ARP kiểm tra xem địa chỉ IP của nó có khớp địa chỉ IP đích trong gói ARP không. Bên khớp gửi về host truy vấn gói phản hồi ARP với ánh xạ mong muốn. Host truy vấn 222.222.222.220 có thể cập nhật bảng ARP và gửi datagram IP, đóng gói trong khung dữ liệu tầng liên kết có địa chỉ MAC đích là của host hoặc Router đã phản hồi truy vấn ARP trước đó.

![Hình 6.18](images/fig_6_18.png)

*Hình 6.18 ♦ Bảng ARP có thể có trong 222.222.222.220*

| Địa chỉ IP | Địa chỉ MAC | TTL |
| :--- | :--- | :--- |
| 222.222.222.221 | 88-B2-2F-54-1A-0F | 13:45:00 |
| 222.222.222.223 | 5C-66-AB-90-75-B1 | 13:52:00 |

Có vài điều thú vị về giao thức ARP. Thứ nhất, gói truy vấn ARP được gửi trong khung quảng bá, còn gói phản hồi ARP trong khung chuẩn. Trước khi đọc tiếp bạn nên nghĩ vì sao. Thứ hai, ARP là cắm-là-chạy (plug-and-play); bảng ARP được xây tự động — không cần quản trị viên cấu hình. Nếu host ngắt kết nối khỏi mạng con, mục của nó cuối cùng bị xóa khỏi bảng ARP của các host khác trên mạng con.

Sinh viên thường thắc mắc ARP là giao thức tầng liên kết hay tầng mạng. Như ta thấy, gói ARP được đóng gói trong khung tầng liên kết và về kiến trúc nằm trên tầng liên kết. Tuy nhiên gói ARP có trường chứa địa chỉ tầng liên kết nên có thể coi là giao thức tầng liên kết, nhưng cũng chứa địa chỉ tầng mạng nên cũng có thể coi là giao thức tầng mạng. Cuối cùng ARP có lẽ nên xem là giao thức nằm ở biên giới tầng liên kết và tầng mạng — không khớp gọn với ngăn xếp giao thức phân tầng đơn giản ở Chương 1. Thực tế giao thức phức tạp như vậy!

### Gửi datagram ra ngoài mạng con

Giờ đã rõ ARP hoạt động khi host gửi datagram tới host khác trên cùng mạng con. Hãy xét tình huống phức tạp hơn: host trên mạng con muốn gửi datagram tầng mạng tới host ngoài mạng con (tức qua Router sang mạng con khác). Thảo luận trong bối cảnh Hình 6.19, mạng đơn giản gồm hai mạng con nối bởi Router.

Có vài điều đáng chú ý về Hình 6.19. Mỗi host có đúng một địa chỉ IP và một bộ thích nghi. Như đã bàn ở Chương 4, Router có địa chỉ IP cho mỗi giao diện. Với mỗi giao diện Router còn có mô-đun ARP (trong Router) và một bộ thích nghi. Router ở Hình 6.19 có hai giao diện nên có hai địa chỉ IP, hai mô-đun ARP và hai bộ thích nghi. Tất nhiên mỗi bộ thích nghi trong mạng có địa chỉ MAC riêng.

![Hình 6.19](images/fig_6_19.png)

*Hình 6.19 ♦ Hai mạng con nối bởi một Router*

IP:111.111.111.110

IP:111.111.111.111

IP:111.111.111.112

IP:222.222.222.221

IP:222.222.222.222

74-29-9C-E8-FF-55

CC-49-DE-D0-AB-7D

E6-E9-00-17-BB-4B

1A-23-F9-CD-06-9B

IP:222.222.222.220

88-B2-2F-54-1A-0F

49-BD-D2-C7-56-2A

Lưu ý Mạng con 1 có địa chỉ mạng 111.111.111/24 và Mạng con 2 có 222.222.222/24. Vì vậy mọi giao diện nối Mạng con 1 có địa chỉ dạng 111.111.111.xxx và mọi giao diện nối Mạng con 2 có dạng 222.222.222.xxx.

Giờ xét host trên Mạng con 1 gửi datagram tới host trên Mạng con 2. Cụ thể giả sử host 111.111.111.111 muốn gửi datagram IP tới host 222.222.222.222. Host gửi đưa datagram cho bộ thích nghi như thường. Nhưng host gửi cũng phải chỉ cho bộ thích nghi địa chỉ MAC đích thích hợp. Bộ thích nghi nên dùng địa chỉ MAC nào? Có thể đoán địa chỉ MAC thích hợp là của bộ thích nghi host 222.222.222.222, tức 49-BD-D2-C7-56-2A. Phỏng đoán này sai! Nếu bộ thích nghi gửi dùng địa chỉ MAC đó, không bộ thích nghi nào trên Mạng con 1 đưa datagram IP lên tầng mạng, vì địa chỉ đích khung không khớp địa chỉ MAC của bộ thích nghi nào trên Mạng con 1. Datagram coi như chết và “lên thiên đường datagram”.

Nhìn kỹ Hình 6.19, để datagram đi từ 111.111.111.111 tới host trên Mạng con 2, datagram trước hết phải gửi tới giao diện Router 111.111.111.110 — địa chỉ IP của Router bước nhảy đầu trên đường tới đích cuối. Vì vậy địa chỉ MAC thích hợp cho khung là địa chỉ bộ thích nghi giao diện Router 111.111.111.110, tức E6-E9-00-17-BB-4B. Host gửi lấy địa chỉ MAC cho 111.111.111.110 như thế nào? Bằng ARP! Một khi bộ thích nghi gửi có MAC này, nó tạo khung (chứa datagram địa chỉ 222.222.222.222) và gửi khung vào Mạng con 1. Bộ thích nghi Router trên Mạng con 1 thấy khung tầng liên kết gửi cho nó nên đưa khung lên tầng mạng Router. Datagram IP đã tới Router từ host nguồn — nhưng chưa xong. Ta vẫn phải chuyển datagram từ Router tới đích. Router xác định giao diện đúng để chuyển tiếp datagram — như Mục 4, bằng cách tra bảng chuyển tiếp trong Router. Bảng chuyển tiếp báo datagram được chuyển tiếp qua giao diện Router 222.222.222.220. Giao diện này đưa datagram cho bộ thích nghi, đóng gói datagram trong khung mới và gửi khung vào Mạng con 2. Lần này địa chỉ MAC đích khung đúng là MAC của đích cuối. Router lấy địa chỉ MAC đích đó như thế nào? Từ ARP! ARP cho Ethernet được định nghĩa trong RFC 826. Giới thiệu hay về ARP có trong hướng dẫn TCP/IP, RFC 1180. Ta sẽ đi sâu ARP trong bài tập cuối chương.

## 6.4.2 Ethernet

Ethernet gần như đã chiếm toàn bộ thị trường LAN có dây. Trong thập niên 1980 và đầu 1990, Ethernet đối mặt nhiều thách thức từ công nghệ LAN khác, gồm token ring, FDDI và ATM. Một số công nghệ đó chiếm một phần thị trường LAN vài năm. Nhưng từ khi phát minh giữa thập niên 1970, Ethernet tiếp tục tiến hóa và giữ vị thế thống trị. Hôm nay Ethernet là công nghệ LAN có dây phổ biến nhất và có lẽ sẽ giữ vậy trong tương lai gần. Có thể nói Ethernet với LAN cục bộ như Internet với mạng toàn cầu.

Có nhiều lý do thành công của Ethernet. Thứ nhất, Ethernet là LAN tốc độ cao được triển khai rộng đầu tiên. Vì triển khai sớm, quản trị mạng quen thuộc với Ethernet — ưu điểm và hạn chế — và ngần ngại chuyển sang công nghệ LAN khác. Thứ hai, token ring, FDDI và ATM phức tạp và đắt hơn Ethernet, càng làm chùn bước chuyển đổi. Thứ ba, lý do thuyết phục nhất chuyển sang LAN khác (FDDI hoặc ATM) thường là tốc độ cao hơn; nhưng Ethernet luôn đáp trả, ra phiên bản cùng hoặc cao hơn tốc độ. Ethernet chuyển mạch được giới thiệu đầu thập niên 1990, tăng thêm tốc độ hiệu dụng. Cuối cùng vì Ethernet phổ biến, phần cứng Ethernet (đặc biệt bộ thích nghi và Switch) thành hàng hóa và rẻ đáng kể.

Ethernet LAN gốc được Bob Metcalfe và David Boggs phát minh giữa thập niên 1970. Ethernet gốc dùng bus đồng trục nối các nút. Topology bus cho Ethernet thực tế tồn tại suốt thập niên 1980 đến giữa 1990. Ethernet topology bus là LAN quảng bá — mọi khung truyền đi tới và được xử lý bởi mọi bộ thích nghi trên bus. Như ta đã đề cập giao thức truy cập đa truy cập CSMA/CD của Ethernet với lùi lại theo cấp số nhị phân ở Mục 6.3.2.

Cuối thập niên 1990, hầu hết công ty và trường đại học thay LAN bằng Ethernet topology sao dùng hub. Trong cài đặt đó host (và Router) nối trực tiếp hub bằng dây đồng xoắn đôi. Hub là thiết bị tầng vật lý xử lý từng bit chứ không phải khung. Khi bit (biểu diễn 0 hoặc 1) tới từ một giao diện, hub tái tạo bit, tăng cường năng lượng và truyền bit lên mọi giao diện khác. Vì vậy Ethernet topology sao dùng hub cũng là LAN quảng bá — hub nhận bit từ một giao diện thì gửi bản sao mọi giao diện khác. Đặc biệt nếu hub nhận khung từ hai giao diện cùng lúc sẽ xảy ra va chạm và nút tạo khung phải truyền lại.

Đầu thập niên 2000 Ethernet có thêm một bước tiến hóa lớn. Cài đặt Ethernet vẫn dùng topology sao nhưng hub ở trung tâm được thay bằng Switch. Ta sẽ đi sâu Ethernet chuyển mạch sau trong chương. Hiện chỉ nói Switch không chỉ “không va chạm” mà còn là bộ chuyển mạch gói tin store-and-forward đích thực; khác Router hoạt động tới tầng 3, Switch chỉ tới tầng 2.

### Cấu trúc khung Ethernet

Ta học nhiều về Ethernet bằng cách xem khung Ethernet ở Hình 6.20. Để có ngữ cảnh cụ thể, xét gửi datagram IP từ host tới host khác, cả hai trên cùng LAN Ethernet (ví dụ LAN Ethernet ở Hình 6.17). (Dù tải trọng khung Ethernet là datagram IP, khung Ethernet có thể mang gói tin tầng mạng khác.) Gọi bộ thích nghi gửi A có MAC AA-AA-AA-AA-AA-AA và bộ thích nghi nhận B có MAC BB-BB-BB-BB-BB-BB. Bộ thích nghi gửi đóng gói datagram IP trong khung Ethernet và đưa khung xuống tầng vật lý. Bộ thích nghi nhận nhận khung từ tầng vật lý, trích datagram IP và đưa lên tầng mạng. Trong ngữ cảnh này hãy xem sáu trường của khung Ethernet ở Hình 6.20.

- **Trường dữ liệu (46 đến 1.500 byte).** Trường này mang datagram IP. Đơn vị truyền tối đa (maximum transmission unit, MTU) của Ethernet là 1.500 byte. Nếu datagram IP vượt 1.500 byte, host phải phân mảnh datagram như Mục 4.3.2. Kích thước tối thiểu trường dữ liệu là 46 byte. Nếu datagram IP nhỏ hơn 46 byte, trường dữ liệu phải được “đệm” đủ 46 byte. Khi đệm, dữ liệu đưa lên tầng mạng gồm cả phần đệm và datagram IP. Tầng mạng dùng trường độ dài trong tiêu đề datagram IP để bỏ phần đệm.

- **Địa chỉ đích (6 byte).** Trường này chứa địa chỉ MAC bộ thích nghi đích BB-BB-BB-BB-BB-BB. Khi B nhận khung Ethernet có địa chỉ đích là BB-BB-BB-BB-BB-BB hoặc địa chỉ quảng bá MAC, B đưa nội dung trường dữ liệu khung lên tầng mạng; nếu nhận khung có địa chỉ MAC khác, B hủy khung.

- **Địa chỉ nguồn (6 byte).** Trường này chứa địa chỉ MAC bộ thích nghi truyền khung lên LAN, trong ví dụ AA-AA-AA-AA-AA-AA.

- **Trường loại (2 byte).** Trường loại cho phép Ethernet ghép kênh (multiplex) nhiều giao thức tầng mạng. Host có thể dùng giao thức tầng mạng khác IP; một host có thể hỗ trợ nhiều giao thức tầng mạng cho ứng dụng khác nhau. Vì vậy khi khung Ethernet tới B, B cần biết ghép kênh ngược (demultiplex) nội dung trường dữ liệu lên giao thức tầng mạng nào. IP và giao thức tầng mạng khác (ví dụ Novell IPX hoặc AppleTalk) mỗi loại có số loại (type number) chuẩn. Giao thức ARP (mục trước) cũng có số loại riêng; nếu khung đến chứa gói ARP (trường loại 0806 hex), gói ARP được demultiplex lên giao thức ARP. Trường loại tương tự trường giao thức trong datagram tầng mạng và trường số cổng trong phân đoạn tầng vận chuyển; tất cả giúp gắn giao thức một tầng với giao thức tầng trên.

![Hình 6.20](images/fig_6_20.png)

*Hình 6.20 ♦ Cấu trúc khung Ethernet*

Preamble

CRC

Dest. address

Source address

Type

Data

- **Kiểm tra dư vòng (cyclic redundancy check, CRC) (4 byte).** Như Mục 6.2.3, CRC cho phép bộ thích nghi nhận B phát hiện lỗi bit trong khung.

- **Preamble (8 byte).** Khung Ethernet bắt đầu bằng trường preamble 8 byte. Bảy byte đầu preamble có giá trị 10101010; byte cuối là 10101011. Bảy byte đầu “đánh thức” bộ thích nghi nhận và đồng bộ đồng hồ với đồng hồ bên gửi. Vì sao đồng hồ lệch nhau? Bộ thích nghi A truyền khung ở 10 Mbps, 100 Mbps hoặc 1 Gbps tùy loại LAN Ethernet, nhưng không bao giờ đúng tuyệt đối tốc độ mục tiêu; luôn có trôi so với tốc độ mục tiêu mà bộ thích nghi khác trên LAN không biết trước. Bộ thích nghi nhận có thể khóa vào đồng hồ của A bằng cách khóa vào các bit trong bảy byte đầu preamble. Hai bit cuối byte thứ tám preamble (hai bit 1 liên tiếp đầu tiên) báo cho B phần “quan trọng” sắp tới.

Mọi công nghệ Ethernet cung cấp dịch vụ không kết nối cho tầng mạng. Tức khi bộ thích nghi A muốn gửi datagram tới B, A đóng gói datagram trong khung Ethernet và gửi khung vào LAN mà không bắt tay trước với B. Dịch vụ không kết nối tầng 2 này tương tự dịch vụ datagram tầng 3 của IP và dịch vụ không kết nối tầng 4 của UDP.

Công nghệ Ethernet cung cấp dịch vụ không tin cậy cho tầng mạng. Cụ thể khi B nhận khung từ A, B chạy CRC nhưng không gửi xác nhận khi khung qua CRC cũng không gửi phủ định khi khung không qua CRC. Khung không qua CRC thì B hủy. Vì vậy A không biết khung đã tới B và qua CRC chưa. Thiếu truyền tải tin cậy ở tầng liên kết giúp Ethernet đơn giản và rẻ. Nhưng luồng datagram đưa lên tầng mạng có thể có khoảng trống.

Nếu có khoảng trống do khung Ethernet bị hủy, ứng dụng trên Host B có thấy khoảng trống không? Như Chương 3, phụ thuộc ứng dụng dùng UDP hay TCP. UDP thì ứng dụng ở Host B thấy khoảng trống. TCP thì TCP ở Host B không xác nhận dữ liệu trong khung bị hủy, khiến TCP ở Host A truyền lại. Khi TCP truyền lại, dữ liệu cuối cùng trở lại bộ thích nghi Ethernet nơi khung bị hủy. Theo nghĩa này Ethernet có truyền lại dữ liệu, dù Ethernet không biết đang truyền datagram hoàn toàn mới hay datagram chứa dữ liệu đã truyền ít nhất một lần.

### Các công nghệ Ethernet

Ở trên ta nói Ethernet như một chuẩn giao thức duy nhất. Thực tế Ethernet có nhiều biến thể với tên viết tắt khó nhớ như 10BASE-T, 10BASE-2, 100BASE-T, 1000BASE-LX,

> **BOB METCALFE VÀ ETHERNET (BOB METCALFE AND ETHERNET)**
>
> Là nghiên cứu sinh tại Đại học Harvard đầu thập niên 1970, Bob Metcalfe làm việc trên ARPAnet tại MIT. Trong quá trình học ông tiếp xúc công trình của Abramson về ALOHA và giao thức truy cập ngẫu nhiên. Sau khi hoàn thành tiến sĩ và trước khi vào Xerox Palo Alto Research Center (Xerox PARC), ông thăm Abramson và đồng nghiệp Đại học Hawaii ba tháng, xem trực tiếp ALOHAnet. Tại Xerox PARC, Metcalfe tiếp xúc máy Alto — tiền thân máy tính cá nhân thập niên 1980. Metcalfe thấy nhu cầu nối mạng các máy này với chi phí thấp. Với kiến thức về ARPAnet, ALOHAnet và giao thức truy cập ngẫu nhiên, Metcalfe cùng David Boggs phát minh Ethernet. Ethernet gốc của Metcalfe và Boggs chạy 2,94 Mbps và nối tới 256 host cách tối đa một dặm. Họ thành công khiến hầu hết nhà nghiên cứu tại Xerox PARC giao tiếp qua máy Alto. Metcalfe sau đó liên minh Xerox, Digital và Intel thiết lập Ethernet chuẩn 10 Mbps, được IEEE phê chuẩn. Xerox không mấy quan tâm thương mại hóa Ethernet. Năm 1979 Metcalfe thành lập 3Com phát triển và thương mại hóa công nghệ mạng, gồm Ethernet. 3Com phát triển và bán card Ethernet đầu thập niên 1980 cho IBM PC vô cùng phổ biến.
>
> **Lược sử tình huống (CASE HISTORY)**

10GBASE-T và 40GBASE-T. Nhiều công nghệ Ethernet khác đã được chuẩn hóa qua các năm bởi nhóm làm việc IEEE 802.3 CSMA/CD (Ethernet) [IEEE 802.3 2020]. Các tên viết tắt này có vẻ rối nhưng thực ra khá có trật tự. Phần đầu chỉ tốc độ chuẩn: 10, 100, 1000, 10G tương ứng 10 Megabit/giây, 100 Megabit, Gigabit, 10 Gigabit và 40 Gigabit Ethernet. “BASE” là baseband Ethernet — phương tiện vật lý chỉ mang lưu lượng Ethernet; hầu hết chuẩn 802.3 là baseband. Phần cuối chỉ phương tiện vật lý; Ethernet vừa là đặc tả tầng liên kết vừa tầng vật lý, chạy trên đồng trục, dây đồng, sợi quang. Thường “T” là dây đồng xoắn đôi. Ban đầu Ethernet được hình dung là một đoạn cáp đồng trục. Chuẩn 10BASE-2 và 10BASE-5 đầu chỉ định Ethernet 10 Mbps trên hai loại cáp đồng trục, mỗi loại giới hạn 500 mét. Đường dài hơn dùng repeater — thiết bị tầng vật lý nhận tín hiệu đầu vào và tái tạo đầu ra. Cáp đồng trục phù hợp với Ethernet như môi trường quảng bá — mọi khung một giao diện truyền được mọi giao diện khác nhận, và CSMA/CD giải quyết bài toán truy cập đa truy cập. Nút chỉ cắm vào cáp là có LAN!

Ethernet đã qua nhiều bước tiến hóa; Ethernet hôm nay rất khác thiết kế bus ban đầu dùng cáp đồng trục. Hầu hết cài đặt hiện nay nút nối Switch qua đoạn điểm–điểm dây đồng xoắn đôi hoặc sợi quang, như Hình 6.15–6.17. Giữa thập niên 1990 Ethernet được chuẩn hóa ở 100 Mbps, gấp 10 lần 10 Mbps. Giao thức MAC và định dạng khung Ethernet gốc được giữ, nhưng định nghĩa tầng vật lý tốc độ cao hơn cho dây đồng (100BASE-T) và sợi (100BASE-FX, 100BASE-SX, 100BASE-BX). Hình 6.21 cho thấy các chuẩn khác nhau và giao thức MAC và định dạng khung Ethernet chung.

![Hình 6.21](images/fig_6_21.png)

*Hình 6.21 ♦ Chuẩn Ethernet 100 Mbps: tầng liên kết chung, nhiều tầng vật lý*

Ứng dụng

Vận chuyển

Mạng

Liên kết

Vật lý

100BASE-TX

100BASE-T4

100BASE-T2

Giao thức MAC và định dạng khung

100BASE-SX

100BASE-FX

100BASE-BX

Ethernet 100 Mbps giới hạn khoảng 100 mét trên dây xoắn đôi và vài kilômét trên sợi, cho phép Switch Ethernet ở các tòa nhà khác nhau được nối. Gigabit Ethernet mở rộng chuẩn Ethernet 10 Mbps và 100 Mbps rất thành công. Với tốc độ dữ liệu thô 40.000 Mbps, 40 Gigabit Ethernet duy trì tương thích đầy đủ với cơ sở thiết bị Ethernet đã cài đặt khổng lồ. Chuẩn Gigabit Ethernet, IEEE 802.3z, làm các việc sau:

- Dùng định dạng khung Ethernet chuẩn (Hình 6.20) và tương thích ngược với 10BASE-T và 100BASE-T, dễ tích hợp với thiết bị Ethernet hiện có.

- Hỗ trợ liên kết điểm–điểm và kênh quảng bá dùng chung. Liên kết điểm–điểm dùng Switch, kênh quảng bá dùng hub như trên. Trong thuật ngữ Gigabit Ethernet, hub gọi là buffered distributor.

- Dùng CSMA/CD cho kênh quảng bá dùng chung. Để hiệu quả chấp nhận được, khoảng cách tối đa giữa nút phải bị hạn chế chặt.

- Cho phép toàn song công (full-duplex) ở 40 Gbps hai chiều trên kênh điểm–điểm.

Ban đầu chạy trên sợi quang, Gigabit Ethernet giờ chạy được trên cáp UTP hạng 5 (1000BASE-T và 10GBASE-T).

Kết thúc phần Ethernet bằng câu hỏi có thể đã khiến bạn băn khoăn. Thời topology bus và sao dùng hub, Ethernet rõ là liên kết quảng bá (Mục 6.3) với va chạm khung khi nút truyền đồng thời. Để xử lý va chạm, chuẩn Ethernet gồm CSMA/CD, đặc biệt hiệu quả cho LAN quảng bá có dây vùng địa lý nhỏ. Nhưng nếu Ethernet phổ biến hôm nay là topology sao dùng Switch, chuyển mạch gói tin store-and-forward, có còn cần giao thức MAC Ethernet? Như ta sẽ thấy, Switch điều phối truyền và không bao giờ chuyển tiếp hơn một khung lên cùng giao diện cùng lúc. Switch hiện đại toàn song công — Switch và nút có thể gửi khung cho nhau đồng thời không nhiễu. Tức trong LAN Ethernet dùng Switch không có va chạm, và không cần giao thức MAC! Ethernet hôm nay rất khác Ethernet gốc của Metcalfe và Boggs hơn 40 năm trước — tốc độ tăng ba bậc độ lớn, khung mang trên nhiều phương tiện, Ethernet chuyển mạch thống trị, thậm chí giao thức MAC thường không cần. Vậy có còn là Ethernet? Câu trả lời dĩ nhiên là “có, theo định nghĩa.” Thú vị là qua mọi thay đổi, có một hằng số bền vững gần 30 năm không đổi — định dạng khung Ethernet. Có lẽ đây mới là trung tâm vượt thời gian của chuẩn Ethernet.

## 6.4.3 Switch tầng liên kết

Đến giờ ta cố ý nói mơ hồ Switch thực sự làm gì và hoạt động thế nào. Vai trò Switch là nhận khung dữ liệu tầng liên kết đến và chuyển tiếp lên liên kết đi; ta sẽ nghiên cứu chức năng chuyển tiếp chi tiết trong mục này. Ta sẽ thấy Switch trong suốt với host và Router trên mạng con; host/Router gửi khung tới host/Router khác (không gửi tới Switch) và đưa khung vào LAN, không biết Switch sẽ nhận và chuyển tiếp. Tốc độ khung đến một giao diện ra của Switch có thể tạm thời vượt dung lượng liên kết giao diện đó. Để xử lý, giao diện ra Switch có bộ đệm, tương tự giao diện ra Router có bộ đệm cho datagram. Giờ xem kỹ hơn cách Switch hoạt động.

### Chuyển tiếp và lọc

Lọc là chức năng Switch quyết định khung có nên chuyển tiếp ra giao diện nào hay bị hủy. Chuyển tiếp là chức năng xác định giao diện đích rồi đưa khung tới các giao diện đó. Lọc và chuyển tiếp Switch dùng bảng Switch. Bảng Switch chứa mục cho một phần, không nhất thiết tất cả, host và Router trên LAN. Một mục gồm (1) địa chỉ MAC, (2) giao diện Switch dẫn tới địa chỉ MAC đó, và (3) thời điểm mục được đưa vào bảng. Ví dụ bảng Switch cho Switch trên cùng ở Hình 6.15 ở Hình 6.22.

![Hình 6.22](images/fig_6_22.png)

*Hình 6.22 ♦ Một phần bảng Switch cho Switch trên cùng ở Hình 6.15*

| Địa chỉ | Giao diện | Thời gian |
| :--- | :--- | :--- |
| 62-FE-F7-11-89-A3 | 1 | 9:32 |
| 7C-BA-B2-B4-91-10 | 3 | 9:36 |
| .... | .... | .... |

Mô tả chuyển tiếp khung có vẻ giống chuyển tiếp datagram ở Chương 4. Ở Mục 4.4 về chuyển tiếp tổng quát, ta biết nhiều bộ chuyển mạch gói tin hiện đại cấu hình chuyển tiếp theo địa chỉ MAC đích tầng 2 (hoạt động như Switch tầng 2) hoặc địa chỉ IP đích tầng 3 (hoạt động như Router tầng 3). Tuy nhiên ta nhấn mạnh: Switch chuyển gói tin theo địa chỉ MAC chứ không theo địa chỉ IP. Ta cũng thấy bảng Switch truyền thống (không phải ngữ cảnh SDN) được xây rất khác bảng chuyển tiếp Router.

Để hiểu lọc và chuyển tiếp Switch, giả sử khung có địa chỉ đích DD-DD-DD-DD-DD-DD tới Switch ở giao diện x. Switch tra bảng bằng MAC DD-DD-DD-DD-DD-DD. Ba trường hợp:

- Không có mục cho DD-DD-DD-DD-DD-DD. Switch chuyển tiếp bản sao khung tới bộ đệm đầu ra của mọi giao diện trừ x. Tức không có mục đích thì Switch quảng bá khung.

- Có mục gắn DD-DD-DD-DD-DD-DD với giao diện x. Khung đến từ đoạn LAN chứa bộ thích nghi DD-DD-DD-DD-DD-DD. Không cần chuyển khung ra giao diện khác; Switch lọc bằng cách hủy khung.

- Có mục gắn DD-DD-DD-DD-DD-DD với giao diện y≠x. Khung cần chuyển tới đoạn LAN gắn giao diện y. Switch chuyển tiếp bằng cách đưa khung vào bộ đệm đầu ra trước giao diện y.

Áp dụng quy tắc cho Switch trên cùng ở Hình 6.15 và bảng Hình 6.22. Giả sử khung đích 62-FE-F7-11-89-A3 đến từ giao diện 1. Switch thấy đích ở đoạn LAN giao diện 1 (Kỹ thuật điện). Khung đã quảng bá trên đoạn chứa đích; Switch lọc (hủy) khung. Giả sử khung cùng địa chỉ đích đến từ giao diện 2. Switch thấy đích hướng giao diện 1; chuyển tiếp khung vào bộ đệm trước giao diện 1. Khi bảng Switch đầy đủ và chính xác, Switch chuyển khung tới đích mà không quảng bá. Theo nghĩa này Switch “thông minh” hơn hub. Nhưng bảng Switch được cấu hình ban đầu thế nào? Có giao thức định tuyến tầng liên kết tương đương? Hay quản trị viên phải cấu hình tay bảng Switch?

### Tự học (Self-Learning)

Switch có tính chất tuyệt vời (đặc biệt với quản trị viên đã quá tải): bảng được xây tự động, động, tự chủ — không cần quản trị viên hay giao thức cấu hình. Tức Switch tự học, bằng cách:

1. Bảng Switch ban đầu rỗng.

2. Với mỗi khung đến trên một giao diện, Switch lưu vào bảng (1) địa chỉ MAC trong trường địa chỉ nguồn khung, (2) giao diện khung đến, và (3) thời gian hiện tại. Như vậy Switch ghi đoạn LAN nơi bên gửi ở. Nếu mọi host trên LAN cuối cùng gửi khung, mọi host được ghi trong bảng.

3. Switch xóa địa chỉ trong bảng nếu sau một khoảng thời gian không có khung nào với địa chỉ đó làm nguồn (thời gian lão hóa). Nếu PC được thay bằng PC khác (bộ thích nghi khác), MAC PC cũ cuối cùng bị xóa khỏi bảng Switch.

Minh họa tự học cho Switch trên cùng ở Hình 6.15 và bảng Hình 6.22. Giả sử lúc 9:39 khung nguồn 01-12-23-34-45-56 đến từ giao diện 2. Địa chỉ chưa có trong bảng. Switch thêm mục mới như Hình 6.23. Tiếp tục: thời gian lão hóa 60 phút, không có khung nguồn 62-FE-F7-11-89-A3 từ 9:32 đến 10:32. Lúc 10:32 Switch xóa địa chỉ khỏi bảng.

![Hình 6.23](images/fig_6_23.png)

*Hình 6.23 ♦ Switch học vị trí bộ thích nghi có địa chỉ 01-12-23-34-45-56*

| Địa chỉ | Giao diện | Thời gian |
| :--- | :--- | :--- |
| 01-12-23-34-45-56 | 2 | 9:39 |
| 62-FE-F7-11-89-A3 | 1 | 9:32 |
| 7C-BA-B2-B4-91-10 | 3 | 9:36 |
| .... | .... | .... |

Switch là thiết bị cắm-là-chạy vì không cần quản trị viên hay người dùng can thiệp. Quản trị viên cài Switch chỉ cần nối các đoạn LAN vào giao diện Switch; không cần cấu hình bảng Switch lúc cài hay khi host rời đoạn LAN. Switch cũng toàn song công — mọi giao diện Switch có thể vừa gửi vừa nhận cùng lúc.

### Tính chất chuyển mạch tầng liên kết

Sau khi mô tả hoạt động cơ bản Switch tầng liên kết, xét đặc điểm và tính chất. Có vài ưu điểm dùng Switch thay vì liên kết quảng bá như bus hoặc topology sao dùng hub:

- **Loại bỏ va chạm.** Trong LAN xây từ Switch (không có hub), không lãng phí băng thông do va chạm! Switch đệm khung và không bao giờ truyền hơn một khung trên một đoạn cùng lúc. Như Router, thông lượng tổng tối đa của Switch bằng tổng tốc độ các giao diện. Switch cải thiện hiệu năng đáng kể so với LAN liên kết quảng bá.

- **Liên kết không đồng nhất.** Vì Switch tách một liên kết khỏi liên kết khác, các liên kết khác nhau trong LAN có thể chạy tốc độ và phương tiện khác nhau. Ví dụ Switch trên cùng Hình 6.15 có thể có ba liên kết đồng 1000BASE-T 1 Gbps, hai liên kết sợi 100BASE-FX 100 Mbps và một liên kết đồng 100BASE-T 100 Mbps. Switch lý tưởng để trộn thiết bị cũ và mới.

- **Quản trị.** Ngoài bảo mật tăng (xem hộp Tập trung bảo mật), Switch cũng dễ quản trị mạng. Ví dụ bộ thích nghi hỏng liên tục gửi khung Ethernet (jabbering adapter), Switch phát hiện và ngắt nội bộ bộ thích nghi hỏng; quản trị viên không cần dậy đi làm sửa. Tương tự, cáp đứt chỉ ngắt host dùng cáp đứt nối Switch. Thời cáp đồng trục, nhiều quản trị viên mất giờ “đi dọc đường” (hay “bò sàn”) tìm chỗ cáp đứt làm sập cả mạng. Switch còn thu thập thống kê dùng băng thông, tỷ lệ va chạm, loại lưu lượng cho quản trị viên — hỗ trợ gỡ lỗi, sửa chữa và lập kế hoạch LAN. Nghiên cứu đang mở rộng chức năng quản trị trên LAN Ethernet trong triển khai thử [Casado 2007; Koponen 2011].

### Switch so với Router

Như Chương 4, Router là bộ chuyển mạch gói tin store-and-forward chuyển gói tin bằng địa chỉ tầng mạng. Switch cũng là bộ chuyển mạch store-and-forward nhưng khác Router cơ bản ở chỗ chuyển gói tin bằng địa chỉ MAC. Router là bộ chuyển mạch gói tin tầng 3, Switch là tầng 2. Tuy nhiên Mục 4.4: Switch hiện đại dùng thao tác “khớp cộng hành động” có thể chuyển khung tầng 2 theo MAC đích và datagram tầng 3 theo IP đích. Switch dùng chuẩn OpenFlow có thể chuyển tiếp tổng quát theo bất kỳ mười một trường tiêu đề khung, datagram và tầng vận chuyển.

Dù Switch và Router khác nhau căn bản, quản trị viên thường phải chọn giữa chúng khi lắp thiết bị nối mạng. Với mạng Hình 6.15, quản trị viên cũng có thể dùng Router thay Switch nối LAN khoa, máy chủ và Router cổng Internet. Router cho phép giao tiếp liên khoa không tạo va chạm. Cả Switch và Router đều là ứng viên; ưu nhược điểm?

> **Ngửi LAN chuyển mạch: đầu độc Switch (SNIFFING A SWITCHED LAN: SWITCH POISONING)**
>
> Khi host nối Switch, thường chỉ nhận khung gửi cho nó. Xét LAN chuyển mạch Hình 6.17. Khi host A gửi khung tới host B và bảng Switch có mục cho B, Switch chỉ chuyển khung tới B. Nếu host C chạy sniffer, C không ngửi được khung A–B. Trong LAN chuyển mạch (khác môi trường quảng bá như LAN 802.11 hay Ethernet dùng hub), kẻ tấn công khó ngửi khung hơn. Tuy nhiên vì Switch quảng bá khung có địa chỉ đích không có trong bảng Switch, sniffer ở C vẫn ngửi được một số khung không dành cho C. Sniffer còn ngửi mọi khung quảng bá Ethernet đích FF-FF-FF-FF-FF-FF. Tấn công nổi tiếng gọi đầu độc Switch: gửi hàng tấn gói tin với rất nhiều địa chỉ MAC nguồn giả, làm đầy bảng Switch bằng mục giả, không chỗ cho MAC host hợp lệ. Switch quảng bá hầu hết khung và sniffer thu được [Skoudis 2006]. Tấn công phức tạp ngay cả với kẻ tấn công tinh vi; Switch ít dễ bị ngửi hơn hub và LAN không dây.
>
> **Tập trung bảo mật (FOCUS ON SECURITY)**

Xét ưu điểm và nhược điểm Switch. Như trên, Switch cắm-là-chạy — điều quản trị viên trên thế giới trân trọng. Switch còn có tốc độ lọc và chuyển tiếp tương đối cao — Hình 6.24 cho thấy Switch chỉ xử lý khung tới tầng 2, Router phải tới tầng 3. Mặt khác, để tránh khung quảng bá quay vòng, topology hoạt động của mạng chuyển mạch bị giới hạn cây khung (spanning tree). Mạng chuyển mạch lớn cần bảng ARP lớn trên host và Router và sinh lưu lượng và xử lý ARP đáng kể. Switch dễ bị bão quảng bá — một host gửi không ngừng khung quảng bá Ethernet thì Switch chuyển tiếp tất cả và cả mạng sụp.

Xét Router. Vì địa chỉ mạng thường phân cấp (không phẳng như MAC), gói tin thường không quay vòng qua Router dù mạng có đường dư thừa (trừ khi bảng Router cấu hình sai; như Chương 4 IP dùng trường tiêu đề datagram giới hạn quay vòng). Gói tin không bị giới hạn cây khung và có thể dùng đường tốt nhất giữa nguồn và đích. Router không bị giới hạn spanning tree nên Internet xây với topology phong phú, gồm nhiều liên kết hoạt động giữa châu Âu và Bắc Mỹ. Router còn cung cấp bảo vệ tường lửa (firewall) chống bão quảng bá tầng 2. Nhược điểm đáng kể nhất Router: không cắm-là-chạy — Router và host nối vào cần cấu hình địa chỉ IP. Router thường có thời gian xử lý mỗi gói tin lớn hơn Switch vì phải xử lý tới trường tầng 3. Cuối cùng có hai cách phát âm “router” — “rootor” hoặc “rowter” — và người ta tranh cãi mất thời gian [Perlman 1999].

Tóm ưu nhược (Bảng 6.1), mạng tổ chức (trường đại học hoặc khuôn viên công ty) nên dùng Switch hay Router khi nào? Mạng nhỏ vài trăm host với vài đoạn LAN: Switch đủ — cô lập lưu lượng, tăng thông lượng tổng mà không cấu hình IP. Mạng lớn hàng nghìn host thường có Router trong mạng (cùng Switch). Router cô lập lưu lượng mạnh hơn, kiểm soát bão quảng bá, dùng đường “thông minh” hơn giữa host. Thảo luận thêm ưu nhược mạng chuyển mạch so với định tuyến và mở rộng công nghệ LAN chuyển mạch hai bậc độ lượng số host so với Ethernet hôm nay: [Meyers 2004; Kim 2008].

![Hình 6.24](images/fig_6_24.png)

*Hình 6.24 ♦ Xử lý gói tin trong Switch, Router và host*

Host

Ứng dụng

Host

Vận chuyển

Mạng

Liên kết

Vật lý

Liên kết

Vật lý

Mạng

Switch

Router

Liên kết

Vật lý

Ứng dụng

Vận chuyển

Mạng

Liên kết

Vật lý

**Bảng 6.1 ♦ So sánh đặc trưng điển hình của thiết bị nối mạng phổ biến**

| | Hub | Router | Switch |
| :--- | :--- | :--- | :--- |
| Cô lập lưu lượng | Không | Có | Có |
| Cắm-là-chạy | Có | Không | Có |
| Định tuyến tối ưu | Không | Có | Không |

## 6.4.4 Mạng cục bộ ảo (Virtual Local Area Networks, VLANs)

Trong thảo luận Hình 6.15, ta lưu ý LAN tổ chức hiện đại thường cấu hình phân cấp, mỗi nhóm công việc (khoa) có LAN chuyển mạch riêng nối với LAN nhóm khác qua hệ thống Switch. Cấu hình đó hoạt động tốt trong thế giới lý tưởng, nhưng thực tế xa lý tưởng. Ba nhược điểm của cấu hình Hình 6.15:

- **Thiếu cô lập lưu lượng.** Dù phân cấp gom lưu lượng nhóm trong một Switch, lưu lượng quảng bá (khung mang ARP và DHCP hoặc khung có đích chưa được Switch tự học biết) vẫn phải đi khắp mạng tổ chức. Giới hạn phạm vi quảng bá sẽ cải thiện hiệu năng LAN. Quan trọng hơn, có thể muốn giới hạn quảng bá vì bảo mật/quyền riêng tư — ví dụ nhóm ban điều hành và nhóm nhân viên bất mãn chạy Wireshark; quản trị mạng muốn lưu lượng ban lãnh đạo không tới host nhân viên. Cô lập này có thể bằng thay Switch trung tâm Hình 6.15 bằng Router. Ta sẽ thấy cô lập cũng đạt được bằng giải pháp chuyển mạch (tầng 2).

- **Dùng Switch không hiệu quả.** Nếu có 10 nhóm thay vì 3, cần 10 Switch tầng một. Nếu mỗi nhóm nhỏ, dưới 10 người, một Switch 96 cổng có thể đủ mọi người, nhưng Switch đơn không cô lập lưu lượng.

- **Quản lý người dùng.** Nhân viên chuyển nhóm phải đổi cáp vật lý nối Switch khác ở Hình 6.15. Nhân viên thuộc hai nhóm càng phức tạp.

May mắn là Switch hỗ trợ VLAN (virtual local area networks) xử lý được từng khó khăn. Switch hỗ trợ VLAN cho phép định nghĩa nhiều LAN ảo trên cùng hạ tầng LAN vật lý. Host trong VLAN giao tiếp như chỉ họ (và không host khác) nối Switch. Với VLAN theo cổng (port-based VLAN), cổng Switch được quản trị viên chia nhóm. Mỗi nhóm là một VLAN; cổng trong VLAN tạo miền quảng bá (lưu lượng quảng bá từ một cổng chỉ tới cổng khác trong nhóm). Hình 6.25: một Switch 16 cổng; cổng 2–8 thuộc VLAN EE, cổng 9–15 thuộc VLAN CS (cổng 1 và 16 chưa gán). VLAN này giải quyết mọi khó khăn — khung VLAN EE và CS cô lập; hai Switch ở Hình 6.15 thay bằng một Switch; nếu người dùng cổng 8 chuyển sang CS, quản trị chỉ cấu hình lại phần mềm VLAN để cổng 8 gắn VLAN CS.

![Hình 6.25](images/fig_6_25.png)

*Hình 6.25 ♦ Một Switch với hai VLAN được cấu hình*

1

Kỹ thuật điện (VLAN cổng 2–8)

Khoa học máy tính (VLAN cổng 9–15)

9

15

2 | 4 | 8 | 10 | 16

Ta hình dung Switch VLAN cấu hình và hoạt động: quản trị khai báo cổng thuộc VLAN (cổng chưa khai báo thuộc VLAN mặc định) bằng phần mềm quản lý Switch; bảng ánh xạ cổng–VLAN lưu trong Switch; phần cứng Switch chỉ chuyển khung giữa cổng cùng VLAN. Nhưng cô lập hoàn toàn hai VLAN gây khó mới: làm sao gửi lưu lượng từ khoa EE sang CS? Một cách: nối cổng Switch VLAN (ví dụ cổng 1 Hình 6.25) ra Router ngoài và cấu hình cổng thuộc cả VLAN EE và CS. Dù EE và CS dùng chung Switch vật lý, cấu hình logic như hai Switch riêng nối Router. Datagram IP từ EE sang CS đi qua VLAN EE tới Router rồi Router chuyển lại qua VLAN CS tới host CS. May mắn hãng Switch làm cấu hình dễ bằng một thiết bị gồm Switch VLAN và Router, không cần Router ngoài. Bài tập cuối chương khám phá kịch bản chi tiết.

Quay lại Hình 6.15: giả sử không có khoa Kỹ thuật máy tính riêng, một số giảng viên EE và CS ở tòa khác, cần truy cập mạng và muốn thuộc VLAN khoa. Hình 6.26: Switch 8 cổng thứ hai, cổng định nghĩa thuộc VLAN EE hoặc CS. Hai Switch nối với nhau thế nào?

![Hình 6.26](images/fig_6_26.png)

*Hình 6.26 ♦ Nối hai Switch VLAN với hai VLAN: (a) hai cáp (b) trunk*

1

16

1

8

1

Kỹ thuật điện (VLAN cổng 2–8)

b.

a.

Kỹ thuật điện (VLAN cổng 2, 3, 6)

Liên kết trunk

Khoa học máy tính (VLAN cổng 9–15)

9

15

2 | 4 | 8 | 10 | 16

1

2

3

4

5

6

8

7

Khoa học máy tính (VLAN cổng 4, 5, 7)

Giải pháp dễ: định nghĩa cổng thuộc VLAN CS trên mỗi Switch (tương tự EE) và nối các cổng này, như Hình 6.26(a). Giải pháp không mở rộng: N VLAN cần N cổng trên mỗi Switch chỉ để nối hai Switch. Cách mở rộng hơn gọi VLAN trunking. Ở Hình 6.26(b) cổng đặc biệt trên mỗi Switch (cổng 16 Switch trái, cổng 1 Switch phải) cấu hình cổng trunk nối hai Switch VLAN. Cổng trunk thuộc mọi VLAN; khung gửi tới bất kỳ VLAN được chuyển qua liên kết trunk sang Switch kia. Nhưng làm sao Switch biết khung đến cổng trunk thuộc VLAN nào? IEEE định nghĩa định dạng khung Ethernet mở rộng 802.1Q cho khung qua trunk VLAN. Như Hình 6.27, khung 802.1Q là khung Ethernet chuẩn cộng thẻ VLAN bốn byte trong tiêu đề mang danh tính VLAN. Switch phía gửi trunk thêm thẻ; Switch phía nhận phân tích và gỡ thẻ. Thẻ VLAN gồm trường Tag Protocol Identifier (TPID) 2 byte (giá trị hex cố định 81-00), trường Tag Control Information 2 byte chứa trường định danh VLAN 12 bit và trường ưu tiên 3 bit tương tự trường TOS datagram IP.

![Hình 6.27](images/fig_6_27.png)

*Hình 6.27 ♦ Khung Ethernet gốc (trên), khung VLAN Ethernet gắn thẻ 802.1Q (dưới)*

Preamble

CRC

Dest. address

Source address

Type

Data

Preamble

CRC'

Dest. address

Source address

Type

Tag Control Information

Tag Protocol Identifier

Recomputed CRC

Data