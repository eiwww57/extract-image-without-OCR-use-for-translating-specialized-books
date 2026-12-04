# 7.3 LAN vô tuyến (Wireless LANs)

![Hình 7.6](images/fig_7_6.png)

*Hình 7.6 ♦ Ví dụ CDMA hai bên gửi*

Bên nhận 1 · Bên gửi · Mã · Bit dữ liệu · Đầu vào nhận được ở khe thời gian 0 · Đầu vào nhận được ở khe thời gian 1 · Kênh, Z<sub>i,m</sub> · Z<sub>i,m</sub> = d<sub>i</sub> · c<sub>m</sub> · (1/M) Σ Z<sub>i,m</sub> · c<sub>m</sub> · d<sub>0</sub> = 1 · d<sub>1</sub> = –1 · |Z<sub>i,m</sub>| = |d<sub>i</sub> · c<sub>m</sub>|

## 7.3 WiFi: LAN vô tuyến 802.11

Phổ biến khắp nơi làm việc, gia đình, cơ sở giáo dục, quán cà phê, sân bay và góc phố, LAN vô tuyến (wireless LAN) giờ đây là một trong những công nghệ mạng truy cập quan trọng nhất trên Internet. Mặc dù nhiều công nghệ và chuẩn cho LAN vô tuyến đã được phát triển trong những năm 1990, một lớp chuẩn rõ ràng đã thắng: LAN vô tuyến IEEE 802.11, còn gọi là WiFi. Trong mục này, chúng ta sẽ xem kỹ LAN vô tuyến 802.11, gồm cấu trúc khung dữ liệu, giao thức truy cập môi trường và việc liên mạng các LAN 802.11 với LAN Ethernet có dây. Như tóm tắt trong Bảng 7.1, có một số chuẩn 802.11 [IEEE 802.11 2020]. Các chuẩn 802.11 b, g, n, ac, ax là các thế hệ 802.11 liên tiếp hướng tới mạng vùng cục bộ vô tuyến (wireless local area network, WLAN), thường trong phạm vi dưới 70 m tại văn phòng tại nhà, nơi làm việc hoặc doanh nghiệp. Các chuẩn 802.11 n, ac và ax gần đây được gắn thương hiệu WiFi 4, 5 và 6 — chắc chắn để cạnh tranh với thương hiệu mạng tế bào 4G và 5G. Các chuẩn 802.11 af, ah hoạt động ở khoảng cách xa hơn và hướng tới Internet vạn vật (Internet of Things), mạng cảm biến và ứng dụng đo đếm. Các chuẩn 802.11 b, g, n, ac, ax đều có đặc điểm chung, gồm định dạng khung 802.11 mà chúng ta sẽ học sắp tới, và tương thích ngược (backward compatible), nghĩa là ví dụ thiết bị di động chỉ hỗ trợ 802.11 g vẫn có thể tương tác với trạm gốc 802.11 ac hoặc 802.11 ax mới hơn. Chúng cũng đều dùng cùng giao thức truy cập môi trường, CSMA/CA, mà chúng ta cũng sẽ bàn sắp tới, đồng thời 802.11 ax còn hỗ trợ lập lịch tập trung bởi trạm gốc cho các lần truyền từ thiết bị vô tuyến đã liên kết. Tuy nhiên, như Bảng 7.1 cho thấy, các chuẩn có khác biệt lớn ở tầng vật lý. Thiết bị 802.11 hoạt động trong hai dải tần: 2,4–2,485 GHz (gọi là dải 2,4 GHz) và 5,1–5,8 GHz (dải 5 GHz). Dải 2,4 GHz là băng tần không cần giấy phép, nơi thiết bị 802.11 có thể tranh giành phổ với điện thoại 2,4 GHz và thiết bị gia dụng như lò vi sóng. Ở 5 GHz, LAN 802.11 có khoảng cách truyền ngắn hơn với cùng mức công suất và chịu ảnh hưởng truyền đa đường (multipath propagation) mạnh hơn. Các chuẩn 802.11n, 802.11ac và 802.11ax dùng anten đa vào đa ra (multiple input multiple output, MIMO); tức hai anten trở lên ở phía gửi và hai anten trở lên ở phía nhận, truyền/nhận các tín hiệu khác nhau

| Chuẩn IEEE 802.11 | Năm | Tốc độ dữ liệu tối đa | Phạm vi | Tần số |
| :--- | :--- | :--- | :--- | :--- |
| 802.11 b | 1999 | 11 Mbps | 30 m | 2,4 GHz |
| 802.11 g | 2003 | 54 Mbps | 30 m | 2,4 GHz |
| 802.11 n (WiFi 4) | 2009 | 600 Mbps | 70 m | 2,4, 5 GHz |
| 802.11 ac (WiFi 5) | 2013 | 3,47 Gbps | 70 m | 5 GHz |
| 802.11 ax (WiFi 6) | 2020 (dự kiến) | 14 Gbps | 70 m | 2,4, 5 GHz |
| 802.11 af | 2014 | 35–560 Mbps | 1 km | Băng TV chưa dùng (54–790 MHz) |
| 802.11 ah | 2017 | 347 Mbps | 1 km | 900 MHz |

*Bảng 7.1 ♦ Tóm tắt các chuẩn IEEE 802.11*

[Diggavi 2004]. Trạm gốc 802.11ac và 802.11 ax có thể truyền đồng thời tới nhiều trạm, và dùng anten «thông minh» để định hướng sóng thích ứng (beamform) nhằm tập trung truyền về phía bên nhận. Điều này giảm nhiễu và tăng khoảng cách đạt được ở một tốc độ dữ liệu cho trước. Các tốc độ trong Bảng 7.1 là cho môi trường lý tưởng, ví dụ bên nhận gần trạm gốc, không nhiễu — kịch bản khó gặp thực tế! Nên như câu nói, YMMV: *Your Mileage* (hay trong trường hợp này tốc độ dữ liệu vô tuyến của bạn) *May Vary* — «quãng đường» (hay tốc độ) có thể khác.

### 7.3.1 Kiến trúc LAN vô tuyến 802.11

Hình 7.7 minh họa các thành phần chính của kiến trúc LAN vô tuyến 802.11. Khối xây dựng cơ bản của kiến trúc 802.11 là tập dịch vụ cơ bản (basic service set, BSS). Một BSS gồm một hoặc nhiều trạm vô tuyến và một trạm gốc trung tâm, trong thuật ngữ 802.11 gọi là điểm truy cập (access point, AP). Hình 7.7 cho thấy AP trong mỗi BSS nối tới thiết bị liên kết (như switch hoặc bộ định tuyến — router), rồi tới Internet. Trong mạng gia đình điển hình có một AP và một router (thường tích hợp trong một thiết bị) nối BSS với Internet. Như thiết bị Ethernet, mỗi trạm 802.11 có địa chỉ MAC 6 byte lưu trong firmware của bộ thích (tức card giao diện mạng 802.11). Mỗi AP cũng có địa chỉ MAC cho giao diện vô tuyến. Như Ethernet, các địa chỉ MAC do IEEE quản lý và (về lý thuyết) là duy nhất toàn cầu. Như đã nói ở Mục 7.1, LAN vô tuyến triển khai AP thường gọi là LAN vô tuyến hạ tầng (infrastructure wireless LAN), với «hạ tầng» là các AP cùng hạ tầng Ethernet có dây nối các AP với router.

![Hình 7.7](images/fig_7_7.png)

*Hình 7.7 ♦ Kiến trúc LAN IEEE 802.11*

Internet · Switch hoặc bộ định tuyến (router) · AP · BSS 1 · BSS 2 · AP

Hình 7.8 cho thấy các trạm IEEE 802.11 cũng có thể tự tập hợp thành mạng ad hoc — mạng không điều khiển trung tâm và không nối ra «thế giới bên ngoài». Ở đây mạng được hình thành «tại chỗ», bởi các thiết bị di động tìm thấy nhau gần đó, cần giao tiếp và không có hạ tầng mạng sẵn tại vị trí đó. Mạng ad hoc có thể hình thành khi người mang laptop tụ họp (ví dụ phòng họp, tàu hoặc ô tô) và muốn trao đổi dữ liệu khi không có AP tập trung. Ad hoc networking được quan tâm rất lớn khi thiết bị cầm tay giao tiếp ngày càng phổ biến. Trong mục này chúng ta tập trung vào LAN vô tuyến hạ tầng.

![Hình 7.8](images/fig_7_8.png)

*Hình 7.8 ♦ Mạng ad hoc IEEE 802.11*

BSS

#### Kênh và liên kết (association)

Trong 802.11, mỗi trạm vô tuyến phải liên kết (associate) với một AP trước khi gửi hoặc nhận dữ liệu tầng mạng. Mặc dù mọi chuẩn 802.11 đều dùng liên kết, chúng ta bàn chủ đề này cụ thể trong ngữ cảnh IEEE 802.11b, g, n, ac, ax. Khi quản trị viên cài AP, họ gán một hoặc hai từ cho định danh tập dịch vụ (Service Set Identifier, SSID) của điểm truy cập. (Khi bạn chọn Wi-Fi trong Cài đặt trên iPhone, ví dụ, danh sách hiển thị SSID của từng AP trong tầm.) Quản trị viên cũng phải gán số kênh cho AP. Để hiểu số kênh, nhớ 802.11 hoạt động trong dải 2,4 GHz đến 2,4835 GHz. Trong băng 85 MHz này, 802.11 định nghĩa 11 kênh chồng lấn một phần. Hai kênh không chồng lấn khi và chỉ khi cách nhau ít nhất bốn kênh. Cụ thể, tập kênh 1, 6 và 11 là tập duy nhất gồm ba kênh không chồng. Nghĩa là quản trị viên có thể tạo LAN vô tuyến với tốc độ truyền tổng hợp tối đa gấp ba lần tốc độ tối đa trong Bảng 7.1 bằng cách lắp ba AP 802.11 cùng vị trí vật lý, gán kênh 1, 6, 11 cho các AP và nối mỗi AP với switch.

Giờ với hiểu biết cơ bản về kênh 802.11, hãy mô tả tình huống thú vị (và không hiếm) — «rừng» WiFi. Rừng WiFi là bất kỳ vị trí vật lý nào mà trạm vô tuyến nhận tín hiệu đủ mạnh từ hai AP trở lên. Ví dụ, ở nhiều quán cà phê ở New York, trạm có thể bắt tín hiệu từ vô số AP lân cận. Một AP có thể do quán quản lý, các AP khác có thể ở căn hộ gần quán. Mỗi AP có thể thuộc mạng con IP khác và được gán kênh độc lập. Giả sử bạn bước vào rừng WiFi đó với smartphone, máy tính bảng hoặc laptop, tìm truy cập Internet vô tuyến và bánh muffin việt quất. Giả sử có năm AP trong rừng. Để có Internet, thiết bị phải tham gia đúng một mạng con và vì vậy liên kết với đúng một AP. Liên kết nghĩa là thiết bị tạo «dây ảo» giữa nó và AP. Cụ thể, chỉ AP đã liên kết gửi khung dữ liệu (chứa dữ liệu, như một datagram) tới thiết bị, và thiết bị chỉ gửi khung dữ liệu ra Internet qua AP đó. Nhưng thiết bị liên kết với AP nào? Và cơ bản hơn, làm sao biết có AP nào trong rừng? Chuẩn 802.11 yêu cầu AP định kỳ gửi khung beacon, mỗi khung gồm SSID và địa chỉ MAC của AP. Thiết bị biết AP gửi beacon, quét 11 kênh tìm beacon từ AP có thể có (một số có thể cùng kênh — đúng là rừng rậm!). Biết AP từ beacon, bạn (hoặc thiết bị) chọn một AP để liên kết. Chuẩn 802.11 không chỉ định thuật toán chọn AP; thuật toán do người thiết kế firmware và phần mềm 802.11 trên thiết bị quyết định. Thường thiết bị chọn AP có beacon nhận được với cường độ tín hiệu cao nhất. Cường độ cao là tốt (xem Hình 7.3), nhưng không phải đặc tính duy nhất quyết định hiệu năng. Có thể AP được chọn tín hiệu mạnh nhưng quá tải thiết bị khác (phải chia băng thông vô tuyến tại AP), trong khi AP ít tải không được chọn vì tín hiệu hơi yếu. Nhiều cách chọn AP thay thế đã được đề xuất [Vasudevan 2005; Nicholson 2006; Sundaresan 2006]. Để thảo luận thực tế về đo cường độ tín hiệu, xem [Bardwell 2004]. Quá trình quét kênh và lắng nghe beacon gọi là quét thụ động (passive scanning) (xem Hình 7.9a). Thiết bị cũng có thể quét chủ động (active scanning) bằng cách phát sóng khung probe, mọi AP trong tầm đều nhận được, như Hình 7.9b. AP trả lời khung probe request bằng khung probe response. Thiết bị chọn AP liên kết trong số các AP phản hồi.

![Hình 7.9](images/fig_7_9.png)

*Hình 7.9 ♦ Quét chủ động và thụ động để tìm điểm truy cập*

H1 · AP 1 · AP 2 · BSS 1 · BSS 2

**a. Quét thụ động.** 1. AP gửi khung beacon. 2. H1 gửi khung Association Request tới AP được chọn. 3. AP được chọn gửi khung Association Response tới H1.

**b. Quét chủ động.** 1. H1 phát sóng khung Probe Request. 2. AP gửi khung Probe Response. 3. H1 gửi khung Association Request tới AP được chọn. 4. AP được chọn gửi khung Association Response tới H1.

Sau khi chọn AP liên kết, thiết bị gửi khung association request tới AP, và AP trả lời bằng khung association response. Lưu ý bắt tay request/response thứ hai này cần với quét chủ động, vì AP trả lời probe request ban đầu không biết thiết bị sẽ chọn AP nào trong số (có thể nhiều) AP phản hồi — tương tự client Giao thức cấp phát IP động (DHCP) chọn trong nhiều máy chủ DHCP (xem Hình 4.21). Sau khi liên kết AP, thiết bị muốn tham gia mạng con (theo nghĩa địa chỉ IP ở Mục 4.3.3) mà AP thuộc về. Vì vậy thiết bị thường gửi thông điệp DHCP discovery (xem Hình 4.21) vào mạng con qua AP để lấy địa chỉ IP trên mạng con đó. Sau khi có địa chỉ, phần còn lại của thế giới coi thiết bị chỉ là host khác có địa chỉ IP trên mạng con đó. Để tạo liên kết với AP cụ thể, thiết bị có thể phải xác thực với AP. LAN vô tuyến 802.11 có nhiều lựa chọn xác thực và truy cập. Một cách, nhiều công ty dùng, là cho phép truy cập mạng vô tuyến theo địa chỉ MAC của thiết bị. Cách thứ hai, nhiều quán Internet, dùng tên người dùng và mật khẩu. Trong cả hai, AP thường giao tiếp với máy chủ xác thực, chuyển tiếp thông tin giữa thiết bị và máy chủ xác thực bằng giao thức như RADIUS [RFC 2865] hoặc DIAMETER [RFC 6733]. Tách máy chủ xác thực khỏi AP cho phép một máy chủ phục vụ nhiều AP, tập trung quyết định xác thực và truy cập (thường nhạy cảm) trong một máy chủ, và giữ chi phí và độ phức tạp AP thấp. Chúng ta sẽ thấy ở Chương 8 giao thức IEEE 802.11i mới định nghĩa khía cạnh bảo mật của họ giao thức 802.11 theo đúng hướng này.

### 7.3.2 Giao thức MAC 802.11

Khi thiết bị vô tuyến đã liên kết AP, nó có thể gửi và nhận khung dữ liệu từ điểm truy cập. Nhưng vì nhiều thiết bị hoặc chính AP có thể muốn truyền cùng lúc trên cùng kênh, cần giao thức đa truy cập để điều phối. Sau đây ta gọi thiết bị hoặc AP là các «trạm» vô tuyến dùng chung kênh đa truy cập. Như đã bàn ở Chương 6 và Mục 7.2.1, về bản chất có ba lớp giao thức đa truy cập: phân chia kênh (gồm CDMA), truy cập ngẫu nhiên và lần lượt. Lấy cảm hứng từ thành công lớn của Ethernet và giao thức truy cập ngẫu nhiên của nó, nhà thiết kế 802.11 chọn giao thức truy cập ngẫu nhiên cho LAN vô tuyến 802.11. Giao thức này gọi là CSMA với tránh va chạm (collision avoidance), hay ngắn gọn CSMA/CA. Như CSMA/CD của Ethernet, «CSMA» trong CSMA/CA là *carrier sense multiple access* — mỗi trạm nghe kênh trước khi truyền và không truyền khi kênh bận. Dù cả Ethernet và 802.11 đều dùng truy cập ngẫu nhiên có nghe sóng mang (carrier-sensing), hai giao thức MAC có khác biệt quan trọng. Thứ nhất, thay vì phát hiện va chạm (collision detection), 802.11 dùng kỹ thuật tránh va chạm. Thứ hai, do tỷ lệ lỗi bit trên kênh vô tuyến tương đối cao, 802.11 (khác Ethernet) dùng sơ đồ xác nhận/tái truyền (acknowledgment/retransmission, ARQ) tầng liên kết. Chúng ta sẽ mô tả tránh va chạm và xác nhận tầng liên kết của 802.11 bên dưới.

Nhớ từ Mục 6.3.2 và 6.4.2, với thuật toán phát hiện va chạm của Ethernet, trạm Ethernet nghe kênh khi đang truyền. Nếu khi truyền phát hiện trạm khác cũng truyền, nó hủy truyền và thử lại sau khoảng ngẫu nhiên ngắn. Khác giao thức Ethernet 802.3, giao thức MAC 802.11 không thực hiện phát hiện va chạm. Có hai lý do quan trọng:

- Khả năng phát hiện va chạm đòi hỏi có thể gửi (tín hiệu của trạm) và nhận (để biết trạm khác có truyền) cùng lúc. Vì cường độ tín hiệu nhận thường rất nhỏ so với tín hiệu phát tại bộ thích 802.11, phần cứng phát hiện va chạm tốn kém.

- Quan trọng hơn, dù bộ thích có thể vừa truyền vừa nghe (và hủy khi kênh bận), bộ thích vẫn không phát hiện hết va chạm do vấn đề trạm ẩn (hidden terminal problem) và fading, như Mục 7.2.

Vì LAN vô tuyến 802.11 không dùng phát hiện va chạm, một khi trạm bắt đầu truyền khung, nó truyền hết khung; tức khi đã bắt đầu thì không quay lại. Như dễ hình dung, truyền cả khung (đặc biệt khung dài) khi va chạm thường xuyên có thể làm hiệu năng giao thức đa truy cập giảm mạnh. Để giảm khả năng va chạm, 802.11 dùng nhiều kỹ thuật tránh va chạm, sẽ bàn ngay. Trước khi xét tránh va chạm, ta cần xem sơ đồ xác nhận tầng liên kết của 802.11. Nhớ Mục 7.2, khi trạm trong LAN vô tuyến gửi khung, khung có thể không tới trạm đích nguyên vẹn vì nhiều lý do. Để xử lý xác suất lỗi không nhỏ này, giao thức MAC 802.11 dùng xác nhận tầng liên kết. Như Hình 7.10, khi trạm đích nhận khung qua kiểm tra CRC, nó chờ khoảng ngắn gọi là Short Inter-frame Spacing (SIFS) rồi gửi lại khung acknowledgment. Nếu trạm gửi không nhận xác nhận trong thời gian cho trước, nó coi có lỗi và tái truyền khung bằng CSMA/CA để truy cập kênh. Nếu sau một số lần tái truyền cố định vẫn không có xác nhận, trạm gửi từ bỏ và loại khung.

![Hình 7.10](images/fig_7_10.png)

*Hình 7.10 ♦ 802.11 dùng xác nhận tầng liên kết*

Đích (Destination) · DIFS · SIFS · dữ liệu (data) · ack · Nguồn (Source)

Đã bàn xác nhận tầng liên kết, ta có thể mô tả giao thức CSMA/CA của 802.11. Giả sử một trạm (thiết bị vô tuyến hoặc AP) có khung cần truyền.

1. Nếu ban đầu trạm nghe kênh rảnh, nó truyền khung sau khoảng ngắn gọi là Distributed Inter-frame Space (DIFS); xem Hình 7.10.

2. Ngược lại, trạm chọn giá trị backoff ngẫu nhiên bằng backoff lũy thừa nhị phân (như Mục 6.3.2) và đếm ngược sau DIFS khi kênh rảnh. Khi kênh bận, bộ đếm đứng yên.

3. Khi bộ đếm về 0 (chỉ khi kênh rảnh), trạm truyền cả khung rồi chờ xác nhận.

4. Nếu nhận xác nhận, trạm gửi biết khung đã được nhận đúng tại đích. Nếu còn khung khác, bắt đầu lại CSMA/CA ở bước 2. Nếu không có xác nhận, trạm gửi vào lại pha backoff bước 2, giá trị ngẫu nhiên từ khoảng lớn hơn.

Nhớ dưới CSMA/CD của Ethernet (Mục 6.3.2), trạm bắt đầu truyền ngay khi kênh rảnh. Với CSMA/CA, trạm không truyền khi đang đếm ngược, dù nghe kênh rảnh. Vì sao CSMA/CD và CSMA/CA khác nhau ở điểm này? Xét kịch bản hai trạm mỗi trạm có khung dữ liệu cần gửi nhưng không truyền ngay vì mỗi trạm nghe trạm thứ ba đang truyền. Với CSMA/CD Ethernet, hai trạm sẽ truyền ngay khi phát hiện trạm thứ ba xong. Điều đó gây va chạm, không nghiêm trọng với CSMA/CD vì cả hai hủy truyền và tránh truyền vô ích phần còn lại khung. Trong 802.11 khác: vì 802.11 không phát hiện va chạm và hủy, khung va chạm vẫn truyền hết. Mục tiêu 802.11 là tránh va chạm khi có thể. Trong 802.11, nếu hai trạm nghe kênh bận, cả hai vào backoff ngẫu nhiên, hy vọng chọn giá trị khác. Nếu khác, khi kênh rảnh, một trạm truyền trước trạm kia, và (nếu hai trạm không ẩn với nhau) trạm «thua» nghe tín hiệu trạm «thắng», đóng băng bộ đếm và không truyền đến khi trạm thắng xong. Nhờ đó tránh va chạm tốn kém. Tất nhiên va chạm vẫn có thể: hai trạm ẩn với nhau, hoặc chọn backoff gần nhau đến mức truyền của trạm bắt đầu trước chưa tới trạm thứ hai. Nhớ ta đã gặp vấn đề này khi bàn thuật toán truy cập ngẫu nhiên quanh Hình 6.12.

#### Xử lý trạm ẩn: RTS và CTS

Giao thức MAC 802.11 còn có sơ đồ đặt chỗ tùy chọn (nhưng hay dùng) giúp tránh va chạm kể cả khi có trạm ẩn. Ta xem sơ đồ này trong ngữ cảnh Hình 7.11, có hai trạm vô tuyến và một điểm truy cập. Cả hai trạm đều trong tầm AP (vùng phủ sóng là vòng tròn bóng) và đều đã liên kết AP. Tuy nhiên do fading, phạm vi tín hiệu của trạm giới hạn trong vòng tròn bóng bên trong. Vì vậy mỗi trạm ẩn với trạm kia, dù không ẩn với AP. Hãy xem vì sao trạm ẩn gây vấn đề. Giả sử H1 đang truyền khung và giữa chừng H2 muốn gửi khung tới AP. H2 không nghe H1, sẽ chờ khoảng DIFS rồi truyền, gây va chạm. Kênh vì thế bị lãng phí suốt thời gian truyền H1 và H2. Để tránh, giao thức IEEE 802.11 cho phép trạm dùng khung điều khiển Request to Send (RTS) ngắn và Clear to Send (CTS) ngắn để đặt chỗ kênh. Khi bên gửi muốn gửi khung DATA, trước tiên có thể gửi khung RTS tới AP, cho biết tổng thời gian cần truyền khung DATA và xác nhận (ACK). Khi AP nhận RTS, nó phản hồi bằng khung CTS phát sóng. Khung CTS có hai mục đích: cho phép rõ ràng bên gửi được truyền, và báo các trạm khác không truyền trong thời gian đã đặt chỗ.

![Hình 7.11](images/fig_7_11.png)

*Hình 7.11 ♦ Ví dụ trạm ẩn: H1 ẩn với H2 và ngược lại*

AP · H1 · H2

Như vậy, trước khi truyền khung DATA, H1 phát RTS, mọi trạm trong vòng của nó nghe được, gồm AP. AP trả CTS, mọi trạm trong tầm nghe được, gồm H1 và H2. H2, sau khi nghe CTS, không truyền trong thời gian CTS chỉ định. Các khung RTS, CTS, DATA và ACK như Hình 7.12.

![Hình 7.12](images/fig_7_12.png)

*Hình 7.12 ♦ Tránh va chạm bằng khung RTS và CTS*

Đích · Mọi nút khác · Hoãn truy cập (Defer access) · Nguồn · DIFS · ACK · SIFS · DATA · CTS · RTS

Dùng RTS và CTS có thể cải thiện hiệu năng hai cách quan trọng:

- Giảm nhẹ vấn đề trạm ẩn, vì khung DATA dài chỉ truyền sau khi kênh đã được đặt chỗ.

- Vì RTS và CTS ngắn, va chạm khung RTS hoặc CTS chỉ kéo dài bằng RTS hoặc CTS ngắn. Sau khi RTS và CTS truyền đúng, khung DATA và ACK tiếp theo nên truyền không va chạm.

Bạn nên xem hoạt hình 802.11 trên trang Web giáo trình. Hoạt hình tương tác minh họa CSMA/CA, gồm trình tự trao đổi RTS/CTS. Dù RTS/CTS giảm va chạm, nó cũng thêm trễ và tiêu tốn tài nguyên kênh. Vì vậy RTS/CTS chỉ dùng (nếu có) để đặt chỗ kênh truyền khung DATA dài. Thực tế mỗi trạm đặt ngưỡng RTS sao cho chuỗi RTS/CTS chỉ dùng khi khung dài hơn ngưỡng. Với nhiều trạm, ngưỡng RTS mặc định lớn hơn độ dài khung tối đa, nên bỏ qua RTS/CTS cho mọi khung DATA.

#### Dùng 802.11 làm liên kết điểm–điểm

Thảo luận trên tập trung 802.11 trong môi trường đa truy cập. Ta nên nói nếu hai nút mỗi nút có anten định hướng, chúng có thể hướng anten về nhau và chạy giao thức 802.11 trên liên kết về cơ bản điểm–điểm. Với phần cứng 802.11 giá rẻ, anten định hướng và công suất phát tăng cho phép 802.11 làm phương tiện rẻ cung cấp kết nối vô tuyến điểm–điểm quãng hàng chục kilomet. [Raman 2007] mô tả một trong những mạng vô tuyến đa bước nhảy đầu tiên, hoạt động trên đồng bằng Ganges ở Ấn Độ dùng liên kết 802.11 điểm–điểm.

### 7.3.3 Khung IEEE 802.11

Mặc dù khung 802.11 có nhiều điểm giống khung Ethernet, nó còn có các trường đặc thù cho liên kết vô tuyến. Khung 802.11 trong Hình 7.13. Số trên mỗi trường là độ dài theo byte; số trên mỗi trường con trong trường điều khiển khung là độ dài theo bit. Ta xem các trường và một số trường con quan trọng trong trường điều khiển.

#### Tải trọng dữ liệu (Payload) và trường CRC

Cốt lõi khung là tải trọng dữ liệu (payload), thường là datagram IP hoặc gói tin ARP. Trường được phép dài tới 2.312 byte, nhưng thường dưới 1.500 byte, chứa datagram IP hoặc gói ARP. Như khung Ethernet, khung 802.11 có kiểm tra dư vòng 32 bit (cyclic redundancy check, CRC) để bên nhận phát hiện lỗi bit. Như ta thấy, lỗi bit trên LAN vô tuyến phổ biến hơn LAN có dây, nên CRC càng hữu ích.

#### Các trường địa chỉ

Khác biệt nổi bật nhất là khung 802.11 có bốn trường địa chỉ, mỗi trường chứa địa chỉ MAC 6 byte. Sao cần bốn? Chỉ trường MAC nguồn và đích như Ethernet chưa đủ? Hóa ra cần ba trường cho liên mạng — cụ thể chuyển datagram tầng mạng từ trạm vô tuyến qua AP tới giao diện router. Trường thứ tư dùng khi AP chuyển tiếp khung cho nhau ở chế độ ad hoc. Vì ta chỉ xét mạng hạ tầng, tập trung ba trường đầu. Chuẩn 802.11 định nghĩa:

- **Address 2** là địa chỉ MAC của trạm truyền khung. Nếu trạm vô tuyến truyền, địa chỉ MAC trạm vào address 2. Nếu AP truyền, địa chỉ MAC AP vào address 2.

- **Address 1** là địa chỉ MAC của trạm vô tuyến nhận khung. Nếu trạm di động truyền, address 1 chứa MAC của AP đích. Nếu AP truyền, address 1 chứa MAC của trạm vô tuyến đích.

- Để hiểu **address 3**, nhớ BSS (gồm AP và trạm vô tuyến) là phần của một mạng con, và mạng con nối mạng con khác qua giao diện router. Address 3 chứa địa chỉ MAC của giao diện router đó.

![Hình 7.13](images/fig_7_13.png)

*Hình 7.13 ♦ Khung 802.11*

Điều khiển khung (Frame control) 2 · 2 | 2 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 2 | 6 | 6 | 6 | 2 | 6 | 0–2312 | 4 · Khung (số là độ dài trường, byte): Address 1 · Duration | Payload | CRC · Phiên bản giao thức · To AP · From AP · More frag · Power mgt · More data · Address 2 · Address 3 · Address 4 · Seq control · Type | Subtype | Retry | WEP | Rsvd · Trường điều khiển khung mở rộng (số là độ dài, bit)

Để hiểu sâu address 3, ta đi qua ví dụ liên mạng trong Hình 7.14. Có hai AP, mỗi AP phục vụ nhiều trạm vô tuyến. Mỗi AP nối trực tiếp router, router nối Internet. Nhớ AP là thiết bị tầng liên kết, không «nói» IP và không hiểu địa chỉ IP. Xét chuyển datagram từ giao diện router R1 tới trạm H1. Router không biết có AP giữa nó và H1; với router, H1 chỉ là host trên một mạng con nó nối tới.

- Router, biết địa chỉ IP của H1 (từ địa chỉ đích datagram), dùng ARP để lấy địa chỉ MAC của H1 như LAN Ethernet thông thường. Sau khi có MAC H1, giao diện R1 đóng gói datagram trong khung Ethernet. Trường địa chỉ nguồn khung chứa MAC R1, trường đích chứa MAC H1.

- Khi khung Ethernet tới AP, AP chuyển khung Ethernet 802.3 thành khung 802.11 trước khi truyền vào kênh vô tuyến. AP điền address 1 và address 2 bằng MAC H1 và MAC của mình. Với address 3, AP chèn MAC R1. Nhờ đó H1 biết (từ address 3) giao diện router đã gửi datagram vào mạng con.

![Hình 7.14](images/fig_7_14.png)

*Hình 7.14 ♦ Dùng trường địa chỉ trong khung 802.11: Gửi khung giữa H1 và R1*

Internet · Bộ định tuyến (Router) · AP · H1 · R1 · BSS 1 · BSS 2 · AP

Giờ xét H1 phản hồi bằng cách chuyển datagram từ H1 tới R1.

- H1 tạo khung 802.11, điền address 1 và address 2 bằng MAC AP và MAC H1. Với address 3, H1 chèn MAC R1.

- Khi AP nhận khung 802.11, nó chuyển thành khung Ethernet. Trường nguồn khung là MAC H1, trường đích là MAC R1. Vậy address 3 cho AP biết địa chỉ MAC đích phù hợp khi dựng khung Ethernet.

Tóm lại, address 3 rất quan trọng để liên mạng BSS với LAN có dây.

#### Số thứ tự, Duration và trường điều khiển khung

Nhớ trong 802.11, khi trạm nhận đúng khung từ trạm khác, nó gửi xác nhận. Vì xác nhận có thể mất, trạm gửi có thể gửi nhiều bản một khung. Như khi bàn giao thức rdt2.1 (Mục 3.4.1), số thứ tự giúp bên nhận phân biệt khung mới và khung tái truyền. Trường sequence number trong khung 802.11 có vai trò giống tầng vận chuyển Chương 3 ở tầng liên kết. Nhớ giao thức 802.11 cho phép trạm gửi đặt chỗ kênh trong khoảng gồm thời gian truyền khung dữ liệu và thời gian truyền xác nhận. Giá trị duration nằm trong trường duration (cả khung dữ liệu và khung RTS, CTS). Như Hình 7.13, trường frame control gồm nhiều trường con. Ta nói vài từ về một số trường quan trọng; để đầy đủ, bạn nên xem đặc tả 802.11 [Held 2001; Crow 1997; IEEE 802.11 1999]. Trường type và subtype phân biệt khung liên kết, RTS, CTS, ACK và khung dữ liệu. Trường to và from định nghĩa nghĩa các trường địa chỉ khác nhau (nghĩa thay đổi theo ad hoc hay hạ tầng, và trong hạ tầng theo trạm hay AP gửi). Cuối cùng trường WEP cho biết có mã hóa hay không (WEP bàn ở Chương 8).

### 7.3.4 Tính di động trong cùng mạng con IP

Để tăng phạm vi vật lý LAN vô tuyến, công ty và trường học thường triển khai nhiều BSS trong cùng mạng con IP. Điều này đặt vấn đề di động giữa các BSS — trạm vô tuyến chuyển liền mạch từ BSS này sang BSS khác trong khi giữ phiên TCP đang chạy? Như ta sẽ thấy, di động được xử lý tương đối thẳng khi các BSS cùng mạng con. Khi trạm chuyển giữa mạng con, cần giao thức quản lý di động phức tạp hơn, như Mục 7.5 và 7.6. Giờ xét ví dụ cụ thể di động giữa BSS cùng mạng con. Hình 7.15 có hai BSS nối với nhau, host H1 di chuyển từ BSS1 sang BSS2. Vì thiết bị nối hai BSS không phải router, mọi trạm trong hai BSS, gồm AP, thuộc cùng mạng con IP. Khi H1 từ BSS1 sang BSS2, H1 có thể giữ địa chỉ IP và mọi kết nối TCP đang chạy. Nếu thiết bị liên kết là router, H1 phải lấy địa chỉ IP mới trên mạng con mới. Đổi địa chỉ làm gián đoạn (và cuối cùng chấm dứt) mọi kết nối TCP tại H1. Mục 7.6 sẽ thấy giao thức tầng mạng như mobile IP tránh vấn đề này. Nhưng cụ thể điều gì xảy ra khi H1 từ BSS1 sang BSS2? Khi H1 rời AP1, H1 phát hiện tín hiệu AP1 yếu dần và bắt đầu quét tín hiệu mạnh hơn. H1 nhận beacon từ AP2 (trong nhiều môi trường doanh nghiệp và đại học AP2 có cùng SSID với AP1). H1 hủy liên kết AP1 và liên kết AP2, giữ địa chỉ IP và duy trì phiên TCP. Điều này giải quyết bàn giao từ góc host và AP. Còn switch trong Hình 7.15? Làm sao biết host chuyển từ AP này sang AP khác? Nhớ Chương 6, switch «tự học» và tự dựng bảng chuyển tiếp. Tính năng này xử lý tốt di chuyển thỉnh thoảng (ví dụ nhân viên chuyển phòng ban); tuy nhiên switch không thiết kế cho người dùng di động cao muốn giữ TCP khi di chuyển giữa BSS. Để thấy vấn đề, nhớ trước khi di chuyển switch có mục bảng chuyển tiếp ghép địa chỉ MAC H1 với cổng switch tới H1. Nếu H1 ban đầu ở BSS1, datagram tới H1 được đưa qua AP1. Khi H1 liên kết BSS2, khung của H1 phải tới AP2. Một giải pháp (hơi «vá») là AP2 gửi khung Ethernet phát sóng với địa chỉ nguồn H1 tới switch ngay sau liên kết mới. Khi switch nhận khung, nó cập nhật bảng chuyển tiếp, cho phép tới H1 qua AP2. Nhóm chuẩn 802.11f đang phát triển giao thức liên-AP xử lý các vấn đề này và liên quan. Thảo luận trên tập trung di động trong cùng mạng con LAN. Nhớ VLAN, Mục 6.4.4, có thể nối các đảo LAN thành VLAN lớn trải vùng địa lý rộng. Di động giữa trạm gốc trong VLAN đó xử lý giống trên [Yu 2011].

![Hình 7.15](images/fig_7_15.png)

*Hình 7.15 ♦ Tính di động trong cùng mạng con*

BSS 1 · BSS 2 · H1 · Switch · AP 1 · AP 2

> **ĐỊNH VỊ: GPS VÀ ĐỊNH VỊ QUA WiFi (LOCATION DISCOVERY: GPS AND WIFI POSITIONING)**
>
> Nhiều ứng dụng di động dựa trên vị trí hữu ích và quan trọng nhất hiện nay là ứng dụng theo vị trí, gồm Foursquare, Yelp, Uber, Pokémon Go và Waze. Các ứng dụng này dùng API cho phép lấy trực tiếp vị trí địa lý hiện tại từ smartphone. Bạn có bao giờ thắc mắc smartphone lấy vị trí địa lý thế nào? Hiện nay bằng cách kết hợp hai hệ thống, Hệ thống định vị toàn cầu (Global Positioning System, GPS) và Hệ thống định vị WiFi (WiFi Positioning System, WPS). GPS, với chòm hơn 30 vệ tinh, phát vị trí và thông tin thời gian vệ tinh, mỗi máy thu GPS dùng để ước lượng vị trí địa lý. Chính phủ Hoa Kỳ tạo, duy trì hệ thống và cho mọi người có máy thu GPS truy cập miễn phí. Vệ tinh có đồng hồ nguyên tử rất ổn định, đồng bộ với nhau và với đồng hồ mặt đất. Vệ tinh cũng biết vị trí rất chính xác. Mỗi vệ tinh GPS liên tục phát sóng vô tuyến chứa thời gian và vị trí hiện tại. Nếu máy thu GPS nhận thông tin từ ít nhất bốn vệ tinh, nó giải phương trình tam giác hóa để ước lượng vị trí. Tuy nhiên GPS không luôn cho vị trí chính xác nếu không có tầm nhìn thẳng tới ít nhất bốn vệ tinh hoặc khi nhiễu từ hệ thống truyền thông tần số cao khác. Đặc biệt đúng ở đô thị, tòa nhà cao thường che tín hiệu GPS. Đây là lúc hệ thống định vị WiFi «cứu». Hệ thống định vị WiFi dùng cơ sở dữ liệu điểm truy cập WiFi, do các công ty Internet như Google, Apple và Microsoft duy trì độc lập. Mỗi cơ sở dữ liệu chứa thông tin hàng triệu điểm truy cập WiFi, gồm SSID và ước lượng vị trí địa lý. Để hiểu hệ thống dùng cơ sở dữ liệu đó thế nào, xét smartphone Android và dịch vụ vị trí Google. Từ mỗi điểm truy cập lân cận, smartphone nhận và đo cường độ tín hiệu beacon (Mục 7.3.1), beacon chứa SSID của điểm truy cập. Smartphone vì thế có thể liên tục gửi tới dịch vụ vị trí Google (trên cloud) thông điệp gồm SSID điểm truy cập lân cận và cường độ tín hiệu tương ứng. Nó cũng gửi vị trí GPS (từ sóng vệ tinh như trên) khi có. Dùng thông tin cường độ, Google ước lượng khoảng cách giữa smartphone và từng điểm truy cập WiFi. Từ các khoảng cách ước lượng, giải tam giác hóa để ước lượng vị trí smartphone. Cuối cùng ước lượng WiFi kết hợp với ước lượng vệ tinh GPS thành ước lượng tổng hợp, gửi lại smartphone cho ứng dụng theo vị trí. Bạn vẫn có thể thắc mắc Google (và Apple, Microsoft, v.v.) lấy và duy trì cơ sở dữ liệu điểm truy cập, đặc biệt vị trí địa lý điểm truy cập, thế nào? Với một điểm truy cập, mọi smartphone Android lân cận đều gửi tới dịch vụ vị trí Google cường độ tín hiệu nhận từ điểm truy cập và vị trí ước lượng của smartphone. Với hàng nghìn smartphone có thể đi qua điểm truy cập mỗi ngày, dịch vụ vị trí Google có rất nhiều dữ liệu để ước lượng vị trí điểm truy cập, lại bằng tam giác hóa. Vậy điểm truy cập giúp smartphone biết vị trí, và smartphone giúp điểm truy cập biết vị trí!
>
> **Lược sử tình huống (CASE HISTORY)**

### 7.3.5 Tính năng nâng cao trong 802.11

Chúng ta kết phần 802.11 bằng thảo luận ngắn hai khả năng nâng cao trong mạng 802.11. Như ta sẽ thấy, các khả năng không được đặc tả đầy đủ trong chuẩn 802.11 mà được hỗ trợ bởi cơ chế trong chuẩn. Điều này cho phép nhà cung cấp triển khai theo cách riêng (độc quyền), có lẽ lợi thế cạnh tranh.

#### Thích ứng tốc độ 802.11 (802.11 Rate Adaptation)

Ta đã thấy ở Hình 7.3 các kỹ thuật điều chế khác nhau (với tốc độ truyền khác nhau) phù hợp các kịch bản SNR khác nhau. Ví dụ người dùng 802.11 di động ban đầu cách trạm gốc 20 mét, SNR cao. Với SNR cao, người dùng giao tiếp trạm gốc bằng điều chế tầng vật lý cho tốc độ truyền cao trong khi BER thấp. Người dùng «hạnh phúc»! Giả sử người dùng di chuyển xa trạm gốc, SNR giảm khi khoảng cách tăng. Nếu kỹ thuật điều chế giữa trạm gốc và người dùng không đổi, BER sẽ không chấp nhận được khi SNR giảm, cuối cùng không khung nào nhận đúng. Vì vậy một số triển khai 802.11 có thích ứng tốc độ (rate adaptation), chọn thích ứng kỹ thuật điều chế tầng vật lý dựa trên đặc tính kênh hiện tại hoặc gần đây. Nếu nút gửi hai khung liên tiếp không nhận xác nhận (ngầm báo lỗi bit trên kênh), tốc độ truyền hạ xuống mức thấp hơn kế tiếp. Nếu mười khung liên tiếp được xác nhận, hoặc bộ đếm thời gian theo dõi thời gian từ lần hạ cuối hết hạn, tốc độ tăng lên mức cao hơn kế tiếp. Cơ chế thích ứng tốc độ cùng triết lý «thử» với kiểm soát tắc nghẽn TCP — khi điều kiện tốt (phản ánh qua ACK), tăng tốc độ truyền đến khi có điều «xấu» (thiếu ACK); khi «xấu», giảm tốc độ. Thích ứng tốc độ 802.11 và kiểm soát tắc nghẽn TCP giống đứa trẻ luôn «đòi thêm» bố mẹ (kẹo lúc nhỏ, giờ giấc về khuya lúc lớn) đến khi bố mẹ nói «Đủ!» và trẻ lùi bước (chỉ thử lại sau khi hy vọng điều kiện cải thiện!). Nhiều sơ đồ khác cũng được đề xuất cải thiện cơ chế điều chỉnh tốc độ tự động cơ bản [Kamerman 1997; Holland 2001; Lacage 2004].

#### Quản lý năng lượng (Power Management)

Năng lượng là tài nguyên quý trên thiết bị di động, nên chuẩn 802.11 có quản lý năng lượng cho phép nút 802.11 giảm thời gian các chức năng nghe, truyền, nhận và mạch khác phải «bật». Quản lý năng lượng 802.11 hoạt động như sau. Nút có thể luân phiên rõ ràng giữa trạng thái ngủ và thức (không khác sinh viên buồn ngủ trong lớp!). Nút báo AP sắp ngủ bằng cách đặt bit quản lý năng lượng (power-management) trong tiêu đề khung 802.11 thành 1. Bộ đếm thời gian trong nút được đặt để đánh thức nút ngay trước khi AP lên lịch gửi khung beacon (nhớ AP thường gửi beacon mỗi 100 mili giây). Vì AP biết từ bit truyền năng lượng nút sắp ngủ, AP biết không gửi khung tới nút đó và sẽ đệm khung dành cho host đang ngủ để truyền sau. Nút thức ngay trước khi AP gửi beacon, vào trạng thái hoạt động đầy đủ nhanh (khác sinh viên buồn ngủ, thức dậy chỉ cần 250 micro giây [Kamerman 1997]!). Khung beacon AP chứa danh sách nút có khung được đệm tại AP. Nếu không có khung đệm cho nút, nút có thể ngủ lại. Ngược lại, nút có thể yêu cầu rõ ràng gửi khung đệm bằng thông điệp polling tới AP. Với thời gian giữa hai beacon 100 mili giây, thời gian thức 250 micro giây và thời gian tương tự nhỏ để nhận beacon và kiểm tra không có khung đệm, nút không cần gửi hoặc nhận có thể ngủ 99% thời gian, tiết kiệm năng lượng đáng kể.

### 7.3.6 Mạng vùng cá nhân: Bluetooth

Mạng Bluetooth dường như nhanh chóng trở thành phần đời sống hàng ngày. Có lẽ bạn đã dùng Bluetooth như công nghệ «thay cáp» nối máy tính với bàn phím, chuột hoặc thiết bị ngoại vi vô tuyến khác. Hoặc dùng Bluetooth nối tai nghe, loa, đồng hồ hoặc dây đeo theo dõi sức khỏe với smartphone, hoặc nối smartphone với hệ thống âm thanh ô tô. Trong mọi trường hợp, Bluetooth hoạt động ở phạm vi ngắn (hàng chục mét trở xuống), công suất thấp và chi phí thấp. Vì vậy mạng Bluetooth đôi khi gọi là mạng vùng cá nhân vô tuyến (wireless personal area network, WPAN) hay piconet. Dù mạng Bluetooth nhỏ và tương đối đơn giản theo thiết kế, chúng gói nhiều kỹ thuật tầng liên kết đã học, gồm đa hợp phân thời (time division multiplexing, TDM) và phân chia tần (Mục 6.3.1), backoff ngẫu nhiên (Mục 6.3.2), polling (Mục 6.3.3), phát hiện và sửa lỗi (Mục 6.2), truyền dữ liệu tin cậy qua ACK và NAK (Mục 3.4.1). Và mới chỉ tầng liên kết Bluetooth! Mạng Bluetooth hoạt động trong băng vô tuyến ISM (Industrial, Scientific and Medical) 2,4 GHz không cần giấy phép cùng thiết bị gia đình như lò vi sóng, cửa garage và điện thoại không dây. Vì vậy Bluetooth được thiết kế rõ ràng có tính đến nhiễu. Kênh vô tuyến Bluetooth vận hành theo TDM, với khe thời gian 625 micro giây. Trong mỗi khe, bên gửi truyền trên một trong 79 kênh, kênh (tần số) đổi theo cách đã biết nhưng giả ngẫu nhiên từ khe sang khe. Dạng nhảy tần này, gọi là phổ trải tần nhảy tần (frequency-hopping spread spectrum, FHSS), dùng để nhiễu từ thiết bị hoặc đồ dùng khác trong băng ISM chỉ ảnh hưởng tối đa một tập con khe. Tốc độ dữ liệu Bluetooth có thể tới 3 Mbps. Mạng Bluetooth là mạng ad hoc — không cần hạ tầng mạng (ví dụ điểm truy cập). Thay vào đó thiết bị Bluetooth phải tự tổ chức thành piconet tối đa tám thiết bị hoạt động, như Hình 7.16. Một thiết bị được chỉ định làm master, các thiết bị còn lại là client. Nút master thực sự «cai trị» piconet — đồng hồ master xác định thời gian trong piconet (ví dụ biên khe TDM), xác định chuỗi nhảy tần từ khe sang khe, điều khiển thiết bị client vào piconet, điều khiển công suất (100 mW, 2,5 mW hoặc 1 mW) client truyền; và dùng polling cấp quyền client truyền sau khi được phép vào mạng. Ngoài thiết bị hoạt động, có thể có tới 255 thiết bị «đỗ» (parked) trong piconet. Thiết bị đỗ thường ở dạng «ngủ» tiết kiệm năng lượng (như quản lý năng lượng 802.11) và định kỳ thức theo lịch master để nhận thông điệp beacon từ master. Thiết bị đỗ không giao tiếp cho đến khi master đổi trạng thái từ đỗ sang hoạt động. Vì mạng ad hoc Bluetooth phải tự tổ chức, đáng xem cách chúng khởi tạo cấu trúc mạng. Khi master muốn tạo mạng Bluetooth, trước tiên phải xác định thiết bị Bluetooth nào trong tầm — bài toán khám phá láng giềng (neighbor discovery). Master làm bằng cách phát 32 thông điệp inquiry, mỗi thông điệp trên kênh tần số khác, và lặp chuỗi truyền tới 128 lần. Thiết bị client nghe trên tần số đã chọn, hy vọng nghe một inquiry của master trên tần số đó. Khi nghe inquiry, client backoff ngẫu nhiên 0 đến 0,3 giây (tránh va chạm với nút phản hồi khác, gợi backoff nhị phân Ethernet) rồi phản hồi master bằng thông điệp chứa ID thiết bị. Sau khi master khám phá mọi client tiềm năng trong tầm, nó mời client muốn tham gia piconet. Giai đoạn thứ hai gọi là Bluetooth paging, gợi client 802.11 liên kết trạm gốc. Qua paging, master báo client mẫu nhảy tần và đồng hồ gửi. Master bắt đầu paging bằng cách gửi lại 32 thông điệp mời paging giống hệt, mỗi thông điệp tới client cụ thể, lại dùng tần số khác vì client chưa học mẫu nhảy tần. Khi client trả lời ACK cho thông điệp mời paging, master gửi thông tin nhảy tần, đồng bộ đồng hồ và địa chỉ thành viên hoạt động cho client, cuối cùng poll client bằng mẫu nhảy tần để chắc client đã vào mạng. Trong thảo luận trên ta mới chạm mạng vô tuyến Bluetooth. Giao thức tầng cao hơn cung cấp truyền gói tin tin cậy, truyền phát âm thanh và video kiểu mạch, đổi mức công suất truyền, đổi trạng thái hoạt động/đỗ (và trạng thái khác), v.v. Phiên bản Bluetooth gần đây xử lý năng lượng thấp và bảo mật. Để biết thêm Bluetooth, độc giả quan tâm có thể xem [Bisdikian 2001, Colbach 2017, và Bluetooth 2020].

![Hình 7.16](images/fig_7_16.png)

*Hình 7.16 ♦ Một piconet Bluetooth*

Bán kính phủ sóng · Thiết bị master · Thiết bị client · Thiết bị đỗ (parked) · Chú thích: M · M C · C C C P · P P · P P