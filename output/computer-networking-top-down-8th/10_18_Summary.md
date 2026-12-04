vào năm 2011. Truy cập không dây tốc độ cao này đã đặt sân khấu cho sự xuất hiện nhanh chóng của các máy tính cầm tay (iPhone, Android, iPad, v.v.), được hưởng quyền truy cập Internet liên tục và không bị ràng buộc dây cáp.

- **Mạng xã hội trực tuyến (online social networks)** — chẳng hạn Facebook, Instagram, Twitter và WeChat (cực kỳ phổ biến tại Trung Quốc) — đã tạo nên các mạng con người khổng lồ trên nền Internet. Nhiều mạng xã hội này được dùng rộng rãi không chỉ để nhắn tin mà còn để chia sẻ ảnh. Ngày nay nhiều người dùng Internet “sống” chủ yếu trong một hoặc nhiều mạng xã hội. Qua **API (Application Programming Interface)**, các mạng xã hội trực tuyến tạo nền tảng cho các ứng dụng mạng mới, gồm thanh toán di động và trò chơi phân tán.

- Như đã bàn ở Mục 1.3.3, các nhà cung cấp dịch vụ trực tuyến như Google và Microsoft đã triển khai mạng riêng quy mô lớn của riêng họ, không chỉ nối các trung tâm dữ liệu phân tán toàn cầu mà còn dùng để **vượt qua Internet (bypass)** tối đa có thể bằng cách **peer trực tiếp (peering)** với các ISP tầng thấp hơn. Nhờ vậy, Google cung cấp kết quả tìm kiếm và truy cập thư điện tử gần như tức thì, như thể trung tâm dữ liệu của họ chạy ngay trong máy tính của bạn.

- Nhiều công ty thương mại Internet hiện chạy ứng dụng của mình trên **đám mây (cloud)** — chẳng hạn Amazon EC2, Microsoft Azure hoặc Alibaba Cloud. Nhiều công ty và trường đại học cũng đã chuyển các ứng dụng Internet (ví dụ thư điện tử và lưu trữ Web) lên đám mây. Các công ty đám mây không chỉ cung cấp môi trường tính toán và lưu trữ có thể mở rộng mà còn cho phép ứng dụng truy cập ngầm vào mạng riêng hiệu năng cao của họ.

# 1.8 Tóm tắt

Trong chương này, ta đã đi qua một lượng kiến thức rất lớn! Ta đã xem xét phần cứng và phần mềm tạo nên Internet nói riêng và mạng máy tính nói chung. Ta bắt đầu từ rìa mạng, xét các hệ thống đầu cuối và ứng dụng, cùng dịch vụ vận chuyển được cung cấp cho các ứng dụng chạy trên hệ thống đầu cuối. Ta cũng xem các công nghệ tầng liên kết và phương tiện truyền dẫn vật lý thường gặp trong mạng truy cập. Sau đó ta đi sâu vào lõi mạng, nhận diện chuyển mạch gói tin và chuyển mạch kênh là hai cách tiếp cận cơ bản để chuyển dữ liệu qua một mạng viễn thông, và xem xét điểm mạnh yếu của mỗi cách. Ta cũng xem cấu trúc Internet toàn cầu, hiểu rằng Internet là một mạng của các mạng. Ta thấy cấu trúc phân cấp của Internet, gồm các ISP tầng cao và tầng thấp, đã cho phép nó mở rộng để gồm hàng nghìn mạng.

Ở phần thứ hai của chương giới thiệu này, ta xét vài chủ đề trung tâm của lĩnh vực mạng máy tính. Trước hết ta xem nguyên nhân độ trễ, thông lượng và mất gói tin trong mạng chuyển mạch gói tin. Ta xây dựng các mô hình định lượng đơn giản cho độ trễ truyền, độ trễ lan truyền và độ trễ hàng đợi cũng như cho thông lượng; ta sẽ dùng rộng rãi các mô hình độ trễ này trong bài tập về nhà suốt cuốn sách. Tiếp theo ta xem phân tầng giao thức và mô hình dịch vụ — các nguyên lý kiến trúc then chốt trong mạng mà ta cũng sẽ nhắc lại xuyên suốt cuốn sách. Ta cũng khảo sát một số cuộc tấn công an ninh phổ biến trên Internet ngày nay. Ta kết thúc phần giới thiệu mạng bằng lịch sử ngắn gọn về mạng máy tính. Chính chương đầu đã tạo thành một khóa học thu nhỏ về mạng máy tính. Vậy là ta thực sự đã đi một quãng đường rất dài trong chương đầu tiên! Nếu bạn hơi choáng ngợp, đừng lo. Trong các chương sau, ta sẽ quay lại tất cả những ý này và trình bày chi tiết hơn nhiều (đó là lời hứa, không phải đe dọa!). Ở thời điểm này, ta hy vọng bạn rời chương này với trực giác đang hình thành về các mảnh ghép tạo nên một mạng, với vốn từ vựng mạng đang dần vững (đừng ngại lật lại chương này), và với mong muốn ngày càng học thêm về mạng. Đó là nhiệm vụ phía trước cho phần còn lại của cuốn sách.

## Lộ trình cuốn sách

Trước khi bắt đầu bất kỳ chuyến đi nào, bạn nên liếc qua bản đồ lộ trình để làm quen với các tuyến đường chính và các nút giao phía trước. Với chuyến đi ta sắp bắt đầu, đích đến cuối cùng là hiểu sâu *cách thức*, *nội dung* và *lý do* của mạng máy tính. Lộ trình của ta là dãy các chương của cuốn sách:

1. Mạng máy tính và Internet
2. Tầng ứng dụng
3. Tầng vận chuyển
4. Tầng mạng: Mặt phẳng dữ liệu
5. Tầng mạng: Mặt phẳng điều khiển
6. Tầng liên kết và LAN
7. Mạng không dây và di động
8. An ninh trong mạng máy tính

Các Chương 2 đến 6 là năm chương lõi của cuốn sách. Bạn sẽ thấy các chương này được tổ chức quanh bốn tầng trên cùng trong mô hình năm tầng giao thức Internet. Hơn nữa, hành trình của ta bắt đầu từ đỉnh ngăn xếp giao thức Internet, tức tầng ứng dụng, và đi xuống dần. Lý do cho hành trình top-down này là: một khi đã hiểu ứng dụng, ta có thể hiểu các dịch vụ mạng cần để hỗ trợ những ứng dụng ấy. Ta có thể, lượt lại, xem xét các cách khác nhau mà các dịch vụ ấy có thể được triển khai bởi một kiến trúc mạng. Trình bày ứng dụng sớm vì vậy tạo động lực cho phần còn lại của sách. Nửa sau của cuốn sách — Chương 7 và 8 — đi sát hai chủ đề cực kỳ quan trọng (và tương đối độc lập) trong mạng máy tính hiện đại. Ở Chương 7, ta xét mạng không dây và di động, gồm LAN không dây (WiFi và Bluetooth), mạng di động (4G và 5G), và tính di động. Chương 8 về an ninh trong mạng máy tính trước hết xem nền tảng của mật mã và an ninh mạng, rồi ta xem lý thuyết cơ bản được áp dụng trong nhiều ngữ cảnh Internet rộng lớn như thế nào.

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 1

#### Mục 1.1

**R1.** Sự khác biệt giữa host và hệ thống đầu cuối là gì? Liệt kê vài kiểu hệ thống đầu cuối khác nhau. Máy chủ Web có phải là hệ thống đầu cuối không?

**R2.** Từ *protocol* thường được dùng để mô tả quan hệ ngoại giao. Wikipedia mô tả giao thức ngoại giao (diplomatic protocol) như thế nào?

**R3.** Vì sao tiêu chuẩn quan trọng đối với giao thức?

#### Mục 1.2

**R4.** Liệt kê bốn công nghệ truy cập. Phân loại mỗi cái là truy cập gia đình, truy cập doanh nghiệp, hay truy cập không dây vùng rộng.

**R5.** Tốc độ truyền HFC là dành riêng hay dùng chung giữa các người dùng? Va chạm (collision) có thể xảy ra trên kênh HFC xuôi (downstream) không? Vì sao hoặc vì sao không?

**R6.** Liệt kê các công nghệ truy cập dân cư có sẵn tại thành phố của bạn. Với mỗi kiểu truy cập, cho tốc độ xuôi, tốc độ ngược được quảng cáo và giá hàng tháng.

**R7.** Tốc độ truyền của LAN Ethernet là bao nhiêu?

**R8.** Ethernet có thể chạy trên những phương tiện vật lý nào?

**R9.** HFC, DSL và FTTH đều được dùng cho truy cập dân cư. Với mỗi công nghệ truy cập, cho khoảng tốc độ truyền và nhận xét liệu tốc độ truyền là dùng chung hay dành riêng.

**R10.** Mô tả các công nghệ truy cập Internet không dây phổ biến nhất hiện nay. So sánh và đối chiếu chúng.

#### Mục 1.3

**R11.** Giả sử có đúng một bộ chuyển mạch gói tin giữa host gửi và host nhận. Tốc độ truyền giữa host gửi và bộ chuyển mạch, và giữa bộ chuyển mạch và host nhận, lần lượt là \(R_1\) và \(R_2\). Giả sử bộ chuyển mạch dùng chuyển mạch gói tin lưu-và-chuyển-tiếp, tổng độ trễ đầu cuối–đầu cuối để gửi một gói tin độ dài \(L\) là bao nhiêu? (Bỏ qua hàng đợi, độ trễ lan truyền và độ trễ xử lý.)

**R12.** Mạng chuyển mạch kênh có lợi thế gì so với mạng chuyển mạch gói tin? TDM có lợi thế gì so với FDM trong mạng chuyển mạch kênh?

**R13.** Giả sử các người dùng dùng chung một liên kết 2 Mbps. Giả sử mỗi người dùng truyền liên tục ở 1 Mbps khi đang truyền, nhưng mỗi người chỉ truyền 20 phần trăm thời gian. (Xem thảo luận về dồn kênh thống kê ở Mục 1.3.)

a. Khi dùng chuyển mạch kênh, có thể hỗ trợ bao nhiêu người dùng?

b. Với phần còn lại của bài, giả sử dùng chuyển mạch gói tin. Vì sao sẽ về cơ bản không có độ trễ hàng đợi trước liên kết nếu có tối đa hai người dùng truyền cùng lúc? Vì sao sẽ có độ trễ hàng đợi nếu ba người dùng truyền cùng lúc?

c. Tìm xác suất một người dùng cho trước đang truyền.

d. Giả sử có ba người dùng. Tìm xác suất tại một thời điểm bất kỳ cả ba cùng truyền đồng thời. Tìm phần thời gian mà hàng đợi dài ra.

**R14.** Vì sao hai ISP cùng tầng trong phân cấp thường peer với nhau? IXP kiếm tiền bằng cách nào?

**R15.** Một số nhà cung cấp nội dung đã tạo mạng riêng. Mô tả mạng của Google. Điều gì thúc đẩy các nhà cung cấp nội dung tạo các mạng này?

#### Mục 1.4

**R16.** Xét việc gửi một gói tin từ host nguồn tới host đích trên một tuyến cố định. Liệt kê các thành phần độ trễ trong độ trễ đầu cuối–đầu cuối. Thành phần nào không đổi và thành phần nào biến thiên?

**R17.** Truy cập hoạt hình tương tác *Transmission Versus Propagation Delay* trên trang Web đồng hành. Trong các tốc độ truyền, độ trễ lan truyền và kích thước gói tin có sẵn, tìm một tổ hợp mà bên gửi truyền xong trước khi bit đầu tiên của gói tin tới bên nhận. Tìm tổ hợp khác mà bit đầu tiên tới bên nhận trước khi bên gửi truyền xong.

**R18.** Một gói tin dài 1.000 byte lan truyền qua liên kết dài 2.500 km, tốc độ lan truyền \(2{,}5 \times 10^{8}\) m/s và tốc độ truyền 2 Mbps mất bao lâu? Tổng quát hơn, gói tin dài \(L\) lan truyền qua liên kết dài \(d\), tốc độ lan truyền \(s\) và tốc độ truyền \(R\) bps mất bao lâu? Độ trễ này có phụ thuộc độ dài gói tin không? Có phụ thuộc tốc độ truyền không?

**R19.** Giả sử Host A muốn gửi một tệp lớn tới Host B. Đường từ A tới B có ba liên kết với tốc độ \(R_1 = 500\) kbps, \(R_2 = 2\) Mbps và \(R_3 = 1\) Mbps.

a. Giả sử không có lưu lượng khác trong mạng, thông lượng cho truyền tệp là bao nhiêu?

b. Giả sử tệp 4 triệu byte. Chia kích thước tệp cho thông lượng, ước lượng thô thời gian truyền tệp tới B.

c. Lặp lại (a) và (b), nhưng với \(R_2\) giảm xuống 100 kbps.

**R20.** Giả sử hệ thống đầu cuối A muốn gửi một tệp lớn tới hệ thống đầu cuối B. Ở mức rất cao, mô tả cách A tạo gói tin từ tệp. Khi một trong các gói tin đó tới Router, Router dùng thông tin nào trong gói tin để xác định liên kết chuyển tiếp? Vì sao chuyển mạch gói tin trên Internet có thể ví như lái từ thành phố này sang thành phố khác và hỏi đường dọc đường?

**R21.** Truy cập hoạt hình tương tác *Queuing and Loss* trên trang Web đồng hành. Tốc độ phát tối đa và tốc độ truyền tối thiểu là bao nhiêu? Với các tốc độ đó, cường độ lưu lượng là bao nhiêu? Chạy hoạt hình với các tốc độ này và xác định mất bao lâu để xảy ra mất gói tin. Lặp lại thí nghiệm lần hai và xác định lại thời gian mất gói tin. Hai giá trị có khác nhau không? Vì sao hoặc vì sao không?

#### Mục 1.5

**R22.** Liệt kê năm tác vụ một tầng có thể thực hiện. Có thể một (hoặc nhiều) tác vụ này do hai (hoặc nhiều) tầng cùng thực hiện không?

**R23.** Năm tầng trong ngăn xếp giao thức Internet là gì? Trách nhiệm chính của mỗi tầng là gì?

**R24.** Thông điệp tầng ứng dụng là gì? Phân đoạn tầng vận chuyển? Datagram tầng mạng? Khung tầng liên kết?

**R25.** Router xử lý các tầng nào trong ngăn xếp giao thức Internet? Bộ chuyển mạch tầng liên kết xử lý các tầng nào? Host xử lý các tầng nào?

#### Mục 1.6

**R26.** Phần mềm độc hại tự sao chép (self-replicating malware) là gì?

**R27.** Mô tả cách một botnet có thể được tạo và dùng cho tấn công DDoS.

**R28.** Giả sử Alice và Bob gửi gói tin cho nhau qua một mạng máy tính. Giả sử Trudy đặt mình trong mạng sao cho có thể chặn mọi gói tin Alice gửi và gửi bất cứ gì cô muốn tới Bob; cô cũng có thể chặn mọi gói tin Bob gửi và gửi bất cứ gì cô muốn tới Alice. Liệt kê một số hành vi độc hại Trudy có thể làm từ vị trí này.

### Bài tập

**P1.** Thiết kế và mô tả một giao thức tầng ứng dụng dùng giữa máy rút tiền tự động (ATM) và máy tính trung tâm của ngân hàng. Giao thức của bạn phải cho phép xác minh thẻ và mật khẩu người dùng, truy vấn số dư tài khoản (duy trì tại máy trung tâm), và rút tiền (chi tiền cho người dùng). Các thực thể giao thức phải xử lý trường hợp quá phổ biến là không đủ tiền trong tài khoản để rút. Chỉ rõ giao thức bằng cách liệt kê các thông điệp trao đổi và hành động của ATM hoặc máy trung tâm khi gửi và nhận thông điệp. Phác thảo hoạt động giao thức cho trường hợp rút tiền đơn giản không lỗi, dùng sơ đồ tương tự Hình 1.2. Nêu rõ các giả định của giao thức về dịch vụ vận chuyển đầu cuối–đầu cuối bên dưới.

**P2.** Công thức (1.1) cho độ trễ đầu cuối–đầu cuối khi gửi một gói tin độ dài \(L\) qua \(N\) liên kết tốc độ \(R\). Tổng quát hóa công thức này khi gửi \(P\) gói tin như vậy liên tiếp qua \(N\) liên kết.

**P3.** Xét một ứng dụng truyền dữ liệu ở tốc độ đều (ví dụ bên gửi tạo một đơn vị dữ liệu \(N\) bit mỗi \(k\) đơn vị thời gian, với \(k\) nhỏ và cố định). Khi ứng dụng như vậy khởi động, nó sẽ chạy trong thời gian tương đối dài. Trả lời các câu sau, biện minh ngắn gọn:

a. Mạng chuyển mạch gói tin hay chuyển mạch kênh phù hợp hơn cho ứng dụng này? Vì sao?

b. Giả sử dùng mạng chuyển mạch gói tin và lưu lượng duy nhất trong mạng đến từ các ứng dụng như mô tả trên. Hơn nữa, giả sử tổng tốc độ dữ liệu ứng dụng nhỏ hơn dung lượng của mỗi liên kết. Có cần kiểm soát tắc nghẽn không? Vì sao?

**P4.** Xét mạng chuyển mạch kênh trong Hình 1.13. Nhắc lại mỗi liên kết có bốn kênh. Gọi bốn bộ chuyển mạch là A, B, C, D theo chiều kim đồng hồ.

a. Số kết nối đồng thời tối đa có thể diễn ra cùng lúc trong mạng này là bao nhiêu?

b. Giả sử mọi kết nối đều giữa A và C. Số kết nối đồng thời tối đa là bao nhiêu?

c. Giả sử ta muốn bốn kết nối giữa A và C, và thêm bốn kết nối giữa B và D. Ta có thể định tuyến các cuộc gọi qua bốn liên kết để chứa cả tám kết nối không?

**P5.** Xem lại phép so sánh đoàn xe trong Mục 1.4. Giả sử tốc độ lan truyền 100 km/giờ.

a. Giả sử đoàn đi 175 km, bắt đầu trước một trạm thu phí, đi qua trạm thu phí thứ hai, và kết thúc ngay sau trạm thu phí thứ ba. Độ trễ đầu cuối–đầu cuối là bao nhiêu?

b. Lặp lại (a), giả sử đoàn có tám xe thay vì mười xe.

**P6.** Bài sơ cấp này bắt đầu khám phá độ trễ lan truyền và độ trễ truyền — hai khái niệm trung tâm trong mạng dữ liệu. Xét hai host A và B nối bởi một liên kết tốc độ \(R\) bps. Hai host cách nhau \(m\) mét, tốc độ lan truyền dọc liên kết là \(s\) mét/giây. Host A gửi một gói tin kích thước \(L\) bit tới Host B.

a. Biểu diễn độ trễ lan truyền \(d_{\text{prop}}\) theo \(m\) và \(s\).

b. Xác định thời gian truyền gói tin \(d_{\text{trans}}\) theo \(L\) và \(R\).

c. Bỏ qua độ trễ xử lý và hàng đợi, lập biểu thức độ trễ đầu cuối–đầu cuối.

d. Giả sử Host A bắt đầu truyền gói tin lúc \(t = 0\). Lúc \(t = d_{\text{trans}}\), bit cuối của gói tin ở đâu?

e. Giả sử \(d_{\text{prop}} > d_{\text{trans}}\). Lúc \(t = d_{\text{trans}}\), bit đầu của gói tin ở đâu?

f. Giả sử \(d_{\text{prop}} < d_{\text{trans}}\). Lúc \(t = d_{\text{trans}}\), bit đầu của gói tin ở đâu?

g. Giả sử \(s = 2{,}5 \times 10^{8}\), \(L = 1500\) byte và \(R = 10\) Mbps. Tìm khoảng cách \(m\) sao cho \(d_{\text{prop}} = d_{\text{trans}}\).

**P7.** Trong bài này, ta xét gửi thoại thời gian thực từ Host A tới Host B qua mạng chuyển mạch gói tin (VoIP). Host A chuyển thoại analog thành luồng bit số 64 kbps tức thời. Host A gom bit thành các gói 56 byte. Có một liên kết giữa A và B; tốc độ truyền 10 Mbps và độ trễ lan truyền 10 msec. Ngay khi A gom đủ một gói, A gửi tới B. Ngay khi B nhận hết gói, B chuyển bit của gói thành tín hiệu analog. Từ lúc một bit được tạo (từ tín hiệu analog gốc tại A) đến lúc bit được giải mã (trong tín hiệu analog tại B) mất bao lâu?

**P8.** Giả sử các người dùng dùng chung liên kết 10 Mbps. Mỗi người cần 200 kbps khi truyền, nhưng chỉ truyền 10 phần trăm thời gian. (Xem thảo luận chuyển mạch gói tin so với chuyển mạch kênh ở Mục 1.3.)

a. Khi dùng chuyển mạch kênh, hỗ trợ được bao nhiêu người dùng?

b. Với phần còn lại, giả sử dùng chuyển mạch gói tin. Tìm xác suất một người dùng cho trước đang truyền.

c. Giả sử có 120 người dùng. Tìm xác suất tại một thời điểm bất kỳ đúng \(n\) người đang truyền đồng thời. (Gợi ý: dùng phân phối nhị thức.)

d. Tìm xác suất có 51 người dùng trở lên truyền đồng thời.

*VideoNote: Khám phá độ trễ lan truyền và độ trễ truyền*

**P9.** Xem thảo luận ở Mục 1.3 về chuyển mạch gói tin so với chuyển mạch kênh, trong đó có ví dụ với liên kết 1 Mbps. Người dùng tạo dữ liệu ở 100 kbps khi bận, nhưng chỉ bận tạo dữ liệu với xác suất \(p = 0{,}1\). Giả sử liên kết 1 Mbps được thay bằng liên kết 1 Gbps.

a. \(N\), số người dùng tối đa có thể được hỗ trợ đồng thời dưới chuyển mạch kênh, là bao nhiêu?

b. Xét chuyển mạch gói tin với quần thể \(M\) người dùng. Cho công thức (theo \(p\), \(M\), \(N\)) cho xác suất có hơn \(N\) người đang gửi dữ liệu.

**P10.** Xét một gói tin độ dài \(L\) bắt đầu tại hệ thống đầu cuối A và đi qua ba liên kết tới đích. Ba liên kết nối bởi hai bộ chuyển mạch gói tin. Gọi \(d_i\), \(s_i\) và \(R_i\) là độ dài, tốc độ lan truyền và tốc độ truyền của liên kết \(i\), với \(i = 1, 2, 3\). Bộ chuyển mạch gói tin trì hoãn mỗi gói tin \(d_{\text{proc}}\). Giả sử không có độ trễ hàng đợi, biểu thức tổng độ trễ đầu cuối–đầu cuối theo \(d_i\), \(s_i\), \(R_i\) (\(i = 1, 2, 3\)) và \(L\) là gì? Giả sử gói tin 1.500 byte, tốc độ lan truyền trên cả ba liên kết là \(2{,}5 \times 10^{8}\) m/s, tốc độ truyền cả ba liên kết là 2,5 Mbps, độ trễ xử lý bộ chuyển mạch 3 msec, liên kết thứ nhất dài 5.000 km, liên kết thứ hai 4.000 km và liên kết cuối 1.000 km. Với các giá trị này, độ trễ đầu cuối–đầu cuối là bao nhiêu?

**P11.** Trong bài trên, giả sử \(R_1 = R_2 = R_3 = R\) và \(d_{\text{proc}} = 0\). Hơn nữa, bộ chuyển mạch gói tin không lưu-và-chuyển-tiếp mà truyền ngay mỗi bit nhận được trước khi chờ cả gói tin tới. Độ trễ đầu cuối–đầu cuối là bao nhiêu?

**P12.** Một bộ chuyển mạch gói tin nhận gói tin và xác định liên kết ra chuyển tiếp. Khi gói tin tới, một gói tin khác đang truyền dở một nửa trên liên kết ra này và bốn gói tin khác đang chờ truyền. Gói tin được truyền theo thứ tự đến. Giả sử mọi gói tin 1.500 byte và tốc độ liên kết 2,5 Mbps. Độ trễ hàng đợi của gói tin là bao nhiêu? Tổng quát hơn, độ trễ hàng đợi khi mọi gói tin dài \(L\), tốc độ truyền \(R\), đã truyền \(x\) bit của gói tin đang truyền, và có \(n\) gói tin trong hàng đợi?

**P13.** (a) Giả sử \(N\) gói tin đến đồng thời tới một liên kết mà hiện không có gói tin nào đang truyền hay xếp hàng. Mỗi gói dài \(L\), liên kết có tốc độ truyền \(R\). Độ trễ hàng đợi trung bình cho \(N\) gói tin là bao nhiêu?

(b) Giả sử \(N\) gói tin như vậy đến liên kết cứ mỗi \(LN/R\) giây. Độ trễ hàng đợi trung bình của một gói tin là bao nhiêu?

**P14.** Xét độ trễ hàng đợi trong bộ đệm Router. Gọi \(I\) là cường độ lưu lượng; tức \(I = La/R\). Giả sử độ trễ hàng đợi có dạng \(\dfrac{IL/R}{1 - I}\) với \(I < 1\).

a. Đưa công thức độ trễ tổng, tức độ trễ hàng đợi cộng độ trễ truyền.

b. Vẽ độ trễ tổng theo \(L/R\).

**P15.** Gọi \(a\) là tốc độ gói tin đến liên kết (gói/giây), \(\mu\) là tốc độ truyền gói tin của liên kết (gói/giây). Dựa trên công thức độ trễ tổng (độ trễ hàng đợi cộng độ trễ truyền) ở bài trước, suy ra công thức độ trễ tổng theo \(a\) và \(\mu\).

**P16.** Xét bộ đệm Router đứng trước một liên kết ra. Trong bài này, bạn dùng công thức Little, công thức nổi tiếng trong lý thuyết hàng đợi. Gọi \(N\) là số gói tin trung bình trong bộ đệm cộng gói tin đang truyền. Gọi \(a\) là tốc độ gói tin đến liên kết. Gọi \(d\) là độ trễ tổng trung bình (độ trễ hàng đợi cộng độ trễ truyền) của một gói tin. Công thức Little là \(N = a \cdot d\). Giả số trung bình bộ đệm chứa 100 gói tin và độ trễ hàng đợi trung bình 20 msec. Tốc độ truyền liên kết 100 gói/giây. Dùng công thức Little, tốc độ đến gói tin trung bình là bao nhiêu, giả sử không mất gói tin?

**P17.** a. Tổng quát hóa Công thức (1.2) ở Mục 1.4.3 cho tốc độ xử lý, tốc độ truyền và độ trễ lan truyền không đồng nhất.

b. Lặp lại (a), nhưng giả sử thêm độ trễ hàng đợi trung bình \(d_{\text{queue}}\) tại mỗi nút.

**P18.** Thực hiện Traceroute giữa nguồn và đích trên cùng một lục địa vào ba giờ khác nhau trong ngày.

a. Tìm trung bình và độ lệch chuẩn của độ trễ khứ hồi tại mỗi giờ.

b. Tìm số Router trên đường đi tại mỗi giờ. Đường đi có thay đổi trong các giờ không?

c. Cố gắng xác định số mạng ISP mà gói Traceroute đi qua từ nguồn tới đích. Các Router có tên và/hoặc địa chỉ IP tương tự nên được coi cùng một ISP. Trong thí nghiệm, các độ trễ lớn nhất có xảy ra tại giao diện peering giữa các ISP kề nhau không?

d. Lặp lại các bước trên cho nguồn và đích khác lục địa. So sánh kết quả nội lục địa và liên lục địa.

*VideoNote: Dùng Traceroute để khám phá đường đi mạng và đo độ trễ mạng*

**P19.** Định luật Metcalfe phát biểu giá trị của mạng máy tính tỉ lệ với bình phương số người dùng được nối. Gọi \(n\) là số người dùng trong mạng. Giả sử mỗi người gửi một thông điệp cho mỗi người còn lại, có bao nhiêu thông điệp được gửi? Câu trả lời có ủng hộ định luật Metcalfe không?

**P20.** Xét ví dụ thông lượng tương ứng Hình 1.20(b). Giả sử có \(M\) cặp client–server thay vì 10. Ký hiệu \(R_s\), \(R_c\) và \(R\) cho tốc độ liên kết server, client và liên kết mạng. Giả sử mọi liên kết khác có dung lượng dư và không có lưu lượng khác ngoài \(M\) cặp client–server. Suy ra biểu thức tổng quát cho thông lượng theo \(R_s\), \(R_c\), \(R\) và \(M\).

**P21.** Xét Hình 1.19(b). Giả sử có \(M\) đường đi giữa server và client. Không hai đường nào dùng chung liên kết. Đường \(k\) (\(k = 1, \ldots, M\)) gồm \(N\) liên kết với tốc độ truyền \(R_{k,1}, R_{k,2}, \ldots, R_{k,N}\). Nếu server chỉ dùng một đường gửi dữ liệu tới client, thông lượng tối đa server đạt được là bao nhiêu? Nếu server dùng cả \(M\) đường, thông lượng tối đa là bao nhiêu?

**P22.** Xét Hình 1.19(b). Giả sử mỗi liên kết giữa server và client có xác suất mất gói tin \(p\), và các xác suất mất độc lập. Xác suất một gói tin (do server gửi) được nhận thành công là bao nhiêu? Nếu gói tin mất trên đường từ server tới client, server truyền lại gói tin. Trung bình server truyền lại bao nhiêu lần để client nhận thành công?

**P23.** Xét Hình 1.19(a). Giả sử ta biết liên kết nút cổ chai trên đường từ server tới client là liên kết đầu tiên với tốc độ \(R_s\) bit/giây. Giả sử ta gửi một cặp gói tin liên tiếp từ server tới client và không có lưu lượng khác trên đường này. Mỗi gói dài \(L\) bit, cả hai liên kết có cùng độ trễ lan truyền \(d_{\text{prop}}\).

a. Khoảng thời gian giữa các lần đến gói tin tại đích là bao nhiêu? Tức, từ lúc bit cuối của gói tin thứ nhất tới đến lúc bit cuối của gói tin thứ hai mất bao lâu?

b. Giả sử liên kết thứ hai là nút cổ chai (tức \(R_c < R_s\)). Gói tin thứ hai có thể xếp hàng tại hàng đợi đầu vào liên kết thứ hai không? Giải thích. Giả sử server gửi gói tin thứ hai sau gói tin thứ nhất \(T\) giây. \(T\) phải lớn ít nhất bao nhiêu để không có xếp hàng trước liên kết thứ hai? Giải thích.

**P24.** Giả sử bạn cần gấp chuyển 50 terabyte dữ liệu từ Boston tới Los Angeles. Bạn có liên kết dành riêng 100 Mbps. Bạn muốn truyền qua liên kết này hay dùng FedEx giao qua đêm? Giải thích.

**P25.** Giả sử hai host A và B cách nhau 20.000 kilômét, nối bởi liên kết trực tiếp \(R = 5\) Mbps. Tốc độ lan truyền dọc liên kết \(2{,}5 \times 10^{8}\) mét/giây.

a. Tính tích băng thông–độ trễ \(R \cdot d_{\text{prop}}\).

b. Xét gửi tệp 800.000 bit từ A tới B, gửi liên tục như một thông điệp lớn. Số bit tối đa trên liên kết tại một thời điểm là bao nhiêu?

c. Diễn giải tích băng thông–độ trễ.

d. Chiều rộng (mét) của một bit trên liên kết là bao nhiêu? Có dài hơn sân bóng đá không?

e. Suy ra biểu thức tổng quát chiều rộng một bit theo tốc độ lan truyền \(s\), tốc độ truyền \(R\) và chiều dài liên kết \(m\).

**P26.** Tham chiếu bài P24, giả sử ta có thể chỉnh \(R\). Với giá trị \(R\) nào chiều rộng một bit bằng chiều dài liên kết?

**P27.** Xét bài P24 nhưng với liên kết \(R = 500\) Mbps.

a. Tính tích băng thông–độ trễ \(R \cdot d_{\text{prop}}\).

b. Gửi tệp 800.000 bit từ A tới B liên tục như một thông điệp lớn. Số bit tối đa trên liên kết tại một thời điểm là bao nhiêu?

c. Chiều rộng (mét) của một bit trên liên kết là bao nhiêu?

**P28.** Tham chiếu lại bài P24.

a. Gửi tệp mất bao lâu, giả sử gửi liên tục?

b. Giả sử tệp chia thành 20 gói tin, mỗi gói 40.000 bit. Mỗi gói được bên nhận xác nhận và thời gian truyền gói xác nhận không đáng kể. Cuối cùng, bên gửi không gửi gói mới cho tới khi gói trước được xác nhận. Gửi tệp mất bao lâu?

c. So sánh kết quả (a) và (b).

**P29.** Giả sử có liên kết vi sóng 10 Mbps giữa vệ tinh địa tĩnh và trạm mặt đất. Mỗi phút vệ tinh chụp ảnh số và gửi tới trạm. Giả sử tốc độ lan truyền \(2{,}4 \times 10^{8}\) mét/giây.

a. Độ trễ lan truyền của liên kết là bao nhiêu?

b. Tích băng thông–độ trễ \(R \cdot d_{\text{prop}}\) là bao nhiêu?

c. Gọi \(x\) là kích thước ảnh. Giá trị tối thiểu của \(x\) để liên kết vi sóng truyền liên tục là bao nhiêu?

**P30.** Xét phép so sánh du lịch hàng không trong thảo luận phân tầng ở Mục 1.5 và việc thêm tiêu đề vào đơn vị dữ liệu giao thức khi chúng đi xuống ngăn xếp giao thức. Có khái niệm tương đương về thông tin tiêu đề gắn vào hành khách và hành lý khi họ đi xuống ngăn xếp giao thức hàng không không?

**P31.** Trong mạng chuyển mạch gói tin hiện đại, gồm Internet, host nguồn phân đoạn các thông điệp dài tầng ứng dụng (ví dụ ảnh hoặc tệp nhạc) thành các gói tin nhỏ hơn và đưa vào mạng. Bên nhận ghép lại các gói tin thành thông điệp gốc. Ta gọi quá trình này là **phân đoạn thông điệp (message segmentation)**. Hình 1.27 minh họa vận chuyển đầu cuối–đầu cuối một thông điệp có và không có phân đoạn thông điệp. Xét thông điệp dài \(10^{6}\) bit cần gửi từ nguồn tới đích trong Hình 1.27. Mỗi liên kết trong hình là 5 Mbps. Bỏ qua độ trễ lan truyền, hàng đợi và xử lý.

a. Xét gửi thông điệp từ nguồn tới đích không phân đoạn thông điệp. Mất bao lâu để chuyển thông điệp từ host nguồn tới bộ chuyển mạch gói tin đầu tiên? Nhớ rằng mỗi bộ chuyển mạch dùng lưu-và-chuyển-tiếp, tổng thời gian chuyển thông điệp từ nguồn tới đích là bao nhiêu?

b. Giả sử thông điệp phân đoạn thành 100 gói tin, mỗi gói 10.000 bit. Mất bao lâu để chuyển gói tin đầu tiên từ nguồn tới bộ chuyển mạch đầu tiên? Khi gói tin đầu được gửi từ bộ chuyển mạch đầu tới bộ chuyển mạch thứ hai, gói tin thứ hai đang được gửi từ nguồn tới bộ chuyển mạch đầu. Lúc nào gói tin thứ hai được nhận hết tại bộ chuyển mạch đầu?

c. Mất bao lâu để chuyển tệp từ nguồn tới đích khi dùng phân đoạn thông điệp? So sánh với (a) và nhận xét.

![Hình 1.27](images/fig_1_27.png)

*Hình 1.27 ♦ Vận chuyển thông điệp đầu cuối–đầu cuối: (a) không phân đoạn thông điệp; (b) có phân đoạn thông điệp*

Nhãn trên hình: (a) Nguồn — Bộ chuyển mạch gói tin — Bộ chuyển mạch gói tin — Đích; Thông điệp. (b) Nguồn — Bộ chuyển mạch gói tin — Bộ chuyển mạch gói tin — Đích; Gói tin.

d. Ngoài giảm độ trễ, vì sao nên dùng phân đoạn thông điệp?

e. Thảo luận nhược điểm của phân đoạn thông điệp.

**P32.** Thử nghiệm hoạt hình tương tác *Message Segmentation* trên trang Web sách. Các độ trễ trong hoạt hình có khớp bài trước không? Độ trễ lan truyền liên kết ảnh hưởng độ trễ đầu cuối–đầu cuối tổng thể đối với chuyển mạch gói tin (có phân đoạn thông điệp) và chuyển mạch thông điệp như thế nào?

**P33.** Xét gửi tệp lớn \(F\) bit từ Host A tới Host B. Có ba liên kết (và hai bộ chuyển mạch) giữa A và B, các liên kết không tắc nghẽn (không có độ trễ hàng đợi). Host A phân đoạn tệp thành các đoạn \(S\) bit, thêm 80 bit tiêu đề vào mỗi đoạn, tạo gói tin \(L = 80 + S\) bit. Mỗi liên kết có tốc độ truyền \(R\) bps. Tìm \(S\) sao cho độ trễ chuyển tệp từ A tới B là nhỏ nhất. Bỏ qua độ trễ lan truyền.

**P34.** Skype cung cấp dịch vụ gọi điện từ PC tới điện thoại thường. Cuộc gọi phải đi qua cả Internet và mạng điện thoại. Thảo luận cách thực hiện.

## Bài lab Wireshark

> “Nói cho tôi nghe thì tôi quên. Cho tôi thấy thì tôi nhớ. Để tôi tham gia thì tôi hiểu.” — Tục ngữ Trung Hoa

Hiểu biết về giao thức mạng thường được làm sâu sắc nhiều khi ta thấy chúng hoạt động và thử nghiệm — quan sát chuỗi thông điệp trao đổi giữa hai thực thể giao thức, đi sâu chi tiết vận hành giao thức, buộc giao thức thực hiện hành động nhất định, và quan sát hành động cùng hệ quả. Điều này có thể làm trong mô phỏng hoặc trong môi trường mạng thật như Internet. Các hoạt hình tương tác trên trang Web giáo trình theo cách thứ nhất. Trong các bài lab Wireshark, ta sẽ theo cách thứ hai. Bạn sẽ chạy ứng dụng mạng trong nhiều kịch bản trên máy bàn, tại nhà hoặc trong phòng lab. Bạn sẽ quan sát các giao thức mạng trên máy tính của mình, tương tác và trao đổi thông điệp với các thực thể giao thức chạy ở nơi khác trên Internet. Vì vậy, bạn và máy tính của bạn là phần không tách rời của các lab sống động này. Bạn sẽ quan sát — và học — bằng cách làm.

Công cụ cơ bản để quan sát thông điệp trao đổi giữa các thực thể giao thức đang chạy gọi là **bộ đánh hơi gói tin (packet sniffer)**. Như tên gọi, bộ đánh hơi gói tin thụ động sao chép (đánh hơi) các thông điệp gửi đi và nhận về máy tính của bạn; nó cũng hiển thị nội dung các trường giao thức của các thông điệp đã bắt. Ảnh chụp màn hình bộ đánh hơi gói tin Wireshark được cho ở Hình 1.28. Wireshark là bộ đánh hơi gói tin miễn phí chạy trên Windows, Linux/Unix và Mac. Suốt giáo trình, bạn sẽ gặp các bài lab Wireshark để khám phá nhiều giao thức đã học trong chương. Trong bài lab Wireshark đầu tiên này, bạn sẽ tải và cài Wireshark, truy cập một trang Web, và bắt cùng xem xét các thông điệp giao thức trao đổi giữa trình duyệt Web và máy chủ Web. Chi tiết đầy đủ về bài lab Wireshark đầu tiên (gồm hướng dẫn tải và cài Wireshark) có tại trang www.pearson.com/cs-resources.

![Hình 1.28](images/fig_1_28.png)

*Hình 1.28 ♦ Ảnh chụp màn hình Wireshark (ảnh chụp Wireshark được tái in với sự cho phép của Wireshark Foundation.)*

Nhãn trên hình: Menu lệnh; Danh sách các gói tin đã bắt; Chi tiết tiêu đề gói tin được chọn; Nội dung gói tin ở dạng thập lục phân và ASCII.

## Phỏng vấn Leonard Kleinrock

Leonard Kleinrock là giáo sư khoa học máy tính tại Đại học California, Los Angeles. Năm 1969, máy tính của ông tại UCLA trở thành nút đầu tiên của Internet. Việc ông xây dựng lý thuyết toán học các nguyên lý chuyển mạch gói tin năm 1961 đã trở thành công nghệ đằng sau Internet. Ông nhận B.E.E. từ City College of New York (CCNY) và bằng thạc sĩ, tiến sĩ kỹ thuật điện từ MIT. *(Ảnh: Courtesy of Leonard Kleinrock)*

**Bạn quyết định chuyên sâu về công nghệ mạng/Internet vì điều gì?**

Khi là nghiên cứu sinh tiến sĩ tại MIT năm 1959, tôi nhìn xung quanh và thấy hầu hết bạn cùng lớp nghiên cứu lý thuyết thông tin và lý thuyết mã hóa do nhà nghiên cứu lớn Claude Shannon đặt nền. Tôi đánh giá rằng ông đã giải hầu hết các vấn đề quan trọng. Các vấn đề còn lại khó và với tôi có vẻ ít hệ quả hơn. Vì vậy tôi quyết định bước vào một lĩnh vực mới mà chưa ai nghĩ tới. May mắn thay, tại MIT tôi được bao quanh bởi nhiều máy tính, và rõ ràng với tôi rằng sớm hay muộn các máy này sẽ cần giao tiếp với nhau. Lúc ấy chưa có cách hiệu quả để làm việc đó, và giải pháp cho vấn đề quan trọng này sẽ có tác động lớn. Tôi có hướng tiếp cận cho bài toán này nên, cho luận án tiến sĩ, tôi quyết định xây dựng lý thuyết toán học để mô hình hóa, đánh giá, thiết kế và tối ưu các mạng dữ liệu hiệu quả và đáng tin cậy.

**Công việc đầu tiên của bạn trong ngành máy tính là gì? Công việc đó gồm những gì?**

Tôi học buổi tối tại CCNY từ 1951 đến 1957 để lấy bằng kỹ sư điện. Ban ngày, tôi làm trước hết là kỹ thuật viên rồi là kỹ sư điện tại một công ty điện tử công nghiệp nhỏ tên Photobell. Tại đó, tôi đưa công nghệ số vào dòng sản phẩm. Về cơ bản chúng tôi dùng thiết bị quang điện để phát hiện sự hiện diện của một số vật thể (hộp, người, v.v.), và mạch lúc ấy gọi là bistable multivibrator chính là thứ ta cần để đưa xử lý số vào lĩnh vực phát hiện này. Các mạch này tình cờ là khối xây dựng cho máy tính, và nay được gọi là flip-flop hay switch trong ngôn ngữ hiện đại.

**Bạn nghĩ gì khi gửi thông điệp host-to-host đầu tiên (từ UCLA tới Viện Nghiên cứu Stanford)?**

Thật lòng, chúng tôi không hề biết tầm quan trọng của sự kiện ấy. Chúng tôi không chuẩn bị thông điệp đặc biệt mang ý nghĩa lịch sử như nhiều nhà phát minh trước đây (Samuel Morse với “What hath God wrought.” hay Alexander Graham Bell với “Watson, come here! I want you.” hay Neil Armstrong với “That’s one small step for a man, one giant leap for mankind.”). Những người ấy thông minh! Họ hiểu truyền thông và quan hệ công chúng. Tất cả chúng tôi muốn là chứng minh khả năng đăng nhập từ xa vào máy tính SRI. Vậy nên chúng tôi gõ chữ “L”, được nhận đúng, gõ “o” được nhận đúng, rồi gõ “g” khiến host SRI sập! Vì vậy thông điệp của chúng tôi hóa ra là thông điệp ngắn nhất và có lẽ mang tính tiên tri nhất, đúng là “Lo!” như trong “Lo and behold!” Đầu năm ấy, tôi được trích trong thông cáo báo chí UCLA rằng một khi mạng vận hành, ta sẽ có thể truy cập các tiện ích máy tính từ nhà và văn phòng dễ như truy cập điện và điện thoại. Vậy tầm nhìn lúc ấy của tôi là Internet sẽ ở khắp nơi, luôn bật, luôn sẵn sàng; bất kỳ ai với bất kỳ thiết bị nào cũng có thể kết nối từ bất kỳ đâu, và nó sẽ vô hình. Tuy nhiên, tôi không bao giờ ngờ mẹ 99 tuổi của tôi và cháu gái 5 tuổi sẽ dùng Internet cùng lúc — mà thực tế đã xảy ra!

**Tầm nhìn của bạn về tương lai mạng là gì?**

Phần dễ của tầm nhìn là dự đoán chính hạ tầng. Tôi dự đoán ta sẽ thấy triển khai rộng rãi các thiết bị không dây và di động trong các không gian thông minh để tạo ra thứ tôi gọi là **Internet vô hình (Invisible Internet)**. Bước này sẽ cho phép ta bước ra khỏi thế giới ngầm của không gian ảo sang thế giới vật lý của các không gian thông minh. Môi trường của ta (bàn, tường, phương tiện, đồng hồ, thắt lưng, móng tay, cơ thể, v.v.) sẽ sống động nhờ công nghệ — qua actuator, cảm biến, logic, xử lý, lưu trữ, camera, micro, loa, màn hình và truyền thông. Công nghệ nhúng này sẽ cho phép môi trường cung cấp dịch vụ IP bất cứ đâu, bất cứ lúc nào ta muốn. Khi bước vào một căn phòng, phòng sẽ biết tôi đã vào. Tôi sẽ giao tiếp với môi trường một cách tự nhiên — bằng tiếng Anh nói, haptic, cử chỉ, và cuối cùng qua giao diện não–Internet; yêu cầu của tôi sẽ tạo phản hồi hiển thị trang Web trên màn tường, qua kính mắt, dưới dạng thoại, hologram, v.v. Nhìn xa hơn, tôi thấy tương lai mạng gồm thêm các thành phần then chốt sau. Tôi thấy các tác nhân phần mềm thông minh tùy biến được triển khai khắp mạng, có nhiệm vụ khai thác dữ liệu, hành động trên dữ liệu đó, quan sát xu hướng và thực hiện tác vụ động, thích ứng. Tôi thấy triển khai công nghệ blockchain cung cấp sổ cái phân tán không thể chối cãi, bất biến, kết hợp hệ thống uy tín đảm bảo độ tin cậy nội dung và chức năng. Tôi thấy lưu lượng mạng ngày càng nhiều không chủ yếu do con người tạo mà do thiết bị nhúng, tác nhân phần mềm thông minh và sổ cái phân tán. Tôi thấy các tập hợp lớn hệ thống tự tổ chức điều khiển mạng rộng lớn, nhanh này. Tôi thấy khối lượng khổng lồ thông tin lướt qua mạng tức thì, thông tin ấy trải qua xử lý và lọc khổng lồ. Internet vô hình về cơ bản sẽ là một hệ thần kinh toàn cầu xuyên suốt. Tôi thấy tất cả những điều này và hơn nữa khi ta lao nhanh qua thế kỷ hai mươi mốt.

Phần khó hơn của tầm nhìn là dự đoán ứng dụng và dịch vụ — chúng luôn làm ta bất ngờ mạnh mẽ (thư điện tử, công nghệ tìm kiếm, World Wide Web, blog, mạng ngang hàng, mạng xã hội, nội dung do người dùng tạo, chia sẻ nhạc, ảnh, video, v.v.). Những ứng dụng này “xuất hiện từ hư không”, đột ngột, không ai đoán trước và bùng nổ. Thế giới tuyệt vời để thế hệ sau khám phá!

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Trên hết là Claude Shannon từ MIT, nhà nghiên cứu xuất sắc có khả năng liên hệ ý tưởng toán học với thế giới vật lý theo cách rất trực quan. Ông là ủy viên hội đồng luận án tiến sĩ tuyệt vời của tôi.

**Bạn có lời khuyên nào cho sinh viên bước vào lĩnh vực mạng/Internet?**

Internet và mọi thứ nó cho phép là một vùng biên mới rộng lớn, liên tục đầy thách thức kỳ diệu. Có chỗ cho đổi mới lớn. Đừng bị ràng buộc bởi công nghệ hôm nay. Hãy vươn tới và tưởng tượng điều có thể xảy ra, rồi biến nó thành hiện thực.