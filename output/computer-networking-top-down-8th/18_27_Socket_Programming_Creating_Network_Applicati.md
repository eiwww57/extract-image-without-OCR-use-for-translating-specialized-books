máy khách dùng một máy chủ CDN (CDN) cụ thể. Hơn nữa, CDN của Netflix dùng bộ nhớ đệm đẩy (push caching) chứ không phải bộ nhớ đệm kéo (pull caching) (Mục 2.2.5): nội dung được đẩy vào các máy chủ theo lịch vào giờ thấp điểm, thay vì được nạp động khi xảy ra cache miss.

**YouTube** Với hàng trăm giờ video được tải lên YouTube mỗi phút và vài tỷ lượt xem video mỗi ngày, YouTube không thể chối cãi là trang chia sẻ video lớn nhất thế giới. YouTube ra mắt dịch vụ vào tháng 4 năm 2005 và được Google mua lại vào tháng 11 năm 2006. Dù thiết kế và giao thức Google/YouTube là độc quyền, qua vài nỗ lực đo lường độc lập ta có thể nắm cơ bản cách YouTube vận hành [Zink 2009; Torres 2011; Adhikari 2011a]. Tương tự Netflix, YouTube dùng rộng rãi công nghệ CDN để phân phối video [Torres 2011]. Cũng giống Netflix, Google dùng CDN riêng để phân phối video YouTube, và đã lắp các cụm máy chủ tại hàng trăm điểm trao đổi Internet (IXP) và vị trí ISP khác nhau. Từ các vị trí này và trực tiếp từ các trung tâm dữ liệu khổng lồ, Google phân phối video YouTube [Adhikari 2011a]. Tuy nhiên, khác Netflix, Google dùng bộ nhớ đệm kéo, như mô tả ở Mục 2.2.5, và chuyển hướng DNS, như mô tả ở Mục 2.6.3. Phần lớn thời gian, chiến lược chọn cụm của Google hướng máy khách tới cụm có RTT giữa máy khách và cụm thấp nhất; tuy nhiên, để cân bằng tải giữa các cụm, đôi khi máy khách bị chuyển hướng (qua DNS) tới một cụm xa hơn [Torres 2011]. YouTube dùng phát trực tuyến HTTP, thường chỉ có vài phiên bản khác nhau cho một video, mỗi phiên bản với bitrate và mức chất lượng tương ứng. YouTube không dùng phát thích ứng (như DASH), mà yêu cầu người dùng tự chọn phiên bản. Để tiết kiệm băng thông (Bandwidth) và tài nguyên máy chủ bị lãng phí do tua lại hoặc kết thúc sớm, YouTube dùng yêu cầu phạm vi byte HTTP để giới hạn lưu lượng truyền sau khi đã tải trước đủ lượng video mục tiêu. Mỗi ngày có vài triệu video được tải lên YouTube. Không chỉ video YouTube được phát trực tuyến từ máy chủ xuống máy khách qua HTTP, người tải video YouTube cũng đẩy video từ máy khách lên máy chủ qua HTTP. YouTube xử lý từng video nhận được, chuyển sang định dạng video YouTube và tạo nhiều phiên bản ở các bitrate khác nhau. Xử lý này diễn ra hoàn toàn trong các trung tâm dữ liệu của Google. (Xem case study về hạ tầng mạng của Google ở Mục 2.6.3.)

# 2.7 Lập trình socket: Tạo ứng dụng mạng

Giờ ta đã xem một số ứng dụng mạng quan trọng, hãy khám phá cách các chương trình ứng dụng mạng thực sự được tạo ra. Nhắc lại từ Mục 2.1, một ứng dụng mạng điển hình gồm một cặp chương trình — chương trình máy khách và chương trình máy chủ — nằm ở hai hệ thống đầu cuối khác nhau. Khi hai chương trình này được thực thi, một tiến trình máy khách và một tiến trình máy chủ được tạo ra, và các tiến trình này truyền thông với nhau bằng cách đọc từ và ghi vào socket. Khi tạo ứng dụng mạng, nhiệm vụ chính của nhà phát triển vì thế là viết mã cho cả chương trình máy khách lẫn máy chủ. Có hai loại ứng dụng mạng. Một loại là triển khai mà cách vận hành được quy định trong một chuẩn giao thức, chẳng hạn RFC hoặc tài liệu chuẩn khác; ứng dụng như vậy đôi khi được gọi là “mở”, vì các quy tắc quy định cách vận hành của nó được mọi người biết. Với triển khai như vậy, chương trình máy khách và máy chủ phải tuân thủ các quy tắc do RFC quy định. Ví dụ, chương trình máy khách có thể là triển khai phía máy khách của giao thức HTTP, được bàn ở Mục 2.2 và định nghĩa chính xác trong RFC 2616; tương tự, chương trình máy chủ có thể là triển khai giao thức máy chủ HTTP, cũng được định nghĩa chính xác trong RFC 2616. Nếu một nhà phát triển viết mã cho chương trình máy khách và nhà phát triển khác viết mã cho chương trình máy chủ, và cả hai đều tuân thủ cẩn thận quy tắc của RFC, thì hai chương trình sẽ có thể tương tác được với nhau. Thật vậy, nhiều ứng dụng mạng ngày nay có giao tiếp giữa chương trình máy khách và máy chủ do các nhà phát triển độc lập tạo ra — ví dụ trình duyệt Google Chrome giao tiếp với máy chủ Web Apache, hoặc máy khách BitTorrent giao tiếp với tracker BitTorrent. Loại ứng dụng mạng kia là ứng dụng mạng độc quyền. Trong trường hợp này, chương trình máy khách và máy chủ dùng một giao thức tầng ứng dụng chưa được công bố công khai trong RFC hay nơi khác. Một nhà phát triển (hoặc nhóm phát triển) tạo cả chương trình máy khách và máy chủ, và nhà phát triển kiểm soát hoàn toàn nội dung mã. Nhưng vì mã không triển khai giao thức mở, các nhà phát triển độc lập khác sẽ không thể viết mã tương tác được với ứng dụng. Trong mục này, ta xem các vấn đề then chốt khi phát triển ứng dụng máy khách–máy chủ, và ta sẽ “lấm tay” bằng cách xem mã triển khai một ứng dụng máy khách–máy chủ rất đơn giản. Trong giai đoạn phát triển, một trong những quyết định đầu tiên nhà phát triển phải đưa ra là ứng dụng sẽ chạy trên TCP hay trên UDP. Nhắc lại rằng TCP hướng kết nối (connection-oriented) và cung cấp kênh luồng byte đáng tin cậy mà dữ liệu chảy qua giữa hai hệ thống đầu cuối. UDP không kết nối (connectionless) và gửi các gói tin (Packet) dữ liệu độc lập từ một hệ thống đầu cuối sang hệ thống đầu cuối kia, không có đảm bảo về giao nhận. Nhắc lại thêm rằng khi chương trình máy khách hoặc máy chủ triển khai giao thức được định nghĩa bởi RFC, nó nên dùng số cổng đã biết rõ gắn với giao thức đó; ngược lại, khi phát triển ứng dụng độc quyền, nhà phát triển phải cẩn thận tránh dùng các số cổng đã biết rõ như vậy. (Số cổng được đề cập ngắn gọn ở Mục 2.1. Chúng được bàn kỹ hơn ở Chương 3.) Ta giới thiệu lập trình socket UDP và TCP qua một ứng dụng UDP đơn giản và một ứng dụng TCP đơn giản. Ta trình bày các ứng dụng UDP và TCP đơn giản bằng Python 3. Ta có thể viết mã bằng Java, C hoặc C++, nhưng ta chọn Python chủ yếu vì Python thể hiện rõ các khái niệm socket then chốt. Với Python có ít dòng mã hơn, và mỗi dòng có thể giải thích cho lập trình viên mới bắt đầu mà không khó khăn. Nhưng bạn không cần lo nếu chưa quen Python. Bạn vẫn có thể theo dõi mã dễ dàng nếu đã có kinh nghiệm lập trình Java, C hoặc C++. Nếu bạn quan tâm lập trình máy khách–máy chủ bằng Java, hãy xem Companion Website của giáo trình này; trên thực tế, bạn có thể tìm ở đó toàn bộ ví dụ trong mục này (và các lab liên quan) bằng Java. Với độc giả quan tâm lập trình máy khách–máy chủ bằng C, có vài tài liệu tham khảo tốt [Donahoo 2001; Stevens 1997; Frost 1994]; các ví dụ Python dưới đây của ta có diện mạo và cảm giác tương tự C.

## 2.7.1 Lập trình socket với UDP

Trong tiểu mục này, ta viết các chương trình máy khách–máy chủ đơn giản dùng UDP; ở mục sau, ta viết các chương trình tương tự dùng TCP. Nhắc lại từ Mục 2.1 rằng các tiến trình chạy trên các máy khác nhau truyền thông với nhau bằng cách gửi thông điệp vào socket. Ta nói mỗi tiến trình tương tự một ngôi nhà và socket của tiến trình tương tự một cánh cửa. Ứng dụng nằm một bên cửa trong nhà; giao thức tầng vận chuyển nằm bên kia cửa ở thế giới bên ngoài. Nhà phát triển ứng dụng kiểm soát mọi thứ ở phía tầng ứng dụng của socket; tuy nhiên, họ ít kiểm soát phía tầng vận chuyển. Giờ hãy xem kỹ hơn tương tác giữa hai tiến trình truyền thông dùng socket UDP. Trước khi tiến trình gửi có thể đẩy một gói tin dữ liệu ra cửa socket, khi dùng UDP, nó trước hết phải gắn địa chỉ đích vào gói tin. Sau khi gói tin đi qua socket của bên gửi, Internet sẽ dùng địa chỉ đích này để định tuyến gói tin qua Internet tới socket trong tiến trình nhận. Khi gói tin tới socket nhận, tiến trình nhận sẽ lấy gói tin qua socket, rồi kiểm tra nội dung gói tin và hành động thích hợp. Vậy bạn có thể đang thắc mắc, địa chỉ đích gắn vào gói tin gồm những gì? Như bạn có thể đoán, địa chỉ IP của host đích là một phần của địa chỉ đích. Nhờ có địa chỉ IP đích trong gói tin, các router trên Internet có thể định tuyến gói tin qua Internet tới host đích. Nhưng vì một host có thể đang chạy nhiều tiến trình ứng dụng mạng, mỗi tiến trình có một hoặc nhiều socket, cũng cần nhận diện socket cụ thể trên host đích. Khi một socket được tạo, một định danh, gọi là số cổng (port number), được gán cho nó. Vậy, như bạn có thể đoán, địa chỉ đích của gói tin cũng gồm số cổng của socket. Tóm lại, tiến trình gửi gắn vào gói tin một địa chỉ đích, gồm địa chỉ IP của host đích và số cổng của socket đích. Hơn nữa, như ta sẽ thấy ngay, địa chỉ nguồn của bên gửi — gồm địa chỉ IP của host nguồn và số cổng của socket nguồn — cũng được gắn vào gói tin. Tuy nhiên, việc gắn địa chỉ nguồn vào gói tin thường không do mã ứng dụng UDP thực hiện; thay vào đó hệ điều hành bên dưới làm tự động. Ta dùng ứng dụng máy khách–máy chủ đơn giản sau để minh họa lập trình socket cho cả UDP lẫn TCP:

1. Máy khách đọc một dòng ký tự (dữ liệu) từ bàn phím và gửi dữ liệu tới máy chủ.
2. Máy chủ nhận dữ liệu và chuyển các ký tự sang chữ hoa.
3. Máy chủ gửi dữ liệu đã sửa tới máy khách.
4. Máy khách nhận dữ liệu đã sửa và hiển thị dòng trên màn hình.

Hình 2.27 làm nổi bật các hoạt động chính liên quan tới socket của máy khách và máy chủ giao tiếp qua dịch vụ vận chuyển UDP.

![Hình 2.27](images/fig_2_27.png)

*Hình 2.27 ♦ Ứng dụng máy khách–máy chủ dùng UDP*

Nhãn trên hình: Tạo socket, cổng=x: Máy chủ; serverSocket = socket(AF_INET,SOCK_DGRAM) (Chạy trên serverIP); Máy khách; Đọc phân đoạn UDP từ serverSocket; Ghi phản hồi lên serverSocket, chỉ rõ địa chỉ máy khách, số cổng; Tạo datagram với serverIP và cổng=x; gửi datagram qua clientSocket; Tạo socket: clientSocket = socket(AF_INET,SOCK_DGRAM); Đọc datagram từ clientSocket; Đóng clientSocket.

Giờ ta bắt tay vào xem cặp chương trình máy khách–máy chủ cho triển khai UDP của ứng dụng đơn giản này. Ta cũng cung cấp phân tích chi tiết từng dòng sau mỗi chương trình. Ta bắt đầu với máy khách UDP, sẽ gửi một thông điệp đơn giản ở tầng ứng dụng tới máy chủ. Để máy chủ có thể nhận và trả lời thông điệp của máy khách, nó phải sẵn sàng và đang chạy — tức là phải chạy như một tiến trình trước khi máy khách gửi thông điệp. Chương trình máy khách tên UDPClient.py, và chương trình máy chủ tên UDPServer.py. Để nhấn mạnh các vấn đề then chốt, ta cố ý cung cấp mã tối giản. “Mã tốt” chắc chắn sẽ có thêm vài dòng phụ trợ, đặc biệt để xử lý trường hợp lỗi. Với ứng dụng này, ta tùy ý chọn 12000 làm số cổng máy chủ.

**UDPClient.py** Đây là mã phía máy khách của ứng dụng:

```python
from socket import *
serverName = ’hostname’
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)
message = input(’Input lowercase sentence:’)
clientSocket.sendto(message.encode(),(serverName, serverPort))
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
print(modifiedMessage.decode())
clientSocket.close()
```

Giờ hãy xem các dòng mã trong UDPClient.py.

`from socket import *`

Module socket là nền tảng của mọi truyền thông mạng trong Python. Bằng cách gồm dòng này, ta có thể tạo socket trong chương trình.

`serverName = ’hostname’`  
`serverPort = 12000`

Dòng đầu đặt biến serverName thành chuỗi ‘hostname’. Ở đây ta cung cấp chuỗi chứa hoặc địa chỉ IP của máy chủ (ví dụ, “128.138.32.126”) hoặc hostname của máy chủ (ví dụ, “cis.poly.edu”). Nếu dùng hostname, tra cứu DNS sẽ tự động được thực hiện để lấy địa chỉ IP.) Dòng thứ hai đặt biến số nguyên serverPort thành 12000.

`clientSocket = socket(AF_INET, SOCK_DGRAM)`

Dòng này tạo socket của máy khách, gọi là clientSocket. Tham số đầu chỉ họ địa chỉ (address family); cụ thể, AF_INET cho biết mạng bên dưới dùng IPv4. (Đừng lo về điều này bây giờ — ta sẽ bàn IPv4 ở Chương 4.) Tham số thứ hai cho biết socket thuộc kiểu SOCK_DGRAM, nghĩa là socket UDP (chứ không phải socket TCP). Lưu ý rằng ta không chỉ định số cổng của socket máy khách khi tạo; thay vào đó ta để hệ điều hành làm việc này. Giờ cửa của tiến trình máy khách đã được tạo, ta muốn tạo thông điệp để gửi qua cửa.

`message = input(’Input lowercase sentence:’)`

input() là hàm có sẵn trong Python. Khi lệnh này được thực thi, người dùng ở máy khách được nhắc với câu “Input lowercase sentence:” Người dùng rồi dùng bàn phím nhập một dòng, được đưa vào biến message. Giờ ta có socket và thông điệp, ta muốn gửi thông điệp qua socket tới host đích.

`clientSocket.sendto(message.encode(), (serverName, serverPort))`

Ở dòng trên, ta trước hết chuyển thông điệp từ kiểu chuỗi sang kiểu byte, vì ta cần gửi byte vào socket; việc này được thực hiện bằng phương thức encode(). Phương thức sendto() gắn địa chỉ đích (serverName, serverPort) vào thông điệp và gửi gói tin kết quả vào socket của tiến trình, clientSocket. (Như đã nói trước đó, địa chỉ nguồn cũng được gắn vào gói tin, dù việc này làm tự động chứ không được mã chỉ rõ.) Gửi thông điệp từ máy khách tới máy chủ qua socket UDP đơn giản vậy thôi! Sau khi gửi gói tin, máy khách chờ nhận dữ liệu từ máy chủ.

`modifiedMessage, serverAddress = clientSocket.recvfrom(2048)`

Với dòng trên, khi một gói tin từ Internet tới socket của máy khách, dữ liệu gói tin được đưa vào biến modifiedMessage và địa chỉ nguồn gói tin được đưa vào biến serverAddress. Biến serverAddress gồm cả địa chỉ IP và số cổng của máy chủ. Chương trình UDPClient thực ra không cần thông tin địa chỉ máy chủ này, vì nó đã biết địa chỉ máy chủ từ đầu; nhưng dòng Python này vẫn cung cấp địa chỉ máy chủ. Phương thức recvfrom cũng nhận kích thước bộ đệm 2048 làm đầu vào. (Kích thước bộ đệm này phù hợp cho hầu hết mục đích.)

`print(modifiedMessage.decode())`

Dòng này in modifiedMessage trên màn hình người dùng, sau khi chuyển thông điệp từ byte sang chuỗi. Nó phải là dòng gốc mà người dùng đã gõ, nhưng giờ viết hoa.

`clientSocket.close()`

Dòng này đóng socket. Tiến trình rồi kết thúc.

**UDPServer.py** Giờ hãy xem phía máy chủ của ứng dụng:

```python
from socket import *
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind((’’, serverPort))
print(”The server is ready to receive”)
while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)
```

Lưu ý rằng phần đầu UDPServer tương tự UDPClient. Nó cũng import module socket, cũng đặt biến số nguyên serverPort thành 12000, và cũng tạo socket kiểu SOCK_DGRAM (socket UDP). Dòng mã đầu tiên khác đáng kể so với UDPClient là:

`serverSocket.bind((’’, serverPort))`

Dòng trên bind (tức gán) số cổng 12000 cho socket của máy chủ. Vì vậy, trong UDPServer, mã (do nhà phát triển ứng dụng viết) gán rõ số cổng cho socket. Theo cách này, khi ai đó gửi gói tin tới cổng 12000 tại địa chỉ IP của máy chủ, gói tin đó sẽ được hướng tới socket này. UDPServer rồi vào vòng lặp while; vòng lặp while cho phép UDPServer nhận và xử lý gói tin từ máy khách vô hạn. Trong vòng lặp while, UDPServer chờ một gói tin tới.

`message, clientAddress = serverSocket.recvfrom(2048)`

Dòng mã này tương tự như ta thấy trong UDPClient. Khi một gói tin tới socket của máy chủ, dữ liệu gói tin được đưa vào biến message và địa chỉ nguồn gói tin được đưa vào biến clientAddress. Biến clientAddress gồm cả địa chỉ IP và số cổng của máy khách. Ở đây, UDPServer sẽ dùng thông tin địa chỉ này, vì nó cung cấp địa chỉ trả lời, tương tự địa chỉ trả về trong thư bưu chính thông thường. Với thông tin địa chỉ nguồn này, máy chủ giờ biết nên hướng phản hồi tới đâu.

`modifiedMessage = message.decode().upper()`

Dòng này là cốt lõi của ứng dụng đơn giản của ta. Nó lấy dòng do máy khách gửi và, sau khi chuyển thông điệp sang chuỗi, dùng phương thức upper() để viết hoa.

`serverSocket.sendto(modifiedMessage.encode(), clientAddress)`

Dòng cuối này gắn địa chỉ máy khách (địa chỉ IP và số cổng) vào thông điệp đã viết hoa (sau khi chuyển chuỗi sang byte), và gửi gói tin kết quả vào socket của máy chủ. (Như đã nói trước đó, địa chỉ máy chủ cũng được gắn vào gói tin, dù việc này làm tự động chứ không được mã chỉ rõ.) Internet rồi sẽ giao gói tin tới địa chỉ máy khách này. Sau khi máy chủ gửi gói tin, nó vẫn ở trong vòng lặp while, chờ gói tin UDP khác tới (từ bất kỳ máy khách nào chạy trên bất kỳ host nào). Để kiểm thử cặp chương trình, bạn chạy UDPClient.py trên một host và UDPServer.py trên host khác. Hãy chắc chắn ghi đúng hostname hoặc địa chỉ IP của máy chủ trong UDPClient.py. Tiếp theo, bạn thực thi UDPServer.py, chương trình máy chủ đã biên dịch, trên host máy chủ. Việc này tạo một tiến trình trên máy chủ rảnh cho đến khi được một máy khách liên hệ. Rồi bạn thực thi UDPClient.py, chương trình máy khách đã biên dịch, trên máy khách. Việc này tạo một tiến trình trên máy khách. Cuối cùng, để dùng ứng dụng ở máy khách, bạn gõ một câu rồi nhấn Enter. Để phát triển ứng dụng máy khách–máy chủ UDP riêng, bạn có thể bắt đầu bằng cách sửa nhẹ chương trình máy khách hoặc máy chủ. Ví dụ, thay vì chuyển tất cả chữ cái sang chữ hoa, máy chủ có thể đếm số lần chữ cái s xuất hiện và trả về số này. Hoặc bạn có thể sửa máy khách để sau khi nhận câu viết hoa, người dùng tiếp tục gửi thêm câu tới máy chủ.

## 2.7.2 Lập trình socket với TCP

Khác UDP, TCP là giao thức hướng kết nối. Điều này có nghĩa là trước khi máy khách và máy chủ có thể bắt đầu gửi dữ liệu cho nhau, họ trước hết cần bắt tay và thiết lập kết nối TCP. Một đầu của kết nối TCP gắn với socket máy khách và đầu kia gắn với socket máy chủ. Khi tạo kết nối TCP, ta liên kết với nó địa chỉ socket máy khách (địa chỉ IP và số cổng) và địa chỉ socket máy chủ (địa chỉ IP và số cổng). Với kết nối TCP đã thiết lập, khi một phía muốn gửi dữ liệu sang phía kia, nó chỉ cần thả dữ liệu vào kết nối TCP qua socket của mình. Điều này khác UDP, với UDP máy chủ phải gắn địa chỉ đích vào gói tin trước khi thả gói tin vào socket. Giờ hãy xem kỹ hơn tương tác của chương trình máy khách và máy chủ trong TCP. Máy khách có nhiệm vụ khởi tạo liên hệ với máy chủ. Để máy chủ có thể phản ứng với liên hệ ban đầu của máy khách, máy chủ phải sẵn sàng. Điều này ngụ ý hai điều. Thứ nhất, như trường hợp UDP, máy chủ TCP phải chạy như một tiến trình trước khi máy khách cố khởi tạo liên hệ. Thứ hai, chương trình máy chủ phải có một cánh cửa đặc biệt — chính xác hơn, một socket đặc biệt — chào đón liên hệ ban đầu từ tiến trình máy khách chạy trên một host bất kỳ. Dùng phép so sánh nhà/cửa cho tiến trình/socket, ta đôi khi gọi liên hệ ban đầu của máy khách là “gõ cửa cánh cửa chào đón”. Với tiến trình máy chủ đang chạy, tiến trình máy khách có thể khởi tạo kết nối TCP tới máy chủ. Việc này được thực hiện trong chương trình máy khách bằng cách tạo socket TCP. Khi máy khách tạo socket TCP, nó chỉ định địa chỉ của socket chào đón trên máy chủ, cụ thể là địa chỉ IP của host máy chủ và số cổng của socket. Sau khi tạo socket, máy khách khởi tạo bắt tay ba bước (Three-way Handshake) và thiết lập kết nối TCP với máy chủ. Bắt tay ba bước, diễn ra trong tầng vận chuyển, hoàn toàn vô hình đối với chương trình máy khách và máy chủ. Trong bắt tay ba bước, tiến trình máy khách gõ cửa cánh cửa chào đón của tiến trình máy chủ. Khi máy chủ “nghe” tiếng gõ, nó tạo một cánh cửa mới — chính xác hơn, một socket mới dành riêng cho máy khách đang kết nối đó. Trong ví dụ dưới đây, cánh cửa chào đón là đối tượng socket TCP ta gọi serverSocket; socket mới được tạo dành cho máy khách đang thực hiện kết nối gọi là connectionSocket. Sinh viên lần đầu gặp socket TCP đôi khi nhầm lẫn socket chào đón (điểm liên hệ ban đầu cho mọi máy khách muốn giao tiếp với máy chủ) với mỗi socket kết nối phía máy chủ mới được tạo sau đó để giao tiếp với từng máy khách. Từ góc nhìn ứng dụng, socket máy khách và connectionSocket máy chủ được nối trực tiếp bằng một ống dẫn. Như Hình 2.28 cho thấy, tiến trình máy khách có thể gửi byte tùy ý vào socket của mình, và TCP đảm bảo tiến trình máy chủ sẽ nhận (qua connectionSocket) từng byte theo đúng thứ tự gửi. TCP vì thế cung cấp dịch vụ đáng tin cậy giữa tiến trình máy khách và máy chủ. Hơn nữa, giống như người có thể đi ra đi vào cùng một cánh cửa, tiến trình máy khách không chỉ gửi byte vào mà còn nhận byte từ socket của mình; tương tự, tiến trình máy chủ không chỉ nhận byte từ mà còn gửi byte vào connectionSocket của mình. Ta dùng cùng ứng dụng máy khách–máy chủ đơn giản để minh họa lập trình socket với TCP: Máy khách gửi một dòng dữ liệu tới máy chủ, máy chủ viết hoa dòng và gửi lại cho máy khách. Hình 2.29 làm nổi bật các hoạt động chính liên quan tới socket của máy khách và máy chủ giao tiếp qua dịch vụ vận chuyển TCP.

![Hình 2.28](images/fig_2_28.png)

*Hình 2.28 ♦ Tiến trình TCPServer có hai socket*

Nhãn trên hình: Tiến trình máy khách; Tiến trình máy chủ; Socket máy khách; Socket chào đón; Bắt tay ba bước; Connection socket; bytes; bytes.

**TCPClient.py** Đây là mã phía máy khách của ứng dụng:

```python
from socket import *
serverName = ’servername’
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName,serverPort))
sentence = input(’Input lowercase sentence:’)
clientSocket.send(sentence.encode())
modifiedSentence = clientSocket.recv(1024)
print(’From Server: ’, modifiedSentence.decode())
clientSocket.close()
```

Giờ hãy xem các dòng mã khác đáng kể so với triển khai UDP. Dòng đầu tiên như vậy là tạo socket máy khách.

`clientSocket = socket(AF_INET, SOCK_STREAM)`

Dòng này tạo socket của máy khách, gọi là clientSocket. Tham số đầu lại cho biết mạng bên dưới dùng IPv4. Tham số thứ hai cho biết socket thuộc kiểu SOCK_STREAM, nghĩa là socket TCP (chứ không phải socket UDP). Lưu ý rằng ta lại không chỉ định số cổng của socket máy khách khi tạo; thay vào đó ta để hệ điều hành làm việc này. Giờ dòng mã tiếp theo rất khác so với UDPClient:

`clientSocket.connect((serverName,serverPort))`

Nhắc lại rằng trước khi máy khách có thể gửi dữ liệu tới máy chủ (hoặc ngược lại) dùng socket TCP, kết nối TCP trước hết phải được thiết lập giữa máy khách và máy chủ. Dòng trên khởi tạo kết nối TCP giữa máy khách và máy chủ. Tham số của phương thức connect() là địa chỉ phía máy chủ của kết nối. Sau khi dòng mã này được thực thi, bắt tay ba bước được thực hiện và kết nối TCP được thiết lập giữa máy khách và máy chủ.

![Hình 2.29](images/fig_2_29.png)

*Hình 2.29 ♦ Ứng dụng máy khách–máy chủ dùng TCP*

Nhãn trên hình: Đóng connectionSocket; Ghi phản hồi lên connectionSocket; Đọc yêu cầu từ connectionSocket; Tạo socket, cổng=x, cho yêu cầu đến: Máy chủ; serverSocket = socket(); Chờ yêu cầu kết nối đến: connectionSocket = serverSocket.accept() (Chạy trên serverIP); Máy khách; Thiết lập kết nối TCP; Tạo socket, kết nối tới serverIP, cổng=x: clientSocket = socket(); Đọc phản hồi từ clientSocket; Gửi yêu cầu dùng clientSocket; Đóng clientSocket.

`sentence = input(’Input lowercase sentence:’)`

Như với UDPClient, dòng trên lấy một câu từ người dùng. Chuỗi sentence tiếp tục gom ký tự cho đến khi người dùng kết thúc dòng bằng Enter. Dòng mã tiếp theo cũng rất khác UDPClient:

`clientSocket.send(sentence.encode())`

Dòng trên gửi câu qua socket của máy khách và vào kết nối TCP. Lưu ý rằng chương trình không tạo rõ một gói tin và gắn địa chỉ đích vào gói tin, như đã là với socket UDP. Thay vào đó chương trình máy khách chỉ thả các byte trong chuỗi sentence vào kết nối TCP. Máy khách rồi chờ nhận byte từ máy chủ.

`modifiedSentence = clientSocket.recv(2048)`

Khi ký tự từ máy chủ tới, chúng được đưa vào chuỗi modifiedSentence. Ký tự tiếp tục tích lũy trong modifiedSentence cho đến khi dòng kết thúc bằng ký tự xuống dòng. Sau khi in câu viết hoa, ta đóng socket máy khách:

`clientSocket.close()`

Dòng cuối này đóng socket và do đó đóng kết nối TCP giữa máy khách và máy chủ. Nó khiến TCP ở máy khách gửi một thông điệp TCP tới TCP ở máy chủ (xem Mục 3.5).

**TCPServer.py** Giờ hãy xem chương trình máy chủ.

```python
from socket import *
serverPort = 12000
serverSocket = socket(AF_INET,SOCK_STREAM)
serverSocket.bind((’’,serverPort))
serverSocket.listen(1)
print(’The server is ready to receive’)

while True:
    connectionSocket, addr = serverSocket.accept()
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    connectionSocket.send(capitalizedSentence.encode())
    connectionSocket.close()
```

Giờ hãy xem các dòng khác đáng kể so với UDPServer và TCPClient. Như với TCPClient, máy chủ tạo socket TCP bằng:

`serverSocket=socket(AF_INET,SOCK_STREAM)`

Tương tự UDPServer, ta liên kết số cổng máy chủ, serverPort, với socket này:

`serverSocket.bind((’’,serverPort))`

Nhưng với TCP, serverSocket sẽ là socket chào đón của ta. Sau khi thiết lập cánh cửa chào đón này, ta sẽ chờ và lắng nghe một máy khách gõ cửa:

`serverSocket.listen(1)`

Dòng này khiến máy chủ lắng nghe yêu cầu kết nối TCP từ máy khách. Tham số chỉ định số kết nối xếp hàng tối đa (ít nhất 1).

`connectionSocket, addr = serverSocket.accept()`

Khi một máy khách gõ cửa này, chương trình gọi phương thức accept() cho serverSocket, tạo một socket mới trong máy chủ, gọi là connectionSocket, dành riêng cho máy khách cụ thể này. Máy khách và máy chủ rồi hoàn tất bắt tay, tạo kết nối TCP giữa clientSocket của máy khách và connectionSocket của máy chủ. Với kết nối TCP đã thiết lập, máy khách và máy chủ giờ có thể gửi byte cho nhau qua kết nối. Với TCP, mọi byte gửi từ một phía không chỉ được đảm bảo tới phía kia mà còn được đảm bảo tới đúng thứ tự.

`connectionSocket.close()`

Trong chương trình này, sau khi gửi câu đã sửa tới máy khách, ta đóng connection socket. Nhưng vì serverSocket vẫn mở, một máy khách khác giờ có thể gõ cửa và gửi cho máy chủ một câu để sửa.