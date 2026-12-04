## 3.5 Vận chuyển hướng kết nối: TCP

Sau khi đã trình bày các nguyên lý cơ bản của truyền dữ liệu đáng tin cậy, giờ chúng tôi chuyển sang TCP — giao thức vận chuyển hướng kết nối (connection-oriented), đáng tin cậy của Internet. Trong mục này, bạn sẽ thấy rằng để cung cấp truyền dữ liệu đáng tin cậy, TCP dựa vào nhiều nguyên lý đã thảo luận ở mục trước, gồm phát hiện lỗi, truyền lại, xác nhận tích lũy (cumulative acknowledgment), bộ hẹn giờ (timer) và các trường tiêu đề cho số thứ tự (sequence number) và số xác nhận (acknowledgment number). TCP được định nghĩa trong RFC 793, RFC 1122, RFC 2018, RFC 5681 và RFC 7323.

### 3.5.1 Kết nối TCP

Người ta nói TCP là hướng kết nối vì trước khi một tiến trình ứng dụng có thể bắt đầu gửi dữ liệu tới tiến trình khác, hai tiến trình phải trước hết “bắt tay” với nhau — tức gửi một số phân đoạn sơ bộ để thiết lập tham số cho lần truyền dữ liệu sắp tới. Trong quá trình thiết lập kết nối TCP, cả hai phía sẽ khởi tạo nhiều biến trạng thái TCP (nhiều biến sẽ được bàn trong mục này và Mục 3.7) gắn với kết nối TCP. “Kết nối” TCP không phải mạch TDM hay FDM đầu cuối–đầu cuối như trong mạng chuyển mạch. Thay vào đó, “kết nối” là kết nối logic, với trạng thái chung chỉ nằm ở các TCP trên hai hệ thống đầu cuối đang truyền thông. Nhắc lại rằng vì giao thức TCP chỉ chạy trên hệ thống đầu cuối chứ không trên các phần tử mạng trung gian (router và bộ chuyển mạch tầng liên kết), các phần tử mạng trung gian không duy trì trạng thái kết nối TCP. Thực tế, các router trung gian hoàn toàn không biết tới kết nối TCP; chúng chỉ thấy datagram, không thấy kết nối. Kết nối TCP cung cấp dịch vụ song công đầy đủ (full-duplex): nếu có kết nối TCP giữa Tiến trình A trên một host và Tiến trình B trên host khác, thì dữ liệu tầng ứng dụng có thể chảy từ A tới B đồng thời với dữ liệu tầng ứng dụng chảy từ B tới A. Kết nối TCP luôn là điểm–điểm, tức giữa một bên gửi và một bên nhận. Cái gọi là “đa phát” (multicasting) (xem tài liệu bổ sung trực tuyến cho sách này) — truyền dữ liệu từ một bên gửi tới nhiều bên nhận trong một thao tác gửi — không thể với TCP. Với TCP, hai host là vừa đủ, ba là đông! Giờ hãy xem kết nối TCP được thiết lập như thế nào. Giả sử một tiến trình chạy trên host này muốn khởi tạo kết nối với tiến trình khác trên host kia. Nhắc lại tiến trình khởi tạo kết nối gọi là tiến trình máy khách (client process), còn tiến trình kia gọi là tiến trình máy chủ (server process). Tiến trình ứng dụng máy khách trước hết báo cho tầng vận chuyển máy khách rằng nó muốn thiết lập kết nối tới một tiến trình trên máy chủ. Nhắc lại từ Mục 2.7.2, chương trình máy khách Python làm việc này bằng lệnh

```python
clientSocket.connect((serverName, serverPort))
```

trong đó `serverName` là tên máy chủ và `serverPort` xác định tiến trình trên máy chủ. TCP ở máy khách rồi tiến hành thiết lập kết nối TCP với TCP trên máy chủ. Cuối mục này chúng tôi bàn chi tiết thủ tục thiết lập kết nối. Hiện tại bạn chỉ cần biết máy khách trước hết gửi một phân đoạn TCP đặc biệt; máy chủ phản hồi bằng phân đoạn TCP đặc biệt thứ hai; cuối cùng máy khách phản hồi lần nữa bằng phân đoạn thứ ba. Hai phân đoạn đầu không mang tải trọng dữ liệu (payload), tức không có dữ liệu tầng ứng dụng; phân đoạn thứ ba có thể mang tải trọng. Vì ba phân đoạn được gửi giữa hai host, thủ tục thiết lập kết nối này thường được gọi là bắt tay ba bước (three-way handshake).

> **Lịch sử tình huống (Case History): Vinton Cerf, Robert Kahn và TCP/IP**
>
> Đầu những năm 1970, các mạng chuyển gói bắt đầu lan rộng, với ARPAnet — tiền thân của Internet — chỉ là một trong nhiều mạng. Mỗi mạng có giao thức riêng. Hai nhà nghiên cứu, Vinton Cerf và Robert Kahn, nhận ra tầm quan trọng của việc liên kết các mạng này và phát minh giao thức liên mạng gọi là TCP/IP, viết tắt của Transmission Control Protocol / Internet Protocol (Giao thức điều khiển truyền tải / Giao thức Internet). Dù Cerf và Kahn ban đầu xem giao thức là một thực thể duy nhất, sau đó nó được tách thành hai phần TCP và IP hoạt động riêng. Cerf và Kahn công bố bài báo về TCP/IP vào tháng 5 năm 1974 trên *IEEE Transactions on Communications Technology* [Cerf 1974]. Giao thức TCP/IP, nền tảng của Internet ngày nay, được nghĩ ra trước PC, workstation, smartphone và máy tính bảng, trước khi Ethernet, cáp, DSL, WiFi và các công nghệ mạng truy cập khác lan rộng, và trước Web, mạng xã hội và video phát trực tuyến. Cerf và Kahn thấy cần một giao thức mạng vừa hỗ trợ rộng cho các ứng dụng chưa được định nghĩa, vừa cho phép các host và giao thức tầng liên kết tùy ý tương tác. Năm 2004, Cerf và Kahn nhận Giải Turing của ACM, được coi là “Giải Nobel Tin học”, vì “công trình tiên phong về liên mạng, gồm thiết kế và triển khai các giao thức truyền thông cơ bản của Internet, TCP/IP, và vì sự lãnh đạo truyền cảm hứng trong lĩnh vực mạng”.

Sau khi kết nối TCP được thiết lập, hai tiến trình ứng dụng có thể gửi dữ liệu cho nhau. Hãy xét việc gửi dữ liệu từ tiến trình máy khách tới tiến trình máy chủ. Tiến trình máy khách đưa luồng dữ liệu qua socket (cửa của tiến trình), như mô tả ở Mục 2.7. Khi dữ liệu đã qua cửa, nó nằm trong tay TCP chạy trên máy khách. Như Hình 3.28, TCP hướng dữ liệu này vào bộ đệm gửi (send buffer) của kết nối — một trong các bộ đệm được dành ra trong bắt tay ba bước ban đầu. Thỉnh thoảng TCP sẽ lấy các khối dữ liệu từ bộ đệm gửi và chuyển xuống tầng mạng. Điều thú vị là đặc tả TCP [RFC 793] khá “thoải mái” khi quy định TCP nên gửi dữ liệu đã đệm khi nào, nói rằng TCP “gửi dữ liệu đó trong các phân đoạn khi thuận tiện”. Lượng dữ liệu tối đa có thể lấy và đặt vào một phân đoạn bị giới hạn bởi kích thước phân đoạn tối đa (maximum segment size — MSS). MSS thường được đặt bằng cách trước hết xác định độ dài khung tầng liên kết lớn nhất mà host gửi cục bộ có thể gửi (đơn vị truyền tối đa — maximum transmission unit, MTU), rồi đặt MSS sao cho một phân đoạn TCP (khi đóng gói trong datagram IP) cộng độ dài tiêu đề TCP/IP (thường 40 byte) vừa một khung tầng liên kết. Cả Ethernet và PPP đều có MTU 1.500 byte. Vì vậy giá trị MSS điển hình là 1.460 byte. Cũng đã có đề xuất khám phá MTU đường đi — khung tầng liên kết lớn nhất có thể gửi trên mọi liên kết từ nguồn tới đích [RFC 1191] — và đặt MSS theo giá trị MTU đường đi. Lưu ý MSS là lượng dữ liệu tầng ứng dụng tối đa trong phân đoạn, không phải kích thước tối đa của phân đoạn TCP kể cả tiêu đề. (Thuật ngữ này dễ gây nhầm, nhưng ta phải chấp nhận vì nó đã ăn sâu.) TCP ghép mỗi khối dữ liệu máy khách với tiêu đề TCP, tạo thành các phân đoạn TCP. Các phân đoạn được chuyển xuống tầng mạng, nơi chúng được đóng gói riêng trong các datagram IP tầng mạng. Các datagram IP rồi được gửi vào mạng. Khi TCP nhận phân đoạn ở đầu kia, dữ liệu trong phân đoạn được đặt vào bộ đệm nhận (receive buffer) của kết nối TCP, như Hình 3.28. Ứng dụng đọc luồng dữ liệu từ bộ đệm này. Mỗi phía kết nối có

![Hình 3.28](images/fig_3_28.png)

*Hình 3.28 ♦ Bộ đệm gửi và nhận của TCP*

Nhãn trên hình: Tiến trình ghi dữ liệu; Tiến trình đọc dữ liệu; Bộ đệm gửi TCP; Socket; Bộ đệm nhận TCP; Phân đoạn.

bộ đệm gửi và bộ đệm nhận riêng. (Bạn có thể xem hoạt hình tương tác kiểm soát luồng trực tuyến tại http://www.awl.com/kurose-ross, minh họa bộ đệm gửi và nhận.) Từ thảo luận này ta thấy một kết nối TCP gồm bộ đệm, biến và socket nối tới tiến trình trên một host, cùng một tập bộ đệm, biến và socket nối tới tiến trình trên host kia. Như đã nói, không có bộ đệm hay biến nào được cấp phát cho kết nối trên các phần tử mạng (router, switch và repeater) giữa hai host.

### 3.5.2 Cấu trúc phân đoạn TCP

Sau khi lướt qua kết nối TCP, hãy xem cấu trúc phân đoạn TCP. Phân đoạn TCP gồm các trường tiêu đề và trường dữ liệu. Trường dữ liệu chứa một khối dữ liệu ứng dụng. Như trên, MSS giới hạn kích thước tối đa trường dữ liệu của phân đoạn. Khi TCP gửi tệp lớn, chẳng hạn hình ảnh trong trang Web, nó thường chia tệp thành các khối cỡ MSS (trừ khối cuối, thường nhỏ hơn MSS). Ứng dụng tương tác tuy nhiên thường truyền khối dữ liệu nhỏ hơn MSS; ví dụ với ứng dụng đăng nhập từ xa như Telnet và ssh, trường dữ liệu trong phân đoạn TCP thường chỉ một byte. Vì tiêu đề TCP thường 20 byte (nhiều hơn tiêu đề UDP 12 byte), phân đoạn Telnet và ssh gửi đi có thể chỉ 21 byte. Hình 3.29 cho thấy cấu trúc phân đoạn TCP. Giống UDP, tiêu đề gồm số cổng nguồn và đích, dùng cho dồn kênh / phân kênh dữ liệu tới / từ ứng dụng tầng trên. Cũng giống UDP, tiêu đề có trường checksum. Tiêu đề phân đoạn TCP còn gồm các trường sau:

- Trường số thứ tự 32 bit và trường số xác nhận 32 bit do bên gửi và nhận TCP dùng khi triển khai dịch vụ truyền dữ liệu đáng tin cậy, như bàn dưới đây.

- Trường cửa sổ nhận (receive window) 16 bit dùng cho kiểm soát luồng (flow control). Ta sẽ thấy ngay nó chỉ ra số byte mà bên nhận sẵn sàng chấp nhận.

- Trường độ dài tiêu đề 4 bit chỉ độ dài tiêu đề TCP theo từ 32 bit. Tiêu đề TCP có thể có độ dài thay đổi do trường tùy chọn TCP. (Thường trường tùy chọn rỗng, nên tiêu đề TCP điển hình là 20 byte.)

- Trường tùy chọn tùy ý, độ dài thay đổi, dùng khi bên gửi và nhận thương lượng MSS hoặc làm hệ số mở rộng cửa sổ trên mạng tốc độ cao. Cũng định nghĩa tùy chọn dấu thời gian. Xem RFC 854 và RFC 1323 để biết thêm.

- Trường cờ (flag) gồm 6 bit. Bit ACK cho biết giá trị trong trường xác nhận hợp lệ; tức phân đoạn chứa xác nhận cho phân đoạn đã nhận thành công. Bit RST, SYN và FIN dùng cho thiết lập và gỡ kết nối, như bàn cuối mục này. Bit CWR và ECE dùng trong thông báo tắc nghẽn tường minh, như Mục 3.7.2. Đặt bit PSH báo bên nhận chuyển dữ liệu lên tầng trên ngay. Cuối cùng bit URG báo có dữ liệu trong phân đoạn mà thực thể tầng trên phía gửi đánh dấu “khẩn”. Vị trí byte cuối của dữ liệu khẩn được chỉ bởi trường con trỏ dữ liệu khẩn 16 bit. TCP phải báo thực thể tầng trên phía nhận khi có dữ liệu khẩn và truyền con trỏ tới cuối dữ liệu khẩn. (Thực tế PSH, URG và con trỏ dữ liệu khẩn ít dùng. Tuy nhiên chúng tôi vẫn nhắc để đầy đủ.)

Kinh nghiệm giảng dạy cho thấy sinh viên đôi khi thấy thảo luận định dạng gói tin hơi khô và có thể hơi nhàm. Để xem vui và đầy trí tưởng tượng về các trường tiêu đề TCP, đặc biệt nếu bạn yêu Lego™ như chúng tôi, xem [Pomeranz 2010].

#### Số thứ tự và số xác nhận

Hai trường quan trọng nhất trong tiêu đề phân đoạn TCP là trường số thứ tự và trường số xác nhận. Các trường này là phần then chốt của dịch vụ truyền dữ liệu đáng tin cậy của TCP. Trước khi bàn cách dùng chúng để truyền đáng tin cậy, hãy giải thích TCP đặt gì vào các trường này.

![Hình 3.29](images/fig_3_29.png)

*Hình 3.29 ♦ Cấu trúc phân đoạn TCP*

Nhãn trên hình: Số cổng nguồn; Số cổng đích; Checksum Internet; Độ dài tiêu đề; Không dùng; CWR | ECE | URG | ACK | PSH | RST | SYN | FIN (32 bit); Cửa sổ nhận; Con trỏ dữ liệu khẩn; Số thứ tự; Số xác nhận; Tùy chọn; Dữ liệu.

TCP xem dữ liệu là luồng byte không cấu trúc nhưng có thứ tự. Cách TCP dùng số thứ tự phản ánh quan điểm này: số thứ tự áp lên luồng byte truyền đi chứ không áp lên chuỗi phân đoạn. Vì vậy số thứ tự của một phân đoạn là số thứ tự byte-stream của byte đầu tiên trong phân đoạn. Xem ví dụ. Giả sử tiến trình trên Host A muốn gửi luồng dữ liệu tới tiến trình trên Host B qua kết nối TCP. TCP trên Host A ngầm đánh số từng byte trong luồng dữ liệu. Giả sử luồng là tệp 500.000 byte, MSS là 1.000 byte, và byte đầu luồng được đánh số 0. Như Hình 3.30, TCP tạo 500 phân đoạn từ luồng. Phân đoạn đầu nhận số thứ tự 0, phân đoạn thứ hai 1.000, phân đoạn thứ ba 2.000, v.v. Mỗi số thứ tự được chèn vào trường số thứ tự trong tiêu đề phân đoạn TCP tương ứng.

Giờ xét số xác nhận. Chúng hơi khó hiểu hơn số thứ tự. Nhắc lại TCP song công đầy đủ, nên Host A có thể nhận dữ liệu từ Host B trong khi gửi dữ liệu tới Host B (cùng kết nối TCP). Mỗi phân đoạn từ Host B mang số thứ tự cho luồng dữ liệu từ B tới A. Số xác nhận mà Host A đặt trong phân đoạn của mình là số thứ tự của byte tiếp theo mà Host A đang chờ từ Host B. Nên xem vài ví dụ. Giả sử Host A đã nhận mọi byte từ 0 đến 535 từ B và sắp gửi phân đoạn tới Host B. Host A đang chờ byte 536 và các byte sau trong luồng dữ liệu của B. Vậy Host A đặt 536 vào trường số xác nhận của phân đoạn gửi tới B. Ví dụ khác: Host A nhận một phân đoạn từ B chứa byte 0–535 và một phân đoạn chứa byte 900–1.000. Vì lý do nào đó Host A chưa nhận byte 536–899. Ở ví dụ này Host A vẫn chờ byte 536 (và tiếp theo) để tái tạo luồng dữ liệu của B. Vậy phân đoạn tiếp theo của A tới B sẽ chứa 536 trong trường số xác nhận. Vì TCP chỉ xác nhận byte tới byte thiếu đầu tiên trong luồng, người ta nói TCP cung cấp xác nhận tích lũy.

![Hình 3.30](images/fig_3_30.png)

*Hình 3.30 ♦ Chia dữ liệu tệp thành các phân đoạn TCP*

Nhãn trên hình: 0; 1; 1.000; 1.999; 499.999; Tệp; Dữ liệu cho phân đoạn thứ nhất; Dữ liệu cho phân đoạn thứ hai.

Ví dụ cuối cũng nêu vấn đề quan trọng nhưng tinh tế. Host A nhận phân đoạn thứ ba (byte 900–1.000) trước phân đoạn thứ hai (byte 536–899). Phân đoạn thứ ba tới không đúng thứ tự. Câu hỏi tinh tế: host làm gì khi nhận phân đoạn lệch thứ tự trong kết nối TCP? Thú vị là các RFC TCP không bắt buộc quy tắc ở đây mà để quyết định cho lập trình viên triển khai TCP. Về cơ bản có hai lựa chọn: (1) bên nhận lập tức hủy phân đoạn lệch thứ tự (có thể đơn giản hóa thiết kế bên nhận, như đã bàn), hoặc (2) bên nhận giữ byte lệch thứ tự và chờ byte thiếu lấp chỗ trống. Rõ ràng lựa chọn sau hiệu quả hơn về băng thông mạng và là cách làm thực tế. Trong Hình 3.30, ta giả sử số thứ tự ban đầu là zero. Thực tế, cả hai phía kết nối TCP chọn ngẫu nhiên số thứ tự ban đầu. Việc này giảm khả năng nhầm phân đoạn còn trong mạng từ kết nối đã kết thúc trước giữa hai host với phân đoạn hợp lệ trong kết nối sau (cùng dùng số cổng như kết nối cũ) [Sunshine 1978].

#### Telnet: Nghiên cứu tình huống về số thứ tự và số xác nhận

Telnet, định nghĩa trong RFC 854, là giao thức tầng ứng dụng phổ biến cho đăng nhập từ xa. Nó chạy trên TCP và thiết kế hoạt động giữa mọi cặp host. Khác các ứng dụng truyền khối lượng lớn ở Chương 2, Telnet là ứng dụng tương tác. Chúng tôi dùng ví dụ Telnet ở đây vì nó minh họa rõ số thứ tự và xác nhận TCP. Lưu ý nhiều người giờ thích SSH hơn Telnet, vì dữ liệu trong kết nối Telnet (kể cả mật khẩu!) không được mã hóa, khiến Telnet dễ bị nghe lén (như Mục 8.7). Giả sử Host A khởi tạo phiên Telnet với Host B. Vì A khởi tạo phiên, A là máy khách, B là máy chủ. Mỗi ký tự người dùng gõ (ở máy khách) được gửi tới host từ xa; host từ xa gửi lại bản sao mỗi ký tự để hiển thị trên màn hình Telnet. Cơ chế “phản hồi lại” này đảm bảo ký tự người dùng thấy đã được nhận và xử lý tại site từ xa. Mỗi ký tự vì vậy đi qua mạng hai lần từ lúc gõ phím tới lúc hiện trên màn hình. Giả sử người dùng gõ một chữ ‘C’, rồi đi pha cà phê. Hãy xem các phân đoạn TCP giữa máy khách và máy chủ. Như Hình 3.31, giả sử số thứ tự ban đầu là 42 và 79 cho máy khách và máy chủ. Nhắc lại số thứ tự của phân đoạn là số thứ tự byte đầu trong trường dữ liệu. Vậy phân đoạn đầu từ máy khách có số thứ tự 42; phân đoạn đầu từ máy chủ có số thứ tự 79. Nhắc lại số xác nhận là số thứ tự byte tiếp theo mà host đang chờ. Sau khi kết nối TCP thiết lập nhưng trước khi có dữ liệu, máy khách chờ byte 79 và máy chủ chờ byte 42.

![Hình 3.31](images/fig_3_31.png)

*Hình 3.31 ♦ Số thứ tự và số xác nhận cho ứng dụng Telnet đơn giản trên TCP*

Nhãn trên hình: Thời gian; Host A; Host B; Người dùng gõ 'C'; Seq=42, ACK=79, data='C'; Seq=79, ACK=43, data='C'; Seq=43, ACK=80; Host xác nhận đã nhận 'C', phản hồi lại 'C'; Host xác nhận đã nhận 'C' phản hồi.

Như Hình 3.31, ba phân đoạn được gửi. Phân đoạn đầu từ máy khách tới máy chủ, chứa 1 byte ASCII chữ ‘C’ trong trường dữ liệu. Phân đoạn này cũng có 42 trong trường số thứ tự. Vì máy khách chưa nhận dữ liệu từ máy chủ, phân đoạn đầu có 79 trong trường số xác nhận. Phân đoạn thứ hai từ máy chủ tới máy khách có hai mục đích. Thứ nhất nó xác nhận dữ liệu máy chủ đã nhận. Bằng cách đặt 43 trong trường xác nhận, máy chủ báo đã nhận thành công mọi thứ tới byte 42 và đang chờ từ byte 43 trở đi. Mục đích thứ hai là phản hồi lại chữ ‘C’. Vậy phân đoạn thứ hai có biểu diễn ASCII của ‘C’ trong trường dữ liệu. Phân đoạn này có số thứ tự 79 — số thứ tự ban đầu của luồng máy chủ–máy khách — vì đây là byte dữ liệu đầu tiên máy chủ gửi. Lưu ý xác nhận cho dữ liệu máy khách–máy chủ được mang trong phân đoạn dữ liệu máy chủ–máy khách; xác nhận này được gọi là ghép kèm (piggybacked) trên phân đoạn dữ liệu máy chủ–máy khách. Phân đoạn thứ ba từ máy khách tới máy chủ chỉ để xác nhận dữ liệu nhận từ máy chủ. (Nhắc lại phân đoạn thứ hai chứa dữ liệu — chữ ‘C’ — từ máy chủ tới máy khách.) Phân đoạn có trường dữ liệu rỗng (xác nhận không ghép kèm dữ liệu máy khách–máy chủ). Phân đoạn có 80 trong trường số xác nhận vì máy khách đã nhận luồng byte tới số thứ tự 79 và đang chờ từ byte 80. Bạn có thể thấy lạ phân đoạn vẫn có số thứ tự dù không có dữ liệu. Nhưng vì TCP có trường số thứ tự, phân đoạn vẫn cần một số thứ tự nào đó.

### 3.5.3 Ước lượng thời gian vòng (RTT) và thời gian chờ (timeout)

TCP, giống giao thức rdt ở Mục 3.4, dùng cơ chế timeout / truyền lại để phục hồi khi mất phân đoạn. Dù về mặt khái niệm đơn giản, khi triển khai timeout / truyền lại trong giao thức thực như TCP sẽ phát sinh nhiều vấn đề tinh tế. Câu hỏi dễ thấy nhất là độ dài khoảng timeout. Rõ ràng timeout phải lớn hơn thời gian vòng (round-trip time — RTT) của kết nối, tức thời gian từ khi gửi phân đoạn tới khi nhận xác nhận. Nếu không sẽ có truyền lại không cần thiết. Nhưng lớn hơn bao nhiêu? RTT nên được ước lượng thế nào? Có nên gắn timer với từng phân đoạn chưa được xác nhận? Rất nhiều câu hỏi! Thảo luận mục này dựa trên công trình TCP [Jacobson 1988] và khuyến nghị IETF hiện hành về quản lý timer TCP [RFC 6298].

#### Ước lượng thời gian vòng

Bắt đầu nghiên cứu quản lý timer TCP bằng cách xem TCP ước lượng RTT giữa bên gửi và nhận như thế nào. Cách làm như sau. RTT mẫu (Sample RTT), ký hiệu SampleRTT, của một phân đoạn là khoảng thời gian từ khi phân đoạn được gửi (chuyển cho IP) tới khi nhận xác nhận cho phân đoạn đó. Thay vì đo SampleRTT cho mọi phân đoạn truyền, hầu hết triển khai TCP chỉ đo một SampleRTT tại một thời điểm. Tức tại mọi thời điểm SampleRTT chỉ được ước cho một trong các phân đoạn đã truyền nhưng chưa xác nhận, dẫn tới giá trị SampleRTT mới khoảng mỗi một RTT. TCP cũng không tính SampleRTT cho phân đoạn đã truyền lại; chỉ đo SampleRTT cho phân đoạn chỉ truyền một lần [Karn 1987]. (Bài tập cuối chương yêu cầu bạn cân nhắc vì sao.) Rõ ràng giá trị SampleRTT dao động giữa các phân đoạn do tắc nghẽn trên router và tải thay đổi trên hệ thống đầu cuối. Vì dao động này, một SampleRTT bất kỳ có thể không điển hình. Để ước lượng RTT điển hình, tự nhiên lấy trung bình các SampleRTT. TCP duy trì trung bình gọi là EstimatedRTT (ước lượng RTT) của các SampleRTT. Khi có SampleRTT mới, TCP cập nhật EstimatedRTT theo công thức:

\[
\text{EstimatedRTT} = (1 - \alpha) \cdot \text{EstimatedRTT} + \alpha \cdot \text{SampleRTT}
\]

Công thức trên viết dạng câu lệnh ngôn ngữ lập trình — giá trị EstimatedRTT mới là tổ hợp có trọng số của EstimatedRTT trước và SampleRTT mới. Giá trị khuyến nghị của \(\alpha\) là \(\alpha = 0{,}125\) (tức \(1/8\)) [RFC 6298], khi đó:

\[
\text{EstimatedRTT} = 0{,}875 \cdot \text{EstimatedRTT} + 0{,}125 \cdot \text{SampleRTT}
\]

Lưu ý EstimatedRTT là trung bình có trọng số của các SampleRTT. Như bài tập về nhà cuối chương, trung bình này cho trọng số lớn hơn cho mẫu gần đây hơn mẫu cũ. Điều này tự nhiên vì mẫu gần đây phản ánh tắc nghẽn hiện tại trên mạng. Trong thống kê, trung bình kiểu này gọi là trung bình trượt có trọng số mũ (exponential weighted moving average — EWMA). Từ “mũ” trong EWMA vì trọng số của một SampleRTT giảm mũ nhanh khi cập nhật tiếp diễn. Trong bài tập về nhà, bạn sẽ suy ra hạng mũ trong EstimatedRTT. Hình 3.32 cho thấy SampleRTT và EstimatedRTT với \(\alpha = 1/8\) cho kết nối TCP giữa gaia.cs.umass.edu (Amherst, Massachusetts) và fantasia.eurecom.fr (miền Nam nước Pháp). Rõ ràng biến động trong SampleRTT được làm mịn khi tính EstimatedRTT.

Ngoài ước lượng RTT, cũng hữu ích có độ đo độ biến thiên của RTT. [RFC 6298] định nghĩa độ biến thiên RTT, DevRTT (viết tắt của deviation RTT), là ước lượng mức SampleRTT thường lệch khỏi EstimatedRTT:

\[
\text{DevRTT} = (1 - \beta) \cdot \text{DevRTT} + \beta \cdot \lvert \text{SampleRTT} - \text{EstimatedRTT} \rvert
\]

Lưu ý DevRTT là EWMA của hiệu giữa SampleRTT và EstimatedRTT. Nếu SampleRTT ít dao động thì DevRTT nhỏ; nếu dao động nhiều thì DevRTT lớn. Giá trị khuyến nghị của \(\beta\) là 0,25.

#### Đặt và quản lý khoảng thời gian truyền lại (retransmission timeout)

Với EstimatedRTT và DevRTT, giá trị nào nên dùng cho khoảng timeout của TCP? Rõ ràng khoảng này phải lớn hơn hoặc bằng EstimatedRTT, nếu không sẽ truyền lại không cần thiết. Nhưng không nên lớn hơn EstimatedRTT quá nhiều; nếu không khi mất phân đoạn TCP sẽ không truyền lại nhanh, gây trễ truyền dữ liệu lớn. Vì vậy nên đặt timeout bằng EstimatedRTT cộng một biên. Biên nên lớn khi SampleRTT dao động nhiều; nhỏ khi ít dao động. Giá trị DevRTT vì vậy đóng vai trò ở đây. Mọi cân nhắc này được gộp trong cách TCP xác định khoảng timeout truyền lại:

\[
\text{TimeoutInterval} = \text{EstimatedRTT} + 4 \cdot \text{DevRTT}
\]

Giá trị TimeoutInterval ban đầu khuyến nghị là 1 giây [RFC 6298]. Khi xảy ra timeout, giá trị TimeoutInterval được nhân đôi để tránh timeout sớm cho phân đoạn kế tiếp sắp được xác nhận. Tuy nhiên ngay khi nhận phân đoạn và EstimatedRTT được cập nhật, TimeoutInterval lại được tính bằng công thức trên. TCP cung cấp truyền dữ liệu đáng tin cậy bằng xác nhận dương và timer tương tự Mục 3.4. TCP xác nhận dữ liệu nhận đúng, rồi truyền lại phân đoạn khi cho rằng phân đoạn hoặc xác nhận tương ứng bị mất hoặc hỏng. Một số phiên bản TCP còn có cơ chế NAK ngầm — với truyền lại nhanh (fast retransmit) của TCP, nhận ba xác nhận trùng (duplicate ACK) cho một phân đoạn được coi là NAK ngầm cho phân đoạn kế tiếp, kích hoạt truyền lại phân đoạn đó trước timeout. TCP dùng dãy số để bên nhận nhận diện phân đoạn mất hoặc trùng. Giống giao thức truyền đáng tin cậy rdt3.0, TCP không thể chắc chắn phân đoạn hay ACK bị mất, hỏng hay trễ quá mức. Ở bên gửi, phản ứng của TCP giống nhau: truyền lại phân đoạn đó. TCP cũng dùng pipeline, cho phép bên gửi có nhiều phân đoạn đã truyền nhưng chưa xác nhận cùng lúc. Ta đã thấy pipeline có thể cải thiện mạnh thông lượng phiên khi tỷ lệ kích thước phân đoạn so với độ trễ vòng nhỏ. Số phân đoạn chưa xác nhận tối đa bên gửi có thể có do kiểm soát luồng và kiểm soát tắc nghẽn của TCP. Kiểm soát luồng TCP bàn cuối mục này; kiểm soát tắc nghẽn ở Mục 3.7. Hiện ta chỉ cần biết bên gửi TCP dùng pipeline.

![Hình 3.32](images/fig_3_32.png)

*Hình 3.32 ♦ Các mẫu RTT và ước lượng RTT*

Nhãn trên hình: RTT (mili giây); 100; 150; 200; 250; 300; 350; Thời gian (giây); 1 | 8 | 15 | 22 | 29 | 36 | 43 | 50; Sample RTT; 57 | 64 | 71 | 78 | 85 | 92 | 99 | 106; Estimated RTT.

### 3.5.4 Truyền dữ liệu đáng tin cậy

Nhắc lại dịch vụ tầng mạng của Internet (dịch vụ IP) không đáng tin cậy. IP không đảm bảo giao datagram, không đảm bảo giao datagram đúng thứ tự, và không đảm bảo toàn vẹn dữ liệu trong datagram. Với dịch vụ IP, datagram có thể tràn bộ đệm router và không tới đích, datagram có thể tới lệch thứ tự, và bit trong datagram có thể bị hỏng (đảo từ 0 sang 1 và ngược lại). Vì phân đoạn tầng vận chuyển được mang qua mạng bởi datagram IP, phân đoạn tầng vận chuyển cũng có thể gặp các vấn đề này. TCP tạo dịch vụ truyền dữ liệu đáng tin cậy trên dịch vụ nỗ lực tốt nhất không đáng tin cậy của IP. Dịch vụ truyền dữ liệu đáng tin cậy của TCP đảm bảo luồng byte mà tiến trình đọc từ bộ đệm nhận TCP không bị hỏng, không có chỗ trống, không trùng lặp và đúng thứ tự; tức luồng byte giống hệt luồng byte hệ thống đầu cuối kia của kết nối đã gửi. Cách TCP cung cấp truyền dữ liệu đáng tin cậy liên quan nhiều nguyên lý Mục 3.4. Khi phát triển kỹ thuật truyền đáng tin cậy, về mặt khái niệm dễ nhất là giả sử mỗi phân đoạn đã truyền nhưng chưa xác nhận có một timer riêng. Điều này lý thuyết hay nhưng quản lý timer có thể tốn kém. Vì vậy thủ tục quản lý timer TCP khuyến nghị [RFC 6298] chỉ dùng một timer truyền lại, dù có nhiều phân đoạn đã truyền chưa xác nhận. Giao thức TCP mô tả ở đây theo khuyến nghị một timer. Chúng tôi trình bày cách TCP truyền đáng tin cậy theo hai bước gia tăng. Trước hết mô tả rất đơn giản bên gửi TCP chỉ dùng timeout để phục hồi khi mất phân đoạn; sau đó mô tả đầy đủ hơn dùng thêm xác nhận trùng cùng timeout. Trong thảo luận sau, giả sử dữ liệu chỉ truyền một chiều, từ Host A tới Host B, và Host A gửi tệp lớn. Hình 3.33 mô tả rất đơn giản bên gửi TCP. Có ba sự kiện chính liên quan truyền và truyền lại dữ liệu ở bên gửi: dữ liệu nhận từ ứng dụng phía trên; timeout timer; và nhận ACK.

```c
/* Giả sử bên gửi không bị ràng buộc bởi kiểm soát luồng hay tắc nghẽn TCP,
   dữ liệu từ trên nhỏ hơn MSS, và truyền chỉ một chiều. */

NextSeqNum=InitialSeqNumber
SendBase=InitialSeqNumber

loop (forever) {
  switch(event)

  event: dữ liệu nhận từ ứng dụng phía trên
    tạo phân đoạn TCP với số thứ tự NextSeqNum
    if (timer hiện không chạy)
      start timer
    pass segment to IP
    NextSeqNum=NextSeqNum+length(data)
    break;

  event: timeout timer
    retransmit not-yet-acknowledged segment with smallest sequence number
    start timer
    break;

  event: ACK received, with ACK field value of y
    if (y > SendBase) {
      SendBase=y
      if (there are currently any not-yet-acknowledged segments)
        start timer
    }
    break;

} /* end of loop forever */
```

![Hình 3.33](images/fig_3_33.png)

*Hình 3.33 ♦ Bên gửi TCP đơn giản hóa*

Nhãn trên hình: (mã giả bên gửi TCP như khối code trên).

Khi xảy ra sự kiện chính thứ nhất, TCP nhận dữ liệu từ ứng dụng, đóng gói trong phân đoạn và chuyển cho IP. Mỗi phân đoạn gồm số thứ tự là số byte-stream của byte dữ liệu đầu tiên trong phân đoạn, như Mục 3.5.2. Nếu timer đã không chạy cho phân đoạn khác, TCP khởi động timer khi chuyển phân đoạn cho IP. (Hữu ích nếu nghĩ timer gắn với phân đoạn chưa xác nhận cũ nhất.) Khoảng hết hạn của timer này là TimeoutInterval, tính từ EstimatedRTT và DevRTT, như Mục 3.5.3. Sự kiện chính thứ hai là timeout. TCP phản ứng timeout bằng truyền lại phân đoạn gây timeout, rồi khởi động lại timer. Sự kiện chính thứ ba là đến phân đoạn xác nhận (ACK) từ bên nhận (cụ thể phân đoạn có giá trị trường ACK hợp lệ). Khi sự kiện này xảy ra, TCP so sánh giá trị ACK \(y\) với biến SendBase. Biến trạng thái SendBase là số thứ tự byte chưa xác nhận cũ nhất. (Vậy SendBase–1 là số thứ tự byte cuối đã biết được nhận đúng và đúng thứ tự ở bên nhận.) Như đã nói, TCP dùng xác nhận tích lũy, nên \(y\) xác nhận đã nhận mọi byte trước byte số \(y\). Nếu \(y > \text{SendBase}\), ACK xác nhận một hoặc nhiều phân đoạn trước đó chưa xác nhận. Bên gửi cập nhật SendBase; cũng khởi động lại timer nếu còn phân đoạn chưa xác nhận.

#### Một vài kịch bản thú vị

Chúng tôi vừa mô tả phiên bản rất đơn giản của cách TCP truyền đáng tin cậy. Ngay cả phiên bản này cũng có nhiều tinh tế. Để cảm nhận giao thức, hãy đi qua vài kịch bản đơn giản. Hình 3.34 là kịch bản đầu: Host A gửi một phân đoạn tới Host B. Giả sử phân đoạn có số thứ tự 92 và 8 byte dữ liệu. Sau khi gửi, Host A chờ phân đoạn từ B có số xác nhận 100. Dù phân đoạn từ A được nhận tại B, xác nhận từ B tới A bị mất. Khi đó xảy ra timeout, Host A truyền lại cùng phân đoạn. Tất nhiên khi Host B nhận truyền lại, nó thấy từ số thứ tự phân đoạn chứa dữ liệu đã nhận. Vậy TCP trên Host B sẽ hủy byte trong phân đoạn truyền lại.

![Hình 3.34](images/fig_3_34.png)

*Hình 3.34 ♦ Truyền lại do mất xác nhận*

Nhãn trên hình: Thời gian; Host A; Host B; Timeout; Seq=92, 8 bytes data; ACK=100; X (mất).

Ở kịch bản thứ hai, Hình 3.35, Host A gửi hai phân đoạn liên tiếp. Phân đoạn đầu có số thứ tự 92 và 8 byte dữ liệu, phân đoạn thứ hai số thứ tự 100 và 20 byte. Giả sử cả hai tới nguyên vẹn B, và B gửi hai xác nhận riêng. Xác nhận đầu có số xác nhận 100; xác nhận thứ hai có 120. Giả sử không xác nhận nào tới Host A trước timeout. Khi timeout, Host A truyền lại phân đoạn đầu số thứ tự 92 và khởi động lại timer. Miễn là ACK cho phân đoạn thứ hai tới trước timeout mới, phân đoạn thứ hai sẽ không bị truyền lại.

![Hình 3.35](images/fig_3_35.png)

*Hình 3.35 ♦ Phân đoạn 100 không bị truyền lại*

Nhãn trên hình: Thời gian; Host A; Host B; seq=92 timeout interval; Seq=92, 8 bytes data; Seq=100, 20 bytes data; ACK=100; ACK=120.

Ở kịch bản thứ ba và cuối, Host A gửi hai phân đoạn giống ví dụ thứ hai. Xác nhận phân đoạn đầu mất trên mạng, nhưng ngay trước timeout Host A nhận xác nhận có số xác nhận 120. Host A biết Host B đã nhận mọi thứ tới byte 119; vậy Host A không truyền lại cả hai phân đoạn. Kịch bản này minh họa Hình 3.36.

![Hình 3.36](images/fig_3_36.png)

*Hình 3.36 ♦ Xác nhận tích lũy tránh truyền lại phân đoạn đầu*

Nhãn trên hình: Thời gian; Host A; Host B; Seq=92, 8 bytes data; Seq=100, 20 bytes data; ACK=100; ACK=120 X (mất).

#### Nhân đôi khoảng TimeoutInterval

Giờ chúng tôi bàn vài chỉnh sửa mà hầu hết triển khai TCP dùng. Thứ nhất liên quan độ dài khoảng timeout sau khi timer hết hạn. Trong chỉnh sửa này, mỗi khi timeout, TCP truyền lại phân đoạn chưa xác nhận có số thứ tự nhỏ nhất, như trên. Nhưng mỗi lần truyền lại, TCP đặt khoảng timeout kế tiếp gấp đôi giá trị trước, thay vì suy ra từ EstimatedRTT và DevRTT mới nhất (Mục 3.5.3). Ví dụ giả sử TimeoutInterval gắn với phân đoạn chưa xác nhận cũ nhất là 0,75 giây khi timer lần đầu hết hạn. TCP truyền lại phân đoạn và đặt thời gian hết hạn mới 1,5 giây. Nếu timer lại hết hạn sau 1,5 giây, TCP truyền lại phân đoạn và đặt hết hạn 3,0 giây. Vậy các khoảng tăng theo cấp số nhân sau mỗi lần truyền lại. Tuy nhiên khi timer được khởi động sau một trong hai sự kiện kia (dữ liệu từ ứng dụng hoặc nhận ACK), TimeoutInterval lại được tính từ EstimatedRTT và DevRTT mới nhất. Chỉnh sửa này cung cấp dạng kiểm soát tắc nghẽn hạn chế. (Các dạng kiểm soát tắc nghẽn TCP toàn diện hơn ở Mục 3.7.) Hết hạn timer rất có thể do tắc nghẽn mạng — quá nhiều gói tin tới một (hoặc nhiều) hàng đợi router trên đường nguồn–đích, gây rơi gói và/hoặc trễ hàng đợi dài. Khi tắc nghẽn, nếu nguồn vẫn truyền lại gói tin liên tục, tắc nghẽn có thể tệ hơn. Thay vào đó TCP hành xử lịch sự hơn: mỗi bên gửi truyền lại sau khoảng ngày càng dài. Ta sẽ thấy ý tưởng tương tự trên Ethernet khi học CSMA/CD ở Chương 6.

#### Truyền lại nhanh (fast retransmit)

Một vấn đề của truyền lại do timeout là khoảng timeout có thể tương đối dài. Khi mất phân đoạn, khoảng dài này buộc bên gửi trì hoãn gửi lại gói tin mất, tăng độ trễ đầu cuối–đầu cuối. May mắn là bên gửi thường phát hiện mất gói tin trước timeout bằng cách ghi nhận các xác nhận trùng (duplicate ACK). Xác nhận trùng là ACK xác nhận lại phân đoạn mà bên gửi đã nhận xác nhận trước đó. Để hiểu phản ứng của bên gửi với ACK trùng, ta phải xem vì sao bên nhận gửi ACK trùng. Bảng 3.2 tóm tắt chính sách tạo ACK của bên nhận TCP [RFC 5681]. Khi bên nhận TCP nhận phân đoạn có số thứ tự lớn hơn số thứ tự kế tiếp mong đợi đúng thứ tự, nó phát hiện chỗ trống trong luồng dữ liệu — tức phân đoạn thiếu. Chỗ trống có thể do mất hoặc sắp xếp lại phân đoạn trong mạng. Vì TCP không dùng xác nhận phủ định (negative acknowledgment), bên nhận không thể gửi NAK tường minh về bên gửi. Thay vào đó nó chỉ xác nhận lại (tức tạo ACK trùng cho) byte đúng thứ tự cuối cùng đã nhận. (Lưu ý Bảng 3.2 cho phép trường hợp bên nhận không hủy phân đoạn lệch thứ tự.) Vì bên gửi thường gửi nhiều phân đoạn liên tiếp, nếu mất một phân đoạn sẽ có thể có nhiều ACK trùng liên tiếp. Nếu bên gửi TCP nhận ba ACK trùng cho cùng dữ liệu, nó coi đó là dấu hiệu phân đoạn ngay sau phân đoạn đã được ACK ba lần bị mất. (Trong bài tập về nhà ta cân nhắc vì sao bên gửi chờ ba ACK trùng thay vì một.) Khi nhận ba ACK trùng, bên gửi TCP thực hiện truyền lại nhanh [RFC 5681], truyền lại phân đoạn thiếu trước khi timer của phân đoạn đó hết hạn. Điều này minh họa Hình 3.37, nơi phân đoạn thứ hai bị mất rồi được truyền lại trước khi timer hết hạn. Với TCP có truyền lại nhanh, đoạn mã sau thay cho sự kiện nhận ACK trong Hình 3.33:

```c
event: ACK received, with ACK field value of y
  if (y > SendBase) {
    SendBase=y
    if (there are currently any not yet acknowledged segments)
      start timer
  }
```

**Bảng 3.2 ♦ Khuyến nghị tạo ACK TCP [RFC 5681]**

| Sự kiện | Hành động bên nhận TCP |
| :--- | :--- |
| Đến phân đoạn đúng thứ tự với số thứ tự mong đợi. Mọi dữ liệu tới số thứ tự mong đợi đã được xác nhận. | ACK trễ (Delayed ACK). Chờ tới 500 ms để có phân đoạn đúng thứ tự kế tiếp. Nếu phân đoạn kế tiếp không tới trong khoảng này, gửi ACK. |
| Đến phân đoạn đúng thứ tự với số thứ tự mong đợi. Có một phân đoạn đúng thứ tự khác đang chờ gửi ACK. | Ngay lập tức gửi một ACK tích lũy, xác nhận cả hai phân đoạn đúng thứ tự. |
| Đến phân đoạn lệch thứ tự với số thứ tự cao hơn mong đợi. Phát hiện chỗ trống. | Ngay lập tức gửi ACK trùng, chỉ số thứ tự byte mong đợi kế tiếp (đầu dưới của chỗ trống). |
| Đến phân đoạn lấp một phần hoặc toàn bộ chỗ trống trong dữ liệu đã nhận. | Ngay lập tức gửi ACK, với điều kiện phân đoạn bắt đầu ở đầu dưới chỗ trống. |

![Hình 3.37](images/fig_3_37.png)

*Hình 3.37 ♦ Truyền lại nhanh: truyền lại phân đoạn thiếu trước khi timer của phân đoạn hết hạn*

Nhãn trên hình: Host A; Host B; Thời gian; seq=100, 20 bytes of data; Timeout; X; seq=100, 20 bytes of data; seq=92, 8 bytes of data; seq=120, 15 bytes of data; seq=135, 6 bytes of data; seq=141, 16 bytes of data; ack=100 (lặp ba lần).

```c
  else { /* ACK trùng cho phân đoạn đã ACK */
    increment number of duplicate ACKs received for y
    if (number of duplicate ACKS received for y==3)
      /* TCP fast retransmit */
      resend segment with sequence number y
  }
  break;
```

Chúng tôi đã lưu ý nhiều vấn đề tinh tế phát sinh khi triển khai timeout / truyền lại trong giao thức thực như TCP. Các thủ tục trên, hình thành qua hơn 30 năm kinh nghiệm với timer TCP, sẽ thuyết phục bạn đúng là vậy!

#### Go-Back-N hay Selective Repeat?

Hãy kết thúc nghiên cứu cơ chế phục hồi lỗi của TCP bằng câu hỏi: TCP là giao thức GBN hay SR? Nhắc lại xác nhận TCP là tích lũy và phân đoạn nhận đúng nhưng lệch thứ tự không được ACK riêng lẻ bởi bên nhận. Do đó, như Hình 3.33 (và Hình 3.19), bên gửi TCP chỉ cần duy trì số thứ tự byte truyền chưa xác nhận nhỏ nhất (SendBase) và số thứ tự byte sẽ gửi kế tiếp (NextSeqNum). Theo nghĩa này TCP giống giao thức kiểu GBN. Nhưng có khác biệt rõ giữa TCP và Go-Back-N. Nhiều triển khai TCP đệm phân đoạn nhận đúng nhưng lệch thứ tự [Stevens 1994]. Xét thêm khi bên gửi gửi dãy phân đoạn 1, 2, …, N, và mọi phân đoạn tới đúng thứ tự không lỗi ở bên nhận. Giả sử xác nhận cho gói tin \(n < N\) bị mất, nhưng \(N - 1\) xác nhận còn lại tới bên gửi trước timeout tương ứng. Trong ví dụ này GBN sẽ truyền lại không chỉ gói \(n\) mà cả gói \(n + 1, n + 2, \ldots, N\). TCP ngược lại truyền lại tối đa một phân đoạn, tức phân đoạn \(n\). Hơn nữa TCP thậm chí không truyền lại phân đoạn \(n\) nếu xác nhận cho phân đoạn \(n + 1\) tới trước timeout của phân đoạn \(n\). Một đề xuất sửa TCP, gọi là xác nhận chọn lọc (selective acknowledgment) [RFC 2018], cho phép bên nhận TCP xác nhận chọn lọc phân đoạn lệch thứ tự thay vì chỉ xác nhận tích lũy phân đoạn đúng thứ tự cuối. Kết hợp với truyền lại chọn lọc — bỏ qua truyền lại phân đoạn đã được xác nhận chọn lọc — TCP giống giao thức SR tổng quát. Vậy cơ chế phục hồi lỗi TCP có lẽ nên xếp loại là lai giữa GBN và SR.

### 3.5.5 Kiểm soát luồng

Nhắc lại các host hai phía kết nối TCP dành bộ đệm nhận cho kết nối. Khi kết nối TCP nhận byte đúng và đúng thứ tự, nó đặt dữ liệu vào bộ đệm nhận. Tiến trình ứng dụng đọc dữ liệu từ bộ đệm này, nhưng không nhất thiết ngay khi dữ liệu tới. Thật vậy ứng dụng nhận có thể bận việc khác và chỉ đọc dữ liệu lâu sau khi đã tới. Nếu ứng dụng đọc chậm, bên gửi có thể dễ làm tràn bộ đệm nhận của kết nối bằng cách gửi quá nhiều quá nhanh. TCP cung cấp dịch vụ kiểm soát luồng cho ứng dụng để loại bỏ khả năng bên gửi làm tràn bộ đệm bên nhận. Kiểm soát luồng vì vậy là dịch vụ khớp tốc độ — khớp tốc độ bên gửi gửi với tốc độ ứng dụng nhận đọc. Như đã lưu ý, bên gửi TCP cũng có thể bị điều tiết do tắc nghẽn trong mạng IP; dạng điều tiết này

gọi là kiểm soát tắc nghẽn, chủ đề ta khám phá chi tiết ở Mục 3.6 và 3.7. Dù hành động kiểm soát luồng và tắc nghẽn tương tự (điều tiết bên gửi), chúng được thực hiện vì lý do rất khác. Tiếc là nhiều tác giả dùng lẫn thuật ngữ; độc giả tinh ý nên phân biệt. Giờ bàn cách TCP cung cấp kiểm soát luồng. Để thấy bức tranh tổng thể, ta giả sử trong mục này triển khai TCP sao cho bên nhận TCP hủy phân đoạn lệch thứ tự. TCP kiểm soát luồng bằng cách bên gửi duy trì biến gọi là cửa sổ nhận (receive window). Theo nghĩa không chính thức, cửa sổ nhận cho bên gửi biết còn bao nhiêu chỗ trống trong bộ đệm ở bên nhận. Vì TCP song công đầy đủ, bên gửi mỗi phía kết nối duy trì cửa sổ nhận riêng. Hãy xét cửa sổ nhận trong bối cảnh truyền tệp. Giả sử Host A gửi tệp lớn tới Host B qua kết nối TCP. Host B cấp bộ đệm nhận cho kết nối; gọi kích thước là RcvBuffer. Thỉnh thoảng tiến trình ứng dụng trên Host B đọc từ bộ đệm. Định nghĩa các biến:

- **LastByteRead:** số thứ tự byte cuối trong luồng dữ liệu đã được tiến trình ứng dụng trên B đọc từ bộ đệm

- **LastByteRcvd:** số thứ tự byte cuối trong luồng dữ liệu đã từ mạng tới và được đặt vào bộ đệm nhận tại B

Vì TCP không được phép tràn bộ đệm đã cấp, ta phải có

\[
\text{LastByteRcvd} - \text{LastByteRead} \leq \text{RcvBuffer}
\]

Cửa sổ nhận, ký hiệu rwnd, được đặt bằng lượng chỗ trống còn lại trong bộ đệm:

\[
\text{rwnd} = \text{RcvBuffer} - [\text{LastByteRcvd} - \text{LastByteRead}]
\]

Vì chỗ trống thay đổi theo thời gian, rwnd là động. Biến rwnd minh họa Hình 3.38. Kết nối dùng rwnd để cung cấp kiểm soát luồng như thế nào? Host B báo Host A còn bao nhiêu chỗ trống trong bộ đệm kết nối bằng cách đặt giá trị rwnd hiện tại vào trường cửa sổ nhận của mọi phân đoạn gửi tới A. Ban đầu Host B đặt rwnd = RcvBuffer. Để làm được, Host B phải theo dõi nhiều biến gắn kết nối. Host A duy trì hai biến LastByteSent và LastByteAcked với ý nghĩa rõ ràng. Hiệu LastByteSent – LastByteAcked là lượng dữ liệu chưa xác nhận mà A đã gửi vào kết nối. Bằng cách giữ lượng chưa xác nhận nhỏ hơn rwnd, Host A đảm bảo không làm tràn bộ đệm nhận tại Host B. Vậy trong suốt đời kết nối Host A luôn đảm bảo

\[
\text{LastByteSent} - \text{LastByteAcked} \leq \text{rwnd}
\]

Có một vấn đề kỹ thuật nhỏ với sơ đồ này. Giả sử bộ đệm nhận của Host B đầy nên rwnd = 0. Sau khi quảng bá rwnd = 0 cho Host A, giả sử B không có gì gửi cho A. Khi tiến trình ứng dụng tại B làm rỗng bộ đệm, TCP không gửi phân đoạn mới với rwnd mới cho Host A; thực tế TCP chỉ gửi phân đoạn cho A khi có dữ liệu gửi hoặc có xác nhận gửi. Vì vậy Host A không bao giờ được báo đã có chỗ trống trong bộ đệm nhận của B — Host A bị chặn và không thể truyền thêm dữ liệu! Để giải quyết, đặc tả TCP yêu cầu Host A tiếp tục gửi phân đoạn có một byte dữ liệu khi cửa sổ nhận của B bằng zero. Các phân đoạn này sẽ được bên nhận xác nhận. Cuối cùng bộ đệm bắt đầu rỗng và xác nhận chứa giá trị rwnd khác zero. Trang trực tuyến của sách có hoạt hình tương tác minh họa hoạt động cửa sổ nhận TCP. Sau khi mô tả kiểm soát luồng TCP, chúng tôi nhắc ngắn UDP không cung cấp kiểm soát luồng, vì vậy phân đoạn có thể mất ở bên nhận do tràn bộ đệm. Ví dụ xét gửi loạt phân đoạn UDP từ tiến trình trên Host A tới tiến trình trên Host B. Với triển khai UDP điển hình, UDP nối phân đoạn vào bộ đệm kích thước hữu hạn “trước” socket tương ứng. Tiến trình đọc từng phân đoạn nguyên từ bộ đệm. Nếu tiến trình không đọc đủ nhanh, bộ đệm tràn và phân đoạn bị rơi.

![Hình 3.38](images/fig_3_38.png)

*Hình 3.38 ♦ Cửa sổ nhận (rwnd) và bộ đệm nhận (RcvBuffer)*

Nhãn trên hình: Tiến trình ứng dụng; Dữ liệu từ IP; Dữ liệu TCP trong bộ đệm; rwnd; RcvBuffer; Chỗ trống.

### 3.5.6 Quản lý kết nối TCP

Trong tiểu mục này chúng tôi xem kỹ hơn cách kết nối TCP được thiết lập và gỡ bỏ. Dù chủ đề có vẻ không hấp dẫn, nó quan trọng vì thiết lập kết nối TCP có thể làm tăng đáng kể độ trễ cảm nhận (ví dụ khi duyệt Web). Hơn nữa nhiều cuộc tấn công mạng phổ biến — gồm tấn công SYN flood cực kỳ phổ biến (xem hộp bên) — khai thác lỗ hổng quản lý kết nối TCP. Trước hết xem kết nối TCP được thiết lập như thế nào. Giả sử tiến trình trên host (máy khách) muốn khởi tạo kết nối với tiến trình trên host khác (máy chủ). Tiến trình ứng dụng máy khách báo TCP máy khách muốn thiết lập kết nối tới tiến trình trên máy chủ. TCP máy khách tiến hành thiết lập kết nối TCP với TCP máy chủ theo các bước:

- **Bước 1.** TCP phía máy khách gửi phân đoạn TCP đặc biệt tới TCP phía máy chủ. Phân đoạn đặc biệt này không chứa dữ liệu tầng ứng dụng. Nhưng một trong các bit cờ trong tiêu đề phân đoạn (Hình 3.29), bit SYN, được đặt 1. Vì vậy phân đoạn đặc biệt này gọi là phân đoạn SYN. Ngoài ra máy khách chọn ngẫu nhiên số thứ tự ban đầu (client\_isn) và đặt số này vào trường số thứ tự của phân đoạn SYN TCP ban đầu. Phân đoạn được đóng gói trong datagram IP và gửi tới máy chủ. Có nhiều quan tâm về việc random hóa đúng client\_isn để tránh một số tấn công an ninh [CERT 2001–09; RFC 4987].

- **Bước 2.** Khi datagram IP chứa phân đoạn SYN TCP tới host máy chủ (giả sử nó tới!), máy chủ trích phân đoạn SYN khỏi datagram, cấp bộ đệm và biến TCP cho kết nối, và gửi phân đoạn chấp thuận kết nối (connection-granted) tới TCP máy khách. (Ta sẽ thấy ở Chương 8 việc cấp bộ đệm và biến trước khi hoàn tất bước thứ ba bắt tay ba bước khiến TCP dễ bị tấn công từ chối dịch vụ gọi là SYN flooding.) Phân đoạn chấp thuận kết nối cũng không chứa dữ liệu tầng ứng dụng. Tuy nhiên tiêu đề chứa ba mảnh thông tin quan trọng. Thứ nhất bit SYN đặt 1. Thứ hai trường xác nhận của tiêu đề TCP đặt client\_isn+1. Cuối cùng máy chủ chọn số thứ tự ban đầu riêng (server\_isn) và đặt vào trường số thứ tự tiêu đề TCP. Phân đoạn chấp thuận nói, về bản chất: “Tôi đã nhận gói SYN của bạn để bắt đầu kết nối với số thứ tự ban đầu client\_isn. Tôi đồng ý thiết lập kết nối này. Số thứ tự ban đầu của tôi là server\_isn.” Phân đoạn chấp thuận gọi là phân đoạn SYNACK.

- **Bước 3.** Khi nhận phân đoạn SYNACK, máy khách cũng cấp bộ đệm và biến cho kết nối. Host máy khách rồi gửi máy chủ thêm một phân đoạn; phân đoạn cuối này xác nhận phân đoạn chấp thuận kết nối của máy chủ (máy khách đặt server\_isn+1 vào trường xác nhận tiêu đề TCP). Bit SYN đặt 0 vì kết nối đã thiết lập. Giai đoạn thứ ba của bắt tay ba bước có thể mang dữ liệu máy khách–máy chủ trong tải trọng phân đoạn.

Sau khi ba bước hoàn tất, máy khách và máy chủ có thể gửi phân đoạn chứa dữ liệu cho nhau. Trong các phân đoạn tương lai, bit SYN được đặt 0. Lưu ý để thiết lập kết nối, ba gói tin được gửi giữa hai host, như Hình 3.39. Vì vậy thủ tục thiết lập kết nối thường được gọi là bắt tay ba bước. Một số khía cạnh của bắt tay ba bước TCP được khám phá trong bài tập về nhà (Vì sao cần số thứ tự ban đầu? Vì sao cần bắt tay ba bước thay vì bắt tay hai bước?). Thú vị là người leo núi và người bảo hiểm dây (belayer — người đứng dưới giữ dây an toàn) dùng giao thức bắt tay ba bước giống hệt TCP để đảm bảo cả hai bên sẵn sàng trước khi người leo bắt đầu leo.

![Hình 3.39](images/fig_3_39.png)

*Hình 3.39 ♦ Bắt tay ba bước TCP: trao đổi phân đoạn*

Nhãn trên hình: Thời gian; Host máy khách; Yêu cầu kết nối; Host máy chủ; Chấp thuận kết nối; SYN=1, seq=client_isn; SYN=1, seq=server_isn, ack=client_isn+1; SYN=0, seq=client_isn+1, ack=server_isn+1; ACK.

Mọi thứ tốt đẹp đều phải kết thúc, kết nối TCP cũng vậy. Một trong hai tiến trình tham gia kết nối TCP có thể kết thúc kết nối. Khi kết nối kết thúc, “tài nguyên” (tức bộ đệm và biến) trên các host được giải phóng. Ví dụ giả sử máy khách quyết định đóng kết nối, như Hình 3.40. Tiến trình ứng dụng máy khách phát lệnh đóng. Điều này khiến TCP máy khách gửi phân đoạn TCP đặc biệt tới tiến trình máy chủ. Phân đoạn đặc biệt có bit FIN (Hình 3.29) đặt 1. Khi máy chủ nhận phân đoạn, nó gửi máy khách phân đoạn xác nhận. Máy chủ rồi gửi phân đoạn shutdown riêng với bit FIN đặt 1. Cuối cùng máy khách xác nhận phân đoạn shutdown của máy chủ. Lúc này mọi tài nguyên trên hai host đã được giải phóng.

![Hình 3.40](images/fig_3_40.png)

*Hình 3.40 ♦ Đóng kết nối TCP*

Nhãn trên hình: Thời gian; Máy khách; Đóng; Máy chủ; FIN; ACK; Đóng; FIN; Timed wait; Đã đóng.

Trong đời kết nối TCP, giao thức TCP chạy trên mỗi host chuyển qua các trạng thái TCP khác nhau. Hình 3.41 minh họa dãy trạng thái TCP điển hình mà TCP máy khách đi qua. TCP máy khách bắt đầu ở trạng thái CLOSED. Ứng dụng phía máy khách khởi tạo kết nối TCP mới (bằng cách tạo đối tượng Socket trong ví dụ Python Chương 2). Điều này khiến TCP máy khách gửi phân đoạn SYN tới TCP máy chủ. Sau khi gửi SYN, TCP máy khách vào trạng thái SYN\_SENT. Ở SYN\_SENT, TCP máy khách chờ phân đoạn từ TCP máy chủ có xác nhận cho phân đoạn trước của máy khách và có bit SYN đặt 1. Sau khi nhận phân đoạn như vậy, TCP máy khách vào trạng thái ESTABLISHED. Ở ESTABLISHED, TCP máy khách có thể gửi và nhận phân đoạn TCP có tải trọng (dữ liệu do ứng dụng tạo). Giả sử ứng dụng máy khách muốn đóng kết nối. (Lưu ý máy chủ cũng có thể chọn đóng kết nối.) Điều này khiến TCP máy khách gửi phân đoạn TCP với bit FIN đặt 1 và vào trạng thái FIN\_WAIT\_1. Ở FIN\_WAIT\_1, TCP máy khách chờ phân đoạn TCP từ máy chủ có xác nhận. Khi nhận phân đoạn này, TCP máy khách vào FIN\_WAIT\_2. Ở FIN\_WAIT\_2, máy khách chờ phân đoạn khác từ máy chủ với bit FIN đặt 1; sau khi nhận, TCP máy khách xác nhận phân đoạn máy chủ và vào TIME\_WAIT. Trạng thái TIME\_WAIT cho TCP máy khách truyền lại xác nhận cuối nếu ACK bị mất. Thời gian ở TIME\_WAIT phụ thuộc triển khai; giá trị điển hình là 30 giây, 1 phút và 2 phút. Sau khi chờ, kết nối chính thức đóng và mọi tài nguyên phía máy khách (kể cả số cổng) được giải phóng.

![Hình 3.41](images/fig_3_41.png)

*Hình 3.41 ♦ Dãy trạng thái TCP điển hình mà TCP máy khách đi qua*

Nhãn trên hình: CLOSED; SYN_SENT; ESTABLISHED; FIN_WAIT_1; FIN_WAIT_2; TIME_WAIT; Gửi SYN; Gửi FIN; Nhận ACK, không gửi gì; Chờ 30 giây; Nhận FIN, gửi ACK; Nhận SYN & ACK, gửi ACK; Ứng dụng máy khách khởi tạo kết nối TCP; Ứng dụng máy khách khởi động đóng kết nối.

Hình 3.42 minh họa dãy trạng thái điển hình phía TCP máy chủ, giả sử máy khách bắt đầu gỡ kết nối. Các chuyển đổi tự giải thích. Trong hai sơ đồ chuyển trạng thái này, ta chỉ cho thấy cách kết nối TCP thường được thiết lập và đóng. Ta không mô tả các kịch bản bệnh lý, ví dụ cả hai phía cùng muốn khởi tạo hoặc đóng cùng lúc. Nếu bạn muốn tìm hiểu điều này và các vấn đề nâng cao khác về TCP, bạn được khuyến khích xem sách toàn diện của Stevens [Stevens 1994].

![Hình 3.42](images/fig_3_42.png)

*Hình 3.42 ♦ Dãy trạng thái TCP điển hình mà TCP phía máy chủ đi qua*

Nhãn trên hình: CLOSED; LISTEN; SYN_RCVD; ESTABLISHED; CLOSE_WAIT; LAST_ACK; Nhận FIN, gửi ACK; Nhận ACK, không gửi gì; Gửi FIN; Nhận SYN, gửi SYN & ACK; Ứng dụng máy chủ tạo socket lắng nghe; Nhận ACK, không gửi gì.

Thảo luận trên giả định cả máy khách và máy chủ sẵn sàng truyền thông, tức máy chủ đang lắng nghe cổng mà máy khách gửi phân đoạn SYN tới. Hãy xét điều gì xảy ra khi host nhận phân đoạn TCP có số cổng hoặc địa chỉ IP nguồn không khớp với bất kỳ socket đang hoạt động nào trên host. Ví dụ host nhận gói SYN TCP với cổng đích 80, nhưng host không chấp nhận kết nối trên cổng 80 (tức không chạy máy chủ Web trên cổng 80). Host sẽ gửi phân đoạn reset đặc biệt tới nguồn. Phân đoạn TCP này có bit cờ RST (Mục 3.5.2) đặt 1. Vậy khi host gửi phân đoạn reset, nó nói với nguồn: “Tôi không có socket cho phân đoạn đó. Xin đừng truyền lại phân đoạn.” Khi host nhận gói UDP có số cổng đích không khớp socket UDP đang hoạt động, host gửi datagram ICMP đặc biệt, như bàn ở Chương 5. Giờ ta đã hiểu tốt quản lý kết nối TCP, hãy quay lại công cụ quét cổng nmap và xem kỹ hơn cách nó hoạt động. Để khám phá một cổng TCP cụ thể, chẳng hạn cổng 6789, trên host đích, nmap sẽ gửi phân đoạn SYN TCP với cổng đích 6789 tới host đó. Có ba khả năng:

- Host nguồn nhận phân đoạn SYNACK từ host đích. Vì điều này có nghĩa một ứng dụng đang chạy với cổng TCP 6789 trên host đích, nmap trả về “open”.

> **Tập trung vào an ninh: Tấn công SYN flood**
>
> Trong thảo luận bắt tay ba bước TCP ta thấy máy chủ cấp phát và khởi tạo biến kết nối và bộ đệm khi nhận SYN. Máy chủ gửi SYNACK phản hồi và chờ phân đoạn ACK từ máy khách. Nếu máy khách không gửi ACK hoàn tất bước thứ ba bắt tay, cuối cùng (thường sau hơn một phút) máy chủ chấm dứt kết nối nửa mở và thu hồi tài nguyên đã cấp. Giao thức quản lý kết nối TCP này tạo bối cảnh cho tấn công từ chối dịch vụ (Denial of Service — DoS) kinh điển gọi là tấn công SYN flood. Trong tấn công này, kẻ tấn công gửi số lượng rất lớn phân đoạn SYN TCP mà không hoàn tất bước bắt tay thứ ba. Với lượng SYN đổ vào, tài nguyên kết nối máy chủ cạn kiệt vì được cấp (nhưng không bao giờ dùng!) cho các kết nối nửa mở; máy khách hợp lệ bị từ chối dịch vụ. Các tấn công SYN flooding là một trong những DoS được ghi nhận sớm nhất [CERT SYN 1996]. May mắn là biện pháp phòng thủ hiệu quả gọi là SYN cookies [RFC 4987] hiện được triển khai trên hầu hết hệ điều hành chính. SYN cookies hoạt động như sau:
>
> - Khi máy chủ nhận phân đoạn SYN, nó không biết phân đoạn đến từ người dùng hợp lệ hay là phần tấn công SYN flood. Vì vậy thay vì tạo kết nối TCP nửa mở cho SYN này, máy chủ tạo số thứ tự ban đầu TCP là hàm băm (hash) phức tạp của địa chỉ IP và số cổng nguồn và đích trong phân đoạn SYN, cùng số bí mật chỉ máy chủ biết. Số thứ tự ban đầu được thiết kế cẩn thận này gọi là “cookie”. Máy chủ gửi máy khách gói SYNACK với số thứ tự ban đầu đặc biệt này. Quan trọng là máy chủ không ghi nhớ cookie hay bất kỳ trạng thái nào tương ứng SYN.
>
> - Máy khách hợp lệ trả phân đoạn ACK. Khi máy chủ nhận ACK, nó phải xác minh ACK tương ứng với SYN gửi trước đó. Làm thế nào nếu máy chủ không lưu bộ nhớ về phân đoạn SYN? Như bạn đoán, dùng cookie. Nhắc lại với ACK hợp lệ, giá trị trường xác nhận bằng số thứ tự ban đầu trong SYNACK (giá trị cookie trong trường hợp này) cộng một (Hình 3.39). Máy chủ chạy lại cùng hàm băm với địa chỉ IP và số cổng nguồn và đích trong SYNACK (giống SYN gốc) và số bí mật. Nếu kết quả hàm cộng một bằng giá trị xác nhận (cookie) trong SYNACK máy khách, máy chủ kết luận ACK tương ứng với SYN trước và hợp lệ. Máy chủ tạo kết nối hoàn toàn mở cùng socket.
>
> - Ngược lại, nếu máy khách không trả ACK, SYN gốc không gây hại cho máy chủ vì máy chủ chưa cấp tài nguyên phản hồi SYN giả mạo.