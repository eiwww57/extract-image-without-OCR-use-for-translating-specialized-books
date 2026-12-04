# 8.6 Bảo mật kết nối TCP: TLS

Hình 8.23 cho thấy một thông điệp PGP bí mật. Thông điệp này cũng xuất hiện sau tiêu đề MIME. Tất nhiên, thông điệp văn bản thuần không nằm trong thư điện tử bí mật. Khi người gửi (như Alice) muốn cả tính bí mật (*confidentiality*) lẫn tính toàn vẹn (*integrity*), PGP chứa thông điệp như ở Hình 8.23 bên trong thông điệp ở Hình 8.22. PGP cũng cung cấp cơ chế chứng nhận khóa công khai, nhưng cơ chế khá khác so với CA truyền thống hơn. Khóa công khai PGP được chứng nhận bởi mạng lưới tin cậy (*web of trust*). Bản thân Alice có thể chứng nhận bất kỳ cặp khóa/tên người dùng nào khi cô tin rằng cặp đó thực sự thuộc về nhau. Ngoài ra, PGP cho phép Alice nói rằng cô tin một người dùng khác sẽ bảo chứng tính xác thực của nhiều khóa hơn. Một số người dùng PGP ký chéo khóa của nhau bằng cách tổ chức tiệc ký khóa (*key-signing parties*). Người dùng tụ họp trực tiếp, trao đổi khóa công khai và chứng nhận khóa của nhau bằng cách ký bằng khóa riêng.

Ở mục trước, ta đã thấy kỹ thuật mật mã có thể cung cấp tính bí mật, tính toàn vẹn dữ liệu và xác thực đầu cuối (*end-point authentication*) cho một ứng dụng cụ thể, cụ thể là thư điện tử. Trong mục này, ta hạ xuống một tầng trong ngăn xếp giao thức và xem mật mã có thể nâng cấp TCP với các dịch vụ an ninh như thế nào, gồm tính bí mật, tính toàn vẹn dữ liệu và xác thực đầu cuối. Phiên bản TCP được nâng cấp này thường được gọi là TLS (Transport Layer Security) — giao thức đã được IETF chuẩn hóa [RFC 4346]. Một phiên bản sớm hơn và tương tự của giao thức này là SSL phiên bản 3. Giao thức SSL ban đầu do Netscape thiết kế, nhưng các ý tưởng cơ bản đằng sau việc bảo mật TCP đã có trước công việc của Netscape (ví dụ xem Woo [Woo 1994]). Kể từ khi ra đời, SSL và kế nhiệm TLS đã được triển khai rộng rãi. TLS được mọi trình duyệt và máy chủ Web phổ biến hỗ trợ, và được Gmail cùng về cơ bản mọi trang thương mại Internet (gồm Amazon, eBay và TaoBao) sử dụng. Hàng trăm tỷ đô la được giao dịch qua TLS mỗi năm. Thực tế, nếu bạn từng mua hàng trên Internet bằng thẻ thanh toán, giao tiếp giữa trình duyệt và máy chủ cho giao dịch đó gần như chắc chắn đi qua TLS. (Bạn nhận biết TLS đang được dùng khi URL bắt đầu bằng https: thay vì http.)

Hình 8.23 ♦ Một thông điệp PGP bí mật -----BEGIN PGP MESSAGE----- Version: PGP for Personal Privacy 5.0 u2R4d+/jKmn8Bc5+hgDsqAewsDfrGdszX68liKm5F6Gc4sDfcXyt RfdS10juHgbcfDssWe7/K=lKhnMikLo0+1/BvcX4t==Ujk9PbcD4 Thdf2awQfgHbnmKlok8iy6gThlp -----END PGP MESSAGE

![Hình 8.23](images/fig_8_23.png)

*Hình 8.23 ♦ Một thông điệp PGP bí mật*

Nhãn trên hình: -----BEGIN PGP MESSAGE-----; Version: PGP for Personal Privacy 5.0; (bản mã); -----END PGP MESSAGE-----.

Để hiểu nhu cầu về TLS, hãy đi qua một kịch bản thương mại Internet điển hình. Bob đang lướt Web và vào trang của Công ty Alice Incorporated, nơi bán nước hoa. Trang hiển thị biểu mẫu để Bob nhập loại nước hoa và số lượng muốn mua, địa chỉ và số thẻ thanh toán. Bob điền thông tin, bấm Gửi, và mong nhận nước hoa đã mua (qua bưu điện thường); anh cũng mong thấy khoản phí đơn hàng trên sao kê thẻ kỳ tới. Nghe có vẻ ổn, nhưng nếu không có biện pháp an ninh, Bob có thể gặp vài bất ngờ.

- Nếu không dùng tính bí mật (mã hóa), kẻ xâm nhập có thể chặn đơn hàng của Bob và lấy thông tin thẻ thanh toán. Kẻ xâm nhập sau đó có thể mua sắm bằng tiền của Bob.

- Nếu không dùng tính toàn vẹn dữ liệu, kẻ xâm nhập có thể sửa đơn hàng của Bob, khiến anh mua gấp mười lần số chai nước hoa mong muốn.

- Cuối cùng, nếu không xác thực máy chủ, một máy chủ có thể hiển thị logo nổi tiếng của Công ty Alice Incorporated trong khi thực tế trang do Trudy vận hành, người đang giả danh Công ty Alice Incorporated. Sau khi nhận đơn của Bob, Trudy có thể lấy tiền của Bob rồi biến mất. Hoặc Trudy có thể đánh cắp danh tính bằng cách thu thập tên, địa chỉ và số thẻ tín dụng của Bob.

TLS giải quyết các vấn đề này bằng cách nâng cấp TCP với tính bí mật, tính toàn vẹn dữ liệu, xác thực máy chủ và xác thực client. TLS thường dùng để bảo vệ giao dịch qua HTTP. Tuy nhiên, vì TLS bảo mật TCP, mọi ứng dụng chạy trên TCP đều có thể dùng TLS. TLS cung cấp giao diện lập trình ứng dụng (*Application Programmer Interface* — API) đơn giản với Socket, tương tự và tương ứng với API của TCP. Khi ứng dụng muốn dùng TLS, ứng dụng gắn các lớp/thư viện SSL. Như Hình 8.24 cho thấy, dù về kỹ thuật TLS nằm ở tầng ứng dụng, từ góc nhìn nhà phát triển nó là giao thức tầng vận chuyển cung cấp dịch vụ của TCP được tăng cường bởi dịch vụ an ninh.

Hình 8.24 ♦ Dù về kỹ thuật TLS nằm ở tầng ứng dụng, từ góc nhìn nhà phát triển nó là giao thức tầng vận chuyển TCP TLS lớp con

IP Ứng dụng Tầng ứng dụng

TCP được tăng cường TLS Socket TLS

Socket TCP TCP

IP Ứng dụng

API TCP Socket TCP

![Hình 8.24](images/fig_8_24.png)

*Hình 8.24 ♦ Dù về kỹ thuật TLS nằm ở tầng ứng dụng, từ góc nhìn nhà phát triển nó là giao thức tầng vận chuyển*

Nhãn trên hình: TCP; TLS lớp con; IP; Ứng dụng; Tầng ứng dụng; TCP được tăng cường TLS; Socket TLS; Socket TCP; API TCP.

## 8.6.1 Bức tranh tổng thể

Ta bắt đầu bằng cách mô tả phiên bản đơn giản hóa của TLS, phiên bản giúp ta nắm bức tranh tổng thể về vì sao và cách thức của TLS. Ta gọi phiên bản đơn giản hóa này là «almost-TLS». Sau khi mô tả almost-TLS, ở mục con tiếp theo ta sẽ mô tả TLS thực sự và điền các chi tiết. Almost-TLS (và TLS) có ba pha: bắt tay (*handshake*), dẫn xuất khóa và truyền dữ liệu. Giờ ta mô tả ba pha này cho phiên làm việc giữa client (Bob) và máy chủ (Alice), với Alice có cặp khóa riêng/công khai và chứng chỉ ràng buộc danh tính với khóa công khai của cô.

**Bắt tay** Trong pha bắt tay, Bob cần (a) thiết lập kết nối TCP với Alice, (b) xác minh Alice thực sự là Alice, và (c) gửi cho Alice một bí mật chủ (*master secret*), khóa sẽ được cả Alice và Bob dùng để sinh mọi khóa đối xứng họ cần cho phiên TLS. Ba bước này được cho ở Hình 8.25. Lưu ý sau khi kết nối TCP được thiết lập, Bob gửi Alice thông điệp chào (*hello*). Alice phản hồi bằng chứng chỉ chứa khóa công khai của cô. Như đã thảo luận ở Mục 8.3, vì chứng chỉ đã được CA chứng nhận, Bob chắc chắn khóa công khai trong chứng chỉ thuộc về Alice. Bob sau đó sinh Bí mật chủ (MS) (chỉ dùng cho phiên TLS này), mã hóa MS bằng khóa công khai của Alice để tạo

Hình 8.25 ♦ Bắt tay almost-TLS, bắt đầu bằng kết nối TCP TCP SYN TCP/SYNACK

Giải mã EMS bằng *K_A^−* để lấy MS EMS = *K_A^+*(MS) TCP ACK

TLS hello

chứng chỉ (b) (a)

(c) Tạo Bí mật chủ (MS)

Bí mật chủ đã mã hóa (EMS — *Encrypted Master Secret*), rồi gửi EMS tới Alice. Alice giải mã EMS bằng khóa riêng để lấy MS. Sau pha này, cả Bob lẫn Alice (và không ai khác) đều biết bí mật chủ cho phiên TLS này.

![Hình 8.25](images/fig_8_25.png)

*Hình 8.25 ♦ Bắt tay almost-TLS, bắt đầu bằng kết nối TCP*

Nhãn trên hình: TCP SYN; TCP/SYNACK; TCP ACK; TLS hello; chứng chỉ; (a); (b); (c) Tạo Bí mật chủ (MS); Giải mã EMS bằng *K_A^−* để lấy MS; EMS = *K_A^+*(MS).

**Dẫn xuất khóa** Về nguyên tắc, MS hiện được Bob và Alice chia sẻ có thể dùng làm khóa phiên (*session key*) đối xứng cho mọi mã hóa và kiểm tra tính toàn vẹn sau đó. Tuy nhiên, người ta thường cho an toàn hơn nếu Alice và Bob mỗi bên dùng khóa mật mã khác nhau, và cũng dùng khóa khác nhau cho mã hóa và kiểm tra tính toàn vẹn. Do đó, cả Alice và Bob dùng MS để sinh bốn khóa:

- *E_B* = khóa phiên mã hóa cho dữ liệu gửi từ Bob tới Alice

- *M_B* = khóa phiên HMAC cho dữ liệu gửi từ Bob tới Alice; HMAC [RFC 2104] là mã xác thực thông điệp băm (*hashed message authentication code* — MAC) đã chuẩn hóa mà ta đã gặp ở Mục 8.3.2

- *E_A* = khóa phiên mã hóa cho dữ liệu gửi từ Alice tới Bob

- *M_A* = khóa phiên HMAC cho dữ liệu gửi từ Alice tới Bob

Alice và Bob mỗi bên sinh bốn khóa từ MS. Việc này có thể làm bằng cách đơn giản cắt MS thành bốn khóa. (Nhưng trong TLS thực tế phức tạp hơn một chút, như ta sẽ thấy.) Ở cuối pha dẫn xuất khóa, cả Alice và Bob đều có đủ bốn khóa. Hai khóa mã hóa dùng để mã hóa dữ liệu; hai khóa HMAC dùng để xác minh tính toàn vẹn dữ liệu.

**Truyền dữ liệu** Giờ Alice và Bob chia sẻ cùng bốn khóa phiên (*E_B*, *M_B*, *E_A* và *M_A*), họ có thể bắt đầu gửi dữ liệu được bảo vệ cho nhau qua kết nối TCP. Vì TCP là giao thức luồng byte, cách tự nhiên là TLS mã hóa dữ liệu ứng dụng theo luồng rồi chuyển dữ liệu đã mã hóa theo luồng cho TCP. Nhưng nếu làm vậy, ta đặt HMAC cho kiểm tra tính toàn vẹn ở đâu? Ta chắc chắn không muốn đợi đến cuối phiên TCP mới xác minh tính toàn vẹn toàn bộ dữ liệu Bob gửi trong cả phiên! Để xử lý vấn đề này, TLS chia luồng dữ liệu thành các bản ghi (*records*), gắn HMAC vào mỗi bản ghi để kiểm tra tính toàn vẹn, rồi mã hóa bản ghi+HMAC. Để tạo HMAC, Bob đưa dữ liệu bản ghi cùng khóa *M_B* vào hàm băm, như đã thảo luận ở Mục 8.3. Để mã hóa gói bản ghi+HMAC, Bob dùng khóa phiên mã hóa *E_B*. Gói đã mã hóa này được chuyển cho TCP để vận chuyển qua Internet. Dù cách này đi khá xa, nó vẫn chưa hoàn toàn chắc chắn khi cung cấp tính toàn vẹn cho toàn bộ luồng thông điệp. Cụ thể, giả sử Trudy là kẻ ngồi giữa (*woman-in-the-middle*) và có khả năng chèn, xóa và thay thế các phân đoạn trong luồng phân đoạn TCP giữa Alice và Bob. Trudy, ví dụ, có thể bắt hai phân đoạn Bob gửi, đảo thứ tự hai phân đoạn, chỉnh số thứ tự TCP (không được mã hóa), rồi gửi hai phân đoạn đã đảo thứ tự tới Alice. Giả sử mỗi phân đoạn TCP đóng gói đúng một bản ghi, hãy xem Alice xử lý các phân đoạn này thế nào.

1. TCP chạy ở Alice sẽ nghĩ mọi thứ ổn và chuyển hai bản ghi cho lớp con TLS. 2. TLS ở Alice giải mã hai bản ghi. 3. TLS ở Alice dùng HMAC trong mỗi bản ghi để xác minh tính toàn vẹn của hai bản ghi. 4. TLS rồi chuyển luồng byte đã giải mã của hai bản ghi lên tầng ứng dụng; nhưng toàn bộ luồng byte Alice nhận sẽ không đúng thứ tự do việc đảo các bản ghi!

Bạn nên tự đi qua các kịch bản tương tự khi Trudy gỡ phân đoạn hoặc khi Trudy phát lại phân đoạn. Giải pháp cho vấn đề này, như bạn có lẽ đoán được, là dùng số thứ tự. TLS làm như sau. Bob duy trì bộ đếm số thứ tự, bắt đầu từ 0 và tăng cho mỗi bản ghi TLS anh gửi. Bob không thực sự đưa số thứ tự vào bản thân bản ghi, nhưng khi tính HMAC, anh đưa số thứ tự vào phép tính HMAC. Do đó, HMAC giờ là băm của dữ liệu cộng khóa HMAC *M_B* cộng số thứ tự hiện tại. Alice theo dõi số thứ tự của Bob, cho phép cô xác minh tính toàn vẹn bản ghi bằng cách đưa số thứ tự thích hợp vào phép tính HMAC. Cách dùng số thứ tự TLS này ngăn Trudy thực hiện tấn công kẻ ngồi giữa, chẳng hạn sắp xếp lại hoặc phát lại phân đoạn. (Vì sao?)

**Bản ghi TLS** Bản ghi TLS (cũng như bản ghi almost-TLS) được cho ở Hình 8.26. Bản ghi gồm trường loại, trường phiên bản, trường độ dài, trường dữ liệu và trường HMAC. Lưu ý ba trường đầu không được mã hóa. Trường loại cho biết bản ghi là thông điệp bắt tay hay thông điệp chứa dữ liệu ứng dụng. Trường loại cũng dùng để đóng kết nối TLS, như thảo luận bên dưới. TLS ở phía nhận dùng trường độ dài để tách các bản ghi TLS khỏi luồng byte TCP đến. Trường phiên bản tự giải thích.

Hình 8.26 ♦ Định dạng bản ghi cho TLS Loại | Phiên bản | Độ dài | Dữ liệu | HMAC

Mã hóa bằng *E_B*

![Hình 8.26](images/fig_8_26.png)

*Hình 8.26 ♦ Định dạng bản ghi cho TLS*

Nhãn trên hình: Loại; Phiên bản; Độ dài; Dữ liệu; HMAC; Mã hóa bằng *E_B*.

## 8.6.2 Bức tranh đầy đủ hơn

Mục trước đã trình bày giao thức almost-TLS; nó giúp ta hiểu cơ bản vì sao và cách thức của TLS. Giờ ta đã có hiểu biết cơ bản, ta có thể đi sâu hơn và xem các yếu tố cốt lõi của giao thức TLS thực sự. Song song với việc đọc mô tả giao thức TLS này, bạn nên hoàn thành bài lab Wireshark về TLS trên trang Web của sách giáo khoa.

**Bắt tay TLS** SSL không bắt buộc Alice và Bob dùng một thuật toán khóa đối xứng hoặc thuật toán khóa công khai cụ thể. Thay vào đó, TLS cho Alice và Bob thống nhất thuật toán mật mã ở đầu phiên TLS, trong pha bắt tay. Ngoài ra, trong pha bắt tay, Alice và Bob gửi cho nhau các nonce, dùng khi tạo các khóa phiên (*E_B*, *M_B*, *E_A* và *M_A*). Các bước của bắt tay TLS thực sự như sau:

1. Client gửi danh sách thuật toán mật mã mà nó hỗ trợ, cùng một nonce phía client. 2. Từ danh sách, máy chủ chọn thuật toán đối xứng (ví dụ AES) và thuật toán khóa công khai (ví dụ RSA với độ dài khóa cụ thể), cùng thuật toán HMAC (MD5 hoặc SHA-1) kèm các khóa HMAC. Máy chủ gửi lại cho client các lựa chọn của mình, cùng chứng chỉ và một nonce phía máy chủ. 3. Client xác minh chứng chỉ, trích khóa công khai của máy chủ, sinh Bí mật tiền chủ (PMS — *Pre-Master Secret*), mã hóa PMS bằng khóa công khai máy chủ, rồi gửi PMS đã mã hóa tới máy chủ. 4. Dùng cùng hàm dẫn xuất khóa (theo chuẩn TLS), client và máy chủ độc lập tính Bí mật chủ (MS) từ PMS và các nonce. MS sau đó được cắt để sinh hai khóa mã hóa và hai khóa HMAC. Hơn nữa, khi bộ mã đối xứng được chọn dùng CBC (như 3DES hoặc AES), hai vectơ khởi tạo (IV — *Initialization Vector*) — mỗi phía kết nối một IV — cũng lấy từ MS. Kể từ đây, mọi thông điệp giữa client và máy chủ đều được mã hóa và xác thực (bằng HMAC). 5. Client gửi HMAC của tất cả thông điệp bắt tay. 6. Máy chủ gửi HMAC của tất cả thông điệp bắt tay.

Hai bước cuối bảo vệ bắt tay khỏi bị sửa đổi. Để thấy điều này, lưu ý ở bước 1, client thường đưa danh sách thuật toán — có mạnh, có yếu. Danh sách thuật toán này gửi dạng văn bản thuần (*cleartext*), vì thuật toán mã hóa và khóa chưa được thống nhất. Trudy, với vai trò kẻ ngồi giữa, có thể xóa các thuật toán mạnh khỏi danh sách, buộc client chọn thuật toán yếu. Để

ngăn tấn công sửa đổi như vậy, ở bước 5, client gửi HMAC của phép nối mọi thông điệp bắt tay mà nó đã gửi và nhận. Máy chủ có thể so HMAC này với HMAC của các thông điệp bắt tay mà máy chủ đã nhận và gửi. Nếu không nhất quán, máy chủ có thể chấm dứt kết nối. Tương tự, máy chủ gửi HMAC của các thông điệp bắt tay nó đã thấy, cho phép client kiểm tra sự không nhất quán. Bạn có thể thắc mắc vì sao có nonce ở bước 1 và 2. Số thứ tự phân đoạn đã đủ ngăn tấn công phát lại phân đoạn chưa? Câu trả lời là có, nhưng chúng không đơn lẻ ngăn được «tấn công phát lại kết nối» (*connection replay attack*). Xét tấn công phát lại kết nối sau. Giả sử Trudy nghe lén mọi thông điệp giữa Alice và Bob. Ngày hôm sau, Trudy giả danh Bob và gửi cho Alice đúng chuỗi thông điệp mà Bob đã gửi Alice ngày trước. Nếu Alice không dùng nonce, cô sẽ phản hồi bằng đúng chuỗi thông điệp cô đã gửi ngày trước. Alice sẽ không nghi ngờ gì, vì mỗi thông điệp nhận được đều vượt qua kiểm tra tính toàn vẹn. Nếu Alice là máy chủ thương mại điện tử, cô sẽ nghĩ Bob đang đặt đơn lần thứ hai (đúng y hệt). Ngược lại, bằng cách đưa nonce vào giao thức, Alice sẽ gửi các nonce khác nhau cho mỗi phiên TCP, khiến khóa mã hóa khác nhau giữa hai ngày. Do đó, khi Alice nhận các bản ghi TLS phát lại từ Trudy, các bản ghi sẽ không vượt qua kiểm tra tính toàn vẹn và giao dịch thương mại điện tử giả mạo sẽ không thành công. Tóm lại, trong TLS, nonce dùng để chống «tấn công phát lại kết nối», còn số thứ tự dùng để chống phát lại từng gói trong phiên đang diễn ra.

**Đóng kết nối** Đến một lúc nào đó, Bob hoặc Alice sẽ muốn kết thúc phiên TLS. Một cách là để Bob kết thúc phiên TLS bằng cách đơn giản chấm dứt kết nối TCP bên dưới — tức Bob gửi phân đoạn TCP FIN tới Alice. Nhưng thiết kế ngây thơ như vậy mở đường cho tấn công cắt ngắn (*truncation attack*), khi Trudy một lần nữa chen giữa phiên TLS đang diễn ra và kết thúc phiên sớm bằng TCP FIN. Nếu Trudy làm vậy, Alice sẽ nghĩ cô đã nhận hết dữ liệu của Bob trong khi thực tế cô chỉ nhận một phần. Giải pháp là chỉ ra trong trường loại bản ghi có phục vụ để chấm dứt phiên TLS hay không. (Dù loại TLS gửi dạng thuần, nó được xác thực ở phía nhận bằng HMAC của bản ghi.) Bằng cách có trường như vậy, nếu Alice nhận TCP FIN trước khi nhận bản ghi TLS đóng phiên, cô sẽ biết có điều gì đó bất thường. Như vậy là xong phần giới thiệu TLS. Ta đã thấy TLS dùng nhiều nguyên tắc mật mã đã thảo luận ở Mục 8.2 và 8.3. Độc giả muốn đi sâu hơn nữa về TLS có thể đọc cuốn sách rất dễ đọc của Rescorla về SSL/TLS [Rescorla 2001].