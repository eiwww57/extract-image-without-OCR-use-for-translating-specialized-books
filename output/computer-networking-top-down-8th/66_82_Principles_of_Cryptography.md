Thông thường, tất cả hoặc một phần các thông điệp này sẽ được mã hóa. Như đã thảo luận ở Mục 1.6, kẻ xâm nhập có thể thực hiện

- nghe lén (*eavesdropping*) — ngửi và ghi lại thông điệp điều khiển cũng như thông điệp dữ liệu trên kênh.

- sửa đổi, chèn hoặc xóa thông điệp hoặc nội dung thông điệp.

Như chúng ta sẽ thấy, trừ khi có biện pháp đối phó thích hợp, các khả năng này cho phép kẻ xâm nhập triển khai đủ loại tấn công an ninh: rình rọ giao tiếp (có thể đánh cắp mật khẩu và dữ liệu), mạo danh thực thể khác, chiếm quyền một phiên đang diễn ra, từ chối dịch vụ với người dùng mạng hợp pháp bằng cách làm quá tải tài nguyên hệ thống, v.v. Tóm tắt các cuộc tấn công được báo cáo được duy trì tại Trung tâm Điều phối CERT [CERT 2020]. Sau khi đã thiết lập rằng thực sự có mối đe dọa trong Internet, các tương đương Internet của Alice và Bob — những người bạn cần giao tiếp an toàn — là gì? Chắc chắn Bob và Alice có thể là người dùng tại hai hệ thống biên, ví dụ một Alice và một Bob thật muốn trao đổi thư điện tử an toàn. Họ cũng có thể là các bên trong giao dịch thương mại điện tử. Ví dụ, một Bob thật có thể muốn chuyển số thẻ tín dụng an toàn tới máy chủ Web để mua hàng trực tuyến. Tương tự, một Alice thật có thể muốn tương tác với ngân hàng trực tuyến. Các bên cần giao tiếp an toàn cũng có thể là một phần của hạ tầng mạng. Hãy nhớ rằng hệ thống phân giải tên miền (DNS — *Domain Name System*, xem Mục 2.4) hoặc các daemon định tuyến trao đổi thông tin định tuyến (xem Chương 5) đòi hỏi giao tiếp an toàn giữa hai bên. Điều tương tự đúng với các ứng dụng quản trị mạng, chủ đề chúng ta đã xem xét ở Chương 5. Một kẻ xâm nhập có thể chủ động can thiệp tra cứu DNS (như thảo luận ở Mục 2.4), tính toán định tuyến (Mục 5.3 và 5.4), hoặc chức năng quản trị mạng (Mục 5.5 và 5.7) có thể gây hỗn loạn trong Internet. Giờ đây, sau khi đã thiết lập khung làm việc, một vài định nghĩa quan trọng nhất và nhu cầu về an ninh mạng, hãy đi sâu vào mật mã học. Dù việc dùng mật mã để đảm bảo tính bí mật là điều hiển nhiên, chúng ta sẽ thấy ngay sau đây rằng nó còn trung tâm trong xác thực đầu cuối và tính toàn vẹn thông điệp — khiến mật mã học trở thành nền tảng của an ninh mạng.

## 8.2 Các nguyên lý mật mã học

Dù mật mã học có lịch sử lâu đời ít nhất từ thời Julius Caesar, các kỹ thuật mật mã hiện đại, gồm nhiều kỹ thuật dùng trên Internet, dựa trên tiến bộ trong ba thập kỷ qua. Sách *The Codebreakers* của Kahn [Kahn 1967] và sách *The Code Book: The Science of Secrecy from Ancient Egypt to Quantum Cryptography* của Singh [Singh 1999] cho cái nhìn hấp dẫn về lịch sử dài của mật mã học. Thảo luận đầy đủ về bản thân mật mã học đòi hỏi cả một cuốn sách [Bishop 2003; Kaufman 2002; Schneier 2015]; do đó chúng ta chỉ chạm tới các khía cạnh thiết yếu, đặc biệt như được thực hành trên Internet. Chúng ta cũng lưu ý rằng dù trọng tâm ở mục này là dùng mật mã cho tính bí mật, chúng ta sẽ thấy ngay sau đây các kỹ thuật mật mã gắn chặt với xác thực, tính toàn vẹn thông điệp, tính chống chối bỏ (*nonrepudiation*), và hơn thế nữa. Kỹ thuật mật mã cho phép bên gửi che giấu dữ liệu để kẻ xâm nhập không thu được thông tin gì từ dữ liệu bị chặn. Bên nhận, tất nhiên, phải có thể khôi phục dữ liệu gốc từ dữ liệu đã che giấu. Hình 8.2 minh họa một số thuật ngữ quan trọng. Giả sử Alice muốn gửi thông điệp cho Bob. Thông điệp của Alice ở dạng gốc (ví dụ: «Bob, tôi yêu bạn. Alice») được gọi là **bản rõ** (*plaintext*), hay bản văn thuần. Alice mã hóa thông điệp bản rõ bằng thuật toán mã hóa sao cho thông điệp đã mã hóa — **bản mã** (*ciphertext*) — trông vô nghĩa với mọi kẻ xâm nhập. Điều thú vị là, trong nhiều hệ mật mã hiện đại, gồm cả các hệ dùng trên Internet, bản thân kỹ thuật mã hóa là công khai — đã công bố, chuẩn hóa và ai cũng dùng được (ví dụ [RFC 1321; RFC 3447; RFC 2420; NIST 2001]), kể cả kẻ xâm nhập tiềm năng! Rõ ràng, nếu mọi người biết phương pháp mã hóa dữ liệu thì phải có thông tin bí mật ngăn kẻ xâm nhập giải mã dữ liệu truyền đi. Đây chính là vai trò của khóa. Trong Hình 8.2, Alice cung cấp khóa $K_A$, một chuỗi số hoặc ký tự, làm đầu vào cho thuật toán mã hóa. Thuật toán mã hóa nhận khóa và thông điệp bản rõ $m$ làm đầu vào và tạo bản mã làm đầu ra. Ký hiệu $K_A(m)$ chỉ dạng bản mã (được mã hóa bằng khóa $K_A$) của thông điệp bản rõ $m$. Thuật toán mã hóa thực tế dùng khóa $K_A$ sẽ được làm rõ theo ngữ cảnh. Tương tự, Bob cung cấp khóa $K_B$ cho thuật toán giải mã

![Hình 8.2](images/fig_8_2.png)

*Hình 8.2 ♦ Các thành phần mật mã*

Nhãn trên hình: Thuật toán mã hóa; Bản mã; Kênh; Trudy; Alice; Bob; Thuật toán giải mã; Bản rõ; Khóa; Bản rõ; $K_A$; $K_B$.

nhận bản mã và khóa của Bob làm đầu vào, tạo bản rõ gốc làm đầu ra. Nghĩa là, nếu Bob nhận thông điệp đã mã hóa $K_A(m)$, anh giải mã bằng cách tính $K_B(K_A(m)) = m$. Trong hệ **khóa đối xứng** (*symmetric key*), khóa của Alice và Bob giống hệt nhau và được giữ bí mật. Trong hệ khóa công khai (*public key*), dùng một cặp khóa. Một khóa được cả Bob và Alice biết (thực tế cả thế giới biết). Khóa kia chỉ Bob hoặc chỉ Alice biết (không phải cả hai). Ở hai mục con sau, chúng ta xem xét chi tiết hơn hệ khóa đối xứng và hệ khóa công khai.

### 8.2.1 Mật mã khóa đối xứng

Mọi thuật toán mật mã đều liên quan thay thế một thứ bằng thứ khác — ví dụ lấy đoạn bản rõ rồi tính và thay bằng bản mã tương ứng để tạo thông điệp đã mã hóa. Trước khi nghiên cứu hệ mật mã hiện đại dựa trên khóa, hãy làm quen bằng một thuật toán khóa đối xứng rất cũ, rất đơn giản quy cho Julius Caesar, gọi là **mật mã Caesar** (*Caesar cipher*) (cipher là phương pháp mã hóa dữ liệu). Với văn bản tiếng Anh, mật mã Caesar hoạt động bằng cách lấy mỗi chữ trong thông điệp bản rõ và thay bằng chữ cách đó $k$ chữ về sau trong bảng chữ cái (cho phép quay vòng; tức chữ z theo sau là chữ a). Ví dụ, nếu $k = 3$, chữ a trong bản rõ thành d trong bản mã; b trong bản rõ thành e trong bản mã, v.v. Ở đây giá trị $k$ đóng vai trò khóa. Ví dụ, thông điệp bản rõ «bob, i love you. Alice» thành «ere, l oryh brx. dolfh» trong bản mã. Dù bản mã trông như rác, không mất nhiều thời gian để bẻ mã nếu biết đang dùng mật mã Caesar, vì chỉ có 25 giá trị khóa có thể. Cải tiến so với mật mã Caesar là **mật mã đơn bảng chữ** (*monoalphabetic cipher*), cũng thay một chữ cái bằng chữ cái khác. Tuy nhiên, thay vì theo quy luật đều (ví dụ dịch chuyển $k$ cho mọi chữ), mọi chữ có thể được thay bằng bất kỳ chữ nào khác, miễn mỗi chữ có chữ thay duy nhất và ngược lại. Quy tắc thay thế ở Hình 8.3 cho một quy tắc mã hóa bản rõ có thể. Thông điệp bản rõ «bob, i love you. Alice» thành «nkn, s gktc wky. Mgsbc.» Như vậy, như mật mã Caesar, trông giống rác. Mật mã đơn bảng chữ cũng có vẻ tốt hơn mật mã Caesar vì có $26!$ (cỡ $10^{26}$) cặp ghép chữ có thể thay vì 25 cặp. Cách vét cạn thử cả $10^{26}$ cặp ghép

![Hình 8.3](images/fig_8_3.png)

*Hình 8.3 ♦ Mật mã đơn bảng chữ*

Nhãn trên hình: Chữ bản rõ: a b c d e f g h i j k l m n o p q r s t u v w x y z; Chữ bản mã: m n b v c x z a s d f g h j k l p o i u y t r e w q.

sẽ đòi hỏi quá nhiều công sức để là cách khả thi bẻ thuật toán mã hóa và giải mã thông điệp. Tuy nhiên, bằng phân tích thống kê ngôn ngữ bản rõ — ví dụ biết chữ e và t xuất hiện thường xuyên nhất trong văn bản tiếng Anh điển hình (chiếm 13 phần trăm và 9 phần trăm số lần xuất hiện chữ cái), và biết các cặp hai–ba chữ nhất định xuất hiện khá thường xuyên cùng nhau (ví dụ «in», «it», «the», «ion», «ing», v.v.) — làm việc bẻ mã này tương đối dễ. Nếu kẻ xâm nhập có kiến thức về nội dung có thể của thông điệp thì bẻ mã còn dễ hơn. Ví dụ, nếu Trudy — kẻ xâm nhập — là vợ Bob và nghi Bob có quan hệ với Alice, cô có thể nghi tên «bob» và «alice» xuất hiện trong văn bản. Nếu Trudy chắc chắn hai tên đó có trong bản mã và có bản sao thông điệp bản mã ví dụ ở trên, cô có thể ngay lập tức xác định bảy trong 26 cặp ghép chữ, giảm $10^9$ khả năng cần kiểm tra bằng vét cạn. Thực tế, nếu Trudy nghi Bob có quan hệ ngoài luồng, cô còn có thể kỳ vọng gặp các từ nhất định khác trong thông điệp. Khi cân nhắc Trudy bẻ sơ đồ mã hóa của Bob và Alice dễ đến mức nào, có thể phân biệt ba kịch bản khác nhau, tùy thông tin kẻ xâm nhập có.

- **Tấn công chỉ có bản mã** (*ciphertext-only attack*). Trong một số trường hợp, kẻ xâm nhập chỉ có bản mã bị chặn, không có thông tin chắc chắn về nội dung bản rõ. Chúng ta đã thấy phân tích thống kê có thể giúp trong tấn công chỉ có bản mã lên sơ đồ mã hóa.

- **Tấn công bản rõ đã biết** (*known-plaintext attack*). Ở trên chúng ta thấy nếu Trudy bằng cách nào đó biết chắc «bob» và «alice» xuất hiện trong bản mã, cô có thể xác định các cặp (bản rõ, bản mã) cho các chữ a, l, i, c, e, b và o. Trudy cũng có thể may mắn ghi lại mọi bản truyền bản mã rồi tìm bản Bob tự giải mã của một bản truyền viết nguệch trên giấy. Khi kẻ xâm nhập biết một phần cặp (bản rõ, bản mã), ta gọi đó là tấn công bản rõ đã biết lên sơ đồ mã hóa.

- **Tấn công bản rõ do chọn** (*chosen-plaintext attack*). Trong tấn công bản rõ do chọn, kẻ xâm nhập chọn được thông điệp bản rõ và thu dạng bản mã tương ứng. Với các thuật toán mã hóa đơn giản đã thấy, nếu Trudy bắt Alice gửi «The quick brown fox jumps over the lazy dog», cô có thể bẻ hoàn toàn sơ đồ mã hóa. Chúng ta sẽ thấy ngay sau đây với kỹ thuật mã hóa tinh vi hơn, tấn công bản rõ do chọn không nhất thiết có nghĩa có thể bẻ kỹ thuật mã hóa.

Năm trăm năm trước, các kỹ thuật cải tiến so với mã hóa đơn bảng chữ, gọi là **mã hóa đa bảng chữ** (*polyalphabetic encryption*), đã được phát minh. Ý tưởng đằng sau mã hóa đa bảng chữ là dùng nhiều mật mã đơn bảng chữ, với một mật mã đơn bảng chữ cụ thể để mã hóa một chữ ở vị trí nhất định trong thông điệp bản rõ. Như vậy, cùng một chữ, ở các vị trí khác nhau trong thông điệp bản rõ, có thể được mã hóa khác nhau. Một ví dụ sơ đồ mã hóa đa bảng chữ ở Hình 8.4. Sơ đồ có hai mật mã Caesar (với $k = 5$ và $k = 19$), hiển thị dưới dạng hàng. Ta có thể chọn dùng hai mật mã Caesar $C_1$ và $C_2$ theo mẫu lặp $C_1$, $C_2$, $C_2$, $C_1$, $C_2$. Nghĩa là chữ đầu bản rõ mã hóa bằng $C_1$, chữ thứ hai và thứ ba bằng $C_2$, chữ thứ tư bằng $C_1$, chữ thứ năm bằng $C_2$. Mẫu lặp lại: chữ thứ sáu bằng $C_1$, chữ thứ bảy bằng $C_2$, v.v. Thông điệp bản rõ «bob, i love you.» được mã hóa thành «ghu, n etox dhz.» Lưu ý chữ b đầu trong bản rõ mã hóa bằng $C_1$, chữ b thứ hai bằng $C_2$. Trong ví dụ này, khóa mã hóa và giải mã là biết hai khóa Caesar ($k = 5$, $k = 19$) và mẫu $C_1$, $C_2$, $C_2$, $C_1$, $C_2$.

![Hình 8.4](images/fig_8_4.png)

*Hình 8.4 ♦ Mật mã đa bảng chữ dùng hai mật mã Caesar*

Nhãn trên hình: Chữ bản rõ: a b c d e f g h i j k l m n o p q r s t u v w x y z; $C_1$ ($k = 5$); $C_2$ ($k = 19$); f g h i j k l m n o p q r s t u v w x y z a b c d e; t u v w x y z a b c d e f g h i j k l m n o p q r s.

**Mật mã khối** (*Block Ciphers*)

Hãy chuyển sang thời hiện đại và xem mã hóa khóa đối xứng được thực hiện hôm nay. Chúng ta tập trung vào mật mã khối, được dùng trong nhiều giao thức Internet an toàn, gồm PGP (thư điện tử an toàn), TLS (bảo mật kết nối TCP), và IPsec (bảo mật vận chuyển tầng mạng). Trong mật mã khối, thông điệp cần mã hóa được xử lý theo khối $k$ bit. Ví dụ, nếu $k = 64$, thông điệp tách thành các khối 64 bit và mỗi khối được mã hóa độc lập. Để mã hóa một khối, mật mã dùng ánh xạ một-một để ánh xạ khối bản rõ $k$ bit sang khối bản mã $k$ bit. Xem một ví dụ. Giả sử $k = 3$, mật mã khối ánh xạ đầu vào 3 bit (bản rõ) sang đầu ra 3 bit (bản mã). Một ánh xạ có thể cho ở Bảng 8.1.

**Bảng 8.1 ♦ Một mật mã khối 3 bit cụ thể**

| đầu vào | đầu ra | đầu vào | đầu ra |
| :--- | :--- | :--- | :--- |
| 000 | 110 | 100 | 011 |
| 001 | 111 | 101 | 010 |
| 010 | 101 | 110 | 000 |
| 011 | 100 | 111 | 001 |

Lưu ý đây là ánh xạ một-một: mỗi đầu vào có đầu ra khác nhau. Mật mã khối này tách thông điệp thành khối 3 bit và mã hóa từng khối theo ánh xạ trên. Bạn nên kiểm chứng thông điệp 010110001111 được mã hóa thành 101000111001. Tiếp tục ví dụ khối 3 bit, ánh xạ trong Bảng 8.1 chỉ là một trong nhiều ánh xạ có thể. Có bao nhiêu ánh xạ? Quan sát ánh xạ không gì hơn hoán vị mọi đầu vào có thể. Có $2^3$ (= 8) đầu vào (liệt kê dưới các cột đầu vào). Tám đầu vào này có thể hoán vị theo $8! = 40\,320$ cách. Mỗi hoán vị chỉ định một ánh xạ, nên có 40\,320 ánh xạ có thể. Ta có thể xem mỗi ánh xạ như một khóa — nếu Alice và Bob cùng biết ánh xạ (khóa), họ có thể mã hóa và giải mã thông điệp trao đổi. Tấn công vét cạn với mật mã này là thử giải mã bản mã bằng mọi ánh xạ. Với chỉ 40\,320 ánh xạ (khi $k = 3$), việc này nhanh chóng trên máy tính để bàn. Để chống vét cạn, mật mã khối thường dùng khối lớn hơn nhiều, $k = 64$ bit hoặc lớn hơn. Lưu ý số ánh xạ có thể với mật mã khối $k$ bit tổng quát là $2^k!$, cực lớn ngay cả với $k$ vừa phải (như $k = 64$). Dù mật mã khối bảng đầy đủ như mô tả với $k$ vừa phải có thể tạo sơ đồ mã hóa khóa đối xứng mạnh, chúng khó triển khai. Với $k = 64$ và một ánh xạ cho trước, Alice và Bob phải duy trì bảng $2^{64}$ giá trị đầu vào — không khả thi. Hơn nữa, nếu Alice và Bob đổi khóa, mỗi người phải tạo lại bảng. Do đó, mật mã khối bảng đầy đủ, cung cấp ánh xạ định sẵn giữa mọi đầu vào và đầu ra (như ví dụ trên), là điều không thể. Thay vào đó, mật mã khối thường dùng hàm mô phỏng bảng hoán vị ngẫu nhiên. Một ví dụ (trích từ [Kaufman 2002]) của hàm như vậy với $k = 64$ bit ở Hình 8.5.

![Hình 8.5](images/fig_8_5.png)

*Hình 8.5 ♦ Ví dụ mật mã khối*

Nhãn trên hình: Đầu ra 64 bit; Vòng lặp $n$ vòng; 8 bit; $T_1$ … $T_8$; Đầu vào 64 bit; Bộ xáo trộn 64 bit.

Hàm trước tiên tách khối 64 bit thành 8 mảnh, mỗi mảnh 8 bit. Mỗi mảnh 8 bit xử lý bởi bảng 8 bit sang 8 bit có kích thước quản lý được. Ví dụ mảnh đầu xử lý bởi bảng ký hiệu $T_1$. Tiếp theo, 8 mảnh đầu ra ghép lại thành khối 64 bit. Vị trí 64 bit trong khối sau đó được xáo trộn (hoán vị) để tạo đầu ra 64 bit. Đầu ra này đưa ngược vào đầu vào 64 bit, bắt đầu một chu kỳ khác. Sau $n$ chu kỳ như vậy, hàm cung cấp khối bản mã 64 bit. Mục đích các vòng là làm mỗi bit đầu vào ảnh hưởng hầu hết (nếu không phải tất cả) bit đầu ra cuối. (Nếu chỉ một vòng, một bit đầu vào cho trước chỉ ảnh hưởng 8 trong 64 bit đầu ra.) Khóa cho thuật toán mật mã khối này là tám bảng hoán vị (giả sử hàm xáo trộn được công khai). Hôm nay có nhiều mật mã khối phổ biến, gồm DES (*Data Encryption Standard*), 3DES, và AES (*Advanced Encryption Standard*). Mỗi chuẩn dùng hàm thay vì bảng định sẵn, theo hướng Hình 8.5 (dù phức tạp hơn và riêng từng mật mã). Mỗi thuật toán cũng dùng chuỗi bit làm khóa. Ví dụ DES dùng khối 64 bit với khóa 56 bit. AES dùng khối 128 bit và hoạt động với khóa dài 128, 192 và 256 bit. Khóa của thuật toán quyết định ánh xạ «bảng mini» và hoán vị bên trong thuật toán. Tấn công vét cạn với mỗi mật mã này là lần lượt thử mọi khóa, áp thuật toán giải mã với mỗi khóa. Quan sát với độ dài khóa $n$ bit, có $2^n$ khóa có thể. NIST [NIST 2001] ước tính máy có thể bẻ DES 56 bit trong một giây (tức thử cả $2^{56}$ khóa trong một giây) sẽ mất khoảng 149 nghìn tỷ năm để bẻ khóa AES 128 bit.

**Liên khối mật mã** (*Cipher-Block Chaining*)

Trong ứng dụng mạng máy tính, ta thường cần mã hóa thông điệp dài hoặc luồng dữ liệu dài. Nếu áp mật mã khối như mô tả bằng cách chỉ cắt thông điệp thành khối $k$ bit và mã hóa độc lập từng khối, một vấn đề tinh vi nhưng quan trọng xảy ra. Quan sát hai hay nhiều khối bản rõ có thể giống hệt nhau. Ví dụ bản rõ trong hai hay nhiều khối có thể là «HTTP/1.1». Với các khối giống nhau, mật mã khối tất nhiên tạo cùng bản mã. Kẻ tấn công có thể đoán bản rõ khi thấy khối bản mã giống nhau và thậm chí giải mã cả thông điệp bằng cách nhận diện khối bản mã giống nhau và dùng kiến thức về cấu trúc giao thức bên dưới [Kaufman 2002].

Để xử lý vấn đề này, ta có thể trộn chút ngẫu nhiên vào bản mã sao cho khối bản rõ giống nhau tạo khối bản mã khác nhau. Để giải thích ý tưởng, ký hiệu $m^{(i)}$ là khối bản rõ thứ $i$, $c^{(i)}$ là khối bản mã thứ $i$, và $a \oplus b$ là phép loại trừ (XOR) của hai chuỗi bit $a$ và $b$. (Nhớ $0 \oplus 0 = 0$, $1 \oplus 1 = 0$, và $0 \oplus 1 = 1 \oplus 0 = 1$; XOR hai chuỗi bit thực hiện từng bit. Ví dụ $10101010 \oplus 11110000 = 01011010$.) Ký hiệu thuật toán mã hóa mật mã khối với khóa $S$ là $K_S$. Ý tưởng cơ bản như sau. Bên gửi tạo số ngẫu nhiên $k$ bit $r^{(i)}$ cho khối thứ $i$ và tính $c^{(i)} = K_S(m^{(i)} \oplus r^{(i)})$. Lưu ý mỗi khối chọn một số ngẫu nhiên $k$ bit mới. Bên gửi gửi $c^{(1)}$, $r^{(1)}$, $c^{(2)}$, $r^{(2)}$, $c^{(3)}$, $r^{(3)}$, v.v. Vì bên nhận nhận $c^{(i)}$ và $r^{(i)}$, có thể khôi phục từng khối bản rõ bằng $m^{(i)} = K_S(c^{(i)}) \oplus r^{(i)}$. Quan trọng: dù $r^{(i)}$ gửi dạng rõ và Trudy có thể ngửi, cô không lấy được bản rõ $m^{(i)}$ vì không biết khóa $K_S$. Cũng lưu ý nếu hai khối bản rõ $m^{(i)}$ và $m^{(j)}$ giống nhau, khối bản mã $c^{(i)}$ và $c^{(j)}$ khác nhau (miễn $r^{(i)}$ và $r^{(j)}$ khác nhau, xảy ra với xác suất rất cao). Ví dụ, với mật mã khối 3 bit trong Bảng 8.1. Giả sử bản rõ là 010010010. Nếu Alice mã hóa trực tiếp không thêm ngẫu nhiên, bản mã thành 101101101. Nếu Trudy ngửi bản mã này, vì ba khối mật mã giống nhau, cô đoán đúng ba khối bản rõ giống nhau. Giả sử Alice tạo các khối ngẫu nhiên $r^{(1)} = 001$, $r^{(2)} = 111$, $r^{(3)} = 100$ và dùng kỹ thuật trên tạo $c^{(1)} = 100$, $c^{(2)} = 010$, $c^{(3)} = 000$. Ba khối bản mã khác nhau dù khối bản rõ giống nhau. Alice gửi $c^{(1)}$, $r^{(1)}$, $c^{(2)}$, $r^{(2)}$. Bạn nên kiểm chứng Bob thu được bản rõ gốc với khóa chung $K_S$. Độc giả tinh ý sẽ thấy thêm ngẫu nhiên giải quyết một vấn đề nhưng tạo vấn đề khác: Alice phải truyền gấp đôi số bit. Thực tế với mỗi bit mật mã, cô còn phải gửi một bit ngẫu nhiên, gấp đôi băng thông (*bandwidth*) cần thiết. Để «vừa có bánh vừa ăn bánh», mật mã khối thường dùng kỹ thuật **liên khối mật mã** (*Cipher Block Chaining*, CBC). Ý tưởng cơ bản là chỉ gửi một giá trị ngẫu nhiên kèm thông điệp đầu tiên, rồi bên gửi và bên nhận dùng các khối đã mã hóa tính được thay cho số ngẫu nhiên tiếp theo. Cụ thể, CBC hoạt động như sau:

1. Trước khi mã hóa thông điệp (hoặc luồng dữ liệu), bên gửi tạo chuỗi ngẫu nhiên $k$ bit, gọi là **vectơ khởi tạo** (*Initialization Vector*, IV). Ký hiệu IV là $c^{(0)}$. Bên gửi gửi IV cho bên nhận dạng rõ.

2. Với khối đầu, bên gửi tính $m^{(1)} \oplus c^{(0)}$, tức XOR khối bản rõ đầu với IV. Sau đó đưa kết quả qua thuật toán mật mã khối để có khối bản mã tương ứng: $c^{(1)} = K_S(m^{(1)} \oplus c^{(0)})$. Bên gửi gửi khối đã mã hóa $c^{(1)}$ cho bên nhận.

3. Với khối thứ $i$, bên gửi tạo khối bản mã thứ $i$ từ $c^{(i)} = K_S(m^{(i)} \oplus c^{(i - 1)})$.

Hãy xem một số hệ quả của cách tiếp cận này. Thứ nhất, bên nhận vẫn khôi phục được thông điệp gốc. Khi nhận $c^{(i)}$, bên nhận giải mã bằng $K_S$ để có $s^{(i)} = m^{(i)} \oplus c^{(i - 1)}$; vì cũng biết $c^{(i - 1)}$, lấy khối bản rõ từ $m^{(i)} = s^{(i)} \oplus c^{(i - 1)}$. Thứ hai, dù hai khối bản rõ giống nhau, bản mã tương ứng (hầu như luôn) khác nhau. Thứ ba, dù bên gửi gửi IV dạng rõ, kẻ xâm nhập vẫn không giải mã được khối bản mã vì không biết khóa bí mật $S$. Cuối cùng, bên gửi chỉ gửi thêm một khối phụ trội (IV), tăng băng thông không đáng kể với thông điệp dài (hàng trăm khối). Ví dụ, xác định bản mã cho mật mã khối 3 bit trong Bảng 8.1 với bản rõ 010010010 và IV = $c^{(0)}$ = 001. Bên gửi dùng IV tính $c^{(1)} = K_S(m^{(1)} \oplus c^{(0)}) = 100$. Sau đó tính $c^{(2)} = K_S(m^{(2)} \oplus c^{(1)}) = K_S(010 \oplus 100) = 000$, và $c^{(3)} = K_S(m^{(3)} \oplus c^{(2)}) = K_S(010 \oplus 000) = 101$. Độc giả nên kiểm chứng bên nhận, biết IV và $K_S$, khôi phục bản rõ gốc. CBC có hệ quả quan trọng khi thiết kế giao thức mạng an toàn: cần cơ chế trong giao thức phân phối IV từ bên gửi tới bên nhận. Chúng ta sẽ thấy điều này được làm với nhiều giao thức sau trong chương.

### 8.2.2 Mã hóa khóa công khai

Hơn 2.000 năm (từ thời mật mã Caesar đến những năm 1970), giao tiếp mã hóa đòi hỏi hai bên giao tiếp chia sẻ bí mật chung — khóa đối xứng dùng để mã hóa và giải mã. Một khó khăn với cách này là hai bên phải bằng cách nào đó thống nhất khóa chung; nhưng làm vậy bản thân đòi hỏi giao tiếp an toàn. Có lẽ hai bên gặp trực tiếp thống nhất khóa (ví dụ hai centurion của Caesar gặp ở trước tắm La Mã) rồi sau đó giao tiếp có mã hóa. Trong thế giới mạng, các bên giao tiếp có thể không bao giờ gặp và chỉ trò chuyện qua mạng. Liệu hai bên có thể giao tiếp mã hóa mà không có khóa bí mật chung biết trước? Năm 1976, Diffie và Hellman [Diffie 1976] trình bày thuật toán (nay gọi là **trao đổi khóa Diffie–Hellman** — *Diffie-Hellman Key Exchange*) làm đúng điều đó — hướng tiếp cận bảo mật giao tiếp khác hẳn và thanh lịch, dẫn tới phát triển các hệ mật mã khóa công khai ngày nay. Chúng ta sẽ thấy ngay sau đây hệ khóa công khai còn có nhiều tính chất tuyệt vời, hữu ích không chỉ cho mã hóa mà còn cho xác thực và chữ ký số. Điều thú vị là các ý tưởng tương tự trong [Diffie 1976] và [RSA 1978] đã được phát triển độc lập đầu những năm 1970 trong loạt báo cáo mật của nhóm nghiên cứu tại Communications-Electronics Security Group ở Vương quốc Anh [Ellis 1987].

Như thường gặp, ý tưởng lớn có thể nảy sinh độc lập ở nhiều nơi; may mắn là tiến bộ khóa công khai diễn ra không chỉ trong bí mật mà còn trước công chúng. Việc dùng mật mã khóa công khai về mặt khái niệm khá đơn giản. Giả sử Alice muốn giao tiếp với Bob. Như Hình 8.6, thay vì Bob và Alice chia sẻ một khóa bí mật (như hệ khóa đối xứng), Bob (bên nhận thông điệp Alice) có hai khóa — **khóa công khai** mọi người trên thế giới đều biết (kể cả Trudy) và **khóa riêng** (*private key*) chỉ Bob biết. Ta dùng ký hiệu $K_B^+$ và $K_B^-$ cho khóa công khai và khóa riêng của Bob. Để giao tiếp với Bob, Alice trước hết lấy khóa công khai của Bob. Alice mã hóa thông điệp $m$ gửi Bob bằng khóa công khai Bob và thuật toán mã hóa đã biết (ví dụ chuẩn hóa); tức Alice tính $K_B^+(m)$. Bob nhận thông điệp đã mã hóa của Alice và dùng khóa riêng cùng thuật toán giải mã đã biết để giải mã. Tức Bob tính $K_B^-(K_B^+(m))$. Chúng ta sẽ thấy bên dưới có thuật toán mã hóa/giải mã và cách chọn khóa công khai và khóa riêng sao cho $K_B^-(K_B^+(m)) = m$; tức áp khóa công khai $K_B^+$ lên $m$ (có $K_B^+(m)$), rồi áp khóa riêng $K_B^-$ lên bản mã hóa của $m$ (tính $K_B^-(K_B^+(m))$) trả lại $m$. Đây là kết quả đáng kinh ngạc! Như vậy Alice có thể dùng khóa công khai của Bob để gửi thông điệp bí mật cho Bob mà không ai phải phân phối khóa bí mật! Chúng ta sẽ thấy ngay sau đây có thể hoán đổi vai trò mã hóa khóa công khai và khóa riêng và có cùng kết quả đáng kinh ngạc — tức $K_B^+(K_B^-(m)) = K_B^-(K_B^+(m)) = m$. Dù mật mã khóa công khai hấp dẫn, một lo ngại ngay nảy sinh. Vì khóa mã hóa của Bob là công khai, ai cũng có thể gửi thông điệp đã mã hóa cho Bob, gồm Alice hoặc người giả danh Alice.

![Hình 8.6](images/fig_8_6.png)

*Hình 8.6 ♦ Mật mã khóa công khai*

Nhãn trên hình: Thuật toán mã hóa; Bản mã; Thuật toán giải mã; Thông điệp bản rõ, $m$; Thông điệp bản rõ, $m$; Khóa giải mã riêng; $m = K_B^-(K_B^+(m))$; $K_B^-$; $K_B^+(m)$; $K_B^+$; Khóa mã hóa công khai.

Trong trường hợp một khóa bí mật chung duy nhất, việc bên gửi biết khóa bí mật ngầm xác định bên gửi với bên nhận. Trong mật mã khóa công khai, không còn như vậy vì ai cũng có thể gửi thông điệp đã mã hóa cho Bob bằng khóa công khai của Bob. Cần **chữ ký số** (*digital signature*), chủ đề chúng ta nghiên cứu ở Mục 8.3, để gắn bên gửi với thông điệp.

**RSA**

Có thể có nhiều thuật toán giải quyết các mối quan tâm này, thuật toán **RSA** (theo tên ba nhà sáng lập Ron Rivest, Adi Shamir và Leonard Adleman) gần như đồng nghĩa với mật mã khóa công khai. Trước hết xem RSA hoạt động thế nào, rồi xem vì sao nó hoạt động. RSA dùng nhiều phép số học modulo-$n$. Hãy ôn lại số học modulo. Nhớ $x \bmod n$ đơn giản là phần dư của $x$ khi chia cho $n$; ví dụ $19 \bmod 5 = 4$. Trong số học modulo, ta thực hiện cộng, nhân và lũy thừa như thường. Tuy nhiên kết quả mỗi phép được thay bằng phần nguyên dư còn lại khi chia kết quả cho $n$. Cộng và nhân trong modulo được hỗ trợ bởi các hằng đẳng hữu ích sau:

$$[(a \bmod n) + (b \bmod n)] \bmod n = (a + b) \bmod n$$

$$[(a \bmod n) - (b \bmod n)] \bmod n = (a - b) \bmod n$$

$$[(a \bmod n) \cdot (b \bmod n)] \bmod n = (a \cdot b) \bmod n$$

Từ hằng đẳng thứ ba suy ra $(a \bmod n)^d \bmod n = a^d \bmod n$, hằng đẳng sẽ sớm rất hữu ích. Giả sử Alice muốn gửi cho Bob thông điệp mã hóa RSA như Hình 8.6. Trong thảo luận RSA, hãy luôn nhớ thông điệp chỉ là mẫu bit, và mỗi mẫu bit có thể biểu diễn duy nhất bằng một số nguyên (cùng độ dài mẫu bit). Ví dụ mẫu bit 1001 có thể biểu diễn bằng số nguyên thập phân 9. Như vậy khi mã hóa thông điệp bằng RSA, tương đương mã hóa số nguyên duy nhất biểu diễn thông điệp. RSA có hai thành phần liên quan với nhau:

- Việc chọn khóa công khai và khóa riêng

- Thuật toán mã hóa và giải mã

Để tạo khóa RSA công khai và riêng, Bob thực hiện các bước sau:

1. Chọn hai số nguyên tố lớn $p$ và $q$. $p$ và $q$ lớn đến mức nào? Càng lớn càng khó bẻ RSA, nhưng mã hóa và giải mã càng lâu. RSA Laboratories khuyến nghị tích $p$ và $q$ cỡ 1.024 bit. Để tìm số nguyên tố lớn, xem [Caldwell 2020].

2. Tính $n = pq$ và $z = (p - 1)(q - 1)$.

3. Chọn số $e$ nhỏ hơn $n$, không có ước chung (ngoài 1) với $z$. (Ở đây $e$ và $z$ gọi là **nguyên tố cùng nhau** — *relatively prime*.) Dùng chữ $e$ vì giá trị này dùng trong mã hóa.

4. Tìm số $d$ sao cho $ed - 1$ chia hết (không dư) cho $z$. Dùng chữ $d$ vì giá trị này dùng trong giải mã. Nói cách khác, cho $e$, chọn $d$ sao cho

$$ed \bmod z = 1$$

5. Khóa công khai Bob công bố cho thế giới, $K_B^+$, là cặp $(n, e)$; khóa riêng $K_B^-$ là cặp $(n, d)$.

Mã hóa của Alice và giải mã của Bob thực hiện như sau:

- Giả sử Alice muốn gửi Bob mẫu bit biểu diễn bởi số nguyên $m$ (với $m < n$). Để mã hóa, Alice lũy thừa $m^e$, rồi tính phần dư nguyên khi $m^e$ chia cho $n$. Nói cách khác, giá trị đã mã hóa $c$ của bản rõ $m$ là

$$c = m^e \bmod n$$

Mẫu bit tương ứng bản mã $c$ được gửi cho Bob.

- Để giải mã bản mã $c$ nhận được, Bob tính

$$m = c^d \bmod n$$

cần khóa riêng $(n, d)$.

Làm ví dụ RSA đơn giản, giả sử Bob chọn $p = 5$ và $q = 7$. (Thừa nhận các giá trị này quá nhỏ để an toàn.) Khi đó $n = 35$ và $z = 24$. Bob chọn $e = 5$, vì 5 và 24 không có ước chung. Cuối cùng Bob chọn $d = 29$, vì $5 \cdot 29 - 1$ (tức $ed - 1$) chia hết cho 24. Bob công bố $n = 35$ và $e = 5$, giữ bí mật $d = 29$. Với hai giá trị công khai này, giả sử Alice muốn gửi các chữ l, o, v, e cho Bob. Coi mỗi chữ là số từ 1 đến 26 (a là 1, z là 26), Alice và Bob thực hiện mã hóa và giải mã trong Bảng 8.2 và Bảng 8.3. Lưu ý trong ví dụ này ta coi mỗi trong bốn chữ là một thông điệp riêng. Ví dụ thực tế hơn là chuyển bốn chữ sang biểu diễn ASCII 8 bit rồi mã hóa số nguyên tương ứng mẫu bit 32 bit. (Ví dụ thực tế như vậy tạo số quá dài để in trong sách giáo khoa!)

**Bảng 8.2 ♦ Mã hóa RSA của Alice, $e = 5$, $n = 35**

| Bản rõ Chữ | $m$: biểu diễn số | $m^e$ | Bản mã $c = m^e \bmod n$ |
| :--- | :--- | :--- | :--- |
| l | 12 | 248832 | 17 |
| o | 15 | 759375 | 15 |
| v | 22 | 5153632 | 22 |
| e | 5 | 3125 | 10 |

Với ví dụ «đồ chơi» trong Bảng 8.2 và Bảng 8.3 đã tạo số rất lớn, và ta đã thấy $p$ và $q$ mỗi số nên dài vài trăm bit, một số vấn đề thực tiễn về RSA nảy sinh. Làm sao chọn số nguyên tố lớn? Làm sao chọn $e$ và $d$? Làm sao lũy thừa với số lớn? Thảo luận các vấn đề quan trọng này vượt phạm vi sách; xem [Kaufman 2002] và tài liệu tham khảo trong đó.

**Khóa phiên** (*Session Keys*)

Ta lưu ý lũy thừa RSA đòi hỏi khá tốn thời gian. Do đó RSA thường được dùng thực tế kết hợp với mật mã khóa đối xứng. Ví dụ, nếu Alice muốn gửi Bob lượng dữ liệu mã hóa lớn, cô có thể làm như sau. Trước hết Alice chọn khóa dùng để mã hóa bản thân dữ liệu; khóa này gọi là **khóa phiên** (*session key*), ký hiệu $K_S$. Alice phải thông báo Bob khóa phiên, vì đây là khóa đối xứng chung họ dùng với mật mã khóa đối xứng (ví dụ DES hoặc AES). Alice mã hóa khóa phiên bằng khóa công khai Bob, tức tính $c = (K_S)^e \bmod n$. Bob nhận khóa phiên đã mã hóa RSA $c$ và giải mã để có

**Bảng 8.3 ♦ Giải mã RSA của Bob, $d = 29$, $n = 35**

| Bản mã $c$ | $c^d$ | $m = c^d \bmod n$ | Bản rõ Chữ |
| :--- | :--- | :--- | :--- |
| 17 | 4819685721067509150915091411825223071697 | 12 | l |
| 15 | 127834039403948858939111232757568359375 | 15 | o |
| 22 | 851643319086537701956194499721106030592 | 22 | v |
| 10 | 1000000000000000000000000000000 | 5 | e |

khóa phiên $K_S$. Bob giờ biết khóa phiên Alice dùng để truyền dữ liệu mã hóa.

**Vì sao RSA hoạt động?**

Mã hóa/giải mã RSA trông khá kỳ diệu. Vì sao áp thuật toán mã hóa rồi thuật toán giải mã lại khôi phục thông điệp gốc? Để hiểu vì sao RSA hoạt động, lại ký hiệu $n = pq$, với $p$ và $q$ là số nguyên tố lớn trong RSA. Nhớ rằng, với mã hóa RSA, thông điệp (biểu diễn duy nhất bằng số nguyên) $m$ được lũy thừa bậc $e$ trong số học modulo-$n$, tức

$$c = m^e \bmod n$$

Giải mã là lũy thừa giá trị này bậc $d$, lại trong modulo-$n$. Kết quả bước mã hóa rồi bước giải mã là $(m^e \bmod n)^d \bmod n$. Hãy xem ta nói gì về đại lượng này. Như đã nêu, một tính chất quan trọng của số học modulo là $(a \bmod n)^d \bmod n = a^d \bmod n$ với mọi $a$, $n$, $d$. Vậy với $a = m^e$ trong tính chất này,

$$(m^e \bmod n)^d \bmod n = m^{ed} \bmod n$$

Còn phải chứng minh $m^{ed} \bmod n = m$. Dù ta cố bớt phần «kỳ diệu» vì sao RSA hoạt động, để thiết lập điều này cần một kết quả từ lý thuyết số khá «kỳ diệu». Cụ thể cần kết quả: nếu $p$ và $q$ nguyên tố, $n = pq$, và $z = (p - 1)(q - 1)$, thì $x^y \bmod n$ giống $x^{(y \bmod z)} \bmod n$ [Kaufman 2002]. Áp dụng với $x = m$ và $y = ed$:

$$m^{ed} \bmod n = m^{(ed \bmod z)} \bmod n$$

Nhưng nhớ ta đã chọn $e$ và $d$ sao cho $ed \bmod z = 1$. Suy ra

$$m^{ed} \bmod n = m^1 \bmod n = m$$

đúng kết quả ta tìm! Bằng cách lũy thừa bậc $e$ trước (mã hóa) rồi bậc $d$ (giải mã), ta thu được giá trị gốc $m$. Còn tuyệt vời hơn: nếu lũy thừa bậc $d$ trước rồi bậc $e$ — tức đảo thứ tự mã hóa và giải mã, giải mã trước rồi mã hóa — ta cũng thu $m$ gốc. Kết quả tuyệt vời này suy ngay từ số học modulo:

$$(m^d \bmod n)^e \bmod n = m^{de} \bmod n = m^{ed} \bmod n = (m^e \bmod n)^d \bmod n$$