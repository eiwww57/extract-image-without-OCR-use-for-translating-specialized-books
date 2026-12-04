# 3.2 Dồn kênh và phân kênh

trong chương này là xen kẽ giữa các nguyên lý cơ bản và giao thức TCP. Ví dụ, trước tiên ta bàn truyền dữ liệu đáng tin cậy trong bối cảnh tổng quát, rồi bàn TCP cụ thể cung cấp truyền dữ liệu đáng tin cậy như thế nào. Tương tự, ta sẽ trước hết bàn kiểm soát tắc nghẽn trong bối cảnh tổng quát, rồi bàn TCP thực hiện kiểm soát tắc nghẽn ra sao. Nhưng trước khi đi vào những nội dung đó, hãy xem qua dồn kênh và phân kênh ở tầng vận chuyển.

## 3.2 Dồn kênh và phân kênh

Trong mục này, ta bàn dồn kênh và phân kênh (multiplexing and demultiplexing) tầng vận chuyển, tức là mở rộng dịch vụ chuyển phát máy chủ–máy chủ do tầng mạng cung cấp thành dịch vụ chuyển phát tiến trình–tiến trình cho các ứng dụng chạy trên các máy chủ. Để thảo luận cụ thể, ta xét dịch vụ cơ bản này của tầng vận chuyển trong bối cảnh Internet. Tuy nhiên, ta nhấn mạnh rằng dịch vụ dồn kênh/phân kênh là cần thiết cho mọi mạng máy tính. Ở máy chủ đích, tầng vận chuyển nhận các phân đoạn từ tầng mạng ngay bên dưới. Tầng vận chuyển có trách nhiệm đưa dữ liệu trong các phân đoạn này tới đúng tiến trình ứng dụng đang chạy trên máy chủ. Hãy xem một ví dụ. Giả sử bạn đang ngồi trước máy tính, vừa tải các trang Web vừa chạy một phiên FTP và hai phiên Telnet. Vậy bạn có bốn tiến trình ứng dụng mạng đang chạy — hai tiến trình Telnet, một tiến trình FTP và một tiến trình HTTP. Khi tầng vận chuyển trong máy tính của bạn nhận dữ liệu từ tầng mạng bên dưới, nó cần chuyển dữ liệu nhận được tới một trong bốn tiến trình đó. Giờ hãy xem việc này được thực hiện như thế nào. Trước hết nhắc lại từ Mục 2.7 rằng một tiến trình (là một phần của ứng dụng mạng) có thể có một hoặc nhiều socket — những “cửa” mà dữ liệu đi từ mạng vào tiến trình và từ tiến trình ra mạng. Vì vậy, như Hình 3.2 minh họa, tầng vận chuyển ở máy chủ nhận không thực sự chuyển dữ liệu thẳng tới một tiến trình, mà tới một socket trung gian. Vì tại bất kỳ thời điểm nào cũng có thể có nhiều hơn một socket trên máy chủ nhận, mỗi socket có một định danh duy nhất. Định dạng định danh phụ thuộc socket là socket UDP hay socket TCP, như ta sẽ bàn ngay sau đây.

![Hình 3.2](images/fig_3_2.png)

*Hình 3.2 ♦ Dồn kênh và phân kênh tầng vận chuyển*

Nhãn trên hình: Chú thích: Tiến trình; Socket; Tầng liên kết dữ liệu; Tầng vật lý; Tầng vận chuyển; Tầng ứng dụng; Tầng mạng; P1; P2; P3; P4.

Giờ hãy xét máy chủ nhận định tuyến một phân đoạn tầng vận chuyển đến tới đúng socket như thế nào. Mỗi phân đoạn tầng vận chuyển có một tập trường trong phân đoạn phục vụ mục đích này. Ở đầu nhận, tầng vận chuyển đọc các trường này để nhận diện socket nhận, rồi chuyển phân đoạn tới socket đó. Công việc chuyển dữ liệu trong một phân đoạn tầng vận chuyển tới đúng socket được gọi là **phân kênh (demultiplexing)**. Công việc thu thập các mảnh dữ liệu tại máy chủ nguồn từ các socket khác nhau, bọc từng mảnh bằng thông tin tiêu đề (sẽ dùng sau khi phân kênh) để tạo các phân đoạn, và chuyển các phân đoạn xuống tầng mạng được gọi là **dồn kênh (multiplexing)**. Lưu ý rằng tầng vận chuyển ở máy chủ trung gian trong Hình 3.2 phải phân kênh các phân đoạn đến từ tầng mạng bên dưới tới tiến trình P1 hoặc P2 phía trên; việc này được thực hiện bằng cách chuyển dữ liệu của phân đoạn đến tới socket tương ứng của tiến trình. Tầng vận chuyển ở máy chủ trung gian cũng phải thu thập dữ liệu đi ra từ các socket này, tạo các phân đoạn tầng vận chuyển và chuyển các phân đoạn xuống tầng mạng. Dù ta đã giới thiệu dồn kênh và phân kênh trong bối cảnh các giao thức vận chuyển Internet, điều quan trọng là nhận ra chúng là mối quan tâm bất cứ khi nào một giao thức đơn ở một tầng (ở tầng vận chuyển hoặc tầng khác) được nhiều giao thức ở tầng cao hơn kế tiếp sử dụng. Để minh họa công việc phân kênh, hãy nhớ lại phép ví von trong gia đình ở mục trước. Mỗi đứa trẻ được nhận diện bằng tên. Khi Bill nhận một chồng thư từ nhân viên bưu điện, anh thực hiện phân kênh bằng cách xem thư gửi cho ai rồi tự tay giao thư cho anh chị em. Ann thực hiện dồn kênh khi thu thập thư từ anh chị em và giao chồng thư đó cho nhân viên bưu điện.

Giờ, khi đã hiểu vai trò của dồn kênh và phân kênh tầng vận chuyển, hãy xem chúng thực sự được thực hiện trong một máy chủ như thế nào. Từ thảo luận trên, ta biết dồn kênh tầng vận chuyển đòi hỏi (1) mỗi socket có định danh duy nhất, và (2) mỗi phân đoạn có các trường đặc biệt chỉ ra socket mà phân đoạn sẽ được chuyển tới. Các trường đặc biệt này, minh họa ở Hình 3.3, là trường số cổng nguồn (source port number) và trường số cổng đích (destination port number). (Phân đoạn UDP và TCP còn có các trường khác, như bàn ở các mục sau trong chương này.) Mỗi số cổng là số 16 bit, từ 0 đến 65535. Các số cổng từ 0 đến 1023 gọi là **số cổng đã biết rõ (well-known port numbers)** và bị hạn chế, nghĩa là được dành riêng cho các giao thức mạng đã biết rõ như HTTP (dùng số cổng 80) và FTP (dùng số cổng 21). Danh sách số cổng đã biết rõ có trong RFC 1700 và được cập nhật tại http://www.iana.org [RFC 3232]. Khi phát triển ứng dụng mới (như ứng dụng đơn giản ở Mục 2.7), ta phải gán cho ứng dụng một số cổng. Giờ đã rõ cách tầng vận chuyển có thể triển khai dịch vụ phân kênh: mỗi socket trên máy chủ có thể được gán một số cổng, và khi một phân đoạn đến máy chủ, tầng vận chuyển đọc số cổng đích trong phân đoạn và chuyển phân đoạn tới socket tương ứng. Dữ liệu trong phân đoạn rồi đi qua socket vào tiến trình gắn với socket đó. Như ta sẽ thấy, về cơ bản UDP làm như vậy. Tuy nhiên, ta cũng sẽ thấy dồn kênh/phân kênh trong TCP còn tinh tế hơn.

![Hình 3.3](images/fig_3_3.png)

*Hình 3.3 ♦ Trường số cổng nguồn và số cổng đích trong phân đoạn tầng vận chuyển*

Nhãn trên hình: Số cổng nguồn 32 bit; Số cổng đích; Các trường tiêu đề khác; Dữ liệu ứng dụng (thông điệp).

### Dồn kênh và phân kênh không kết nối

Nhắc lại từ Mục 2.7.1 rằng chương trình Python chạy trên một máy chủ có thể tạo socket UDP bằng dòng:

```python
clientSocket = socket(AF_INET, SOCK_DGRAM)
```

Khi socket UDP được tạo theo cách này, tầng vận chuyển tự động gán một số cổng cho socket. Cụ thể, tầng vận chuyển gán một số cổng trong khoảng 1024 đến 65535 hiện không được bất kỳ cổng UDP nào khác trên máy chủ sử dụng. Hoặc, sau khi tạo socket ta có thể thêm một dòng vào chương trình Python để liên kết một số cổng cụ thể (ví dụ 19157) với socket UDP này qua phương thức `bind()` của socket:

```python
clientSocket.bind(('', 19157))
```

Nếu nhà phát triển ứng dụng viết mã đang triển khai phía máy chủ của một giao thức “đã biết rõ”, thì nhà phát triển phải gán số cổng đã biết rõ tương ứng. Thông thường, phía máy khách của ứng dụng để tầng vận chuyển tự động (và trong suốt) gán số cổng, còn phía máy chủ gán một số cổng cụ thể. Khi các số cổng đã được gán cho socket UDP, giờ ta có thể mô tả chính xác dồn kênh/phân kênh UDP. Giả sử một tiến trình trên Máy chủ A, với cổng UDP 19157, muốn gửi một mảnh dữ liệu ứng dụng tới tiến trình có cổng UDP 46428 trên Máy chủ B. Tầng vận chuyển ở Máy chủ A tạo một phân đoạn tầng vận chuyển gồm dữ liệu ứng dụng, số cổng nguồn (19157), số cổng đích (46428) và hai giá trị khác (sẽ bàn sau, nhưng không quan trọng cho thảo luận hiện tại). Tầng vận chuyển rồi chuyển phân đoạn thu được xuống tầng mạng. Tầng mạng bọc phân đoạn trong một datagram IP và nỗ lực chuyển phát nỗ lực tốt nhất (best-effort) để đưa phân đoạn tới máy chủ nhận. Nếu phân đoạn đến Máy chủ B nhận, tầng vận chuyển ở máy chủ nhận đọc số cổng đích trong phân đoạn (46428) và chuyển phân đoạn tới socket được nhận diện bởi cổng 46428. Lưu ý Máy chủ B có thể đang chạy nhiều tiến trình, mỗi tiến trình có socket UDP riêng và số cổng gắn kèm. Khi các phân đoạn UDP đến từ mạng, Máy chủ B phân kênh từng phân đoạn tới đúng socket bằng cách đọc số cổng đích của phân đoạn. Điều quan trọng cần lưu ý là một socket UDP được nhận diện đầy đủ bởi một **bộ đôi (two-tuple)** gồm địa chỉ IP đích và số cổng đích. Do đó, nếu hai phân đoạn UDP có địa chỉ IP nguồn và/hoặc số cổng nguồn khác nhau, nhưng cùng địa chỉ IP đích và số cổng đích, thì cả hai phân đoạn sẽ được chuyển tới cùng một tiến trình đích qua cùng một socket đích. Bạn có thể thắc mắc số cổng nguồn dùng để làm gì. Như Hình 3.4 cho thấy, trong phân đoạn từ A sang B, số cổng nguồn đóng vai một phần của “địa chỉ hồi đáp” — khi B muốn gửi một phân đoạn trở lại A, số cổng đích trong phân đoạn từ B sang A sẽ lấy giá trị từ số cổng nguồn của phân đoạn từ A sang B. (Địa chỉ hồi đáp đầy đủ là địa chỉ IP của A cùng số cổng nguồn.) Ví dụ, nhớ lại chương trình máy chủ UDP đã học ở Mục 2.7. Trong UDPServer.py, máy chủ dùng phương thức `recvfrom()` để lấy số cổng phía máy khách (nguồn) từ phân đoạn nhận được từ máy khách; sau đó máy chủ gửi phân đoạn mới tới máy khách, với số cổng nguồn vừa trích làm số cổng đích trong phân đoạn mới này.

![Hình 3.4](images/fig_3_4.png)

*Hình 3.4 ♦ Đảo số cổng nguồn và số cổng đích*

Nhãn trên hình: Máy chủ A; Tiến trình máy khách; Socket; Máy chủ B; số cổng nguồn: 19157, số cổng đích: 46428; số cổng nguồn: 46428, số cổng đích: 19157.

### Dồn kênh và phân kênh hướng kết nối

Để hiểu phân kênh TCP, ta cần xem kỹ socket TCP và thiết lập kết nối TCP. Một khác biệt tinh tế giữa socket TCP và socket UDP là socket TCP được nhận diện bởi một **bộ bốn (four-tuple)**: (địa chỉ IP nguồn, số cổng nguồn, địa chỉ IP đích, số cổng đích). Vì vậy, khi một phân đoạn TCP đến từ mạng vào một máy chủ, máy chủ dùng cả bốn giá trị để phân kênh phân đoạn tới đúng socket. Cụ thể, trái với UDP, hai phân đoạn TCP đến với địa chỉ IP nguồn hoặc số cổng nguồn khác nhau sẽ (trừ phân đoạn TCP mang yêu cầu thiết lập kết nối ban đầu) được chuyển tới hai socket khác nhau. Để hiểu sâu hơn, hãy xem lại ví dụ lập trình máy khách–máy chủ TCP ở Mục 2.7.2:

- Ứng dụng máy chủ TCP có một “socket chào đón (welcoming socket)” chờ các yêu cầu thiết lập kết nối từ máy khách TCP (xem Hình 2.29) trên số cổng 12000.

- Máy khách TCP tạo socket và gửi phân đoạn yêu cầu thiết lập kết nối bằng các dòng:

```python
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, 12000))
```

- Yêu cầu thiết lập kết nối không gì hơn một phân đoạn TCP với số cổng đích 12000 và một bit thiết lập kết nối đặc biệt được đặt trong tiêu đề TCP (bàn ở Mục 3.5). Phân đoạn cũng gồm số cổng nguồn do máy khách chọn.

- Khi hệ điều hành của máy tính chạy tiến trình máy chủ nhận phân đoạn yêu cầu kết nối đến với cổng đích 12000, nó định vị tiến trình máy chủ đang chờ chấp nhận kết nối trên cổng 12000. Tiến trình máy chủ rồi tạo socket mới:

```python
connectionSocket, addr = serverSocket.accept()
```

- Đồng thời, tầng vận chuyển ở máy chủ ghi nhận bốn giá trị sau trong phân đoạn yêu cầu kết nối: (1) số cổng nguồn trong phân đoạn, (2) địa chỉ IP của máy chủ nguồn, (3) số cổng đích trong phân đoạn, và (4) địa chỉ IP của chính nó. Socket kết nối mới tạo được nhận diện bởi bốn giá trị này; mọi phân đoạn đến sau đó có số cổng nguồn, địa chỉ IP nguồn, số cổng đích và địa chỉ IP đích khớp bốn giá trị này sẽ được phân kênh tới socket này. Khi kết nối TCP đã sẵn sàng, máy khách và máy chủ có thể gửi dữ liệu cho nhau.

Máy chủ có thể hỗ trợ nhiều socket kết nối TCP đồng thời, mỗi socket gắn với một tiến trình và mỗi socket được nhận diện bởi bộ bốn riêng. Khi một phân đoạn TCP đến máy chủ, cả bốn trường (địa chỉ IP nguồn, số cổng nguồn, địa chỉ IP đích, số cổng đích) được dùng để phân kênh phân đoạn tới đúng socket.

> **Tập trung vào an ninh: Quét cổng (port scanning)**
>
> Ta đã thấy một tiến trình máy chủ kiên nhẫn chờ trên một cổng mở để máy khách từ xa liên hệ. Một số cổng được dành cho các ứng dụng đã biết rõ (ví dụ máy chủ Web, FTP, DNS và SMTP); các cổng khác theo quy ước được các ứng dụng phổ biến dùng (ví dụ máy chủ Microsoft Windows SQL lắng nghe yêu cầu trên cổng UDP 1434). Vì vậy, nếu xác định được một cổng đang mở trên máy chủ, ta có thể ánh xạ cổng đó tới một ứng dụng cụ thể đang chạy trên máy chủ. Điều này rất hữu ích cho quản trị viên hệ thống, những người thường muốn biết ứng dụng mạng nào đang chạy trên các máy chủ trong mạng của họ. Nhưng kẻ tấn công, để “khảo sát mục tiêu”, cũng muốn biết cổng nào mở trên máy chủ đích. Nếu phát hiện máy chủ chạy ứng dụng có lỗ hổng bảo mật đã biết (ví dụ máy chủ SQL lắng nghe trên cổng 1434 từng bị tràn bộ đệm (buffer overflow), cho phép người dùng từ xa thực thi mã tùy ý trên máy chủ dễ tổn thương — lỗ hổng bị khai thác bởi sâu Slammer [CERT 2003–04]), thì máy chủ đó sẵn sàng bị tấn công. Xác định ứng dụng nào đang lắng nghe trên cổng nào là tác vụ tương đối dễ. Thật vậy có nhiều chương trình phạm vi công cộng, gọi là **bộ quét cổng (port scanners)**, làm đúng việc đó. Có lẽ được dùng rộng rãi nhất trong số này là **nmap**, miễn phí tại http://nmap.org và có trong hầu hết bản phân phối Linux. Với TCP, nmap quét tuần tự các cổng, tìm cổng chấp nhận kết nối TCP. Với UDP, nmap cũng quét tuần tự các cổng, tìm cổng UDP phản hồi khi nhận phân đoạn UDP được gửi tới. Trong cả hai trường hợp, nmap trả về danh sách cổng mở, đóng hoặc không thể truy cập. Một máy chủ chạy nmap có thể thử quét bất kỳ máy chủ đích nào trên Internet. Ta sẽ quay lại nmap ở Mục 3.5.6, khi bàn quản lý kết nối TCP.

Tình huống được minh họa ở Hình 3.5: Máy chủ C khởi tạo hai phiên HTTP tới máy chủ B, và Máy chủ A khởi tạo một phiên HTTP tới B. Máy chủ A, C và máy chủ B mỗi bên có địa chỉ IP duy nhất — lần lượt là A, C và B. Máy chủ C gán hai số cổng nguồn khác nhau (26145 và 7532) cho hai kết nối HTTP. Vì Máy chủ A chọn số cổng nguồn độc lập với C, A cũng có thể gán số cổng nguồn 26145 cho kết nối HTTP của mình. Nhưng điều này không phải vấn đề — máy chủ B vẫn có thể phân kênh đúng hai kết nối cùng số cổng nguồn, vì hai kết nối có địa chỉ IP nguồn khác nhau.

![Hình 3.5](images/fig_3_5.png)

*Hình 3.5 ♦ Hai máy khách dùng cùng số cổng đích (80) để truyền thông với cùng một ứng dụng máy chủ Web*

Nhãn trên hình: số cổng nguồn: 7532, số cổng đích: 80, địa chỉ IP nguồn: C, địa chỉ IP đích: B; số cổng nguồn: 26145, số cổng đích: 80, địa chỉ IP nguồn: C, địa chỉ IP đích: B; số cổng nguồn: 26145, số cổng đích: 80, địa chỉ IP nguồn: A, địa chỉ IP đích: B; Tiến trình HTTP theo từng kết nối; Phân kênh tầng vận chuyển; Máy chủ Web B; Máy khách Web máy chủ C; Máy khách Web máy chủ A.

### Máy chủ Web và TCP

Trước khi kết thúc phần thảo luận này, sẽ hữu ích nếu nói thêm vài điều về máy chủ Web và cách chúng dùng số cổng. Xét một máy chủ chạy máy chủ Web, chẳng hạn máy chủ Web Apache, trên cổng 80. Khi các máy khách (ví dụ trình duyệt) gửi phân đoạn tới máy chủ, mọi phân đoạn đều có cổng đích 80. Cụ thể, cả các phân đoạn thiết lập kết nối ban đầu lẫn các phân đoạn mang thông điệp HTTP