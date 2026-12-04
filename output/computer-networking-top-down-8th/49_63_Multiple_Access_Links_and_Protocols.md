Các tiêu chuẩn quốc tế đã được định nghĩa cho các bộ sinh 8, 12, 16 và 32 bit, G. Tiêu chuẩn CRC-32 32 bit, đã được nhiều giao thức tầng liên kết của IEEE áp dụng, dùng bộ sinh

G<sub>CRC-32</sub> = 100000100110000010001110110110111

Mỗi tiêu chuẩn CRC đều có thể phát hiện lỗi burst ít hơn r + 1 bit. (Điều này có nghĩa mọi lỗi bit liên tiếp gồm r bit hoặc ít hơn đều được phát hiện.) Hơn nữa, với các giả định thích hợp, một burst dài hơn r + 1 bit được phát hiện với xác suất 1 − 0,5<sup>r</sup>. Mỗi tiêu chuẩn CRC cũng phát hiện được bất kỳ số lẻ lỗi bit nào. Xem [Williams 1993] để biết thảo luận về triển khai kiểm tra CRC. Lý thuyết đằng sau mã CRC và cả các mã mạnh hơn nằm ngoài phạm vi giáo trình này. Tài liệu [Schwartz 1980] là lời giới thiệu xuất sắc về chủ đề này.

# 6.3 Liên kết đa truy cập và các giao thức

Trong phần giới thiệu chương này, chúng ta đã lưu ý có hai loại liên kết mạng: liên kết điểm–điểm và liên kết quảng bá. Liên kết điểm–điểm gồm một bên gửi duy nhất ở đầu này của liên kết và một bên nhận duy nhất ở đầu kia. Nhiều giao thức tầng liên kết được thiết kế cho liên kết điểm–điểm; Giao thức điểm–điểm (Point-to-Point Protocol, PPP) và Điều khiển liên kết dữ liệu tầng cao (High-Level Data Link Control, HDLC) là hai ví dụ như vậy. Loại liên kết thứ hai, liên kết quảng bá, có thể có nhiều nút gửi và nhận cùng kết nối vào một kênh quảng bá chia sẻ duy nhất. Thuật ngữ *quảng bá* ở đây vì khi bất kỳ nút nào truyền một khung dữ liệu, kênh quảng bá khung đó và mỗi nút khác nhận một bản sao. Ethernet và LAN không dây là ví dụ về công nghệ tầng liên kết kiểu quảng bá. Trong mục này, chúng ta tạm lùi khỏi các giao thức tầng liên kết cụ thể và trước hết xem xét một bài toán trung tâm đối với tầng liên kết: làm sao điều phối việc các nút gửi và nhận truy cập một kênh quảng bá chia sẻ — bài toán đa truy cập (multiple access problem). Kênh quảng bá thường được dùng trong LAN, các mạng tập trung về mặt địa lý trong một tòa nhà (hoặc trong khuôn viên công ty hay trường đại học). Vì vậy, cuối mục này chúng ta sẽ xem kênh đa truy cập được dùng trong LAN như thế nào.

Chúng ta đều quen với khái niệm phát sóng — truyền hình đã dùng nó từ khi ra đời. Nhưng truyền hình truyền thống là quảng bá một chiều (tức một nút cố định truyền tới nhiều nút nhận), trong khi các nút trên kênh quảng bá mạng máy tính vừa có thể gửi vừa có thể nhận. Có lẽ phép ví von con người sát hơn với kênh quảng bá là một buổi tiệc cocktail, khi nhiều người tụ tập trong phòng lớn (không khí là môi trường quảng bá) để nói và nghe. Một ví von thứ hai mà nhiều bạn đọc quen thuộc là phòng học — giáo viên và học sinh tương tự chia sẻ cùng một môi trường quảng bá duy nhất. Vấn đề trung tâm trong cả hai kịch bản là xác định ai được nói (tức truyền vào kênh) và khi nào. Là con người, chúng ta đã phát triển một tập giao thức tinh vi để chia sẻ kênh quảng bá:

“Cho mọi người cơ hội được nói.” “Đừng nói cho đến khi được gọi tên.” “Đừng chiếm độc thoại.” “Giơ tay nếu bạn có câu hỏi.” “Đừng chen ngang khi người khác đang nói.” “Đừng ngủ gật khi ai đó đang nói.”

Mạng máy tính tương tự có các giao thức — gọi là giao thức đa truy cập (multiple access protocol) — theo đó các nút điều tiết việc truyền của mình vào kênh quảng bá chia sẻ. Như Hình 6.8 cho thấy, giao thức đa truy cập cần thiết trong rất nhiều bối cảnh mạng, gồm cả mạng truy cập có dây và không dây, và mạng vệ tinh. Về mặt kỹ thuật, mỗi nút truy cập kênh quảng bá qua bộ thích nghi của nó, nhưng trong mục này chúng ta sẽ gọi nút là thiết bị gửi và nhận. Trên thực tế, hàng trăm hoặc thậm chí hàng nghìn nút có thể giao tiếp trực tiếp qua một kênh quảng bá.

![Hình 6.8](images/fig_6_8.png)

*Hình 6.8 ♦ Nhiều kênh đa truy cập khác nhau*

Dây chia sẻ (ví dụ mạng truy cập cáp) · Không dây chia sẻ (ví dụ WiFi) · Vệ tinh · Buổi tiệp cocktail · Đầu cuối (head end)

Vì tất cả nút đều có khả năng truyền khung dữ liệu, hơn hai nút có thể truyền khung đồng thời. Khi điều đó xảy ra, tất cả nút nhận nhiều khung cùng lúc; tức các khung truyền va chạm tại mọi bên nhận. Thông thường, khi có va chạm, không nút nhận nào hiểu được bất kỳ khung nào đã truyền; theo nghĩa nào đó, tín hiệu của các khung va chạm bị lẫn vào nhau không tách rời. Do đó, mọi khung liên quan đến va chạm đều mất, và kênh quảng bá bị lãng phí trong khoảng thời gian va chạm. Rõ ràng, nếu nhiều nút muốn truyền khung thường xuyên, nhiều lần truyền sẽ dẫn đến va chạm và phần lớn băng thông kênh quảng bá bị lãng phí. Để kênh quảng bá làm việc hữu ích khi nhiều nút hoạt động, cần phải điều phối bằng cách nào đó các lần truyền của các nút đang hoạt động. Công việc điều phối này là trách nhiệm của giao thức đa truy cập.

Trong 40 năm qua, hàng nghìn bài báo và hàng trăm luận án tiến sĩ đã được viết về giao thức đa truy cập; khảo sát toàn diện 20 năm đầu của khối tài liệu này là [Rom 1990]. Hơn nữa, nghiên cứu tích cực về giao thức đa truy cập vẫn tiếp tục do không ngừng xuất hiện các loại liên kết mới, đặc biệt liên kết không dây mới. Qua các năm, hàng chục giao thức đa truy cập đã được triển khai trong nhiều công nghệ tầng liên kết. Dù vậy, hầu như mọi giao thức đa truy cập đều có thể xếp vào một trong ba loại: giao thức phân chia kênh (channel partitioning protocol), giao thức truy cập ngẫu nhiên (random access protocol) và giao thức lần lượt (taking-turns protocol). Chúng ta sẽ đề cập ba loại giao thức đa truy cập này trong ba tiểu mục sau.

Hãy kết thúc phần tổng quan bằng cách lưu ý rằng, trong lý tưởng, một giao thức đa truy cập cho kênh quảng bá có tốc độ R bit/giây nên có các đặc tính mong muốn sau:

1. Khi chỉ một nút có dữ liệu cần gửi, nút đó có thông lượng (throughput) R bps.
2. Khi M nút có dữ liệu cần gửi, mỗi nút trong số đó có thông lượng R/M bps. Điều này không nhất thiết có nghĩa mỗi trong M nút luôn có tốc độ tức thời R/M, mà là mỗi nút nên có tốc độ truyền trung bình R/M trong một khoảng thời gian được định nghĩa thích hợp.
3. Giao thức phi tập trung; tức không có nút chủ đại diện cho điểm lỗi đơn lẻ (single point of failure, SPOF) của mạng.
4. Giao thức đơn giản, để triển khai không tốn kém.

## 6.3.1 Giao thức phân chia kênh

Hãy nhớ lại từ thảo luận sớm ở Mục 1.3 rằng đa hợp phân thời (time-division multiplexing, TDM) và đa hợp phân tần (frequency-division multiplexing, FDM) là hai kỹ thuật dồn kênh / phân kênh có thể dùng để phân bổ băng thông (bandwidth) của kênh quảng bá cho mọi nút chia sẻ kênh đó.

Lấy ví dụ, giả sử kênh hỗ trợ N nút và tốc độ truyền của kênh là R bps. TDM chia thời gian thành các khung thời gian (time frame) và tiếp tục chia mỗi khung thời gian thành N khe thời gian (time slot). (Khung thời gian TDM không nên nhầm với đơn vị dữ liệu tầng liên kết trao đổi giữa bộ thích nghi gửi và nhận, cũng gọi là khung dữ liệu. Để giảm nhầm lẫn, trong tiểu mục này chúng ta gọi đơn vị dữ liệu tầng liên kết trao đổi là gói tin.) Mỗi khe thời gian được gán cho một trong N nút. Khi nút có gói tin cần gửi, nó truyền các bit của gói tin trong khe thời gian được gán cho nó trong khung TDM quay vòng. Thông thường, kích thước khe được chọn sao cho một gói tin duy nhất có thể truyền trong thời gian một khe. Hình 6.9 cho thấy ví dụ TDM đơn giản với bốn nút.

Quay lại ví von buổi tiệp cocktail, một buổi tiệp có TDM sẽ cho phép một khách nói trong khoảng thời gian cố định, rồi cho khách khác nói cùng thời lượng, và cứ thế. Khi mọi người đã có lượt nói, mẫu lặp lại. TDM hấp dẫn vì loại bỏ va chạm và hoàn toàn công bằng: mỗi nút có tốc độ truyền chuyên dụng R/N bps trong mỗi khung thời gian. Tuy nhiên, nó có hai nhược điểm lớn. Thứ nhất, một nút bị giới hạn tốc độ trung bình R/N bps ngay cả khi nó là nút duy nhất có gói tin cần gửi. Nhược điểm thứ hai là nút phải luôn chờ đến lượt mình trong trình tự truyền — lần nữa, ngay cả khi nó là nút duy nhất có khung dữ liệu cần gửi. Hãy tưởng tượng khách tiệc là người duy nhất có điều gì đó muốn nói (và hãy tưởng tượng đây là trường hợp hiếm hơn nữa khi mọi người đều muốn nghe điều người đó nói). Rõ ràng TDM sẽ là lựa chọn kém cho giao thức đa truy cập của buổi tiệc cụ thể này.

![Hình 6.9](images/fig_6_9.png)

*Hình 6.9 ♦ Ví dụ TDM và FDM bốn nút*

FDM 4 kHz · Liên kết TDM · 4 kHz · Khe (Slot)

Mọi khe gắn nhãn “2” dành riêng cho một cặp gửi–nhận cụ thể. Khung 1

2 | 2 | 3 | 4 | 1 | 2 | 3 | 4 | 1 | 2 | 3 | 4 | 1 | 2 | 3 | 4

Trong khi TDM chia kênh quảng bá theo thời gian, FDM chia kênh R bps thành các tần số khác nhau (mỗi tần có băng thông R/N) và gán mỗi tần cho một trong N nút. FDM do đó tạo N kênh nhỏ hơn, mỗi kênh R/N bps, từ một kênh lớn hơn duy nhất R bps. FDM vừa chia sẻ ưu điểm vừa chia sẻ nhược điểm của TDM. Nó tránh va chạm và chia băng thông công bằng giữa N nút. Tuy nhiên, FDM cũng chia sẻ nhược điểm chính với TDM — một nút bị giới hạn băng thông R/N, ngay cả khi nó là nút duy nhất có gói tin cần gửi.

Giao thức phân chia kênh thứ ba là đa truy cập phân mã (code division multiple access, CDMA). Trong khi TDM gán khe thời gian và FDM gán tần số cho các nút, CDMA gán một mã khác nhau cho mỗi nút. Mỗi nút sau đó dùng mã duy nhất của mình để mã hóa các bit dữ liệu nó gửi. Nếu các mã được chọn cẩn thận, mạng CDMA có tính chất tuyệt vời là các nút khác nhau có thể truyền đồng thời mà bên nhận tương ứng vẫn nhận đúng các bit dữ liệu đã mã hóa của bên gửi (giả sử bên nhận biết mã của bên gửi) dù có truyền gây nhiễu từ nút khác. CDMA đã được dùng trong hệ thống quân sự từ lâu (nhờ tính chống gây nhiễu) và nay dùng rộng rãi dân sự, đặc biệt trong điện thoại di động. Vì việc dùng CDMA gắn chặt với kênh không dây, chúng ta sẽ hoãn thảo luận chi tiết kỹ thuật CDMA đến Chương 7. Hiện tại, chỉ cần biết các mã CDMA, giống khe thời gian trong TDM và tần số trong FDM, có thể được cấp phát cho người dùng kênh đa truy cập.

## 6.3.2 Giao thức truy cập ngẫu nhiên

Lớp thứ hai rộng của giao thức đa truy cập là giao thức truy cập ngẫu nhiên. Trong giao thức truy cập ngẫu nhiên, nút truyền luôn truyền với tốc độ đầy đủ của kênh, tức R bps. Khi có va chạm, mỗi nút liên quan đến va chạm truyền lại khung dữ liệu (tức gói tin) của mình cho đến khi khung được truyền qua mà không va chạm. Nhưng khi nút gặp va chạm, nó không nhất thiết truyền lại khung ngay lập tức. Thay vào đó nó chờ một độ trễ ngẫu nhiên trước khi truyền lại khung. Mỗi nút trong va chạm chọn độ trễ ngẫu nhiên độc lập. Vì các độ trễ ngẫu nhiên được chọn độc lập, có thể một nút chọn độ trễ đủ nhỏ hơn độ trễ của các nút va chạm khác và do đó có thể đưa khung vào kênh mà không va chạm.

Có hàng chục nếu không hàng trăm giao thức truy cập ngẫu nhiên được mô tả trong tài liệu [Rom 1990; Bertsekas 1991]. Trong mục này chúng ta sẽ mô tả một vài giao thức truy cập ngẫu nhiên thông dụng nhất — các giao thức ALOHA [Abramson 1970; Abramson 1985; Abramson 2009] và các giao thức nghe sóng mang đa truy cập (carrier sense multiple access, CSMA) [Kleinrock 1975b]. Ethernet [Metcalfe 1976] là giao thức CSMA phổ biến và được triển khai rộng rãi.

### Slotted ALOHA

Hãy bắt đầu nghiên cứu giao thức truy cập ngẫu nhiên với một trong các giao thức đơn giản nhất, giao thức slotted ALOHA. Trong mô tả slotted ALOHA, chúng ta giả định:

- Mọi khung dữ liệu gồm đúng L bit.

- Thời gian được chia thành các khe có kích thước L/R giây (tức một khe bằng thời gian truyền một khung).

- Các nút chỉ bắt đầu truyền khung dữ liệu tại đầu các khe.

- Các nút được đồng bộ để mỗi nút biết khi nào các khe bắt đầu.

- Nếu hai khung dữ liệu trở lên va chạm trong một khe, mọi nút phát hiện sự kiện va chạm trước khi khe kết thúc.

Gọi p là một xác suất, tức một số từ 0 đến 1. Hoạt động của slotted ALOHA ở mỗi nút rất đơn giản:

- Khi nút có khung dữ liệu mới cần gửi, nó chờ đến đầu khe tiếp theo và truyền toàn bộ khung trong khe đó.

- Nếu không có va chạm, nút đã truyền thành công khung và do đó không cần xem xét truyền lại khung. (Nút có thể chuẩn bị khung mới để truyền, nếu có.)

- Nếu có va chạm, nút phát hiện va chạm trước cuối khe. Nút truyền lại khung của mình trong mỗi khe tiếp theo với xác suất p cho đến khi khung được truyền mà không va chạm.

Bằng cách truyền lại với xác suất p, chúng ta có nghĩa nút thực tế tung một đồng xu lệch: sự kiện mặt sấp tương ứng với “truyền lại”, xảy ra với xác suất p. Sự kiện mặt ngửa tương ứng với “bỏ qua khe và tung đồng xu lại ở khe sau”; điều này xảy ra với xác suất (1 − p). Mọi nút trong va chạm tung đồng xu độc lập.

Slotted ALOHA có vẻ có nhiều ưu điểm. Khác với phân chia kênh, slotted ALOHA cho phép nút truyền liên tục với tốc độ đầy đủ R khi nút đó là nút hoạt động duy nhất. (Một nút được gọi là *hoạt động* nếu nó có khung dữ liệu cần gửi.) Slotted ALOHA cũng rất phi tập trung, vì mỗi nút phát hiện va chạm và tự quyết định khi nào truyền lại. (Slotted ALOHA tuy nhiên yêu cầu các khe được đồng bộ giữa các nút; chúng ta sẽ sớm thảo luận phiên bản ALOHA không khe, cùng các giao thức CSMA, không nào yêu cầu đồng bộ như vậy.) Slotted ALOHA cũng là giao thức cực kỳ đơn giản.

Slotted ALOHA hoạt động tốt khi chỉ có một nút hoạt động, nhưng nó hiệu quả đến mức nào khi có nhiều nút hoạt động? Ở đây có hai mối quan tâm về hiệu quả. Thứ nhất, như Hình 6.10 cho thấy, khi có nhiều nút hoạt động, một phần nhất định các khe sẽ va chạm và do đó bị “lãng phí”. Mối quan tâm thứ hai là một phần khác các khe sẽ trống vì mọi nút hoạt động không truyền do chính sách truyền xác suất. Chỉ các khe mà đúng một nút truyền là các khe “không bị lãng phí”. Một khe mà đúng một nút truyền được gọi là khe thành công. Hiệu quả của giao thức đa truy cập có khe được định nghĩa là phần phân số dài hạn của các khe thành công trong trường hợp có số lượng lớn nút hoạt động, mỗi nút luôn có nhiều khung dữ liệu cần gửi. Lưu ý rằng nếu không dùng hình thức điều khiển truy cập nào và mỗi nút truyền lại ngay sau mỗi va chạm, hiệu quả sẽ bằng không. Slotted ALOHA rõ ràng tăng hiệu quả trên không, nhưng tăng bao nhiêu?

![Hình 6.10](images/fig_6_10.png)

*Hình 6.10 ♦ Nút 1, 2 và 3 va chạm ở khe đầu. Nút 2 cuối cùng thành công ở khe thứ tư, nút 1 ở khe thứ tám, và nút 3 ở khe thứ chín*

Nút 3 · Nút 2 · Nút 1

Chú thích: C = Khe va chạm · E = Khe trống · S = Khe thành công

2 | 2 | 2 | 1 | 1 | 1 | 1 | 3 | 3 | 3

Thời gian: C | E | C | S | E | C | E | S | S

Chúng ta tiến hành phác thảo suy diễn hiệu quả tối đa của slotted ALOHA. Để suy diễn đơn giản, hãy sửa giao thức một chút và giả định mỗi nút cố gắng truyền một khung dữ liệu trong mỗi khe với xác suất p. (Tức chúng ta giả định mỗi nút luôn có khung cần gửi và nút truyền với xác suất p cho khung mới cũng như cho khung đã từng va chạm.) Giả sử có N nút. Khi đó xác suất một khe cho trước là khe thành công bằng xác suất một trong các nút truyền và N − 1 nút còn lại không truyền. Xác suất một nút cho trước truyền là p; xác suất các nút còn lại không truyền là (1 − p)<sup>N−1</sup>. Do đó, xác suất một nút cho trước thành công là p(1 − p)<sup>N−1</sup>. Vì có N nút, xác suất bất kỳ một trong N nút thành công là Np(1 − p)<sup>N−1</sup>.

Vậy khi có N nút hoạt động, hiệu quả của slotted ALOHA là Np(1 − p)<sup>N−1</sup>. Để có hiệu quả tối đa với N nút hoạt động, ta phải tìm p* tối đa hóa biểu thức này. (Xem bài tập về nhà để có phác thảo suy diễn tổng quát.) Và để có hiệu quả tối đa với số lượng lớn nút hoạt động, ta lấy giới hạn của Np*(1 − p*)<sup>N−1</sup> khi N tiến tới vô cực. (Lần nữa, xem bài tập về nhà.) Sau các phép tính này, ta thấy hiệu quả tối đa của giao thức bằng 1/e = 0,37. Tức khi số lượng lớn nút có nhiều khung dữ liệu cần truyền, thì (ở mức tốt nhất) chỉ 37 phần trăm các khe làm việc hữu ích. Do đó, tốc độ truyền hiệu dụng của kênh không phải R bps mà chỉ 0,37R bps! Phân tích tương tự cũng cho thấy 37 phần trăm khe trống và 26 phần trăm khe có va chạm. Hãy tưởng tượng quản trị viên mạng tội nghiệp đã mua hệ thống slotted ALOHA 100 Mbps, kỳ vọng dùng mạng truyền dữ liệu giữa số lượng lớn người dùng với tốc độ tổng hợp, chẳng hạn 80 Mbps! Mặc dù kênh có khả năng truyền một khung cho trước với tốc độ đầy đủ 100 Mbps của kênh, về dài hạn, thông lượng thành công của kênh này sẽ dưới 37 Mbps.

### ALOHA

Giao thức slotted ALOHA yêu cầu mọi nút đồng bộ truyền để bắt đầu tại đầu khe. Giao thức ALOHA đầu tiên [Abramson 1970] thực ra là giao thức không khe, hoàn toàn phi tập trung. Trong pure ALOHA, khi một khung dữ liệu vừa đến (tức datagram tầng mạng được chuyển xuống từ tầng mạng tại nút gửi), nút ngay lập tức truyền toàn bộ khung vào kênh quảng bá. Nếu khung truyền va chạm với một hoặc nhiều lần truyền khác, nút sau đó ngay lập tức (sau khi truyền xong khung đã va chạm) truyền lại khung với xác suất p. Ngược lại, nút chờ một thời gian truyền khung. Sau khoảng chờ này, nó truyền khung với xác suất p, hoặc chờ (nhàn rỗi) thêm một thời gian khung với xác suất 1 − p.

Để xác định hiệu quả tối đa của pure ALOHA, chúng ta tập trung vào một nút riêng lẻ. Chúng ta sẽ giả định giống phân tích slotted ALOHA và lấy thời gian truyền khung làm đơn vị thời gian. Tại mọi thời điểm cho trước, xác suất một nút đang truyền khung là p. Giả sử khung này bắt đầu truyền tại thời điểm t₀. Như Hình 6.11, để khung này được truyền thành công, không nút nào khác được bắt đầu truyền trong khoảng thời gian [t₀ − 1, t₀]. Một lần truyền như vậy sẽ chồng lấn với phần đầu truyền của khung nút i. Xác suất mọi nút khác không bắt đầu truyền trong khoảng này là (1 − p)<sup>N−1</sup>. Tương tự, không nút nào khác được bắt đầu truyền khi nút i đang truyền, vì lần truyền như vậy sẽ chồng lấn với phần sau truyền của khung nút i. Xác suất mọi nút khác không bắt đầu truyền trong khoảng này cũng là (1 − p)<sup>N−1</sup>. Do đó, xác suất một nút cho trước truyền thành công là p(1 − p)<sup>2(N−1)</sup>. Bằng cách lấy giới hạn như trường hợp slotted ALOHA, ta thấy hiệu quả tối đa của giao thức pure ALOHA chỉ bằng 1/(2e) — đúng một nửa slotted ALOHA. Đây là cái giá phải trả cho giao thức ALOHA hoàn toàn phi tập trung.

![Hình 6.11](images/fig_6_11.png)

*Hình 6.11 ♦ Các lần truyền gây nhiễu trong pure ALOHA*

Thời gian · Sẽ chồng lấn với đầu khung của i · t₀ − 1 | t₀ | t₀ + 1 · Sẽ chồng lấn với cuối khung của i · Khung nút i

### Nghe sóng mang đa truy cập (Carrier Sense Multiple Access, CSMA)

Trong cả slotted và pure ALOHA, quyết định truyền của nút được đưa ra độc lập với hoạt động của các nút khác gắn vào kênh quảng bá. Cụ thể, một nút không chú ý liệu nút khác có đang truyền khi nó bắt đầu truyền hay không, cũng không dừng truyền nếu nút khác bắt đầu gây nhiễu lên truyền của nó. Trong ví von buổi tiệp cocktail, giao thức ALOHA giống khách thô lỗ cứ nói chen bất chấp người khác có đang nói hay không. Là con người, chúng ta có giao thức con người cho phép cư xử lịch sự hơn và đồng thời giảm thời gian “va chạm” khi nói chuyện, từ đó tăng lượng dữ liệu trao đổi. Cụ thể, có hai quy tắc quan trọng cho cuộc trò chuyện lịch sự:

- Nghe trước khi nói. Nếu người khác đang nói, hãy chờ đến khi họ nói xong. Trong thế giới mạng, điều này gọi là nghe sóng mang (carrier sensing) — một nút lắng nghe kênh trước khi truyền. Nếu một khung từ nút khác đang được truyền vào kênh, nút chờ đến khi phát hiện không còn truyền trong một khoảng thời gian ngắn rồi mới bắt đầu truyền.

- Nếu người khác bắt đầu nói cùng lúc, hãy dừng nói. Trong thế giới mạng, điều này gọi là phát hiện va chạm (collision detection) — nút đang truyền lắng nghe kênh trong khi truyền. Nếu phát hiện nút khác đang truyền một khung gây nhiễu, nó dừng truyền và chờ một lượng thời gian ngẫu nhiên trước khi lặp lại chu trình nghe và truyền-khi-rảnh.

Hai quy tắc này được thể hiện trong họ giao thức nghe sóng mang đa truy cập (CSMA) và nghe sóng mang đa truy cập kèm phát hiện va chạm (carrier sense multiple access with collision detection, CSMA/CD) [Kleinrock 1975b; Metcalfe 1976; Lam 1980; Rom 1990]. Nhiều biến thể CSMA và CSMA/CD đã được đề xuất. Ở đây chúng ta xét một vài đặc tính quan trọng và cơ bản nhất của CSMA và CSMA/CD.

Câu hỏi đầu tiên bạn có thể hỏi về CSMA là tại sao, nếu mọi nút đều nghe sóng mang, va chạm vẫn xảy ra ngay từ đầu? Rốt cuộc, một nút sẽ không truyền khi phát hiện nút khác đang truyền. Câu trả lời minh họa tốt nhất bằng sơ đồ không-thời gian [Molle 1987]. Hình 6.12 cho thấy sơ đồ không-thời gian của bốn nút (A, B, C, D) gắn vào bus quảng bá tuyến tính. Trục ngang biểu diễn vị trí mỗi nút trong không gian; trục dọc biểu diễn thời gian. Tại thời điểm t₀, nút B cảm nhận kênh rảnh, vì không nút nào đang truyền. Nút B do đó bắt đầu truyền, với các bit lan theo cả hai hướng dọc môi trường quảng bá. Sự lan truyền xuống của bit B trên Hình 6.12 khi thời gian tăng cho thấy cần một lượng thời gian khác không để bit B thực sự lan (dù gần tốc độ ánh sáng) dọc môi trường quảng bá. Tại thời điểm t₁ (t₁ > t₀), nút D có khung cần gửi. Mặc dù nút B đang truyền tại t₁, các bit B truyền chưa đến D, và do đó D cảm nhận

> **NORM ABRAMSON VÀ ALOHANET (NORM ABRAMSON AND ALOHANET)**
>
> Norm Abramson, kỹ sư tiến sĩ, có đam mê lướt sóng và hứng thú với chuyển gói tin. Sự kết hợp này đưa ông đến Đại học Hawaii năm 1969. Hawaii gồm nhiều đảo núi, khiến lắp đặt và vận hành mạng trên bộ khó khăn. Khi không lướt sóng, Abramson nghĩ cách thiết kế mạng chuyển gói tin qua radio. Mạng ông thiết kế có một host trung tâm và nhiều nút phụ rải rác trên các đảo Hawaii. Mạng có hai kênh, mỗi kênh dùng một dải tần khác nhau. Kênh xuôi phát sóng gói tin từ host trung tâm tới host phụ; kênh ngược gửi gói tin từ host phụ tới host trung tâm. Ngoài gói tin thông tin, host trung tâm còn gửi trên kênh xuôi một xác nhận cho mỗi gói tin nhận thành công từ host phụ. Vì các host phụ truyền gói tin theo cách phi tập trung, va chạm trên kênh ngược là không tránh khỏi. Nhận xét này khiến Abramson nghĩ ra giao thức pure ALOHA, như mô tả trong chương này. Năm 1970, với tài trợ tiếp tục từ ARPA, Abramson nối ALOHAnet của mình vào ARPAnet. Công trình của Abramson quan trọng không chỉ vì đây là ví dụ đầu tiên của mạng gói tin radio, mà còn vì đã truyền cảm hứng cho Bob Metcalfe. Vài năm sau, Metcalfe sửa giao thức ALOHA để tạo giao thức CSMA/CD và mạng LAN Ethernet.

kênh rảnh tại t₁. Theo giao thức CSMA, D do đó bắt đầu truyền khung của mình. Một thời gian ngắn sau, truyền của B bắt đầu gây nhiễu lên truyền của D tại D.

![Hình 6.12](images/fig_6_12.png)

*Hình 6.12 ♦ Sơ đồ không-thời gian của hai nút CSMA có truyền va chạm*

Thời gian · Không gian · t₀ · t₁ · B | C | D · A

Từ Hình 6.12, rõ ràng độ trễ lan truyền đầu-cuối của kênh quảng bá — thời gian tín hiệu lan từ một nút đến nút khác — sẽ đóng vai trò then chốt trong hiệu năng. Độ trễ lan truyền càng dài, khả năng nút đang nghe sóng mang chưa kịp cảm nhận một truyền đã bắt đầu tại nút khác trong mạng càng lớn.

### Nghe sóng mang đa truy cập kèm phát hiện va chạm (CSMA/CD)

Trên Hình 6.12, các nút không thực hiện phát hiện va chạm; cả B và D tiếp tục truyền khung của mình trọn vẹn dù đã xảy ra va chạm. Khi nút thực hiện phát hiện va chạm, nó ngừng truyền ngay khi phát hiện va chạm. Hình 6.13 cho thấy cùng kịch bản với Hình 6.12, ngoại trừ hai nút mỗi nút hủy truyền một thời gian ngắn sau khi phát hiện va chạm. Rõ ràng, thêm phát hiện va chạm vào giao thức đa truy cập sẽ cải thiện hiệu năng giao thức vì không truyền trọn vẹn một khung vô dụng, bị hỏng (do nhiễu từ khung nút khác).

Trước khi phân tích giao thức CSMA/CD, hãy tóm tắt hoạt động của nó từ góc nhìn bộ thích nghi (trong một nút) gắn vào kênh quảng bá:

1. Bộ thích nghi lấy datagram từ tầng mạng, chuẩn bị khung dữ liệu tầng liên kết và đưa khung vào bộ đệm bộ thích nghi.
2. Nếu bộ thích nghi cảm nhận kênh rảnh (tức không có năng lượng tín hiệu vào bộ thích nghi từ kênh), nó bắt đầu truyền khung. Ngược lại, nếu bộ thích nghi cảm nhận kênh bận, nó chờ đến khi không còn năng lượng tín hiệu rồi bắt đầu truyền khung.
3. Trong khi truyền, bộ thích nghi theo dõi sự hiện diện năng lượng tín hiệu từ bộ thích nghi khác dùng kênh quảng bá.

![Hình 6.13](images/fig_6_13.png)

*Hình 6.13 ♦ CSMA kèm phát hiện va chạm*

Thời gian · Thời gian phát hiện va chạm/hủy · Không gian · t₀ · t₁ · B | C | D · A

4. Nếu bộ thích nghi truyền trọn khung mà không phát hiện năng lượng tín hiệu từ bộ thích nghi khác, bộ thích nghi hoàn tất khung. Ngược lại, nếu bộ thích nghi phát hiện năng lượng tín hiệu từ bộ thích nghi khác trong khi truyền, nó hủy truyền (tức dừng truyền khung).
5. Sau khi hủy, bộ thích nghi chờ một lượng thời gian ngẫu nhiên rồi quay lại bước 2.

Nhu cầu chờ một lượng thời gian ngẫu nhiên (thay vì cố định) hy vọng đã rõ — nếu hai nút truyền khung cùng lúc rồi cùng chờ một lượng cố định, chúng sẽ va chạm mãi mãi. Nhưng nên chọn khoảng thời gian ngẫu nhiên từ đâu? Nếu khoảng lớn và số nút va chạm nhỏ, các nút có khả năng chờ lâu (kênh vẫn rảnh) trước khi lặp lại bước nghe và truyền-khi-rảnh. Ngược lại, nếu khoảng nhỏ và số nút va chạm lớn, các giá trị ngẫu nhiên chọn có thể gần như giống nhau và các nút truyền lại va chạm. Chúng ta muốn một khoảng ngắn khi ít nút va chạm và dài khi nhiều nút va chạm.

Thuật toán lùi nhị phân luỹ thừa (binary exponential backoff), dùng trong Ethernet cũng như trong giao thức đa truy cập mạng cáp DOCSIS [DOCSIS 3.1 2014], giải quyết vấn đề này một cách thanh lịch. Cụ thể, khi truyền một khung đã trải qua n lần va chạm, một nút chọn giá trị K ngẫu nhiên từ {0, 1, 2, …, 2<sup>n</sup> − 1}. Do đó, khung càng nhiều lần va chạm, khoảng chọn K càng lớn. Với Ethernet, lượng thời gian nút chờ thực tế là K × 512 bit-time (tức K lần thời gian cần để gửi 512 bit vào Ethernet), và giá trị tối đa n có thể đạt được bị giới hạn ở 10.

Hãy xem một ví dụ. Giả sử một nút cố truyền khung lần đầu và trong khi truyền phát hiện va chạm. Nút sau đó chọn K = 0 với xác suất 0,5 hoặc K = 1 với xác suất 0,5. Nếu chọn K = 0, nó ngay lập tức bắt đầu nghe kênh. Nếu chọn K = 1, nó chờ 512 bit-time (ví dụ 5,12 micro giây với Ethernet 100 Mbps) trước khi bắt đầu chu trình nghe và truyền-khi-rảnh. Sau va chạm thứ hai, K được chọn với xác suất đều từ {0, 1, 2, 3}. Sau ba va chạm, K được chọn với xác suất đều từ {0, 1, 2, 3, 4, 5, 6, 7}. Sau 10 va chạm trở lên, K được chọn với xác suất đều từ {0, 1, 2, …, 1023}. Do đó, kích thước các tập chọn K tăng theo cấp số nhân với số lần va chạm; vì lý do này thuật toán được gọi là lùi nhị phân luỹ thừa.

Chúng ta cũng lưu ý ở đây mỗi khi nút chuẩn bị khung mới để truyền, nó chạy thuật toán CSMA/CD, không xét đến các va chạm có thể đã xảy ra gần đây. Do đó có thể một nút có khung mới ngay lập tức truyền thành công trong khi vài nút khác đang ở trạng thái lùi luỹ thừa.

### Hiệu quả CSMA/CD

Khi chỉ một nút có khung cần gửi, nút có thể truyền với tốc độ đầy đủ của kênh (ví dụ với Ethernet tốc độ điển hình là 10 Mbps, 100 Mbps hoặc 1 Gbps). Tuy nhiên, nếu nhiều nút có khung cần truyền, tốc độ truyền hiệu dụng của kênh có thể thấp hơn nhiều.

Chúng ta định nghĩa hiệu quả CSMA/CD là phần phân số dài hạn thời gian các khung đang được truyền trên kênh mà không va chạm khi có số lượng lớn nút hoạt động, mỗi nút có nhiều khung cần gửi. Để đưa ra xấp xỉ dạng kín của hiệu quả Ethernet, gọi d<sub>prop</sub> là thời gian tối đa tín hiệu lan truyền giữa bất kỳ hai bộ thích nghi nào. Gọi d<sub>trans</sub> là thời gian truyền một khung kích thước tối đa (khoảng 1,2 mili giây với Ethernet 10 Mbps). Suy diễn hiệu quả CSMA/CD nằm ngoài phạm vi sách (xem [Lam 1980] và [Bertsekas 1991]). Ở đây chúng ta chỉ nêu xấp xỉ sau:

$$\text{Hiệu quả} = \frac{1}{1 + 5\, d_{\text{prop}} / d_{\text{trans}}}$$

Từ công thức này ta thấy khi d<sub>prop</sub> tiến tới 0, hiệu quả tiến tới 1. Điều này khớp trực giác rằng nếu độ trễ lan truyền bằng không, các nút va chạm sẽ hủy ngay mà không lãng phí kênh. Cũng vậy, khi d<sub>trans</sub> rất lớn, hiệu quả tiến tới 1. Điều này cũng trực giác vì khi một khung chiếm kênh, nó giữ kênh rất lâu; do đó kênh làm việc hữu ích hầu hết thời gian.

## 6.3.3 Giao thức lần lượt

Hãy nhớ lại hai thuộc tính mong muốn của giao thức đa truy cập là (1) khi chỉ một nút hoạt động, nút hoạt động có thông lượng R bps, và (2) khi M nút hoạt động, mỗi nút hoạt động có thông lượng gần R/M bps. Các giao thức ALOHA và CSMA có thuộc tính thứ nhất nhưng không có thuộc tính thứ hai. Điều này thúc đẩy các nhà nghiên cứu tạo lớp giao thức khác — giao thức lần lượt.

Giống giao thức truy cập ngẫu nhiên, có hàng chục giao thức lần lượt, mỗi giao thức có nhiều biến thể. Chúng ta thảo luận hai giao thức quan trọng hơn ở đây.

Giao thức thứ nhất là giao thức thăm dò (polling protocol). Giao thức thăm dò yêu cầu một trong các nút được chỉ định làm nút chủ (master node). Nút chủ thăm dò từng nút theo vòng bình đẳng (round-robin). Cụ thể, nút chủ trước hết gửi thông điệp tới nút 1, nói rằng nút 1 có thể truyền tối đa một số khung dữ liệu nhất định. Sau khi nút 1 truyền một số khung, nút chủ báo nút 2 có thể truyền tối đa số khung tối đa đó. (Nút chủ có thể xác định nút đã gửi xong khung bằng cách quan sát không còn tín hiệu trên kênh.) Quy trình tiếp tục theo cách này, nút chủ thăm dò từng nút theo chu kỳ. Giao thức thăm dò loại bỏ va chạm và khe trống làm khổ sở giao thức truy cập ngẫu nhiên. Điều này cho phép thăm dò đạt hiệu quả cao hơn nhiều. Nhưng nó cũng có vài nhược điểm. Nhược điểm thứ nhất là giao thức đưa vào độ trễ thăm dò — lượng thời gian cần để báo cho một nút biết nó có thể truyền. Ví dụ, nếu chỉ một nút hoạt động, nút sẽ truyền với tốc độ thấp hơn R bps, vì nút chủ phải thăm dò từng nút không hoạt động mỗi lần nút hoạt động đã gửi số khung tối đa. Nhược điểm thứ hai, có thể nghiêm trọng hơn, là nếu nút chủ hỏng, toàn bộ kênh ngừng hoạt động. Giao thức Bluetooth, chúng ta sẽ học ở Mục 6.3, là ví dụ giao thức thăm dò.

Giao thức lần lượt thứ hai là giao thức truyền token (token-passing protocol). Trong giao thức này không có nút chủ. Một khung dữ liệu nhỏ, chuyên dụng gọi là token được trao đổi giữa các nút theo thứ tự cố định nào đó. Ví dụ, nút 1 có thể luôn gửi token cho nút 2, nút 2 luôn gửi token cho nút 3, và nút N luôn gửi token cho nút 1. Khi nút nhận token, nó chỉ giữ token nếu có khung dữ liệu cần truyền; nếu không, nó ngay lập tức chuyển tiếp token cho nút tiếp theo. Nếu nút có khung cần truyền khi nhận token, nó gửi tối đa số khung tối đa rồi chuyển tiếp token cho nút tiếp theo.

Truyền token phi tập trung và rất hiệu quả. Nhưng nó cũng có vấn đề. Ví dụ, hỏng một nút có thể làm sụp toàn bộ kênh. Hoặc nếu nút vô tình không giải phóng token, cần thủ tục phục hồi để đưa token quay lại lưu thông. Qua các năm nhiều giao thức truyền token đã được phát triển, gồm giao thức Giao diện dữ liệu phân tán sợi quang (Fiber Distributed Data Interface, FDDI) [Jain 1994] và giao thức vòng token IEEE 802.5 [IEEE 802.5 2012], và mỗi giao thức phải giải quyết những vấn đề nan giải này cùng các vấn đề khác.

## 6.3.4 DOCSIS: Giao thức tầng liên kết cho truy cập Internet cáp

Trong ba tiểu mục trước, chúng ta đã học ba lớp rộng của giao thức đa truy cập: giao thức phân chia kênh, giao thức truy cập ngẫu nhiên và giao thức lần lượt. Mạng truy cập cáp là nghiên cứu tình huống xuất sắc ở đây, vì ta sẽ thấy khía cạnh của cả ba lớp giao thức đa truy cập trong mạng truy cập cáp!

Hãy nhớ lại từ Mục 1.2.1 rằng mạng truy cập cáp thường nối vài nghìn modem cáp dân cư tới Hệ thống chấm dứt modem cáp (Cable Modem Termination System, CMTS) tại đầu cuối mạng cáp. Đặc tả Giao diện dịch vụ dữ liệu qua cáp (Data-Over-Cable Service Interface Specifications, DOCSIS) [DOCSIS 3.1 2014; Hamzeh 2015] quy định kiến trúc mạng dữ liệu cáp và các giao thức của nó. DOCSIS dùng FDM để chia các phân đoạn mạng xuôi (CMTS tới modem) và ngược (modem tới CMTS) thành nhiều kênh tần số. Mỗi kênh xuôi rộng từ 24 MHz đến 192 MHz, với thông lượng tối đa khoảng 1,6 Gbps mỗi kênh; mỗi kênh ngược có độ rộng kênh từ 6,4 MHz đến 96 MHz, với thông lượng ngược tối đa khoảng 1 Gbps. Mỗi kênh xuôi và ngược là một kênh quảng bá. Khung truyền trên kênh xuôi bởi CMTS được mọi modem cáp nhận kênh đó nhận; vì chỉ một CMTS truyền vào kênh xuôi, không có bài toán đa truy cập. Chiều ngược thì thú vị và thách thức kỹ thuật hơn, vì nhiều modem cáp chia sẻ cùng kênh ngược (tần số) tới CMTS và do đó có thể xảy ra va chạm.

Như Hình 6.14 minh họa, mỗi kênh ngược được chia thành các khoảng thời gian (giống TDM), mỗi khoảng chứa một chuỗi mini-khe trong đó modem cáp có thể truyền tới CMTS. CMTS cấp quyền rõ ràng cho từng modem cáp truyền trong các mini-khe cụ thể. CMTS làm điều này bằng cách gửi thông điệp điều khiển gọi là thông điệp MAP trên kênh xuôi để chỉ định modem cáp nào (có dữ liệu cần gửi) có thể truyền trong mini-khe nào cho khoảng thời gian được chỉ định trong thông điệp điều khiển. Vì mini-khe được cấp phát rõ ràng cho modem cáp, CMTS đảm bảo không có truyền va chạm trong một mini-khe.

Nhưng CMTS biết modem cáp nào có dữ liệu cần gửi ban đầu như thế nào? Việc này được thực hiện bằng cách cho modem cáp gửi khung yêu cầu mini-khe tới CMTS trong một tập mini-khe đặc biệt dành cho mục đích này, như Hình 6.14 cho thấy. Các khung yêu cầu mini-khe được truyền theo cách truy cập ngẫu nhiên nên có thể va chạm với nhau. Modem cáp không thể nghe xem kênh ngược có bận hay không cũng không phát hiện va chạm. Thay vào đó, modem cáp suy luận khung yêu cầu mini-khe của mình đã va chạm nếu không nhận được phản hồi cho phân bổ yêu cầu trong thông điệp điều khiển xuôi tiếp theo. Khi suy luận có va chạm, modem cáp dùng lùi nhị phân luỹ thừa.

![Hình 6.14](images/fig_6_14.png)

*Hình 6.14 ♦ Kênh ngược và xuôi giữa CMTS và modem cáp*

Cư dân có modem cáp · Mini-khe chứa khung yêu cầu mini-khe · Mini-khe được gán chứa khung dữ liệu ngược modem cáp · Đầu cuối cáp · Khung MAP cho khoảng [t₁, t₂] · CMTS · Kênh xuôi i · Kênh ngược j · t₁ · t₂