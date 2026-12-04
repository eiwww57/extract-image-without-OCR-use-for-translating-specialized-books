# 4.6 Tóm tắt

Trong chương này, ta đã đi qua các chức năng mặt phẳng dữ liệu (data plane) của tầng mạng — các chức năng trên từng bộ định tuyến (Router) xác định cách các gói tin đến trên một trong các liên kết vào của Router được chuyển tiếp sang một trong các liên kết ra của Router đó. Ta bắt đầu bằng cách xem kỹ hoạt động bên trong Router, nghiên cứu chức năng cổng vào và cổng ra cùng chuyển tiếp theo đích (destination-based forwarding), cơ chế chuyển mạch bên trong Router, quản lý hàng đợi gói tin và hơn thế nữa. Ta đã xem cả chuyển tiếp IP truyền thống (chuyển tiếp dựa trên địa chỉ đích của datagram) và chuyển tiếp tổng quát (generalized forwarding) (chuyển tiếp và các chức năng khác có thể thực hiện bằng giá trị trong nhiều trường khác nhau của tiêu đề datagram), và thấy tính linh hoạt của cách tiếp cận sau. Ta cũng nghiên cứu chi tiết giao thức IPv4 và IPv6, cùng địa chỉ hóa Internet — ta thấy chủ đề này sâu sắc, tinh tế và thú vị hơn ta có thể tưởng. Ta kết thúc phần mặt phẳng dữ liệu tầng mạng bằng việc học về hộp trung gian (middlebox) và thảo luận rộng về kiến trúc Internet. Với hiểu biết mới về mặt phẳng dữ liệu tầng mạng, ta sẵn sàng đi sâu mặt phẳng điều khiển (control plane) của tầng mạng ở Chương 5!

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 4

#### Mục 4.1

**R1.** Hãy ôn lại một số thuật ngữ dùng trong giáo trình này. Nhớ rằng tên gọi gói tin tầng vận chuyển là phân đoạn (segment) và tên gọi gói tin tầng liên kết là khung dữ liệu (frame). Tên gọi gói tin tầng mạng là gì? Nhớ rằng cả bộ định tuyến và bộ chuyển mạch tầng liên kết đều được gọi là thiết bị chuyển mạch gói tin (packet switch). Sự khác biệt căn bản giữa bộ định tuyến và bộ chuyển mạch tầng liên kết là gì?

**R2.** Ta đã phân biệt chức năng tầng mạng thành chức năng mặt phẳng dữ liệu và chức năng mặt phẳng điều khiển. Các chức năng chính của mặt phẳng dữ liệu là gì? Của mặt phẳng điều khiển là gì?

**R3.** Ta đã phân biệt chức năng chuyển tiếp (forwarding) và chức năng định tuyến (routing) thực hiện ở tầng mạng. Các khác biệt then chốt giữa định tuyến và chuyển tiếp là gì?

**R4.** Vai trò của bảng chuyển tiếp (forwarding table) trong Router là gì?

**R5.** Ta nói mô hình dịch vụ của tầng mạng “định nghĩa đặc tính vận chuyển end-to-end các gói tin giữa host gửi và host nhận.” Mô hình dịch vụ tầng mạng của Internet là gì? Mô hình dịch vụ Internet đảm bảo gì về giao datagram host-to-host?

#### Mục 4.2

**R6.** Ở Mục 4.2, ta thấy Router thường gồm cổng vào, cổng ra, kết cấu chuyển mạch (switching fabric) và bộ xử lý định tuyến (routing processor). Thành phần nào được hiện thực bằng phần cứng và thành phần nào bằng phần mềm? Vì sao? Quay lại khái niệm mặt phẳng dữ liệu và mặt phẳng điều khiển tầng mạng, phần nào hiện thực bằng phần cứng và phần nào bằng phần mềm? Vì sao?

**R7.** Thảo luận vì sao mỗi cổng vào của Router tốc độ cao lưu một bản sao bóng (shadow copy) của bảng chuyển tiếp.

**R8.** Chuyển tiếp theo đích (destination-based forwarding) có nghĩa là gì? Điều này khác chuyển tiếp tổng quát thế nào (giả sử bạn đã đọc Mục 4.4, trong hai cách tiếp cận, mạng định nghĩa bằng phần mềm (Software-Defined Networking, SDN) chọn cách nào)?

**R9.** Giả sử một gói tin đến khớp hai hoặc nhiều mục trong bảng chuyển tiếp của Router. Với chuyển tiếp theo đích truyền thống, Router áp dụng quy tắc nào để quyết định quy tắc nào trong số đó được dùng để xác định cổng ra mà gói tin đến sẽ được chuyển mạch tới?

**R10.** Ba loại kết cấu chuyển mạch được thảo luận ở Mục 4.2. Liệt kê và mô tả ngắn từng loại. Loại nào, nếu có, có thể gửi nhiều gói tin qua kết cấu song song?

**R11.** Mô tả mất gói tin có thể xảy ra tại cổng vào như thế nào. Mô tả cách loại bỏ mất gói tại cổng vào (không dùng bộ đệm vô hạn).

**R12.** Mô tả mất gói tin có thể xảy ra tại cổng ra như thế nào. Có thể ngăn mất này bằng cách tăng tốc độ kết cấu chuyển mạch không?

**R13.** Chặn đầu hàng (head-of-line blocking, HOL blocking) là gì? Nó xảy ra ở cổng vào hay cổng ra?

**R14.** Ở Mục 4.2, ta đã học các kỷ luật lập lịch gói tin FIFO, ưu tiên (Priority), vòng tròn (Round Robin, RR) và hàng đợi công bằng có trọng số (Weighted Fair Queueing, WFQ). Kỷ luật hàng đợi nào đảm bảo mọi gói tin rời đi theo đúng thứ tự đến?

**R15.** Cho ví dụ cho thấy tại sao nhà vận hành mạng có thể muốn một lớp gói tin được ưu tiên hơn lớp khác.

**R16.** Sự khác biệt thiết yếu giữa lập lịch gói tin RR và WFQ là gì? Có trường hợp (gợi ý: xét trọng số WFQ) RR và WFQ hành xử hoàn toàn giống nhau không?

#### Mục 4.3

**R17.** Giả sử Host A gửi Host B một phân đoạn TCP đóng gói trong datagram IP. Khi Host B nhận datagram, tầng mạng tại Host B biết nên chuyển phân đoạn (tức tải trọng của datagram) cho TCP chứ không phải UDP hay giao thức tầng trên khác bằng cách nào?

**R18.** Trường nào trong tiêu đề IP có thể dùng để đảm bảo gói tin được chuyển tiếp qua không quá \(N\) Router?

**R19.** Nhớ ta đã thấy checksum Internet dùng trong phân đoạn tầng vận chuyển (trong tiêu đề UDP và TCP, Hình 3.7 và 3.29) và trong datagram tầng mạng (tiêu đề IP, Hình 4.17). Xét một phân đoạn tầng vận chuyển đóng gói trong datagram IP. Checksum trong tiêu đề phân đoạn và tiêu đề datagram có được tính trên byte chung nào trong datagram IP không? Giải thích.

**R20.** Khi một datagram lớn bị phân mảnh (fragment) thành nhiều datagram nhỏ hơn, các datagram nhỏ hơn được ghép lại thành một datagram lớn ở đâu?

**R21.** Router có địa chỉ IP không? Nếu có, bao nhiêu?

**R22.** Biểu diễn nhị phân 32 bit tương đương địa chỉ IP 223.1.3.27 là gì?

**R23.** Truy cập một host dùng DHCP để lấy địa chỉ IP, mặt nạ mạng, Router mặc định và địa chỉ IP máy chủ DNS cục bộ. Liệt kê các giá trị này.

**R24.** Giả sử có ba Router giữa host nguồn và host đích. Bỏ qua phân mảnh, một datagram IP gửi từ host nguồn tới host đích sẽ đi qua bao nhiêu giao diện? Có bao nhiêu bảng chuyển tiếp được tra cứu để đưa datagram từ nguồn tới đích?

**R25.** Giả sử một ứng dụng sinh các khối 40 byte dữ liệu mỗi 20 ms, và mỗi khối được đóng gói trong phân đoạn TCP rồi datagram IP. Mỗi datagram bao nhiêu phần trăm là overhead và bao nhiêu phần trăm là dữ liệu ứng dụng?

**R26.** Giả sử bạn mua Router không dây và nối vào modem cáp. Giả sử ISP gán động cho thiết bị đã nối (tức Router không dây của bạn) một địa chỉ IP. Giả sử bạn có năm PC tại nhà dùng 802.11 kết nối không dây tới Router. Địa chỉ IP được gán cho năm PC thế nào? Router không dây có dùng NAT không? Vì sao hay vì sao không?

**R27.** Thuật ngữ “gộp tuyến (route aggregation)” có nghĩa là gì? Vì sao Router thực hiện gộp tuyến có ích?

**R28.** Giao thức “cắm là chạy” (plug-and-play) hay “zeroconf” có nghĩa là gì?

**R29.** Địa chỉ mạng riêng (private network address) là gì? Datagram mang địa chỉ mạng riêng có nên xuất hiện trên Internet công cộng rộng lớn không? Giải thích.

**R30.** So sánh và đối chiếu các trường tiêu đề IPv4 và IPv6. Chúng có trường chung nào không?

**R31.** Người ta nói khi IPv6 đi qua đường hầm (tunnel) qua Router IPv4, IPv6 coi đường hầm IPv4 như giao thức tầng liên kết. Bạn có đồng ý không? Vì sao hay vì sao không?

#### Mục 4.4

**R32.** Chuyển tiếp tổng quát khác chuyển tiếp theo đích thế nào?

**R33.** Khác biệt giữa bảng chuyển tiếp ta gặp trong chuyển tiếp theo đích ở Mục 4.1 và bảng luồng (flow table) của OpenFlow ta gặp ở Mục 4.4 là gì?

**R34.** Thao tác “khớp cộng hành động” (match plus action) của Router hoặc Switch có nghĩa là gì? Trong trường hợp thiết bị chuyển mạch gói tin chuyển tiếp theo đích, cái gì được khớp và hành động nào được thực hiện? Trong trường hợp SDN, nêu ba trường có thể khớp và ba hành động có thể thực hiện.

**R35.** Nêu ba trường tiêu đề trong datagram IP có thể được “khớp” trong chuyển tiếp tổng quát OpenFlow 1.0. Ba trường tiêu đề datagram IP nào không thể được “khớp” trong OpenFlow?

### Bài tập

**P1.** Xét mạng dưới đây.

a. Cho bảng chuyển tiếp tại Router A sao cho mọi lưu lượng có đích host H3 được chuyển tiếp qua giao diện 3.

b. Bạn có thể viết bảng chuyển tiếp tại Router A sao cho mọi lưu lượng từ H1 tới H3 đi qua giao diện 3, trong khi mọi lưu lượng từ H2 tới H3 đi qua giao diện 4 không? (Gợi ý: Đây là câu hỏi bẫy.)

```
        B

A   1   3

2   4   2

D   1

    2   3

    H3  H1

H2  1

    1   2   C
```

**P2.** Giả sử hai gói tin đến hai cổng vào khác nhau của Router đúng cùng thời điểm. Giả sử không có gói tin khác ở bất kỳ đâu trong Router.

a. Giả sử hai gói tin cần chuyển tiếp tới hai cổng ra khác nhau. Có thể chuyển tiếp hai gói tin qua kết cấu chuyển mạch cùng lúc khi kết cấu dùng bus dùng chung không?

b. Giả sử hai gói tin cần chuyển tiếp tới hai cổng ra khác nhau. Có thể chuyển tiếp hai gói tin qua kết cấu chuyển mạch cùng lúc khi kết cấu dùng chuyển mạch qua bộ nhớ không?

c. Giả sử hai gói tin cần chuyển tiếp tới cùng một cổng ra. Có thể chuyển tiếp hai gói tin qua kết cấu chuyển mạch cùng lúc khi kết cấu dùng crossbar không?

**P3.** Ở Mục 4.2.4, người ta nói nếu \(R_{\text{switch}}\) nhanh hơn \(R_{\text{line}}\) gấp \(N\) lần thì chỉ có xếp hàng không đáng kể ở cổng vào, kể cả khi mọi gói tin đều chuyển tiếp tới cùng một cổng ra. Giờ giả sử \(R_{\text{switch}} = R_{\text{line}}\), nhưng mọi gói tin đều chuyển tiếp tới các cổng ra khác nhau. Gọi \(D\) là thời gian truyền một gói tin. Theo hàm của \(D\), độ trễ xếp hàng vào tối đa cho một gói tin là bao nhiêu với kết cấu chuyển mạch (a) qua bộ nhớ, (b) bus, và (c) crossbar?

**P4.** Xét Switch dưới đây. Giả sử mọi datagram có cùng độ dài cố định, Switch hoạt động theo slot đồng bộ, và trong một time slot một datagram có thể chuyển từ cổng vào sang cổng ra. Kết cấu chuyển mạch là crossbar nên tối đa một datagram có thể chuyển tới một cổng ra nhất định trong một time slot, nhưng các cổng ra khác nhau có thể nhận datagram từ các cổng vào khác nhau trong cùng một time slot. Số time slot tối thiểu cần để chuyển các gói tin như hình từ cổng vào tới cổng ra tương ứng là bao nhiêu, với bất kỳ thứ tự lập lịch hàng đợi vào nào (tức không nhất thiết có chặn đầu hàng)? Số slot lớn nhất cần thiết là bao nhiêu, với thứ tự lập lịch xấu nhất bạn có thể nghĩ ra, giả sử hàng đợi vào không rỗng thì không bao giờ nhàn rỗi?

```
X   Y   Kết cấu chuyển mạch   Cổng ra X

                    Cổng ra Y

                    Cổng ra Z   X

                                Y

                                Z
```

**P5.** Giả sử kỷ luật lập lịch WFQ được áp dụng cho bộ đệm hỗ trợ ba lớp, và trọng số là 0,5; 0,25; và 0,25 cho ba lớp.

a. Giả sử mỗi lớp có số lượng lớn gói tin trong bộ đệm. Ba lớp có thể được phục vụ theo trình tự nào để đạt trọng số WFQ? (Với lập lịch vòng tròn, trình tự tự nhiên là 123123123 . . .).

b. Giả sử lớp 1 và 2 có số lượng lớn gói tin trong bộ đệm, và không có gói lớp 3 trong bộ đệm. Ba lớp có thể được phục vụ theo trình tự nào để đạt trọng số WFQ?

**P6.** Xét hình dưới đây. Trả lời các câu sau:

```
Thời gian
Đến
Rời    Gói tin đang phục vụ    Thời gian
1  6  10  2  8  9  3  4  5  7  11  12

t = 0 | t = 2 | t = 4 | t = 6 | t = 8 | t = 10 | t = 12 | t = 14
```

a. Giả sử phục vụ FIFO, chỉ thời điểm gói tin 2 đến 12 mỗi gói rời hàng đợi. Với mỗi gói tin, độ trễ giữa lúc đến và đầu slot mà nó được truyền là bao nhiêu? Trung bình độ trễ này trên cả 12 gói tin là bao nhiêu?

b. Giờ giả sử phục vụ theo ưu tiên, gói tin lẻ là ưu tiên cao và gói tin chẵn là ưu tiên thấp. Chỉ thời điểm gói tin 2 đến 12 mỗi gói rời hàng đợi. Với mỗi gói tin, độ trễ giữa lúc đến và đầu slot mà nó được truyền là bao nhiêu? Trung bình độ trễ này trên cả 12 gói tin là bao nhiêu?

c. Giờ giả sử phục vụ vòng tròn. Giả sử gói tin 1, 2, 3, 6, 11 và 12 thuộc lớp 1, và gói tin 4, 5, 7, 8, 9 và 10 thuộc lớp 2. Chỉ thời điểm gói tin 2 đến 12 mỗi gói rời hàng đợi. Với mỗi gói tin, độ trễ giữa lúc đến và lúc rời là bao nhiêu? Độ trễ trung bình trên cả 12 gói tin là bao nhiêu?

d. Giờ giả sử phục vụ WFQ. Giả sử gói tin lẻ thuộc lớp 1 và gói tin chẵn thuộc lớp 2. Lớp 1 có trọng số WFQ là 2, lớp 2 có trọng số WFQ là 1. Lưu ý có thể không đạt được lịch WFQ lý tưởng như mô tả trong sách, nên chỉ rõ vì sao bạn chọn gói tin cụ thể vào phục vụ ở mỗi time slot. Với mỗi gói tin, độ trễ giữa lúc đến và lúc rời là bao nhiêu? Độ trễ trung bình trên cả 12 gói tin là bao nhiêu?

e. Bạn nhận thấy gì về độ trễ trung bình trong cả bốn trường hợp (FIFO, RR, ưu tiên và WFQ)?

**P7.** Xét lại hình cho P6.

a. Giả sử phục vụ theo ưu tiên, gói tin 1, 4, 5, 6 và 11 là ưu tiên cao. Các gói tin còn lại là ưu tiên thấp. Chỉ các slot mà gói tin 2 đến 12 mỗi gói rời hàng đợi.

b. Giờ giả sử dùng phục vụ vòng tròn, gói tin 1, 4, 5, 6 và 11 thuộc một lớp lưu lượng, các gói tin còn lại thuộc lớp thứ hai. Chỉ các slot mà gói tin 2 đến 12 mỗi gói rời hàng đợi.

c. Giờ giả sử phục vụ WFQ, gói tin 1, 4, 5, 6 và 11 thuộc một lớp lưu lượng, các gói tin còn lại thuộc lớp thứ hai. Lớp 1 có trọng số WFQ là 1, lớp 2 có trọng số WFQ là 2 (lưu ý các trọng số này khác câu trước). Chỉ các slot mà gói tin 2 đến 12 mỗi gói rời hàng đợi. Xem thêm lưu ý ở câu trên về phục vụ WFQ.

**P8.** Xét mạng datagram dùng địa chỉ host 32 bit. Giả sử Router có bốn liên kết, đánh số 0 đến 3, và gói tin được chuyển tiếp tới giao diện liên kết như sau:

| Dải địa chỉ đích | Giao diện liên kết |
| :--- | :--- |
| 11100000 00000000 00000000 00000000 đến 11100000 00111111 11111111 11111111 | 0 |
| 11100000 01000000 00000000 00000000 đến 11100000 01000000 11111111 11111111 | 1 |
| 11100000 01000001 00000000 00000000 đến 11100001 01111111 11111111 11111111 | 2 |
| otherwise | 3 |

a. Đưa bảng chuyển tiếp có năm mục, dùng khớp tiền tố dài nhất (longest prefix matching), chuyển tiếp gói tin tới đúng giao diện liên kết.

b. Mô tả bảng chuyển tiếp của bạn xác định giao diện liên kết thích hợp cho datagram có địa chỉ đích:

- 11001000 10010001 01010001 01010101
- 11100001 01000000 11000011 00111100
- 11100001 10000000 00010001 01110111

**P9.** Xét mạng datagram dùng địa chỉ host 8 bit. Giả sử Router dùng khớp tiền tố dài nhất và có bảng chuyển tiếp:

| Tiền tố khớp | Giao diện |
| :--- | :--- |
| 00 | 0 |
| 010 | 1 |
| 011 | 2 |
| 10 | 2 |
| 11 | 3 |

Với mỗi trong bốn giao diện, cho dải địa chỉ host đích tương ứng và số địa chỉ trong dải.

**P10.** Xét mạng datagram dùng địa chỉ host 8 bit. Giả sử Router dùng khớp tiền tố dài nhất và có bảng chuyển tiếp:

| Tiền tố khớp | Giao diện |
| :--- | :--- |
| 1 | 0 |
| 10 | 1 |
| 111 | 2 |
| otherwise | 3 |

Với mỗi trong bốn giao diện, cho dải địa chỉ host đích tương ứng và số địa chỉ trong dải.

**P11.** Xét Router nối ba mạng con: Mạng con 1, Mạng con 2 và Mạng con 3. Giả sử mọi giao diện trong ba mạng con này phải có tiền tố 223.1.17/24. Giả sử Mạng con 1 phải hỗ trợ ít nhất 60 giao diện, Mạng con 2 ít nhất 90 giao diện, và Mạng con 3 ít nhất 12 giao diện. Đưa ba địa chỉ mạng (dạng a.b.c.d/x) thỏa các ràng buộc này.

**P12.** Ở Mục 4.2.2, có ví dụ bảng chuyển tiếp (dùng khớp tiền tố dài nhất). Viết lại bảng chuyển tiếp này dùng ký hiệu a.b.c.d/x thay cho ký hiệu chuỗi nhị phân.

**P13.** Trong Bài P8, bạn được yêu cầu đưa bảng chuyển tiếp (dùng khớp tiền tố dài nhất). Viết lại bảng chuyển tiếp đó dùng ký hiệu a.b.c.d/x thay cho ký hiệu chuỗi nhị phân.

**P14.** Xét một mạng con có tiền tố 128.119.40.128/26. Cho ví dụ một địa chỉ IP (dạng xxx.xxx.xxx.xxx) có thể gán cho mạng này.

Giả sử một ISP sở hữu khối địa chỉ dạng 128.119.40.64/26. Giả sử ISP muốn tạo bốn mạng con từ khối này, mỗi mạng con có cùng số địa chỉ IP. Tiền tố (dạng a.b.c.d/x) của bốn mạng con là gì?

**P15.** Xét topology ở Hình 4.20. Ký hiệu ba mạng con có host (theo chiều kim đồng hồ bắt đầu lúc 12 giờ) là Mạng A, B và C. Ký hiệu các mạng con không có host là Mạng D, E và F.

a. Gán địa chỉ mạng cho sáu mạng con này, với các ràng buộc: Mọi địa chỉ phải được cấp từ 214.97.254/23; Mạng con A cần đủ địa chỉ cho 250 giao diện; Mạng con B cần đủ cho 120 giao diện; Mạng con C cần đủ cho 120 giao diện. Dĩ nhiên các mạng con D, E và F mỗi mạng phải hỗ trợ hai giao diện. Với mỗi mạng con, phép gán có dạng a.b.c.d/x hoặc a.b.c.d/x – e.f.g.h/y.

b. Dùng câu trả lời phần (a), đưa bảng chuyển tiếp (dùng khớp tiền tố dài nhất) cho mỗi trong ba Router.

**P16.** Dùng dịch vụ whois tại American Registry for Internet Numbers (http://www.arin.net/whois) để xác định các khối địa chỉ IP của ba trường đại học. Dịch vụ whois có thể dùng để xác định chắc chắn vị trí địa lý của một địa chỉ IP cụ thể không? Dùng www.maxmind.com để xác định vị trí máy chủ Web tại mỗi trường đại học này.

**P17.** Giả sử datagram giới hạn 1.500 byte (gồm tiêu đề) giữa host nguồn Host A và host đích Host B. Giả sử tiêu đề IP 20 byte, cần bao nhiêu datagram để gửi tệp MP3 gồm 5 triệu byte? Giải thích cách tính.

**P18.** Xét thiết lập mạng ở Hình 4.25. Giả sử ISP thay vì đó gán cho Router địa chỉ 24.34.112.235 và địa chỉ mạng của mạng gia đình là 192.168.1/24.

a. Gán địa chỉ cho mọi giao diện trong mạng gia đình.

b. Giả sử mỗi host có hai kết nối TCP đang diễn ra, đều tới cổng 80 tại host 128.119.40.86. Đưa sáu mục tương ứng trong bảng dịch NAT (NAT translation table).

**P19.** Giả sử bạn quan tâm phát hiện số host phía sau một NAT. Bạn quan sát tầng IP gắn số nhận dạng (identification number) tuần tự lên mỗi gói IP. Số nhận dạng của gói IP đầu do host sinh ra là số ngẫu nhiên, và số nhận dạng các gói IP sau được gán tuần tự. Giả sử mọi gói IP do host phía sau NAT gửi đều đi ra thế giới bên ngoài.

a. Dựa trên quan sát này, và giả sử bạn có thể đánh hơi mọi gói tin NAT gửi ra ngoài, bạn có thể phác thảo kỹ thuật đơn giản phát hiện số host duy nhất phía sau NAT không? Biện minh.

b. Nếu số nhận dạng không gán tuần tự mà gán ngẫu nhiên, kỹ thuật của bạn còn hoạt động không? Biện minh.

**P20.** Trong bài này, ta khám phá tác động của NAT lên ứng dụng P2P. Giả sử một peer tên Arnold qua truy vấn biết peer tên Bernard có tệp muốn tải. Giả sử Bernard và Arnold đều ở phía sau NAT. Hãy nghĩ kỹ thuật cho Arnold thiết lập kết nối TCP với Bernard mà không cần cấu hình NAT riêng cho ứng dụng. Nếu khó nghĩ ra kỹ thuật như vậy, thảo luận vì sao.

**P21.** Xét mạng SDN OpenFlow ở Hình 4.30. Giả sử hành vi chuyển tiếp mong muốn cho datagram đến tại s2 như sau:

- Mọi datagram đến cổng vào 1 từ host h5 hoặc h6 có đích host h1 hoặc h2 nên được chuyển tiếp qua cổng ra 2;

- Mọi datagram đến cổng vào 2 từ host h1 hoặc h2 có đích host h5 hoặc h6 nên được chuyển tiếp qua cổng ra 1;

- Mọi datagram đến cổng vào 1 hoặc 2 có đích host h3 hoặc h4 nên được giao tới host được chỉ định;

- Host h3 và h4 có thể gửi datagram cho nhau.

Chỉ các mục bảng luồng tại s2 hiện thực hành vi chuyển tiếp này.

**P22.** Xét lại mạng SDN OpenFlow ở Hình 4.30. Giả sử hành vi chuyển tiếp mong muốn cho datagram đến từ host h3 hoặc h4 tại s2 như sau:

- Mọi datagram đến từ host h3 có đích h1, h2, h5 hoặc h6 nên được chuyển tiếp theo chiều kim đồng hồ trong mạng;

- Mọi datagram đến từ host h4 có đích h1, h2, h5 hoặc h6 nên được chuyển tiếp ngược chiều kim đồng hồ trong mạng.

Chỉ các mục bảng luồng tại s2 hiện thực hành vi chuyển tiếp này.

**P23.** Xét lại kịch bản từ P21 ở trên. Đưa mục bảng luồng tại thiết bị chuyển mạch gói tin s1 và s3 sao cho mọi datagram đến có địa chỉ nguồn h3 hoặc h4 được định tuyến tới host đích chỉ trong trường địa chỉ đích của datagram IP. (Gợi ý: Quy tắc bảng chuyển tiếp của bạn nên gồm trường hợp datagram đến có đích host gắn trực tiếp hoặc cần chuyển tiếp tới Router láng giềng để giao host tại đó.)

**P24.** Xét lại mạng SDN OpenFlow ở Hình 4.30. Giả sử ta muốn Switch s2 hoạt động như tường lửa (firewall). Chỉ bảng luồng tại s2 hiện thực các hành vi tường lửa sau (một bảng luồng khác nhau cho mỗi trong bốn hành vi tường lửa dưới đây) cho giao datagram có đích h3 và h4. Bạn không cần chỉ hành vi chuyển tiếp tại s2 chuyển lưu lượng tới Router khác.

- Chỉ lưu lượng đến từ host h1 và h6 được giao tới host h3 hoặc h4 (tức chặn lưu lượng đến từ host h2 và h5).

- Chỉ lưu lượng TCP được phép giao tới host h3 hoặc h4 (tức chặn lưu lượng UDP).

- Chỉ lưu lượng có đích h3 được giao (tức chặn mọi lưu lượng tới h4).

- Chỉ lưu lượng UDP từ h1 có đích h3 được giao. Mọi lưu lượng khác bị chặn.

**P25.** Xét ngăn xếp giao thức Internet ở Hình 1.23 và 4.31. Bạn xem giao thức ICMP là giao thức tầng mạng hay tầng vận chuyển? Biện minh.

## Bài lab Wireshark: IP

Trên trang Web của giáo trình, www.pearsonhighered.com/cs-resources, bạn sẽ tìm bài lab Wireshark khảo sát hoạt động giao thức IP, và đặc biệt định dạng datagram IP.

## Phỏng vấn Vinton G. Cerf

Vinton G. Cerf giữ chức Phó chủ tịch và Nhà truyền bá Internet chính (Chief Internet Evangelist) tại Google từ năm 2005. Trước đó ông làm hơn 15 năm tại MCI ở nhiều vị trí, kết thúc với vai trò Phó chủ tịch cấp cao Chiến lược công nghệ. Ông được biết rộng rãi là đồng thiết kế giao thức TCP/IP và kiến trúc Internet. Trong thời gian từ 1976 đến 1982 tại Cơ quan Dự án Nghiên cứu Tiên tiến Quốc phòng Hoa Kỳ (Defense Advanced Research Projects Agency, DARPA), ông đóng vai trò then chốt dẫn dắt phát triển Internet và các kỹ thuật truyền thông gói tin cùng an ninh liên quan Internet. Ông nhận Huân chương Tự do Tổng thống Hoa Kỳ năm 2005 và Huân chương Công nghệ Quốc gia Hoa Kỳ năm 1997. Ông có bằng BS Toán học Đại học Stanford và MS, PhD khoa học máy tính UCLA. *(Ảnh: Courtesy of Vinton G. Cerf)*

**Điều gì đưa bạn đến với chuyên môn về mạng?**

Cuối thập niên 1960 tôi làm lập trình viên tại UCLA. Công việc được Cơ quan Dự án Nghiên cứu Tiên tiến Quốc phòng Hoa Kỳ (lúc đó gọi ARPA, nay là DARPA) tài trợ. Tôi làm trong phòng thí nghiệm Giáo sư Leonard Kleinrock tại Trung tâm Đo lường Mạng của ARPANet mới thành lập. Nút đầu tiên của ARPANet được lắp tại UCLA ngày 1 tháng 9 năm 1969. Tôi chịu trách nhiệm lập trình máy tính dùng để thu thập thông tin hiệu năng về ARPANet và báo cáo thông tin này để so sánh với mô hình toán học và dự đoán hiệu năng mạng. Một số sinh viên sau đại học khác và tôi được giao phụ trách các giao thức cấp host của ARPAnet — thủ tục và định dạng cho phép nhiều loại máy tính khác nhau trên mạng tương tác với nhau. Đó là cuộc khám phá hấp dẫn vào thế giới mới (với tôi) của điện toán và truyền thông phân tán.

**Khi thiết kế giao thức lần đầu, bạn có tưởng tượng IP sẽ phổ biến như ngày nay không?**

Khi Bob Kahn và tôi bắt đầu làm việc này năm 1973, tôi nghĩ ta chủ yếu tập trung vào câu hỏi trung tâm: Làm sao cho các mạng gói tin không đồng nhất tương tác được với nhau, giả sử ta không thể thay đổi bản thân các mạng? Ta hy vọng tìm cách cho một tập tùy ý các mạng chuyển mạch gói tin được nối với nhau một cách trong suốt, sao cho máy tính host có thể giao tiếp end-to-end mà không phải dịch ở giữa. Tôi nghĩ ta biết mình đang đối mặt công nghệ mạnh mẽ và có thể mở rộng, nhưng tôi nghi ngờ ta có hình ảnh rõ ràng về thế giới khi hàng tỷ máy tính liên kết trên Internet.

**Bạn hình dung tương lai mạng và Internet thế nào? Những thách thức/chướng ngại lớn nào bạn thấy phía trước trong phát triển của chúng?**

Tôi tin Internet và mạng nói chung sẽ tiếp tục bùng nổ. Đã có hàng tỷ thiết bị bật Internet trên Internet, gồm thiết bị gia dụng như điện thoại di động, tủ lạnh, PDA, máy chủ gia đình, tivi, cùng dãy laptop, máy chủ thông thường, v.v. Thách thức lớn gồm hỗ trợ di động, tuổi thọ pin, dung lượng liên kết truy cập mạng, và khả năng mở rộng lõi quang mạng không giới hạn. Mở rộng liên hành tinh của Internet là dự án đang tiến hành tại NASA và các cơ quan vũ trụ khác. Ta vẫn cần bổ sung địa chỉ IPv6 [128 bit] vào định dạng gói IPv4 [địa chỉ 32 bit] gốc. Danh sách còn dài!

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Đồng nghiệp Bob Kahn; cố vấn luận án Gerald Estrin; bạn thân Steve Crocker (ta gặp ở trung học và ông giới thiệu tôi với máy tính năm 1960!); và hàng ngàn kỹ sư vẫn đang tiến hóa Internet ngày nay.

**Bạn có lời khuyên nào cho sinh viên bước vào lĩnh vực mạng/Internet?**

Hãy nghĩ vượt ngoài giới hạn của các hệ thống hiện có — tưởng tượng điều có thể xảy ra; nhưng rồi làm công việc khó để tìm cách từ trạng thái hiện tại tới đó. Dám mơ. “Internet vạn vật” (Internet of Things) là giai đoạn mở rộng Internet lớn tiếp theo. An toàn, bảo mật, riêng tư, độ tin cậy và tự chủ đều cần được chú ý. Mở rộng liên hành tinh của Internet mặt đất bắt đầu như thiết kế suy đoán nhưng đang thành hiện thực. Có thể mất hàng thập kỷ hiện thực từng nhiệm vụ một, nhưng diễn giải lại: “Tầm với của con người nên vượt khả năng nắm bắt, nếu không thì bầu trời để làm gì?”