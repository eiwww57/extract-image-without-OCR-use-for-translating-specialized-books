Như vậy là ta hoàn tất phần bàn về lập trình socket TCP. Bạn được khuyến khích chạy hai chương trình trên hai host riêng biệt, đồng thời chỉnh sửa chúng để đạt các mục tiêu hơi khác một chút. Bạn nên so sánh cặp chương trình UDP với cặp chương trình TCP và xem chúng khác nhau thế nào. Bạn cũng nên làm nhiều bài tập lập trình socket mô tả ở cuối Chương 2, 4 và 9. Cuối cùng, chúng tôi hy vọng một ngày nào đó, sau khi thành thạo các chương trình socket này và các chương trình socket nâng cao hơn, bạn sẽ viết ứng dụng mạng phổ biến của riêng mình, trở nên rất giàu và nổi tiếng, và nhớ tới các tác giả của giáo trình này!

# 2.8 Tóm tắt

Trong chương này, ta đã nghiên cứu khía cạnh khái niệm và khía cạnh triển khai của các ứng dụng mạng. Ta đã tìm hiểu kiến trúc máy khách–máy chủ phổ biến mà nhiều ứng dụng Internet áp dụng và thấy cách dùng kiến trúc ấy trong các giao thức HTTP, SMTP và DNS. Ta đã nghiên cứu khá chi tiết các giao thức tầng ứng dụng quan trọng này cùng các ứng dụng tương ứng (Web, truyền tệp, thư điện tử và DNS). Ta đã học về kiến trúc P2P và đối chiếu với kiến trúc máy khách–máy chủ. Ta cũng đã tìm hiểu về video phát trực tuyến (streaming video) và cách các hệ thống phân phối video hiện đại tận dụng mạng phân phối nội dung (CDN). Ta đã xem cách dùng API socket để xây dựng ứng dụng mạng. Ta đã đi qua việc dùng socket cho dịch vụ vận chuyển đầu cuối–đầu cuối hướng kết nối (TCP) và không kết nối (UDP). Bước đầu tiên trong hành trình đi xuống kiến trúc mạng phân tầng của ta giờ đã hoàn tất!

Ở rất đầu cuốn sách, Mục 1.1, ta đã đưa ra định nghĩa giao thức khá mơ hồ, sơ lược: “định dạng và thứ tự các thông điệp trao đổi giữa hai hay nhiều thực thể giao tiếp, cùng các hành động thực hiện khi truyền và/hoặc nhận một thông điệp hay sự kiện khác.” Nội dung chương này, đặc biệt phần nghiên cứu chi tiết các giao thức HTTP, SMTP và DNS, đã làm phong phú đáng kể định nghĩa ấy. Giao thức là khái niệm then chốt trong mạng; việc nghiên cứu giao thức tầng ứng dụng giờ đã cho ta cơ hội hình thành cảm giác trực quan hơn về bản chất giao thức.

Ở Mục 2.1, ta mô tả các mô hình dịch vụ mà TCP và UDP cung cấp cho ứng dụng gọi chúng. Ta xem xét kỹ hơn các mô hình dịch vụ này khi phát triển các ứng dụng đơn giản chạy trên TCP và UDP ở Mục 2.7. Tuy nhiên, ta mới nói ít về cách TCP và UDP cung cấp các mô hình dịch vụ đó. Ví dụ, ta biết TCP cung cấp dịch vụ dữ liệu tin cậy, nhưng chưa nói nó làm thế bằng cách nào. Ở chương sau, ta sẽ xem xét cẩn thận không chỉ *cái gì*, mà còn *cách* và *vì sao* của các giao thức tầng vận chuyển. Được trang bị kiến thức về cấu trúc ứng dụng Internet và giao thức tầng ứng dụng, ta giờ sẵn sàng đi sâu hơn xuống ngăn xếp giao thức và khảo sát tầng vận chuyển ở Chương 3.

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 2

#### Mục 2.1

**R1.** Liệt kê năm ứng dụng Internet không độc quyền và giao thức tầng ứng dụng mà chúng dùng.

**R2.** Sự khác biệt giữa kiến trúc mạng và kiến trúc ứng dụng là gì?

**R3.** Đối với một phiên giao tiếp giữa cặp tiến trình, tiến trình nào là máy khách và tiến trình nào là máy chủ?

**R4.** Với ứng dụng chia sẻ tệp P2P, bạn có đồng ý với phát biểu “Không có khái niệm phía máy khách và phía máy chủ của một phiên giao tiếp” không? Vì sao hoặc vì sao không?

**R5.** Thông tin nào được tiến trình chạy trên một máy chủ dùng để nhận diện tiến trình chạy trên máy chủ khác?

**R6.** Giả sử bạn muốn thực hiện một giao dịch từ máy khách từ xa tới máy chủ càng nhanh càng tốt. Bạn sẽ dùng UDP hay TCP? Vì sao?

**R7.** Tham chiếu Hình 2.4, ta thấy không ứng dụng nào trong Hình 2.4 đòi hỏi đồng thời không mất dữ liệu và yêu cầu thời gian. Bạn có nghĩ ra được ứng dụng không mất dữ liệu và đồng thời rất nhạy thời gian không?

**R8.** Liệt kê bốn lớp dịch vụ rộng mà giao thức tầng vận chuyển có thể cung cấp. Với mỗi lớp dịch vụ, chỉ ra UDP hay TCP (hoặc cả hai) có cung cấp dịch vụ đó không.

**R9.** Nhắc lại TCP có thể được tăng cường bằng TLS để cung cấp dịch vụ bảo mật tiến trình–tiến trình, gồm mã hóa. TLS hoạt động ở tầng vận chuyển hay tầng ứng dụng? Nếu nhà phát triển ứng dụng muốn TCP được tăng cường bằng TLS, nhà phát triển phải làm gì?

#### Mục 2.2–2.5

**R10.** *Giao thức bắt tay (handshaking protocol)* có nghĩa là gì?

**R11.** Vì sao HTTP, SMTP và IMAP chạy trên TCP thay vì UDP?

**R12.** Xét một trang thương mại điện tử muốn lưu hồ sơ mua hàng của từng khách hàng. Mô tả cách làm bằng cookie.

**R13.** Mô tả bộ nhớ đệm Web có thể giảm độ trễ nhận đối tượng được yêu cầu thế nào. Bộ nhớ đệm Web sẽ giảm độ trễ cho mọi đối tượng người dùng yêu cầu hay chỉ một số đối tượng? Vì sao?

**R14.** Telnet vào một máy chủ Web và gửi thông điệp yêu cầu nhiều dòng. Trong thông điệp yêu cầu, gồm dòng tiêu đề `If-modified-since:` để buộc thông điệp phản hồi mang mã trạng thái 304 Not Modified.

**R15.** Liệt kê vài ứng dụng nhắn tin phổ biến. Chúng có dùng cùng giao thức với SMS không?

**R16.** Giả sử Alice, với tài khoản thư điện tử trên Web (chẳng hạn Hotmail hoặc Gmail), gửi thông điệp cho Bob, người truy cập thư từ máy chủ thư của mình bằng IMAP. Thảo luận thông điệp đi từ máy chủ Alice tới máy chủ Bob thế nào. Hãy liệt kê dãy giao thức tầng ứng dụng dùng để chuyển thông điệp giữa hai máy chủ.

**R17.** In tiêu đề của một thông điệp thư điện tử bạn vừa nhận. Có bao nhiêu dòng tiêu đề `Received:`? Phân tích từng dòng tiêu đề trong thông điệp.

**R18.** Vấn đề chặn đầu hàng (HOL blocking) trong HTTP/1.1 là gì? HTTP/2 cố gắng giải quyết như thế nào?

**R19.** Máy chủ Web và máy chủ thư của một tổ chức có thể có cùng một bí danh cho tên máy chủ (ví dụ foo.com) không? Kiểu của bản ghi RR chứa tên máy chủ thư sẽ là gì?

**R20.** Xem lại thư đã nhận và kiểm tra tiêu đề thông điệp gửi từ người dùng có địa chỉ thư `.edu`. Có thể xác định từ tiêu đề địa chỉ IP của máy chủ nơi thông điệp được gửi đi không? Làm tương tự với thông điệp gửi từ tài khoản Gmail.

#### Mục 2.5

**R21.** Trong BitTorrent, giả sử Alice cung cấp các đoạn (chunk) cho Bob suốt khoảng 30 giây. Bob có nhất thiết trả ơn và cung cấp các đoạn cho Alice trong cùng khoảng thời gian đó không? Vì sao hoặc vì sao không?

**R22.** Xét một peer mới Alice tham gia BitTorrent mà không sở hữu đoạn nào. Không có đoạn nào, cô không thể trở thành một trong bốn peer tải lên hàng đầu đối với peer khác, vì không có gì để tải lên. Vậy Alice sẽ nhận đoạn đầu tiên bằng cách nào?

**R23.** *Mạng lớp phủ (overlay network)* là gì? Nó có gồm bộ định tuyến không? Các cạnh trong mạng lớp phủ là gì?

#### Mục 2.6

**R24.** CDN thường theo một trong hai triết lý đặt máy chủ. Nêu tên và mô tả ngắn từng triết lý.

**R25.** Ngoài các yếu tố liên quan mạng như độ trễ, mất gói và hiệu năng băng thông, còn những yếu tố quan trọng nào khi thiết kế chiến lược chọn máy chủ CDN?

#### Mục 2.7

**R26.** Ở Mục 2.7, máy chủ UDP mô tả chỉ cần một socket, trong khi máy chủ TCP cần hai socket. Vì sao? Nếu máy chủ TCP hỗ trợ \(n\) kết nối đồng thời, mỗi kết nối từ một máy chủ máy khách khác nhau, máy chủ TCP cần bao nhiêu socket?

**R27.** Với ứng dụng máy khách–máy chủ trên TCP mô tả ở Mục 2.7, vì sao chương trình máy chủ phải chạy trước chương trình máy khách? Với ứng dụng máy khách–máy chủ trên UDP, vì sao chương trình máy khách có thể chạy trước chương trình máy chủ?

### Bài tập

**P1.** Đúng hay sai?

a. Người dùng yêu cầu trang Web gồm một đoạn văn và ba ảnh. Với trang này, máy khách sẽ gửi một thông điệp yêu cầu và nhận bốn thông điệp phản hồi.

b. Hai trang Web khác nhau (ví dụ `www.mit.edu/research.html` và `www.mit.edu/students.html`) có thể được gửi qua cùng một kết nối bền vững (persistent connection).

c. Với kết nối không bền vững giữa trình duyệt và máy chủ gốc, có thể một phân đoạn TCP mang hai thông điệp yêu cầu HTTP khác nhau.

d. Tiêu đề `Date:` trong thông điệp phản hồi HTTP cho biết khi nào đối tượng trong phản hồi được sửa đổi lần cuối.

e. Thông điệp phản hồi HTTP không bao giờ có thân thông điệp rỗng.

**P2.** SMS, iMessage, WeChat và WhatsApp đều là hệ thống nhắn tin thời gian thực trên điện thoại thông minh. Sau khi tra cứu trên Internet, với mỗi hệ thống hãy viết một đoạn về giao thức chúng dùng. Sau đó viết một đoạn giải thích chúng khác nhau thế nào.

**P3.** Xét máy khách HTTP muốn lấy tài liệu Web tại một URL cho trước. Ban đầu chưa biết địa chỉ IP của máy chủ HTTP. Ngoài HTTP, cần những giao thức tầng vận chuyển và tầng ứng dụng nào trong tình huống này?

**P4.** Xét chuỗi ký tự ASCII sau được Wireshark bắt khi trình duyệt gửi thông điệp HTTP GET (tức đây là nội dung thực của thông điệp HTTP GET). Các ký tự `<cr><lf>` là carriage return và line feed (tức chuỗi in nghiêng `<cr>` trong văn bản dưới đây biểu thị một ký tự carriage return duy nhất có trong tiêu đề HTTP tại điểm đó). Trả lời các câu sau, chỉ rõ trong thông điệp HTTP GET dưới đây bạn tìm thấy câu trả lời ở đâu.

```
GET /cs453/index.html HTTP/1.1<cr><lf>Host: gaia.cs.umass.edu<cr><lf>User-Agent: Mozilla/5.0 (Windows;U; Windows NT 5.1; en-US; rv:1.7.2) Gecko/20040804 Netscape/7.2 (ax)<cr><lf>Accept:ext/xml, application/xml, application/xhtml+xml, text/html;q=0.9, text/plain;q=0.8,image/png,*/*;q=0.5<cr><lf>Accept-Language: en-us,en;q=0.5<cr><lf>Accept-Encoding: zip,deflate<cr><lf>Accept-Charset: ISO-8859-1,utf-8;q=0.7,*;q=0.7<cr><lf>Keep-Alive: 300<cr><lf>Connection:keep-alive<cr><lf><cr><lf>
```

a. URL của tài liệu mà trình duyệt yêu cầu là gì?

b. Trình duyệt đang chạy phiên bản HTTP nào?

c. Trình duyệt yêu cầu kết nối không bền vững hay bền vững?

d. Địa chỉ IP của máy chủ mà trình duyệt chạy là gì?

e. Loại trình duyệt nào khởi tạo thông điệp này? Vì sao cần loại trình duyệt trong thông điệp yêu cầu HTTP?

**P5.** Văn bản dưới đây là phản hồi máy chủ gửi đối với thông điệp HTTP GET ở câu trên. Trả lời các câu sau, chỉ rõ trong thông điệp dưới đây bạn tìm thấy câu trả lời ở đâu.

```
HTTP/1.1 200 OK<cr><lf>Date: Tue, 07 Mar 2008 12:39:45GMT<cr><lf>Server: Apache/2.0.52 (Fedora)<cr><lf>Last-Modified: Sat, 10 Dec2005 18:27:46 GMT<cr><lf>ETag: "526c3-f22-a88a4c80"<cr><lf>Accept-Ranges: bytes<cr><lf>Content-Length: 3874<cr><lf>Keep-Alive: timeout=max=100<cr><lf>Connection: Keep-Alive<cr><lf>Content-Type: text/html; charset=ISO-8859-1<cr><lf><cr><lf><!doctype html public "-//w3c//dtd html 4.0transitional//en"><lf><html><lf><head><lf><meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1"><lf><meta name="GENERATOR" content="Mozilla/4.79 [en] (Windows NT 5.0; U) Netscape]"><lf><title>CMPSCI 453 / 591 / NTU-ST550A Spring 2005 homepage</title><lf></head><lf><much more document text following here (not shown)>
```

a. Máy chủ có tìm được tài liệu thành công hay không? Phản hồi tài liệu được cung cấp lúc nào?

b. Tài liệu được sửa đổi lần cuối khi nào?

c. Có bao nhiêu byte trong tài liệu được trả về?

d. Năm byte đầu của tài liệu được trả về là gì? Máy chủ có đồng ý kết nối bền vững không?

**P6.** Lấy đặc tả HTTP/1.1 (RFC 2616). Trả lời các câu sau:

a. Giải thích cơ chế báo hiệu giữa máy khách và máy chủ để cho biết kết nối bền vững đang được đóng. Máy khách, máy chủ, hay cả hai có thể báo hiệu đóng kết nối?

b. HTTP cung cấp những dịch vụ mã hóa nào?

c. Máy khách có thể mở ba hay nhiều kết nối đồng thời với một máy chủ cho trước không?

d. Máy chủ hoặc máy khách có thể đóng kết nối vận chuyển giữa họ nếu một bên phát hiện kết nối nhàn rỗi một thời gian. Có thể một bên bắt đầu đóng kết nối trong khi bên kia đang truyền dữ liệu qua kết nối này không? Giải thích.

**P7.** Giả sử trong trình duyệt Web bạn bấm liên kết để lấy trang Web. Địa chỉ IP cho URL tương ứng không được lưu trong máy chủ cục bộ, nên cần tra cứu DNS để có địa chỉ IP. Giả sử truy cập \(n\) máy chủ DNS trước khi máy chủ của bạn nhận địa chỉ IP từ DNS; các lần truy cập liên tiếp gây RTT lần lượt là \(\mathrm{RTT}_1, \ldots, \mathrm{RTT}_n\). Giả sử thêm trang Web gắn với liên kết có đúng một đối tượng, gồm lượng nhỏ văn bản HTML. Gọi \(\mathrm{RTT}_0\) là RTT giữa máy chủ cục bộ và máy chủ chứa đối tượng. Giả sử thời gian truyền đối tượng bằng không, bao nhiêu thời gian trôi qua từ khi máy khách bấm liên kết đến khi nhận đối tượng?

**P8.** Tham chiếu Bài P7, giả sử tệp HTML tham chiếu tám đối tượng rất nhỏ trên cùng máy chủ. Bỏ qua thời gian truyền, bao nhiêu thời gian trôi qua với:

a. HTTP không bền vững, không có kết nối TCP song song?

b. HTTP không bền vững với trình duyệt cấu hình 6 kết nối song song?

c. HTTP bền vững?

**P9.** Xét Hình 2.12, có mạng tổ chức nối Internet. Giả sử kích thước đối tượng trung bình là 1.000.000 bit và tốc độ yêu cầu trung bình từ trình duyệt của tổ chức tới máy chủ gốc là 16 yêu cầu/giây. Giả sử thời gian từ khi bộ định tuyến phía Internet của liên kết truy cập chuyển tiếp yêu cầu HTTP đến khi nhận phản hồi trung bình là ba giây (xem Mục 2.2.5). Mô hình hóa tổng thời gian phản hồi trung bình bằng tổng độ trễ truy cập trung bình (độ trễ từ bộ định tuyến Internet tới bộ định tuyến tổ chức) và độ trễ Internet trung bình. Với độ trễ truy cập trung bình, dùng \(\Delta/(1 - b\Delta)\), trong đó \(\Delta\) là thời gian trung bình cần để gửi một đối tượng qua liên kết truy cập và \(b\) là tốc độ đến của đối tượng tới liên kết truy cập.

a. Tìm tổng thời gian phản hồi trung bình.

b. Giờ giả sử cài bộ nhớ đệm trong LAN tổ chức. Giả sử tỷ lệ miss là 0,4. Tìm tổng thời gian phản hồi.

**P10.** Xét liên kết ngắn 10 mét, trên đó bên gửi có thể truyền ở 150 bit/giây theo cả hai hướng. Giả sử gói tin chứa dữ liệu dài 100.000 bit, và gói tin chỉ chứa điều khiển (ví dụ ACK hoặc bắt tay) dài 200 bit. Giả sử \(N\) kết nối song song mỗi kết nối được \(1/N\) băng thông liên kết. Xét giao thức HTTP, giả sử mỗi đối tượng tải xuống dài 100 Kbit, và đối tượng tải xuống ban đầu chứa 10 đối tượng được tham chiếu từ cùng bên gửi. Tải song song qua các phiên HTTP không bền vững song song có hợp lý trong trường hợp này không? Xét HTTP bền vững. Bạn có kỳ vọng lợi ích đáng kể so với trường hợp không bền vững không? Biện minh và giải thích câu trả lời.

**P11.** Xét kịch bản ở bài trước. Giờ giả sử liên kết được Bob chia sẻ với bốn người dùng khác. Bob dùng các phiên HTTP không bền vững song song, và bốn người dùng kia dùng HTTP không bền vững không tải song song.

a. Các kết nối song song của Bob có giúp anh ấy lấy trang Web nhanh hơn không? Vì sao hoặc vì sao không?

b. Nếu cả năm người dùng mở năm phiên HTTP không bền vững song song, các kết nối song song của Bob còn có lợi không? Vì sao hoặc vì sao không?

**P12.** Viết chương trình TCP đơn giản cho máy chủ nhận các dòng nhập từ máy khách và in các dòng đó ra stdout của máy chủ. (Bạn có thể làm bằng cách sửa chương trình `TCPServer.py` trong sách.) Biên dịch và chạy chương trình. Trên máy khác có trình duyệt Web, đặt máy chủ proxy trong trình duyệt là máy chủ chạy chương trình của bạn; cấu hình số cổng phù hợp. Trình duyệt giờ sẽ gửi thông điệp GET tới máy chủ của bạn, và máy chủ sẽ hiển thị thông điệp trên stdout. Dùng nền tảng này để xác định trình duyệt có tạo thông điệp GET có điều kiện cho đối tượng được lưu cục bộ hay không.

**P13.** Xét gửi qua HTTP/2 một trang Web gồm một clip video và năm ảnh. Giả sử clip video được vận chuyển dưới dạng 2000 khung hình, và mỗi ảnh có ba khung hình.

a. Nếu mọi khung video được gửi trước, không xen kẽ, cần bao nhiêu “thời điểm khung” (frame time) cho đến khi cả năm ảnh được gửi xong?

b. Nếu các khung được xen kẽ, cần bao nhiêu thời điểm khung cho đến khi cả năm ảnh được gửi xong?

**P14.** Xét trang Web ở Bài 13. Giờ dùng ưu tiên HTTP/2. Giả sử mọi ảnh được ưu tiên hơn clip video, và ảnh thứ nhất được ưu tiên hơn ảnh thứ hai, ảnh thứ hai hơn ảnh thứ ba, v.v. Cần bao nhiêu thời điểm khung cho đến khi ảnh thứ hai được gửi?

**P15.** Sự khác biệt giữa `MAIL FROM:` trong SMTP và `From:` trong chính thông điệp thư là gì?

**P16.** SMTP đánh dấu cuối thân thông điệp thế nào? Còn HTTP? HTTP có thể dùng cùng phương pháp SMTP để đánh dấu cuối thân thông điệp không? Giải thích.

**P17.** Đọc RFC 5321 về SMTP. MTA viết tắt của gì? Xét thư rác sau (đã sửa từ thư rác thật). Giả sử chỉ người gửi thư rác này là độc hại và mọi máy chủ khác trung thực, xác định máy chủ độc hại đã tạo thư rác này.

```
From - Fri Nov 07 13:41:30 2008
Return-Path: <tennis5@pp33head.com>
Received: from barmail.cs.umass.edu (barmail.cs.umass.edu [128.119.240.3])
  by cs.umass.edu (8.13.1/8.12.6) for <hg@cs.umass.edu>;
  Fri, 7 Nov 2008 13:27:10 -0500
Received: from asusus-4b96 (localhost [127.0.0.1])
  by barmail.cs.umass.edu (Spam Firewall) for <hg@cs.umass.edu>;
  Fri, 7 Nov 2008 13:27:07 -0500 (EST)
Received: from asusus-4b96 ([58.88.21.177])
  by barmail.cs.umass.edu for <hg@cs.umass.edu>;
  Fri, 07 Nov 2008 13:27:07 -0500 (EST)
Received: from [58.88.21.177] by inbnd55.exchangeddd.com;
  Sat, 8 Nov 2008 01:27:07 +0700
From: "Jonny" <tennis5@pp33head.com>
To: <hg@cs.umass.edu>
Subject: How to secure your savings
```

**P18.**

a. Cơ sở dữ liệu whois là gì?

b. Dùng các cơ sở dữ liệu whois trên Internet để lấy tên hai máy chủ DNS. Chỉ rõ bạn đã dùng cơ sở dữ liệu whois nào.

c. Dùng nslookup trên máy chủ cục bộ để gửi truy vấn DNS tới ba máy chủ DNS: máy chủ DNS cục bộ và hai máy chủ DNS tìm được ở phần (b). Thử truy vấn bản ghi loại A, NS và MX. Tóm tắt phát hiện.

d. Dùng nslookup tìm máy chủ Web có nhiều địa chỉ IP. Máy chủ Web của tổ chức bạn (trường hoặc công ty) có nhiều địa chỉ IP không?

e. Dùng cơ sở dữ liệu whois ARIN để xác định dải địa chỉ IP mà trường đại học bạn dùng.

f. Mô tả kẻ tấn công có thể dùng cơ sở dữ liệu whois và công cụ nslookup để trinh sát một tổ chức trước khi phát động tấn công như thế nào.

g. Thảo luận vì sao cơ sở dữ liệu whois nên công khai.

**P19.** Trong bài này, ta dùng công cụ hữu ích dig có trên máy chủ Unix và Linux để khám phá phân cấp máy chủ DNS. Nhắc lại trong Hình 2.19, máy chủ DNS trong phân cấp DNS ủy quyền truy vấn DNS cho máy chủ DNS thấp hơn trong phân cấp bằng cách gửi lại cho máy khách DNS tên máy chủ DNS cấp thấp hơn đó. Trước hết đọc trang man của dig, rồi trả lời các câu sau.

a. Bắt đầu từ máy chủ DNS gốc (một trong các máy chủ gốc [a-m].root-servers.net), khởi tạo dãy truy vấn địa chỉ IP cho máy chủ Web khoa/phòng ban bạn bằng dig. Cho danh sách tên máy chủ DNS trong chuỗi ủy quyền khi trả lời truy vấn của bạn.

b. Lặp lại phần (a) cho vài trang Web phổ biến, chẳng hạn google.com, yahoo.com hoặc amazon.com.

**P20.** Giả sử bạn có thể truy cập bộ nhớ đệm trong các máy chủ DNS cục bộ của khoa/phòng ban. Bạn có thể đề xuất cách ước lượng thô máy chủ Web (ngoài khoa/phòng ban) được người dùng trong khoa/phòng ban truy cập nhiều nhất không? Giải thích.

**P21.** Giả sử khoa/phòng ban có máy chủ DNS cục bộ cho mọi máy tính trong khoa/phòng ban. Bạn là người dùng thường (không phải quản trị mạng/hệ thống). Bạn có xác định được một trang Web bên ngoài có khả năng vừa được truy cập từ máy tính trong khoa/phòng ban vài giây trước không? Giải thích.

**P22.** Xét phân phối một tệp \(F = 20\) Gbit tới \(N\) peer. Máy chủ có tốc độ tải lên \(u_s = 30\) Mbps, và mỗi peer có tốc độ tải xuống \(d_i = 2\) Mbps và tốc độ tải lên \(u\). Với \(N = 10\), 100 và 1.000 và \(u = 300\) Kbps, 700 Kbps và 2 Mbps, lập biểu đồ cho thời gian phân phối tối thiểu với mỗi tổ hợp \(N\) và \(u\) cho cả phân phối máy khách–máy chủ và phân phối P2P.

**P23.** Xét phân phối một tệp \(F\) bit tới \(N\) peer theo kiến trúc máy khách–máy chủ. Giả sử mô hình dòng chảy (fluid model) trong đó máy chủ có thể truyền đồng thời tới nhiều peer, truyền tới mỗi peer ở tốc độ khác nhau, miễn tổng tốc độ không vượt quá \(u_s\).

a. Giả sử \(u_s/N \leq d_{\min}\). Chỉ định sơ đồ phân phối có thời gian phân phối \(NF/u_s\).

b. Giả sử \(u_s/N \geq d_{\min}\). Chỉ định sơ đồ phân phối có thời gian phân phối \(F/d_{\min}\).

c. Kết luận thời gian phân phối tối thiểu nói chung là \(\max\{NF/u_s,\, F/d_{\min}\}\).

**P24.** Xét phân phối một tệp \(F\) bit tới \(N\) peer theo kiến trúc P2P. Giả sử mô hình dòng chảy. Để đơn giản giả sử \(d_{\min}\) rất lớn, nên băng thông tải xuống của peer không bao giờ là nút thắt.

a. Giả sử \(u_s \leq (u_s + u_1 + \ldots + u_N)/N\). Chỉ định sơ đồ phân phối có thời gian phân phối \(F/u_s\).

b. Giả sử \(u_s \geq (u_s + u_1 + \ldots + u_N)/N\). Chỉ định sơ đồ phân phối có thời gian phân phối \(NF/(u_s + u_1 + \ldots + u_N)\).

c. Kết luận thời gian phân phối tối thiểu nói chung là \(\max\{F/u_s,\, NF/(u_s + u_1 + \ldots + u_N)\}\).

**P25.** Xét mạng lớp phủ có \(N\) peer đang hoạt động, với mỗi cặp peer có một kết nối TCP đang hoạt động. Giả sử thêm các kết nối TCP đi qua tổng cộng \(M\) bộ định tuyến. Có bao nhiêu nút và cạnh trong mạng lớp phủ tương ứng?

**P26.** Giả sử Bob tham gia một torrent BitTorrent nhưng không muốn tải lên dữ liệu cho peer khác (gọi là *ăn nhờ / free-riding*).

a. Bob khẳng định anh ấy vẫn có thể nhận bản sao đầy đủ tệp mà swarm chia sẻ. Khẳng định của Bob có thể xảy ra không? Vì sao hoặc vì sao không?

b. Bob còn khẳng định có thể làm “ăn nhờ” hiệu quả hơn bằng cách dùng nhiều máy tính (có địa chỉ IP khác nhau) trong phòng máy tính khoa. Anh ấy làm thế như thế nào?

**P27.** Xét hệ thống DASH có \(N\) phiên bản video (ở \(N\) tốc độ và chất lượng khác nhau) và \(N\) phiên bản âm thanh (ở \(N\) tốc độ và chất lượng khác nhau). Giả sử ta muốn cho phép trình phát chọn bất kỳ lúc nào bất kỳ phiên bản video và phiên bản âm thanh nào trong số \(N\).

a. Nếu ta tạo tệp sao cho âm thanh trộn với video, máy chủ chỉ gửi một luồng media tại một thời điểm, máy chủ cần lưu bao nhiêu tệp (mỗi tệp một URL khác)?

b. Nếu máy chủ gửi riêng luồng âm thanh và video và để máy khách đồng bộ các luồng, máy chủ cần lưu bao nhiêu tệp?

**P28.** Cài và biên dịch các chương trình Python `TCPClient` và `UDPClient` trên một máy chủ, và `TCPServer` và `UDPServer` trên máy chủ khác.

a. Giả sử bạn chạy `TCPClient` trước khi chạy `TCPServer`. Điều gì xảy ra? Vì sao?

b. Giả sử bạn chạy `UDPClient` trước khi chạy `UDPServer`. Điều gì xảy ra? Vì sao?

c. Điều gì xảy ra nếu bạn dùng số cổng khác nhau cho phía máy khách và máy chủ?

**P29.** Giả sử trong `UDPClient.py`, sau khi tạo socket, ta thêm dòng:

```python
clientSocket.bind(('', 5432))
```

Có cần sửa `UDPServer.py` không? Số cổng của các socket trong `UDPClient` và `UDPServer` là gì? Trước khi thay đổi này chúng là gì?

**P30.** Bạn có thể cấu hình trình duyệt mở nhiều kết nối đồng thời tới một trang Web không? Ưu và nhược điểm của việc có số lượng lớn kết nối TCP đồng thời là gì?

**P31.** Ta đã thấy socket TCP trên Internet coi dữ liệu gửi đi như luồng byte nhưng socket UDP nhận biết ranh giới thông điệp. Một ưu điểm và một nhược điểm của API theo byte so với API tường minh nhận biết và bảo toàn ranh giới thông điệp do ứng dụng định nghĩa là gì?

**P32.** Máy chủ Web Apache là gì? Chi phí bao nhiêu? Hiện có những chức năng gì? Bạn có thể xem Wikipedia để trả lời.

## Bài tập lập trình socket

Trang Web đồng hành gồm sáu bài tập lập trình socket. Bốn bài đầu được tóm tắt dưới đây. Bài thứ năm dùng giao thức ICMP và được tóm tắt ở cuối Chương 5. Rất khuyến khích sinh viên hoàn thành một số hoặc toàn bộ các bài này. Sinh viên có thể tìm chi tiết đầy đủ các bài tập cùng các đoạn mã Python quan trọng tại trang Web www.pearsonhighered.com/cs-resources.

**Bài tập 1: Máy chủ Web.** Trong bài này, bạn sẽ phát triển máy chủ Web đơn giản bằng Python chỉ xử lý một yêu cầu. Cụ thể, máy chủ Web của bạn sẽ (i) tạo socket kết nối khi được máy khách (trình duyệt) liên hệ; (ii) nhận yêu cầu HTTP qua kết nối này; (iii) phân tích yêu cầu để xác định tệp cụ thể được yêu cầu; (iv) lấy tệp yêu cầu từ hệ thống tệp của máy chủ; (v) tạo thông điệp phản hồi HTTP gồm tệp yêu cầu theo sau các dòng tiêu đề; và (vi) gửi phản hồi qua kết nối TCP tới trình duyệt yêu cầu. Nếu trình duyệt yêu cầu tệp không có trên máy chủ, máy chủ nên trả thông báo lỗi “404 Not Found”. Trên Trang Web đồng hành, chúng tôi cung cấp mã khung cho máy chủ. Việc của bạn là hoàn thiện mã, chạy máy chủ, rồi thử bằng cách gửi yêu cầu từ trình duyệt chạy trên các máy chủ khác. Nếu chạy máy chủ trên máy chủ đã có máy chủ Web chạy sẵn, bạn nên dùng cổng khác cổng 80 cho máy chủ Web của mình.

**Bài tập 2: UDP Pinger.** Trong bài lập trình này, bạn sẽ viết chương trình ping máy khách bằng Python. Máy khách gửi thông điệp ping đơn giản tới máy chủ, nhận thông điệp pong tương ứng từ máy chủ, và xác định độ trễ giữa lúc máy khách gửi ping và nhận pong. Độ trễ này gọi là thời gian vòng (Round Trip Time, RTT). Chức năng máy khách và máy chủ cung cấp tương tự chương trình ping chuẩn trên hệ điều hành hiện đại. Tuy nhiên, chương trình ping chuẩn dùng Giao thức thông điệp điều khiển Internet (ICMP) (sẽ học ở Chương 5). Ở đây ta tạo chương trình ping dựa trên UDP không chuẩn (nhưng đơn giản!). Chương trình ping gửi 10 thông điệp ping tới máy chủ đích qua UDP. Với mỗi thông điệp, máy khách xác định và in RTT khi nhận thông điệp pong tương ứng. Vì UDP là giao thức không tin cậy, gói tin máy khách hoặc máy chủ gửi có thể bị mất. Vì vậy máy khách không thể chờ vô hạn phản hồi ping. Bạn nên cho máy khách chờ tối đa một giây phản hồi từ máy chủ; nếu không nhận phản hồi, máy khách giả sử gói tin bị mất và in thông báo tương ứng. Trong bài này, bạn được cung cấp mã đầy đủ cho máy chủ (có trên Trang Web đồng hành). Việc của bạn là viết mã máy khách, rất giống mã máy chủ. Khuyến nghị trước hết nghiên cứu kỹ mã máy chủ. Sau đó viết mã máy khách, sao chép thoải mái từ mã máy chủ.

**Bài tập 3: Máy khách thư.** Mục tiêu bài lập trình này là tạo máy khách thư đơn giản gửi thư điện tử tới bất kỳ người nhận nào. Máy khách cần thiết lập kết nối TCP với máy chủ thư (ví dụ máy chủ thư Google), đối thoại với máy chủ thư bằng giao thức SMTP, gửi thông điệp thư tới người nhận (ví dụ bạn bè) qua máy chủ thư, và cuối cùng đóng kết nối TCP với máy chủ thư. Với bài này, Trang Web đồng hành cung cấp mã khung cho máy khách. Việc của bạn là hoàn thiện mã và thử máy khách bằng cách gửi thư tới các tài khoản khác nhau. Bạn cũng có thể thử gửi qua các máy chủ khác (ví dụ qua máy chủ thư Google và máy chủ thư trường đại học).

**Bài tập 4: Proxy Web.** Trong bài này, bạn sẽ phát triển proxy Web. Khi proxy nhận yêu cầu HTTP cho một đối tượng từ trình duyệt, nó tạo yêu cầu HTTP mới cho cùng đối tượng và gửi tới máy chủ gốc. Khi proxy nhận phản hồi HTTP tương ứng kèm đối tượng từ máy chủ gốc, nó tạo phản hồi HTTP mới, gồm đối tượng, và gửi tới máy khách. Với bài này, Trang Web đồng hành cung cấp mã khung cho máy chủ proxy. Việc của bạn là hoàn thiện mã, rồi thử bằng cách cho các trình duyệt khác nhau yêu cầu đối tượng Web qua proxy của bạn.

## Bài lab Wireshark: HTTP

Sau khi làm quen với bộ đánh hơi gói tin Wireshark ở Lab 1, ta sẵn sàng dùng Wireshark để khảo sát giao thức đang vận hành. Trong lab này, ta khám phá vài khía cạnh giao thức HTTP: tương tác GET/phản hồi cơ bản, định dạng thông điệp HTTP, lấy tệp HTML lớn, lấy tệp HTML có URL nhúng, kết nối bền vững và không bền vững, cùng xác thực và bảo mật HTTP. Như mọi lab Wireshark, mô tả đầy đủ lab có tại trang Web của sách, www.pearsonhighered.com/cs-resources.

## Bài lab Wireshark: DNS

Trong lab này, ta xem kỹ hơn phía máy khách của DNS, giao thức dịch tên máy chủ Internet sang địa chỉ IP. Nhắc lại từ Mục 2.5, vai trò máy khách trong DNS tương đối đơn giản — máy khách gửi truy vấn tới máy chủ DNS cục bộ và nhận phản hồi. Nhiều việc có thể diễn ra phía sau, vô hình với máy khách DNS, khi các máy chủ DNS phân cấp giao tiếp với nhau để giải truy vấn DNS của máy khách theo cách đệ quy hoặc lặp. Tuy nhiên, từ quan điểm máy khách DNS, giao thức khá đơn giản — truy vấn được soạn gửi máy chủ DNS cục bộ và phản hồi nhận từ máy chủ đó. Ta quan sát DNS hoạt động trong lab này. Như mọi lab Wireshark, mô tả đầy đủ lab có tại trang Web của sách, www.pearsonhighered.com/cs-resources.

## Phỏng vấn Tim Berners-Lee

Sir Tim Berners-Lee được biết đến là người phát minh World Wide Web. Năm 1989, khi làm fellow tại CERN, ông đề xuất hệ thống quản lý thông tin phân tán trên nền Internet, gồm phiên bản gốc của giao thức HTTP. Cùng năm ông triển khai thành công thiết kế trên máy khách và máy chủ. Ông nhận Giải Turing 2016 vì “đã phát minh World Wide Web, trình duyệt Web đầu tiên, và các giao thức cùng thuật toán căn bản cho phép Web mở rộng quy mô.” Ông là Đồng sáng lập Quỹ World Wide Web Foundation, hiện là Professorial Fellow Khoa học Máy tính tại Đại học Oxford và giáo sư tại CSAIL, MIT. *(Ảnh: Courtesy of Tim Berners-Lee)*

**Ban đầu bạn học vật lý. Mạng máy tính giống vật lý ở điểm nào?**

Khi học vật lý, bạn tưởng tượng quy tắc hành vi ở quy mô rất nhỏ có thể tạo ra thế giới quy mô lớn ta quan sát. Khi thiết kế hệ thống toàn cầu như Web, bạn cố đặt ra quy tắc hành vi của trang Web, liên kết và các thứ sao cho ở quy mô lớn tạo thế giới như ta mong muốn. Một bên là phân tích, bên kia là tổng hợp, nhưng chúng rất giống nhau.

**Điều gì khiến bạn chuyên sâu về mạng máy tính?**

Sau bằng vật lý, các công ty nghiên cứu viễn thông có vẻ là nơi thú vị nhất. Vi xử lý vừa ra đời, và viễn thông chuyển rất nhanh từ logic cứng dây sang hệ thống dựa trên vi xử lý. Rất kích thích.

**Phần thách thức nhất trong công việc của bạn là gì?**

Khi hai nhóm bất đồng mạnh về điều gì đó nhưng cuối cùng vẫn muốn đạt mục tiêu chung, tìm chính xác ý mỗi bên và chỗ hiểu lầm có thể rất đòi hỏi. Chủ tịch bất kỳ nhóm làm việc nào cũng biết điều đó. Tuy nhiên đó là những gì cần để tiến tới đồng thuận ở quy mô lớn.

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Cha mẹ tôi, tham gia những ngày đầu của máy tính, đã cho tôi niềm say mê với toàn bộ chủ đề. Mike Sendall và Peggie Rimmer, những người tôi từng làm việc tại CERN, là trong số những người dạy và khuyến khích tôi. Sau này tôi học cách ngưỡng mộ những người như Vanevar Bush, Doug Engelbart và Ted Nelson, những người từng có giấc mơ tương tự thời của họ nhưng không có lợi thế PC và Internet sẵn có để hiện thực hóa.