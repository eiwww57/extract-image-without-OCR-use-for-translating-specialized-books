# 8.3 Tính toàn vẹn thông điệp và chữ ký số

An ninh của RSA dựa trên việc chưa có thuật toán nào được biết đến có thể phân tích nhanh một số — trong trường hợp này là giá trị công khai *n* — thành hai số nguyên tố *p* và *q*. Nếu biết *p* và *q*, thì với giá trị công khai *e* đã cho, ta có thể dễ dàng tính khóa bí mật *d*. Mặt khác, chưa biết liệu có tồn tại thuật toán nhanh để phân tích một số hay không, và theo nghĩa đó, an ninh của RSA không được đảm bảo tuyệt đối. Với những tiến bộ gần đây trong điện toán lượng tử và các thuật toán phân tích nhanh cho máy tính lượng tử đã được công bố, có lo ngại rằng RSA có thể không còn an toàn mãi mãi [MIT TR 2019]. Tuy nhiên, việc hiện thực hóa thực tế các thuật toán này dường như vẫn còn rất xa trong tương lai. Một thuật toán mã hóa khóa công khai phổ biến khác là thuật toán Diffie-Hellman, chúng ta sẽ lướt qua ngắn gọn trong các bài tập cuối chương. Diffie-Hellman không linh hoạt bằng RSA ở chỗ không thể dùng để mã hóa thông điệp có độ dài tùy ý; tuy nhiên, nó có thể dùng để thiết lập khóa phiên đối xứng, rồi khóa phiên này lại được dùng để mã hóa thông điệp.

Ở mục trước, chúng ta đã thấy mã hóa có thể cung cấp tính bí mật cho hai thực thể đang giao tiếp. Ở mục này, ta chuyển sang chủ đề mật mã quan trọng không kém: đảm bảo **tính toàn vẹn thông điệp (message integrity)** (còn gọi là xác thực thông điệp — *message authentication*). Cùng với tính toàn vẹn thông điệp, trong mục này chúng ta cũng thảo luận hai chủ đề liên quan: chữ ký số và xác thực đầu cuối (*end-point authentication*). Chúng ta định nghĩa bài toán tính toàn vẹn thông điệp — một lần nữa — bằng Alice và Bob. Giả sử Bob nhận một thông điệp (có thể đã mã hóa hoặc ở dạng văn bản thuần) và anh tin rằng thông điệp do Alice gửi. Để xác thực thông điệp này, Bob cần kiểm chứng:

1. Thông điệp thực sự xuất phát từ Alice.
2. Thông điệp không bị chỉnh sửa trên đường tới Bob.

Chúng ta sẽ thấy ở các Mục 8.4 đến 8.7 rằng bài toán tính toàn vẹn thông điệp là mối quan tâm then chốt trong hầu hết giao thức mạng an toàn. Lấy một ví dụ cụ thể: xét mạng máy tính dùng thuật toán định tuyến trạng thái liên kết (như OSPF) để xác định tuyến giữa từng cặp bộ định tuyến (Router) trong mạng (xem Chương 5). Trong thuật toán trạng thái liên kết, mỗi bộ định tuyến cần phát sóng thông điệp trạng thái liên kết tới mọi bộ định tuyến khác trong mạng. Thông điệp trạng thái liên kết của một bộ định tuyến gồm danh sách các láng giềng kết nối trực tiếp và chi phí trực tiếp tới các láng giềng đó. Khi một bộ định tuyến nhận thông điệp trạng thái liên kết từ tất cả bộ định tuyến còn lại, nó có thể lập bản đồ đầy đủ của mạng, chạy thuật toán định tuyến chi phí nhỏ nhất và cấu hình bảng chuyển tiếp. Một tấn công tương đối dễ đối với thuật toán định tuyến là Trudy phát tán thông điệp trạng thái liên kết giả với thông tin trạng thái liên kết sai. Vì vậy cần có tính toàn vẹn thông điệp — khi bộ định tuyến B nhận thông điệp trạng thái liên kết từ bộ định tuyến A, B phải xác minh rằng A thực sự tạo thông điệp đó và hơn nữa không ai chỉnh sửa thông điệp trên đường truyền.

Trong mục này, chúng ta mô tả một kỹ thuật tính toàn vẹn thông điệp phổ biến được nhiều giao thức mạng an toàn sử dụng. Nhưng trước khi làm vậy, ta cần đề cập thêm một chủ đề quan trọng trong mật mã — các hàm băm mật mã học.

## 8.3.1 Hàm băm mật mã học

Như Hình 8.7 minh họa, một **hàm băm (hash function)** nhận đầu vào *m* và tính một chuỗi cố định kích thước *H(m)* gọi là giá trị băm (*hash*). Kiểm tra tổng Internet (Chương 3) và CRC (Chương 6) đều thỏa định nghĩa này. Hàm băm mật mã học phải có thêm tính chất sau:

- Về mặt tính toán, không khả thi khi tìm hai thông điệp khác nhau *x* và *y* sao cho *H(x) = H(y)*.

Nói không chính thức, tính chất này có nghĩa là kẻ xâm nhập không thể thay thế một thông điệp bằng thông điệp khác được bảo vệ bởi hàm băm. Tức là nếu (*m*, *H(m)*) là thông điệp và giá trị băm do bên gửi tạo, thì kẻ xâm nhập không thể giả mạo nội dung của thông điệp khác *y* có cùng giá trị băm với thông điệp gốc. Hãy tự thuyết phục rằng một kiểm tra tổng đơn giản, như kiểm tra tổng Internet, sẽ là một hàm băm mật mã học kém. Thay vì thực hiện số học bù 1 (như kiểm tra tổng Internet), ta tính kiểm tra tổng bằng cách coi mỗi ký tự là một byte và cộng các byte theo các khối 4 byte một lần. Giả sử Bob nợ Alice 100,99 đô-la và gửi cho Alice một IOU gồm chuỗi văn bản «IOU100.99BOB.» Biểu diễn ASCII (theo ký hiệu thập lục phân) của các chữ cái này là 49, 4F, 55, 31, 30, 30, 2E, 39, 39, 42, 4F, 42. Phần trên của Hình 8.8 cho thấy kiểm tra tổng 4 byte của thông điệp này là B2 C1 D2 AC. Một thông điệp hơi khác (và đắt đỏ hơn nhiều đối với Bob)

![Hình 8.7](images/fig_8_7.png)

*Hình 8.7 ♦ Hàm băm*

Nhãn trên hình: Hàm băm nhiều-đối-một; Thông điệp dài: *m*; «Dear Alice: This is a VERY long letter since there is so much to say.....»; Bob; Giá trị băm cố định độ dài: *H(m)*; Opgmdvboijrtnsd gghPPdogm;lcvkb.

được thể hiện ở nửa dưới của Hình 8.8. Hai thông điệp «IOU100.99BOB» và «IOU900.19BOB» có cùng kiểm tra tổng. Vì vậy, thuật toán kiểm tra tổng đơn giản này vi phạm yêu cầu ở trên. Cho dữ liệu gốc, việc tìm một tập dữ liệu khác có cùng kiểm tra tổng là đơn giản. Rõ ràng, vì mục đích an ninh, ta cần hàm băm mạnh hơn kiểm tra tổng. Thuật toán băm MD5 của Ron Rivest [RFC 1321] hiện được dùng rộng rãi. Nó tính giá trị băm 128 bit qua bốn bước: bước đệm (thêm một bit 1 rồi đủ số bit 0 để độ dài thông điệp thỏa điều kiện nhất định), bước nối thêm (nối biểu diễn 64 bit độ dài thông điệp trước khi đệm), khởi tạo bộ tích lũy, và bước lặp cuối trong đó các khối 16 từ của thông điệp được xử lý (biến dạng) trong bốn vòng. Mô tả MD5 (kèm mã nguồn C) xem [RFC 1321]. Thuật toán băm lớn thứ hai đang dùng phổ biến là Secure Hash Algorithm (SHA-1) [FIPS 1995]. Thuật toán này dựa trên nguyên tắc tương tự thiết kế MD4 [RFC 1320], tiền thân của MD5. SHA-1, một tiêu chuẩn liên bang của Mỹ, bắt buộc dùng khi cần hàm băm mật mã học cho ứng dụng liên bang. Nó tạo bản tóm lược thông điệp (*message digest*) 160 bit. Độ dài đầu ra lớn hơn làm SHA-1 an toàn hơn.

## 8.3.2 Mã xác thực thông điệp (MAC)

Giờ ta quay lại bài toán tính toàn vẹn thông điệp. Đã hiểu hàm băm, hãy thử cách đầu tiên để thực hiện tính toàn vẹn thông điệp:

![Hình 8.8](images/fig_8_8.png)

*Hình 8.8 ♦ Thông điệp ban đầu và thông điệp gian lận có cùng kiểm tra tổng!*

Nhãn trên hình — Thông điệp 1: I O U 1 0 0 . 9 9 B O B; Biểu diễn ASCII: 49 | 4F | 55 | 31 30 | 30 | 2E | 39 39 | 42 | 4F | 42; Kiểm tra tổng: B2 | C1 | D2 | AC. Thông điệp 2: I O U 9 0 0 . 1 9 B O B; Biểu diễn ASCII: 49 | 4F | 55 | 39 30 | 30 | 2E | 31 39 | 42 | 4F | 42; Kiểm tra tổng: B2 | C1 | D2 | AC.

1. Alice tạo thông điệp *m* và tính giá trị băm *H(m)* (ví dụ bằng SHA-1).
2. Alice nối *H(m)* vào thông điệp *m*, tạo thông điệp mở rộng (*m*, *H(m)*), và gửi thông điệp mở rộng tới Bob.
3. Bob nhận thông điệp mở rộng (*m*, *h*) và tính *H(m)*. Nếu *H(m) = h*, Bob kết luận mọi thứ ổn.

Cách tiếp cận này hiển nhiên có lỗ hổng. Trudy có thể tạo thông điệp giả *m′* trong đó cô ta tự xưng là Alice, tính *H(m′)*, và gửi Bob (*m′*, *H(m′)*). Khi Bob nhận thông điệp, bước 3 vẫn khớp, nên Bob không nghi ngờ có chuyện bất thường. Để đảm bảo tính toàn vẹn thông điệp, ngoài hàm băm mật mã học, Alice và Bob cần một bí mật dùng chung *s*. Bí mật dùng chung này, không gì khác hơn một chuỗi bit, được gọi là khóa xác thực (*authentication key*). Dùng bí mật dùng chung, tính toàn vẹn thông điệp thực hiện như sau:

1. Alice tạo thông điệp *m*, nối *s* với *m* để tạo *m* + *s*, và tính giá trị băm *H(m* + *s)* (ví dụ bằng SHA-1). *H(m* + *s)* được gọi là **mã xác thực thông điệp (MAC)** — *message authentication code*.
2. Alice nối MAC vào thông điệp *m*, tạo thông điệp mở rộng (*m*, *H(m* + *s)*), và gửi thông điệp mở rộng tới Bob.
3. Bob nhận thông điệp mở rộng (*m*, *h*) và, biết *s*, tính MAC *H(m* + *s)*. Nếu *H(m* + *s)* = *h*, Bob kết luận mọi thứ ổn.

Tóm tắt quy trình được trình bày ở Hình 8.9. Bạn đọc nên lưu ý: MAC ở đây (viết tắt của *message authentication code*) không trùng với MAC trong giao thức tầng liên kết (viết tắt của *medium access control*)! Một ưu điểm của MAC là không cần thuật toán mã hóa. Thực tế, trong nhiều ứng dụng, kể cả thuật toán định tuyến trạng thái liên kết đã mô tả, các thực thể giao tiếp chỉ quan tâm tính toàn vẹn thông điệp và

![Hình 8.9](images/fig_8_9.png)

*Hình 8.9 ♦ Mã xác thực thông điệp (MAC)*

Nhãn trên hình — Chú thích: = Thông điệp; = Bí mật dùng chung; *H(m+s)*; Internet; So sánh; các khối *m*, *s*, *H(.)*.

không quan tâm tính bí mật thông điệp. Dùng MAC, các thực thể có thể xác thực thông điệp gửi cho nhau mà không phải tích hợp thuật toán mã hóa phức tạp vào quy trình đảm bảo tính toàn vẹn. Như bạn có thể đoán, qua nhiều năm đã có nhiều tiêu chuẩn MAC khác nhau được đề xuất. Tiêu chuẩn phổ biến nhất hiện nay là HMAC, có thể dùng với MD5 hoặc SHA-1. HMAC thực tế đưa dữ liệu và khóa xác thực qua hàm băm hai lần [Kaufman 2002; RFC 2104]. Vẫn còn một vấn đề quan trọng: làm sao phân phối khóa xác thực dùng chung tới các thực thể giao tiếp? Ví dụ, trong thuật toán định tuyến trạng thái liên kết, ta cần phân phối khóa xác thực bí mật tới từng bộ định tuyến trong hệ tự trị. (Lưu ý: các bộ định tuyến có thể dùng chung một khóa xác thực.) Quản trị viên mạng có thể thực hiện bằng cách đến tận từng bộ định tuyến. Hoặc, nếu quản trị viên mạng là người lười, và nếu mỗi bộ định tuyến có khóa công khai riêng, quản trị viên có thể phân phối khóa xác thực tới bất kỳ bộ định tuyến nào bằng cách mã hóa khóa đó bằng khóa công khai của bộ định tuyến rồi gửi khóa đã mã hóa qua mạng tới bộ định tuyến.

## 8.3.3 Chữ ký số

Hãy nghĩ xem trong tuần qua bạn đã ký tên lên giấy bao nhiêu lần. Bạn ký séc, biên nhận thẻ tín dụng, tài liệu pháp lý và thư. Chữ ký của bạn chứng minh rằng chính bạn (chứ không phải người khác) đã xác nhận và/hoặc đồng ý với nội dung tài liệu. Trong thế giới số, người ta thường muốn chỉ rõ chủ sở hữu hoặc người tạo tài liệu, hoặc thể hiện sự đồng thuận với nội dung tài liệu. **Chữ ký số (digital signature)** là kỹ thuật mật mã để đạt các mục tiêu đó trong thế giới số. Cũng như chữ ký tay, ký số cần thực hiện theo cách có thể kiểm chứng và không thể giả mạo. Tức là phải chứng minh được tài liệu do một cá nhân ký thực sự do cá nhân đó ký (chữ ký phải kiểm chứng được) và chỉ cá nhân đó mới có thể ký tài liệu (chữ ký không thể giả mạo). Giờ ta xét cách thiết kế sơ đồ chữ ký số. Khi Bob ký một thông điệp, Bob phải đặt lên thông điệp điều gì đó duy nhất của anh ấy. Bob có thể cân nhắc gắn một MAC cho chữ ký, trong đó MAC tạo bằng cách nối khóa của anh (duy nhất với Bob) vào thông điệp rồi lấy giá trị băm. Nhưng để Alice kiểm chứng chữ ký, cô cũng phải có bản sao khóa, khi đó khóa không còn duy nhất với Bob. Vì vậy MAC không giải quyết được vấn đề ở đây. Nhớ lại: với mật mã khóa công khai, Bob có cả khóa công khai và khóa riêng, và cả hai đều duy nhất với Bob. Do đó mật mã khóa công khai là ứng cử viên xuất sắc cho chữ ký số. Ta xem cách thực hiện. Giả sử Bob muốn ký số một tài liệu *m*. Ta có thể coi tài liệu là một tệp hoặc thông điệp Bob sẽ ký và gửi. Như Hình 8.10, để ký tài liệu này, Bob chỉ cần dùng khóa riêng *K_B^−* để tính

*K_B^−*(*m*). Ban đầu có vẻ lạ khi Bob dùng khóa riêng (như ta đã thấy ở Mục 8.2, dùng để giải mã thông điệp đã mã hóa bằng khóa công khai của anh) để ký tài liệu. Nhưng nhớ rằng mã hóa và giải mã chỉ là các phép toán (lũy thừa bậc *e* hoặc *d* trong RSA; xem Mục 8.2), và mục tiêu của Bob không phải làm rối hay che nội dung tài liệu, mà ký tài liệu theo cách kiểm chứng được và không thể giả mạo. Chữ ký số của Bob cho tài liệu là *K_B^−*(*m*). Chữ ký số *K_B^−*(*m*) có đáp ứng yêu cầu kiểm chứng được và không giả mạo không? Giả sử Alice có *m* và *K_B^−*(*m*). Cô muốn chứng minh tại tòa (vì hay kiện tụng) rằng Bob thực sự đã ký tài liệu và chỉ Bob mới có thể ký. Alice lấy khóa công khai của Bob, *K_B^+*, áp dụng lên chữ ký số *K_B^−*(*m*) gắn với tài liệu *m*. Tức cô tính *K_B^+*(*K_B^−*(*m*)), và voilà — với một loạt động tác kịch tính — cô thu được *m*, khớp chính xác tài liệu gốc! Alice lập luận chỉ Bob mới có thể ký tài liệu, vì các lý do sau:

- Bất kỳ ai ký thông điệp phải đã dùng khóa riêng *K_B^−* khi tính chữ ký *K_B^−*(*m*), sao cho *K_B^+*(*K_B^−*(*m*)) = *m*.
- Chỉ Bob mới có thể biết khóa riêng *K_B^−*. Nhớ từ thảo luận RSA ở Mục 8.2: biết khóa công khai *K_B^+* không giúp học được khóa riêng *K_B^−*. Vì vậy chỉ người đã tạo cặp khóa (*K_B^+*, *K_B^−*) ngay từ đầu — Bob — mới có thể biết *K_B^−*. (Lưu ý: giả định Bob không đưa *K_B^−* cho ai, và không ai đánh cắp *K_B^−* từ Bob.)

Cũng quan trọng: nếu tài liệu gốc *m* bị sửa thành dạng khác *m′*, chữ ký Bob tạo cho *m* sẽ không hợp lệ cho *m′*,

![Hình 8.10](images/fig_8_10.png)

*Hình 8.10 ♦ Tạo chữ ký số cho một tài liệu*

Nhãn trên hình: Thuật toán mã hóa; Thông điệp: *m*; Khóa riêng của Bob, *K_B^−*; «Dear Alice: Sorry I have been unable to write for so long. Since we.....»; Bob; Thông điệp đã ký: *K_B^−*(*m*); fadfg54986fgnzmcnv T98734ngldskg02j ser09tugkjdflg .....

vì *K_B^+*(*K_B^−*(*m*)) không bằng *m′*. Ta thấy chữ ký số cũng cung cấp tính toàn vẹn thông điệp, cho phép người nhận xác minh thông điệp không bị thay đổi cũng như nguồn thông điệp. Một mối lo khi ký dữ liệu bằng mã hóa là mã hóa và giải mã tốn kém tính toán. Với chi phí mã hóa/giải mã, ký dữ liệu bằng mã hóa/giải mã toàn bộ có thể là quá mức cần thiết. Cách hiệu quả hơn là đưa hàm băm vào chữ ký số. Nhớ từ Mục 8.3.2: thuật toán băm nhận thông điệp *m* độ dài tùy ý và tính «dấu vân tay» cố định độ dài của thông điệp, ký hiệu *H(m)*. Dùng hàm băm, Bob ký giá trị băm của thông điệp thay vì bản thân thông điệp, tức Bob tính *K_B^−*(*H(m)*). Vì *H(m)* thường nhỏ hơn nhiều so với thông điệp gốc *m*, công sức tính toán để tạo chữ ký số giảm đáng kể. Trong ngữ cảnh Bob gửi thông điệp cho Alice, Hình 8.11 tóm tắt quy trình thao tác tạo chữ ký số. Bob đưa thông điệp dài gốc qua hàm băm. Anh ký số giá trị băm thu được bằng khóa riêng. Thông điệp gốc (văn bản thuần) cùng bản tóm lược thông điệp đã ký số (sau đây gọi là chữ ký số) được gửi tới Alice. Hình 8.12 tóm tắt quy trình thao tác xác minh chữ ký. Alice áp khóa công khai của bên gửi lên phần chữ ký để thu được kết quả băm. Alice cũng áp hàm băm lên thông điệp văn bản thuần để thu được kết quả băm thứ hai. Nếu hai giá trị băm khớp, Alice có thể tin vào tính toàn vẹn và tác giả thông điệp.

![Hình 8.11](images/fig_8_11.png)

*Hình 8.11 ♦ Gửi thông điệp đã ký số*

Nhãn trên hình: Khóa riêng của Bob, *K_B^−*; Hàm băm nhiều-đối-một; Thông điệp dài; «Dear Alice: This is a VERY long letter since there is so much to say.....»; Bob; Giá trị băm cố định độ dài; Giá trị băm đã ký; Gói gửi cho Alice; Thuật toán mã hóa; Fgkopdgoo69cmxw 54psdterma[asofmz.

![Hình 8.12](images/fig_8_12.png)

*Hình 8.12 ♦ Xác minh thông điệp đã ký*

Nhãn trên hình: Khóa công khai của Bob, *K_B^+*; Thông điệp dài; «Dear Alice: This is a VERY long letter since there is so much to say.....»; Bob; Giá trị băm cố định độ dài; Giá trị băm đã ký; Hàm băm nhiều-đối-một; So sánh; Thuật toán mã hóa; Fgkopdgoo69cmxw 54psdterma[asofmz; Opgmdvboijrtnsd gghPPdogm;lcvkb.

Trước khi đi tiếp, hãy so sánh ngắn gọn chữ ký số với MAC, vì chúng có điểm tương đồng nhưng cũng khác biệt tinh tế quan trọng. Cả chữ ký số và MAC đều bắt đầu từ một thông điệp (hoặc tài liệu). Để tạo MAC từ thông điệp, ta nối khóa xác thực vào thông điệp rồi lấy giá trị băm của kết quả. Lưu ý: không có mã hóa khóa công khai hay khóa đối xứng khi tạo MAC. Để tạo chữ ký số, ta trước hết lấy giá trị băm của thông điệp rồi mã hóa thông điệp bằng khóa riêng của ta (dùng mật mã khóa công khai). Vì vậy chữ ký số là kỹ thuật «nặng» hơn, vì cần **hạ tầng khóa công khai (Public Key Infrastructure, PKI)** với các cơ quan chứng thực như mô tả bên dưới. Ta sẽ thấy ở Mục 8.4 rằng PGP — hệ thống thư điện tử an toàn phổ biến — dùng chữ ký số cho tính toàn vẹn thông điệp. Ta đã thấy OSPF dùng MAC cho tính toàn vẹn thông điệp. Ta sẽ thấy ở Mục 8.5 và 8.6 MAC cũng được dùng trong các giao thức an toàn tầng vận chuyển và tầng mạng phổ biến.

### Chứng nhận khóa công khai

Một ứng dụng quan trọng của chữ ký số là chứng nhận khóa công khai (*public key certification*), tức chứng nhận một khóa công khai thuộc về một thực thể cụ thể. Chứng nhận khóa công khai được dùng trong nhiều giao thức mạng an toàn phổ biến, gồm IPsec và TLS. Để hiểu sâu bài toán này, hãy xét phiên bản thương mại Internet của trò đùa «pizza» kinh điển. Alice kinh doanh giao pizza và nhận đơn qua Internet. Bob, người yêu pizza, gửi Alice thông điệp văn bản thuần gồm địa chỉ nhà và loại pizza anh muốn. Trong thông điệp này, Bob cũng kèm chữ ký số (tức giá trị băm đã ký của thông điệp văn bản thuần gốc) để chứng minh với Alice anh là nguồn thực sự của thông điệp. Để kiểm chứng chữ ký, Alice lấy khóa công khai của Bob (có thể từ máy chủ khóa công khai hoặc từ thư điện tử) và kiểm tra chữ ký số. Nhờ vậy cô chắc chắn đơn do Bob đặt chứ không phải thanh thiếu niên nghịch ngợm. Nghe có vẻ ổn cho đến khi Trudy tinh ranh xuất hiện. Như Hình 8.13, Trudy đang chơi khăm. Cô gửi Alice thông điệp tự xưng là Bob, kèm địa chỉ nhà của Bob, và đặt pizza. Trong thông điệp cô cũng kèm khóa công khai của mình (Trudy), dù Alice tự nhiên cho đó là khóa công khai của Bob. Trudy cũng đính kèm chữ ký số, được tạo bằng khóa riêng của cô (Trudy). Sau khi nhận thông điệp, Alice áp khóa công khai của Trudy (tưởng là của Bob) lên chữ ký số và kết luận thông điệp văn bản thuần thực sự do Bob tạo. Bob sẽ rất ngạc nhiên khi người giao hàng mang pizza pepperoni và cá mòi tới nhà anh! Từ ví dụ này ta thấy: để mật mã khóa công khai hữu ích, bạn cần có thể xác minh rằng mình nắm đúng khóa công khai của thực thể (người, bộ định tuyến, trình duyệt, v.v.) mà bạn muốn giao tiếp. Ví dụ, khi Alice muốn giao tiếp với Bob bằng mật mã khóa công khai, cô cần xác minh khóa công khai được cho là của Bob thực sự là của Bob. Gắn khóa công khai với một thực thể cụ thể thường do **cơ quan chứng thực (CA)** — *Certification Authority* — thực hiện; nhiệm vụ của CA là xác minh danh tính và cấp **chứng chỉ (certificate)**. CA có các vai trò sau:

1. CA xác minh một thực thể (người, bộ định tuyến, v.v.) đúng là chủ thể mà thực thể đó tuyên bố. Không có quy trình bắt buộc cho cách cấp chứng nhận. Khi làm việc với CA, người ta phải tin CA đã thực hiện xác minh danh tính đủ chặt chẽ. Ví dụ, nếu Trudy có thể bước vào CA «Fly-by-Night», đơn giản tuyên bố «Tôi là Alice» và nhận chứng chỉ gắn với danh tính Alice, thì không nên tin tưởng khóa công khai do Fly-by-Night CA chứng nhận. Ngược lại, ta có thể (hoặc không!) sẵn lòng tin CA thuộc chương trình liên bang hoặc bang. Bạn chỉ tin danh tính gắn với khóa công khai ở mức độ bạn tin CA và kỹ thuật xác minh danh tính của CA. Thật là một mạng lưới tin cậy rối ren!
2. Sau khi CA xác minh danh tính thực thể, CA tạo **chứng chỉ** gắn khóa công khai của thực thể với danh tính. Chứng chỉ chứa

![Hình 8.13](images/fig_8_13.png)

*Hình 8.13 ♦ Trudy giả danh Bob bằng mật mã khóa công khai*

Nhãn trên hình: Khóa riêng của Trudy, *K_T^−*; Khóa công khai của Trudy, *K_T^+*; Bản tóm lược thông điệp đã ký (dùng khóa riêng của Trudy); Thông điệp «Alice, Deliver a pizza to me. Bob»; Hàm băm nhiều-đối-một; Alice dùng khóa công khai của Trudy, tưởng là của Bob, và kết luận thông điệp từ Bob; PIZZA; Thuật toán mã hóa.

khóa công khai và thông tin nhận dạng duy nhất toàn cầu về chủ sở hữu khóa công khai (ví dụ tên người hoặc địa chỉ IP). Chứng chỉ được CA ký số. Các bước này được trình bày ở Hình 8.14.

![Hình 8.14](images/fig_8_14.png)

*Hình 8.14 ♦ Bob được cơ quan chứng thực chứng nhận khóa công khai của mình*

Giờ ta xem chứng chỉ dùng để chống những kẻ chơi khăm đặt pizza như Trudy và các đối tượng không mong muốn khác. Khi Bob đặt hàng, anh cũng gửi chứng chỉ đã được CA ký. Alice dùng khóa công khai của CA để kiểm tra tính hợp lệ của chứng chỉ Bob và trích khóa công khai của Bob. Cả Liên hợp Viễn thông Quốc tế (ITU) và IETF đều phát triển tiêu chuẩn cho CA. ITU X.509 [ITU 2005a] quy định dịch vụ xác thực cùng cú pháp cụ thể cho chứng chỉ. [RFC 1422] mô tả quản lý khóa dựa trên CA cho thư điện tử Internet an toàn. Tiêu chuẩn này tương thích X.509 nhưng vượt X.509 bằng cách thiết lập quy trình và quy ước cho kiến trúc quản lý khóa. Bảng 8.4 mô tả một số trường quan trọng trong chứng chỉ.