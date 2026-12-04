do đó sẽ chuyển sang lớp tiếp theo trong dãy dịch vụ ngay khi gặp hàng đợi lớp rỗng. WFQ khác round robin ở chỗ mỗi lớp có thể nhận lượng dịch vụ khác nhau trong bất kỳ khoảng thời gian nào. Cụ thể, mỗi lớp *i* được gán trọng số $w_i$. Theo WFQ, trong mọi khoảng thời gian mà lớp *i* còn gói tin cần gửi, lớp *i* được đảm bảo nhận một phần dịch vụ bằng $w_i / (\sum w_j)$, với tổng ở mẫu số lấy trên tất cả các lớp cũng đang xếp hàng chờ truyền. Trong trường hợp xấu nhất, dù mọi lớp đều có gói tin xếp hàng, lớp *i* vẫn được đảm bảo nhận phần $w_i / (\sum w_j)$ băng thông, khi đó tổng ở mẫu số lấy trên mọi lớp. Vậy, với liên kết có tốc độ truyền $R$, lớp *i* luôn đạt thông lượng (throughput) ít nhất $R \cdot w_i / (\sum w_j)$. Mô tả WFQ của chúng tôi mang tính lý tưởng hóa, vì chưa xét gói tin là đơn vị rời rạc và việc truyền một gói tin sẽ không bị ngắt để bắt đầu truyền gói khác; [Demers 1990; Parekh 1993] thảo luận vấn đề gói hóa (packetization) này.

## 4.3 Giao thức Internet (IP): IPv4, địa chỉ hóa, IPv6 và hơn nữa

Cho đến nay trong Chương 4, khi học tầng mạng — khái niệm mặt phẳng dữ liệu và mặt phẳng điều khiển của tầng mạng, sự phân biệt giữa chuyển tiếp và định tuyến, việc nhận diện các mô hình dịch vụ mạng khác nhau, và cái nhìn bên trong một Router — chúng ta thường làm vậy mà không bám một kiến trúc hay giao thức mạng máy tính cụ thể nào. Ở mục này, chúng tôi tập trung vào các khía cạnh then chốt của tầng mạng trên Internet ngày nay và Giao thức Internet (Internet Protocol, IP) nổi tiếng. Hiện có hai phiên bản IP đang dùng. Trước hết chúng ta xem giao thức IP phiên bản 4 được triển khai rộng rãi, thường gọi đơn giản là IPv4 [RFC 791], ở Mục 4.3.1. Chúng ta sẽ xem IP phiên bản 6 [RFC 2460; RFC 4291], được đề xuất thay thế IPv4, ở Mục 4.3.4. Ở giữa, phần lớn thời gian dành cho địa chỉ hóa Internet — chủ đề có vẻ khô khan và chi tiết nhưng, như bạn sẽ thấy, cực kỳ quan trọng để hiểu tầng mạng Internet hoạt động thế nào. Nắm vững địa chỉ IP là nắm vững chính tầng mạng của Internet!

![Hình 4.16](images/fig_4_16.png)

*Hình 4.16 ♦ Xếp hàng công bằng theo trọng số (weighted fair queueing)*

Nhãn trên hình: Phân loại; Đến; Đi; $w_1$; $w_2$; $w_3$; Liên kết.

### 4.3.1 Định dạng datagram IPv4

Hãy nhớ rằng gói tin tầng mạng trên Internet được gọi là datagram. Chúng ta bắt đầu nghiên cứu IP bằng tổng quan về cú pháp và ngữ nghĩa của datagram IPv4. Bạn có thể nghĩ không gì khô khan hơn cú pháp và ngữ nghĩa của các bit trong một gói tin. Dù vậy, datagram đóng vai trò trung tâm trên Internet — mọi sinh viên và chuyên gia mạng đều cần nhìn thấy, hấp thụ và nắm vững nó. (Và để thấy rằng tiêu đề giao thức thực sự có thể học thú vị, xem [Pomeranz 2010]). Định dạng datagram IPv4 được minh họa ở Hình 4.17. Các trường chính trong datagram IPv4 như sau:

- **Số phiên bản (version number).** Bốn bit này chỉ định phiên bản giao thức IP của datagram. Nhờ số phiên bản, Router biết cách diễn giải phần còn lại của datagram IP. Các phiên bản IP khác nhau dùng định dạng datagram khác nhau. Định dạng datagram cho IPv4 như Hình 4.17. Định dạng datagram cho phiên bản IP mới (IPv6) được bàn ở Mục 4.3.4.

- **Độ dài tiêu đề (header length).** Vì datagram IPv4 có thể chứa số tùy chọn (options) thay đổi (nằm trong tiêu đề datagram IPv4), cần bốn bit này

![Hình 4.17](images/fig_4_17.png)

*Hình 4.17 ♦ Định dạng datagram IPv4*

Nhãn trên hình: Version; Type of service; Header length; Upper-layer protocol; 16-bit Identifier; Time-to-live; 13-bit Fragmentation offset; Flags; Datagram length (bytes); Header checksum; 32-bit Source IP address; 32-bit Destination IP address; Options (if any); Data.

để xác định trong datagram IP, tải trọng dữ liệu (payload) (ví dụ phân đoạn tầng vận chuyển được đóng gói trong datagram này) thực sự bắt đầu ở đâu. Hầu hết datagram IP không có tùy chọn, nên datagram IP điển hình có tiêu đề 20 byte.

- **Loại dịch vụ (type of service).** Các bit loại dịch vụ (TOS) có trong tiêu đề IPv4 để phân biệt các loại datagram IP khác nhau. Ví dụ, có thể hữu ích khi phân biệt datagram thời gian thực (như ứng dụng điện thoại IP) với lưu lượng không thời gian thực (ví dụ FTP). Mức dịch vụ cụ thể do nhà quản trị mạng của Router đó quyết định và cấu hình. Ở Mục 3.7.2 ta cũng đã biết hai bit TOS dùng cho Thông báo tắc nghẽn tường minh (Explicit Congestion Notification).

- **Độ dài datagram (datagram length).** Đây là tổng độ dài datagram IP (tiêu đề cộng dữ liệu), tính bằng byte. Vì trường này dài 16 bit, kích thước tối đa lý thuyết của datagram IP là 65.535 byte. Tuy nhiên, datagram hiếm khi lớn hơn 1.500 byte, đủ để datagram IP vừa trường tải trọng của khung Ethernet cỡ tối đa.

- **Định danh, cờ, offset phân mảnh (identifier, flags, fragmentation offset).** Ba trường này liên quan tới phân mảnh IP (IP fragmentation): khi một datagram IP lớn bị tách thành nhiều datagram IP nhỏ hơn, rồi được chuyển tiếp độc lập tới đích, tại đó được ghép lại trước khi tải trọng (xem bên dưới) được đưa lên tầng vận chuyển ở host đích. Đáng chú ý, phiên bản IP mới IPv6 không cho phép phân mảnh. Chúng tôi không trình bày phân mảnh ở đây; bạn có thể tìm thảo luận chi tiết trực tuyến trong tài liệu “retired” từ các phiên bản sách trước.

- **Thời gian sống (time-to-live).** Trường TTL đảm bảo datagram không lưu chuyển mãi trong mạng (ví dụ do vòng định tuyến kéo dài). Mỗi lần Router xử lý datagram, trường này giảm một. Nếu TTL về 0, Router phải hủy datagram đó.

- **Giao thức (protocol).** Trường này thường chỉ dùng khi datagram IP tới đích cuối. Giá trị trường cho biết giao thức tầng vận chuyển cụ thể mà phần dữ liệu của datagram IP này được chuyển tới. Ví dụ giá trị 6 nghĩa là phần dữ liệu chuyển tới TCP, giá trị 17 là UDP. Danh sách đầy đủ các giá trị có thể: [IANA Protocol Numbers 2016]. Lưu ý số giao thức trong datagram IP có vai trò tương tự trường số cổng trong phân đoạn tầng vận chuyển. Số giao thức là chất keo gắn tầng mạng và tầng vận chuyển, còn số cổng là chất keo gắn tầng vận chuyển và tầng ứng dụng. Ở Chương 6 ta sẽ thấy khung tầng liên kết cũng có trường đặc biệt gắn tầng liên kết với tầng mạng.

- **Tổng kiểm tra tiêu đề (header checksum).** Tổng kiểm tra tiêu đề giúp Router phát hiện lỗi bit trong datagram IP nhận được. Tổng kiểm tra tiêu đề được tính bằng cách coi mỗi 2 byte trong tiêu đề là một số và cộng các số này theo số học bù 1. Như đã bàn ở Mục 3.3, bù 1 của tổng này, gọi là tổng kiểm tra Internet (Internet checksum), được lưu trong trường checksum. Router tính tổng kiểm tra tiêu đề cho mỗi datagram IP nhận và phát hiện lỗi nếu

tổng kiểm tra trong tiêu đề datagram không bằng tổng kiểm tra tính được. Router thường hủy datagram mà phát hiện lỗi. Lưu ý tổng kiểm tra phải được tính lại và lưu lại tại mỗi Router, vì trường TTL và có thể cả trường tùy chọn sẽ thay đổi. Thảo luận thú vị về thuật toán nhanh tính tổng kiểm tra Internet: [RFC 1071]. Câu hỏi thường gặp lúc này: tại sao TCP/IP kiểm tra lỗi cả ở tầng vận chuyển lẫn tầng mạng? Có vài lý do cho sự lặp này. Thứ nhất, chỉ tiêu đề IP được kiểm tra ở tầng IP, còn tổng kiểm tra TCP/UDP tính trên toàn phân đoạn TCP/UDP. Thứ hai, TCP/UDP và IP không nhất thiết cùng thuộc một ngăn xếp giao thức. TCP về nguyên tắc có thể chạy trên giao thức tầng mạng khác (ví dụ ATM) [Black 1995], và IP có thể mang dữ liệu không chuyển tới TCP/UDP.

- **Địa chỉ IP nguồn và đích (source and destination IP addresses).** Khi nguồn tạo datagram, nó ghi địa chỉ IP của mình vào trường địa chỉ IP nguồn và ghi địa chỉ đích cuối cùng vào trường địa chỉ IP đích. Thường host nguồn xác định địa chỉ đích qua tra cứu DNS, như đã bàn ở Chương 2. Ta sẽ trình bày địa chỉ IP chi tiết ở Mục 4.3.2.

- **Tùy chọn (options).** Trường tùy chọn cho phép mở rộng tiêu đề IP. Tùy chọn tiêu đề được dự định dùng hiếm — vì vậy mới quyết định tiết kiệm overhead bằng cách không đưa thông tin tùy chọn vào mọi tiêu đề datagram. Tuy nhiên, chỉ việc có tùy chọn đã làm phức tạp — vì tiêu đề datagram có thể có độ dài biến thiên, không thể biết trước trường dữ liệu bắt đầu ở đâu. Hơn nữa, vì một số datagram cần xử lý tùy chọn còn số khác thì không, thời gian Router cần để xử lý datagram IP có thể chênh lệch lớn. Những điều này đặc biệt quan trọng với xử lý IP trên Router và host hiệu năng cao. Vì các lý do này và lý do khác, tùy chọn IP không có trong tiêu đề IPv6, như bàn ở Mục 4.3.4.

- **Dữ liệu (payload).** Cuối cùng là trường quan trọng nhất — lý do datagram tồn tại! Trong hầu hết trường hợp, trường dữ liệu của datagram IP chứa phân đoạn tầng vận chuyển (TCP hoặc UDP) cần giao tới đích. Tuy nhiên trường dữ liệu có thể mang loại dữ liệu khác, như thông điệp ICMP (Internet Control Message Protocol, ICMP) (bàn ở Mục 5.6).

Lưu ý datagram IP có tổng cộng 20 byte tiêu đề (giả sử không có tùy chọn). Nếu datagram mang phân đoạn TCP, mỗi datagram mang tổng 40 byte tiêu đề (20 byte tiêu đề IP cộng 20 byte tiêu đề TCP) cùng thông điệp tầng ứng dụng.

### 4.3.2 Địa chỉ hóa IPv4

Giờ chúng ta chuyển sang địa chỉ hóa IPv4. Dù bạn có thể nghĩ địa chỉ là chủ đề đơn giản, hy vọng đến cuối mục này bạn sẽ thừa nhận địa chỉ Internet không chỉ là chủ đề hấp dẫn, tinh tế và thú vị

mà còn trung tâm đối với Internet. Bài trình bày xuất sắc về địa chỉ IPv4 nằm ở chương đầu trong [Stewart 1999]. Trước khi bàn địa chỉ IP, ta cần vài điều về cách host và Router gắn vào Internet. Host thường chỉ có một liên kết vào mạng; khi IP trong host muốn gửi datagram, nó gửi trên liên kết này. Ranh giới giữa host và liên kết vật lý gọi là giao diện (interface). Xét Router và các giao diện của nó. Vì nhiệm vụ Router là nhận datagram trên một liên kết và chuyển tiếp datagram trên liên kết khác, Router nhất thiết phải có hai liên kết trở lên. Ranh giới giữa Router và mỗi liên kết cũng gọi là giao diện. Vậy Router có nhiều giao diện, mỗi liên kết một giao diện. Vì mọi host và Router đều có thể gửi và nhận datagram IP, IP yêu cầu mỗi giao diện host và Router có địa chỉ IP riêng. Địa chỉ IP về mặt kỹ thuật gắn với giao diện, không gắn với host hay Router chứa giao diện đó. Mỗi địa chỉ IP dài 32 bit (tương đương 4 byte), nên có tổng cộng $2^{32}$ (xấp xỉ 4 tỷ) địa chỉ IP có thể. Địa chỉ thường được viết theo ký pháp thập phân chấm (dotted-decimal): mỗi byte của địa chỉ viết dạng thập phân và tách bằng dấu chấm với các byte khác. Ví dụ địa chỉ IP 193.32.216.9. Số 193 là giá trị thập phân của 8 bit đầu; 32 là của 8 bit thứ hai, và cứ thế. Vậy địa chỉ 193.32.216.9 trong nhị phân là

11000001 00100000 11011000 00001001

Mỗi giao diện trên mọi host và Router trong Internet toàn cầu phải có địa chỉ IP duy nhất toàn cầu (trừ giao diện phía sau NAT, như Mục 4.3.3). Tuy nhiên không thể chọn địa chỉ bừa bãi. Một phần địa chỉ IP của giao diện được xác định bởi mạng con (subnet) mà giao diện kết nối. Hình 4.18 minh họa ví dụ địa chỉ IP và giao diện. Trong hình, một Router (ba giao diện) nối bảy host. Hãy xem kỹ địa chỉ IP gán cho giao diện host và Router, vì có vài điểm đáng chú ý. Ba host phía trên-trái và giao diện Router nối chúng đều có địa chỉ IP dạng 223.1.1.xxx — tức 24 bit trái nhất giống nhau. Bốn giao diện này còn nối với nhau bởi mạng không có Router. Mạng này có thể là LAN Ethernet, khi đó các giao diện nối qua Switch Ethernet (sẽ bàn Chương 6), hoặc qua điểm truy cập không dây (Chương 7). Tạm thời ta vẽ mạng không Router nối các host này dạng đám mây, và sẽ đi sâu bên trong các mạng đó ở Chương 6 và 7. Theo thuật ngữ IP, mạng nối ba giao diện host và một giao diện Router này tạo thành một mạng con (subnet) [RFC 950]. (Trong tài liệu Internet, subnet còn gọi là mạng IP hoặc đơn giản là

mạng.) Địa chỉ IP gán cho mạng con này: 223.1.1.0/24, trong đó ký hiệu /24 (“slash-24”), đôi khi gọi là mặt nạ mạng con (subnet mask), cho biết 24 bit trái nhất của số 32 bit định nghĩa địa chỉ mạng con. Mạng con 223.1.1.0/24 gồm ba giao diện host (223.1.1.1, 223.1.1.2, 223.1.1.3) và một giao diện Router (223.1.1.4). Mọi host bổ sung gắn vào mạng con 223.1.1.0/24 phải có địa chỉ dạng 223.1.1.xxx. Hình 4.18 còn có hai mạng con khác: mạng 223.1.2.0/24 và mạng con 223.1.3.0/24. Hình 4.19 minh họa ba mạng con IP có trong Hình 4.18. Định nghĩa subnet trong IP không giới hạn ở đoạn Ethernet nối nhiều host tới một giao diện Router. Để hiểu rõ hơn, xem Hình 4.20: ba Router nối với nhau bằng liên kết point-to-point. Mỗi Router có ba giao diện — một cho mỗi liên kết point-to-point và một cho liên kết broadcast nối Router trực tiếp với cặp host. Ở đây có những mạng con nào? Ba mạng con 223.1.1.0/24, 223.1.2.0/24 và 223.1.3.0/24 tương tự Hình 4.18. Nhưng còn thêm ba mạng con: mạng con 223.1.9.0/24 cho giao diện nối Router R1 và R2; mạng con 223.1.8.0/24 cho giao diện nối R2 và R3; và mạng con 223.1.7.0/24 cho giao diện nối R3 và R1.

![Hình 4.18](images/fig_4_18.png)

*Hình 4.18 ♦ Địa chỉ giao diện và mạng con*

Nhãn trên hình: 223.1.1.1; 223.1.1.2; 223.1.1.3; 223.1.1.4; 223.1.2.1; 223.1.2.2; 223.1.2.9; 223.1.3.1; 223.1.3.2; 223.1.3.27 (các địa chỉ IP trên sơ đồ).

![Hình 4.20](images/fig_4_20.png)

*Hình 4.20 ♦ Ba Router nối sáu mạng con*

Nhãn trên hình: R1; R2; R3; 223.1.1.1; 223.1.1.3; 223.1.1.4; 223.1.2.1; 223.1.2.2; 223.1.2.6; 223.1.3.1; 223.1.3.2; 223.1.3.27; 223.1.7.0; 223.1.7.1; 223.1.8.0; 223.1.8.1; 223.1.9.1; 223.1.9.2.

Với hệ thống Router và host nối chung chung, ta dùng quy trình sau để định nghĩa các mạng con trong hệ thống:

Để xác định các mạng con, tách mỗi giao diện khỏi host hay Router của nó, tạo các “đảo” mạng cô lập với giao diện là điểm cuối của mạng cô lập. Mỗi mạng cô lập như vậy gọi là một mạng con.

Áp dụng quy trình này cho hệ thống ở Hình 4.20, ta có sáu đảo hay sáu mạng con. Như trên, một tổ chức (công ty hay cơ sở giáo dục) có nhiều đoạn Ethernet và liên kết point-to-point sẽ có nhiều mạng con, với mọi thiết bị trên một mạng con có cùng địa chỉ mạng con. Về nguyên tắc các mạng con khác nhau có thể có địa chỉ mạng con rất khác; thực tế địa chỉ mạng con thường có nhiều điểm chung. Để hiểu vì sao, ta chuyển sang cách xử lý địa chỉ trên Internet toàn cầu. Chiến lược gán địa chỉ của Internet gọi là Định tuyến liên miền không lớp (Classless Interdomain Routing, CIDR — phát âm “cider”) [RFC 4632]. CIDR khái quát hóa khái niệm địa chỉ mạng con. Giống địa chỉ mạng con, địa chỉ IP 32 bit chia làm hai phần và vẫn có dạng thập phân chấm a.b.c.d/x, với *x* là số bit ở phần đầu địa chỉ. *x* bit có ý nghĩa nhất của địa chỉ dạng a.b.c.d/x tạo phần mạng của địa chỉ IP, thường gọi là tiền tố (prefix) hay tiền tố mạng (network prefix). Một tổ chức thường được cấp một khối địa chỉ liên tiếp, tức dải địa chỉ có tiền tố chung (xem hộp Nguyên tắc trong thực tiễn). Khi đó địa chỉ IP thiết bị trong tổ chức chia sẻ tiền tố chung. Khi bàn giao thức định tuyến BGP của Internet ở

![Hình 4.19](images/fig_4_19.png)

*Hình 4.19 ♦ Địa chỉ mạng con*

Nhãn trên hình: 223.1.1.0/24; 223.1.2.0/24; 223.1.3.0/24.

Mục 5.4, ta sẽ thấy các Router bên ngoài mạng tổ chức chỉ xét *x* bit tiền tố dẫn đầu này. Tức khi Router bên ngoài chuyển tiếp datagram có địa chỉ đích nằm trong tổ chức, chỉ cần xét *x* bit đầu. Điều này giảm đáng kể kích thước bảng chuyển tiếp trên các Router đó, vì một mục dạng a.b.c.d/x đủ để chuyển gói tin tới mọi đích trong tổ chức. 32−*x* bit còn lại của địa chỉ có thể hiểu là phân biệt các thiết bị trong tổ chức, tất cả có cùng tiền tố mạng. Đó là các bit được xét khi chuyển tiếp gói tin tại Router trong tổ chức. Các bit bậc thấp này có thể (hoặc không) có cấu trúc mạng con bổ sung như trên. Ví dụ giả sử 21 bit đầu của địa chỉ CIDR hóa a.b.c.d/21 chỉ định tiền tố mạng tổ chức và chung cho mọi thiết bị trong tổ chức. 11 bit còn lại nhận diện host cụ thể trong tổ chức. Cấu trúc nội bộ tổ chức có thể dùng 11 bit phải nhất cho mạng con trong tổ chức như trên. Ví dụ a.b.c.d/24 có thể chỉ một mạng con cụ thể trong tổ chức. Trước khi CIDR được áp dụng, phần mạng của địa chỉ IP bị ràng buộc dài 8, 16 hoặc 24 bit — sơ đồ địa chỉ gọi là địa chỉ theo lớp (classful addressing),

vì mạng con có địa chỉ mạng con 8, 16 và 24 bit được gọi là mạng lớp A, B và C. Yêu cầu phần mạng con của địa chỉ IP đúng 1, 2 hoặc 3 byte tỏ ra bất tiện khi hỗ trợ số tổ chức với mạng con nhỏ và vừa tăng nhanh. Mạng con lớp C (/24) chỉ chứa tối đa $2^8 - 2 = 254$ host (hai trong $2^8 = 256$ địa chỉ dành cho mục đích đặc biệt) — quá nhỏ cho nhiều tổ chức. Mạng con lớp B (/16), hỗ trợ tới 65.634 host, lại quá lớn. Theo địa chỉ theo lớp, tổ chức có chẳng hạn 2.000 host thường được cấp địa chỉ mạng con lớp B (/16). Điều này làm cạn kiệt nhanh không gian địa chỉ lớp B và sử dụng kém không gian được cấp. Ví dụ tổ chức dùng địa chỉ lớp B cho 2.000 host được cấp đủ không gian cho tới 65.534 giao diện — để lại hơn 63.000 địa chỉ mà tổ chức khác không dùng được.

Ví dụ ISP nối tám tổ chức với Internet minh họa cách cấp địa chỉ CIDR cẩn thận hỗ trợ định tuyến. Giả sử như Hình 4.21, ISP (gọi là Fly-By-Night-ISP) quảng bá ra bên ngoài rằng mọi datagram có 20 bit địa chỉ đầu khớp 200.23.16.0/20 nên được gửi tới nó. Phần còn lại của thế giới không cần biết trong khối 200.23.16.0/20 thực ra có tám tổ chức khác, mỗi tổ chức có mạng con riêng. Khả năng dùng một tiền tố để quảng bá nhiều mạng thường gọi là gộp địa chỉ (address aggregation), hay gộp tuyến (route aggregation) hoặc tóm tắt tuyến (route summarization). Gộp địa chỉ hoạt động rất tốt khi địa chỉ được cấp theo khối cho ISP rồi từ ISP tới tổ chức khách hàng. Nhưng nếu địa chỉ không được cấp theo cấu trúc phân cấp thì sao? Ví dụ Fly-By-Night-ISP mua ISPs-R-Us và để Organization 1 nối Internet qua công ty con ISPs-R-Us? Như Hình 4.21, ISPs-R-Us sở hữu khối 199.31.0.0/16, nhưng địa chỉ IP của Organization 1 không nằm trong khối này. Phải làm gì? Organization 1 có thể đánh số lại mọi Router và host sang địa chỉ trong khối ISPs-R-Us — nhưng tốn kém, và Organization 1 có thể lại được chuyển sang công ty con khác. Giải pháp thường dùng là Organization 1 giữ địa chỉ IP trong 200.23.18.0/23. Trong trường hợp này, như Hình 4.22, Fly-By-Night-ISP vẫn quảng bá 200.23.16.0/20 và ISPs-R-Us vẫn quảng bá 199.31.0.0/16. Tuy nhiên ISPs-R-Us còn quảng bá khối địa chỉ của Organization 1, 200.23.18.0/23. Khi Router khác trên Internet thấy khối 200.23.16.0/20 (từ Fly-By-Night-ISP) và 200.23.18.0/23 (từ ISPs-R-Us) và muốn định tuyến tới địa chỉ trong 200.23.18.0/23, họ dùng khớp tiền tố dài nhất (longest prefix matching) (Mục 4.2.1) và định tuyến về ISPs-R-Us, vì nó quảng bá tiền tố dài nhất (cụ thể nhất) khớp địa chỉ đích.

> **Nguyên tắc trong thực tiễn (Principles in Practice)**

![Hình 4.21](images/fig_4_21.png)

*Hình 4.21 ♦ Địa chỉ phân cấp và gộp tuyến*

Nhãn trên hình: Organization 0 200.23.16.0/23; Organization 1; Fly-By-Night-ISP; ISPs-R-Us 200.23.18.0/23; Organization 2 200.23.20.0/23; Organization 7 200.23.30.0/23; Internet; «Send me anything with addresses beginning 200.23.16.0/20»; «Send me anything with addresses beginning 199.31.0.0/16».

![Hình 4.22](images/fig_4_22.png)

*Hình 4.22 ♦ ISPs-R-Us có tuyến cụ thể hơn tới Organization 1*

Nhãn trên hình: Organization 0 200.23.16.0/23; Organization 1 200.23.18.0/23; Organization 2; Fly-By-Night-ISP; ISPs-R-Us 200.23.20.0/23; Organization 7 200.23.30.0/23; Internet; «Send me anything with addresses beginning 200.23.16.0/20»; «Send me anything with addresses beginning 199.31.0.0/16 or 200.23.18.0/23».

Chúng tôi sẽ thiếu sót nếu không nhắc thêm một loại địa chỉ IP: địa chỉ phát sóng IP (IP broadcast address) 255.255.255.255. Khi host gửi datagram có địa chỉ đích 255.255.255.255, thông điệp được giao tới mọi host trên cùng mạng con. Router có thể (tùy chọn) chuyển tiếp thông điệp sang mạng con láng giềng (thường thì không). Sau khi đã học địa chỉ IP chi tiết, ta cần biết host và mạng con lấy địa chỉ ban đầu thế nào. Trước hết xem tổ chức nhận khối địa chỉ cho thiết bị của mình ra sao, rồi xem thiết bị (như host) được gán địa chỉ trong khối của tổ chức thế nào.

#### Lấy một khối địa chỉ

Để có khối địa chỉ IP dùng trong mạng con của tổ chức, nhà quản trị mạng có thể liên hệ ISP; ISP cấp địa chỉ từ khối lớn hơn đã được cấp cho ISP. Ví dụ ISP có thể đã được cấp khối 200.23.16.0/20. ISP có thể chia khối thành tám khối địa chỉ liên tiếp, bằng nhau và cấp một khối cho tối đa tám tổ chức mà ISP phục vụ, như bên dưới. (Chúng tôi gạch chân phần mạng con của các địa chỉ để bạn tiện theo dõi.)

ISP’s block:         200.23.16.0/20  11001000 00010111 00010000 00000000

Organization 0       200.23.16.0/23  11001000 00010111 00010000 00000000
Organization 1       200.23.18.0/23  11001000 00010111 00010010 00000000
Organization 2       200.23.20.0/23  11001000 00010111 00010100 00000000

…                    …               …

Organization 7       200.23.30.0/23  11001000 00010111 00011110 00000000

Lấy địa chỉ từ ISP là một cách có khối địa chỉ, nhưng không phải cách duy nhất. Rõ ràng cũng phải có cách ISP tự lấy khối địa chỉ. Có cơ quan toàn cầu chịu trách nhiệm cuối cùng quản lý không gian địa chỉ IP và cấp khối cho ISP và tổ chức khác không? Có! Địa chỉ IP được quản lý dưới quyền Tổ chức Internet Corporation for Assigned Names and Numbers (ICANN) [ICANN 2020], theo hướng dẫn trong [RFC 7020]. Tổ chức phi lợi nhuận ICANN không chỉ cấp địa chỉ IP mà còn quản lý máy chủ gốc DNS. ICANN còn có việc gán tên miền và giải quyết tranh chấp tên miền — vốn rất nhạy cảm. ICANN cấp địa chỉ cho các sổ đăng ký Internet khu vực (ví dụ ARIN, RIPE, APNIC và LACNIC, cùng lập Address Supporting Organization của ICANN [ASO-ICANN 2020]), các sổ này cấp và quản lý địa chỉ trong khu vực của mình.

#### Lấy địa chỉ host: Giao thức cấp phát địa chỉ động (Dynamic Host Configuration Protocol, DHCP)

Sau khi tổ chức có khối địa chỉ, họ có thể gán địa chỉ IP riêng lẻ cho giao diện host và Router trong tổ chức. Nhà quản trị hệ thống thường cấu hình thủ công địa chỉ IP vào Router (thường từ xa, bằng công cụ quản lý mạng). Địa chỉ host cũng có thể cấu hình thủ công, nhưng thường dùng Giao thức cấp phát địa chỉ động (Dynamic Host Configuration Protocol, DHCP) [RFC 2131]. DHCP cho phép host tự động nhận (được cấp) địa chỉ IP. Nhà quản trị mạng có thể cấu hình DHCP để host nhất định nhận cùng địa chỉ IP mỗi lần vào mạng, hoặc host có thể được cấp địa chỉ IP tạm thời, khác nhau mỗi lần vào mạng. Ngoài gán địa chỉ IP host, DHCP còn cho host biết thêm thông tin như mặt nạ mạng con, địa chỉ Router bước nhảy đầu (thường gọi default gateway) và địa chỉ máy chủ DNS cục bộ. Vì DHCP tự động hóa các khía cạnh liên quan mạng khi host vào mạng, nó thường được gọi là giao thức cắm và dùng (plug-and-play) hay zeroconf (zero-configuration). Khả năng đó khiến DHCP rất hấp dẫn với nhà quản trị mạng — người mà nếu không sẽ phải làm các việc này thủ công! DHCP còn được dùng rộng rãi trên mạng truy cập Internet gia đình, mạng doanh nghiệp và WLAN, nơi host vào và rời mạng thường xuyên. Xét sinh viên mang laptop từ phòng ký túc xá tới thư viện rồi phòng học. Ở mỗi nơi, sinh viên có thể vào mạng con mới và cần địa chỉ IP mới. DHCP rất phù hợp: nhiều người ra vào, địa chỉ chỉ cần trong thời gian ngắn. Giá trị cắm và dùng của DHCP rõ ràng — khó tưởng tượng quản trị viên cấu hình lại laptop ở từng nơi, và ít sinh viên (trừ lớp mạng máy tính!) có kỹ năng tự cấu hình laptop.

DHCP là giao thức client–server. Client thường là host mới tới, muốn lấy thông tin cấu hình mạng, gồm địa chỉ IP cho chính nó. Trong trường hợp đơn giản nhất, mỗi mạng con (theo nghĩa địa chỉ như Hình 4.20) có một máy chủ DHCP. Nếu không có máy chủ trên mạng con, cần đại lý chuyển tiếp DHCP (DHCP relay agent) — thường là Router — biết địa chỉ máy chủ DHCP của mạng đó. Hình 4.23 cho thấy máy chủ DHCP gắn mạng con 223.1.2/24, với Router làm đại lý chuyển tiếp cho client mới tới trên mạng con 223.1.1/24 và 223.1.3/24. Trong phần dưới, ta giả sử có máy chủ DHCP trên mạng con.

![Hình 4.23](images/fig_4_23.png)

*Hình 4.23 ♦ Client và máy chủ DHCP*

Nhãn trên hình: Arriving DHCP client; DHCP server; các địa chỉ 223.1.1.x; 223.1.2.x; 223.1.3.x trên sơ đồ.

Với host mới tới, DHCP là quy trình bốn bước, như Hình 4.24 với bối cảnh Hình 4.23. Trong hình, *yiaddr* (như “your Internet address”) là địa chỉ đang được cấp cho client mới. Bốn bước:

- **Khám phá máy chủ DHCP (DHCP server discovery).** Nhiệm vụ đầu của host mới là tìm máy chủ DHCP để tương tác. Việc này dùng thông điệp DHCP discover, client gửi trong gói tin UDP tới cổng 67. Gói UDP được đóng gói trong datagram IP. Nhưng gửi datagram này cho ai? Host thậm chí chưa biết địa chỉ IP của mạng nó đang gắn vào, huống chi địa chỉ máy chủ DHCP của mạng. Vì vậy client DHCP tạo datagram IP chứa thông điệp DHCP discover cùng địa chỉ IP đích phát sóng 255.255.255.255 và địa chỉ IP nguồn “this host” 0.0.0.0. Client DHCP chuyển datagram IP xuống tầng liên kết, tầng liên kết phát sóng khung này tới mọi nút trên mạng con (chi tiết phát sóng tầng liên kết ở Mục 6.4).

- **Đề nghị từ máy chủ DHCP (DHCP server offer(s)).** Máy chủ DHCP nhận DHCP discover phản hồi client bằng thông điệp DHCP offer, phát sóng tới mọi nút trên mạng con, lại dùng địa chỉ IP phát sóng 255.255.255.255. (Bạn có thể tự hỏi vì sao phản hồi máy chủ cũng phải phát sóng.) Vì có thể có nhiều máy chủ DHCP trên mạng con, client có thể chọn giữa nhiều đề nghị. Mỗi DHCP offer chứa transaction ID của discover nhận được, địa chỉ IP đề xuất cho client, mặt nạ mạng và thời hạn thuê địa chỉ IP — thời gian địa chỉ IP còn hiệu lực. Máy chủ thường đặt thời hạn thuê vài giờ hoặc vài ngày [Droms 2002].

![Hình 4.24](images/fig_4_24.png)

*Hình 4.24 ♦ Tương tác client–máy chủ DHCP*

Nhãn trên hình: DHCP server: 223.1.2.5; Arriving client; DHCP discover; DHCP offer; DHCP request; DHCP ACK; các trường src/dest/yiaddr/transaction ID/Lifetime trên sơ đồ thời gian.

- **Yêu cầu DHCP (DHCP request).** Host mới chọn một hoặc nhiều đề nghị và phản hồi đề nghị đã chọn bằng thông điệp DHCP request, lặp lại tham số cấu hình.

- **Xác nhận DHCP ACK (DHCP ACK).** Máy chủ phản hồi DHCP request bằng DHCP ACK, xác nhận tham số được yêu cầu.

Sau khi client nhận DHCP ACK, tương tác hoàn tất và client có thể dùng địa chỉ IP do DHCP cấp trong thời hạn thuê. Vì client có thể muốn dùng địa chỉ sau khi thuê hết hạn, DHCP còn có cơ chế gia hạn thuê địa chỉ IP. Về di động, DHCP có một hạn chế quan trọng: vì mỗi lần nút vào mạng con mới lại nhận địa chỉ IP mới từ DHCP, kết nối TCP tới ứng dụng từ xa không thể duy trì khi nút di chuyển giữa các mạng con. Ở Chương 7 ta sẽ học mạng di động cho phép host giữ địa chỉ IP và kết nối TCP đang mở khi di chuyển giữa các trạm gốc trong mạng di động của nhà cung cấp. Chi tiết thêm về DHCP: [Droms 2002] và [dhc 2020]. Hiện thực mã nguồn mở tham chiếu DHCP từ Internet Systems Consortium [ISC 2020].

### 4.3.3 Biên dịch địa chỉ mạng (Network Address Translation, NAT)

Qua thảo luận về địa chỉ Internet và định dạng datagram IPv4, bạn đã biết mọi thiết bị hỗ trợ IP cần địa chỉ IP. Với sự lan rộng mạng SOHO (văn phòng nhỏ tại nhà — small office, home office), có vẻ mỗi khi SOHO lắp LAN nối nhiều máy, ISP phải cấp dải địa chỉ phủ mọi thiết bị IP của SOHO (điện thoại, máy tính bảng, console game, TV IP, máy in, v.v.). Nếu mạng con mở rộng, phải cấp khối địa chỉ lớn hơn. Nhưng nếu ISP đã cấp hết các phần liên tiếp trong dải hiện tại của SOHO? Và chủ nhà điển hình có (hay cần) tự quản lý địa chỉ IP không? May thay có cách gán địa chỉ đơn giản hơn, ngày càng phổ biến: biên dịch địa chỉ mạng (network address translation, NAT) [RFC 2663; RFC 3022; Huston 2004, Zhang 2007; Huston 2017]. Hình 4.25 mô tả hoạt động Router bật NAT. Router NAT trong nhà có giao diện thuộc mạng nhà bên phải Hình 4.25. Địa chỉ trong mạng nhà như đã thấy — cả bốn giao diện trong mạng nhà có cùng địa chỉ mạng con 10.0.0.0/24. Không gian 10.0.0.0/8 là một trong ba phần không gian địa chỉ IP dành riêng trong [RFC 1918] cho mạng riêng hay *miền địa chỉ riêng* (realm with private addresses), như mạng nhà trong Hình 4.25. Miền địa chỉ riêng là mạng mà địa chỉ chỉ có nghĩa với

thiết bị trong mạng đó. Để thấy vì sao điều này quan trọng: có hàng trăm nghìn mạng nhà, nhiều mạng dùng cùng không gian 10.0.0.0/24. Thiết bị trong một mạng nhà có thể gửi gói tin cho nhau bằng địa chỉ 10.0.0.0/24. Tuy nhiên gói tin chuyển ra ngoài mạng nhà vào Internet toàn cầu rõ ràng không thể dùng các địa chỉ này (làm nguồn hay đích), vì hàng trăm nghìn mạng dùng khối đó — tức 10.0.0.0/24 chỉ có nghĩa trong mạng nhà đó. Nhưng nếu địa chỉ riêng chỉ có nghĩa trong mạng nhất định, xử lý địa chỉ thế nào khi gói tin gửi tới hay nhận từ Internet toàn cầu, nơi địa chỉ bắt buộc phải duy nhất? Câu trả lời nằm ở NAT. Router bật NAT không trông như Router với thế giới bên ngoài. Với bên ngoài, Router NAT như một thiết bị duy nhất với một địa chỉ IP. Trong Hình 4.25, mọi lưu lượng từ Router nhà ra Internet có địa chỉ IP nguồn 138.76.29.7, mọi lưu lượng vào Router nhà phải có địa chỉ đích 138.76.29.7. Về cơ bản Router NAT che chi tiết mạng nhà khỏi bên ngoài. (Bạn có thể hỏi máy tính trong nhà lấy địa chỉ và Router lấy địa chỉ IP duy nhất ở đâu. Thường câu trả lời giống nhau — DHCP! Router nhận địa chỉ từ máy chủ DHCP của ISP; Router chạy máy chủ DHCP cấp địa chỉ cho máy tính trong không gian địa chỉ mạng nhà do Router NAT–DHCP kiểm soát.)

![Hình 4.25](images/fig_4_25.png)

*Hình 4.25 ♦ Biên dịch địa chỉ mạng*

Nhãn trên hình: 10.0.0.1; 10.0.0.2; 10.0.0.3; 10.0.0.4; 138.76.29.7; NAT translation table; WAN side; LAN side; các dòng S/D với cổng trên sơ đồ.

Nếu mọi datagram từ WAN tới Router NAT có cùng địa chỉ IP đích (cụ thể là giao diện phía WAN của Router NAT), Router biết chuyển tiếp datagram tới host nội bộ nào? Mẹo là dùng bảng biên dịch NAT (NAT translation table) tại Router NAT và đưa cả số cổng cùng địa chỉ IP vào mục bảng. Xét ví dụ Hình 4.25. Giả sử người dùng sau host 10.0.0.1 trong mạng nhà yêu cầu trang Web trên máy chủ (cổng 80) có IP 128.119.40.186. Host 10.0.0.1 gán số cổng nguồn tùy ý 3345 và gửi datagram vào LAN. Router NAT nhận datagram, sinh số cổng nguồn mới 5001, thay địa chỉ IP nguồn bằng địa chỉ IP phía WAN 138.76.29.7 và thay số cổng nguồn gốc 3345 bằng 5001. Khi sinh số cổng nguồn mới, Router NAT có thể chọn bất kỳ số cổng nguồn nào chưa có trong bảng biên dịch NAT. (Lưu ý vì trường số cổng dài 16 bit, NAT có thể hỗ trợ hơn 60.000 kết nối đồng thời với một địa chỉ IP phía WAN duy nhất cho Router!) NAT trong Router còn thêm mục vào bảng biên dịch NAT. Máy chủ Web, không hề biết datagram chứa yêu cầu HTTP đã bị Router NAT sửa, phản hồi datagram có địa chỉ đích là IP Router NAT và cổng đích 5001. Khi datagram tới Router NAT, Router tra bảng biên dịch NAT bằng địa chỉ IP đích và cổng đích để lấy địa chỉ IP thích hợp (10.0.0.1) và cổng đích (3345) cho trình duyệt trong mạng nhà. Router ghi lại địa chỉ đích và cổng đích datagram và chuyển tiếp datagram vào mạng nhà.

NAT đã triển khai rộng trong vài năm qua, nhưng không thiếu người phản đối. Thứ nhất, có thể cho rằng số cổng dành để địa chỉ tiến trình, không phải host — vi phạm này gây vấn đề cho máy chủ trên mạng nhà: như Chương 2, tiến trình máy chủ chờ yêu cầu đến tại cổng biết trước, còn peer trong giao thức P2P phải chấp nhận kết nối đến khi đóng vai trò máy chủ. Làm sao peer kết nối tới peer phía sau NAT với địa chỉ NAT do DHCP cấp? Giải pháp kỹ thuật gồm công cụ vượt NAT (NAT traversal) [RFC 5389] [RFC 5389, RFC 5128, Ford 2005]. Lập luận “triết học” chống NAT cũng được đưa ra bởi những người theo chủ nghĩa thuần túy kiến trúc: Router là thiết bị tầng 3 (tầng mạng) và chỉ nên xử lý gói tin đến tầng mạng. NAT vi phạm nguyên tắc host nên giao tiếp trực tiếp, không qua nút trung gian sửa địa chỉ IP, huống chi số cổng. Ta sẽ quay lại tranh luận này ở Mục 4.5 khi bàn middlebox.

### 4.3.4 IPv6

Đầu thập niên 1990, IETF bắt đầu phát triển kế thừa giao thức IPv4. Động lực chính là nhận ra không gian địa chỉ IPv4 32 bit bắt đầu cạn, với các mạng con

> **Tập trung vào an ninh: Kiểm tra datagram — Tường lửa và hệ thống phát hiện xâm nhập**
>
> Giả sử bạn được giao quản trị mạng nhà, khoa, trường hay doanh nghiệp. Kẻ tấn công, biết dải địa chỉ IP mạng bạn, có thể dễ gửi datagram IP vào dải của bạn. Các datagram có thể làm đủ việc ác ý: quét mạng bằng ping sweep và port scan, làm sập host dễ tổn thương bằng gói tin sai định dạng, quét cổng TCP/UDP mở trên máy chủ, hoặc lây nhiễm host bằng cách nhúng mã độc trong gói tin. Là nhà quản trị mạng, bạn sẽ làm gì với lũ tấn công, mỗi kẻ có thể gửi gói tin độc vào mạng bạn? Hai cơ chế phòng thủ phổ biến là tường lửa (firewall) và hệ thống phát hiện xâm nhập (intrusion detection system, IDS). Bạn có thể lắp tường lửa giữa mạng và Internet. (Hầu hết Router truy cập ngày nay có chức năng tường lửa.) Tường lửa kiểm tra tiêu đề datagram và phân đoạn, từ chối datagram đáng ngờ vào mạng nội bộ. Ví dụ tường lửa có thể chặn mọi gói tin ICMP echo request (Mục 5.6), ngăn kẻ tấn công port scan truyền thống trên dải IP của bạn. Tường lửa còn chặn gói tin theo địa chỉ IP nguồn/đích và số cổng. Ngoài ra tường lửa có thể theo dõi kết nối TCP, chỉ cho datagram thuộc kết nối được phép vào. Bảo vệ thêm có thể có với IDS. IDS, thường đặt tại biên mạng, thực hiện “kiểm tra gói tin sâu” (deep packet inspection), xem không chỉ tiêu đề mà cả tải trọng datagram (gồm dữ liệu tầng ứng dụng). IDS có cơ sở chữ ký gói tin đã biết là phần của tấn công; cơ sở được tự động cập nhật khi phát hiện tấn công mới. Khi gói tin đi qua IDS, IDS cố khớp tiêu đề và tải trọng với chữ ký. Nếu khớp, sinh cảnh báo. Hệ thống ngăn chặn xâm nhập (intrusion prevention system, IPS) tương tự IDS nhưng còn chặn gói tin, không chỉ cảnh báo. Ta sẽ đi sâu tường lửa và IDS ở Mục 4.5 và lần nữa ở Chương 8. Tường lửa và IDS có che hoàn toàn mạng khỏi mọi tấn công không? Rõ ràng là không, vì kẻ tấn công liên tục tìm tấn công mới chưa có chữ ký. Nhưng tường lửa và IDS dựa trên chữ ký truyền thống hữu ích bảo vệ mạng khỏi tấn công đã biết.

và các nút IP được gắn vào Internet (và được cấp địa chỉ IP duy nhất) với tốc độ chóng mặt. Để đáp ứng nhu cầu không gian địa chỉ IP lớn, giao thức IP mới IPv6 được phát triển. Thiết kế IPv6 còn tận dụng kinh nghiệm vận hành IPv4 để tinh chỉnh và bổ sung khía cạnh khác. Thời điểm IPv4 cạn hoàn toàn (không còn mạng mới gắn Internet) từng là chủ đề tranh luận. Hai người đứng đầu nhóm Address Lifetime Expectations của IETF ước tính địa chỉ cạn vào 2008 và 2018 [Solensky 1996]. Tháng 2/2011, IANA cấp hết pool IPv4 chưa gán còn lại cho một sổ đăng ký khu vực. Các sổ này vẫn còn IPv4 trong pool, nhưng khi hết, không còn khối địa chỉ nào cấp từ pool trung tâm [Huston 2011a]. Khảo sát gần đây về cạn kiệt không gian IPv4 và biện pháp kéo dài tuổi thọ: [Richter 2015]; phân tích sử dụng IPv4 gần đây: [Huston 2019]. Dù ước tính giữa thập niên 1990 gợi ý còn khá thời gian đến khi cạn IPv4, người ta nhận ra cần nhiều thời gian để triển khai công nghệ mới ở quy mô lớn, nên quy trình phát triển IP phiên bản 6 (IPv6) [RFC 2460] bắt đầu [RFC 1752]. (Câu hỏi thường gặp: IPv5 đâu? Ban đầu dự kiến giao thức ST-2 thành IPv5, nhưng ST-2 sau đó bị bỏ.) Nguồn thông tin xuất sắc về IPv6: [Huitema 1998].

#### Định dạng datagram IPv6

Định dạng datagram IPv6 như Hình 4.26. Thay đổi quan trọng nhất trong IPv6 thể hiện rõ trong định dạng datagram:

- **Mở rộng khả năng địa chỉ.** IPv6 tăng độ dài địa chỉ IP từ 32 lên 128 bit, đảm bảo thế giới không hết địa chỉ IP — mỗi hạt cát trên hành tinh có thể có địa chỉ IP. Ngoài địa chỉ unicast và multicast, IPv6 giới thiệu loại *anycast address*: datagram được giao tới bất kỳ host nào trong một nhóm host. (Có thể dùng để gửi HTTP GET tới site mirror gần nhất chứa tài liệu cho trước.)

- **Tiêu đề 40 byte tinh gọn.** Như dưới đây, một số trường IPv4 bị bỏ hoặc tùy chọn. Tiêu đề cố định 40 byte cho phép Router xử lý datagram IP nhanh hơn. Mã hóa tùy chọn mới cho xử lý tùy chọn linh hoạt hơn.

- **Gán nhãn luồng (flow labeling).** IPv6 định nghĩa luồng (flow) khá mơ hồ. RFC 2460 nói điều này cho phép “gán nhãn gói tin thuộc luồng cụ thể mà bên gửi yêu cầu xử lý đặc biệt, như chất lượng dịch vụ không mặc định hay dịch vụ thời gian thực.” Ví dụ truyền âm thanh và video có thể được coi là luồng; ứng dụng truyền thống như chuyển tệp và e-mail có thể không. Lưu lượng người dùng ưu tiên cao (trả phí dịch vụ tốt hơn) cũng có thể được coi là luồng. Rõ là thiết kế IPv6 thấy trước nhu cầu phân biệt luồng, dù nghĩa chính xác của flow chưa chốt.

So Hình 4.26 với Hình 4.17 cho thấy cấu trúc datagram IPv6 đơn giản, tinh gọn hơn. Các trường sau được định nghĩa trong IPv6:

- **Version.** Bốn bit này nhận diện số phiên bản IP. Không lạ gì khi IPv6 mang giá trị 6. Lưu ý ghi 4 vào trường này không tạo datagram IPv4 hợp lệ. (Nếu được, đời sẽ dễ hơn nhiều — xem chuyển đổi IPv4 sang IPv6 bên dưới.)

- **Traffic class.** Trường traffic class 8 bit, giống TOS trong IPv4, có thể ưu tiên datagram nhất định trong luồng, hoặc ưu tiên datagram từ ứng dụng nhất định (ví dụ voice-over-IP) hơn ứng dụng khác (ví dụ SMTP e-mail).

- **Flow label.** Như trên, trường 20 bit này nhận diện luồng datagram.

- **Payload length.** Giá trị 16 bit này là số nguyên không dấu cho số byte trong datagram IPv6 sau tiêu đề cố định 40 byte.

![Hình 4.26](images/fig_4_26.png)

*Hình 4.26 ♦ Định dạng datagram IPv6*

Nhãn trên hình: Version; Traffic class; Flow label; Payload length; Next hdr; Hop limit; Source address (128 bits); Destination address (128 bits); Data.

- **Next header.** Trường này nhận diện giao thức mà nội dung (trường dữ liệu) của datagram được giao tới (ví dụ TCP hoặc UDP). Trường dùng cùng giá trị với trường protocol trong tiêu đề IPv4.

- **Hop limit.** Nội dung trường này giảm một mỗi khi Router chuyển tiếp datagram. Nếu hop limit về 0, Router phải hủy datagram.

- **Source and destination addresses.** Các định dạng của địa chỉ IPv6 128 bit mô tả trong RFC 4291.

- **Data.** Đây là phần tải trọng datagram IPv6. Khi datagram tới đích, tải trọng được tách khỏi datagram IP và chuyển tới giao thức chỉ định trong trường next header.

Phần trên nêu mục đích các trường trong datagram IPv6. So định dạng IPv6 (Hình 4.26) với IPv4 (Hình 4.17), ta thấy vài trường trong datagram IPv4 không còn trong IPv6:

- **Phân mảnh/ghép lại (fragmentation/reassembly).** IPv6 không cho phép phân mảnh và ghép lại tại Router trung gian; chỉ nguồn và đích thực hiện. Nếu Router nhận datagram IPv6 quá lớn để chuyển tiếp trên liên kết ra, Router đơn giản hủy datagram và gửi thông điệp lỗi ICMP “Packet Too Big” (Mục 5.6) về nguồn. Nguồn có thể gửi lại dữ liệu với kích thước datagram IP nhỏ hơn. Phân mảnh và ghép lại tốn thời gian; bỏ chức năng này khỏi Router và đặt hẳn ở hệ thống đầu cuối tăng tốc chuyển tiếp IP trong mạng đáng kể.

- **Header checksum.** Vì tầng vận chuyển (TCP, UDP) và tầng liên kết (Ethernet) trên Internet đều kiểm tra lỗi, thiết kế IP có lẽ cho rằng chức năng này dư thừa ở tầng mạng nên có thể bỏ. Xử lý nhanh gói tin IP vẫn là mối quan tâm trung tâm. Nhớ ở Mục 4.3.1 vì tiêu đề IPv4 có TTL (tương tự hop limit trong IPv6), tổng kiểm tra tiêu đề IPv4 phải tính lại tại mỗi Router — cũng tốn kém như phân mảnh và ghép lại trong IPv4.

- **Options.** Trường tùy chọn không còn là phần tiêu đề IP chuẩn. Tuy nhiên nó không biến mất: tùy chọn là một trong các next header có thể được trỏ từ tiêu đề IPv6. Cũng như tiêu đề TCP hay UDP có thể là next header trong gói IP, trường tùy chọn cũng vậy. Bỏ trường options cho tiêu đề IP cố định 40 byte.

#### Chuyển đổi từ IPv4 sang IPv6

Đã xem chi tiết kỹ thuật IPv6, hãy xét vấn đề thực tế: làm sao Internet công cộng đang chạy IPv4 chuyển sang IPv6? Vấn đề là hệ thống mới hỗ trợ IPv6 có thể tương thích ngược — gửi, định tuyến và nhận datagram IPv4 — nhưng hệ thống IPv4 đã triển khai không xử lý được datagram IPv6. Có vài lựa chọn [Huston 2011b, RFC 4213]. Một lựa chọn là tuyên bố *flag day* — thời điểm cố định khi mọi máy Internet tắt và nâng cấp từ IPv4 lên IPv6. Lần chuyển đổi công nghệ lớn trước (từ NCP sang TCP cho dịch vụ truyền tải tin cậy) xảy ra gần 40 năm trước. Dù lúc đó [RFC 801] Internet còn nhỏ, do vài “phù thủy” quản trị, người ta đã nhận ra flag day không khả thi. Flag day với hàng tỷ thiết bị càng không thể tưởng tượng. Cách chuyển IPv4 sang IPv6 được áp dụng rộng nhất trong thực tế là tunneling [RFC 4213]. Ý tưởng tunneling — khái niệm then chốt trong nhiều kịch bản ngoài chuyển đổi IPv4–IPv6, kể cả mạng di động toàn IP ở Chương 7 — như sau. Giả sử hai nút IPv6 (ví dụ B và E trong Hình 4.27) muốn tương tác bằng datagram IPv6 nhưng nối với nhau qua các Router IPv4 trung gian. Ta gọi tập Router IPv4 giữa hai Router IPv6 là *tunnel*, như Hình 4.27. Với tunneling, nút IPv6 phía gửi tunnel (ví dụ B) lấy toàn bộ datagram IPv6 và đặt vào trường dữ liệu (tải trọng) của datagram IPv4. Datagram IPv4 này có địa chỉ đích là nút IPv6 phía nhận tunnel (ví dụ E) và gửi tới nút đầu tunnel (ví dụ C). Các Router IPv4 trong tunnel định tuyến datagram IPv4 này, không biết datagram IPv4 chứa datagram IPv6 hoàn chỉnh. Nút IPv6 phía nhận cuối cùng nhận datagram IPv4 (nó là đích!), xác định datagram IPv4 chứa datagram IPv6 (bằng cách xem trường protocol number trong datagram IPv4 là 41 [RFC 4213], báo tải trọng IPv4 là datagram IPv6), trích datagram IPv6 và định tuyến datagram IPv6 như khi nhận từ láng giềng IPv6 trực tiếp.

Kết mục này, lưu ý dù áp dụng IPv6 ban đầu chậm [Lawton 2001; Huston 2008b], đà đã tăng. NIST [NIST IPv6 2020] báo hơn một phần ba tên miền cấp hai chính phủ Mỹ bật IPv6. Phía client, Google báo khoảng 25% client truy cập dịch vụ Google qua IPv6 [Google IPv6 2020]. Đo lường gần đây [Czyz 2014] cho thấy áp dụng IPv6 đang tăng tốc. Sự bùng nổ thiết bị như điện thoại IP và thiết bị di động thúc đẩy triển khai IPv6 rộng hơn. Chương trình Đối tác Thế hệ thứ ba châu Âu [3GPP 2020] đã chỉ định IPv6 làm sơ đồ địa chỉ chuẩn cho đa phương tiện di động. Bài học quan trọng từ trải nghiệm IPv6: thay đổi giao thức tầng mạng cực kỳ khó. Từ đầu thập niên 1990, nhiều giao thức tầng mạng mới được tung hò là cuộc cách mạng Internet, nhưng hầu hết vẫn thâm nhập hạn chế. Gồm IPv6, giao thức multicast và giao thức dành riêng tài nguyên; hai lớp sau được bàn trong phần bổ sung trực tuyến của sách. Thật vậy, đưa giao thức mới vào tầng mạng giống thay móng nhà — khó làm mà không đập cả nhà hoặc ít nhất tạm dời cư dân. Trong khi đó Internet chứng kiến triển khai nhanh giao thức mới ở tầng ứng dụng: Web, nhắn tin tức thời, streaming, game phân tán, mạng xã hội. Đưa giao thức tầng ứng dụng mới giống sơn thêm lớp cho nhà — tương đối dễ; nếu màu đẹp, hàng xóm bắt chước.

![Hình 4.27](images/fig_4_27.png)

*Hình 4.27 ♦ Tunneling*

Nhãn trên hình: Physical view; Logical view; IPv6 Tunnel; các nút A, B, C, D, E, F; Flow: X Source: A Dest: F; Source: B Dest: E; data; IPv4 (encapsulating IPv6).