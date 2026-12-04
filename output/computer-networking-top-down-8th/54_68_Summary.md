# 6.8 Tóm tắt

Trong chương này, ta đã xem xét tầng liên kết — các dịch vụ của nó, các nguyên lý nền tảng chi phối hoạt động của nó, và một số giao thức cụ thể quan trọng dùng các nguyên lý này để hiện thực dịch vụ tầng liên kết. Ta thấy dịch vụ cơ bản của tầng liên kết là chuyển một datagram tầng mạng từ một nút (host, Switch, Router, điểm truy cập WiFi) tới nút kề. Ta thấy mọi giao thức tầng liên kết hoạt động bằng cách đóng gói (encapsulate) datagram tầng mạng trong một khung dữ liệu tầng liên kết trước khi truyền khung qua liên kết tới nút kề. Tuy nhiên, ngoài chức năng đóng khung chung này, ta học được các giao thức tầng liên kết khác nhau cung cấp dịch vụ truy cập liên kết, phân phối và truyền rất khác nhau. Sự khác biệt này một phần do đa dạng loại liên kết mà giao thức tầng liên kết phải vận hành. Một liên kết điểm–điểm đơn giản có một bên gửi và một bên nhận giao tiếp qua một “dây” duy nhất. Một liên kết truy cập đa truy cập được chia sẻ bởi nhiều bên gửi và nhận; do đó, giao thức tầng liên kết cho kênh đa truy cập có một giao thức (giao thức truy cập đa truy cập) để điều phối truy cập liên kết. Trong trường hợp MPLS, “liên kết” nối hai nút kề (ví dụ hai Router IP kề trong nghĩa IP — chúng là Router IP next-hop tới một đích nào đó) thực ra có thể là một mạng hoàn chỉnh. Theo một nghĩa, việc coi một mạng như một liên kết không có gì lạ. Liên kết điện thoại nối modem/máy tính gia đình tới modem/Router từ xa, chẳng hạn, thực ra là một đường đi qua mạng điện thoại phức tạp và tinh vi.

Trong các nguyên lý nền tảng giao tiếp tầng liên kết, ta đã xem kỹ thuật phát hiện và sửa lỗi, giao thức truy cập đa truy cập, địa chỉ tầng liên kết, ảo hóa (VLAN), và xây dựng mạng LAN chuyển mạch mở rộng cùng mạng trung tâm dữ liệu. Phần lớn trọng tâm hiện nay ở tầng liên kết là các mạng chuyển mạch này. Về phát hiện/sửa lỗi, ta xem cách có thể thêm bit vào tiêu đề khung để phát hiện, và trong một số trường hợp sửa, lỗi lật bit có thể xảy ra khi khung được truyền qua liên kết. Ta lướt qua các sơ đồ parity và checksum đơn giản, cũng như kiểm tra dư vòng (CRC — Cyclic Redundancy Check) bền hơn. Sau đó ta chuyển sang chủ đề giao thức truy cập đa truy cập. Ta nhận diện và nghiên cứu ba hướng rộng để điều phối truy cập kênh quảng bá: phân vùng kênh (TDM, FDM), truy cập ngẫu nhiên (các giao thức ALOHA và giao thức CSMA), và luân phiên (polling và truyền token). Ta nghiên cứu mạng truy cập cáp và thấy nó dùng nhiều phương pháp truy cập đa truy cập này. Ta thấy hệ quả của việc nhiều nút chia sẻ một kênh quảng bá là cần cung cấp địa chỉ nút ở tầng liên kết. Ta học địa chỉ tầng liên kết khá khác địa chỉ tầng mạng và, trong trường hợp Internet, một giao thức đặc biệt (ARP — Address Resolution Protocol) được dùng để chuyển đổi giữa hai dạng địa chỉ này, và ta nghiên cứu chi tiết giao thức Ethernet rất thành công. Sau đó ta xem các nút chia sẻ kênh quảng bá tạo thành LAN thế nào và nhiều LAN có thể nối với nhau thành LAN lớn hơn — tất cả mà không cần can thiệp định tuyến tầng mạng để nối các nút cục bộ này. Ta cũng học cách tạo nhiều VLAN ảo trên một hạ tầng LAN vật lý duy nhất. Ta kết thúc nghiên cứu tầng liên kết bằng trọng tâm vào cách mạng MPLS cung cấp dịch vụ tầng liên kết khi chúng nối các Router IP, và tổng quan thiết kế mạng cho các trung tâm dữ liệu khổng lồ ngày nay. Ta khép lại chương này (và thực ra cả năm chương đầu) bằng cách liệt kê nhiều giao thức cần thiết để tải một trang Web đơn giản.

Sau khi đã qua tầng liên kết, hành trình xuống ngăn xếp giao thức của ta giờ đã xong! Chắc chắn, tầng vật lý nằm dưới tầng liên kết, nhưng chi tiết tầng vật lý có lẽ nên để cho khóa khác (ví dụ lý thuyết truyền thông, thay vì mạng máy tính). Tuy nhiên, ta đã chạm tới vài khía cạnh tầng vật lý trong chương này và ở Chương 1 (thảo luận về môi trường vật lý ở Mục 1.2). Ta sẽ xem lại tầng vật lý khi nghiên cứu đặc tính liên kết không dây ở chương sau.

Dù hành trình xuống ngăn xếp giao thức đã kết thúc, việc học mạng máy tính của ta chưa hết. Trong ba chương sau, ta đề cập mạng không dây, an ninh mạng và mạng đa phương tiện. Bốn chủ đề này không gói gọn tiện trong một tầng; thực tế mỗi chủ đề cắt ngang nhiều tầng. Hiểu các chủ đề này (được giới thiệu như chủ đề nâng cao trong một số sách mạng) do đó đòi hỏi nền vững ở mọi tầng ngăn xếp giao thức — nền mà việc học tầng liên kết của ta giờ đã hoàn tất!

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 6

#### Mục 6.1–6.2

**R1.** Xét ví von vận tải ở Mục 6.1.1. Nếu hành khách tương tự datagram, thì cái gì tương tự khung dữ liệu tầng liên kết?

**R2.** Nếu mọi liên kết trên Internet đều cung cấp dịch vụ phân phối tin cậy, dịch vụ phân phối tin cậy của TCP có thừa không? Vì sao có hoặc vì sao không?

**R3.** Một số dịch vụ có thể mà giao thức tầng liên kết cung cấp cho tầng mạng là gì? Trong số các dịch vụ tầng liên kết này, dịch vụ nào có dịch vụ tương ứng trong IP? Trong TCP?

#### Mục 6.3

**R4.** Giả sử hai nút bắt đầu truyền đồng thời một gói tin độ dài \(L\) trên kênh quảng bá tốc độ \(R\). Gọi độ trễ lan truyền giữa hai nút là \(d_{\mathrm{prop}}\). Có va chạm không nếu \(d_{\mathrm{prop}} < L/R\)? Vì sao có hoặc vì sao không?

**R5.** Ở Mục 6.3, ta liệt kê bốn đặc tính mong muốn của kênh quảng bá. Slotted ALOHA có đặc tính nào trong số này? Truyền token có đặc tính nào?

**R6.** Trong CSMA/CD, sau va chạm thứ năm, xác suất một nút chọn \(K = 4\) là bao nhiêu? Kết quả \(K = 4\) tương ứng độ trễ bao nhiêu giây trên Ethernet 10 Mbps?

**R7.** Mô tả giao thức polling và truyền token bằng ví von tương tác trong tiệc cocktail.

**R8.** Vì sao giao thức vòng token sẽ kém hiệu quả nếu LAN có chu vi rất lớn?

#### Mục 6.4

**R9.** Không gian địa chỉ MAC lớn cỡ nào? Không gian địa chỉ IPv4? IPv6?

**R10.** Giả sử các nút A, B và C đều gắn cùng một LAN quảng bá (qua adapter của chúng). Nếu A gửi hàng nghìn datagram IP tới B với mỗi khung đóng gói có địa chỉ tới địa chỉ MAC của B, adapter của C có xử lý các khung này không? Nếu có, adapter của C có đưa datagram IP trong các khung này lên tầng mạng của C không? Câu trả lời thay đổi thế nào nếu A gửi khung với địa chỉ MAC quảng bá?

**R11.** Vì sao truy vấn ARP được gửi trong khung quảng bá? Vì sao phản hồi ARP được gửi trong khung có địa chỉ MAC đích cụ thể?

**R12.** Đối với mạng ở Hình 6.19, Router có hai mô-đun ARP, mỗi mô-đun có bảng ARP riêng. Có thể cùng một địa chỉ MAC xuất hiện trong cả hai bảng không?

**R13.** So sánh cấu trúc khung của 10BASE-T, 100BASE-T và Gigabit Ethernet. Chúng khác nhau thế nào?

**R14.** Xét Hình 6.15. Có bao nhiêu mạng con, theo nghĩa địa chỉ ở Mục 4.3?

![Hình 6.15](images/fig_6_15.png)

*Hình 6.15 ♦ Mạng tổ chức nối với nhau bằng bốn Switch*

**R15.** Số VLAN tối đa có thể cấu hình trên Switch hỗ trợ giao thức 802.1Q là bao nhiêu? Vì sao?

**R16.** Giả sử \(N\) Switch hỗ trợ \(K\) nhóm VLAN cần nối với nhau qua giao thức trunking. Cần bao nhiêu cổng để nối các Switch? Biện minh.

### Bài tập

**P1.** Giả sử nội dung thông tin của gói tin là mẫu bit 1110 0110 1001 0101 và đang dùng sơ đồ parity chẵn. Giá trị của trường chứa bit parity trong trường hợp parity hai chiều là gì? Câu trả lời của bạn nên dùng trường checksum độ dài tối thiểu.

**P2.** Chứng minh (cho ví dụ khác Hình 6.5) rằng kiểm tra parity hai chiều có thể sửa và phát hiện lỗi một bit. Chứng minh (cho ví dụ) lỗi hai bit có thể phát hiện được nhưng không sửa được.

**P3.** Giả sử phần thông tin của gói tin (\(D\) trong Hình 6.3) chứa 10 byte gồm biểu diễn nhị phân ASCII 8 bit không dấu của chuỗi “Internet.” Tính checksum Internet cho dữ liệu này.

**P4.** Xét bài trước, nhưng thay vào đó giả sử 10 byte này chứa

a. biểu diễn nhị phân của các số 1 đến 10.

b. biểu diễn ASCII của các chữ cái B đến K (chữ hoa).

c. biểu diễn ASCII của các chữ cái b đến k (chữ thường).

d. Tính checksum Internet cho dữ liệu này.

**P5.** Xét bộ sinh 5 bit, \(G = 10011\), và giả sử \(D\) có giá trị 1010101010. Giá trị của \(R\) là gì?

**P6.** Xét bài trước, nhưng giả sử \(D\) có giá trị

a. 1000100101.

b. 0101101010.

c. 0110100011.

**P7.** Trong bài này, ta khám phá một số tính chất của CRC. Với bộ sinh \(G\) (= 1001) cho ở Mục 6.2.3, trả lời các câu sau.

a. Vì sao nó có thể phát hiện mọi lỗi một bit trong dữ liệu \(D\)?

b. \(G\) trên có phát hiện mọi số lẻ bit lỗi không? Vì sao?

**P8.** Ở Mục 6.3, ta phác thảo dẫn chứng hiệu suất slotted ALOHA. Trong bài này ta hoàn tất dẫn chứng.

a. Nhắc lại khi có \(N\) nút hoạt động, hiệu suất slotted ALOHA là \(Np(1 - p)^{N-1}\). Tìm giá trị \(p\) tối đa hóa biểu thức này.

b. Dùng giá trị \(p\) tìm được ở (a), tìm hiệu suất slotted ALOHA khi cho \(N\) tiến tới vô cực. Gợi ý: \((1 - 1/N)^N\) tiến tới \(1/e\) khi \(N\) tiến tới vô cực.

**P9.** Chứng minh hiệu suất tối đa của pure ALOHA là \(1/(2e)\). Lưu ý: Bài này dễ nếu bạn đã làm bài trên!

**P10.** Xét hai nút A và B dùng giao thức slotted ALOHA để tranh kênh. Giả sử nút A có nhiều dữ liệu cần truyền hơn nút B, và xác suất truyền lại \(p_A\) của A lớn hơn \(p_B\) của B.

a. Đưa công thức thông lượng trung bình của nút A. Tổng hiệu suất của giao thức với hai nút này là gì?

b. Nếu \(p_A = 2p_B\), thông lượng trung bình của A có gấp đôi B không? Vì sao có hoặc vì sao không? Nếu không, làm sao chọn \(p_A\) và \(p_B\) để điều đó xảy ra?

c. Nói chung, giả sử có \(N\) nút, trong đó nút A có xác suất truyền lại \(2p\) và mọi nút khác có xác suất \(p\). Đưa biểu thức tính thông lượng trung bình của A và của bất kỳ nút khác.

**P11.** Giả sử bốn nút hoạt động — A, B, C và D — tranh kênh bằng slotted ALOHA. Giả sử mỗi nút có vô hạn gói tin cần gửi. Mỗi nút cố truyền trong mỗi slot với xác suất \(p\). Slot đầu đánh số 1, slot thứ hai đánh số 2, v.v.

a. Xác suất nút A thành công lần đầu ở slot 4 là gì?

b. Xác suất một nút nào đó (A, B, C hoặc D) thành công ở slot 5 là gì?

c. Xác suất lần thành công đầu tiên ở slot 4 là gì?

d. Hiệu suất của hệ bốn nút này là gì?

**P12.** Vẽ đồ thị hiệu suất slotted ALOHA và pure ALOHA theo hàm của \(p\) cho các giá trị \(N\) sau:

a. \(N = 10\).

b. \(N = 30\).

c. \(N = 50\).

**P13.** Xét kênh quảng bá có \(N\) nút và tốc độ truyền \(R\) bps. Giả sử kênh quảng bá dùng polling (với thêm một nút polling) cho truy cập đa truy cập. Giả sử thời gian từ khi một nút hoàn tất truyền tới khi nút kế được phép truyền (tức độ trễ polling) là \(d_{\mathrm{poll}}\). Giả sử trong một vòng polling, một nút cho phép truyền tối đa \(Q\) bit. Thông lượng tối đa của kênh quảng bá là gì?

**P14.** Xét ba LAN nối với nhau bởi hai Router, như Hình 6.33.

![Hình 6.33](images/fig_6_33.png)

*Hình 6.33 ♦ Ba mạng con, nối với nhau bởi các bộ định tuyến*

a. Gán địa chỉ IP cho mọi giao diện. Với Mạng con 1 dùng địa chỉ dạng 192.168.1.xxx; Mạng con 2 dùng 192.168.2.xxx; Mạng con 3 dùng 192.168.3.xxx.

b. Gán địa chỉ MAC cho mọi adapter.

c. Xét gửi datagram IP từ Host E tới Host B. Giả sử mọi bảng ARP đã cập nhật. Liệt kê mọi bước, tương tự ví dụ một Router ở Mục 6.4.1.

d. Lặp lại (c), giả sử bảng ARP trên host gửi rỗng (các bảng khác cập nhật).

**P15.** Xét Hình 6.33. Giờ ta thay Router giữa mạng con 1 và 2 bằng Switch S1, và gọi Router giữa mạng con 2 và 3 là R1.

a. Xét gửi datagram IP từ Host E tới Host F. Host E có nhờ Router R1 chuyển tiếp datagram không? Vì sao? Trong khung Ethernet chứa datagram IP, địa chỉ IP và MAC nguồn/đích là gì?

b. Giả sử E muốn gửi datagram IP tới B và giả sử bộ đệm ARP của E không chứa địa chỉ MAC của B. E có thực hiện truy vấn ARP để tìm địa chỉ MAC của B không? Vì sao? Trong khung Ethernet (chứa datagram IP đích tới B) được giao tới Router R1, địa chỉ IP và MAC nguồn/đích là gì?

c. Giả sử Host A muốn gửi datagram IP tới Host B, và bộ đệm ARP của A không chứa MAC của B, cũng như bộ đệm ARP của B không chứa MAC của A. Hơn nữa giả sử bảng chuyển tiếp của Switch S1 chỉ có mục cho Host B và Router R1. Do đó A sẽ quảng bá thông điệp yêu cầu ARP. Switch S1 sẽ làm gì khi nhận thông điệp yêu cầu ARP? Router R1 có nhận thông điệp yêu cầu ARP này không? Nếu có, R1 có chuyển tiếp thông điệp sang Mạng con 3 không? Khi Host B nhận thông điệp yêu cầu ARP, nó gửi phản hồi ARP về A. Nhưng nó có gửi truy vấn ARP để hỏi MAC của A không? Vì sao? Switch S1 sẽ làm gì khi nhận phản hồi ARP từ Host B?

**P16.** Xét bài trước, nhưng giả sử Router giữa mạng con 2 và 3 được thay bằng Switch. Trả lời các câu (a)–(c) của bài trước trong ngữ cảnh mới này.

**P17.** Nhắc lại với giao thức CSMA/CD, adapter chờ \(K \cdot 512\) bit-time sau va chạm, trong đó \(K\) được rút ngẫu nhiên. Với \(K = 100\), adapter chờ bao lâu trước khi quay lại Bước 2 trên kênh quảng bá 100 Mbps? Trên kênh 1 Gbps?

**P18.** Giả sử các nút A và B trên cùng kênh quảng bá 10 Mbps, độ trễ lan truyền giữa hai nút là 325 bit-time. Giả sử dùng CSMA/CD và gói Ethernet cho kênh quảng bá này. Giả sử nút A bắt đầu truyền khung và, trước khi xong, nút B bắt đầu truyền khung. A có thể truyền xong trước khi phát hiện B đã truyền không? Vì sao có hoặc vì sao không? Nếu có, A sai lầm tin khung của mình được truyền thành công không va chạm. Gợi ý: Giả sử tại thời điểm \(t = 0\) bit, A bắt đầu truyền khung. Trong trường hợp xấu nhất, A truyền khung kích thước tối thiểu 512 + 64 bit-time. Vậy A hoàn tất khung tại \(t = 512 + 64\) bit-time. Do đó câu trả lời là không, nếu tín hiệu của B tới A trước bit-time \(t = 512 + 64\). Trong trường hợp xấu nhất, khi nào tín hiệu của B tới A?

**P19.** Giả sử các nút A và B trên cùng kênh quảng bá 10 Mbps, độ trễ lan truyền giữa hai nút là 245 bit-time. Giả sử A và B gửi khung Ethernet đồng thời, khung va chạm, rồi A và B chọn giá trị \(K\) khác nhau trong thuật toán CSMA/CD. Giả sử không có nút khác hoạt động, lần truyền lại từ A và B có va chạm không? Cho mục đích bài toán, làm việc với ví dụ sau. Giả sử A và B bắt đầu truyền tại \(t = 0\) bit-time. Cả hai phát hiện va chạm tại \(t = 245\) bit-time. Giả sử \(K_A = 0\) và \(K_B = 1\). B lên lịch truyền lại lúc nào? A bắt đầu truyền lúc nào? (Lưu ý: Các nút phải chờ kênh rảnh sau khi quay Bước 2 — xem giao thức.) Tín hiệu của A tới B lúc nào? B có kiềm chế không truyền đúng thời điểm đã lên lịch không?

**P20.** Trong bài này, bạn dẫn chứng hiệu suất của giao thức truy cập đa truy cập kiểu CSMA/CD. Trong giao thức này, thời gian được chia slot và mọi adapter đồng bộ slot. Khác slotted ALOHA, độ dài một slot (giây) nhỏ hơn nhiều thời gian khung (thời gian truyền một khung). Gọi \(S\) là độ dài slot. Giả sử mọi khung có độ dài hằng \(L = kRS\), trong đó \(R\) là tốc độ truyền kênh và \(k\) là số nguyên lớn. Giả sử có \(N\) nút, mỗi nút có vô hạn khung cần gửi. Ta cũng giả sử \(d_{\mathrm{prop}} < S\), để mọi nút phát hiện va chạm trước hết slot. Giao thức như sau:

- Nếu trong một slot không nút nào chiếm kênh, mọi nút tranh kênh; cụ thể mỗi nút truyền trong slot với xác suất \(p\). Nếu đúng một nút truyền trong slot, nút đó chiếm kênh cho \(k - 1\) slot kế và truyền hết khung.

- Nếu một nút chiếm kênh, mọi nút khác không truyền cho đến khi nút chiếm kênh truyền xong khung. Sau khi nút đó truyền xong, mọi nút tranh kênh. Lưu ý kênh luân phiên giữa hai trạng thái: trạng thái có ích, kéo dài đúng \(k\) slot, và trạng thái không có ích, kéo dài số slot ngẫu nhiên. Hiệu suất kênh là tỉ số \(k/(k + x)\), với \(x\) là số slot không có ích liên tiếp kỳ vọng.

a. Với \(N\) và \(p\) cố định, xác định hiệu suất giao thức này.

b. Với \(N\) cố định, xác định \(p\) tối đa hóa hiệu suất.

c. Dùng \(p\) (là hàm của \(N\)) tìm được ở (b), xác định hiệu suất khi \(N\) tiến tới vô cực.

d. Chứng minh hiệu suất này tiến tới 1 khi độ dài khung lớn.

**P21.** Xét Hình 6.33 trong bài P14. Cung cấp địa chỉ MAC và IP cho giao diện tại Host A, cả hai Router và Host F. Giả sử Host A gửi datagram tới Host F. Cho địa chỉ MAC nguồn và đích trong khung đóng gói datagram IP này khi khung được truyền (i) từ A tới Router trái, (ii) từ Router trái tới Router phải, (iii) từ Router phải tới F. Cũng cho địa chỉ IP nguồn và đích trong datagram IP đóng gói trong khung tại mỗi thời điểm.

**P22.** Giả sử Router ngoài cùng bên trái ở Hình 6.33 được thay bằng Switch. Host A, B, C, D và Router phải đều nối sao vào Switch này. Cho địa chỉ MAC nguồn và đích trong khung đóng gói datagram IP khi khung được truyền (i) từ A tới Switch, (ii) từ Switch tới Router phải, (iii) từ Router phải tới F. Cũng cho địa chỉ IP nguồn và đích trong datagram IP đóng gói trong khung tại mỗi thời điểm.

**P23.** Xét Hình 6.15. Giả sử mọi liên kết là 1 Gbps. Thông lượng tổng hợp tối đa có thể đạt giữa 9 host và 2 máy chủ trong mạng này là bao nhiêu? Bạn có thể giả sử mọi host hoặc máy chủ có thể gửi tới mọi host hoặc máy chủ khác. Vì sao?

**P24.** Giả sử ba Switch khoa ở Hình 6.15 được thay bằng hub. Mọi liên kết là 1 Gbps. Trả lời câu hỏi trong bài P23.

**P25.** Giả sử mọi Switch ở Hình 6.15 được thay bằng hub. Mọi liên kết là 1 Gbps. Trả lời câu hỏi trong bài P23.

**P26.** Xét hoạt động Switch học trong mạng có 6 nút A đến F nối sao vào Switch Ethernet. Giả sử (i) B gửi khung tới E, (ii) E trả lời khung tới B, (iii) A gửi khung tới B, (iv) B trả lời khung tới A. Bảng Switch ban đầu rỗng. Cho trạng thái bảng Switch trước và sau mỗi sự kiện. Với mỗi sự kiện, xác định liên kết mà khung truyền sẽ được chuyển tiếp, và biện minh ngắn gọn.

**P27.** Trong bài này, ta khám phá dùng gói nhỏ cho ứng dụng Voice-over-IP. Một nhược điểm kích thước gói nhỏ là phần lớn băng thông liên kết bị tiêu tốn bởi byte overhead. Giả sử gói gồm \(P\) byte và 5 byte tiêu đề.

a. Xét gửi trực tiếp nguồn thoại mã hóa số. Giả sử nguồn mã hóa với tốc độ hằng 128 kbps. Giả sử mỗi gói được lấp đầy hoàn toàn trước khi nguồn đưa gói vào mạng. Thời gian lấp gói là độ trễ packetization. Theo \(P\), xác định độ trễ packetization tính bằng mili giây.

b. Độ trễ packetization lớn hơn 20 ms có thể gây tiếng vang đáng chú ý và khó chịu. Xác định độ trễ packetization cho \(L = 1{,}500\) byte (tương ứng gói Ethernet cỡ tối đa) và cho \(L = 50\) (tương ứng gói ATM).

c. Tính độ trễ store-and-forward tại một Switch duy nhất với tốc độ liên kết \(R = 622\) Mbps cho \(L = 1{,}500\) byte và cho \(L = 50\) byte.

d. Nhận xét ưu điểm của kích thước gói nhỏ.

**P28.** Xét VLAN một Switch đơn ở Hình 6.25, và giả sử Router bên ngoài nối cổng 1 của Switch. Gán địa chỉ IP cho host EE và CS cùng giao diện Router. Truy vết các bước ở cả tầng mạng và tầng liên kết để chuyển datagram IP từ host EE tới host CS (Gợi ý: Đọc lại thảo luận Hình 6.19 trong sách).

![Hình 6.25](images/fig_6_25.png)

*Hình 6.25 ♦ Một Switch với hai VLAN được cấu hình*

**P29.** Xét mạng MPLS ở Hình 6.29, và giả sử Router R5 và R6 giờ đã bật MPLS. Giả sử ta muốn kỹ thuật lưu lượng sao cho gói từ R6 đích A được chuyển tới A qua R6-R4-R3-R1, và gói từ R5 đích A qua R5-R4-R2-R1. Cho bảng MPLS tại R5 và R6, cùng bảng sửa đổi tại R4, để điều này khả thi.

![Hình 6.29](images/fig_6_29.png)

*Hình 6.29 ♦ Chuyển tiếp có MPLS*

**P30.** Xét lại cùng kịch bản bài trước, nhưng giả sử gói từ R6 đích D được chuyển qua R6-R4-R3, trong khi gói từ R5 đích D qua R4-R2-R1-R3. Cho bảng MPLS ở mọi Router để điều này khả thi.

**P31.** Trong bài này, bạn ghép nhiều điều đã học về giao thức Internet. Giả sử bạn bước vào phòng, nối Ethernet, và muốn tải trang Web. Các bước giao thức nào diễn ra, từ khi bật máy tính tới khi có trang Web? Giả sử không có gì trong bộ đệm DNS hoặc trình duyệt khi bạn bật máy. (Gợi ý: Các bước gồm Ethernet, DHCP, ARP, DNS, TCP và HTTP. Chỉ rõ trong các bước bạn lấy địa chỉ IP và MAC của Router gateway thế nào.)

**P32.** Xét mạng trung tâm dữ liệu topology phân cấp ở Hình 6.30. Giả sử có 80 cặp luồng, mười luồng giữa tủ thứ nhất và thứ chín, mười luồng giữa tủ thứ hai và thứ mười, v.v. Hơn nữa giả sử mọi liên kết trong mạng là 10 Gbps, trừ liên kết giữa host và TOR Switch là 1 Gbps.

![Hình 6.30](images/fig_6_30.png)

*Hình 6.30 ♦ Mạng trung tâm dữ liệu với topology phân cấp*

a. Mỗi luồng cùng tốc độ dữ liệu; xác định tốc độ tối đa của một luồng.

b. Với cùng mẫu lưu lượng, xác định tốc độ tối đa của một luồng cho topology kết nối dày ở Hình 6.31.

![Hình 6.31](images/fig_6_31.png)

*Hình 6.31 ♦ Topology mạng dữ liệu kết nối dày đặc*

c. Giả sử có mẫu lưu lượng tương tự nhưng gồm 20 host trên mỗi tủ và 160 cặp luồng. Xác định tốc độ luồng tối đa cho hai topology.

**P33.** Xét mạng phân cấp ở Hình 6.30 và giả sử trung tâm dữ liệu cần hỗ trợ e-mail và phân phối video cùng ứng dụng khác. Giả sử bốn tủ máy chủ dành cho e-mail và bốn tủ cho video. Với mỗi ứng dụng, cả bốn tủ phải nằm dưới một Switch tầng 2 vì liên kết tầng 2–tầng 1 không đủ băng thông cho lưu lượng nội ứng dụng. Với e-mail, giả sử 99,9 phần trăm thời gian chỉ dùng ba tủ, và ứng dụng video có mẫu dùng giống hệt.

a. E-mail cần tủ thứ tư trong phần trăm thời gian nào? Video thì sao?

b. Giả sử dùng e-mail và video độc lập, trong phần trăm thời gian nào (tương đương xác suất) cả hai ứng dụng cần tủ thứ tư?

c. Giả sử chấp nhận ứng dụng thiếu máy chủ 0,001 phần trăm thời gian hoặc ít hơn (gây hiếm khi suy giảm hiệu năng). Thảo luận cách dùng topology Hình 6.31 để chỉ gán bảy tủ chung cho hai ứng dụng (giả sử topology hỗ trợ mọi lưu lượng).

## Bài lab Wireshark: 802.11 và Ethernet

Trên trang Web của giáo trình, http://www.pearsonhighered.com/cs-resources/, bạn sẽ tìm bài lab Wireshark khảo sát hoạt động giao thức IEEE 802.3 và định dạng khung Wireshark. Bài lab Wireshark thứ hai xem trace gói tin lấy trong kịch bản mạng gia đình.

## Phỏng vấn Albert Greenberg

Albert Greenberg là Phó Chủ tịch Công ty Microsoft phụ trách Mạng Azure. Ông lãnh đạo phát triển cho nhóm Mạng Azure, chịu trách nhiệm R&D mạng tại Microsoft — trong và giữa các trung tâm dữ liệu và site biên; mạng mặt đất và cáp ngầm toàn cầu; mạng quang; offload FPGA và SmartNIC; truy cập và mạng đám mây lai; mạng host và ảo hóa mạng; cân bằng tải ứng dụng và thiết bị ảo mạng; dịch vụ và phân tích mạng; dịch vụ bảo mật; mạng container; mạng phân phối nội dung; mạng biên gồm tăng tốc ứng dụng và 5G, cùng mạng first party. Để đáp ứng thách thức linh hoạt và chất lượng ở quy mô đám mây, nhóm ông đã phát triển và áp dụng phần cứng tùy chỉnh, học máy và nguồn mở. Albert chuyển sang Microsoft năm 2007 để đổi mới trên Đám mây và đưa mạng xuống host (ảo hóa mạng), ý tưởng — trong số nhiều ý tưởng — xuất hiện trong bài VL2 của ông và nền tảng cho mạng Đám mây ngày nay. Trước khi gia nhập Microsoft, Albert làm việc tại Bell Labs và AT&T Labs với tư cách AT&T Fellow. Ông giúp xây hệ thống và công cụ vận hành mạng AT&T, và tiên phong kiến trúc và hệ thống nền móng cho mạng định nghĩa bằng phần mềm (SDN). Ông có bằng AB Toán học Đại học Dartmouth và PhD Khoa học Máy tính Đại học Washington. Albert là thành viên Học viện Kỹ thuật Quốc gia Hoa Kỳ và ACM Fellow. Ông nhận Giải Máy tính và Truyền thông Koji Kobayashi IEEE, Giải ACM SIGCOMM và các giải bài báo Test of Time ACM SIGCOMM và SIGMETRICS. Albert và vợ Kathryn tự hào là cha mẹ của bốn con gái. Ông lớn lên ở New Orleans. Dù Seattle Seahawks là đội của ông, ông vẫn không quên tình cảm với Saints.

**Điều gì khiến bạn chuyên sâu vào mạng máy tính?**

Tôi luôn thích giải quyết vấn đề thực tế, và cũng thích toán học. Tôi thấy lĩnh vực mạng có nhiều chỗ và phạm vi để làm cả hai. Sự pha trộn đó rất hấp dẫn. Khi làm PhD tại Đại học Washington, tôi được hưởng ảnh hưởng của Ed Lazowska về phía hệ thống, và Richard Ladner cùng Martin Tompa về phía toán và lý thuyết. Một dự án môn thạc sĩ của tôi là làm hai máy cùng hãng nói chuyện với nhau. Giờ có vẻ bạn không cản được máy giao tiếp!

**Bạn có lời khuyên gì cho sinh viên bước vào lĩnh vực mạng/Internet?**

Bộ mặt của mạng đang đổi. Nó trở thành môi trường rất đa dạng, hòa nhập và mở. Tôi nói theo hai nghĩa. Thứ nhất, ta sẽ thấy đa dạng hơn nhiều giữa nhà phát triển và nhà nghiên cứu mạng, gồm phụ nữ và các nhóm thiểu số khác trong công nghệ. Tôi tự hào về đa dạng và hòa nhập của nhóm tại Microsoft, và các nhóm trước đây tại AT&T. Đa dạng giúp ta bền hơn, thích ứng thay đổi tốt hơn, và quyết định tốt hơn. Thứ hai, người ta có thể mang đa dạng kỹ năng và sở thích kỹ thuật vào mạng. Sở thích có thể là kiến trúc, ngôn ngữ lập trình, quang học, phương pháp hình thức, khoa học dữ liệu, AI, hoặc thiết kế hệ thống chịu lỗi và tin cậy. Hệ thống nguồn mở có tác động to lớn. SONiC, sáng kiến nguồn mở hệ điều hành mạng dựa trên Linux, là ví dụ hay. Đọc sách này, và mang toàn bộ kỹ năng, kinh nghiệm và kiến thức của bạn để tạo mạng tương lai. SDN và tách rời (disaggregation) mang lại đa dạng và cởi mở. Thật thú vị.

**Bạn mô tả một hoặc hai dự án thú vị nhất trong sự nghiệp? Thách thức lớn nhất là gì?**

Đám mây là điều lớn nhất xuất hiện từ lâu. Thách thức ở đó vượt trội so với thách thức hệ thống khác tôi từng làm, một phần vì đám mây gộp nhiều khía cạnh hệ thống. Kịch bản đám mây kéo căng thách thức mạng đáng kể. Công nghệ mạng truyền thống chỉ là một phần; thực tế hôm nay còn có hệ điều hành và hệ phân tán, kiến trúc, hiệu năng, bảo mật, độ tin cậy, học máy, khoa học dữ liệu và quản trị — cả ngăn xếp. Nếu trước đây ta coi các lĩnh vực riêng lẻ như “vườn”, ta có thể coi đám mây là “trang trại” gồm các vườn tuyệt vời đó. Lo ngại vận hành khi thiết kế, giám sát và quản trị hệ thống toàn cầu siêu tin cậy là then chốt, vì đám mây là hạ tầng quan trọng cho chính phủ, công nghiệp, giáo dục và hơn thế. Tất cả phải vững chắc; phải an toàn; phải đáng tin. Phần mềm là chìa khóa để giám sát và quản trị hiệu quả đám mây khổng lồ. Ở đây SDN đóng vai trò trung tâm trong quản trị và cấp phát quy mô lớn, tạo ra, về bản chất, trung tâm dữ liệu định nghĩa bằng phần mềm. Phần mềm cũng cho phép ta đổi mới nhanh.

**Bạn hình dung tương lai mạng và Internet thế nào? Thách thức/trở ngại lớn nào phía trước, đặc biệt ở mạng trung tâm dữ liệu và mạng biên?**

Tôi đã nói về Đám mây, và ta mới khoảng 10% hành trình tiến hóa. Dù vậy, rõ ràng phân chia công việc trong hệ end-to-end sẽ là vấn đề ngày càng quan trọng. Bao nhiêu tính toán và lưu trữ diễn ra trong ứng dụng và tại end-host? Bao nhiêu ở thành phần đám mây tại “biên” mạng, tại hoặc gần end-host hoặc container? Bao nhiêu trong trung tâm dữ liệu? Tất cả được điều phối thế nào? Ta sẽ thấy điện toán đám mây được đẩy gần biên hơn và “tăng trưởng ngang” — hệ sinh thái tính toán/dữ liệu/mạng end-to-end phong phú hơn — không chỉ tăng trưởng trong trung tâm dữ liệu. Đây sẽ là vùng đổi mới lớn. Mạng không dây 5G sẽ là phần quan trọng trong hỗn hợp này.

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Tôi học được rất nhiều, tại cả Microsoft và AT&T, từ khách hàng và từ live site. Tương tác với kỹ sư truyền cảm hứng cho tôi, vì đam mê dev và dev-ops của toàn vòng đời (từ phát minh tới phát triển, triển khai và cuối cùng ngừng vận hành) dịch vụ và hệ thống vận hành. Đây là người nắm kiến trúc và hệ thống end-to-end, từ trong ra ngoài. Họ rất đáng làm việc cùng và có nhiều hiểu biết, kinh nghiệm và kiến thức để chia sẻ, dù là Đám mây Azure của Microsoft hay trước đây mạng AT&T. Tôi cũng thích làm việc với nhà nghiên cứu đặt nền móng nguyên lý cho thiết kế và quản trị các hệ thống quy mô lớn đó.