# 6.2 Kỹ thuật phát hiện và sửa lỗi (Error-Detection and -Correction Techniques)

phần cứng bộ điều khiển. Ở phía nhận, phần mềm tầng liên kết phản hồi các ngắt của bộ điều khiển (ví dụ do nhận một hoặc nhiều khung dữ liệu), xử lý điều kiện lỗi và chuyển datagram lên tầng mạng. Do đó, tầng liên kết là sự kết hợp của phần cứng và phần mềm — nơi trong ngăn xếp giao thức mà phần mềm gặp phần cứng. [Intel 2020] cung cấp cái nhìn tổng quan dễ đọc (cũng như mô tả chi tiết) về bộ điều khiển XL710 từ góc độ lập trình phần mềm.

Trong mục trước, chúng ta đã lưu ý rằng phát hiện và sửa lỗi ở mức bit — phát hiện và sửa sự hỏng hóc của các bit trong khung dữ liệu tầng liên kết gửi từ nút này đến nút láng giềng vật lý kề khác — là hai dịch vụ mà tầng liên kết thường cung cấp. Chúng ta đã thấy ở Chương 3 rằng dịch vụ phát hiện và sửa lỗi cũng thường được cung cấp ở tầng vận chuyển. Trong mục này, chúng ta sẽ xem xét một vài kỹ thuật đơn giản nhất có thể dùng để phát hiện và, trong một số

![Hình 6.2](images/fig_6_2.png)

*Hình 6.2 ♦ Bộ thích nghi mạng: Mối quan hệ với các thành phần host khác và với chức năng ngăn xếp giao thức*

Host

Bộ nhớ

Bus bo mạch chủ CPU

Bộ điều khiển

Truyền vật lý Bộ thích nghi mạng Liên kết Vật lý Vận chuyển Mạng Liên kết Ứng dụng

trường hợp, sửa các lỗi bit như vậy. Một trình bày đầy đủ về lý thuyết và cài đặt chủ đề này bản thân đã là nội dung của nhiều giáo trình (ví dụ [Schwartz 1980] hoặc [Bertsekas 1991]), và phần trình bày ở đây nhất thiết phải ngắn gọn. Mục tiêu của chúng ta là hình thành cảm giác trực quan về khả năng mà các kỹ thuật phát hiện và sửa lỗi cung cấp, và thấy một vài kỹ thuật đơn giản hoạt động và được dùng trong thực tế ở tầng liên kết như thế nào. Hình 6.3 minh họa bối cảnh cho phần nghiên cứu của chúng ta. Tại nút gửi, dữ liệu D cần được bảo vệ khỏi lỗi bit được bổ sung bằng các bit phát hiện và sửa lỗi (error-detection and -correction bits, EDC). Thông thường, dữ liệu cần bảo vệ không chỉ gồm datagram được chuyển từ tầng mạng xuống để truyền qua liên kết, mà còn gồm thông tin địa chỉ tầng liên kết, số thứ tự và các trường khác trong tiêu đề gói tin (header) của khung liên kết. Cả D và EDC đều được gửi đến nút nhận trong một khung dữ liệu tầng liên kết. Tại nút nhận, một chuỗi bit D′ và EDC′ được nhận. Lưu ý rằng D′ và EDC′ có thể khác D và EDC gốc do bit bị đảo trong quá trình truyền. Thách thức của bên nhận là xác định D′ có giống D gốc hay không, khi nó chỉ nhận được D′ và EDC′. Cách diễn đạt chính xác quyết định của bên nhận trong Hình 6.3 (chúng ta hỏi liệu có phát hiện lỗi hay không, chứ không hỏi liệu lỗi đã xảy ra hay chưa!) là quan trọng. Các kỹ thuật phát hiện và sửa lỗi cho phép bên nhận đôi khi, nhưng không phải lúc nào cũng, phát hiện rằng đã xảy ra lỗi bit. Ngay cả khi dùng các bit phát hiện lỗi vẫn có thể còn lỗi bit không được phát hiện; tức bên nhận có thể không biết thông tin nhận được chứa lỗi bit. Theo hệ quả,

![Hình 6.3](images/fig_6_3.png)

*Hình 6.3 ♦ Kịch bản phát hiện và sửa lỗi*

EDC′ D′ Lỗi được phát hiện Datagram

EDC D d bit dữ liệu

Liên kết dễ lỗi bit mọi bit trong D′ OK? Không Có Datagram

HI

bên nhận có thể chuyển một datagram đã hỏng lên tầng mạng, hoặc không biết nội dung một trường trong tiêu đề gói tin của khung đã bị hỏng. Vì vậy chúng ta muốn chọn sơ đồ phát hiện lỗi giữ xác suất các sự kiện như vậy nhỏ. Nói chung, các kỹ thuật phát hiện và sửa lỗi tinh vi hơn (tức có xác suất cho phép lỗi bit không được phát hiện nhỏ hơn) đi kèm chi phí overhead lớn hơn — cần tính toán nhiều hơn để tính và truyền số bit phát hiện và sửa lỗi lớn hơn. Giờ hãy xem xét ba kỹ thuật phát hiện lỗi trong dữ liệu truyền đi — kiểm tra chẵn lẻ (parity) (để minh họa ý tưởng cơ bản đằng sau phát hiện và sửa lỗi), phương pháp tổng kiểm (checksum) (thường dùng hơn ở tầng vận chuyển), và kiểm tra dư vòng (cyclic redundancy check, CRC) (thường dùng hơn ở tầng liên kết trong bộ thích nghi).

## 6.2.1 Kiểm tra chẵn lẻ (parity)

Có lẽ dạng phát hiện lỗi đơn giản nhất là dùng một bit chẵn lẻ (parity) đơn. Giả sử thông tin cần gửi, D trong Hình 6.4, có d bit. Trong sơ đồ chẵn lẻ (even parity), bên gửi chỉ thêm một bit và chọn giá trị sao cho tổng số bit 1 trong d + 1 bit (thông tin gốc cộng một bit chẵn lẻ) là chẵn. Với sơ đồ lẻ (odd parity), giá trị bit chẵn lẻ được chọn sao cho có số lẻ bit 1. Hình 6.4 minh họa sơ đồ chẵn lẻ, với bit chẵn lẻ đơn được lưu trong một trường riêng. Thao tác của bên nhận cũng đơn giản với một bit chẵn lẻ. Bên nhận chỉ cần đếm số bit 1 trong d + 1 bit nhận được. Nếu tìm thấy số lẻ bit có giá trị 1 với sơ đồ chẵn lẻ, bên nhận biết ít nhất một lỗi bit đã xảy ra. Chính xác hơn, nó biết một số lẻ lỗi bit đã xảy ra. Nhưng điều gì xảy ra nếu có số chẵn lỗi bit? Bạn nên tự thuyết phục mình rằng điều này dẫn đến lỗi không được phát hiện. Nếu xác suất lỗi bit nhỏ và có thể giả định lỗi xảy ra độc lập từ bit này sang bit kế, xác suất nhiều lỗi bit trong một gói tin (packet) sẽ cực nhỏ. Trong trường hợp này, một bit chẵn lẻ có thể đủ. Tuy nhiên, đo lường đã cho thấy, thay vì xảy ra độc lập, lỗi thường gom thành cụm trong các “burst”. Trong điều kiện lỗi burst, xác suất lỗi không được phát hiện trong khung dữ liệu được bảo vệ bằng chẵn lẻ một bit có thể tiệm cận 50 phần trăm [Spragins 1991]. Rõ ràng cần một sơ đồ phát hiện lỗi mạnh hơn (và may mắn là được dùng trong thực tế!). Nhưng trước khi xem các sơ đồ phát hiện lỗi dùng trong thực tế, hãy xét một

![Hình 6.4](images/fig_6_4.png)

*Hình 6.4 ♦ Chẵn lẻ một bit*

```
0 1 1 1 0 0 0 1 1 0 1 0 1 0 1 1 1  d bit dữ liệu  Bit chẵn lẻ
```

khái quát hóa đơn giản của chẵn lẻ một bit sẽ cho chúng ta cái nhìn sâu vào các kỹ thuật sửa lỗi. Hình 6.5 cho thấy khái quát hóa hai chiều của sơ đồ chẵn lẻ một bit. Ở đây, d bit trong D được chia thành i hàng và j cột. Giá trị chẵn lẻ được tính cho mỗi hàng và mỗi cột. i + j + 1 bit chẵn lẻ thu được tạo thành các bit phát hiện lỗi của khung dữ liệu tầng liên kết. Giả sử giờ một lỗi bit đơn xảy ra trong d bit thông tin gốc. Với sơ đồ chẵn lẻ hai chiều này, chẵn lẻ của cả cột và hàng chứa bit bị đảo đều sẽ sai. Bên nhận vì vậy không chỉ phát hiện một lỗi bit đơn đã xảy ra, mà còn dùng chỉ số cột và hàng của cột và hàng có lỗi chẵn lẻ để xác định chính xác bit bị hỏng và sửa lỗi đó! Hình 6.5 cho thấy ví dụ trong đó bit có giá trị 1 ở vị trí (2,2) bị hỏng và chuyển thành 0 — lỗi vừa phát hiện được vừa sửa được ở bên nhận. Dù thảo luận của chúng ta tập trung vào d bit thông tin gốc, một lỗi đơn trong các bit chẵn lẻ cũng phát hiện và sửa được. Chẵn lẻ hai chiều cũng có thể phát hiện (nhưng không sửa!) mọi tổ hợp hai lỗi trong một gói tin. Các tính chất khác của sơ đồ chẵn lẻ hai chiều được khám phá trong các bài tập cuối chương.

![Hình 6.5](images/fig_6_5.png)

*Hình 6.5 ♦ Chẵn lẻ hai chiều*

```
1 0 1 0 1 1

1 1 1 1 0 0

0 1 1 1 0 1

0 0 1 0 1 0 1 0 1 0 1 1

1 0 1 1 0 0

0 1 1 1 0 1

0 0 1 0 1 0  Chẵn lẻ hàng

Lỗi chẵn lẻ

Lỗi chẵn lẻ Không lỗi Lỗi một bit có thể sửa d1,1

d2,1

. . .

di,1

di+1,1 . . .

. . .

. . .

. . .

. . . d1,j

d2,j

. . .

di,j

di+1,j d1,j+1

d2,j+1

. . .

di,j+1

di+1,j+1 Chẵn lẻ cột
```

Khả năng của bên nhận vừa phát hiện vừa sửa lỗi được gọi là sửa lỗi tiến (forward error correction, FEC). Các kỹ thuật này thường dùng trong thiết bị lưu trữ và phát lại âm thanh như đĩa CD âm thanh. Trong môi trường mạng, kỹ thuật FEC có thể dùng độc lập, hoặc kết hợp với kỹ thuật ARQ tầng liên kết tương tự những gì chúng ta đã xem ở Chương 3. Kỹ thuật FEC có giá trị vì chúng có thể giảm số lần truyền lại của bên gửi. Có lẽ quan trọng hơn, chúng cho phép sửa lỗi ngay tại bên nhận. Điều này tránh phải chờ độ trễ lan truyền khứ hồi cần để bên gửi nhận gói tin NAK và gói tin truyền lại lan tới bên nhận — lợi thế có thể quan trọng đối với ứng dụng mạng thời gian thực [Rubenstein 1998] hoặc liên kết (chẳng hạn liên kết không gian sâu) có độ trễ lan truyền dài. Nghiên cứu về dùng FEC trong giao thức điều khiển lỗi gồm [Biersack 1992; Nonnenmacher 1998; Byers 1998; Shacham 1990].

## 6.2.2 Phương pháp tổng kiểm (checksum)

Trong các kỹ thuật tổng kiểm, d bit dữ liệu trong Hình 6.4 được xem như một chuỗi các số nguyên k-bit. Một phương pháp tổng kiểm đơn giản là cộng các số nguyên k-bit này và dùng tổng thu được làm các bit phát hiện lỗi. Tổng kiểm Internet (Internet checksum) dựa trên cách tiếp cận này — các byte dữ liệu được xem như số nguyên 16-bit và được cộng. Phần bù 1 (1s complement) của tổng này tạo thành tổng kiểm Internet được mang trong tiêu đề gói tin của phân đoạn (segment). Như đã thảo luận ở Mục 3.3, bên nhận kiểm tra tổng kiểm bằng cách lấy phần bù 1 của tổng dữ liệu nhận được (gồm cả tổng kiểm) và kiểm tra kết quả có phải toàn bit 0 hay không. Nếu bất kỳ bit nào là 1, báo hiệu có lỗi. RFC 1071 thảo luận thuật toán và cài đặt tổng kiểm Internet chi tiết. Trong giao thức TCP và UDP, tổng kiểm Internet được tính trên mọi trường (gồm cả tiêu đề và trường dữ liệu). Trong IP, tổng kiểm được tính trên tiêu đề IP (vì phân đoạn UDP hoặc TCP có tổng kiểm riêng). Trong giao thức khác, ví dụ XTP [Strayer 1992], một tổng kiểm được tính trên tiêu đề và một tổng kiểm khác trên toàn bộ gói tin. Phương pháp tổng kiểm đòi hỏi overhead gói tin tương đối ít. Ví dụ, tổng kiểm trong TCP và UDP chỉ dùng 16 bit. Tuy nhiên, chúng bảo vệ yếu hơn so với CRC (cyclic redundancy check), được thảo luận bên dưới và thường dùng ở tầng liên kết. Câu hỏi tự nhiên lúc này là: Tại sao tổng kiểm được dùng ở tầng vận chuyển còn CRC được dùng ở tầng liên kết? Hãy nhớ tầng vận chuyển thường được triển khai bằng phần mềm trong host như một phần của hệ điều hành. Vì phát hiện lỗi tầng vận chuyển được triển khai trong phần mềm, điều quan trọng là có sơ đồ phát hiện lỗi đơn giản và nhanh như tổng kiểm. Mặt khác, phát hiện lỗi ở tầng liên kết được triển khai trong phần cứng chuyên dụng trên bộ thích nghi, có thể thực hiện nhanh các phép CRC phức tạp hơn. Feldmeier [Feldmeier 1995] trình bày kỹ thuật cài đặt phần mềm nhanh không chỉ cho mã tổng kiểm có trọng số mà còn cho CRC (xem bên dưới) và các mã khác.

## 6.2.3 Kiểm tra dư vòng (Cyclic Redundancy Check, CRC)

Một kỹ thuật phát hiện lỗi được dùng rộng rãi trong mạng máy tính ngày nay dựa trên mã CRC (CRC codes). Mã CRC còn được gọi là mã đa thức (polynomial codes), vì có thể xem chuỗi bit cần gửi như một đa thức có hệ số là các giá trị 0 và 1 trong chuỗi bit, với các phép toán trên chuỗi bit được hiểu là số học đa thức. Mã CRC hoạt động như sau. Xét khối dữ liệu d-bit, D, mà nút gửi muốn gửi đến nút nhận. Bên gửi và bên nhận trước hết phải thống nhất một mẫu r + 1 bit, gọi là bộ sinh (generator), ký hiệu G. Chúng ta yêu cầu bit có trọng số cao nhất (bên trái nhất) của G là 1. Ý tưởng then chốt đằng sau mã CRC được cho thấy trong Hình 6.6. Với một khối dữ liệu D cho trước, bên gửi sẽ chọn thêm r bit, R, và nối vào D sao cho mẫu d + r bit thu được (hiểu như số nhị phân) chia hết cho G (tức không dư) khi dùng số học modulo-2. Quá trình kiểm tra lỗi với CRC vì vậy đơn giản: Bên nhận chia d + r bit nhận được cho G. Nếu số dư khác không, bên nhận biết đã xảy ra lỗi; ngược lại dữ liệu được chấp nhận là đúng. Mọi tính toán CRC đều làm trong số học modulo-2 không nhớ khi cộng hay mượn khi trừ. Điều này có nghĩa cộng và trừ giống nhau, và đều tương đương phép XOR (exclusive-or) theo từng bit của các toán hạng. Ví dụ,

```
1011 XOR 0101 = 1110

1001 XOR 1101 = 0100
```

Tương tự ta cũng có

```
1011 - 0101 = 1110

1001 - 1101 = 0100
```

Nhân và chia giống như trong số học cơ số 2, trừ mọi phép cộng hoặc trừ cần thiết đều không nhớ hay mượn. Như trong số học nhị phân thông thường,

![Hình 6.6](images/fig_6_6.png)

*Hình 6.6 ♦ CRC*

d bit r bit

D: Bit dữ liệu cần gửi

D # 2^r XOR R R: Bit CRC Mẫu bit

Công thức toán học

nhân với 2^k dịch chuyển mẫu bit sang trái k vị trí. Vì vậy, với D và R cho trước, lượng D # 2^r XOR R tạo ra mẫu d + r bit trong Hình 6.6. Chúng ta sẽ dùng đặc trưng đại số của mẫu d + r bit từ Hình 6.6 trong phần thảo luận bên dưới. Giờ hãy chuyển sang câu hỏi then chốt: bên gửi tính R như thế nào. Hãy nhớ ta muốn tìm R sao cho có n thỏa

D # 2^r XOR R = nG

Tức ta muốn chọn R sao cho G chia D # 2^r XOR R không dư. Nếu XOR (tức cộng modulo-2, không nhớ) R vào cả hai vế phương trình trên, ta được

D # 2^r = nG XOR R

Phương trình này cho biết nếu ta chia D # 2^r cho G, giá trị số dư chính xác là R. Nói cách khác, ta có thể tính R là

R = remainder D # 2^r G

Hình 6.7 minh họa phép tính này với D = 101110, d = 6, G = 1001 và r = 3. Chín bit truyền trong trường hợp này là 101 110 011. Bạn nên tự kiểm tra các phép tính này và cũng kiểm tra rằng thật sự D # 2^r = 101011 # G XOR R.

![Hình 6.7](images/fig_6_7.png)

*Hình 6.7 ♦ Ví dụ tính CRC*

```
1 0 0 1 1 0 1 1 1 0 0 0 0 1 0 1 0 1 1

1 0 0 1 1 0 1 0 0 0 1 0 1 0 1 0 0 1 1 1 0 0 0 0 1 1 0 0 1 0 0 1 1 0 1 0 1 0 0 1 0 1 1  G

D

R
```