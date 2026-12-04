Kiểm soát tắc nghẽn của QUIC dựa trên TCP NewReno [RFC 6582], một chỉnh sửa nhẹ so với giao thức TCP Reno ta đã học ở Mục 3.7.1. Bản nháp đặc tả QUIC [QUIC-recovery 2020] ghi: “Người đọc quen với phát hiện mất gói và kiểm soát tắc nghẽn của TCP sẽ thấy ở đây các thuật toán song song với các thuật toán TCP đã quen thuộc.” Vì ta đã nghiên cứu kỹ kiểm soát tắc nghẽn TCP ở Mục 3.7.1, ta sẽ rất thuận tay khi đọc chi tiết đặc tả nháp về thuật toán kiểm soát tắc nghẽn của QUIC!

Kết lại, đáng nhấn mạnh một lần nữa rằng QUIC là giao thức tầng ứng dụng cung cấp truyền dữ liệu đáng tin cậy, có kiểm soát tắc nghẽn giữa hai điểm cuối. Tác giả QUIC [Langley 2017] nhấn mạnh điều này có nghĩa thay đổi QUIC có thể được thực hiện ở “thang thời gian cập nhật ứng dụng,” tức nhanh hơn nhiều so với thang cập nhật TCP hay UDP.

# 3.9 Tóm tắt

Chúng ta bắt đầu chương này bằng việc nghiên cứu các dịch vụ mà giao thức tầng vận chuyển có thể cung cấp cho ứng dụng mạng. Ở một cực, giao thức tầng vận chuyển có thể rất đơn giản và cung cấp dịch vụ tối giản cho ứng dụng, chỉ cung cấp chức năng dồn kênh/phân kênh (multiplexing/demultiplexing) cho các tiến trình giao tiếp. Giao thức UDP của Internet là ví dụ về giao thức tầng vận chuyển tối giản như vậy.

![Hình 3.59](images/fig_3_59.png)

*Hình 3.59 ♦ (a) HTTP/1.1: máy khách và máy chủ dùng một kết nối, dùng mã hóa TLS tầng ứng dụng trên truyền dữ liệu đáng tin cậy (RDT) và kiểm soát tắc nghẽn (CC) của TCP (b) HTTP/3: máy khách và máy chủ đa luồng dùng mã hóa, truyền dữ liệu đáng tin cậy và kiểm soát tắc nghẽn của QUIC trên dịch vụ datagram không tin cậy của UDP*

Nhãn trên hình (tóm tắt): UDP; TCP; TLS; HTTP request; QUIC congestion control; QUIC encryption; QUIC RDT; HTTP/3; Tầng vận chuyển (Transport); Tầng ứng dụng (Application); a. HTTP 1.1; b. HTTP/3.

Ở cực kia, giao thức tầng vận chuyển có thể cung cấp nhiều đảm bảo cho ứng dụng, như giao dữ liệu đáng tin cậy, đảm bảo độ trễ (latency) và đảm bảo băng thông (bandwidth). Tuy nhiên, các dịch vụ giao thức vận chuyển có thể cung cấp thường bị ràng buộc bởi mô hình dịch vụ của giao thức tầng mạng bên dưới. Nếu giao thức tầng mạng không thể đảm bảo độ trễ hay băng thông cho các phân đoạn tầng vận chuyển, thì giao thức tầng vận chuyển không thể đảm bảo độ trễ hay băng thông cho các thông điệp gửi giữa các tiến trình. Ta đã học ở Mục 3.4 rằng giao thức tầng vận chuyển có thể cung cấp truyền dữ liệu đáng tin cậy ngay cả khi tầng mạng bên dưới không tin cậy. Ta thấy cung cấp truyền dữ liệu đáng tin cậy có nhiều điểm tinh tế, nhưng nhiệm vụ có thể hoàn thành bằng cách kết hợp cẩn thận xác nhận, bộ đếm thời gian (timer), truyền lại và số thứ tự. Dù ta đã đề cập truyền dữ liệu đáng tin cậy trong chương này, ta nên nhớ truyền dữ liệu đáng tin cậy có thể được cung cấp bởi giao thức tầng liên kết, tầng mạng, tầng vận chuyển hoặc tầng ứng dụng. Bất kỳ tầng nào trong bốn tầng trên của ngăn xếp giao thức đều có thể triển khai xác nhận, timer, truyền lại và số thứ tự và cung cấp truyền dữ liệu đáng tin cậy cho tầng phía trên. Thực tế, qua nhiều năm, kỹ sư và nhà khoa học máy tính đã độc lập thiết kế và triển khai giao thức tầng liên kết, mạng, vận chuyển và ứng dụng cung cấp truyền dữ liệu đáng tin cậy (dù nhiều giao thức đó đã âm thầm biến mất). Ở Mục 3.5, ta xem xét kỹ TCP, giao thức tầng vận chuyển hướng kết nối, đáng tin cậy của Internet. Ta học TCP phức tạp, gồm quản lý kết nối, kiểm soát luồng và ước lượng thời gian vòng (round-trip time), cùng truyền dữ liệu đáng tin cậy. Thực tế TCP còn phức tạp hơn mô tả của ta—ta cố ý không bàn nhiều bản vá, sửa lỗi và cải tiến TCP được triển khai rộng trong các phiên bản TCP khác nhau. Tuy nhiên, toàn bộ độ phức tạp ấy bị che giấu với ứng dụng mạng. Nếu máy khách trên một host muốn gửi dữ liệu đáng tin cậy tới máy chủ trên host khác, nó chỉ mở socket TCP tới máy chủ và đẩy dữ liệu vào socket đó. Ứng dụng máy khách–máy chủ hoàn toàn không hay biết sự phức tạp của TCP. Ở Mục 3.6, ta xem kiểm soát tắc nghẽn từ góc nhìn rộng, và ở Mục 3.7 ta cho thấy TCP triển khai kiểm soát tắc nghẽn thế nào. Ta học kiểm soát tắc nghẽn là bắt buộc cho sức khỏe mạng. Không có kiểm soát tắc nghẽn, mạng dễ bị kẹt, với rất ít hoặc không có dữ liệu được vận chuyển đầu cuối–đầu cuối. Ở Mục 3.7, ta học TCP cổ điển triển khai cơ chế kiểm soát tắc nghẽn đầu cuối–đầu cuối: tăng tốc độ truyền theo cộng (additively increase) khi đường đi kết nối TCP được coi là không tắc nghẽn, và giảm theo nhân (multiplicatively decrease) khi xảy ra mất gói. Cơ chế này cũng cố gắng cho mỗi kết nối TCP đi qua liên kết tắc nghẽn một phần băng thông bằng nhau trên liên kết. Ta cũng nghiên cứu vài biến thể kiểm soát tắc nghẽn TCP mới hơn cố gắng xác định tốc độ gửi của TCP nhanh hơn TCP cổ điển, dùng cách tiếp cận dựa trên độ trễ hoặc thông báo tắc nghẽn tường minh từ mạng (explicit congestion notification) thay vì cách dựa trên mất gói để xác định tốc độ gửi TCP. Ta cũng xem xét khá sâu tác động của thiết lập kết nối TCP và khởi động chậm lên độ trễ. Ta quan sát trong nhiều kịch bản quan trọng, thiết lập kết nối và khởi động chậm đóng góp đáng kể vào độ trễ đầu cuối–đầu cuối. Ta nhấn mạnh một lần nữa: dù kiểm soát tắc nghẽn TCP đã tiến hóa qua nhiều năm, đây vẫn là lĩnh vực nghiên cứu sôi động và có lẽ sẽ tiếp tục tiến hóa trong các năm tới. Để kết thúc chương, ở Mục 3.8 ta nghiên cứu các phát triển gần đây khi triển khai nhiều chức năng tầng vận chuyển—truyền dữ liệu đáng tin cậy, kiểm soát tắc nghẽn, thiết lập kết nối, v.v.—ở tầng ứng dụng bằng giao thức QUIC. Ở Chương 1, ta nói mạng máy tính có thể chia thành “biên mạng” và “ lõi mạng.” Biên mạng bao trùm mọi việc xảy ra trong hệ thống đầu cuối. Sau khi đã qua tầng ứng dụng và tầng vận chuyển, phần bàn về biên mạng của ta đã hoàn tất. Đã đến lúc khám phá lõi mạng! Hành trình bắt đầu ở hai chương tới, khi ta học tầng mạng, và tiếp tục sang Chương 6 khi ta học tầng liên kết.

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 3

#### Mục 3.1–3.3

**R1.** Giả sử tầng mạng cung cấp dịch vụ sau. Tầng mạng tại host nguồn nhận một phân đoạn kích thước tối đa 1.200 byte và địa chỉ host đích từ tầng vận chuyển. Tầng mạng sau đó đảm bảo giao phân đoạn tới tầng vận chuyển tại host đích. Giả sử nhiều tiến trình ứng dụng mạng có thể chạy tại host đích.

a. Thiết kế giao thức tầng vận chuyển đơn giản nhất có thể để đưa dữ liệu ứng dụng tới đúng tiến trình tại host đích. Giả sử hệ điều hành tại host đích gán số cổng 4 byte cho mỗi tiến trình ứng dụng đang chạy.

b. Sửa giao thức này để cung cấp “địa chỉ trả lời” cho tiến trình đích.

c. Trong các giao thức của bạn, tầng vận chuyển có “phải làm gì” ở lõi mạng không?

**R2.** Xét một hành tinh mà mọi người thuộc gia đình sáu người, mỗi gia đình sống nhà riêng, mỗi nhà có địa chỉ duy nhất, và mỗi người trong nhà có tên duy nhất. Giả sử hành tinh có dịch vụ bưu chính giao thư từ nhà nguồn tới nhà đích. Dịch vụ bưu chính yêu cầu (1) thư nằm trong phong bì, và (2) địa chỉ nhà đích (không gì khác) ghi rõ trên phong bì. Giả sử mỗi gia đình có thành viên đại diện thu và phát thư cho các thành viên khác. Thư không nhất thiết ghi rõ người nhận.

a. Dựa trên lời giải Bài R1 ở trên, mô tả giao thức đại diện có thể dùng để giao thư từ người gửi tới người nhận trong gia đình.

b. Trong giao thức của bạn, dịch vụ bưu chính có bao giờ phải mở phong bì và đọc thư để cung cấp dịch vụ không?

**R3.** Xét kết nối TCP giữa Host A và Host B. Giả sử các phân đoạn TCP đi từ Host A tới Host B có cổng nguồn \(x\) và cổng đích \(y\). Cổng nguồn và cổng đích của các phân đoạn đi từ Host B tới Host A là gì?

**R4.** Giải thích vì sao nhà phát triển ứng dụng có thể chọn chạy ứng dụng trên UDP thay vì TCP.

**R5.** Vì sao lưu lượng thoại và video trên Internet ngày nay thường được gửi qua TCP chứ không phải UDP? (Gợi ý: Câu trả lời mong đợi không liên quan cơ chế kiểm soát tắc nghẽn của TCP.)

**R6.** Ứng dụng có thể được truyền dữ liệu đáng tin cậy dù chạy trên UDP không? Nếu có, bằng cách nào?

**R7.** Giả sử một tiến trình tại Host C có socket UDP với cổng 6789. Giả sử cả Host A và Host B đều gửi một phân đoạn UDP tới Host C với cổng đích 6789. Cả hai phân đoạn có được chuyển tới cùng một socket tại Host C không? Nếu có, tiến trình tại Host C biết hai phân đoạn đến từ hai host khác nhau bằng cách nào?

**R8.** Giả sử máy chủ Web chạy trên Host C cổng 80. Giả sử máy chủ này dùng kết nối bền vững (persistent connection) và hiện nhận yêu cầu từ hai Host khác nhau A và B. Mọi yêu cầu có đi qua cùng một socket tại Host C không? Nếu qua socket khác nhau, cả hai socket có cổng 80 không? Thảo luận và giải thích.

#### Mục 3.4

**R9.** Trong các giao thức rdt của ta, vì sao cần đưa vào số thứ tự?

**R10.** Trong các giao thức rdt của ta, vì sao cần đưa vào timer?

**R11.** Giả sử độ trễ vòng giữa bên gửi và bên nhận không đổi và bên gửi biết. Timer có còn cần thiết trong giao thức rdt 3.0, giả sử gói tin có thể mất? Giải thích.

**R12.** Truy cập hoạt hình tương tác Go-Back-N trên trang Web đồng hành.

a. Cho bên gửi gửi năm gói tin, rồi tạm dừng hoạt hình trước khi bất kỳ gói nào trong năm gói tới đích. Sau đó “giết” gói tin đầu và tiếp tục hoạt hình. Mô tả điều xảy ra.

b. Lặp thí nghiệm, lần này để gói đầu tới đích và “giết” xác nhận đầu tiên. Mô tả lại điều xảy ra.

c. Cuối cùng thử gửi sáu gói tin. Điều gì xảy ra?

**R13.** Lặp lại R12, nhưng với hoạt hình tương tác Selective Repeat. Selective Repeat và Go-Back-N khác nhau thế nào?

#### Mục 3.5

**R14.** Đúng hay sai?

a. Host A gửi Host B một tệp lớn qua kết nối TCP. Giả sử Host B không có dữ liệu gửi Host A. Host B sẽ không gửi xác nhận cho Host A vì Host B không thể “đè” (piggyback) xác nhận lên dữ liệu.

b. Kích thước rwnd của TCP không bao giờ thay đổi suốt thời gian kết nối.

c. Giả sử Host A gửi Host B một tệp lớn qua kết nối TCP. Số byte chưa được xác nhận mà A gửi không thể vượt kích thước bộ đệm nhận.

d. Giả sử Host A gửi tệp lớn tới Host B qua kết nối TCP. Nếu số thứ tự của một phân đoạn là \(m\), thì số thứ tự của phân đoạn kế tiếp nhất thiết là \(m + 1\).

e. Phân đoạn TCP có trường rwnd trong tiêu đề.

f. Giả sử SampleRTT cuối cùng trong kết nối TCP bằng 1 giây. Giá trị TimeoutInterval hiện tại của kết nối nhất thiết \(\geq 1\) giây.

g. Giả sử Host A gửi một phân đoạn với số thứ tự 38 và 4 byte dữ liệu qua kết nối TCP tới Host B. Trong cùng phân đoạn đó, số xác nhận nhất thiết là 42.

**R15.** Giả sử Host A gửi hai phân đoạn TCP liên tiếp tới Host B qua kết nối TCP. Phân đoạn đầu có số thứ tự 90; phân đoạn thứ hai có số thứ tự 110.

a. Có bao nhiêu byte dữ liệu trong phân đoạn đầu?

b. Giả sử phân đoạn đầu mất nhưng phân đoạn thứ hai tới B. Trong xác nhận Host B gửi Host A, số xác nhận là gì?

**R16.** Xét ví dụ Telnet ở Mục 3.5. Vài giây sau khi người dùng gõ chữ ‘C,’ người dùng gõ chữ ‘R.’ Sau khi gõ ‘R,’ có bao nhiêu phân đoạn được gửi, và số thứ tự cùng số xác nhận trong các phân đoạn là gì?

#### Mục 3.7

**R17.** Giả sử có hai kết nối TCP trên cùng một liên kết nút cổ chai tốc độ \(R\) bps. Cả hai kết nối đều có tệp rất lớn cần gửi (cùng hướng qua liên kết nút cổ chai). Việc truyền tệp bắt đầu cùng lúc. TCP muốn cho mỗi kết nối tốc độ truyền bao nhiêu?

**R18.** Đúng hay sai? Xét kiểm soát tắc nghẽn trong TCP. Khi timer tại bên gửi hết hạn, giá trị ssthresh được đặt bằng một nửa giá trị trước đó.

**R19.** Trong thảo luận về tách TCP (TCP splitting) ở khung lề Mục 3.7, ta cho rằng thời gian phản hồi với tách TCP xấp xỉ \(4 \times \mathrm{RTT}_{\mathrm{FE}} + \mathrm{RTT}_{\mathrm{BE}} + \text{thời gian xử lý}\). Chứng minh nhận định này.

### Bài tập

**P1.** Giả sử Client A khởi tạo phiên Telnet với Server S. Gần cùng lúc, Client B cũng khởi tạo phiên Telnet với Server S. Đưa ra các cổng nguồn và cổng đích có thể cho

a. Các phân đoạn gửi từ A tới S.

b. Các phân đoạn gửi từ B tới S.

c. Các phân đoạn gửi từ S tới A.

d. Các phân đoạn gửi từ S tới B.

e. Nếu A và B là host khác nhau, cổng nguồn trong phân đoạn từ A tới S có thể trùng cổng nguồn từ B tới S không?

f. Còn nếu cùng một host?

**P2.** Xét Hình 3.5. Giá trị cổng nguồn và cổng đích trong các phân đoạn chảy từ máy chủ về các tiến trình máy khách là gì? Địa chỉ IP trong các datagram tầng mạng mang các phân đoạn tầng vận chuyển là gì?

**P3.** UDP và TCP dùng bù 1 (1's complement) cho checksum. Giả sử bạn có ba byte 8 bit sau: `01010011`, `01100110`, `01110100`. Bù 1 của tổng các byte 8 bit này là gì? (Lưu ý: dù UDP và TCP dùng từ 16 bit khi tính checksum, trong bài này bạn được yêu cầu xét tổng 8 bit.) Trình bày đầy đủ. Vì sao UDP lấy bù 1 của tổng, tức vì sao không dùng trực tiếp tổng? Với sơ đồ bù 1, bên nhận phát hiện lỗi thế nào? Có thể lỗi 1 bit không bị phát hiện không? Còn lỗi 2 bit?

**P4.**

a. Giả sử bạn có hai byte sau: `01011100` và `01100101`. Bù 1 của tổng hai byte này là gì?

b. Giả sử bạn có hai byte sau: `11011010` và `01100101`. Bù 1 của tổng hai byte này là gì?

c. Với các byte ở phần (a), cho ví dụ một bit bị lật trong mỗi byte nhưng bù 1 vẫn không đổi.

**P5.** Giả sử bên nhận UDP tính checksum Internet cho phân đoạn UDP nhận được và thấy khớp giá trị trong trường checksum. Bên nhận có thể chắc chắn tuyệt đối không có lỗi bit không? Giải thích.

**P6.** Xét động lực sửa giao thức rdt2.1. Chứng minh bên nhận ở Hình 3.60, khi vận hành với bên gửi ở Hình 3.11, có thể khiến bên gửi và bên nhận rơi vào trạng thái deadlock, mỗi bên chờ sự kiện không bao giờ xảy ra.

```
Wait for 0 from below rdt_rcv(rcvpkt) && (corrupt(rcvpkt)|| has_seq0(rcvpkt)))

compute chksum make_pkt(sndpkt,NAK,chksum) udt_send(sndpkt) rdt_rcv(rcvpkt) && (corrupt(rcvpkt)|| has_seq1(rcvpkt)))

compute chksum make_pkt(sndpkt,NAK,chksum) udt_send(sndpkt) rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && has_seq1(rcvpkt)

extract(rcvpkt,data) deliver_data(data) compute chksum make_pkt(sendpkt,ACK,chksum) udt_send(sndpkt) rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && has_seq0(rcvpkt)

extract(rcvpkt,data) deliver_data(data) compute chksum make_pkt(sendpkt,ACK,chksum) udt_send(sndpkt)

Wait for 1 from below
```

![Hình 3.60](images/fig_3_60.png)

*Hình 3.60 ♦ Bên nhận sai cho giao thức rdt 2.1*

**P7.** Trong giao thức rdt3.0, các gói ACK từ bên nhận tới bên gửi không có số thứ tự (dù có trường ACK chứa số thứ tự của gói tin được xác nhận). Vì sao các gói ACK của ta không cần số thứ tự?

**P8.** Vẽ FSM cho phía bên nhận của giao thức rdt3.0.

**P9.** Cho trace vận hành giao thức rdt3.0 khi gói dữ liệu và gói xác nhận bị hỏng. Trace của bạn nên tương tự trace dùng ở Hình 3.16.

**P10.** Xét kênh có thể mất gói nhưng có độ trễ tối đa đã biết. Sửa giao thức rdt2.1 để có timeout bên gửi và truyền lại. Lập luận không chính thức vì sao giao thức của bạn có thể giao tiếp đúng trên kênh này.

**P11.** Xét bên nhận rdt2.2 ở Hình 3.14 và việc tạo gói tin mới trong chuyển tiếp tự (tức chuyển từ trạng thái quay lại chính nó) trong các trạng thái Wait-for-0-from-below và Wait-for-1-from-below: `sndpkt=make_pkt(ACK,1,checksum)` và `sndpkt=make_pkt(ACK,0,checksum)`. Giao thức có hoạt động đúng nếu hành động này bị bỏ khỏi chuyển tiếp tự ở trạng thái Wait-for-1-from-below không? Chứng minh câu trả lời. Còn nếu sự kiện này bị bỏ khỏi chuyển tiếp tự ở Wait-for-0-from-below thì sao? [Gợi ý: Trường hợp sau, xét điều gì xảy ra nếu gói đầu tiên từ bên gửi tới bên nhận bị hỏng.]

**P12.** Phía bên gửi rdt3.0 đơn giản bỏ qua (không hành động) mọi gói nhận được đang lỗi hoặc có giá trị sai trong trường acknum của gói xác nhận. Giả sử trong trường hợp đó rdt3.0 chỉ truyền lại gói dữ liệu hiện tại. Giao thức có còn hoạt động không? [Gợi ý: Xét chỉ có lỗi bit; không mất gói nhưng có thể timeout sớm. Xét gói thứ \(n\) được gửi bao nhiêu lần khi \(n \to \infty\).]

**P13.** Xét giao thức rdt 3.0. Vẽ sơ đồ chứng minh nếu kết nối mạng giữa bên gửi và bên nhận có thể sắp xếp lại thông điệp (tức hai thông điệp truyền trong môi trường giữa bên gửi và bên nhận có thể bị đảo thứ tự), thì giao thức bit luân phiên (alternating-bit protocol) sẽ không hoạt động đúng (chỉ rõ theo nghĩa nào nó không đúng). Sơ đồ có bên gửi bên trái, bên nhận bên phải, trục thời gian chạy xuống, thể hiện trao đổi thông điệp dữ liệu (D) và xác nhận (A). Chỉ rõ số thứ tự gắn với mọi phân đoạn dữ liệu hoặc xác nhận.

**P14.** Xét giao thức truyền dữ liệu đáng tin cậy chỉ dùng xác nhận âm (negative acknowledgments). Giả sử bên gửi chỉ gửi dữ liệu thưa thớt. Giao thức chỉ NAK có được ưa hơn giao thức dùng ACK không? Vì sao? Giả sử bên gửi có nhiều dữ liệu cần gửi và kết nối đầu cuối–đầu cuối ít mất gói. Trong trường hợp thứ hai, giao thức chỉ NAK có được ưa hơn không? Vì sao?

**P15.** Xét ví dụ xuyên lục địa ở Hình 3.17. Cửa sổ phải lớn cỡ nào để mức sử dụng kênh lớn hơn 98 phần trăm? Giả sử kích thước một gói tin là 1.500 byte, gồm cả tiêu đề và dữ liệu.

**P16.** Giả sử một ứng dụng dùng rdt 3.0 làm giao thức tầng vận chuyển. Vì giao thức dừng–chờ có mức sử dụng kênh rất thấp (như ví dụ xuyên lục địa), nhà thiết kế ứng dụng cho phép bên nhận tiếp tục gửi lại một số (nhiều hơn hai) ACK 0 và ACK 1 luân phiên ngay cả khi dữ liệu tương ứng chưa tới bên nhận. Thiết kế ứng dụng này có tăng mức sử dụng kênh không? Vì sao? Có vấn đề tiềm ẩn với cách tiếp cận này không? Giải thích.

**P17.** Xét hai thực thể mạng A và B, nối bằng kênh hai chiều hoàn hảo (mọi thông điệp gửi được nhận đúng; kênh không hỏng, không mất, không sắp xếp lại gói tin). A và B phải giao thông điệp dữ liệu cho nhau theo cách luân phiên: trước hết A giao thông điệp cho B, rồi B giao cho A, rồi A giao cho B, v.v. Nếu thực thể đang ở trạng thái không được phép gửi thông điệp sang phía kia, và có sự kiện như lời gọi `rdt_send(data)` từ trên cố gắng đưa dữ liệu xuống để truyền sang phía kia, lời gọi này có thể đơn giản bị bỏ qua bằng `rdt_unable_to_send(data)`, báo tầng cao hơn hiện không thể gửi dữ liệu. [Lưu ý: Giả định đơn giản hóa này để bạn không phải lo đệm dữ liệu.] Vẽ đặc tả FSM cho giao thức này (một FSM cho A, một cho B!). Lưu ý: không cần cơ chế độ tin cậy ở đây; điểm chính là tạo đặc tả FSM phản ánh hành vi đồng bộ của hai thực thể. Dùng các sự kiện và hành động sau, cùng nghĩa như rdt1.0 ở Hình 3.9: `rdt_send(data)`, `packet = make_pkt(data)`, `udt_send(packet)`, `rdt_rcv(packet)`, `extract(packet,data)`, `deliver_data(data)`. Đảm bảo giao thức phản ánh luân phiên nghiêm ngặt giữa A và B. Chỉ rõ trạng thái ban đầu của A và B.

**P18.** Trong giao thức SR tổng quát ta học ở Mục 3.4.4, bên gửi truyền thông điệp ngay khi sẵn sàng (nếu nằm trong cửa sổ) mà không chờ xác nhận. Giả sử ta muốn giao thức SR gửi thông điệp hai cái một lần: bên gửi gửi một cặp thông điệp và chỉ gửi cặp kế tiếp khi biết cả hai thông điệp trong cặp đầu đã được nhận đúng. Giả sử kênh có thể mất thông điệp nhưng không hỏng hay sắp xếp lại. Thiết kế giao thức điều khiển lỗi cho truyền tin cậy một chiều. Cho mô tả FSM bên gửi và bên nhận. Mô tả định dạng gói tin giữa bên gửi và bên nhận. Nếu dùng lời gọi thủ tục ngoài Mục 3.4 (ví dụ `udt_send()`, `start_timer()`, `rdt_rcv()`, v.v.), nêu rõ hành động. Cho ví dụ (trace thời gian bên gửi và bên nhận) thể hiện giao thức phục hồi sau gói mất.

**P19.** Xét kịch bản Host A muốn đồng thời gửi gói tin tới Host B và Host C. A nối B và C qua kênh quảng bá—gói A gửi được kênh mang tới cả B và C. Giả sử kênh quảng bá nối A, B và C có thể độc lập mất và hỏng gói (ví dụ gói từ A có thể B nhận đúng nhưng C không). Thiết kế giao thức điều khiển lỗi kiểu dừng–chờ để truyền tin cậy gói từ A tới B và C, sao cho A không nhận dữ liệu mới từ tầng trên cho đến khi biết cả B và C đã nhận đúng gói hiện tại. Cho mô tả FSM của A và C. [Gợi ý: FSM của B về cơ bản giống C.] Cho mô tả định dạng gói tin dùng.

**P20.** Xét kịch bản Host A và Host B muốn gửi thông điệp tới Host C. A và C nối bằng kênh có thể mất và hỏng (không sắp xếp lại) thông điệp. B và C nối bằng kênh khác (độc lập với kênh A–C) cùng tính chất. Tầng vận chuyển tại Host C phải luân phiên giao thông điệp từ A và B lên tầng trên (trước hết dữ liệu từ gói A, rồi từ gói B, v.v.). Thiết kế giao thức điều khiển lỗi kiểu dừng–chờ để truyền tin cậy gói từ A và B tới C với giao luân phiên như trên. Cho mô tả FSM của A và C. [Gợi ý: FSM của B về cơ bản giống A.] Cho mô tả định dạng gói tin.

**P21.** Giả sử có hai thực thể mạng A và B. B có nguồn thông điệp dữ liệu (D) sẽ gửi tới A theo quy ước sau. Khi A nhận yêu cầu từ tầng trên lấy thông điệp D kế tiếp từ B, A phải gửi thông điệp yêu cầu (R) tới B trên kênh A-tới-B. Chỉ khi B nhận thông điệp R, B mới gửi thông điệp D về A trên kênh B-tới-A. A phải giao đúng một bản sao mỗi thông điệp D lên tầng trên. Thông điệp R có thể mất (không hỏng) trên kênh A-tới-B; thông điệp D, sau khi gửi, luôn được giao đúng. Độ trễ trên cả hai kênh không biết và thay đổi. Thiết kế (cho mô tả FSM) giao thức gồm cơ chế thích hợp để bù kênh A-tới-B dễ mất và thực hiện truyền thông điệp lên tầng trên tại thực thể A như trên. Chỉ dùng cơ chế thực sự cần thiết.

**P22.** Xét giao thức GBN với kích thước cửa sổ bên gửi bằng 4 và miền số thứ tự 1.024. Giả sử tại thời điểm \(t\), gói tin đúng thứ tự kế tiếp mà bên nhận kỳ vọng có số thứ tự \(k\). Giả sử môi trường không sắp xếp lại thông điệp. Trả lời:

a. Tập hợp số thứ tự có thể nằm trong cửa sổ bên gửi tại thời điểm \(t\) là gì? Chứng minh.

b. Mọi giá trị có thể của trường ACK trong mọi thông điệp đang truyền về bên gửi tại thời điểm \(t\) là gì? Chứng minh.

**P23.** Xét giao thức GBN và SR. Giả sử miền số thứ tự có kích thước \(k\). Cửa sổ bên gửi lớn nhất cho phép là bao nhiêu để tránh các vấn đề như Hình 3.27 với mỗi giao thức?

**P24.** Trả lời đúng hay sai cho các câu sau và chứng minh ngắn gọn:

a. Với giao thức SR, bên gửi có thể nhận ACK cho gói tin nằm ngoài cửa sổ hiện tại.

b. Với GBN, bên gửi có thể nhận ACK cho gói tin nằm ngoài cửa sổ hiện tại.

c. Giao thức bit luân phiên giống giao thức SR với cửa sổ bên gửi và bên nhận bằng 1.

d. Giao thức bit luân phiên giống giao thức GBN với cửa sổ bên gửi và bên nhận bằng 1.

**P25.** Ta đã nói ứng dụng có thể chọn UDP vì UDP cho phép kiểm soát chi tiết hơn (so với TCP) về dữ liệu nào được gửi trong phân đoạn và khi nào. Vì sao ứng dụng kiểm soát tốt hơn dữ liệu gửi trong phân đoạn? Vì sao kiểm soát tốt hơn thời điểm gửi phân đoạn?

**P26.** Xét truyền một tệp khổng lồ \(L\) byte từ Host A tới Host B. Giả sử MSS bằng 536 byte.

a. Giá trị lớn nhất của \(L\) là bao nhiêu để số thứ tự TCP không cạn? Nhắc lại trường số thứ tự TCP có 4 byte.

b. Với \(L\) ở phần (a), tìm thời gian truyền tệp. Giả sử mỗi phân đoạn được cộng 66 byte tiêu đề tầng vận chuyển, mạng và liên kết trước khi gói tin gửi ra liên kết 155 Mbps. Bỏ qua kiểm soát luồng và kiểm soát tắc nghẽn để A có thể bơm phân đoạn liên tiếp và liên tục.

**P27.** Host A và B giao tiếp qua kết nối TCP, và Host B đã nhận từ A mọi byte đến byte 126. Giả sử Host A sau đó gửi hai phân đoạn liên tiếp tới Host B. Phân đoạn đầu và thứ hai chứa 80 và 40 byte dữ liệu. Trong phân đoạn đầu, số thứ tự là 127, cổng nguồn 302, cổng đích 80. Host B gửi xác nhận mỗi khi nhận phân đoạn từ Host A.

a. Trong phân đoạn thứ hai từ Host A tới B, số thứ tự, cổng nguồn và cổng đích là gì?

b. Nếu phân đoạn đầu tới trước phân đoạn thứ hai, trong xác nhận của phân đoạn tới trước, số xác nhận, cổng nguồn và cổng đích là gì?

c. Nếu phân đoạn thứ hai tới trước phân đoạn đầu, trong xác nhận của phân đoạn tới trước, số xác nhận là gì?

d. Giả sử hai phân đoạn A gửi tới B đúng thứ tự. Xác nhận đầu mất và xác nhận thứ hai tới sau khoảng timeout đầu tiên. Vẽ sơ đồ thời gian thể hiện các phân đoạn này và mọi phân đoạn và xác nhận khác được gửi. (Giả sử không mất gói thêm.) Với mỗi phân đoạn, cho số thứ tự và số byte dữ liệu; với mỗi xác nhận thêm, cho số xác nhận.

**P28.** Host A và B nối trực tiếp bằng liên kết 100 Mbps. Có một kết nối TCP giữa hai host, và Host A gửi cho Host B một tệp khổng lồ qua kết nối này. Host A có thể đưa dữ liệu ứng dụng vào socket TCP tới 120 Mbps nhưng Host B chỉ đọc từ bộ đệm nhận TCP tối đa 50 Mbps. Mô tả tác động của kiểm soát luồng TCP.

**P29.** SYN cookie được bàn ở Mục 3.5.6.

a. Vì sao máy chủ cần dùng số thứ tự ban đầu đặc biệt trong SYNACK?

b. Giả sử kẻ tấn công biết host đích dùng SYN cookie. Kẻ tấn công có tạo kết nối bán mở hoặc hoàn toàn mở chỉ bằng cách gửi gói ACK tới host đích không? Vì sao hoặc vì sao không?

c. Giả sử kẻ tấn công thu được nhiều số thứ tự ban đầu do máy chủ gửi. Kẻ tấn công có khiến máy chủ tạo nhiều kết nối hoàn toàn mở bằng cách gửi ACK với các số thứ tự ban đầu đó không? Vì sao?

**P30.** Xét mạng trong Kịch bản 2 ở Mục 3.6.1. Giả sử cả hai host gửi A và B có giá trị timeout cố định.

a. Chứng minh tăng kích thước bộ đệm hữu hạn của bộ định tuyến có thể làm giảm thông lượng (\(l_{\mathrm{out}}\)).

b. Giả sử cả hai host điều chỉnh timeout động (như TCP) dựa trên độ trễ đệm tại bộ định tuyến. Tăng kích thước bộ đệm có giúp tăng thông lượng không? Vì sao?

**P31.** Giả sử năm giá trị SampleRTT đo được (xem Mục 3.5.3) là 106 ms, 120 ms, 140 ms, 90 ms và 115 ms. Tính EstimatedRTT sau mỗi SampleRTT, dùng \(\alpha = 0{,}125\) và giả sử EstimatedRTT bằng 100 ms ngay trước khi lấy mẫu đầu tiên trong năm mẫu. Tính DevRTT sau mỗi mẫu, với \(\beta = 0{,}25\) và giả sử DevRTT bằng 5 ms trước mẫu đầu tiên. Cuối cùng tính TCP TimeoutInterval sau mỗi mẫu.

**P32.** Xét thủ tục TCP ước lượng RTT. Giả sử \(\alpha = 0{,}1\). Gọi SampleRTT\(_1\) là mẫu RTT gần nhất, SampleRTT\(_2\) là mẫu kế tiếp, v.v.

a. Với một kết nối TCP, giả sử bốn xác nhận đã trả về với các SampleRTT tương ứng: SampleRTT\(_4\), SampleRTT\(_3\), SampleRTT\(_2\) và SampleRTT\(_1\). Biểu diễn EstimatedRTT theo bốn SampleRTT.

b. Tổng quát hóa công thức cho \(n\) SampleRTT.

c. Với công thức phần (b), cho \(n \to \infty\). Nhận xét vì sao quy trình lấy trung bình này gọi là trung bình trượt hàm mũ (exponential moving average).

**P33.** Ở Mục 3.5.3, ta bàn ước lượng RTT của TCP. Bạn nghĩ vì sao TCP tránh đo SampleRTT cho các phân đoạn được truyền lại?

**P34.** Quan hệ giữa biến SendBase ở Mục 3.5.4 và biến LastByteRcvd ở Mục 3.5.5 là gì?

**P35.** Quan hệ giữa biến LastByteRcvd ở Mục 3.5.5 và biến \(y\) ở Mục 3.5.4 là gì?

**P36.** Ở Mục 3.5.4, ta thấy TCP chờ nhận ba xác nhận trùng trước khi thực hiện truyền lại nhanh. Bạn nghĩ nhà thiết kế TCP vì sao không truyền lại nhanh ngay sau xác nhận trùng đầu tiên cho một phân đoạn?

**P37.** So sánh GBN, SR và TCP (không ACK trễ). Giả sử giá trị timeout của cả ba giao thức đủ dài để năm phân đoạn dữ liệu liên tiếp và các ACK tương ứng có thể được bên nhận (Host B) và bên gửi (Host A) nhận (nếu không mất trên kênh). Giả sử Host A gửi năm phân đoạn dữ liệu tới Host B, và phân đoạn thứ hai (gửi từ A) bị mất. Cuối cùng cả năm phân đoạn được B nhận đúng.

a. Host A đã gửi tổng cộng bao nhiêu phân đoạn và Host B đã gửi bao nhiêu ACK? Số thứ tự của chúng là gì? Trả lời cho cả ba giao thức.

b. Nếu timeout của cả ba giao thức dài hơn nhiều so với 5 RTT, giao thức nào giao thành công cả năm phân đoạn trong khoảng thời gian ngắn nhất?

**P38.** Trong mô tả TCP ở Hình 3.53, giá trị ngưỡng ssthresh được đặt `ssthresh=cwnd/2` ở vài chỗ và được nói là đặt bằng một nửa kích thước cửa sổ khi xảy ra sự kiện mất. Tốc độ bên gửi đang gửi khi mất xảy ra có nhất thiết xấp xỉ bằng cwnd phân đoạn mỗi RTT không? Giải thích. Nếu không, bạn có đề xuất cách đặt ssthresh khác không?

**P39.** Xét Hình 3.46(b). Nếu \(l'_{\mathrm{in}}\) tăng vượt \(R/2\), \(l_{\mathrm{out}}\) có thể tăng vượt \(R/3\) không? Giải thích. Xét Hình 3.46(c). Nếu \(l'_{\mathrm{in}}\) tăng vượt \(R/2\), \(l_{\mathrm{out}}\) có thể tăng vượt \(R/4\) dưới giả định một gói tin được chuyển tiếp trung bình hai lần từ bộ định tuyến tới bên nhận không? Giải thích.

**P40.** Xét Hình 3.61. Giả sử TCP Reno là giao thức thể hiện hành vi trên, trả lời các câu sau. Mọi trường hợp, bạn nên thảo luận ngắn chứng minh câu trả lời.

a. Xác định các khoảng thời gian TCP khởi động chậm đang hoạt động.

b. Xác định các khoảng thời gian TCP tránh tắc nghẽn đang hoạt động.

c. Sau vòng truyền thứ 16, mất phân đoạn được phát hiện bằng ba ACK trùng hay timeout?

d. Sau vòng truyền thứ 22, mất phân đoạn được phát hiện bằng ba ACK trùng hay timeout?

![Hình 3.61](images/fig_3_61.png)

*Hình 3.61 ♦ Kích thước cửa sổ TCP theo thời gian*

Nhãn trên hình (tóm tắt): Vòng truyền; Kích thước cửa sổ tắc nghẽn (theo phân đoạn).

> **VideoNote:** Khảo sát hành vi TCP

e. Giá trị ban đầu của ssthresh ở vòng truyền đầu tiên là gì?

f. Giá trị ssthresh ở vòng truyền thứ 18 là gì?

g. Giá trị ssthresh ở vòng truyền thứ 24 là gì?

h. Phân đoạn thứ 70 được gửi ở vòng truyền nào?

i. Giả sử mất gói được phát hiện sau vòng 26 do nhận ba ACK trùng, giá trị kích thước cửa sổ tắc nghẽn và ssthresh sẽ là gì?

j. Giả sử dùng TCP Tahoe (thay TCP Reno), và nhận ba ACK trùng ở vòng 16. ssthresh và kích thước cửa sổ tắc nghẽn ở vòng 19 là gì?

k. Lại giả sử dùng TCP Tahoe, và có sự kiện timeout ở vòng 22. Có bao nhiêu gói tin được gửi từ vòng 17 đến vòng 22, kể cả hai đầu?

**P41.** Tham chiếu Hình 3.55 minh họa hội tụ thuật toán AIMD của TCP. Giả sử thay giảm theo nhân, TCP giảm kích thước cửa sổ một lượng cố định. Thuật toán AIAD kết quả có hội tụ về thuật toán chia đều không? Chứng minh bằng sơ đồ tương tự Hình 3.55.

**P42.** Ở Mục 3.5.4, ta bàn việc nhân đôi khoảng timeout sau sự kiện timeout. Cơ chế này là một dạng kiểm soát tắc nghẽn. Vì sao TCP cần thêm cơ chế kiểm soát tắc nghẽn dựa trên cửa sổ (như Mục 3.7) bên cạnh cơ chế nhân đôi khoảng timeout?

**P43.** Host A gửi tệp khổng lồ tới Host B qua kết nối TCP. Trên kết nối này không bao giờ mất gói và timer không bao giờ hết hạn. Ký hiệu tốc độ truyền của liên kết nối Host A với Internet là \(R\) bps. Giả sử tiến trình tại Host A có thể đưa dữ liệu vào socket TCP tới tốc độ \(S\) bps, với \(S = 10 \times R\). Giả sử thêm bộ đệm nhận TCP đủ lớn để chứa toàn bộ tệp, và bộ đệm gửi chỉ chứa một phần trăm tệp. Điều gì ngăn tiến trình tại Host A liên tục đưa dữ liệu vào socket TCP tới tốc độ \(S\) bps? Kiểm soát luồng TCP? Kiểm soát tắc nghẽn TCP? Hay điều khác? Trình bày chi tiết.

**P44.** Xét gửi tệp lớn từ host này sang host khác qua kết nối TCP không mất gói.

a. Giả sử TCP dùng AIMD cho kiểm soát tắc nghẽn không có khởi động chậm. Giả sử cwnd tăng 1 MSS mỗi khi nhận một loạt ACK và RTT xấp xỉ không đổi, mất bao lâu để cwnd tăng từ 6 MSS tới 12 MSS (giả sử không có sự kiện mất)?

b. Thông lượng trung bình (theo MSS và RTT) của kết nối này đến thời điểm = 6 RTT là bao nhiêu?

**P45.** Xét Hình 3.54. Giả sử tại \(t_3\), tốc độ gửi mà mất tắc nghẽn kế tiếp xảy ra giảm xuống \(0{,}75 \times W_{\max}\) (dĩ nhiên các bên gửi TCP không biết). Cho tiến hóa TCP Reno và TCP CUBIC thêm hai vòng nữa cho mỗi loại. [Gợi ý: thời điểm Reno và CUBIC phản ứng mất tắc nghẽn có thể không còn trùng nhau.]

**P46.** Xét lại Hình 3.54. Giả sử tại \(t_3\), tốc độ gửi mà mất tắc nghẽn kế tiếp xảy ra tăng lên \(1{,}5 \times W_{\max}\). Cho tiến hóa TCP Reno và TCP CUBIC thêm ít nhất hai vòng nữa cho mỗi loại. [Gợi ý: xem gợi ý ở P45.]

**P47.** Nhắc lại mô tả vĩ mô thông lượng TCP. Trong khoảng thời gian tốc độ kết nối thay đổi từ \(W/(2 \cdot \mathrm{RTT})\) tới \(W/\mathrm{RTT}\), chỉ một gói tin bị mất (ngay cuối khoảng).

a. Chứng minh tỷ lệ mất (phần gói tin mất) bằng
\[
L = \text{tỷ lệ mất} = \frac{1}{\frac{3}{8}W^2 + \frac{3}{4}W}.
\]

b. Dùng kết quả trên chứng minh nếu kết nối có tỷ lệ mất \(L\), thì tốc độ trung bình xấp xỉ
\[
\approx \frac{1{,}22 \cdot \mathrm{MSS}}{\mathrm{RTT}\sqrt{2L}}.
\]

**P48.** Xét chỉ một kết nối TCP (Reno) dùng một liên kết 10 Mbps không đệm dữ liệu. Giả sử đây là liên kết tắc nghẽn duy nhất giữa host gửi và nhận. Giả sử bên gửi TCP có tệp rất lớn cần gửi, và bộ đệm nhận của bên nhận lớn hơn nhiều so với cửa sổ tắc nghẽn. Ta cũng giả định: mỗi phân đoạn TCP 1.500 byte; độ trễ truyền bá hai chiều 150 ms; kết nối TCP luôn ở pha tránh tắc nghẽn, tức bỏ qua khởi động chậm.

a. Kích thước cửa sổ tối đa (theo phân đoạn) mà kết nối TCP này đạt được là bao nhiêu?

b. Kích thước cửa sổ trung bình (theo phân đoạn) và thông lượng trung bình (bps) của kết nối là bao nhiêu?

c. Sau khi phục hồi mất gói, mất bao lâu để kết nối TCP đạt lại cửa sổ tối đa?

**P49.** Xét kịch bản ở bài trước. Giả sử liên kết 10 Mbps có thể đệm hữu hạn số phân đoạn. Chứng minh để liên kết luôn bận gửi dữ liệu, ta muốn chọn kích thước bộ đệm ít nhất bằng tích tốc độ liên kết \(C\) và độ trễ truyền bá hai chiều giữa bên gửi và bên nhận.

**P50.** Lặp lại Bài P46, nhưng thay liên kết 10 Mbps bằng 10 Gbps. Lưu ý ở câu (c) bạn sẽ thấy cần rất lâu để cửa sổ tắc nghẽn đạt cửa sổ tối đa sau phục hồi mất gói. Phác thảo giải pháp cho vấn đề này.

**P51.** Gọi \(T\) (đo bằng RTT) là khoảng thời gian một kết nối TCP cần để tăng kích thước cửa sổ tắc nghẽn từ \(W/2\) lên \(W\), với \(W\) là kích thước cửa sổ tắc nghẽn tối đa. Chứng minh \(T\) là hàm của thông lượng trung bình của TCP.

**P52.** Xét thuật toán AIMD đơn giản hóa của TCP trong đó kích thước cửa sổ tắc nghẽn đo theo số phân đoạn, không theo byte. Trong tăng cộng, cửa sổ tăng một phân đoạn mỗi RTT. Trong giảm nhân, cửa sổ giảm một nửa (nếu không nguyên, làm tròn xuống số nguyên gần nhất). Giả sử hai kết nối TCP C1 và C2 chia sẻ một liên kết tắc nghẽn tốc độ 30 phân đoạn mỗi giây. Cả C1 và C2 đều ở pha tránh tắc nghẽn. RTT của C1 là 50 ms và của C2 là 100 ms. Giả sử khi tốc độ dữ liệu trên liên kết vượt tốc độ liên kết, mọi kết nối TCP đều mất phân đoạn dữ liệu.

a. Nếu cả C1 và C2 tại thời điểm \(t_0\) có cửa sổ tắc nghẽn 10 phân đoạn, sau 1000 ms cửa sổ của chúng là bao nhiêu?

b. Về dài hạn, hai kết nối có nhận cùng phần băng thông trên liên kết tắc nghẽn không? Giải thích.

**P53.** Xét mạng ở bài trước. Giả sử hai kết nối TCP C1 và C2 có cùng RTT 100 ms. Giả sử tại \(t_0\), cửa sổ tắc nghẽn của C1 là 15 phân đoạn nhưng của C2 là 10 phân đoạn.

a. Sau 2200 ms cửa sổ tắc nghẽn của chúng là bao nhiêu?

b. Về dài hạn, hai kết nối có nhận xấp xỉ cùng phần băng thông trên liên kết tắc nghẽn không?

c. Ta nói hai kết nối *đồng bộ* nếu cả hai đạt cửa sổ tối đa cùng lúc và đạt cửa sổ tối thiểu cùng lúc. Về dài hạn, hai kết nối có đồng bộ hóa không? Nếu có, cửa sổ tối đa của chúng là bao nhiêu?

d. Đồng bộ có giúp cải thiện mức sử dụng liên kết chia sẻ không? Vì sao? Phác thảo ý tưởng phá vỡ đồng bộ này.

**P54.** Xét một chỉnh sửa thuật toán kiểm soát tắc nghẽn TCP. Thay tăng cộng, ta dùng tăng nhân: bên gửi TCP tăng cửa sổ một hằng số dương nhỏ \(a\) (\(0 < a < 1\)) mỗi khi nhận ACK hợp lệ. Tìm quan hệ hàm giữa tỷ lệ mất \(L\) và cửa sổ tắc nghẽn tối đa \(W\). Chứng minh với TCP chỉnh sửa này, bất kể thông lượng trung bình của TCP, một kết nối TCP luôn dành cùng thời gian để tăng cửa sổ từ \(W/2\) lên \(W\).

**P55.** Trong thảo luận tương lai TCP ở Mục 3.7, ta lưu ý để đạt thông lượng 10 Gbps, TCP chỉ chấp nhận xác suất mất phân đoạn \(2 \times 10^{-10}\) (tương đương một sự kiện mất cho mỗi 5.000.000.000 phân đoạn). Trình bày suy ra giá trị \(2 \times 10^{-10}\) (1 trên 5.000.000.000) với RTT và MSS cho ở Mục 3.7. Nếu TCP cần hỗ trợ kết nối 100 Gbps, tỷ lệ mất chấp nhận được là bao nhiêu?

**P56.** Trong kiểm soát tắc nghẽn TCP ở Mục 3.7, ta ngầm giả định bên gửi TCP luôn có dữ liệu để gửi. Xét trường hợp bên gửi gửi lượng dữ liệu lớn rồi rỗi (không còn dữ liệu) tại \(t_1\). TCP rảnh trong thời gian tương đối dài rồi muốn gửi thêm tại \(t_2\). Ưu và nhược điểm của việc TCP dùng lại cwnd và ssthresh từ \(t_1\) khi bắt đầu gửi tại \(t_2\) là gì? Bạn khuyến nghị phương án thay thế nào? Vì sao?

**P57.** Trong bài này, ta khảo sát UDP hay TCP có cung cấp mức xác thực đầu cuối (end-point authentication) không.

a. Xét máy chủ nhận yêu cầu trong gói UDP và phản hồi trong gói UDP (như máy chủ DNS). Nếu máy khách có địa chỉ IP \(X\) giả mạo địa chỉ \(Y\), máy chủ gửi phản hồi tới đâu?

b. Giả sử máy chủ nhận SYN với địa chỉ nguồn IP \(Y\), sau khi phản hồi SYNACK, nhận ACK với địa chỉ nguồn IP \(Y\) và số xác nhận đúng. Giả sử máy chủ chọn số thứ tự ban đầu ngẫu nhiên và không có “người ở giữa,” máy chủ có chắc máy khách thật sự ở \(Y\) (chứ không phải địa chỉ \(X\) khác giả mạo \(Y\)) không?

**P58.** Trong bài này, ta xét độ trễ do pha khởi động chậm TCP gây ra. Xét máy khách và máy chủ Web nối trực tiếp bằng một liên kết tốc độ \(R\). Giả sử máy khách muốn lấy đối tượng có kích thước đúng bằng 15 S, với S là MSS tối đa (MSS). Ký hiệu RTT giữa máy khách và máy chủ (giả sử không đổi). Bỏ qua tiêu đề giao thức, xác định thời gian lấy đối tượng (gồm thiết lập kết nối TCP) khi

a. \(4S/R > S/R + \mathrm{RTT} > 2S/R\)

b. \(S/R + \mathrm{RTT} > 4S/R\)

c. \(S/R > \mathrm{RTT}\).

## Bài tập lập trình

### Triển khai giao thức vận chuyển đáng tin cậy

Trong bài tập lập trình phòng thí nghiệm này, bạn sẽ viết mã tầng vận chuyển phía gửi và nhận để triển khai giao thức truyền dữ liệu đáng tin cậy đơn giản. Có hai phiên bản lab: phiên bản giao thức bit luân phiên và phiên bản GBN. Lab này nên thú vị—triển khai của bạn sẽ khác rất ít so với yêu cầu trong tình huống thực tế. Vì bạn có lẽ không có máy độc lập (với hệ điều hành có thể sửa), mã của bạn phải chạy trong môi trường phần cứng/phần mềm mô phỏng. Tuy nhiên, giao diện lập trình cung cấp cho các thủ tục của bạn—mã gọi thực thể của bạn từ trên và từ dưới—rất gần với thực tế trên môi trường UNIX. (Thực tế giao diện phần mềm trong bài lập trình này thực tế hơn nhiều so với vòng lặp vô hạn bên gửi và bên nhận mà nhiều giáo trình mô tả.) Bắt đầu và dừng timer cũng được mô phỏng, và ngắt timer sẽ kích hoạt thủ tục xử lý timer của bạn. Toàn bộ bài lab, cùng mã bạn cần biên dịch với mã của mình, có tại trang Web của sách: www.pearsonhighered.com/cs-resources.

## Bài lab Wireshark: Khám phá TCP

Trong lab này, bạn dùng trình duyệt Web để truy cập tệp từ máy chủ Web. Như các lab Wireshark trước, bạn dùng Wireshark để bắt các gói tin tới máy tính của mình. Khác các lab trước, bạn cũng có thể tải trace gói tin đọc được bằng Wireshark từ máy chủ Web nơi bạn tải tệp. Trong trace máy chủ, bạn tìm các gói tin do chính lần truy cập máy chủ Web của bạn tạo ra. Bạn phân tích trace phía máy khách và máy chủ để khám phá các khía cạnh TCP. Cụ thể, bạn đánh giá hiệu năng kết nối TCP giữa máy tính và máy chủ Web. Bạn trace hành vi cửa sổ TCP, và suy luận mất gói, truyền lại, kiểm soát luồng và kiểm soát tắc nghẽn, cùng thời gian vòng ước lượng. Như mọi lab Wireshark, mô tả đầy đủ lab có tại trang Web của sách, www.pearsonhighered.com/cs-resources.

## Bài lab Wireshark: Khám phá UDP

Trong lab ngắn này, bạn bắt và phân tích gói tin của ứng dụng yêu thích dùng UDP (ví dụ DNS hoặc ứng dụng đa phương tiện như Skype). Như đã học ở Mục 3.3, UDP là giao thức vận chuyển đơn giản, tối giản. Trong lab này, bạn khảo sát các trường tiêu đề trong phân đoạn UDP cùng tính toán checksum. Như mọi lab Wireshark, mô tả đầy đủ lab có tại trang Web của sách, www.pearsonhighered.com/cs-resources.

## Phỏng vấn Van Jacobson

Van Jacobson làm việc tại Google và trước đó là Research Fellow tại PARC. Trước đó, ông đồng sáng lập và Giám đốc Khoa học của Packet Design. Trước đó, ông là Giám đốc Khoa học tại Cisco. Trước khi gia nhập Cisco, ông đứng đầu Nhóm Nghiên cứu Mạng tại Lawrence Berkeley National Laboratory và giảng dạy tại UC Berkeley và Stanford. Van nhận Giải ACM SIGCOMM năm 2001 vì đóng góp trọn đời xuất sắc cho lĩnh vực mạng truyền thông và Giải IEEE Kobayashi năm 2002 vì “góp phần hiểu tắc nghẽn mạng và phát triển cơ chế kiểm soát tắc nghẽn giúp Internet mở rộng quy mô thành công.” Ông được bầu vào Học viện Kỹ thuật Quốc gia Hoa Kỳ năm 2004. *(Ảnh: Courtesy of Van Jacobson)*

**Hãy mô tả một hoặc hai dự án thú vị nhất bạn từng làm trong sự nghiệp. Thách thức lớn nhất là gì?**

Trường học dạy ta rất nhiều cách tìm câu trả lời. Với mọi bài toán thú vị tôi từng làm, thách thức là tìm đúng câu hỏi. Khi Mike Karels và tôi bắt đầu xem tắc nghẽn TCP, chúng tôi dành hàng tháng nhìn trace giao thức và gói tin, hỏi “Vì sao nó thất bại?”. Một ngày trong văn phòng Mike, một trong hai chúng tôi nói: “Lý do tôi không hiểu vì sao nó thất bại là vì tôi không hiểu làm sao nó từng hoạt động được ngay từ đầu.” Đó hóa ra là câu hỏi đúng, buộc chúng tôi tìm ra “đồng hồ ACK” (ack clocking) khiến TCP hoạt động. Sau đó phần còn lại dễ dàng.

**Nhìn chung, bạn thấy tương lai của mạng và Internet thế nào?**

Với đa số người, Web chính là Internet. Dân mạng lịch sự mỉm cười vì ta biết Web là ứng dụng chạy trên Internet, nhưng nếu họ đúng thì sao? Internet là bật các cuộc hội thoại giữa cặp host. Web là sản xuất và tiêu thụ thông tin phân tán. “Lan truyền thông tin” là cái nhìn rất tổng quát về giao tiếp, trong đó “hội thoại cặp đôi” chỉ là tập con nhỏ. Ta cần chuyển sang lều lớn hơn. Mạng ngày nay xử lý môi trường quảng bá (radio, PON, v.v.) bằng cách giả vờ đó là dây điểm–điểm. Điều đó cực kỳ kém hiệu quả. Terabit dữ liệu mỗi giây được trao đổi khắp thế giới qua ổ USB hoặc điện thoại thông minh nhưng ta chưa biết coi đó là “mạng.” ISP đang dựng bộ nhớ đệm và CDN để phân phối video và audio có khả năng mở rộng. Bộ nhớ đệm là phần cần thiết của giải pháp nhưng không có phần nào trong mạng ngày nay—từ lý thuyết thông tin, hàng đợi hay lưu lượng xuống tới đặc tả giao thức Internet—nói ta cách kỹ thuật và triển khai. Tôi nghĩ và hy vọng trong vài năm tới, mạng sẽ tiến hóa để ôm lấy tầm nhìn giao tiếp lớn hơn nhiều nền tảng Web.

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Khi tôi còn học sau đại học, Richard Feynman tới thăm và cho buổi colloquium. Ông nói về một phần lý thuyết lượng tử tôi vật lộn cả học kỳ, và cách giải thích của ông đơn giản, trong sáng đến mức điều từng là nghĩa vô nghĩa với tôi trở nên hiển nhiên, không tránh khỏi. Khả năng thấy và truyền đạt sự đơn giản bên dưới thế giới phức tạp của ta, với tôi, là món quà hiếm và tuyệt vời.

**Bạn khuyên sinh viên muốn theo sự nghiệp khoa học máy tính và mạng thế nào?**

Đó là lĩnh vực tuyệt vời—máy tính và mạng có lẽ tác động xã hội lớn hơn mọi phát minh kể từ sách. Mạng về cơ bản là kết nối mọi thứ, và học nó giúp bạn tạo kết nối trí tuệ: kiến đi kiếm và múa ong minh họa thiết kế giao thức tốt hơn RFC, tắc đường hay người rời sân vận động chật ních là bản chất tắc nghẽn, và sinh viên tìm chuyến bay về trường sau Lễ Tạ ơn trong bão tuyết là cốt lõi định tuyến động. Nếu bạn quan tâm nhiều thứ và muốn tạo tác động, khó tưởng tượng lĩnh vực nào tốt hơn.