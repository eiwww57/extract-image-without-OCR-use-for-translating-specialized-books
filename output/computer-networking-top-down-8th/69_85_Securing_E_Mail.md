# 8.5 Bảo mật thư điện tử

Ở các mục trước, chúng ta đã xem xét các vấn đề cơ bản về an ninh mạng, gồm mật mã khóa đối xứng và mật mã khóa công khai, xác thực đầu cuối (*end-point authentication*), phân phối khóa, tính toàn vẹn thông điệp (*message integrity*) và chữ ký số (*digital signature*). Giờ ta sẽ xem các công cụ này đang được dùng thế nào để cung cấp an ninh trên Internet. Điều thú vị là có thể cung cấp dịch vụ an ninh ở bất kỳ một trong bốn tầng trên cùng của ngăn xếp giao thức Internet. Khi an ninh được cung cấp cho một giao thức tầng ứng dụng cụ thể, ứng dụng dùng giao thức đó sẽ được hưởng một hoặc nhiều dịch vụ an ninh, chẳng hạn tính bí mật (*confidentiality*), xác thực hoặc tính toàn vẹn. Khi an ninh được cung cấp cho giao thức tầng vận chuyển, mọi ứng dụng dùng giao thức đó đều được hưởng dịch vụ an ninh của giao thức vận chuyển. Khi an ninh được cung cấp ở tầng mạng theo cơ sở máy chủ–máy chủ, mọi đoạn tầng vận chuyển (và do đó mọi dữ liệu tầng ứng dụng) đều được hưởng dịch vụ an ninh của tầng mạng. Khi an ninh được cung cấp theo cơ sở liên kết, dữ liệu trong mọi khung đi qua liên kết đều nhận dịch vụ an ninh của liên kết. Từ Mục 8.5 đến 8.8, ta xem các công cụ an ninh đang được dùng ở tầng ứng dụng, vận chuyển, mạng và liên kết. Nhất quán với cấu trúc chung của sách, ta bắt đầu từ đỉnh ngăn xếp giao thức và thảo luận an ninh ở tầng ứng dụng. Cách tiếp cận của ta là lấy một ứng dụng cụ thể, thư điện tử, làm nghiên cứu tình huống cho an ninh tầng ứng dụng. Sau đó ta đi xuống ngăn xếp giao thức. Ta sẽ xem giao thức TLS (cung cấp an ninh ở tầng vận chuyển), IPsec (cung cấp an ninh ở tầng mạng) và an ninh của giao thức LAN không dây IEEE 802.11. Bạn có thể thắc mắc tại sao chức năng an ninh lại được cung cấp ở nhiều hơn một tầng trên Internet. Chỉ cần cung cấp chức năng an ninh ở tầng mạng rồi xong không đủ sao? Câu hỏi này có hai câu trả lời. Thứ nhất, dù an ninh ở tầng mạng có thể đưa ra «phủ toàn» bằng cách mã hóa toàn bộ dữ liệu trong datagram (tức là mọi đoạn tầng vận chuyển)

![Hình 8.18](images/fig_8_18.png)

*Hình 8.18 ♦ Giao thức ap4.0 và kịch bản thất bại*

Nhãn trên hình: Alice; *R*; *K_A^B*(*R*); I am Alice; Bob.

và bằng cách xác thực mọi địa chỉ IP nguồn, nó không thể cung cấp an ninh ở mức người dùng. Ví dụ, một trang thương mại không thể dựa vào an ninh tầng IP để xác thực khách hàng đang mua hàng trên trang đó. Vì vậy cần chức năng an ninh ở các tầng cao hơn cũng như phủ toàn ở các tầng thấp hơn. Thứ hai, nhìn chung dễ triển khai dịch vụ Internet mới, kể cả dịch vụ an ninh, ở các tầng cao hơn của ngăn xếp giao thức. Trong khi chờ an ninh được triển khai rộng rãi ở tầng mạng — có lẽ vẫn còn nhiều năm nữa — nhiều nhà phát triển ứng dụng «tự làm luôn» và đưa chức năng an ninh vào ứng dụng ưa thích của họ. Một ví dụ kinh điển là Pretty Good Privacy (PGP), cung cấp thư điện tử an toàn (sẽ thảo luận sau trong mục này). Chỉ cần mã ứng dụng phía máy khách và máy chủ, PGP là một trong những công nghệ an ninh đầu tiên được dùng rộng rãi trên Internet.

## 8.5.1 Thư điện tử an toàn

Giờ ta dùng các nguyên tắc mật mã ở Mục 8.2 đến 8.3 để tạo hệ thống thư điện tử an toàn. Ta xây dựng thiết kế mức cao này theo từng bước, mỗi bước bổ sung dịch vụ an ninh mới. Khi thiết kế hệ thống thư điện tử an toàn, hãy nhớ ví dụ «nóng» ở Mục 8.1 — mối tình giữa Alice và Bob. Hãy tưởng tượng Alice muốn gửi thư điện tử cho Bob, và Trudy muốn xen vào. Trước khi lao vào thiết kế hệ thống thư điện tử an toàn cho Alice và Bob, ta nên xem họ cần những tính năng an ninh nào nhất. Trước hết và quan trọng nhất là tính bí mật. Như đã thảo luận ở Mục 8.1, cả Alice lẫn Bob đều không muốn Trudy đọc thư của Alice. Tính năng thứ hai mà Alice và Bob có lẽ muốn có trong hệ thống thư điện tử an toàn là xác thực người gửi (*sender authentication*). Cụ thể, khi Bob nhận thông điệp «Tôi không còn yêu anh nữa. Tôi không muốn gặp anh nữa. Trước đây là của anh, Alice», anh tự nhiên muốn chắc chắn thông điệp do Alice gửi chứ không phải Trudy. Một tính năng nữa mà hai người yêu sẽ trân trọng là tính toàn vẹn thông điệp, tức đảm bảo thông điệp Alice gửi không bị chỉnh sửa trên đường tới Bob. Cuối cùng, hệ thống thư điện tử cần cung cấp xác thực người nhận (*receiver authentication*); tức Alice muốn chắc chắn cô đang gửi thư cho Bob chứ không phải người khác (ví dụ Trudy) đang giả danh Bob. Vậy hãy bắt đầu bằng mối quan tâm hàng đầu: tính bí mật. Cách trực tiếp nhất để đạt tính bí mật là Alice mã hóa thông điệp bằng công nghệ khóa đối xứng (như DES hoặc AES) và Bob giải mã khi nhận. Như đã thảo luận ở Mục 8.2, nếu khóa đối xứng đủ dài và chỉ Alice và Bob có khóa, thì cực kỳ khó để bất kỳ ai khác (kể cả Trudy) đọc được thông điệp. Dù cách này trực tiếp, nó gặp khó khăn cơ bản đã nói ở Mục 8.2 — phân phối khóa đối xứng sao cho chỉ Alice và Bob có bản sao. Do đó ta tự nhiên xét cách khác — mật mã khóa công khai (dùng, ví dụ, RSA). Với

cách tiếp cận khóa công khai, Bob công bố khóa công khai của mình (ví dụ trên máy chủ khóa công khai hoặc trang Web cá nhân), Alice mã hóa thông điệp bằng khóa công khai của Bob rồi gửi thông điệp đã mã hóa tới địa chỉ thư của Bob. Khi Bob nhận thông điệp, anh chỉ cần giải mã bằng khóa riêng. Giả sử Alice chắc chắn khóa công khai đó đúng là của Bob, cách này là phương tiện xuất sắc để đạt tính bí mật mong muốn. Tuy nhiên có một vấn đề: mã hóa khóa công khai tương đối kém hiệu quả, nhất là với thông điệp dài. Để khắc phục vấn đề hiệu quả, hãy dùng khóa phiên (*session key*) (đã thảo luận ở Mục 8.2.2). Cụ thể, Alice (1) chọn ngẫu nhiên một khóa phiên đối xứng *K_S*, (2) mã hóa thông điệp *m* bằng khóa đối xứng, (3) mã hóa khóa đối xứng bằng khóa công khai của Bob, *K_B^+*, (4) nối thông điệp đã mã hóa với khóa đối xứng đã mã hóa để tạo một «gói» (*package*), và (5) gửi gói tới địa chỉ thư của Bob. Các bước được minh họa ở Hình 8.19. (Trong hình này và các hình sau, dấu «+» trong vòng tròn biểu thị phép nối và dấu «−» trong vòng tròn biểu thị phép tách nối.) Khi Bob nhận gói, anh (1) dùng khóa riêng *K_B^−* để lấy khóa đối xứng *K_S*, và (2) dùng khóa đối xứng *K_S* để giải mã thông điệp *m*. Sau khi đã thiết kế hệ thống thư điện tử an toàn cung cấp tính bí mật, hãy thiết kế hệ thống khác cung cấp cả xác thực người gửi và tính toàn vẹn thông điệp. Giả sử tạm thời Alice và Bob không còn quan tâm tính bí mật (họ muốn chia sẻ cảm xúc với mọi người!) mà chỉ quan tâm xác thực người gửi và tính toàn vẹn thông điệp. Để làm việc này, ta dùng chữ ký số và bản tóm lược thông điệp (*message digest*), như mô tả ở Mục 8.3. Cụ thể, Alice (1) áp hàm băm *H* (ví dụ MD5) lên thông điệp *m* để thu bản tóm lược thông điệp, (2) ký kết quả hàm băm bằng khóa riêng *K_A^−* để tạo chữ ký số, (3) nối thông điệp gốc (chưa mã hóa) với chữ ký để tạo gói, và (4) gửi gói tới địa chỉ thư của Bob. Khi Bob nhận gói, anh (1) áp khóa công khai của Alice, *K_A^+*, lên bản tóm lược thông điệp đã ký

![Hình 8.19](images/fig_8_19.png)

*Hình 8.19 ♦ Alice dùng khóa phiên đối xứng K_S để gửi thư bí mật cho Bob*

Nhãn trên hình: *K_S*(.); *K_S*(*m*); *K_S*; *K_B^+*(.); *K_B^+* \| *K_S*; *m*; «+»; Internet; «−»; *K_B^−*(.); Alice gửi thư điện tử *m*; Bob nhận thư điện tử *m*.

và (2) so sánh kết quả phép toán này với giá trị băm *H* do chính anh tính từ thông điệp. Các bước được minh họa ở Hình 8.20. Như đã thảo luận ở Mục 8.3, nếu hai kết quả giống nhau, Bob có thể khá tin chắc thông điệp do Alice gửi và không bị thay đổi. Giờ hãy xét thiết kế hệ thống thư điện tử cung cấp tính bí mật, xác thực người gửi và tính toàn vẹn thông điệp. Việc này làm được bằng cách kết hợp quy trình ở Hình 8.19 và Hình 8.20. Alice trước hết tạo gói sơ bộ, đúng như Hình 8.20, gồm thông điệp gốc cùng giá trị băm của thông điệp đã được ký số. Sau đó cô coi gói sơ bộ này như một thông điệp và gửi thông điệp mới qua các bước phía người gửi ở Hình 8.19, tạo gói mới gửi cho Bob. Các bước Alice thực hiện được cho ở Hình 8.21. Khi Bob nhận gói, anh trước hết áp phần phía anh của Hình 8.19 rồi phần phía anh của

Hình 8.20 ♦ Dùng hàm băm và chữ ký số để cung cấp xác thực người gửi và tính toàn vẹn thông điệp *H*(.) \| *K_A^−*(.) \| *K_A^+*(.) \| *K_A^−*(*H*(*m*)) \| *K_A^−*(*H*(*m*)) *m*

*m* *m* + \| Internet \| −

Alice gửi thư điện tử *m* Bob nhận thư điện tử *m* *H*(.) So sánh

![Hình 8.20](images/fig_8_20.png)

*Hình 8.20 ♦ Dùng hàm băm và chữ ký số để cung cấp xác thực người gửi và tính toàn vẹn thông điệp*

Nhãn trên hình: *H*(.); *K_A^−*(.); *K_A^+*(.); *K_A^−*(*H*(*m*)); *m*; «+»; Internet; «−»; Alice gửi thư điện tử *m*; Bob nhận thư điện tử *m*; *H*(.); So sánh.

Hình 8.21 ♦ Alice dùng mật mã khóa đối xứng, mật mã khóa công khai, hàm băm và chữ ký số để cung cấp tính bí mật, xác thực người gửi và tính toàn vẹn thông điệp *H*(.) \| *K_A^−*(.)

*K_S*(.)

*K_S* *K_A^−*(*H*(*m*)) *m*

*m* +

+ to Internet

*K_B^+*(.)

![Hình 8.21](images/fig_8_21.png)

*Hình 8.21 ♦ Alice dùng mật mã khóa đối xứng, mật mã khóa công khai, hàm băm và chữ ký số để cung cấp tính bí mật, xác thực người gửi và tính toàn vẹn thông điệp*

Nhãn trên hình: *H*(.); *K_A^−*(.); *K_S*(.); *K_S*; *K_A^−*(*H*(*m*)); *m*; «+»; «+ to Internet»; *K_B^+*(.).

phía Hình 8.20. Rõ ràng thiết kế này đạt mục tiêu cung cấp tính bí mật, xác thực người gửi và tính toàn vẹn thông điệp. Lưu ý trong sơ đồ này Alice dùng mật mã khóa công khai hai lần: một lần với khóa riêng của cô và một lần với khóa công khai của Bob. Tương tự, Bob cũng dùng mật mã khóa công khai hai lần — một lần với khóa riêng và một lần với khóa công khai của Alice. Thiết kế thư điện tử an toàn nêu ở Hình 8.21 có lẽ đáp ứng an ninh đủ cho đa số người dùng thư trong hầu hết tình huống. Tuy nhiên vẫn còn một vấn đề quan trọng cần giải quyết. Thiết kế ở Hình 8.21 yêu cầu Alice có khóa công khai của Bob, và Bob có khóa công khai của Alice. Phân phối các khóa công khai này là bài toán không đơn giản. Ví dụ Trudy có thể giả danh Bob và đưa Alice khóa công khai của chính cô trong khi nói đó là khóa của Bob, giúp cô nhận thông điệp dành cho Bob. Như đã học ở Mục 8.3, cách phổ biến để phân phối an toàn khóa công khai là chứng nhận khóa công khai bằng CA.

## 8.5.2 PGP

Phil Zimmermann viết Pretty Good Privacy (PGP) vào năm 1991; PGP là ví dụ hay về sơ đồ mã hóa thư điện tử [PGP 2020]. Thiết kế PGP về bản chất giống thiết kế ở Hình 8.21. Tùy phiên bản, phần mềm PGP dùng MD5 hoặc SHA để tính bản tóm lược thông điệp; CAST, triple-DES hoặc IDEA cho mã hóa khóa đối xứng; và RSA cho mã hóa khóa công khai. Khi cài PGP, phần mềm tạo cặp khóa công khai cho người dùng. Khóa công khai có thể đăng trên trang Web của người dùng hoặc đặt trên máy chủ khóa công khai. Khóa riêng được bảo vệ bằng mật khẩu. Mật khẩu phải nhập mỗi lần người dùng truy cập khóa riêng. PGP cho người dùng tùy chọn ký số thông điệp, mã hóa thông điệp, hoặc vừa ký số vừa mã hóa. Hình 8.22 cho thấy một thông điệp đã ký PGP. Thông điệp này xuất hiện sau tiêu đề gói tin MIME (*Header*). Dữ liệu mã hóa trong thông điệp là *K_A^−*(*H*(*m*)), tức bản tóm lược thông điệp đã được ký số. Như đã nói ở trên, để Bob kiểm chứng tính toàn vẹn thông điệp, anh cần có khóa công khai của Alice.

![Hình 8.22](images/fig_8_22.png)

*Hình 8.22 ♦ Một thông điệp đã ký PGP*

Nhãn trên hình: -----BEGIN PGP SIGNED MESSAGE-----; Hash: SHA1; Bob: Can I see you tonight? Passionately yours, Alice; -----BEGIN PGP SIGNATURE-----; Version: PGP for Personal Privacy 5.0; Charset: noconv; yhHJRHhGJGhgg/12EpJ+lo8gE4vB3mqJhFEvZP9t6n7G6m5Gw2; -----END PGP SIGNATURE-----.