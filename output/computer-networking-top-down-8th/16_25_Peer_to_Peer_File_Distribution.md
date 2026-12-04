bên đăng ký (registrar) sẽ đảm bảo rằng một bản ghi loại NS và một bản ghi loại A được nhập vào các máy chủ TLD com. Cụ thể, đối với máy chủ có thẩm quyền chính của networkutopia.com, bên đăng ký sẽ chèn hai bản ghi tài nguyên sau vào hệ thống DNS:

`(networkutopia.com, dns1.networkutopia.com, NS)`  
`(dns1.networkutopia.com, 212.212.212.1, A)`

Bạn cũng cần đảm bảo rằng bản ghi tài nguyên loại A cho máy chủ Web `www.networkutopia.com` và bản ghi tài nguyên loại MX cho máy chủ thư `mail.networkutopia.com` được nhập vào các máy chủ DNS có thẩm quyền của bạn. (Cho đến gần đây, nội dung của mỗi máy chủ DNS được cấu hình tĩnh, ví dụ từ một tệp cấu hình do quản trị viên hệ thống tạo. Gần đây hơn, tùy chọn UPDATE đã được thêm vào giao thức DNS để cho phép dữ liệu được thêm hoặc xóa động khỏi cơ sở dữ liệu qua các thông điệp DNS. [RFC 2136] và [RFC 3007] quy định cập nhật động DNS.) Khi tất cả các bước này hoàn tất, mọi người sẽ có thể truy cập site Web của bạn và gửi thư điện tử tới nhân viên công ty bạn. Hãy kết thúc phần bàn về DNS bằng việc xác minh phát biểu này là đúng. Việc xác minh cũng giúp củng cố những gì ta đã học về DNS. Giả sử Alice ở Australia muốn xem trang Web `www.networkutopia.com`. Như đã bàn trước đó, host của cô ấy trước hết gửi một truy vấn DNS tới máy chủ DNS cục bộ của mình. Máy chủ DNS cục bộ sau đó liên hệ một máy chủ TLD com. (Máy chủ DNS cục bộ cũng phải liên hệ một máy chủ DNS gốc nếu địa chỉ của máy chủ TLD com chưa được lưu trong bộ nhớ đệm.) Máy chủ TLD này chứa các bản ghi tài nguyên loại NS và loại A liệt kê ở trên, vì bên đăng ký đã cho chèn các bản ghi tài nguyên này vào tất cả máy chủ TLD com. Máy chủ TLD com gửi phản hồi tới máy chủ DNS cục bộ của Alice, với phản hồi chứa hai bản ghi tài nguyên. Máy chủ DNS cục bộ sau đó gửi truy vấn DNS tới 212.212.212.1, hỏi bản ghi loại A tương ứng với `www.networkutopia.com`. Bản ghi này cung cấp địa chỉ IP của máy chủ Web mong muốn, chẳng hạn 212.212.71.4, mà máy chủ DNS cục bộ chuyển lại cho host của Alice. Trình duyệt của Alice giờ có thể khởi tạo kết nối TCP tới host 212.212.71.4 và gửi yêu cầu HTTP qua kết nối đó. Phù! Có nhiều việc diễn ra hơn những gì ta nhìn thấy khi lướt Web!

# 2.5 Phân phối tệp ngang hàng (peer-to-peer — P2P)

Các ứng dụng ta đã mô tả trong chương này cho tới đây — gồm Web, thư điện tử và DNS — đều dùng kiến trúc máy khách–máy chủ (client-server) với sự phụ thuộc đáng kể vào các máy chủ hạ tầng luôn bật. Nhắc lại từ Mục 2.1.1, với kiến trúc P2P (P2P architecture), có sự phụ thuộc tối thiểu (hoặc không có) vào các máy chủ hạ tầng luôn bật. Thay vào đó, các cặp host kết nối không liên tục, gọi là các **nút ngang hàng (peer)**, truyền thông trực tiếp với nhau. Các peer không thuộc sở hữu của nhà cung cấp dịch vụ, mà là các máy PC, máy tính xách tay và điện thoại thông minh do người dùng điều khiển.

Trong mục này, ta xét một ứng dụng P2P rất tự nhiên, cụ thể là phân phối một tệp lớn từ một máy chủ đơn lẻ tới một số lớn host (gọi là peer). Tệp có thể là phiên bản mới của hệ điều hành Linux, một bản vá phần mềm cho hệ điều hành hiện có, hoặc một tệp video MPEG. Trong phân phối tệp kiểu máy khách–máy chủ, máy chủ phải gửi một bản sao tệp tới mỗi peer — đặt gánh nặng khổng lồ lên máy chủ và tiêu tốn lượng lớn băng thông (bandwidth) máy chủ. Trong phân phối tệp P2P, mỗi peer có thể phân phối lại bất kỳ phần nào của tệp mà nó đã nhận cho bất kỳ peer nào khác, từ đó hỗ trợ máy chủ trong quá trình phân phối. Tính đến năm 2020, giao thức phân phối tệp P2P phổ biến nhất là BitTorrent. Ban đầu do Bram Cohen phát triển, hiện có nhiều máy khách BitTorrent độc lập khác nhau tuân thủ giao thức BitTorrent, tương tự như có một số máy khách trình duyệt Web tuân thủ giao thức HTTP. Trong tiểu mục này, ta trước hết xem xét khả năng tự mở rộng quy mô (self-scalability) của kiến trúc P2P trong bối cảnh phân phối tệp. Sau đó ta mô tả BitTorrent khá chi tiết, nêu bật các đặc tính và tính năng quan trọng nhất của nó.

### Khả năng tự mở rộng quy mô của kiến trúc P2P

Để so sánh kiến trúc máy khách–máy chủ với kiến trúc ngang hàng, và minh họa tính tự mở rộng quy mô vốn có của P2P, ta giờ xét một mô hình định lượng đơn giản để phân phối một tệp tới một tập peer cố định cho cả hai loại kiến trúc. Như Hình 2.22 cho thấy, máy chủ và các peer được nối vào Internet qua các liên kết truy cập.

![Hình 2.22](images/fig_2_22.png)

*Hình 2.22 ♦ Một bài toán phân phối tệp minh họa*

Nhãn trên hình: Internet; File: F; Server; \(u_s\); \(u_1\); \(u_2\); \(u_3\); \(d_1\); \(d_2\); \(d_3\); \(u_4\); \(u_5\); \(u_6\); \(d_4\); \(d_5\); \(d_6\); \(u_N\); \(d_N\).

Ký hiệu tốc độ tải lên (upload) của liên kết truy cập máy chủ là \(u_s\), tốc độ tải lên của liên kết truy cập của peer thứ \(i\) là \(u_i\), và tốc độ tải xuống (download) của liên kết truy cập peer thứ \(i\) là \(d_i\). Ký hiệu kích thước tệp cần phân phối (tính bằng bit) là \(F\) và số peer muốn có bản sao tệp là \(N\). **Thời gian phân phối (distribution time)** là thời gian để mọi \(N\) peer đều có được một bản sao tệp. Trong phân tích thời gian phân phối dưới đây, đối với cả kiến trúc máy khách–máy chủ và P2P, ta giả định đơn giản hóa (và thường chính xác [Akella 2003]) rằng lõi Internet có băng thông dồi dào, ngụ ý mọi nút thắt cổ chai đều ở mạng truy cập. Ta cũng giả sử máy chủ và các máy khách không tham gia ứng dụng mạng nào khác, nên toàn bộ băng thông truy cập tải lên và tải xuống của chúng có thể dành hết cho việc phân phối tệp này.

Ta trước hết xác định thời gian phân phối cho kiến trúc máy khách–máy chủ, ký hiệu \(D_{cs}\). Trong kiến trúc máy khách–máy chủ, không có peer nào hỗ trợ phân phối tệp. Ta rút ra các nhận xét sau:

- Máy chủ phải truyền một bản sao tệp tới mỗi trong số \(N\) peer. Vì vậy máy chủ phải truyền \(NF\) bit. Do tốc độ tải lên của máy chủ là \(u_s\), thời gian phân phối tệp phải ít nhất là \(NF/u_s\).

- Gọi \(d_{\min}\) là tốc độ tải xuống của peer có tốc độ tải xuống thấp nhất, tức \(d_{\min} = \min\{d_1, d_2, \ldots, d_N\}\). Peer có tốc độ tải xuống thấp nhất không thể nhận đủ \(F\) bit của tệp trong ít hơn \(F/d_{\min}\) giây. Vì vậy thời gian phân phối tối thiểu ít nhất là \(F/d_{\min}\).

Kết hợp hai nhận xét này, ta được

\[
D_{cs} \geq \max\left\{ \frac{NF}{u_s}, \frac{F}{d_{\min}} \right\}.
\]

Điều này cho một cận dưới của thời gian phân phối tối thiểu cho kiến trúc máy khách–máy chủ. Trong bài tập về nhà, bạn sẽ được yêu cầu chứng minh rằng máy chủ có thể lên lịch truyền sao cho cận dưới thực sự đạt được. Vì vậy hãy coi cận dưới trên là thời gian phân phối thực tế, tức

\[
D_{cs} = \max\left\{ \frac{NF}{u_s}, \frac{F}{d_{\min}} \right\} \tag{2.1}
\]

Ta thấy từ Phương trình (2.1) rằng khi \(N\) đủ lớn, thời gian phân phối máy khách–máy chủ được cho bởi \(NF/u_s\). Như vậy thời gian phân phối tăng tuyến tính theo số peer \(N\). Ví dụ, nếu số peer từ tuần này sang tuần sau tăng gấp nghìn lần từ một nghìn lên một triệu, thời gian cần để phân phối tệp tới tất cả peer tăng thêm 1.000 lần.

Giờ ta lặp lại phân tích tương tự cho kiến trúc P2P, trong đó mỗi peer có thể hỗ trợ máy chủ phân phối tệp. Cụ thể, khi một peer nhận được một phần dữ liệu tệp, nó có thể dùng dung lượng tải lên của mình để phân phối lại dữ liệu cho các peer khác. Tính thời gian phân phối cho kiến trúc P2P phức tạp hơn kiến trúc máy khách–máy chủ, vì thời gian phân phối phụ thuộc cách mỗi peer phân phối các phần tệp cho peer khác. Tuy nhiên, có thể thu được một biểu thức đơn giản cho thời gian phân phối tối thiểu [Kumar 2006]. Để làm điều đó, ta trước hết rút ra các nhận xét sau:

- Lúc bắt đầu phân phối, chỉ máy chủ có tệp. Để đưa tệp này vào cộng đồng các peer, máy chủ phải gửi mỗi bit của tệp ít nhất một lần qua liên kết truy cập của nó. Vì vậy thời gian phân phối tối thiểu ít nhất là \(F/u_s\). (Khác với sơ đồ máy khách–máy chủ, một bit máy chủ gửi một lần có thể không cần máy chủ gửi lại, vì các peer có thể phân phối lại bit giữa chúng.)

- Như với kiến trúc máy khách–máy chủ, peer có tốc độ tải xuống thấp nhất không thể nhận đủ \(F\) bit của tệp trong ít hơn \(F/d_{\min}\) giây. Vì vậy thời gian phân phối tối thiểu ít nhất là \(F/d_{\min}\).

- Cuối cùng, lưu ý rằng tổng dung lượng tải lên của cả hệ thống bằng tốc độ tải lên của máy chủ cộng tốc độ tải lên của từng peer riêng lẻ, tức \(u_{\text{total}} = u_s + u_1 + \cdots + u_N\). Hệ thống phải giao (tải lên) \(F\) bit cho mỗi trong \(N\) peer, tức giao tổng cộng \(NF\) bit. Việc này không thể làm nhanh hơn tốc độ \(u_{\text{total}}\). Vì vậy thời gian phân phối tối thiểu cũng ít nhất là \(NF/(u_s + u_1 + \cdots + u_N)\). Kết hợp ba nhận xét này, ta được thời gian phân phối tối thiểu cho P2P, ký hiệu \(D_{P2P}\):

\[
D_{P2P} \geq \max\left\{ \frac{F}{u_s}, \frac{F}{d_{\min}}, \frac{NF}{u_s + \sum_{i=1}^{N} u_i} \right\} \tag{2.2}
\]

Phương trình (2.2) cho cận dưới của thời gian phân phối tối thiểu cho kiến trúc P2P. Hóa ra nếu ta tưởng tượng mỗi peer có thể phân phối lại một bit ngay khi nhận được bit đó, thì có một sơ đồ phân phối lại thực sự đạt cận dưới này [Kumar 2006]. (Ta sẽ chứng minh một trường hợp đặc biệt của kết quả này trong bài tập về nhà.) Trên thực tế, khi các khối (chunk) của tệp được phân phối lại thay vì từng bit riêng lẻ, Phương trình (2.2) là xấp xỉ tốt của thời gian phân phối tối thiểu thực tế. Vì vậy hãy coi cận dưới do Phương trình (2.2) cung cấp là thời gian phân phối tối thiểu thực tế, tức

\[
D_{P2P} = \max\left\{ \frac{F}{u_s}, \frac{F}{d_{\min}}, \frac{NF}{u_s + \sum_{i=1}^{N} u_i} \right\} \tag{2.3}
\]

Hình 2.23 so sánh thời gian phân phối tối thiểu cho kiến trúc máy khách–máy chủ và P2P, giả sử mọi peer có cùng tốc độ tải lên \(u\). Trong Hình 2.23, ta đặt \(F/u = 1\) giờ, \(u_s = 10u\), và \(d_{\min} \geq u_s\). Như vậy một peer có thể truyền toàn bộ tệp trong một giờ, tốc độ truyền của máy chủ gấp 10 lần tốc độ tải lên của peer, và (để đơn giản) tốc độ tải xuống của peer được đặt đủ lớn để không ảnh hưởng. Ta thấy từ Hình 2.23 rằng với kiến trúc máy khách–máy chủ, thời gian phân phối tăng tuyến tính và không giới hạn khi số peer tăng. Tuy nhiên, với kiến trúc P2P, thời gian phân phối tối thiểu không chỉ luôn nhỏ hơn thời gian phân phối của kiến trúc máy khách–máy chủ; nó còn nhỏ hơn một giờ với mọi số peer \(N\). Vì vậy các ứng dụng mang kiến trúc P2P có thể tự mở rộng quy mô. Khả năng mở rộng này là hệ quả trực tiếp của việc các peer vừa là bên phân phối lại vừa là bên tiêu thụ bit.

![Hình 2.23](images/fig_2_23.png)

*Hình 2.23 ♦ Thời gian phân phối cho kiến trúc P2P và máy khách–máy chủ*

Nhãn trên hình: \(N\); Thời gian phân phối tối thiểu; Máy khách–máy chủ (Client-Server); P2P.

### BitTorrent

BitTorrent là một giao thức P2P phổ biến để phân phối tệp [Chao 2011]. Trong thuật ngữ BitTorrent, tập hợp tất cả các peer tham gia phân phối một tệp cụ thể được gọi là một **torrent**. Các peer trong một torrent tải xuống các **khối dữ liệu (chunk)** cùng kích thước từ nhau, với kích thước chunk điển hình là 256 KByte. Khi một peer mới gia nhập torrent, ban đầu nó không có chunk nào. Theo thời gian nó tích lũy ngày càng nhiều chunk. Trong khi tải chunk xuống, nó cũng tải chunk lên cho peer khác. Một khi peer đã có toàn bộ tệp, nó có thể (ích kỷ) rời torrent, hoặc (vị tha) ở lại torrent và tiếp tục tải chunk lên cho peer khác. Bất kỳ peer nào cũng có thể rời torrent bất cứ lúc nào khi chỉ có một tập con chunk, và sau đó gia nhập lại torrent.

Giờ ta xem kỹ hơn cách BitTorrent vận hành. Vì BitTorrent là giao thức và hệ thống khá phức tạp, ta chỉ mô tả các cơ chế quan trọng nhất, lướt qua một số chi tiết; điều này giúp ta thấy rừng qua cây. Mỗi torrent có một nút hạ tầng gọi là **bộ theo dõi (tracker)**. Khi một peer gia nhập torrent, nó đăng ký với tracker và định kỳ báo tracker rằng nó vẫn còn trong torrent. Như vậy tracker theo dõi các peer đang tham gia torrent. Một torrent cụ thể có thể có ít hơn mười hoặc hơn một nghìn peer tham gia tại bất kỳ thời điểm nào. Như Hình 2.24 cho thấy, khi một peer mới, Alice, gia nhập torrent, tracker chọn ngẫu nhiên một tập con peer (để cụ thể, giả sử 50) từ tập các peer đang tham gia, và gửi địa chỉ IP của 50 peer này cho Alice. Có danh sách peer này, Alice cố thiết lập kết nối TCP đồng thời với tất cả peer trên danh sách. Ta gọi tất cả peer mà Alice thiết lập thành công kết nối TCP là các **peer láng giềng (neighboring peers)**. (Trong Hình 2.24, Alice được vẽ chỉ có ba peer láng giềng. Thông thường cô ấy sẽ có nhiều hơn đáng kể.) Theo thời gian, một số peer này có thể rời đi và peer khác (ngoài 50 ban đầu) có thể cố thiết lập kết nối TCP với Alice. Vì vậy tập peer láng giềng của một peer sẽ biến động theo thời gian.

![Hình 2.24](images/fig_2_24.png)

*Hình 2.24 ♦ Phân phối tệp với BitTorrent*

Nhãn trên hình: Tracker; Trading chunks; Peer; Obtain list of peers; Alice.

Tại mỗi thời điểm, mỗi peer sẽ có một tập con chunk của tệp, với các peer khác nhau có tập con khác nhau. Định kỳ, Alice sẽ hỏi mỗi peer láng giềng (qua các kết nối TCP) danh sách chunk mà chúng có. Nếu Alice có \(L\) láng giềng khác nhau, cô ấy sẽ nhận \(L\) danh sách chunk. Với kiến thức này, Alice sẽ phát yêu cầu (cũng qua kết nối TCP) các chunk mà hiện cô ấy chưa có. Vì vậy tại mỗi thời điểm, Alice sẽ có một tập con chunk và biết peer láng giềng nào có chunk nào. Với thông tin này, Alice phải đưa ra hai quyết định quan trọng. Thứ nhất, cô ấy nên yêu cầu chunk nào trước từ láng giềng? Thứ hai, cô ấy nên gửi chunk được yêu cầu cho láng giềng nào? Khi quyết định chunk cần yêu cầu, Alice dùng kỹ thuật gọi là **hiếm nhất trước (rarest first)**. Ý tưởng là xác định, trong số các chunk cô ấy chưa có, những chunk hiếm nhất trong các láng giềng (tức chunk có ít bản sao lặp lại nhất trong các láng giềng) rồi yêu cầu các chunk hiếm đó trước. Như vậy các chunk hiếm được phân phối lại nhanh hơn, nhằm (xấp xỉ) cân bằng số bản sao của mỗi chunk trong torrent. Để quyết định yêu cầu nào cô ấy đáp lại, BitTorrent dùng một thuật toán trao đổi khéo léo. Ý tưởng cơ bản là Alice ưu tiên các láng giềng đang cung cấp dữ liệu cho cô ấy ở tốc độ cao nhất. Cụ thể, với mỗi láng giềng, Alice liên tục đo tốc độ nhận bit và xác định bốn peer đang cấp bit cho cô ấy ở tốc độ cao nhất. Cô ấy đáp lại bằng cách gửi chunk cho đúng bốn peer này. Cứ 10 giây, cô ấy tính lại tốc độ và có thể sửa tập bốn peer. Trong thuật ngữ BitTorrent, bốn peer này được nói là **được bỏ nghẽn (unchoked)**. Quan trọng là, cứ 30 giây, cô ấy cũng chọn thêm một láng giềng ngẫu nhiên và gửi chunk cho láng giềng đó. Gọi peer được chọn ngẫu nhiên là Bob. Trong thuật ngữ BitTorrent, Bob được nói là **được bỏ nghẽn lạc quan (optimistically unchoked)**. Vì Alice đang gửi dữ liệu cho Bob, cô ấy có thể trở thành một trong bốn bên tải lên hàng đầu của Bob, khi đó Bob sẽ bắt đầu gửi dữ liệu cho Alice. Nếu tốc độ Bob gửi dữ liệu cho Alice đủ cao, Bob có thể trở thành một trong bốn bên tải lên hàng đầu của Alice. Nói cách khác, cứ 30 giây, Alice sẽ chọn ngẫu nhiên một đối tác trao đổi mới và bắt đầu trao đổi với đối tác đó. Nếu hai peer hài lòng với việc trao đổi, chúng sẽ đưa nhau vào danh sách bốn hàng đầu và tiếp tục trao đổi với nhau cho đến khi một peer tìm được đối tác tốt hơn. Hiệu ứng là các peer có khả năng tải lên ở tốc độ tương thích có xu hướng tìm thấy nhau. Việc chọn láng giềng ngẫu nhiên cũng cho phép peer mới nhận chunk để có thứ để trao đổi. Tất cả peer láng giềng khác ngoài năm peer này (bốn peer “hàng đầu” và một peer thăm dò) đều bị **nghẽn (choked)**, tức không nhận chunk nào từ Alice.

BitTorrent có nhiều cơ chế thú vị không được bàn ở đây, gồm piece (mini-chunk), pipelining, chọn ngẫu nhiên lần đầu (random first selection), chế độ endgame, và anti-snubbing [Cohen 2003]. Cơ chế khuyến khích trao đổi vừa mô tả thường được gọi là **có qua có lại (tit-for-tat)** [Cohen 2003]. Đã chứng minh rằng sơ đồ khuyến khích này có thể bị lách [Liogkas 2006; Locher 2006; Piatek 2008]. Dù vậy, hệ sinh thái BitTorrent cực kỳ thành công, với hàng triệu peer đồng thời đang chia sẻ tệp trong