Bản thân thông điệp RPC trải dài dòng 02–17, có giá trị message ID là 101, và chứa một lệnh NETCONF `<edit-config>` duy nhất, trải dòng 04–15. Dòng 06 cho biết cấu hình đang chạy (running) tại thiết bị được quản trị sẽ được thay đổi. Dòng 11 và 12 chỉ định kích thước MTU được đặt cho giao diện Ethernet0/0. Sau khi thiết bị được quản trị đã đổi kích thước MTU của giao diện trong cấu hình, nó phản hồi lại máy chủ quản trị bằng thông điệp trả lời OK (dòng 04 bên dưới), một lần nữa trong tài liệu XML:

```
01 <?xml version="1.0" encoding="UTF-8"?>
02 <rpc-reply message-id="101"
03 xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
04   <ok/>
05 </rpc-reply>
```

### YANG

YANG là ngôn ngữ mô hình hóa dữ liệu (data modeling language) dùng để chỉ rõ cấu trúc, cú pháp và ngữ nghĩa của dữ liệu quản trị mạng mà NETCONF dùng, tương tự cách SMI dùng để chỉ định MIB trong SNMP. Mọi định nghĩa YANG nằm trong các module, và tài liệu XML mô tả thiết bị cùng khả năng của nó có thể sinh từ một module YANG. YANG có tập nhỏ các kiểu dữ liệu tích hợp (như với SMI) và cũng cho phép người mô hình hóa dữ liệu diễn đạt các ràng buộc mà cấu hình NETCONF hợp lệ phải thỏa — một công cụ mạnh giúp đảm bảo cấu hình NETCONF đáp ứng các ràng buộc đúng đắn và nhất quán đã chỉ định. YANG cũng dùng để chỉ định thông báo (notification) NETCONF. Thảo luận đầy đủ hơn về YANG vượt phạm vi ở đây. Để biết thêm, chúng tôi giới thiệu độc giả quan tâm cuốn sách xuất sắc [Claise 2019].

# 5.8 Tóm tắt

Ta đã hoàn tất hành trình hai chương vào lõi mạng — bắt đầu bằng nghiên cứu mặt phẳng dữ liệu (data plane) của tầng mạng ở Chương 4 và kết thúc tại đây với mặt phẳng điều khiển (control plane). Ta học rằng mặt phẳng điều khiển là logic toàn mạng điều khiển không chỉ cách một datagram được chuyển tiếp giữa các bộ định tuyến (Router) dọc đường đi end-to-end từ host nguồn tới host đích, mà còn cách các thành phần và dịch vụ tầng mạng được cấu hình và quản trị. Ta học có hai hướng rộng để xây mặt phẳng điều khiển: điều khiển từng Router truyền thống (một thuật toán định tuyến chạy trên từng Router và thành phần định tuyến trong Router giao tiếp với thành phần định tuyến ở Router khác) và điều khiển mạng định nghĩa bằng phần mềm (Software-Defined Networking, SDN) (một bộ điều khiển tập trung về mặt logic tính toán và phân phối bảng chuyển tiếp cho từng Router). Ta nghiên cứu hai thuật toán định tuyến cơ bản tính đường chi phí nhỏ nhất trên đồ thị — định tuyến trạng thái liên kết (link-state routing) và định tuyến vectơ khoảng cách (distance-vector routing) — ở Mục 5.2; các thuật toán này áp dụng cho cả điều khiển từng Router và điều khiển SDN. Chúng là nền cho hai giao thức định tuyến Internet triển khai rộng, OSPF và BGP, mà ta đã xem ở Mục 5.3 và 5.4. Ta xem cách tiếp cận SDN tới mặt phẳng điều khiển tầng mạng ở Mục 5.5, khảo sát các ứng dụng điều khiển mạng SDN, bộ điều khiển SDN, và giao thức OpenFlow giao tiếp giữa bộ điều khiển và thiết bị do SDN điều khiển. Ở Mục 5.6 và 5.7, ta xem một số chi tiết vận hành của mạng IP: ICMP (giao thức thông điệp điều khiển Internet — Internet Control Message Protocol) và quản trị mạng dùng SNMP và NETCONF/YANG. Sau khi hoàn tất tầng mạng, hành trình đưa ta xuống thêm một bước trên ngăn xếp giao thức, tức tầng liên kết. Như tầng mạng, tầng liên kết là phần của mọi thiết bị nối mạng. Nhưng ta sẽ thấy ở chương sau rằng tầng liên kết có nhiệm vụ cục bộ hơn nhiều: chuyển gói tin giữa các nút trên cùng một liên kết hoặc LAN. Dù nhiệm vụ này trên bề mặt có vẻ đơn giản hơn so với tầng mạng, ta sẽ thấy tầng liên kết gồm nhiều vấn đề quan trọng và hấp dẫn có thể giữ ta bận rộn lâu dài.

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 5

#### Mục 5.1

**R1.** “Mặt phẳng điều khiển dựa trên điều khiển từng Router” nghĩa là gì? Trong trường hợp đó, khi ta nói mặt phẳng điều khiển và mặt phẳng dữ liệu được hiện thực “nguyên khối” (monolithically), ta muốn nói gì?

**R2.** “Mặt phẳng điều khiển dựa trên điều khiển tập trung về mặt logic” nghĩa là gì? Trong trường hợp đó, mặt phẳng dữ liệu và mặt phẳng điều khiển có được hiện thực trong cùng một thiết bị hay thiết bị riêng không? Giải thích.

#### Mục 5.2

**R3.** So sánh và đối chiếu thuộc tính của thuật toán định tuyến tập trung và phân tán. Cho ví dụ giao thức định tuyến theo hướng tập trung và phi tập trung.

**R4.** So sánh và đối chiếu thuật toán định tuyến trạng thái liên kết và vectơ khoảng cách.

**R5.** Vấn đề “đếm tới vô cực” (count to infinity) trong định tuyến vectơ khoảng cách là gì?

**R6.** Có cần mọi hệ thống tự trị (autonomous system, AS) dùng cùng thuật toán định tuyến nội AS không? Vì sao hoặc vì sao không?

#### Mục 5.3–5.4

**R7.** Vì sao trên Internet dùng giao thức liên AS và nội AS khác nhau?

**R8.** Đúng hay sai: Khi một Router OSPF gửi thông tin trạng thái liên kết, nó chỉ gửi tới các nút láng giềng gắn trực tiếp. Giải thích.

**R9.** “Vùng” (area) trong một AS OSPF nghĩa là gì? Vì sao khái niệm vùng được đưa vào?

**R10.** Định nghĩa và đối chiếu các thuật ngữ: mạng con (subnet), tiền tố (prefix), và tuyến BGP (BGP route).

**R11.** BGP dùng thuộc tính NEXT-HOP thế nào? Nó dùng thuộc tính AS-PATH thế nào?

**R12.** Mô tả nhà quản trị mạng của ISP tầng trên có thể hiện thực chính sách khi cấu hình BGP như thế nào.

**R13.** Đúng hay sai: Khi Router BGP nhận một đường đi được quảng bá từ láng giềng, nó phải thêm danh tính của mình vào đường đi nhận được rồi gửi đường đi mới đó tới mọi láng giềng. Giải thích.

#### Mục 5.5

**R14.** Mô tả vai trò chính của tầng truyền thông, tầng quản lý trạng thái toàn mạng, và tầng ứng dụng điều khiển mạng trong bộ điều khiển SDN.

**R15.** Giả sử bạn muốn hiện thực giao thức định tuyến mới trong mặt phẳng điều khiển SDN. Bạn sẽ hiện thực ở tầng nào? Giải thích.

**R16.** Những loại thông điệp nào chảy qua API hướng bắc (northbound) và hướng nam (southbound) của bộ điều khiển SDN? Ai là người nhận các thông điệp bộ điều khiển gửi qua giao diện hướng nam, và ai gửi thông điệp tới bộ điều khiển qua giao diện hướng bắc?

**R17.** Mô tả mục đích của hai loại thông điệp OpenFlow (do bạn chọn) gửi từ thiết bị được điều khiển tới bộ điều khiển. Mô tả mục đích của hai loại thông điệp OpenFlow (do bạn chọn) gửi từ bộ điều khiển tới thiết bị được điều khiển.

**R18.** Mục đích của tầng trừu tượng dịch vụ (service abstraction layer) trong bộ điều khiển SDN OpenDaylight là gì?

#### Mục 5.6–5.7

**R19.** Nêu bốn loại thông điệp ICMP khác nhau.

**R20.** Hai loại thông điệp ICMP nào được nhận tại host gửi đang chạy chương trình Traceroute?

**R21.** Định nghĩa các thuật ngữ sau trong ngữ cảnh SNMP: máy chủ quản trị (managing server), thiết bị được quản trị (managed device), tác nhân quản trị mạng (network management agent) và MIB.

**R22.** Mục đích của thông điệp SNMP GetRequest và SetRequest là gì?

**R23.** Mục đích của thông điệp SNMP trap là gì?

### Bài tập

**P1.** Nhìn vào Hình 5.3, liệt kê các đường đi từ \(y\) tới \(u\) không chứa vòng lặp.

![Hình 5.3](images/fig_5_3.png)

*Hình 5.3 ♦ Đồ thị mạng (ví dụ định tuyến)*

**P2.** Lặp lại Bài tập P1 cho các đường đi từ \(x\) tới \(z\), \(z\) tới \(u\), và \(z\) tới \(w\).

**P3.** Xét mạng sau. Với chi phí liên kết đã chỉ, dùng thuật toán đường ngắn nhất Dijkstra để tính đường ngắn nhất từ \(x\) tới mọi nút mạng. Cho thấy thuật toán hoạt động bằng cách lập bảng tương tự Bảng 5.1.

```
x   v   t
        y   z

u

w   6   12

8   7

8

3

6   4   3   2   4

3
```

**P4.** Xét mạng ở Bài tập P3. Dùng thuật toán Dijkstra và trình bày bằng bảng tương tự Bảng 5.1, thực hiện:

a. Tính đường ngắn nhất từ \(t\) tới mọi nút mạng.

b. Tính đường ngắn nhất từ \(u\) tới mọi nút mạng.

c. Tính đường ngắn nhất từ \(v\) tới mọi nút mạng.

d. Tính đường ngắn nhất từ \(w\) tới mọi nút mạng.

e. Tính đường ngắn nhất từ \(y\) tới mọi nút mạng.

f. Tính đường ngắn nhất từ \(z\) tới mọi nút mạng.

**P5.** Xét mạng dưới đây và giả sử ban đầu mỗi nút chỉ biết chi phí tới từng láng giềng. Xét thuật toán vectơ khoảng cách và cho các mục bảng khoảng cách tại nút \(z\).

```
u

z   v

y   2   3   6

2

3   1

x
```

> **VideoNote:** Thuật toán Dijkstra: thảo luận và ví dụ

**P6.** Xét topo tổng quát (không phải mạng cụ thể ở trên) và phiên bản đồng bộ của thuật toán vectơ khoảng cách. Giả sử mỗi lần lặp, một nút trao đổi vectơ khoảng cách với láng giềng và nhận vectơ của họ. Giả sử thuật toán bắt đầu khi mỗi nút chỉ biết chi phí tới láng giềng trực tiếp, số lần lặp tối đa trước khi thuật toán phân tán hội tụ là bao nhiêu? Biện minh.

**P7.** Xét mảnh mạng dưới đây. \(x\) chỉ có hai láng giềng gắn: \(w\) và \(y\). \(w\) có đường chi phí nhỏ nhất tới đích \(u\) (không vẽ) là 5, và \(y\) có đường chi phí nhỏ nhất tới \(u\) là 6. Đường đầy đủ từ \(w\) và \(y\) tới \(u\) (và giữa \(w\) và \(y\)) không được vẽ. Mọi chi phí liên kết trong mạng là số nguyên dương nghiêm ngặt.

```
x   y   w   2   2

5
```

a. Cho vectơ khoảng cách của \(x\) tới các đích \(w\), \(y\) và \(u\).

b. Cho một thay đổi chi phí liên kết trên \(c(x,w)\) hoặc \(c(x,y)\) sao cho \(x\) sẽ báo láng giềng về đường chi phí nhỏ nhất mới tới \(u\) sau khi chạy thuật toán vectơ khoảng cách.

c. Cho một thay đổi chi phí liên kết trên \(c(x,w)\) hoặc \(c(x,y)\) sao cho \(x\) sẽ *không* báo láng giềng về đường chi phí nhỏ nhất mới tới \(u\) sau khi chạy thuật toán vectơ khoảng cách.

**P8.** Xét topo ba nút ở Hình 5.6. Thay vì chi phí liên kết trên Hình 5.6, chi phí là \(c(x,y) = 3\), \(c(y,z) = 6\), \(c(z,x) = 4\). Tính các bảng khoảng cách sau bước khởi tạo và sau mỗi lần lặp của phiên bản đồng bộ thuật toán vectơ khoảng cách (như ta đã làm khi thảo luận Hình 5.6).

![Hình 5.6](images/fig_5_6.png)

*Hình 5.6 ♦ Topo ba nút — vectơ khoảng cách*

**P9.** Xét vấn đề đếm tới vô cực trong định tuyến vectơ khoảng cách. Vấn đề đếm tới vô cực có xảy ra nếu ta *giảm* chi phí một liên kết không? Vì sao? Còn nếu ta nối hai nút chưa có liên kết thì sao?

**P10.** Chứng minh rằng với thuật toán vectơ khoảng cách ở Hình 5.6, mỗi giá trị trong vectơ khoảng cách \(D(x)\) không tăng và cuối cùng ổn định sau hữu hạn bước.

**P11.** Xét Hình 5.7. Giả sử có Router \(w\) khác, nối \(y\) và \(z\). Chi phí mọi liên kết như sau: \(c(x,y) = 4\), \(c(x,z) = 50\), \(c(y,w) = 1\), \(c(z,w) = 1\), \(c(y,z) = 3\). Giả sử dùng poisoned reverse trong thuật toán định tuyến vectơ khoảng cách.

![Hình 5.7](images/fig_5_7.png)

*Hình 5.7 ♦ Ví dụ vectơ khoảng cách*

a. Khi định tuyến vectơ khoảng cách đã ổn định, Router \(w\), \(y\) và \(z\) báo khoảng cách tới \(x\) cho nhau. Giá trị khoảng cách nào họ cho nhau biết?

b. Giả sử chi phí liên kết giữa \(x\) và \(y\) tăng lên 60. Có vấn đề đếm tới vô cực dù dùng poisoned reverse không? Vì sao hay vì sao không? Nếu có, cần bao nhiêu lần lặp để định tuyến vectơ khoảng cách lại ổn định? Biện minh.

c. Bạn sửa \(c(y,z)\) thế nào để hoàn toàn không có vấn đề đếm tới vô cực nếu \(c(y,x)\) đổi từ 4 thành 60?

**P12.** Mô tả cách phát hiện vòng lặp trên đường đi trong BGP.

**P13.** Router BGP có luôn chọn tuyến không vòng với độ dài AS-PATH ngắn nhất không? Biện minh.

**P14.** Xét mạng dưới đây. Giả sử AS3 và AS2 chạy OSPF cho định tuyến nội AS. Giả sử AS1 và AS4 chạy RIP cho định tuyến nội AS. Giả sử eBGP và iBGP dùng cho định tuyến liên AS. Ban đầu không có liên kết vật lý giữa AS2 và AS4.

a. Router 3c học tiền tố \(x\) từ giao thức định tuyến nào: OSPF, RIP, eBGP hay iBGP?

b. Router 3a học \(x\) từ giao thức nào?

c. Router 1c học \(x\) từ giao thức nào?

d. Router 1d học \(x\) từ giao thức nào?

```
AS4

AS3

AS1   AS2   x   4b  4c  4a

3c

3b  3a  1c  1b

1d  1a

I1  I2  2c  2a  2b
```

**P15.** Với bài trước, khi Router 1d học được \(x\), nó sẽ đặt mục \((x, I)\) trong bảng chuyển tiếp.

a. \(I\) sẽ bằng \(I_1\) hay \(I_2\) cho mục này? Giải thích một câu.

b. Giả sử có liên kết vật lý giữa AS2 và AS4 (đường chấm). Giả sử Router 1d học \(x\) có thể tới qua AS2 cũng như qua AS3. \(I\) sẽ đặt \(I_1\) hay \(I_2\)? Giải thích một câu.

c. Giả sử có AS khác tên AS5 trên đường giữa AS2 và AS4 (không vẽ). Giả sử Router 1d học \(x\) có thể qua AS2 AS5 AS4 cũng như qua AS3 AS4. \(I\) sẽ đặt \(I_1\) hay \(I_2\)? Giải thích một câu.

**P16.** Xét mạng sau. ISP B cung cấp dịch vụ lõi quốc gia cho ISP vùng A. ISP C cung cấp lõi quốc gia cho ISP vùng D. Mỗi ISP là một AS. B và C peer với nhau ở hai điểm bằng BGP. Xét lưu lượng từ A tới D. B muốn bàn giao lưu lượng đó cho C ở bờ Tây (để C chịu chi phí mang lưu lượng xuyên đất nước), trong khi C muốn nhận lưu lượng qua điểm peer bờ Đông với B (để B đã mang lưu lượng xuyên đất nước). Cơ chế BGP nào C có thể dùng để B bàn giao lưu lượng A–D tại điểm peer bờ Đông? Để trả lời, bạn cần đào sâu đặc tả BGP.

```
ISP B

ISP C

ISP D   ISP A
```

**P17.** Ở Hình 5.13, xét thông tin đường đi tới các mạng stub W, X và Y. Dựa trên thông tin có tại W và X, quan điểm topo mạng của từng bên là gì? Biện minh. Quan điểm topo tại Y được vẽ dưới đây.

![Hình 5.13](images/fig_5_13.png)

*Hình 5.13 ♦ Mạng nhiều AS và mạng stub*

```
W

Y   X   A

C

Stub network — quan điểm topo của Y
```

**P18.** Xét Hình 5.13. B sẽ không bao giờ chuyển tiếp lưu lượng có đích Y qua X theo định tuyến BGP. Nhưng có một số ứng dụng rất phổ biến mà gói dữ liệu tới X trước rồi mới chảy tới Y. Xác định một ứng dụng như vậy và mô tả gói tin đi theo đường không do định tuyến BGP chỉ định.

**P19.** Ở Hình 5.13, giả sử có mạng stub khác V là khách hàng của ISP A. Giả sử B và C có quan hệ peering, và A là khách hàng của cả B và C. Giả sử A muốn lưu lượng có đích W chỉ đến từ B, và lưu lượng có đích V đến từ B hoặc C. A nên quảng bá tuyến của mình tới B và C thế nào? C nhận các tuyến AS nào?

**P20.** Giả sử AS X và AS Z không nối trực tiếp mà nối qua AS Y. Giả sử X có thỏa thuận peering với Y, và Y có peering với Z. Cuối cùng giả sử Z muốn transit toàn bộ lưu lượng của Y nhưng không muốn transit lưu lượng của X. BGP có cho Z hiện thực chính sách này không?

**P21.** Xét hai cách giao tiếp giữa thực thể quản trị và thiết bị được quản trị: chế độ yêu cầu–phản hồi (request-response) và trapping. Ưu và nhược của hai cách về (1) chi phí (overhead), (2) thời gian thông báo khi sự kiện bất thường xảy ra, và (3) độ bền trước mất thông điệp giữa thực thể quản trị và thiết bị?

**P22.** Ở Mục 5.7, ta thấy nên mang thông điệp SNMP trong datagram UDP không đáng tin. Theo bạn vì sao nhà thiết kế SNMP chọn UDP thay vì TCP làm giao thức vận chuyển cho SNMP?

## Bài tập lập trình Socket 5: ICMP Ping

Ở cuối Chương 2 có bốn bài tập lập trình Socket. Tại đây bạn sẽ thấy bài thứ năm dùng ICMP, giao thức đã thảo luận trong chương này.

Ping là ứng dụng mạng phổ biến dùng để kiểm tra từ xa xem một host cụ thể có đang hoạt động và có thể truy cập không. Nó cũng thường dùng để đo độ trễ (latency) giữa host máy khách và host đích. Ứng dụng hoạt động bằng cách gửi gói ICMP “echo request” (tức gói ping) tới host đích và lắng nghe phản hồi ICMP “echo response” (tức gói pong). Ping đo RTT (round-trip time — thời gian khứ hồi), ghi nhận mất gói, và tính tóm tắt thống kê của nhiều lần trao đổi ping–pong (giá trị nhỏ nhất, trung bình, lớn nhất và độ lệch chuẩn của thời gian khứ hồi). Trong lab này, bạn sẽ viết ứng dụng Ping của riêng mình bằng Python. Ứng dụng sẽ dùng ICMP. Để giữ chương trình đơn giản, bạn sẽ không bám hoàn toàn đặc tả chính thức trong RFC 1739. Lưu ý bạn chỉ cần viết phía máy khách; chức năng phía máy chủ đã có sẵn trong hầu hết hệ điều hành. Chi tiết đầy đủ bài tập cùng các đoạn mã Python quan trọng có tại trang Web http://www.pearsonhighered.com/cs-resources.

## Bài tập lập trình: Định tuyến

Trong bài tập lập trình này, bạn sẽ viết một tập thủ tục “phân tán” hiện thực định tuyến vectơ khoảng cách phân tán bất đồng bộ cho mạng dưới đây. Bạn viết các thủ tục sau sẽ “chạy” bất đồng bộ trong môi trường giả lập của bài tập. Với nút 0, bạn viết các thủ tục:

```
3 — 2 — 0 — 1

7       3       1

        2       1
```

- `rtinit0()`. Thủ tục này được gọi một lần lúc bắt đầu giả lập. `rtinit0()` không có tham số. Nó khởi tạo bảng khoảng cách tại nút 0 phản ánh chi phí trực tiếp 1, 3 và 7 tới nút 1, 2 và 3. Trong hình trên, mọi liên kết hai chiều và chi phí hai chiều giống nhau. Sau khi khởi tạo bảng khoảng cách và cấu trúc dữ liệu khác cần cho thủ tục nút 0, nó gửi cho láng giềng gắn trực tiếp (ở đây là 1, 2 và 3) chi phí đường chi phí nhỏ nhất tới mọi nút mạng khác.

Thông tin chi phí nhỏ nhất này được gửi tới nút láng giềng trong gói cập nhật định tuyến bằng cách gọi thủ tục `tolayer2()`, như mô tả trong bài đầy đủ. Định dạng gói cập nhật định tuyến cũng được mô tả trong bài đầy đủ.

- `rtupdate0(struct rtpkt *rcvdpkt)`. Thủ tục này được gọi khi nút 0 nhận gói định tuyến do một trong các láng giềng gắn trực tiếp gửi tới. Tham số `*rcvdpkt` là con trỏ tới gói nhận được. `rtupdate0()` là “trái tim” của thuật toán vectơ khoảng cách. Giá trị nhận trong gói cập nhật định tuyến từ nút \(i\) khác chứa chi phí đường ngắn nhất hiện tại của \(i\) tới mọi nút mạng khác. `rtupdate0()` dùng các giá trị nhận được để cập nhật bảng khoảng cách của chính nó (theo thuật toán vectơ khoảng cách). Nếu chi phí nhỏ nhất của nó tới nút khác thay đổi do cập nhật, nút 0 báo láng giềng gắn trực tiếp về thay đổi chi phí nhỏ nhất bằng cách gửi gói định tuyến. Nhớ trong thuật toán vectơ khoảng cách, chỉ các nút gắn trực tiếp trao đổi gói định tuyến. Vì vậy nút 1 và 2 giao tiếp với nhau, nhưng nút 1 và 3 không giao tiếp với nhau.

Các thủ tục tương tự được định nghĩa cho nút 1, 2 và 3. Vậy bạn sẽ viết tám thủ tục: `rtinit0()`, `rtinit1()`, `rtinit2()`, `rtinit3()`, `rtupdate0()`, `rtupdate1()`, `rtupdate2()` và `rtupdate3()`. Các thủ tục này cùng hiện thực tính toán phân tán, bất đồng bộ các bảng khoảng cách cho topo và chi phí trên trang trước. Chi tiết đầy đủ bài tập cùng mã C để tạo môi trường giả lập phần cứng/phần mềm có tại http://www.pearsonhighered.com/cs-resource. Phiên bản Java của bài tập cũng có sẵn.

## Bài lab Wireshark: ICMP

Trên trang Web của giáo trình, www.pearsonhighered.com/cs-resources, bạn sẽ tìm bài lab Wireshark khảo sát dùng giao thức ICMP trong lệnh ping và traceroute.

## Phỏng vấn Jennifer Rexford

Jennifer Rexford là Giáo sư Khoa Khoa học Máy tính, Đại học Princeton. Nghiên cứu của bà hướng tới mục tiêu rộng là làm cho mạng máy tính dễ thiết kế và quản trị hơn, với nhấn mạnh đặc biệt vào mạng có thể lập trình (programmable networks). Từ 1996–2004, bà là thành viên phòng Quản trị mạng và Hiệu năng tại AT&T Labs–Research. Khi ở AT&T, bà thiết kế kỹ thuật và công cụ đo lường mạng, kỹ thuật lưu lượng (traffic engineering) và cấu hình Router được triển khai trên lõi AT&T. Jennifer là đồng tác giả cuốn *Web Protocols and Practice: Networking Protocols, Caching, and Traffic Measurement*, xuất bản Addison-Wesley tháng 5 năm 2001. Bà từng là chủ tịch ACM SIGCOMM từ 2003 đến 2007. Bà nhận bằng BSE kỹ thuật điện Princeton năm 1991, và MS, PhD kỹ thuật điện và khoa học máy tính Đại học Michigan năm 1996. Jennifer là người nhận Giải Grace Murray Hopper của ACM cho chuyên gia máy tính trẻ xuất sắc năm 2004, Giải Diễn giả Athena ACM (2016), Giải NCWIT Harrold and Notkin về Nghiên cứu và Cố vấn sau đại học (2017), Giải ACM SIGCOMM vì đóng góp trọn đời (2018), và Giải Internet IEEE (2019). Bà là ACM Fellow (2008), IEEE Fellow (2018), và thành viên Học viện Kỹ thuật Quốc gia Hoa Kỳ (2014). *(Ảnh: Courtesy of Jennifer Rexford)*

**Hãy mô tả một hoặc hai dự án thú vị nhất bạn từng làm trong sự nghiệp. Thách thức lớn nhất là gì?**

Khi tôi còn là nhà nghiên cứu tại AT&T, một nhóm chúng tôi thiết kế cách mới để quản trị định tuyến trong mạng lõi của nhà cung cấp dịch vụ Internet (Internet Service Provider). Theo truyền thống, nhà vận hành mạng cấu hình từng Router riêng lẻ, và các Router chạy giao thức phân tán để tính đường đi qua mạng. Chúng tôi tin quản trị mạng sẽ đơn giản và linh hoạt hơn nếu nhà vận hành có thể điều khiển trực tiếp cách Router chuyển tiếp lưu lượng dựa trên góc nhìn toàn mạng về topo và lưu lượng. Nền tảng điều khiển định tuyến (Routing Control Platform — RCP) chúng tôi thiết kế và xây dựng có thể tính tuyến cho toàn bộ lõi AT&T trên một máy tính thương mại đơn, và có thể điều khiển Router cũ mà không cần sửa đổi. Với tôi, dự án này thú vị vì chúng tôi có ý tưởng gây tranh luận, hệ thống chạy được, và cuối cùng triển khai thật trên mạng vận hành. Vài năm sau, SDN đã trở thành công nghệ chính thống, và các giao thức chuẩn (như OpenFlow) cùng ngôn ngữ (như P4) giúp chỉ cho các Switch bên dưới làm gì dễ hơn nhiều.

**Theo bạn, mạng định nghĩa bằng phần mềm nên tiến hóa thế nào trong tương lai?**

So với quá khứ, phần mềm điều khiển thiết bị mạng có thể do nhiều lập trình viên khác nhau tạo ra, không chỉ ở các công ty bán thiết bị mạng. Tuy nhiên, khác ứng dụng chạy trên máy chủ hay điện thoại thông minh, ứng dụng SDN phải phối hợp để xử lý cùng một lưu lượng. Nhà vận hành mạng không muốn cân bằng tải một phần lưu lượng và định tuyến phần khác; họ muốn cân bằng tải *và* định tuyến, cùng lúc, trên cùng lưu lượng. Các nền tảng SDN tương lai nên có trừu tượng hóa lập trình tốt để ghép nhiều ứng dụng viết độc lập. Rộng hơn, trừu tượng hóa lập trình tốt giúp tạo ứng dụng mà không phải lo chi tiết thấp như mục bảng luồng, bộ đếm lưu lượng, mẫu bit trong tiêu đề gói, v.v. Hơn nữa, dù bộ điều khiển SDN tập trung về mặt logic, mạng vẫn là tập phân tán các thiết bị. Mạng có thể lập trình tương lai nên có trừu tượng hóa tốt để cập nhật tập thiết bị phân tán, để quản trị viên mạng suy luận điều gì xảy ra với gói đang trên đường khi thiết bị được cập nhật. Trừu tượng hóa lập trình cho mạng có thể lập trình là lĩnh vực nghiên cứu liên ngành hấp dẫn giữa mạng máy tính, hệ phân tán và ngôn ngữ lập trình, với cơ hội tác động thực tiễn trong những năm tới.

**Bạn thấy tương lai của mạng và Internet ở đâu?**

Mạng là lĩnh vực hấp dẫn vì ứng dụng và công nghệ nền luôn đổi. Ta không ngừng tái phát minh bản thân! Ai đoán được chỉ mười năm trước sự thống trị của điện thoại thông minh, cho phép người dùng di động truy cập ứng dụng có sẵn cũng như dịch vụ theo vị trí mới? Sự ra đời điện toán đám mây (cloud computing) đang thay đổi căn bản quan hệ giữa người dùng và ứng dụng họ chạy, và cảm biến cùng bộ truyền động nối mạng (“Internet vạn vật” — Internet of Things) đang bật vô số ứng dụng mới (và lỗ hổng bảo mật!). Nhịp đổi mới thật truyền cảm. Mạng bên dưới là thành phần then chốt trong mọi đổi mới này. Nhưng mạng nổi tiếng là “cản đường” — hạn chế hiệu năng, làm giảm độ tin cậy, ràng buộc ứng dụng, và phức tạp hóa triển khai cùng quản trị dịch vụ. Ta nên phấn đấu để mạng tương lai vô hình như không khí ta thở, không bao giờ cản trở ý tưởng mới và dịch vụ có giá trị. Để làm vậy, ta cần nâng mức trừu tượng lên trên từng thiết bị mạng và giao thức (cùng các từ viết tắt đi kèm!), để suy luận về mạng và mục tiêu cấp cao của người dùng như một thể thống nhất.

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Tôi lâu nay ngưỡng mộ Sally Floyd, người làm việc nhiều năm tại Viện Khoa học Máy tính Quốc tế (International Computer Science Institute). Nghiên cứu của bà luôn có mục đích, tập trung thách thức quan trọng đối với Internet. Bà đào sâu câu hỏi khó cho đến khi hiểu vấn đề và không gian giải pháp hoàn toàn, và dành năng lượng đáng kể để “biến ý tưởng thành hiện thực”, ví dụ đưa ý tưởng vào chuẩn giao thức và thiết bị mạng. Bà cũng phục vụ cộng đồng qua vai trò trong nhiều tổ chức chuẩn và nghiên cứu, và tạo công cụ (như bộ mô phỏng ns-2 và ns-3 được dùng rộng rãi) giúp nhà nghiên cứu khác thành công. Bà nghỉ hưu năm 2009 và qua đời năm 2019, nhưng ảnh hưởng của bà với lĩnh vực sẽ còn nhiều năm.

**Bạn khuyên sinh viên muốn theo sự nghiệp khoa học máy tính và mạng thế nào?**

Mạng là lĩnh vực liên ngành bản chất. Áp dụng kỹ thuật từ ngành khác — những bước tiến trong mạng đến từ lý thuyết hàng đợi, lý thuyết trò chơi, lý thuyết điều khiển, hệ phân tán, tối ưu mạng, ngôn ngữ lập trình, học máy, thuật toán, cấu trúc dữ liệu, v.v. Tôi nghĩ thành thạo một lĩnh vực liên quan, hoặc hợp tác chặt với chuyên gia các lĩnh vực đó, là cách tuyệt vời đặt mạng trên nền vững hơn, để học cách xây mạng xứng đáng được xã hội tin cậy. Ngoài các ngành lý thuyết, mạng hấp dẫn vì ta tạo hiện vật thật mà người thật dùng. Thành thạo thiết kế và xây hệ thống — qua kinh nghiệm hệ điều hành, kiến trúc máy tính, v.v. — là cách khác tuyệt vời để khuếch đại kiến thức mạng và góp phần làm thế giới tốt hơn.