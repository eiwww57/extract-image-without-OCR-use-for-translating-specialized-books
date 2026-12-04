# 2.3 Thư điện tử trên Internet

HTTP/3 QUIC, đã bàn ở Chương 3, là giao thức “vận chuyển” mới được triển khai ở tầng ứng dụng trên giao thức UDP tối giản. QUIC có vài tính năng hấp dẫn đối với HTTP, chẳng hạn ghép kênh thông điệp (multiplexing / interleaving), kiểm soát luồng theo từng luồng, và thiết lập kết nối độ trễ thấp. HTTP/3 là giao thức HTTP mới được thiết kế để hoạt động trên QUIC. Tính đến năm 2020, HTTP/3 được mô tả trong các bản nháp Internet và chưa được chuẩn hóa hoàn toàn. Nhiều tính năng HTTP/2 (như ghép kênh thông điệp) đã được QUIC đảm nhận, cho phép thiết kế HTTP/3 đơn giản và tinh gọn hơn.

## 2.3 Thư điện tử trên Internet

Thư điện tử (electronic mail) đã tồn tại từ những ngày đầu của Internet. Đó là ứng dụng phổ biến nhất khi Internet còn non trẻ [Segaller 1998], và qua các năm đã trở nên tinh vi và mạnh mẽ hơn. Nó vẫn là một trong những ứng dụng quan trọng và được dùng nhiều nhất của Internet. Giống như thư bưu chính thông thường, thư điện tử là phương tiện truyền thông bất đồng bộ — mọi người gửi và đọc thông điệp khi thuận tiện, không cần phối hợp lịch trình với người khác. So với thư bưu chính, thư điện tử nhanh, dễ phân phối và ít tốn kém. Thư điện tử hiện đại có nhiều tính năng mạnh, gồm thông điệp kèm tệp đính kèm, siêu liên kết, văn bản định dạng HTML và ảnh nhúng. Trong mục này, ta xem xét các giao thức tầng ứng dụng nằm ở trung tâm của thư điện tử Internet. Nhưng trước khi đi sâu thảo luận các giao thức này, hãy có cái nhìn mức cao về hệ thống thư Internet và các thành phần then chốt của nó. Hình 2.14 trình bày cái nhìn mức cao về hệ thống thư Internet. Từ sơ đồ này, ta thấy nó có ba thành phần lớn: tác nhân người dùng (user agent), máy chủ thư (mail server), và Giao thức chuyển thư đơn giản (Simple Mail Transfer Protocol — SMTP). Giờ ta mô tả từng thành phần trong bối cảnh người gửi Alice gửi thông điệp thư điện tử tới người nhận Bob. Tác nhân người dùng cho phép người dùng đọc, trả lời, chuyển tiếp, lưu và soạn thông điệp. Ví dụ tác nhân người dùng cho thư điện tử gồm Microsoft Outlook, Apple Mail, Gmail trên Web, ứng dụng Gmail chạy trên điện thoại thông minh, v.v. Khi Alice soạn xong thông điệp, tác nhân người dùng của cô gửi thông điệp tới máy chủ thư của cô, nơi thông điệp được đặt vào hàng đợi thông điệp đi (outgoing message queue) của máy chủ thư. Khi Bob muốn đọc một thông điệp, tác nhân người dùng của anh lấy thông điệp từ hộp thư (mailbox) của anh trên máy chủ thư.

Máy chủ thư tạo nên lõi của hạ tầng thư điện tử. Mỗi người nhận, chẳng hạn Bob, có một hộp thư nằm trên một trong các máy chủ thư. Hộp thư của Bob quản lý và duy trì các thông điệp đã được gửi tới anh. Một thông điệp điển hình bắt đầu hành trình ở tác nhân người dùng của người gửi, rồi tới máy chủ thư của người gửi, sau đó

tới máy chủ thư của người nhận, nơi nó được gửi vào hộp thư của người nhận. Khi Bob muốn truy cập các thông điệp trong hộp thư, máy chủ thư chứa hộp thư của anh xác thực Bob (bằng tên người dùng và mật khẩu). Máy chủ thư của Alice cũng phải xử lý sự cố tại máy chủ thư của Bob. Nếu máy chủ của Alice không giao được thư tới máy chủ của Bob, máy chủ của Alice giữ thông điệp trong một hàng đợi thông điệp và cố chuyển thông điệp sau. Thường thì thử lại cứ khoảng 30 phút một lần; nếu sau vài ngày vẫn không thành công, máy chủ xóa thông điệp và thông báo cho người gửi (Alice) bằng một thông điệp thư điện tử. SMTP là giao thức tầng ứng dụng chính cho thư điện tử Internet. Nó dùng dịch vụ truyền dữ liệu đáng tin cậy (reliable data transfer) của TCP để chuyển thư từ máy chủ thư của người gửi tới máy chủ thư của người nhận. Như hầu hết giao thức tầng ứng dụng, SMTP có hai phía: phía máy khách, chạy trên máy chủ thư của người gửi, và phía máy chủ, chạy trên máy chủ thư của người nhận. Cả phía máy khách và phía máy chủ của

![Hình 2.14](images/fig_2_14.png)

*Hình 2.14 ♦ Cái nhìn mức cao về hệ thống thư điện tử Internet*

Nhãn trên hình: Tác nhân người dùng; Máy chủ thư; SMTP; Ký hiệu: Hàng đợi thông điệp đi; Hộp thư người dùng.

SMTP đều chạy trên mọi máy chủ thư. Khi một máy chủ thư gửi thư tới các máy chủ thư khác, nó hoạt động như một máy khách SMTP. Khi một máy chủ thư nhận thư từ các máy chủ thư khác, nó hoạt động như một máy chủ SMTP.

### 2.3.1 SMTP

SMTP, được định nghĩa trong RFC 5321, nằm ở trung tâm của thư điện tử Internet. Như đã nêu ở trên, SMTP chuyển thông điệp từ máy chủ thư của người gửi tới máy chủ thư của người nhận. SMTP già hơn HTTP rất nhiều. (Bản RFC SMTP gốc từ năm 1982, và SMTP đã có từ trước đó.) Dù SMTP có nhiều đức tính tuyệt vời, minh chứng bởi sự phổ biến của nó trên Internet, nó vẫn là công nghệ kế thừa mang một số đặc điểm cổ xưa. Ví dụ, nó giới hạn phần thân (không chỉ tiêu đề) của mọi thông điệp thư ở ASCII 7 bit đơn giản. Hạn chế này có lý vào đầu thập niên 1980 khi dung lượng truyền khan hiếm và chưa ai gửi tệp đính kèm lớn hay tệp hình ảnh, âm thanh, video lớn qua thư điện tử. Nhưng hôm nay, trong kỷ nguyên đa phương tiện, hạn chế ASCII 7 bit hơi phiền — nó đòi hỏi dữ liệu đa phương tiện nhị phân phải được mã hóa sang ASCII trước khi gửi qua SMTP; và đòi hỏi thông điệp ASCII tương ứng phải được giải mã ngược về nhị phân sau khi SMTP vận chuyển. Nhắc lại từ Mục 2.2, HTTP không yêu cầu dữ liệu đa phương tiện phải được mã hóa ASCII trước khi truyền. Để minh họa hoạt động cơ bản của SMTP, hãy đi qua một kịch bản thường gặp. Giả sử Alice muốn gửi cho Bob một thông điệp ASCII đơn giản.

1. Alice gọi tác nhân người dùng thư điện tử, cung cấp địa chỉ thư điện tử của Bob (ví dụ, bob@someschool.edu), soạn thông điệp, và ra lệnh cho tác nhân người dùng gửi thông điệp.
2. Tác nhân người dùng của Alice gửi thông điệp tới máy chủ thư của cô, nơi thông điệp được đặt vào một hàng đợi thông điệp.
3. Phía máy khách SMTP, chạy trên máy chủ thư của Alice, thấy thông điệp trong hàng đợi thông điệp. Nó mở một kết nối TCP tới một máy chủ SMTP, chạy trên máy chủ thư của Bob.
4. Sau một ít bắt tay SMTP ban đầu, máy khách SMTP gửi thông điệp của Alice vào kết nối TCP.
5. Tại máy chủ thư của Bob, phía máy chủ SMTP nhận thông điệp. Máy chủ thư của Bob rồi đặt thông điệp vào hộp thư của Bob.
6. Bob gọi tác nhân người dùng của anh để đọc thông điệp khi thuận tiện.

Kịch bản được tóm tắt ở Hình 2.15.

![Hình 2.15](images/fig_2_15.png)

*Hình 2.15 ♦ Alice gửi một thông điệp tới Bob*

Nhãn trên hình: Máy chủ thư của Alice; Máy chủ thư của Bob; Tác nhân của Alice; Tác nhân của Bob; Alice; Bob; SMTP; Ký hiệu: Hàng đợi thông điệp; Hộp thư người dùng; (các bước 1–6).

Quan trọng là nhận thấy SMTP thường không dùng máy chủ thư trung gian để gửi thư, ngay cả khi hai máy chủ thư nằm ở hai đầu đối diện của thế giới. Nếu máy chủ của Alice ở Hồng Kông và máy chủ của Bob ở St. Louis, kết nối TCP là kết nối trực tiếp giữa máy chủ Hồng Kông và St. Louis. Cụ thể, nếu máy chủ thư của Bob sự cố, thông điệp vẫn ở máy chủ thư của Alice và chờ lần thử mới — thông điệp không được đặt vào một máy chủ thư trung gian nào đó. Giờ hãy xem kỹ hơn SMTP chuyển một thông điệp từ máy chủ thư gửi tới máy chủ thư nhận như thế nào. Ta sẽ thấy giao thức SMTP có nhiều điểm tương đồng với các giao thức dùng trong tương tác trực tiếp giữa con người. Đầu tiên, máy khách SMTP (chạy trên host máy chủ thư gửi) để TCP thiết lập kết nối tới cổng 25 tại máy chủ SMTP (chạy trên host máy chủ thư nhận). Nếu máy chủ sự cố, máy khách thử lại sau. Khi kết nối này được thiết lập, máy chủ và máy khách thực hiện một ít bắt tay tầng ứng dụng — giống như con người thường tự giới thiệu trước khi chuyển thông tin cho nhau, máy khách và máy chủ SMTP tự giới thiệu trước khi chuyển thông tin. Trong giai đoạn bắt tay SMTP này, máy khách SMTP chỉ ra địa chỉ thư điện tử của người gửi (người tạo thông điệp) và địa chỉ thư điện tử của người nhận. Sau khi máy khách và máy chủ SMTP đã giới thiệu với nhau, máy khách gửi thông điệp. SMTP có thể tin vào dịch vụ truyền dữ liệu đáng tin cậy của TCP để đưa thông điệp tới máy chủ không lỗi. Máy khách rồi lặp quy trình này trên cùng kết nối TCP nếu còn thông điệp khác cần gửi tới máy chủ; nếu không, nó ra lệnh cho TCP đóng kết nối. Tiếp theo, hãy xem một ví dụ bản ghi các thông điệp trao đổi giữa một máy khách SMTP (C) và một máy chủ SMTP (S). Tên host của máy khách là crepes.fr và tên host của máy chủ là hamburger.edu. Các dòng văn bản ASCII có tiền tố C: là đúng các dòng máy khách gửi vào socket TCP của nó, và các dòng văn bản ASCII có tiền tố S: là đúng các dòng máy chủ gửi vào socket TCP của nó. Bản ghi sau bắt đầu ngay khi kết nối TCP được thiết lập.

S: 220 hamburger.edu
C: HELO crepes.fr
S: 250 Hello crepes.fr, pleased to meet you
C: MAIL FROM: <alice@crepes.fr>
S: 250 alice@crepes.fr ... Sender ok
C: RCPT TO: <bob@hamburger.edu>
S: 250 bob@hamburger.edu ... Recipient ok
C: DATA
S: 354 Enter mail, end with "." on a line by itself
C: Do you like ketchup?
C: How about pickles?
C: .
S: 250 Message accepted for delivery
C: QUIT
S: 221 hamburger.edu closing connection

Trong ví dụ trên, máy khách gửi một thông điệp (“Do you like ketchup? How about pickles?”) từ máy chủ thư crepes.fr tới máy chủ thư hamburger.edu. Trong đối thoại, máy khách đã phát năm lệnh: HELO (viết tắt của HELLO), MAIL FROM, RCPT TO, DATA, và QUIT. Các lệnh này tự giải thích. Máy khách cũng gửi một dòng chỉ gồm một dấu chấm, báo hiệu kết thúc thông điệp tới máy chủ. (Theo thuật ngữ ASCII, mỗi thông điệp kết thúc bằng CRLF.CRLF, trong đó CR và LF lần lượt là carriage return và line feed.) Máy chủ đáp lại từng lệnh, mỗi lời đáp có một mã đáp và một (tùy chọn) giải thích bằng tiếng Anh. Ta lưu ý ở đây rằng SMTP dùng kết nối liên tục (persistent connections): Nếu máy chủ thư gửi có nhiều thông điệp gửi tới cùng một máy chủ thư nhận, nó có thể gửi tất cả thông điệp qua cùng một kết nối TCP. Với mỗi thông điệp, máy khách bắt đầu quy trình bằng một MAIL FROM: crepes.fr mới, đánh dấu kết thúc thông điệp bằng một dấu chấm đứng riêng một dòng, và chỉ phát lệnh QUIT sau khi đã gửi hết thông điệp. Bạn rất nên dùng Telnet để thực hiện đối thoại trực tiếp với một máy chủ SMTP. Để làm vậy, gõ

telnet serverName 25

trong đó serverName là tên của một máy chủ thư cục bộ. Khi làm vậy, bạn đơn giản thiết lập kết nối TCP giữa host cục bộ và máy chủ thư. Sau khi gõ dòng này, bạn nên nhận ngay lời đáp 220 từ máy chủ. Rồi phát các lệnh SMTP HELO, MAIL FROM, RCPT TO, DATA, CRLF.CRLF, và QUIT vào đúng thời điểm. Cũng rất nên làm Bài tập lập trình 3 ở cuối chương này. Trong bài tập ấy, bạn sẽ xây một tác nhân người dùng đơn giản triển khai phía máy khách của SMTP. Nó cho phép bạn gửi một thông điệp thư điện tử tới một người nhận bất kỳ qua một máy chủ thư cục bộ.

### 2.3.2 Định dạng thông điệp thư

Khi Alice viết một lá thư bưu chính thông thường cho Bob, cô có thể kèm đủ loại thông tin tiêu đề phụ ở đầu thư, chẳng hạn địa chỉ của Bob, địa chỉ trả lời của chính cô, và ngày. Tương tự, khi một thông điệp thư điện tử được gửi từ một người tới người khác, một tiêu đề chứa thông tin phụ đứng trước phần thân thông điệp. Thông tin phụ này nằm trong một loạt dòng tiêu đề, được định nghĩa trong RFC 5322. Các dòng tiêu đề và phần thân thông điệp được tách bởi một dòng trống (tức bằng CRLF). RFC 5322 quy định định dạng chính xác cho dòng tiêu đề thư cũng như diễn giải ngữ nghĩa của chúng. Như với HTTP, mỗi dòng tiêu đề chứa văn bản đọc được, gồm một từ khóa theo sau là dấu hai chấm rồi tới một giá trị. Một số từ khóa là bắt buộc và số khác là tùy chọn. Mọi tiêu đề phải có dòng tiêu đề From: và dòng tiêu đề To:; tiêu đề có thể gồm dòng tiêu đề Subject: cũng như các dòng tiêu đề tùy chọn khác. Quan trọng là lưu ý các dòng tiêu đề này khác với các lệnh SMTP ta đã học ở Mục 2.3.1 (dù chúng chứa một vài từ chung như “from” và “to”). Các lệnh ở mục ấy là phần của giao thức bắt tay SMTP; các dòng tiêu đề xem xét ở mục này là phần của chính thông điệp thư. Một tiêu đề thông điệp điển hình trông như sau:

From: alice@crepes.fr
To: bob@hamburger.edu
Subject: Searching for the meaning of life.

Sau tiêu đề thông điệp là một dòng trống; rồi phần thân thông điệp (ở dạng ASCII) theo sau. Bạn nên dùng Telnet để gửi một thông điệp tới một máy chủ thư có vài dòng tiêu đề, gồm dòng tiêu đề Subject:. Để làm vậy, gõ telnet serverName 25, như đã bàn ở Mục 2.3.1.

### 2.3.3 Giao thức truy cập thư

Sau khi SMTP giao thông điệp từ máy chủ thư của Alice tới máy chủ thư của Bob, thông điệp được đặt vào hộp thư của Bob. Vì Bob (người nhận) chạy tác nhân người dùng trên host cục bộ (ví dụ điện thoại thông minh hoặc PC), việc đặt một máy chủ thư trên host cục bộ của anh là tự nhiên. Theo hướng này, máy chủ thư của Alice sẽ đối thoại trực tiếp với PC của Bob. Tuy nhiên, cách tiếp cận này có vấn đề. Nhắc lại rằng một máy chủ thư quản lý hộp thư và chạy cả phía máy khách lẫn phía máy chủ của SMTP. Nếu máy chủ thư của Bob nằm trên host cục bộ của anh, thì host của Bob phải luôn bật và kết nối Internet để nhận thư mới, vốn có thể đến bất cứ lúc nào. Điều này không thực tế với nhiều người dùng Internet. Thay vào đó, người dùng điển hình chạy tác nhân người dùng trên host cục bộ nhưng truy cập hộp thư được lưu trên một máy chủ thư luôn bật dùng chung. Máy chủ thư này được dùng chung với các người dùng khác.