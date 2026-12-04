gồm các máy chủ lưu trữ và truyền video, các máy chủ khác quản lý thanh toán và các chức năng máy khách khác, máy khách (ví dụ ứng dụng Netflix trên điện thoại thông minh, máy tính bảng hoặc máy tính của bạn), và giao thức DASH ở tầng ứng dụng định nghĩa định dạng và thứ tự các thông điệp trao đổi giữa máy chủ Netflix và máy khách. Vậy, DASH chỉ là một mảnh (dù vậy, một mảnh quan trọng) của ứng dụng Netflix.

### 2.1.6 Các ứng dụng mạng được đề cập trong cuốn sách này

Mỗi ngày có các ứng dụng mới được phát triển. Thay vì trình bày một số lượng lớn ứng dụng Internet theo kiểu bách khoa toàn thư, chúng ta chọn tập trung vào một số ít ứng dụng vừa phổ biến vừa quan trọng. Trong chương này, ta bàn năm ứng dụng quan trọng: Web, thư điện tử, dịch vụ danh bạ, phát video trực tuyến và các ứng dụng P2P. Ta trước hết bàn Web, không chỉ vì đây là ứng dụng cực kỳ phổ biến, mà còn vì giao thức tầng ứng dụng của Web, HTTP, trực tiếp và dễ hiểu. Sau đó ta bàn thư điện tử, ứng dụng “sát thủ” đầu tiên của Internet. Thư điện tử phức tạp hơn Web ở chỗ nó dùng không chỉ một mà nhiều giao thức tầng ứng dụng. Sau thư điện tử, ta xét DNS, cung cấp dịch vụ danh bạ cho Internet. Hầu hết người dùng không tương tác trực tiếp với DNS; thay vào đó họ gọi DNS gián tiếp qua các ứng dụng khác (gồm Web, truyền tệp và thư điện tử). DNS minh họa hay cách một mảnh chức năng lõi của mạng (ánh xạ tên mạng sang địa chỉ mạng) có thể được triển khai ở tầng ứng dụng trên Internet. Ta tiếp theo bàn các ứng dụng chia sẻ tệp P2P, và hoàn tất nghiên cứu ứng dụng bằng việc bàn phát video theo yêu cầu, gồm phân phối video lưu trữ qua mạng phân phối nội dung (content distribution network — CDN).

# 2.2 Web và HTTP

Cho đến đầu những năm 1990, Internet chủ yếu được dùng bởi nhà nghiên cứu, giảng viên và sinh viên đại học để đăng nhập vào host từ xa, truyền tệp từ host cục bộ sang host từ xa và ngược lại, nhận và gửi tin tức, và nhận và gửi thư điện tử. Dù các ứng dụng này (và vẫn) cực kỳ hữu ích, Internet về cơ bản không được biết đến bên ngoài cộng đồng học thuật và nghiên cứu. Rồi, vào đầu những năm 1990, một ứng dụng mới lớn xuất hiện — World Wide Web [Berners-Lee 1994]. Web là ứng dụng Internet đầu tiên thu hút sự chú ý của công chúng rộng rãi. Nó thay đổi đáng kể cách mọi người tương tác trong và ngoài môi trường làm việc. Nó nâng Internet từ chỉ là một trong nhiều mạng dữ liệu thành về cơ bản mạng dữ liệu duy nhất. Có lẽ điều hấp dẫn người dùng nhất là Web hoạt động theo yêu cầu. Người dùng nhận được điều họ muốn, khi họ muốn. Điều này khác với phát sóng truyền thống

radio và truyền hình, buộc người dùng bật đúng lúc nhà cung cấp nội dung phát nội dung. Ngoài việc sẵn có theo yêu cầu, Web có nhiều đặc tính tuyệt vời khác mà mọi người yêu thích. Cực kỳ dễ để bất kỳ cá nhân nào đưa thông tin lên Web — ai cũng có thể trở thành nhà xuất bản với chi phí cực thấp. Siêu liên kết (hyperlink) và công cụ tìm kiếm giúp ta điều hướng qua đại dương thông tin. Ảnh và video kích thích giác quan. Biểu mẫu, JavaScript, video và nhiều cơ chế khác cho phép ta tương tác với trang và site. Web và các giao thức của nó còn là nền tảng cho YouTube, thư điện tử dựa trên Web (như Gmail) và hầu hết ứng dụng Internet di động, gồm Instagram và Google Maps.

## 2.2.1 Tổng quan về HTTP

Giao thức truyền siêu văn bản (HyperText Transfer Protocol — HTTP), giao thức tầng ứng dụng của Web, nằm ở trung tâm Web. Nó được định nghĩa trong [RFC 1945], [RFC 7230] và [RFC 7540]. HTTP được triển khai trong hai chương trình: chương trình máy khách và chương trình máy chủ. Chương trình máy khách và máy chủ, chạy trên các hệ thống đầu cuối khác nhau, trao đổi với nhau bằng các thông điệp HTTP. HTTP định nghĩa cấu trúc của các thông điệp này và cách máy khách và máy chủ trao đổi thông điệp. Trước khi giải thích HTTP chi tiết, ta nên ôn một số thuật ngữ Web. Một **trang Web (Web page)** (còn gọi là tài liệu) gồm các **đối tượng (object)**. Đối tượng đơn giản là một tệp — chẳng hạn tệp HTML, ảnh JPEG, tệp JavaScript, tệp bảng kiểu CSS, hoặc đoạn video — có thể định địa chỉ bằng một URL duy nhất. Hầu hết trang Web gồm một tệp HTML gốc và vài đối tượng được tham chiếu. Ví dụ, nếu một trang Web chứa văn bản HTML và năm ảnh JPEG, thì trang có sáu đối tượng: tệp HTML gốc cộng năm ảnh. Tệp HTML gốc tham chiếu các đối tượng khác trong trang bằng URL của chúng. Mỗi URL có hai thành phần: tên host của máy chủ chứa đối tượng và đường dẫn (path name) của đối tượng. Ví dụ, URL

```
http://www.someSchool.edu/someDepartment/picture.gif
```

có `www.someSchool.edu` làm hostname và `/someDepartment/picture.gif` làm đường dẫn. Vì trình duyệt Web (như Internet Explorer và Chrome) triển khai phía máy khách của HTTP, trong ngữ cảnh Web, ta dùng lẫn các từ *trình duyệt* và *máy khách*. Máy chủ Web, triển khai phía máy chủ của HTTP, chứa các đối tượng Web, mỗi đối tượng định địa chỉ bằng một URL. Máy chủ Web phổ biến gồm Apache và Microsoft Internet Information Server. HTTP định nghĩa cách máy khách Web yêu cầu trang Web từ máy chủ Web và cách máy chủ chuyển trang Web tới máy khách. Ta sẽ bàn tương tác giữa máy khách và máy chủ chi tiết sau, nhưng ý tưởng chung được minh họa ở Hình 2.6. Khi người dùng yêu cầu một trang Web (ví dụ nhấp vào siêu liên kết), trình duyệt gửi

các thông điệp yêu cầu HTTP cho các đối tượng trong trang tới máy chủ. Máy chủ nhận yêu cầu và đáp lại bằng thông điệp phản hồi HTTP chứa các đối tượng. HTTP dùng TCP làm giao thức vận chuyển bên dưới (thay vì chạy trên UDP). Máy khách HTTP trước hết khởi tạo kết nối TCP với máy chủ. Khi kết nối được thiết lập, tiến trình trình duyệt và máy chủ truy cập TCP qua giao diện socket của chúng. Như đã mô tả ở Mục 2.1, ở phía máy khách giao diện socket là cánh cửa giữa tiến trình máy khách và kết nối TCP; ở phía máy chủ là cánh cửa giữa tiến trình máy chủ và kết nối TCP. Máy khách gửi thông điệp yêu cầu HTTP vào giao diện socket và nhận thông điệp phản hồi HTTP từ giao diện socket. Tương tự, máy chủ HTTP nhận thông điệp yêu cầu từ giao diện socket và gửi thông điệp phản hồi vào giao diện socket. Khi máy khách gửi thông điệp vào giao diện socket, thông điệp thoát khỏi tầm kiểm soát của máy khách và nằm “trong tay” TCP. Nhắc lại từ Mục 2.1, TCP cung cấp dịch vụ truyền dữ liệu đáng tin cậy cho HTTP. Điều này ngụ ý mỗi thông điệp yêu cầu HTTP do tiến trình máy khách gửi cuối cùng đến nguyên vẹn tới máy chủ; tương tự, mỗi thông điệp phản hồi HTTP do tiến trình máy chủ gửi cuối cùng đến nguyên vẹn tới máy khách. Ở đây ta thấy một ưu điểm lớn của kiến trúc phân tầng — HTTP không cần lo mất dữ liệu hay chi tiết cách TCP phục hồi sau mất hoặc sắp xếp lại dữ liệu trong mạng. Đó là việc của TCP và các giao thức ở tầng thấp hơn trong ngăn xếp giao thức. Quan trọng là máy chủ gửi các tệp được yêu cầu tới máy khách mà không lưu bất kỳ thông tin trạng thái nào về máy khách. Nếu một máy khách cụ thể yêu cầu cùng một đối tượng hai lần trong vài giây, máy chủ không đáp rằng vừa phục vụ đối tượng đó; thay vào đó máy chủ gửi lại đối tượng, vì đã hoàn toàn quên việc trước đó.

![Hình 2.6](images/fig_2_6.png)

*Hình 2.6 ♦ Hành vi yêu cầu–phản hồi HTTP*

Nhãn trên hình: Thông điệp yêu cầu HTTP; Thông điệp phản hồi HTTP; PC chạy Internet Explorer; Điện thoại thông minh Android chạy Google Chrome; Máy chủ chạy Apache Web server.

Vì máy chủ HTTP không duy trì thông tin về các máy khách, người ta nói HTTP là giao thức **phi trạng thái (stateless)**. Ta cũng lưu ý Web dùng kiến trúc ứng dụng máy khách–máy chủ, như mô tả ở Mục 2.1. Một máy chủ Web luôn bật, với địa chỉ IP cố định, và phục vụ yêu cầu từ có thể hàng triệu trình duyệt khác nhau. Phiên bản HTTP gốc gọi là HTTP/1.0, từ đầu những năm 1990 [RFC 1945]. Tính đến năm 2020, đa số giao dịch HTTP diễn ra qua HTTP/1.1 [RFC 7230]. Tuy nhiên, ngày càng nhiều trình duyệt và máy chủ Web cũng hỗ trợ phiên bản HTTP mới gọi là HTTP/2 [RFC 7540]. Ở cuối mục này, ta sẽ giới thiệu HTTP/2.

## 2.2.2 Kết nối không bền vững và kết nối bền vững

Trong nhiều ứng dụng Internet, máy khách và máy chủ truyền thông trong thời gian dài, với máy khách thực hiện một loạt yêu cầu và máy chủ đáp ứng từng yêu cầu. Tùy ứng dụng và cách dùng, loạt yêu cầu có thể được thực hiện liên tiếp, định kỳ theo chu kỳ, hoặc gián đoạn. Khi tương tác máy khách–máy chủ diễn ra qua TCP, nhà phát triển ứng dụng cần quyết định quan trọng — mỗi cặp yêu cầu/phản hồi có nên gửi qua một kết nối TCP riêng, hay mọi yêu cầu và phản hồi tương ứng gửi qua cùng một kết nối TCP? Với cách trước, người ta nói ứng dụng dùng **kết nối không bền vững (non-persistent connection)**; với cách sau là **kết nối bền vững (persistent connection)**. Để hiểu sâu vấn đề thiết kế này, hãy xét ưu nhược điểm của kết nối bền vững trong bối cảnh một ứng dụng cụ thể, HTTP, có thể dùng cả hai loại. Dù HTTP ở chế độ mặc định dùng kết nối bền vững, máy khách và máy chủ HTTP có thể cấu hình dùng kết nối không bền vững.

### HTTP với kết nối không bền vững

Hãy đi qua các bước chuyển một trang Web từ máy chủ tới máy khách với kết nối không bền vững. Giả sử trang gồm tệp HTML gốc và 10 ảnh JPEG, và cả 11 đối tượng nằm trên cùng một máy chủ. Giả sử thêm URL của tệp HTML gốc là

```
http://www.someSchool.edu/someDepartment/home.index
```

Diễn biến như sau:

1. Tiến trình máy khách HTTP khởi tạo kết nối TCP tới máy chủ `www.someSchool.edu` trên cổng 80, số cổng mặc định của HTTP. Gắn với kết nối TCP sẽ có một socket ở máy khách và một socket ở máy chủ.

2. Máy khách HTTP gửi thông điệp yêu cầu HTTP tới máy chủ qua socket. Thông điệp yêu cầu gồm đường dẫn `/someDepartment/home.index`. (Ta sẽ bàn thông điệp HTTP chi tiết bên dưới.)

3. Tiến trình máy chủ HTTP nhận thông điệp yêu cầu qua socket, lấy đối tượng `/someDepartment/home.index` từ bộ nhớ (RAM hoặc đĩa), đóng gói đối tượng trong thông điệp phản hồi HTTP, và gửi thông điệp phản hồi tới máy khách qua socket.

4. Tiến trình máy chủ HTTP báo TCP đóng kết nối TCP. (Nhưng TCP thực sự không chấm dứt kết nối cho đến khi chắc chắn máy khách đã nhận nguyên vẹn thông điệp phản hồi.)

5. Máy khách HTTP nhận thông điệp phản hồi. Kết nối TCP chấm dứt. Thông điệp cho biết đối tượng đóng gói là tệp HTML. Máy khách trích tệp từ thông điệp phản hồi, xem tệp HTML và tìm tham chiếu tới 10 đối tượng JPEG.

6. Bốn bước đầu được lặp lại cho từng đối tượng JPEG được tham chiếu.

Khi trình duyệt nhận trang Web, nó hiển thị trang cho người dùng. Hai trình duyệt khác nhau có thể diễn giải (tức hiển thị cho người dùng) một trang Web hơi khác nhau. HTTP không liên quan tới cách máy khách diễn giải trang Web. Các đặc tả HTTP ([RFC 1945] và [RFC 7540]) chỉ định nghĩa giao thức truyền thông giữa chương trình HTTP máy khách và chương trình HTTP máy chủ. Các bước trên minh họa kết nối không bền vững, mỗi kết nối TCP đóng sau khi máy chủ gửi đối tượng — kết nối không tồn tại cho các đối tượng khác. HTTP/1.0 dùng kết nối TCP không bền vững. Lưu ý mỗi kết nối TCP không bền vững vận chuyển đúng một thông điệp yêu cầu và một thông điệp phản hồi. Vậy trong ví dụ này, khi người dùng yêu cầu trang Web, 11 kết nối TCP được tạo. Trong các bước trên, ta cố ý không nói rõ máy khách lấy 10 JPEG qua 10 kết nối TCP tuần tự hay một phần qua kết nối song song. Thực tế người dùng có thể cấu hình một số trình duyệt để kiểm soát mức song song. Trình duyệt có thể mở nhiều kết nối TCP và yêu cầu các phần khác nhau của trang Web qua nhiều kết nối. Như ta sẽ thấy ở chương sau, dùng kết nối song song rút ngắn thời gian phản hồi.

Trước khi tiếp tục, hãy ước lượng nhanh thời gian từ khi máy khách yêu cầu tệp HTML gốc đến khi nhận hết tệp. Ta định nghĩa **thời gian khứ hồi (round-trip time — RTT)** là thời gian một gói tin nhỏ đi từ máy khách tới máy chủ rồi quay lại máy khách. RTT gồm độ trễ lan truyền gói tin, độ trễ xếp hàng gói tin ở bộ định tuyến và bộ chuyển mạch trung gian, và độ trễ xử lý gói tin. (Các độ trễ này đã bàn ở Mục 1.4.) Giờ xét khi người dùng nhấp siêu liên kết. Như Hình 2.7, điều này khiến trình duyệt khởi tạo kết nối TCP giữa trình duyệt và máy chủ Web; việc này gồm

**bắt tay ba bước (three-way handshake)** — máy khách gửi một phân đoạn TCP nhỏ tới máy chủ, máy chủ xác nhận và phản hồi bằng một phân đoạn TCP nhỏ, và cuối cùng máy khách xác nhận lại máy chủ. Hai phần đầu của bắt tay ba bước tốn một RTT. Sau khi hoàn thành hai phần đầu, máy khách gửi thông điệp yêu cầu HTTP kết hợp với phần thứ ba của bắt tay ba bước (xác nhận) vào kết nối TCP. Khi thông điệp yêu cầu đến máy chủ, máy chủ gửi tệp HTML vào kết nối TCP. Cặp yêu cầu/phản hồi HTTP này tốn thêm một RTT. Vậy xấp xỉ tổng thời gian phản hồi là hai RTT cộng thời gian truyền tệp HTML ở máy chủ.

### HTTP với kết nối bền vững

Kết nối không bền vững có vài hạn chế. Thứ nhất, phải thiết lập và duy trì kết nối hoàn toàn mới cho mỗi đối tượng được yêu cầu. Với mỗi kết nối, phải cấp phát bộ đệm TCP và giữ biến TCP ở cả máy khách và máy chủ. Điều này có thể đặt gánh nặng đáng kể lên máy chủ Web, có thể phục vụ yêu cầu từ hàng trăm máy khách đồng thời. Thứ hai, như vừa mô tả, mỗi đối tượng chịu độ trễ giao hàng hai RTT — một RTT thiết lập kết nối TCP và một RTT yêu cầu và nhận đối tượng.

![Hình 2.7](images/fig_2_7.png)

*Hình 2.7 ♦ Ước lượng nhanh thời gian cần để yêu cầu và nhận một tệp HTML*

Nhãn trên hình: Thời gian tại máy khách; Thời gian tại máy chủ; Khởi tạo kết nối TCP; RTT; Yêu cầu tệp; Nhận hết tệp; Thời gian truyền tệp.

Với kết nối bền vững HTTP/1.1, máy chủ giữ kết nối TCP mở sau khi gửi phản hồi. Các yêu cầu và phản hồi tiếp theo giữa cùng máy khách và máy chủ có thể gửi qua cùng kết nối. Cụ thể, cả trang Web (trong ví dụ trên, tệp HTML gốc và 10 ảnh) có thể gửi qua một kết nối TCP bền vững duy nhất. Hơn nữa, nhiều trang Web trên cùng máy chủ có thể gửi từ máy chủ tới cùng máy khách qua một kết nối TCP bền vững. Các yêu cầu đối tượng có thể thực hiện liên tiếp mà không chờ phản hồi các yêu cầu đang chờ (pipelining). Thông thường máy chủ HTTP đóng kết nối khi không dùng trong một khoảng thời gian (khoảng timeout cấu hình được). Khi máy chủ nhận các yêu cầu liên tiếp, nó gửi các đối tượng liên tiếp. Chế độ mặc định của HTTP dùng kết nối bền vững kèm pipelining. Ta sẽ so sánh định lượng hiệu năng kết nối không bền vững và bền vững trong bài tập ở Chương 2 và 3. Bạn cũng nên xem [Heidemann 1997; Nielsen 1997; RFC 7540].

## 2.2.3 Định dạng thông điệp HTTP

Các đặc tả HTTP [RFC 1945; RFC 7230; RFC 7540] gồm định nghĩa định dạng thông điệp HTTP. Có hai loại thông điệp HTTP: thông điệp yêu cầu và thông điệp phản hồi, cả hai đều được bàn bên dưới.

### Thông điệp yêu cầu HTTP

Dưới đây là một thông điệp yêu cầu HTTP điển hình:

```
GET /somedir/page.html HTTP/1.1
Host: www.someschool.edu
Connection: close
User-agent: Mozilla/5.0
Accept-language: fr
```

Ta học được nhiều điều khi xem kỹ thông điệp yêu cầu đơn giản này. Trước hết, thông điệp viết bằng văn bản ASCII thông thường, để người quen máy tính đọc được. Thứ hai, thông điệp gồm năm dòng, mỗi dòng theo sau bởi carriage return và line feed. Dòng cuối theo sau bởi thêm một carriage return và line feed. Dù thông điệp này có năm dòng, thông điệp yêu cầu có thể có nhiều dòng hơn hoặc chỉ một dòng. Dòng đầu của thông điệp yêu cầu HTTP gọi là **dòng yêu cầu (request line)**; các dòng sau gọi là **dòng tiêu đề (header lines)**. Dòng yêu cầu có ba trường: trường method, trường URL và trường phiên bản HTTP. Trường method có thể nhận nhiều giá trị, gồm GET, POST, HEAD, PUT và DELETE.

Đa số thông điệp yêu cầu HTTP dùng method GET. Method GET dùng khi trình duyệt yêu cầu một đối tượng, với đối tượng được nhận diện trong trường URL. Trong ví dụ này, trình duyệt yêu cầu đối tượng `/somedir/page.html`. Phiên bản tự giải thích; ở đây trình duyệt triển khai HTTP/1.1.

Giờ xét các dòng tiêu đề trong ví dụ. Dòng tiêu đề `Host: www.someschool.edu` chỉ định host chứa đối tượng. Bạn có thể nghĩ dòng này thừa vì đã có kết nối TCP tới host. Nhưng như ta sẽ thấy ở Mục 2.2.5, thông tin do dòng tiêu đề Host cung cấp là bắt buộc đối với bộ nhớ đệm Web (Web cache). Bằng cách gồm dòng tiêu đề `Connection: close`, trình duyệt báo máy chủ không muốn kết nối bền vững; muốn máy chủ đóng kết nối sau khi gửi đối tượng được yêu cầu. Dòng tiêu đề `User-agent:` chỉ định user agent, tức loại trình duyệt gửi yêu cầu tới máy chủ. Ở đây user agent là Mozilla/5.0, trình duyệt Firefox. Dòng này hữu ích vì máy chủ có thể gửi các phiên bản khác nhau của cùng đối tượng cho các loại user agent khác nhau. (Mỗi phiên bản được định địa chỉ bởi cùng URL.) Cuối cùng, tiêu đề `Accept-language:` cho biết người dùng ưu tiên nhận phiên bản tiếng Pháp của đối tượng nếu có trên máy chủ; nếu không máy chủ gửi phiên bản mặc định. Tiêu đề `Accept-language:` chỉ là một trong nhiều tiêu đề đàm phán nội dung (content negotiation) có trong HTTP.

Sau khi xem ví dụ, hãy xem định dạng chung của thông điệp yêu cầu, như Hình 2.8. Ta thấy định dạng chung bám sát ví dụ trước. Tuy nhiên bạn có thể nhận ra sau các dòng tiêu đề (và carriage return và line feed thêm) có “thân thực thể (entity body)”. Thân thực thể

![Hình 2.8](images/fig_2_8.png)

*Hình 2.8 ♦ Định dạng chung của thông điệp yêu cầu HTTP*

Nhãn trên hình: Dòng yêu cầu; Các dòng tiêu đề; Dòng trống; Thân thực thể; method; URL; Version; tên trường tiêu đề; value; cr; lf; sp.

rỗng với method GET, nhưng được dùng với method POST. Máy khách HTTP thường dùng method POST khi người dùng điền biểu mẫu — ví dụ khi người dùng nhập từ khóa tìm kiếm. Với thông điệp POST, người dùng vẫn yêu cầu trang Web từ máy chủ, nhưng nội dung cụ thể của trang phụ thuộc điều người dùng nhập vào các trường biểu mẫu. Nếu method là POST, thân thực thể chứa điều người dùng nhập vào các trường. Ta sẽ thiếu sót nếu không nói yêu cầu sinh từ biểu mẫu không nhất thiết dùng POST. Thay vào đó biểu mẫu HTML thường dùng GET và gắn dữ liệu nhập (trong các trường) vào URL được yêu cầu. Ví dụ nếu biểu mẫu dùng GET, có hai trường, và đầu vào là monkeys và bananas, URL có dạng `www.somesite.com/animalsearch?monkeys&bananas`. Trong lướt Web hàng ngày, bạn có lẽ đã thấy URL dài kiểu này.

Method HEAD tương tự GET. Khi máy chủ nhận yêu cầu với HEAD, nó phản hồi bằng thông điệp HTTP nhưng bỏ đối tượng được yêu cầu. Nhà phát triển ứng dụng thường dùng HEAD để gỡ lỗi. Method PUT thường dùng cùng công cụ xuất bản Web, cho phép người dùng tải lên đối tượng tới đường dẫn (thư mục) cụ thể trên máy chủ Web. PUT cũng được ứng dụng cần tải đối tượng lên máy chủ Web dùng. Method DELETE cho phép người dùng hoặc ứng dụng xóa đối tượng trên máy chủ Web.

### Thông điệp phản hồi HTTP

Dưới đây là thông điệp phản hồi HTTP điển hình. Thông điệp này có thể là phản hồi cho thông điệp yêu cầu vừa bàn:

```
HTTP/1.1 200 OK
Connection: close
Date: Tue, 18 Aug 2015 15:44:04 GMT
Server: Apache/2.2.3 (CentOS)
Last-Modified: Tue, 18 Aug 2015 15:11:03 GMT
Content-Length: 6821
Content-Type: text/html

(data data data data data ...)
```

Hãy xem kỹ thông điệp phản hồi. Nó có ba phần: dòng trạng thái ban đầu, sáu dòng tiêu đề, rồi thân thực thể. Thân thực thể là phần cốt lõi — chứa chính đối tượng được yêu cầu (biểu diễn bằng `data data data data data ...`). Dòng trạng thái có ba trường: trường phiên bản giao thức, mã trạng thái và thông báo trạng thái tương ứng. Trong ví dụ, dòng trạng thái cho biết máy chủ dùng HTTP/1.1 và mọi thứ ổn (máy chủ đã tìm thấy và đang gửi đối tượng được yêu cầu).

Giờ xét các dòng tiêu đề. Máy chủ dùng `Connection: close` để báo máy khách sẽ đóng kết nối TCP sau khi gửi thông điệp. Dòng tiêu đề `Date:` cho thời gian và ngày khi phản hồi HTTP được tạo và gửi bởi máy chủ. Lưu ý đây không phải thời điểm đối tượng được tạo hay sửa lần cuối; đó là lúc máy chủ lấy đối tượng từ hệ tệp, chèn vào thông điệp phản hồi và gửi. Dòng `Server:` cho biết thông điệp do máy chủ Web Apache tạo; tương tự `User-agent:` trong yêu cầu HTTP. Dòng `Last-Modified:` cho thời gian và ngày đối tượng được tạo hoặc sửa lần cuối. Tiêu đề `Last-Modified:`, sẽ bàn kỹ hơn, quan trọng cho bộ nhớ đệm đối tượng, cả ở máy khách cục bộ và máy chủ bộ nhớ đệm mạng (còn gọi máy chủ proxy). Dòng `Content-Length:` cho số byte của đối tượng đang gửi. Dòng `Content-Type:` cho biết đối tượng trong thân là văn bản HTML. (Kiểu đối tượng được chỉ định chính thức bởi tiêu đề `Content-Type:` chứ không phải phần mở rộng tệp.)

Sau ví dụ, hãy xem định dạng chung của thông điệp phản hồi ở Hình 2.9. Định dạng chung khớp ví dụ trước. Ta nói thêm vài điều về mã trạng thái và cụm từ đi kèm. Mã trạng thái và cụm từ cho kết quả yêu cầu. Một số mã phổ biến:

- **200 OK:** Yêu cầu thành công và thông tin trả trong phản hồi.

- **301 Moved Permanently:** Đối tượng được yêu cầu đã chuyển vĩnh viễn; URL mới chỉ định trong tiêu đề `Location:` của phản hồi. Phần mềm máy khách tự động lấy URL mới.

![Hình 2.9](images/fig_2_9.png)

*Hình 2.9 ♦ Định dạng chung của thông điệp phản hồi HTTP*

Nhãn trên hình: Dòng trạng thái; Các dòng tiêu đề; Dòng trống; Thân thực thể; version; status code; phrase; tên trường tiêu đề; value; cr; lf; sp.

- **400 Bad Request:** Mã lỗi chung cho biết máy chủ không hiểu yêu cầu.

- **404 Not Found:** Tài liệu được yêu cầu không tồn tại trên máy chủ này.

- **505 HTTP Version Not Supported:** Phiên bản giao thức HTTP được yêu cầu không được máy chủ hỗ trợ.

Bạn có muốn xem thông điệp phản hồi HTTP thật? Rất nên thử và rất dễ! Trước hết Telnet vào máy chủ Web bạn thích. Rồi gõ thông điệp yêu cầu một dòng cho đối tượng trên máy chủ. Ví dụ nếu có dòng lệnh, gõ:

```
telnet gaia.cs.umass.edu 80
```

```
GET /kurose_ross/interactive/index.php HTTP/1.1
Host: gaia.cs.umass.edu
```

(Nhấn carriage return hai lần sau dòng cuối.) Lệnh này mở kết nối TCP tới cổng 80 của host `gaia.cs.umass.edu` rồi gửi thông điệp yêu cầu HTTP. Bạn sẽ thấy phản hồi gồm tệp HTML gốc cho bài tập tương tác của sách. Nếu chỉ muốn thấy các dòng thông điệp HTTP mà không nhận đối tượng, thay GET bằng HEAD.

Trong mục này ta đã bàn một số dòng tiêu đề dùng trong thông điệp yêu cầu và phản hồi HTTP. Đặc tả HTTP định nghĩa rất nhiều dòng tiêu đề khác mà trình duyệt, máy chủ Web và máy chủ bộ nhớ đệm mạng có thể chèn. Ta chỉ phủ một phần nhỏ. Ta sẽ bàn thêm vài dòng dưới đây và thêm một số khi bàn bộ nhớ đệm Web ở Mục 2.2.5. Thảo luận đầy đủ và dễ đọc về giao thức HTTP, gồm tiêu đề và mã trạng thái, có trong [Krishnamurthy 2001].

Trình duyệt quyết định dòng tiêu đề nào gồm trong yêu cầu như thế nào? Máy chủ Web quyết định dòng tiêu đề nào gồm trong phản hồi như thế nào? Trình duyệt sinh dòng tiêu đề theo loại và phiên bản trình duyệt, cấu hình người dùng, và liệu trình duyệt có phiên bản đối tượng trong bộ nhớ đệm có thể đã lỗi thời. Máy chủ Web tương tự: có sản phẩm, phiên bản và cấu hình khác nhau, đều ảnh hưởng dòng tiêu đề trong phản hồi.

## 2.2.4 Tương tác người dùng–máy chủ: cookie

Ta đã nói máy chủ HTTP phi trạng thái. Điều này đơn giản hóa thiết kế máy chủ và cho phép kỹ sư phát triển máy chủ Web hiệu năng cao xử lý hàng nghìn kết nối TCP đồng thời. Tuy nhiên, thường cần site Web nhận diện người dùng, hoặc vì máy chủ muốn hạn chế quyền truy cập

> **VideoNote:** Dùng Wireshark để khảo sát giao thức HTTP

hoặc vì muốn phục vụ nội dung theo danh tính người dùng. Vì mục đích này HTTP dùng cookie. Cookie, định nghĩa trong [RFC 6265], cho phép site theo dõi người dùng. Hầu hết site thương mại lớn dùng cookie hôm nay. Như Hình 2.10, công nghệ cookie có bốn thành phần: (1) dòng tiêu đề cookie trong thông điệp phản hồi HTTP; (2) dòng tiêu đề cookie trong thông điệp yêu cầu HTTP; (3) tệp cookie trên hệ thống đầu cuối người dùng do trình duyệt quản lý; và (4) cơ sở dữ liệu phụ trợ (back-end) tại site Web. Dùng Hình 2.10, hãy đi qua ví dụ cookie hoạt động. Giả sử Susan, người luôn

![Hình 2.10](images/fig_2_10.png)

*Hình 2.10 ♦ Duy trì trạng thái người dùng bằng cookie*

Nhãn trên hình: Host máy khách; Host máy chủ; Thông điệp yêu cầu HTTP thông thường; Thông điệp phản hồi HTTP thông thường; Set-cookie: 1678; cookie: 1678; Một tuần sau; ebay: 8734; Máy chủ tạo ID 1678 cho người dùng; Tệp cookie; Khóa; amazon: 1678; ebay: 8734; Hành động riêng cho cookie; truy cập mục trong cơ sở dữ liệu phụ trợ; Thời gian.

truy cập Web bằng Internet Explorer từ PC nhà, liên hệ Amazon.com lần đầu. Giả sử trước đó cô đã ghé site eBay. Khi yêu cầu tới máy chủ Web Amazon, máy chủ tạo số nhận diện duy nhất và tạo mục trong cơ sở dữ liệu phụ trợ được lập chỉ mục bởi số nhận diện. Máy chủ Web Amazon phản hồi trình duyệt Susan, gồm trong phản hồi HTTP tiêu đề `Set-cookie:` chứa số nhận diện. Ví dụ dòng tiêu đề có thể là:

```
Set-cookie: 1678
```

Khi trình duyệt Susan nhận thông điệp phản hồi HTTP, nó thấy tiêu đề `Set-cookie:`. Trình duyệt thêm một dòng vào tệp cookie đặc biệt nó quản lý. Dòng này gồm hostname máy chủ và số nhận diện trong tiêu đề `Set-cookie:`. Lưu ý tệp cookie đã có mục eBay vì Susan đã ghé site đó. Khi Susan tiếp tục duyệt Amazon, mỗi lần yêu cầu trang Web, trình duyệt tra tệp cookie, trích số nhận diện cho site này, và đặt dòng tiêu đề cookie gồm số nhận diện vào yêu cầu HTTP. Cụ thể mỗi yêu cầu HTTP tới máy chủ Amazon gồm:

```
Cookie: 1678
```

Như vậy máy chủ Amazon theo dõi hoạt động của Susan tại site Amazon. Dù site Amazon không nhất thiết biết tên Susan, nó biết chính xác trang nào người dùng 1678 đã ghé, theo thứ tự nào và lúc nào. Amazon dùng cookie cho giỏ hàng — có thể giữ danh sách mọi món Susan định mua để cô thanh toán chung cuối phiên. Nếu Susan quay lại Amazon, ví dụ một tuần sau, trình duyệt vẫn đặt `Cookie: 1678` trong yêu cầu. Amazon còn gợi ý sản phẩm dựa trên trang cô đã xem trước đó. Nếu Susan đăng ký với Amazon — cung cấp họ tên, e-mail, địa chỉ bưu điện và thẻ tín dụng — Amazon có thể gắn thông tin này vào cơ sở dữ liệu, liên kết tên Susan với số nhận diện (và mọi trang cô đã ghé). Đây là cách Amazon và site thương mại điện tử khác cung cấp “mua một cú nhấp” — khi Susan mua ở lần ghé sau, không cần nhập lại tên, số thẻ hay địa chỉ.

Từ thảo luận này, cookie dùng để nhận diện người dùng. Lần đầu ghé site, người dùng có thể cung cấp nhận diện (có thể là tên). Trong các phiên sau, trình duyệt chuyển tiêu đề cookie tới máy chủ, nhận diện người dùng cho máy chủ. Cookie vì vậy tạo tầng phiên người dùng trên HTTP phi trạng thái. Ví dụ khi người dùng đăng nhập ứng dụng thư Web (như Hotmail), trình duyệt gửi thông tin cookie tới máy chủ, cho phép máy chủ nhận diện người dùng suốt phiên với ứng dụng. Dù cookie thường đơn giản hóa mua sắm trên Internet, chúng gây tranh cãi vì có thể xem là xâm phạm quyền riêng tư. Như vừa thấy, kết hợp cookie và thông tin tài khoản do người dùng cung cấp, site Web có thể biết rất nhiều về người dùng và có thể bán thông tin cho bên thứ ba.

## 2.2.5 Bộ nhớ đệm Web

**Bộ nhớ đệm Web (Web cache)** — còn gọi **máy chủ proxy (proxy server)** — là thực thể mạng thỏa mãn yêu cầu HTTP thay mặt máy chủ Web gốc (origin Web server). Bộ nhớ đệm Web có bộ nhớ đĩa riêng và giữ bản sao các đối tượng được yêu cầu gần đây. Như Hình 2.11, trình duyệt người dùng có thể cấu hình để mọi yêu cầu HTTP trước hết hướng tới bộ nhớ đệm Web [RFC 7234]. Sau khi cấu hình, mỗi yêu cầu đối tượng từ trình duyệt trước hết hướng tới bộ nhớ đệm. Ví dụ giả sử trình duyệt yêu cầu đối tượng `http://www.someschool.edu/campus.gif`. Diễn biến:

1. Trình duyệt thiết lập kết nối TCP tới bộ nhớ đệm Web và gửi yêu cầu HTTP cho đối tượng.

2. Bộ nhớ đệm kiểm tra có bản sao đối tượng lưu cục bộ. Nếu có, trả đối tượng trong thông điệp phản hồi HTTP tới trình duyệt.

3. Nếu không có, bộ nhớ đệm mở kết nối TCP tới máy chủ gốc, tức `www.someschool.edu`.

![Hình 2.11](images/fig_2_11.png)

*Hình 2.11 ♦ Máy khách yêu cầu đối tượng qua bộ nhớ đệm Web*

Nhãn trên hình: Thông điệp yêu cầu HTTP; Thông điệp phản hồi HTTP; Máy khách; Máy chủ gốc; Máy chủ proxy.

Bộ nhớ đệm gửi yêu cầu HTTP cho đối tượng trên kết nối TCP cache–máy chủ. Sau khi nhận yêu cầu, máy chủ gốc gửi đối tượng trong phản hồi HTTP tới bộ nhớ đệm.

4. Khi bộ nhớ đệm nhận đối tượng, nó lưu bản sao cục bộ và gửi bản sao trong thông điệp phản hồi HTTP tới trình duyệt (qua kết nối TCP hiện có giữa trình duyệt và bộ nhớ đệm).

Lưu ý cache vừa là máy chủ vừa là máy khách. Khi nhận yêu cầu từ và gửi phản hồi tới trình duyệt, nó là máy chủ. Khi gửi yêu cầu tới và nhận phản hồi từ máy chủ gốc, nó là máy khách. Thông thường bộ nhớ đệm Web do ISP mua và lắp. Ví dụ một trường đại học có thể lắp cache trên mạng campus và cấu hình mọi trình duyệt trỏ tới cache. Hoặc ISP dân cư lớn (như Comcast) lắp một hoặc nhiều cache và cấu hình sẵn trình duyệt giao cho khách hàng.

Bộ nhớ đệm Web được triển khai trên Internet vì hai lý do. Thứ nhất, có thể giảm đáng kể thời gian phản hồi cho yêu cầu máy khách, đặc biệt nếu băng thông nút thắt giữa máy khách và máy chủ gốc nhỏ hơn nhiều so với giữa máy khách và cache. Nếu có kết nối tốc độ cao giữa máy khách và cache, như thường gặp, và cache có đối tượng được yêu cầu, cache giao đối tượng nhanh tới máy khách. Thứ hai, như sẽ minh họa, bộ nhớ đệm Web có thể giảm đáng kể lưu lượng trên đường truy cập Internet của tổ chức. Giảm lưu lượng giúp tổ chức (công ty hoặc trường học) không phải nâng cấp băng thông nhanh bằng, giảm chi phí. Hơn nữa, bộ nhớ đệm Web có thể giảm lưu lượng Web trên toàn Internet, cải thiện hiệu năng cho mọi ứng dụng.

Để hiểu sâu lợi ích cache, hãy xét ví dụ trong bối cảnh Hình 2.12. Hình này cho hai mạng — mạng tổ chức và phần còn lại của Internet công cộng. Mạng tổ chức là LAN tốc độ cao. Một bộ định tuyến trong mạng tổ chức và một bộ định tuyến trong Internet nối bằng đường truyền 15 Mbps. Các máy chủ gốc gắn Internet nhưng nằm khắp địa cầu. Giả sử kích thước đối tượng trung bình 1 Mbit và tốc độ yêu cầu trung bình từ trình duyệt tổ chức tới máy chủ gốc là 15 yêu cầu/giây. Giả sử thông điệp yêu cầu HTTP nhỏ không đáng kể nên không tạo lưu lượng trên mạng hay đường truy cập (từ bộ định tuyến tổ chức tới bộ định tuyến Internet). Giả sử thêm thời gian từ khi bộ định tuyến phía Internet của đường truy cập ở Hình 2.12 chuyển tiếp yêu cầu HTTP (trong một datagram IP) đến khi nhận phản hồi (thường trong nhiều datagram IP) trung bình là hai giây. Thuật ngữ không chính thức ta gọi độ trễ cuối là “độ trễ Internet.” Tổng thời gian phản hồi — từ yêu cầu đối tượng của trình duyệt đến khi nhận đối tượng — là tổng độ trễ LAN, độ trễ truy cập (giữa hai bộ định tuyến) và độ trễ Internet. Hãy

![Hình 2.12](images/fig_2_12.png)

*Hình 2.12 ♦ Nút thắt giữa mạng tổ chức và Internet*

Nhãn trên hình: Internet công cộng; Mạng tổ chức; Đường truy cập 15 Mbps; LAN 100 Mbps; Máy chủ gốc.

ước lượng thô độ trễ này. Cường độ lưu lượng trên LAN (xem Mục 1.4.2) là (15 yêu cầu/giây) × (1 Mbit/yêu cầu) / (100 Mbps) = 0,15 trong khi cường độ trên đường truy cập (từ bộ định tuyến Internet tới bộ định tuyến tổ chức) là (15 yêu cầu/giây) × (1 Mbit/yêu cầu) / (15 Mbps) = 1. Cường độ 0,15 trên LAN thường chỉ gây độ trễ tối đa vài chục mili giây; vậy có thể bỏ qua độ trễ LAN. Tuy nhiên, như Mục 1.4.2, khi cường độ tiến tới 1 (như đường truy cập ở Hình 2.12), độ trễ trên liên kết rất lớn và tăng không giới hạn. Vậy thời gian phản hồi trung bình có thể lên cỡ phút, không chấp nhận được cho người dùng tổ chức. Rõ ràng phải làm gì đó.

Một giải pháp là tăng tốc truy cập từ 15 Mbps lên, ví dụ, 100 Mbps. Điều này hạ cường độ trên đường truy cập xuống 0,15, tức độ trễ không đáng kể giữa hai bộ định tuyến. Khi đó tổng thời gian phản hồi xấp xỉ hai giây, tức độ trễ Internet. Nhưng giải pháp này đòi nâng cấp đường truy cập từ 15 Mbps lên 100 Mbps, tốn kém.

Giờ xét giải pháp không nâng cấp đường truy cập mà lắp bộ nhớ đệm Web trong mạng tổ chức, như Hình 2.13. **Tỷ lệ cache hit** — phần yêu cầu được cache thỏa mãn — trong thực tế thường từ 0,2 đến 0,7. Minh họa, giả sử cache có hit rate 0,4 cho tổ chức này. Vì máy khách và cache cùng LAN tốc độ cao, 40% yêu cầu được thỏa mãn gần như ngay, ví dụ trong 10 mili giây. Tuy nhiên 60% còn lại vẫn cần máy chủ gốc. Nhưng chỉ 60% đối tượng qua đường truy cập, cường độ trên đường truy cập giảm từ 1,0 xuống 0,6. Thông thường cường độ dưới 0,8 tương ứng độ trễ nhỏ, vài chục mili giây, trên liên kết 15 Mbps. Độ trễ này không đáng kể so với độ trễ Internet hai giây. Với các xét này, độ trễ trung bình là 0,4 × (0,01 giây) + 0,6 × (2,01 giây), chỉ hơn 1,2 giây. Giải pháp thứ hai cho thời gian phản hồi thấp hơn giải pháp đầu và không cần nâng cấp liên kết Internet. Tổ chức vẫn phải mua và lắp bộ nhớ đệm Web, nhưng chi phí thấp — nhiều cache dùng phần mềm mã nguồn mở chạy trên PC rẻ.

![Hình 2.13](images/fig_2_13.png)

*Hình 2.13 ♦ Thêm cache vào mạng tổ chức*

Nhãn trên hình: Internet công cộng; Mạng tổ chức; Đường truy cập 15 Mbps; Cache trong tổ chức; LAN 100 Mbps; Máy chủ gốc.

Qua mạng phân phối nội dung (CDN), bộ nhớ đệm Web ngày càng đóng vai trò quan trọng trên Internet. Công ty CDN lắp nhiều cache phân bố địa lý khắp Internet, địa phương hóa phần lớn lưu lượng. Có CDN dùng chung (như Akamai và Limelight) và CDN riêng (như Google và Netflix). Ta sẽ bàn CDN chi tiết ở Mục 2.6.

### GET có điều kiện

Dù bộ nhớ đệm giảm thời gian phản hồi cảm nhận được của người dùng, nó gây vấn đề mới — bản sao đối tượng trong cache có thể **lỗi thời (stale)**. Tức đối tượng trên máy chủ Web có thể đã sửa kể từ khi được cache. May mắn là HTTP có cơ chế cho cache xác minh đối tượng còn mới. Cơ chế này gọi **GET có điều kiện (conditional GET)** [RFC 7232]. Thông điệp yêu cầu HTTP là GET có điều kiện nếu (1) dùng method GET và (2) gồm dòng tiêu đề `If-Modified-Since:`.

Minh họa, trước hết thay mặt trình duyệt yêu cầu, proxy cache gửi yêu cầu tới máy chủ Web:

```
GET /fruit/kiwi.gif HTTP/1.1
Host: www.exotiquecuisine.com
```

Thứ hai, máy chủ Web gửi phản hồi với đối tượng tới cache:

```
HTTP/1.1 200 OK
Date: Sat, 3 Oct 2015 15:39:29
Server: Apache/1.3.0 (Unix)
Last-Modified: Wed, 9 Sep 2015 09:23:24
Content-Type: image/gif

(data data data data data ...)
```

Cache chuyển tiếp đối tượng tới trình duyệt yêu cầu nhưng cũng cache cục bộ. Quan trọng là cache lưu cả ngày sửa đổi lần cuối cùng đối tượng. Thứ ba, một tuần sau trình duyệt khác yêu cầu cùng đối tượng qua cache và đối tượng vẫn trong cache. Vì đối tượng có thể đã sửa trên máy chủ trong tuần qua, cache kiểm tra cập nhật bằng GET có điều kiện. Cụ thể cache gửi:

```
GET /fruit/kiwi.gif HTTP/1.1
Host: www.exotiquecuisine.com
If-modified-since: Wed, 9 Sep 2015 09:23:24
```

Lưu ý giá trị `If-modified-since:` bằng đúng giá trị `Last-Modified:` máy chủ gửi một tuần trước. GET có điều kiện này bảo máy chủ chỉ gửi đối tượng nếu đã sửa sau ngày chỉ định. Giả sử đối tượng chưa sửa kể từ 9 Sep 2015 09:23:24. Thứ tư, máy chủ Web gửi phản hồi tới cache:

```
HTTP/1.1 304 Not Modified
Date: Sat, 10 Oct 2015 15:39:29
Server: Apache/1.3.0 (Unix)

(empty entity body)
```

Ta thấy đáp lại GET có điều kiện, máy chủ Web vẫn gửi thông điệp phản hồi nhưng không gồm đối tượng. Gửi đối tượng chỉ lãng phí băng thông và tăng thời gian phản hồi cảm nhận, nhất là đối tượng lớn. Lưu ý phản hồi cuối có `304 Not Modified` trên dòng trạng thái, báo cache có thể chuyển tiếp bản sao đã cache tới trình duyệt yêu cầu.

## 2.2.6 HTTP/2

HTTP/2 [RFC 7540], chuẩn hóa năm 2015, là phiên bản HTTP mới đầu tiên sau HTTP/1.1 chuẩn hóa năm 1997. Kể từ chuẩn hóa, HTTP/2 bùng nổ, với hơn 40% trong 10 triệu website hàng đầu hỗ trợ HTTP/2 năm 2020 [W3Techs]. Hầu hết trình duyệt — gồm Google Chrome, Internet Explorer, Safari, Opera và Firefox — cũng hỗ trợ HTTP/2. Mục tiêu chính của HTTP/2 là giảm độ trễ cảm nhận bằng dồn kênh yêu cầu và phản hồi trên một kết nối TCP, cung cấp ưu tiên yêu cầu và đẩy từ máy chủ (server push), và nén hiệu quả các trường tiêu đề HTTP. HTTP/2 không đổi method HTTP, mã trạng thái, URL hay trường tiêu đề. Thay vào đó HTTP/2 đổi cách dữ liệu được định dạng và vận chuyển giữa máy khách và máy chủ.

Để động viên nhu cầu HTTP/2, nhắc lại HTTP/1.1 dùng kết nối TCP bền vững, cho phép gửi trang Web từ máy chủ tới máy khách qua một kết nối TCP. Chỉ một kết nối TCP mỗi trang Web giúp giảm số socket trên máy chủ và mỗi trang được chia công bằng băng thông mạng (như bàn dưới). Nhưng nhà phát triển trình duyệt nhanh chóng phát hiện gửi mọi đối tượng trong trang qua một kết nối TCP gặp vấn đề **chặn đầu hàng (Head of Line — HOL) blocking**. Để hiểu HOL blocking, xét trang gồm HTML gốc, đoạn video lớn gần đầu trang và nhiều đối tượng nhỏ bên dưới video. Giả sử trên đường giữa máy chủ và máy khách có liên kết nút thắt tốc độ thấp–trung bình (ví dụ liên kết không dây chậm). Với một kết nối TCP, đoạn video mất lâu đi qua liên kết nút thắt, trong khi đối tượng nhỏ trì hoãn chờ sau video; tức video ở đầu hàng chặn các đối tượng nhỏ phía sau. Trình duyệt HTTP/1.1 thường xử lý bằng mở nhiều kết nối TCP song song, gửi đối tượng trong cùng trang song song tới trình duyệt. Như vậy đối tượng nhỏ đến và hiển thị nhanh hơn, giảm độ trễ cảm nhận. Kiểm soát tắc nghẽn TCP, bàn chi tiết ở Chương 3, còn tạo động cơ ngoài ý muốn cho trình duyệt dùng nhiều kết nối TCP song song thay vì một kết nối bền vững. Nói sơ bộ, kiểm soát tắc nghẽn TCP nhằm cho mỗi kết nối TCP dùng chung liên kết nút thắt một phần băng thông khả dụng bằng nhau; nếu có *n* kết nối TCP trên liên kết nút thắt, mỗi kết nối xấp xỉ được 1/*n* băng thông. Mở nhiều kết nối TCP song song để vận chuyển một trang Web, trình duyệt có thể “ăn gian” và giành phần băng thông lớn hơn. Nhiều trình duyệt HTTP/1.1 mở tới sáu kết nối TCP song song không chỉ để tránh HOL blocking mà còn để có thêm băng thông. Một mục tiêu chính của HTTP/2 là loại bỏ (hoặc ít nhất giảm số) kết nối TCP song song cho một trang Web. Điều này không chỉ giảm socket cần mở và duy trì trên máy chủ, mà còn cho kiểm soát tắc nghẽn TCP hoạt động như thiết kế. Nhưng với chỉ một kết nối TCP cho trang Web, HTTP/2 cần cơ chế thiết kế cẩn thận để tránh HOL blocking.

### Đóng khung HTTP/2

Giải pháp HTTP/2 cho HOL blocking là chia mỗi thông điệp thành các khung dữ liệu (frame) nhỏ và xen kẽ thông điệp yêu cầu và phản hồi trên cùng kết nối TCP. Xét lại ví dụ trang gồm một video lớn và, giả sử, 8 đối tượng nhỏ hơn. Máy chủ sẽ nhận 9 yêu cầu đồng thời từ mọi trình duyệt muốn xem trang. Với mỗi yêu cầu, máy chủ cần gửi 9 thông điệp phản hồi HTTP cạnh tranh tới trình duyệt. Giả sử mọi khung có

độ dài cố định, video gồm 1000 khung, mỗi đối tượng nhỏ gồm hai khung. Với xen kẽ khung, sau khi gửi một khung từ video, các khung đầu của mỗi đối tượng nhỏ được gửi. Rồi sau khung thứ hai của video, các khung cuối của mỗi đối tượng nhỏ được gửi. Vậy mọi đối tượng nhỏ được gửi sau tổng cộng 18 khung. Nếu không xen kẽ, đối tượng nhỏ chỉ gửi sau 1016 khung. Cơ chế đóng khung HTTP/2 vì vậy có thể giảm đáng kể độ trễ cảm nhận. Khả năng chia thông điệp HTTP thành các khung độc lập, xen kẽ và lắp lại ở đầu kia là cải tiến quan trọng nhất của HTTP/2. Đóng khung do tầng con đóng khung (framing sub-layer) của HTTP/2 thực hiện. Khi máy chủ muốn gửi phản hồi HTTP, phản hồi được xử lý ở tầng con đóng khung, chia thành các khung. Trường tiêu đề phản hồi thành một khung, thân thông điệp chia thành một hoặc nhiều khung thêm. Các khung phản hồi được tầng con đóng khung trên máy chủ xen kẽ với khung phản hồi khác và gửi qua kết nối TCP bền vững duy nhất. Khi khung đến máy khách, trước hết được lắp lại thành thông điệp phản hồi gốc ở tầng con đóng khung rồi trình duyệt xử lý như thường. Tương tự yêu cầu HTTP của máy khách được chia khung và xen kẽ. Ngoài chia mỗi thông điệp HTTP thành khung độc lập, tầng con đóng khung còn mã hóa nhị phân các khung. Giao thức nhị phân phân tích hiệu quả hơn, khung hơi nhỏ hơn và ít lỗi hơn.

### Ưu tiên phản hồi và đẩy từ máy chủ

Ưu tiên thông điệp cho phép nhà phát triển tùy chỉnh ưu tiên tương đối của yêu cầu để tối ưu hiệu năng ứng dụng. Như vừa học, tầng con đóng khung tổ chức thông điệp thành các luồng dữ liệu song song hướng tới cùng người yêu cầu. Khi máy khách gửi yêu cầu đồng thời tới máy chủ, có thể ưu tiên phản hồi bằng cách gán trọng số từ 1 đến 256 cho mỗi thông điệp. Số cao hơn nghĩa ưu tiên cao hơn. Dùng trọng số, máy chủ có thể gửi trước khung cho phản hồi ưu tiên cao nhất. Ngoài ra máy khách còn nêu phụ thuộc của mỗi thông điệp vào thông điệp khác bằng cách chỉ định ID thông điệp mà nó phụ thuộc.

Một tính năng HTTP/2 khác là khả năng máy chủ gửi nhiều phản hồi cho một yêu cầu máy khách. Tức ngoài phản hồi cho yêu cầu gốc, máy chủ có thể **đẩy (push)** thêm đối tượng tới máy khách mà không cần máy khách yêu cầu từng cái. Điều này khả thi vì trang HTML gốc cho biết đối tượng cần để hiển thị đầy đủ trang Web. Thay vì chờ yêu cầu HTTP cho các đối tượng đó, máy chủ có thể phân tích trang HTML, nhận diện đối tượng cần thiết và gửi tới máy khách trước khi nhận yêu cầu tường minh. Đẩy từ máy chủ loại bỏ độ trễ thêm do chờ yêu cầu.