# 8.10 Tóm tắt

Trong chương này, chúng ta đã xem xét các cơ chế khác nhau mà bộ đôi tình nhân bí mật Bob và Alice có thể dùng để giao tiếp an toàn. Ta thấy Bob và Alice quan tâm đến tính bí mật (*confidentiality*) (để chỉ họ hai hiểu được nội dung thông điệp truyền đi), xác thực đầu cuối (*end-point authentication*) (để chắc chắn họ đang nói chuyện với nhau), và tính toàn vẹn thông điệp (*message integrity*) (để chắc chắn thông điệp không bị thay đổi khi truyền). Dĩ nhiên, nhu cầu giao tiếp an toàn không chỉ giới hạn ở những người tình bí mật. Thực vậy, ở Mục 8.5 đến 8.8 ta đã thấy an ninh có thể được dùng ở nhiều tầng trong kiến trúc mạng để chống lại kẻ xấu với kho vũ khí tấn công rộng lớn.

Phần đầu chương trình bày các nguyên tắc nền tảng của giao tiếp an toàn. Ở Mục 8.2, ta đề cập các kỹ thuật mật mã để mã hóa và giải mã dữ liệu, gồm mật mã khóa đối xứng và mật mã khóa công khai. DES và RSA được xem như hai case study tiêu biểu của hai lớp kỹ thuật mật mã chính đang dùng trong mạng ngày nay. Ở Mục 8.3, ta xem xét hai cách tiếp cận cung cấp tính toàn vẹn thông điệp: mã xác thực thông điệp (MAC — *message authentication codes*) và chữ ký số (*digital signatures*). Hai cách có nhiều điểm song song: cả hai đều dùng hàm băm mật mã và đều cho phép xác minh nguồn thông điệp cũng như tính toàn vẹn của chính thông điệp. Một khác biệt quan trọng là MAC không phụ thuộc mã hóa, trong khi chữ ký số đòi hỏi hạ tầng khóa công khai (PKI). Cả hai kỹ thuật đều được dùng rộng rãi trong thực tế, như ta thấy ở Mục 8.5 đến 8.8. Hơn nữa, chữ ký số được dùng để tạo chứng chỉ số (*digital certificates*), quan trọng để xác minh tính hợp lệ của khóa công khai.

Ở Mục 8.4, ta xem xét xác thực đầu cuối và giới thiệu nonce để chống tấn công phát lại (*replay attack*). Ở Mục 8.5 đến 8.8 ta khảo sát vài giao thức an ninh mạng được dùng rộng rãi trong thực tế. Ta thấy mật mã khóa đối xứng là lõi của PGP, SSL, IPsec và an ninh vô tuyến. Ta thấy mật mã khóa công khai then chốt cho cả PGP và TLS. Ta thấy PGP dùng chữ ký số cho tính toàn vẹn thông điệp, còn TLS và IPsec dùng MAC. Ta cũng khám phá an ninh trong mạng vô tuyến, gồm mạng WiFi và mạng tế bào 4G/5G.

Giờ bạn đã nắm các nguyên tắc cơ bản của mật mã và đã học cách các nguyên tắc này được áp dụng thực tế; bạn đã có tư thế thiết kế giao thức mạng an toàn của riêng mình! Với các kỹ thuật ở Mục 8.2 đến 8.8, Bob và Alice có thể giao tiếp an toàn. Nhưng tính bí mật chỉ là một phần nhỏ trong bức tranh an ninh mạng. Như ta học ở Mục 8.9, ngày càng nhiều trọng tâm an ninh mạng là bảo vệ hạ tầng mạng trước đợt tấn công tiềm năng của kẻ xấu. Vì vậy, phần sau chương ta đề cập tường lửa (*firewall*) và hệ thống IDS (*intrusion detection systems*) — các hệ thống kiểm tra gói tin vào và ra mạng của tổ chức.

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 8

#### Mục 8.1

**R1.** Khác biệt giữa tính bí mật thông điệp (*message confidentiality*) và tính toàn vẹn thông điệp (*message integrity*) là gì? Có thể có tính bí mật mà không có tính toàn vẹn không? Có thể có tính toàn vẹn mà không có tính bí mật không? Biện minh đáp án của bạn.

**R2.** Các thực thể Internet (bộ định tuyến, switch, máy chủ DNS, máy chủ Web, hệ thống đầu cuối người dùng, v.v.) thường cần giao tiếp an toàn. Nêu ba cặp ví dụ cụ thể các thực thể Internet có thể muốn giao tiếp an toàn.

#### Mục 8.2

**R3.** Từ góc nhìn dịch vụ, khác biệt quan trọng giữa hệ thống khóa đối xứng (*symmetric-key system*) và hệ thống khóa công khai (*public-key system*) là gì?

**R4.** Giả sử kẻ xâm nhập có thông điệp đã mã hóa cùng bản giải mã của thông điệp đó. Kẻ xâm nhập có thể thực hiện tấn công chỉ-bản-mã (*ciphertext-only attack*), tấn công bản-mã-đã-biết (*known-plaintext attack*), hay tấn công bản-mã-tự-chọn (*chosen-plaintext attack*) không?

**R5.** Xét một mã khối 8 bit. Mã này có bao nhiêu khối đầu vào có thể? Có bao nhiêu ánh xạ có thể? Nếu coi mỗi ánh xạ là một khóa, thì mã này có bao nhiêu khóa có thể?

**R6.** Giả sử \(N\) người muốn giao tiếp với từng người trong số \(N - 1\) người còn lại bằng mã hóa khóa đối xứng. Mọi giao tiếp giữa hai người \(i\) và \(j\) đều có thể bị mọi người khác trong nhóm \(N\) người này quan sát, và không ai khác trong nhóm được phép giải mã giao tiếp của họ. Cần bao nhiêu khóa cho toàn hệ thống? Giờ giả sử dùng mã hóa khóa công khai. Trường hợp này cần bao nhiêu khóa?

**R7.** Giả sử \(n = 10{,}000\), \(a = 10{,}023\), và \(b = 10{,}004\). Dùng một hằng đẳng số học modulo để tính nhẩm \((a \cdot b) \bmod n\).

**R8.** Giả sử bạn muốn mã hóa thông điệp 10101111 bằng cách mã hóa số thập phân tương ứng với thông điệp. Số thập phân đó là gì?

#### Mục 8.3–8.4

**R9.** Hàm băm cung cấp kiểm tra tính toàn vẹn thông điệp tốt hơn checksum (như checksum Internet) ở điểm nào?

**R10.** Bạn có thể «giải mã» hàm băm của một thông điệp để lấy lại thông điệp gốc không? Giải thích đáp án.

**R11.** Xét biến thể thuật toán MAC (Hình 8.9) trong đó bên gửi gửi \((m, H(m) + s)\), với \(H(m) + s\) là nối \(H(m)\) và \(s\). Biến thể này có lỗ hổng không? Vì sao có hoặc không?

**R12.** Một tài liệu đã ký «có thể xác minh» (*verifiable*) và «không thể giả mạo» (*nonforgeable*) nghĩa là gì?

**R13.** Băm thông điệp được mã hóa khóa công khai cung cấp chữ ký số tốt hơn thông điệp được mã hóa khóa công khai ở điểm nào?

**R14.** Giả sử certifier.com tạo chứng chỉ cho foo.com. Thông thường, toàn bộ chứng chỉ sẽ được mã hóa bằng khóa công khai của certifier.com. Đúng hay sai?

**R15.** Giả sử Alice có thông điệp sẵn sàng gửi cho bất kỳ ai yêu cầu. Hàng nghìn người muốn nhận thông điệp của Alice, nhưng mỗi người đều muốn chắc tính toàn vẹn của thông điệp. Trong bối cảnh này, bạn nghĩ sơ đồ tính toàn vẹn dựa trên MAC hay dựa trên chữ ký số phù hợp hơn? Vì sao?

**R16.** Mục đích của nonce trong giao thức xác thực đầu cuối là gì?

**R17.** Nói nonce là giá trị «một lần trong đời» (*once-in-a-lifetime value*) nghĩa là gì? Trong đời của ai?

**R18.** Sơ đồ tính toàn vẹn thông điệp dựa trên HMAC có dễ bị tấn công phát lại (*playback attacks*) không? Nếu có, làm sao đưa nonce vào sơ đồ để loại bỏ khả năng này?

#### Mục 8.5–8.8

**R19.** Giả sử Bob nhận thông điệp PGP từ Alice. Bob biết chắc Alice tạo thông điệp (chứ không phải, ví dụ, Trudy) như thế nào? PGP có dùng MAC cho tính toàn vẹn thông điệp không?

**R20.** Trong bản ghi TLS (*TLS record*), có trường số thứ tự TLS. Đúng hay sai?

**R21.** Mục đích của các nonce ngẫu nhiên trong bắt tay TLS (*TLS handshake*) là gì?

**R22.** Giả sử một phiên TLS dùng mã khối với CBC. Đúng hay sai: máy chủ gửi IV cho máy khách ở dạng không mã hóa.

**R23.** Giả sử Bob khởi tạo kết nối TCP tới Trudy — người giả danh Alice. Trong bắt tay, Trudy gửi Bob chứng chỉ của Alice. Ở bước nào của thuật toán bắt tay TLS Bob phát hiện mình không giao tiếp với Alice?

**R24.** Xét gửi một luồng gói tin từ Host A tới Host B dùng IPsec. Thông thường, một SA mới sẽ được thiết lập cho mỗi gói trong luồng. Đúng hay sai?

**R25.** Giả sử TCP chạy trên IPsec giữa trụ sở chính và văn phòng chi nhánh trong Hình 8.28. Nếu TCP truyền lại cùng một gói tin, thì hai gói tương ứng do R1 gửi sẽ có cùng số thứ tự trong tiêu đề ESP. Đúng hay sai?

**R26.** IKE SA và IPsec SA là cùng một thứ. Đúng hay sai?

**R27.** Xét WEP cho 802.11. Giả sử dữ liệu là 10101100 và keystream là 1111000. Bản mã (*ciphertext*) kết quả là gì?

#### Mục 8.9

**R28.** Bộ lọc gói có trạng thái (*stateful packet filters*) duy trì hai cấu trúc dữ liệu. Nêu tên và mô tả ngắn chức năng của chúng.

**R29.** Xét bộ lọc gói truyền thống (không trạng thái). Bộ lọc này có thể lọc gói dựa trên bit cờ TCP cũng như các trường tiêu đề khác. Đúng hay sai?

**R30.** Trong bộ lọc gói truyền thống, mỗi giao diện có thể có danh sách kiểm soát truy cập (*access control list*) riêng. Đúng hay sai?

**R31.** Vì sao cổng ứng dụng (*application gateway*) phải hoạt động cùng bộ lọc trên bộ định tuyến mới hiệu quả?

**R32.** IDS và IPS dựa trên chữ ký (*signature-based*) kiểm tra vào tải trọng của các phân đoạn TCP và UDP. Đúng hay sai?

### Bài tập

**P1.** Dùng mã monoalphabetic trong Hình 8.3, mã hóa thông điệp “This is an easy problem.” Giải mã thông điệp “rmij'u uamu xyj.”

**P2.** Chứng minh tấn công bản-mã-đã-biết của Trudy — trong đó cô biết các cặp dịch (bản mã, bản rõ) cho bảy chữ cái — giảm số hoán vị thay thế phải kiểm tra trong ví dụ Mục 8.2.1 khoảng \(10^9\).

**P3.** Xét hệ polyalphabetic trong Hình 8.4. Một tấn công bản-mã-tự-chọn có thể lấy mã hóa bản rõ của thông điệp “The quick brown fox jumps over the lazy dog.” có đủ để giải mã mọi thông điệp không? Vì sao có hoặc không?

**P4.** Xét mã khối trong Hình 8.5. Giả sử mỗi mã khối \(T_i\) đơn giản đảo thứ tự tám bit đầu vào (ví dụ 11110000 thành 00001111). Giả sử thêm scrambler 64 bit không sửa bit nào (tức bit thứ \(m\) ở đầu ra bằng bit thứ \(m\) ở đầu vào).

a. Với \(n = 3\) và đầu vào 64 bit ban đầu bằng 10100000 lặp lại tám lần, giá trị đầu ra là gì?

b. Lặp lại phần (a) nhưng đổi bit cuối của đầu vào 64 bit ban đầu từ 0 thành 1.

c. Lặp phần (a) và (b) nhưng giả sử scrambler 64 bit đảo thứ tự 64 bit.

**P5.** Xét mã khối trong Hình 8.5. Với một «khóa» cho trước, Alice và Bob cần giữ tám bảng, mỗi bảng 8 bit × 8 bit. Để Alice (hoặc Bob) lưu cả tám bảng, cần bao nhiêu bit? Con số này so với số bit cần cho mã khối 64 bit bảng đầy đủ thế nào?

**P6.** Xét mã khối 3 bit trong Bảng 8.1. Giả sử bản rõ là 100100100.

a. Ban đầu giả sử không dùng CBC. Bản mã kết quả là gì?

b. Giả sử Trudy nghe lén bản mã. Giả sử cô biết đang dùng mã khối 3 bit không CBC (nhưng không biết mã cụ thể), cô suy luận được gì?

c. Giờ giả sử dùng CBC với IV = 111. Bản mã kết quả là gì?

**P7.**

a. Dùng RSA, chọn \(p = 3\) và \(q = 11\), và mã hóa từ “dog” bằng cách mã hóa từng chữ riêng. Áp dụng thuật toán giải mã lên bản mã để lấy lại bản rõ ban đầu.

b. Lặp phần (a) nhưng giờ mã hóa “dog” như một thông điệp \(m\) duy nhất.

**P8.** Xét RSA với \(p = 5\) và \(q = 11\).

a. \(n\) và \(z\) là gì?

b. Cho \(e = 3\). Vì sao đây là lựa chọn chấp nhận được cho \(e\)?

c. Tìm \(d\) sao cho \(de = 1 \pmod z\) và \(d \neq 160\).

d. Mã hóa thông điệp \(m = 8\) bằng khóa \((n, e)\). Gọi \(c\) là bản mã tương ứng. Trình bày đầy đủ. Gợi ý: để đơn giản tính toán, dùng hằng đẳng:

\[
[(a \bmod n) \cdot (b \bmod n)] \bmod n = (a \cdot b) \bmod n
\]

**P9.** Trong bài toán này, ta khám phá thuật toán mã hóa khóa công khai Diffie-Hellman (DH), cho phép hai thực thể thỏa thuận khóa dùng chung. Thuật toán DH dùng số nguyên tố lớn \(p\) và số lớn khác \(g\) nhỏ hơn \(p\). Cả \(p\) và \(g\) được công khai (kẻ tấn công cũng biết). Trong DH, Alice và Bob mỗi bên độc lập chọn khóa bí mật \(S_A\) và \(S_B\). Alice tính khóa công khai \(T_A\) bằng cách lũy thừa \(g\) lên \(S_A\) rồi lấy mod \(p\). Bob tương tự tính \(T_B\) bằng \(g^{S_B} \bmod p\). Alice và Bob trao đổi khóa công khai qua Internet. Alice tính khóa bí mật dùng chung \(S\) bằng cách lũy thừa \(T_B\) lên \(S_A\) rồi lấy mod \(p\). Bob tính khóa dùng chung \(S'\) bằng cách lũy thừa \(T_A\) lên \(S_B\) rồi lấy mod \(p\).

a. Chứng minh nói chung Alice và Bob thu được cùng khóa đối xứng, tức chứng minh \(S = S'\).

b. Với \(p = 11\) và \(g = 2\), giả sử Alice và Bob chọn khóa riêng \(S_A = 5\) và \(S_B = 12\). Tính khóa công khai \(T_A\) và \(T_B\) của Alice và Bob. Trình bày đầy đủ.

c. Tiếp phần (b), tính \(S\) là khóa đối xứng dùng chung. Trình bày đầy đủ.

d. Vẽ sơ đồ thời gian cho thấy Diffie-Hellman có thể bị tấn công người-đứng-giữa (*man-in-the-middle*). Sơ đồ có ba đường dọc: một cho Alice, một cho Bob, một cho kẻ tấn công Trudy.

**P10.** Giả sử Alice muốn giao tiếp với Bob bằng mật mã khóa đối xứng với khóa phiên \(K_S\). Ở Mục 8.2, ta đã học mật mã khóa công khai có thể phân phối khóa phiên từ Alice tới Bob. Trong bài toán này, ta khám phá phân phối khóa phiên — không dùng mật mã khóa công khai — qua trung tâm phân phối khóa (KDC — *key distribution center*). KDC là máy chủ chia sẻ khóa đối xứng bí mật duy nhất với mỗi người dùng đăng ký. Với Alice và Bob, ký hiệu các khóa đó là \(K_{A\text{-}KDC}\) và \(K_{B\text{-}KDC}\). Thiết kế sơ đồ dùng KDC phân phối \(K_S\) cho Alice và Bob. Sơ đồ của bạn dùng ba thông điệp: từ Alice tới KDC; từ KDC tới Alice; cuối cùng từ Alice tới Bob. Thông điệp đầu là \(K_{A\text{-}KDC}(A, B)\). Dùng ký hiệu \(K_{A\text{-}KDC}\), \(K_{B\text{-}KDC}\), \(S\), \(A\), và \(B\) trả lời:

a. Thông điệp thứ hai là gì?

b. Thông điệp thứ ba là gì?

**P11.** Tính một thông điệp thứ ba, khác hai thông điệp trong Hình 8.8, có cùng checksum với các thông điệp trong Hình 8.8.

**P12.** Giả sử Alice và Bob chia sẻ hai khóa bí mật: khóa xác thực \(S_1\) và khóa mã hóa đối xứng \(S_2\). Mở rộng Hình 8.9 để cung cấp cả tính toàn vẹn lẫn tính bí mật.

**P13.** Trong giao thức phân phối tệp P2P BitTorrent (xem Chương 2), seed chia tệp thành các khối và peer phân phối lại khối cho nhau. Không có bảo vệ, kẻ tấn công dễ gây hỗn loạn trong torrent bằng cách giả danh peer tốt và gửi khối giả cho tập con peer. Các peer không nghi ngờ này lại phân phối khối giả cho peer khác, rồi lan rộng hơn nữa. Vì vậy BitTorrent cần cơ chế cho peer xác minh tính toàn vẹn khối để không phân phối khối giả. Giả sử khi peer tham gia torrent, ban đầu nhận tệp `.torrent` từ nguồn hoàn toàn tin cậy. Mô tả sơ đồ đơn giản cho peer xác minh tính toàn vẹn khối.

**P14.** Giao thức định tuyến OSPF dùng MAC thay vì chữ ký số để cung cấp tính toàn vẹn thông điệp. Bạn nghĩ vì sao chọn MAC thay vì chữ ký số?

**P15.** Xét giao thức xác thực trong Hình 8.18, trong đó Alice xác thực bản thân với Bob — ta thấy hoạt động tốt (không tìm thấy lỗ hổng). Giờ giả sử trong khi Alice xác thực với Bob, Bob phải xác thực bản thân với Alice. Nêu kịch bản Trudy, giả danh Alice, có thể xác thực với Bob như Alice. (Gợi ý: xét chuỗi thao tác của giao thức — một lần Trudy khởi tạo, một lần Bob khởi tạo — có thể xen kẽ tùy ý. Chú ý cả Bob và Alice đều dùng nonce, và nếu không cẩn thận, cùng một nonce có thể bị dùng ác ý.)

**P16.** Câu hỏi tự nhiên là liệu ta có thể dùng nonce và mật mã khóa công khai để giải bài toán xác thực đầu cuối ở Mục 8.4. Xét giao thức «tự nhiên» sau: (1) Alice gửi “I am Alice” cho Bob. (2) Bob chọn nonce \(R\) và gửi cho Alice. (3) Alice dùng khóa riêng mã hóa nonce và gửi giá trị kết quả cho Bob. (4) Bob áp dụng khóa công khai của Alice lên thông điệp nhận được. Bob tính được \(R\) và xác thực Alice.

a. Vẽ sơ đồ giao thức này, dùng ký hiệu khóa công khai và khóa riêng như trong sách.

b. Giả sử không dùng chứng chỉ. Mô tả cách Trudy trở thành «người-đứng-giữa» (*woman-in-the-middle*) bằng cách chặn thông điệp của Alice rồi giả danh Alice với Bob.

**P17.** Hình 8.21 cho các thao tác Alice phải thực hiện với PGP để cung cấp tính bí mật, xác thực và tính toàn vẹn. Vẽ các thao tác tương ứng Bob phải thực hiện trên gói nhận từ Alice.

**P18.** Giả sử Alice muốn gửi e-mail cho Bob. Bob có cặp khóa công khai–riêng \((K_B^+, K_B^-)\), và Alice có chứng chỉ của Bob. Nhưng Alice không có cặp khóa công khai–riêng. Alice và Bob (và cả thế giới) dùng chung hàm băm \(H(\cdot)\).

a. Trong tình huống này, có thể thiết kế sơ đồ để Bob xác minh Alice tạo thông điệp không? Nếu có, trình bày bằng sơ đồ khối cho Alice và Bob.

b. Có thể thiết kế sơ đồ cung cấp tính bí mật khi gửi thông điệp từ Alice tới Bob không? Nếu có, trình bày bằng sơ đồ khối cho Alice và Bob.

**P19.** Xét đầu ra Wireshark dưới đây cho một phần phiên SSL.

a. Gói Wireshark 112 do máy khách hay máy chủ gửi?

b. Địa chỉ IP và số cổng của máy chủ là gì?

c. Giả sử không mất gói và không truyền lại, số thứ tự của phân đoạn TCP tiếp theo do máy khách gửi sẽ là gì?

d. Gói Wireshark 112 chứa bao nhiêu bản ghi SSL?

e. Gói 112 chứa Master Secret, Encrypted Master Secret, hay không chứa cả hai?

f. Giả sử trường loại bắt tay dài 1 byte và mỗi trường độ dài dài 3 byte, giá trị byte đầu và byte cuối của Master Secret (hoặc Encrypted Master Secret) là gì?

g. Thông điệp bắt tay đã mã hóa của máy khách tính đến bao nhiêu bản ghi SSL?

h. Thông điệp bắt tay đã mã hóa của máy chủ tính đến bao nhiêu bản ghi SSL?

**P20.** Ở Mục 8.6.1, ta thấy không có số thứ tự, Trudy (người-đứng-giữa) có thể gây hỗn loạn trong phiên TLS bằng cách hoán đổi các phân đoạn TCP. Trudy có làm tương tự bằng cách xóa một phân đoạn TCP không? Cô cần làm gì để tấn công xóa thành công? Tấn công đó có tác động gì?

*(Ảnh chụp Wireshark được in lại với sự cho phép của Wireshark Foundation.)*

**P21.** Giả sử Alice và Bob giao tiếp qua phiên TLS. Giả sử kẻ tấn công — không có khóa dùng chung nào — chèn một phân đoạn TCP giả vào luồng gói với checksum TCP, số thứ tự, địa chỉ IP và cổng đúng. TLS phía nhận có chấp nhận gói giả và đưa tải trọng lên ứng dụng nhận không? Vì sao có hoặc không?

**P22.** Các câu đúng/sai sau liên quan Hình 8.28.

a. Khi host trong 172.16.1/24 gửi datagram tới máy chủ Amazon.com, bộ định tuyến R1 mã hóa datagram bằng IPsec.

b. Khi host trong 172.16.1/24 gửi datagram tới host trong 172.16.2/24, bộ định tuyến R1 đổi địa chỉ nguồn và đích của datagram IP.

c. Giả sử host trong 172.16.1/24 khởi tạo kết nối TCP tới máy chủ Web trong 172.16.2/24. Trong kết nối này, mọi datagram do R1 gửi có số giao thức 50 trong trường tiêu đề IPv4 ngoài cùng bên trái.

d. Xét gửi phân đoạn TCP từ host trong 172.16.1/24 tới host trong 172.16.2/24. Giả sử xác nhận cho phân đoạn này bị mất nên TCP truyền lại phân đoạn. Vì IPsec dùng số thứ tự, R1 sẽ không truyền lại phân đoạn TCP.

**P23.** Xét ví dụ Hình 8.28. Giả sử Trudy là người-đứng-giữa, có thể chèn datagram vào luồng datagram từ R1 tới R2. Trong tấn công phát lại (*replay attack*), Trudy gửi bản sao trùng lặp một datagram R1 gửi tới R2. R2 có giải mã datagram trùng và chuyển tiếp vào mạng chi nhánh không? Nếu không, mô tả chi tiết cách R2 phát hiện datagram trùng.

**P24.** Đưa bảng lọc (*filter table*) và bảng kết nối (*connection table*) cho tường lửa có trạng thái hạn chế nhất có thể nhưng đạt các mục tiêu sau:

a. Cho mọi người dùng nội bộ thiết lập phiên Telnet tới host bên ngoài.

b. Cho người dùng bên ngoài duyệt Web site công ty tại 222.22.0.12.

c. Nhưng chặn mọi lưu lượng vào và ra khác. Mạng nội bộ là 222.22/16. Trong lời giải, giả sử bảng kết nối đang cache ba kết nối, tất cả từ trong ra ngoài. Bạn cần đặt địa chỉ IP và số cổng thích hợp.

**P25.** Giả sử Alice muốn truy cập Web site activist.com bằng dịch vụ kiểu TOR. Dịch vụ dùng hai proxy không thông đồng Proxy1 và Proxy2. Alice trước hết lấy chứng chỉ (mỗi cái chứa khóa công khai) của Proxy1 và Proxy2 từ máy chủ trung tâm. Ký hiệu \(K_1^+(\cdot)\), \(K_2^+(\cdot)\), \(K_1^-(\cdot)\), và \(K_2^-(\cdot)\) cho mã hóa/giải mã bằng khóa RSA công khai và riêng.

a. Dùng sơ đồ thời gian, đưa giao thức (đơn giản nhất có thể) cho Alice thiết lập khóa phiên dùng chung \(S_1\) với Proxy1. Ký hiệu \(S_1(m)\) cho mã hóa/giải mã dữ liệu \(m\) bằng khóa dùng chung \(S_1\).

b. Dùng sơ đồ thời gian, đưa giao thức (đơn giản nhất có thể) cho Alice thiết lập khóa phiên dùng chung \(S_2\) với Proxy2 mà không lộ địa chỉ IP của cô cho Proxy2.

c. Giả sử khóa dùng chung \(S_1\) và \(S_2\) đã thiết lập. Dùng sơ đồ thời gian, đưa giao thức (đơn giản nhất có thể và không dùng mật mã khóa công khai) cho Alice yêu cầu trang html từ activist.com mà không lộ IP cho Proxy2 và không lộ cho Proxy1 site cô đang truy cập. Sơ đồ kết thúc khi yêu cầu HTTP tới activist.com.

## Bài lab Wireshark: SSL

Trong lab này (có trên trang Web của sách), ta khảo sát giao thức Secure Sockets Layer (SSL). Nhớ lại Mục 8.6: SSL dùng để bảo mật kết nối TCP và được dùng rộng rãi trong giao dịch Internet an toàn. Trong lab, ta tập trung các bản ghi SSL gửi qua kết nối TCP. Ta cố phân loại từng bản ghi và hiểu vì sao và như thế nào cho mỗi bản ghi. Ta khảo sát các loại bản ghi SSL và các trường trong thông điệp SSL bằng cách phân tích trace các bản ghi SSL giữa máy của bạn và máy chủ thương mại điện tử.

## Bài lab IPsec

Trong lab này (có trên trang Web của sách), ta khám phá cách tạo IPsec SA giữa các máy linux. Phần đầu lab có thể làm với hai máy linux thường, mỗi máy một card Ethernet. Phần hai cần bốn máy linux, hai máy có hai card Ethernet. Nửa sau lab, bạn tạo IPsec SA dùng giao thức ESP ở chế độ tunnel. Bạn làm bằng cách tạo SA thủ công trước, rồi để IKE tạo SA.

## Phỏng vấn Steven M. Bellovin

Steven M. Bellovin gia nhập khoa Đại học Columbia sau nhiều năm tại Network Services Research Lab, AT&T Labs Research ở Florham Park, New Jersey. Ông tập trung vào mạng, an ninh, và vì sao hai lĩnh vực này không tương thích. Năm 1995, ông nhận Giải Usenix Lifetime Achievement Award cho công trình tạo Usenet — mạng trao đổi newsgroup đầu tiên nối từ hai máy tính trở lên và cho phép người dùng chia sẻ thông tin cùng thảo luận. Steve cũng là thành viên được bầu của Viện Hàn lâm Kỹ thuật Quốc gia Hoa Kỳ. Ông nhận bằng Cử nhân từ Đại học Columbia và Tiến sĩ từ Đại học Bắc Carolina tại Chapel Hill.

**Điều gì khiến bạn chuyên sâu lĩnh vực an ninh mạng?**

Nghe có vẻ lạ, nhưng đáp án đơn giản: vì vui. Nền tảng của tôi là lập trình hệ thống và quản trị hệ thống, dẫn khá tự nhiên tới an ninh. Tôi luôn quan tâm truyền thông, từ thời còn làm lập trình hệ thống bán thời gian khi học đại học. Công việc an ninh của tôi vẫn được thúc đẩy bởi hai điều — mong muốn giữ máy tính hữu ích, nghĩa là chức năng không bị kẻ tấn công làm hỏng, và mong muốn bảo vệ quyền riêng tư.

**Tầm nhìn của bạn cho Usenet lúc phát triển nó là gì? Và giờ thì sao?**

Ban đầu ta xem đó là cách thảo luận khoa học máy tính và lập trình khắp đất nước, với nhiều dùng cục bộ cho việc quản trị, quảng cáo bán hàng, v.v. Thực tế dự đoán ban đầu của tôi là một đến hai thông điệp mỗi ngày, từ 50 đến 100 site nhiều nhất — mãi mãi. Tuy nhiên tăng trưởng thật nằm ở chủ đề liên quan con người, gồm — nhưng không chỉ — tương tác con người với máy tính. Newsgroup yêu thích của tôi qua các năm là rec.woodworking, cũng như sci.crypt. Một phần netnews đã bị Web thay thế. Nếu thiết kế lại hôm nay, nó sẽ rất khác. Nhưng netnews vẫn vượt trội khi cần tiếp cận độc giả rất rộng quan tâm chủ đề mà không phụ thuộc site Web cụ thể.

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp? Theo cách nào?**

Giáo sư Fred Brooks — người sáng lập và chủ khoa đầu tiên khoa Khoa học Máy tính tại Đại học Bắc Carolina tại Chapel Hill, quản lý đội phát triển IBM S/360 và OS/360, và tác giả *The Mythical Man-Month* — có ảnh hưởng to lớn tới sự nghiệp của tôi. Trên hết, ông dạy tôi cách nhìn và cân nhắc đánh đổi — cách nhìn bài toán trong bối cảnh thế giới thực (và thế giới thực lộn xộn hơn lý thuyết gia muốn), và cách cân bằng lợi ích mâu thuẫn khi thiết kế giải pháp. Hầu hết công việc máy tính là kỹ thuật — nghệ thuật đưa ra đánh đổi đúng để thỏa nhiều mục tiêu trái ngược.

**Tầm nhìn của bạn cho tương lai mạng và an ninh là gì?**

Tới nay, phần lớn an ninh ta có đến từ cô lập. Tường lửa, ví dụ, hoạt động bằng cách cắt truy cập tới máy và dịch vụ nhất định. Nhưng ta đang trong kỷ nguyên kết nối ngày càng tăng — cô lập mọi thứ ngày càng khó. Tệ hơn, hệ thống sản xuất của ta cần nhiều mảnh ghép tách rời, nối với nhau bằng mạng. Bảo mật toàn bộ đó là một trong thách thức lớn nhất của ta.

**Bạn nói những tiến bộ lớn nhất trong an ninh là gì? Ta còn phải đi bao xa?**

Ít nhất về mặt khoa học, ta biết cách làm mật mã. Điều đó giúp rất nhiều. Nhưng hầu hết vấn đề an ninh do mã lỗi, và đó là bài toán khó hơn nhiều. Thực tế đó là bài toán chưa giải lâu đời nhất trong khoa học máy tính, và tôi nghĩ sẽ vẫn vậy. Thách thức là tìm cách bảo mật hệ thống khi ta phải xây chúng từ thành phần không an toàn. Ta đã làm được điều đó cho độ tin cậy trước lỗi phần cứng; ta có làm tương tự cho an ninh không?

**Bạn có lời khuyên gì cho sinh viên về Internet và an ninh mạng?**

Học cơ chế là phần dễ. Học cách «nghĩ hoài nghi» (*think paranoid*) khó hơn. Bạn phải nhớ phân phối xác suất không áp dụng — kẻ tấn công có thể và sẽ tìm điều kiện không chắc xảy ra. Và chi tiết quan trọng — rất quan trọng.