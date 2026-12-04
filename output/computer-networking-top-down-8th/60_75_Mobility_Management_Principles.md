cho các nhà mạng sự linh hoạt đáp ứng đa dạng yêu cầu của các ứng dụng 5G khác nhau. Một số chức năng mạng lõi 5G mới gồm [Rommer 2019]:

- **Chức năng mặt phẳng người dùng (User-Plane Function, UPF).** Tách mặt phẳng điều khiển và mặt phẳng người dùng (xem Chương 5) cho phép xử lý gói tin được phân tán và đẩy về biên mạng.

- **Chức năng quản lý truy nhập và tính di động (Access and Mobility Management Function, AMF).** Lõi 5G về cơ bản tách Thực thể quản lý tính di động 4G (Mobility Management Entity, MME) thành hai phần tử chức năng: AMF và SMF. AMF nhận mọi thông tin kết nối và phiên từ thiết bị người dùng cuối nhưng chỉ xử lý các tác vụ quản lý kết nối và tính di động.

- **Chức năng quản lý phiên (Session Management Function, SMF).** Quản lý phiên do Chức năng quản lý phiên (SMF) đảm nhiệm. SMF chịu trách nhiệm tương tác với mặt phẳng dữ liệu đã tách rời. SMF còn thực hiện quản lý địa chỉ IP và đóng vai trò giao thức cấp phát IP động (DHCP).

Tại thời điểm viết (2020), 5G đang ở giai đoạn triển khai sớm và nhiều chuẩn 5G vẫn chưa được chốt. Chỉ thời gian mới trả lời được liệu 5G có trở thành dịch vụ băng rộng vô tuyến phổ biến, liệu nó có cạnh tranh thành công với WiFi cho dịch vụ vô tuyến trong nhà, liệu nó có trở thành thành phần then chốt của tự động hóa nhà máy và hạ tầng xe tự lái, và liệu nó có đưa chúng ta tiến một bước lớn về phía dịch vụ vô tuyến vùng rộng tối thượng.

## 7.5 Quản lý tính di động: Các nguyên tắc

Sau khi đã xem xét bản chất vô tuyến của các liên kết truyền thông trong mạng vô tuyến, giờ là lúc chúng ta chuyển sự chú ý sang tính di động mà các liên kết vô tuyến đó cho phép. Theo nghĩa rộng nhất, thiết bị di động là thiết bị thay đổi điểm gắn vào mạng theo thời gian. Vì thuật ngữ *mobility* (tính di động) đã mang nhiều nghĩa trong cả thế giới máy tính lẫn viễn thông, trước hết ta nên cân nhắc kỹ các dạng tính di động.

### 7.5.1 Tính di động thiết bị: Góc nhìn tầng mạng

Từ góc nhìn tầng mạng, thiết bị di chuyển về mặt vật lý sẽ đặt ra tập thách thức rất khác nhau cho tầng mạng, tùy thiết bị “hoạt động” mức nào khi di chuyển giữa các điểm gắn vào mạng. Ở một đầu phổ, kịch bản (a) trong Hình 7.24 là người dùng di động tự di chuyển giữa các mạng nhưng tắt nguồn thiết bị di động khi di chuyển. Ví dụ, một sinh viên có thể ngắt kết nối mạng vô tuyến trong lớp và tắt thiết bị, tới căng tin rồi kết nối mạng truy nhập vô tuyến

ở đó trong lúc ăn, sau đó ngắt kết nối và tắt nguồn khỏi mạng căng tin, đi bộ tới thư viện và kết nối mạng vô tuyến thư viện khi học. Từ góc nhìn mạng, thiết bị này không di động — nó gắn vào một mạng truy nhập và ở trong mạng truy nhập đó suốt khi bật. Trong trường hợp này, thiết bị lần lượt liên kết với, rồi sau đó hủy liên kết khỏi, từng mạng truy nhập vô tuyến gặp phải. Trường hợp (không) di động của thiết bị này có thể xử lý hoàn toàn bằng các cơ chế mạng đã học ở Mục 7.3 và 7.4. Trong kịch bản (b) ở Hình 7.24, thiết bị di chuyển về mặt vật lý nhưng vẫn gắn vào cùng một mạng truy nhập. Thiết bị này cũng không di động từ góc nhìn tầng mạng. Hơn nữa, nếu thiết bị vẫn liên kết với cùng AP 802.11 hoặc trạm gốc LTE, thiết bị thậm chí không di động ngay cả từ góc nhìn tầng liên kết. Từ góc nhìn mạng, mối quan tâm của ta về tính di động thiết bị thực sự bắt đầu từ trường hợp (c), khi thiết bị đổi mạng truy nhập (ví dụ WLAN 802.11 hoặc ô LTE) trong khi vẫn gửi và nhận datagram IP, đồng thời duy trì các kết nối tầng cao hơn (ví dụ TCP). Ở đây, mạng cần cung cấp *chuyển giao* (handover) — chuyển trách nhiệm chuyển tiếp datagram tới/từ một AP hoặc trạm gốc sang thiết bị di động — khi thiết bị di chuyển giữa các WLAN hoặc giữa các ô LTE. Ta sẽ trình bày chi tiết chuyển giao ở Mục 7.6. Nếu chuyển giao xảy ra trong các mạng truy nhập thuộc một nhà cung cấp mạng duy nhất, nhà cung cấp đó có thể điều phối chuyển giao một mình. Khi thiết bị di động chuyển vùng giữa nhiều mạng của nhiều nhà cung cấp, như kịch bản (d), các nhà cung cấp phải điều phối chuyển giao cùng nhau, làm quy trình chuyển giao phức tạp hơn đáng kể.

![Hình 7.24](images/fig_7_24.png)

*Hình 7.24 ♦ Các mức độ tính di động khác nhau, từ góc nhìn tầng mạng*

Nhãn trên hình: (a) Tính di động thiết bị giữa các mạng truy nhập, nhưng tắt nguồn khi di chuyển giữa các mạng truy nhập; (b) Tính di động thiết bị chỉ trong cùng mạng truy nhập vô tuyến, trong mạng của một nhà cung cấp; (c) Tính di động thiết bị giữa các mạng truy nhập trong mạng một nhà cung cấp, trong khi duy trì kết nối đang diễn ra; (d) Tính di động thiết bị giữa nhiều mạng nhà cung cấp, trong khi duy trì kết nối đang diễn ra.

### 7.5.2 Mạng nhà và chuyển vùng trên mạng ngoài

Như đã học khi bàn mạng tế bào 4G LTE ở Mục 7.4.1, mỗi thuê bao có “nhà” tại một nhà mạng tế bào nhất định. Ta biết Home Subscriber Service (HSS) lưu thông tin về từng thuê bao, gồm định danh thiết bị duy nhất toàn cầu (nhúng trong thẻ SIM của thuê bao), thông tin về dịch vụ thuê bao có thể truy cập, khóa mã hóa dùng cho

giao tiếp, và thông tin thanh toán/tính cước. Khi thiết bị kết nối vào mạng tế bào khác mạng nhà của nó, thiết bị được nói là đang *chuyển vùng* (roaming) trên *mạng ngoài* (visited network). Khi thiết bị di động gắn vào và chuyển vùng trên mạng ngoài, cần phối hợp giữa mạng nhà (home network) và mạng ngoài.

Internet không có khái niệm mạng nhà hay mạng ngoài gắn chặt tương tự. Thực tế, mạng nhà của sinh viên có thể là mạng trường học vận hành; với chuyên gia di động, mạng nhà có thể là mạng công ty. Mạng ngoài có thể là mạng của trường hoặc công ty họ đến thăm. Nhưng không có khái niệm mạng nhà/mạng ngoài lồng sâu trong kiến trúc Internet. Giao thức Mobile IP [Perkins 1998, RFC 5944], ta sẽ lướt qua ở Mục 7.6, từng là đề xuất gắn mạnh khái niệm mạng nhà/mạng ngoài. Tuy nhiên Mobile IP được triển khai/dùng thực tế còn hạn chế. Cũng có các hoạt động xây trên hạ tầng IP hiện có để cung cấp truy nhập mạng đã xác thực qua các mạng IP ngoài. Eduroam [Eduroam 2020] là một hoạt động như vậy.

Khái niệm thiết bị di động có mạng nhà mang hai lợi thế quan trọng: mạng nhà là nơi duy nhất có thể tìm thông tin về thiết bị đó, và (như ta sẽ thấy) có thể đóng vai trò điểm phối hợp cho giao tiếp tới/từ thiết bị di động đang chuyển vùng. Để thấy giá trị tiềm năng của điểm tập trung thông tin và phối hợp, hãy xem ví von con người: Bob, thanh niên khoảng 20 tuổi, rời nhà gia đình. Bob trở nên di động, sống lần lượt ở ký túc xá và căn hộ, thường xuyên đổi địa chỉ. Nếu bạn cũ Alice muốn liên lạc, Alice tìm địa chỉ hiện tại của Bob thế nào? Cách phổ biến là liên hệ gia đình, vì thanh niên di động thường đăng ký địa chỉ hiện tại với gia đình (ít nhất để bố mẹ gửi tiền trợ cước!). Nhà gia đình trở thành địa điểm duy nhất người khác có thể tới như bước đầu để giao tiếp với Bob. Ngoài ra, thư sau này từ Alice có thể gián tiếp (ví dụ thư gửi trước tới nhà gia đình Bob rồi chuyển tiếp tới Bob) hoặc trực tiếp (ví dụ Alice dùng địa chỉ lấy từ bố mẹ Bob để gửi thư thẳng tới Bob).

### 7.5.3 Định tuyến trực tiếp và gián tiếp tới/từ thiết bị di động

Giờ hãy xem thách thức mà host kết nối Internet (ta gọi là *đối tác giao tiếp* — correspondent) trong Hình 7.25 phải đối mặt khi muốn giao tiếp với thiết bị di động có thể nằm trong mạng nhà tế bào của thiết bị, hoặc có thể đang chuyển vùng trên mạng ngoài. Trong phần phát triển dưới đây, ta dùng góc nhìn mạng tế bào 4G/5G, vì các mạng này có lịch sử lâu dài hỗ trợ tính di động thiết bị. Nhưng như ta sẽ thấy, các thách thức căn bản và hướng giải pháp cơ bản cho tính di động thiết bị áp dụng tương tự cho cả mạng tế bào lẫn Internet. Như Hình 7.25, ta giả sử thiết bị di động có định danh duy nhất toàn cầu gắn với nó. Trong mạng tế bào 4G LTE (xem Mục 7.4),

đó là International Mobile Subscriber Identity (IMSI) và số điện thoại đi kèm, lưu trên thẻ SIM của thiết bị di động. Với người dùng Internet di động, đó là địa chỉ IP cố định trong dải địa chỉ IP của mạng nhà, như trong kiến trúc Mobile IP. Những cách tiếp cận nào có thể dùng trong kiến trúc mạng di động để cho phép datagram do đối tác giao tiếp gửi tới được thiết bị di động đó? Ba hướng cơ bản có thể xác định và được thảo luận dưới đây. Như ta sẽ thấy, hai hướng sau được áp dụng trong thực tế.

**Tận dụng hạ tầng địa chỉ IP hiện có**

Có lẽ cách đơn giản nhất để định tuyến tới thiết bị di động trên mạng ngoài là chỉ dùng hạ tầng địa chỉ IP hiện có — không thêm gì vào kiến trúc. Còn gì dễ hơn! Nhớ lại thảo luận Hình 4.21: ISP dùng BGP để quảng bá tuyến tới các mạng đích bằng cách liệt kê các dải địa chỉ đã CIDR hóa của mạng có thể tới được. Mạng ngoài do đó có thể quảng bá tới mọi mạng khác rằng một thiết bị di động cụ thể đang cư trú trong mạng của nó bằng cách quảng bá một địa chỉ rất cụ thể — địa chỉ IP cố định đầy đủ 32 bit của thiết bị di động — về cơ bản báo cho các mạng khác biết nó có đường đi để chuyển tiếp datagram tới thiết bị di động đó. Các mạng láng giềng sẽ lan truyền thông tin định tuyến này khắp mạng như phần quy trình BGP bình thường cập nhật thông tin định tuyến và bảng chuyển tiếp. Vì datagram luôn được chuyển tới bộ định tuyến quảng bá đích cụ thể nhất cho địa chỉ đó (xem Mục 4.3), mọi datagram gửi tới thiết bị di động đó sẽ được chuyển tới mạng ngoài. Nếu thiết bị di động rời một mạng ngoài và gia nhập mạng ngoài khác, mạng ngoài mới có thể quảng bá tuyến rất cụ thể mới tới thiết bị di động, và mạng ngoài cũ có thể rút thông tin định tuyến về thiết bị di động. Cách này giải quyết cùng lúc hai vấn đề, và làm vậy mà không đổi hạ tầng tầng mạng! Các mạng khác biết vị trí thiết bị di động, và dễ định tuyến datagram tới thiết bị di động vì bảng chuyển tiếp sẽ hướng datagram tới mạng ngoài. Tuy nhiên, nhược điểm chí mạng là *khả năng mở rộng* (scalability) — bộ định tuyến mạng phải duy trì mục bảng chuyển tiếp cho hàng tỷ thiết bị di động tiềm năng, và cập nhật mục của thiết bị mỗi khi nó chuyển vùng sang mạng khác. Rõ ràng, cách này không khả thi trong thực tế. Một số nhược điểm khác được khám phá trong bài tập cuối chương.

Một cách thay thế thực tế hơn (và đã được áp dụng) là đẩy chức năng tính di động từ lõi mạng ra biên mạng — chủ đề lặp lại trong nghiên cứu kiến trúc Internet. Cách tự nhiên là qua mạng nhà của thiết bị di động. Tương tự bố mẹ thanh niên di động theo dõi vị trí con, thực thể quản lý tính di động (Mobility Management Entity, MME) trên mạng nhà của thiết bị di động có thể theo dõi mạng ngoài mà thiết bị di động đang cư trú. Thông tin này có thể nằm trong cơ sở dữ liệu, thể hiện bằng cơ sở dữ liệu HSS trong Hình 7.25. Cần giao thức vận hành giữa mạng ngoài và mạng nhà để cập nhật mạng mà thiết bị di động đang ở. Bạn có thể nhớ ta đã gặp các phần tử MME và HSS khi học 4G LTE. Ta tái sử dụng tên phần tử ở đây vì chúng mô tả rõ và cũng vì chúng triển khai rộng rãi trong mạng 4G. Tiếp theo, hãy xem chi tiết hơn các phần tử mạng ngoài trong Hình 7.25.

![Hình 7.25](images/fig_7_25.png)

*Hình 7.25 ♦ Các phần tử kiến trúc mạng di động*

Nhãn trên hình: Mạng ngoài 79.129/16; Mạng nhà 128.119/16; Gateway mạng ngoài; Trình quản lý tính di động; Home Subscriber Service; Đối tác giao tiếp; Internet công cộng hoặc riêng; NAT IP: 10.0.0.99; IMSI 78:4f:43:98:d9:27; IP cố định: 128.119.40.186.

Thiết bị di động rõ ràng cần địa chỉ IP trên mạng ngoài. Khả năng ở đây gồm dùng địa chỉ cố định gắn với mạng nhà của thiết bị di động, cấp địa chỉ mới trong dải địa chỉ của mạng ngoài, hoặc cung cấp địa chỉ IP qua NAT (xem Mục 4.3.4). Trong hai trường hợp sau, thiết bị di động có định danh tạm thời (địa chỉ IP mới cấp) bên cạnh định danh cố định lưu trong HSS trên mạng nhà. Các trường hợp này tương tự người viết ghi địa chỉ nhà mà thanh niên di động đang ở. Với địa chỉ NAT, datagram đích tới thiết bị di động cuối cùng tới bộ định tuyến gateway NAT trên mạng ngoài, thực hiện biên dịch địa chỉ mạng (NAT) và chuyển tiếp datagram tới thiết bị di động.

Ta đã thấy nhiều phần tử của giải pháp cho thách thức của đối tác giao tiếp trong Hình 7.24: mạng nhà và mạng ngoài, MME và HSS, cùng địa chỉ hóa thiết bị di động. Nhưng datagram nên được địa chỉ hóa và chuyển tiếp tới thiết bị di động thế nào? Vì chỉ HSS (chứ không phải bộ định tuyến toàn mạng) biết vị trí thiết bị di động, đối tác giao tiếp không thể đơn giản địa chỉ hóa datagram tới địa chỉ cố định của thiết bị di động rồi gửi vào mạng. Cần làm thêm điều gì đó. Có hai hướng: định tuyến gián tiếp và định tuyến trực tiếp.

**Định tuyến gián tiếp tới thiết bị di động**

Hãy lại xem đối tác giao tiếp muốn gửi datagram tới thiết bị di động. Trong cách định tuyến gián tiếp, đối tác giao tiếp chỉ địa chỉ hóa datagram tới địa chỉ cố định của thiết bị di động và gửi datagram vào mạng, hoàn toàn không biết thiết bị di động đang ở mạng nhà hay mạng ngoài; tính di động do đó hoàn toàn trong suốt với đối tác giao tiếp. Các datagram đó trước hết được định tuyến như thường lệ tới mạng nhà của thiết bị di động. Điều này minh họa ở bước 1 trong Hình 7.26.

![Hình 7.26](images/fig_7_26.png)

*Hình 7.26 ♦ Định tuyến gián tiếp tới thiết bị di động*

Nhãn trên hình: Gateway mạng nhà; Mạng ngoài 79.129/16; Mạng nhà 128.119/16; Gateway mạng ngoài; Trình quản lý tính di động; Home Subscriber Service; Đối tác giao tiếp; NAT IP: 10.0.0.99; IMSI 78:4f:43:98:d9:27; IP cố định: 128.119.40.186; các bước 1, 2, 3, 4a, 4b.

Giờ chú ý tới HSS, chịu trách nhiệm tương tác với các mạng ngoài để theo dõi vị trí thiết bị di động, và bộ định tuyến gateway của mạng nhà. Một nhiệm vụ của gateway này là theo dõi datagram đến được địa chỉ hóa tới thiết bị có nhà trên mạng đó nhưng hiện cư trú trên mạng ngoài. Gateway mạng nhà chặn datagram này, hỏi HSS để xác định mạng ngoài nơi thiết bị di động đang cư trú, và chuyển tiếp datagram về phía bộ định tuyến gateway mạng ngoài — bước 2 trong Hình 7.26. Bộ định tuyến gateway mạng ngoài sau đó chuyển tiếp datagram về phía thiết bị di động — bước 3 trong Hình 7.26. Nếu dùng biên dịch NAT, như Hình 7.26, bộ định tuyến gateway mạng ngoài thực hiện biên dịch NAT.

Có ích khi xem chi tiết hơn chút việc định tuyến lại tại mạng nhà. Rõ ràng, gateway mạng nhà cần chuyển tiếp datagram đến tới bộ định tuyến gateway trên mạng ngoài. Mặt khác, nên giữ nguyên datagram của đối tác giao tiếp, vì ứng dụng nhận datagram không nên biết datagram được chuyển tiếp qua mạng nhà. Cả hai mục tiêu đều đạt được nếu gateway mạng nhà đóng gói (encapsulate) toàn bộ datagram gốc của đối tác giao tiếp vào trong một datagram mới (lớn hơn). Datagram lớn hơn này được địa chỉ hóa và chuyển tới bộ định tuyến gateway mạng ngoài, sẽ mở gói (decapsulate) datagram — tức gỡ datagram gốc của đối tác giao tiếp khỏi datagram đóng gói lớn hơn — và chuyển tiếp (bước 3 trong Hình 7.26) datagram gốc tới thiết bị di động. Độc giả tinh ý sẽ nhận ra đóng gói/mở gói mô tả ở đây chính là khái niệm đường hầm (tunneling) đã bàn ở Mục 4.3 trong ngữ cảnh IPv6; thực tế, ta cũng đã thảo luận dùng đường hầm trong ngữ cảnh Hình 7.18 khi giới thiệu mặt phẳng dữ liệu 4G LTE.

Cuối cùng, xét thiết bị di động gửi datagram tới đối tác giao tiếp thế nào. Trong ngữ cảnh Hình 7.26, thiết bị di động rõ ràng cần chuyển tiếp datagram qua gateway mạng ngoài để thực hiện biên dịch NAT. Nhưng bộ định tuyến gateway mạng ngoài nên chuyển tiếp datagram tới đối tác giao tiếp thế nào? Như Hình 7.26, có hai lựa chọn: (4a) datagram có thể được đường hầm ngược về gateway mạng nhà và gửi tới đối tác giao tiếp từ đó, hoặc (4b) datagram có thể được truyền từ mạng ngoài trực tiếp tới đối tác giao tiếp — cách gọi là *local breakout* [GSMA 2019a] trong LTE.

Hãy tóm tắt thảo luận định tuyến gián tiếp bằng cách xem lại chức năng tầng mạng mới cần để hỗ trợ tính di động:

- Giao thức liên kết thiết bị di động–mạng ngoài. Thiết bị di động cần liên kết với mạng ngoài, và tương tự cần hủy liên kết khi rời mạng ngoài.

- Giao thức đăng ký mạng ngoài–HSS mạng nhà. Mạng ngoài cần đăng ký vị trí thiết bị di động với HSS trên mạng nhà, và có thể dùng thông tin từ HSS khi xác thực thiết bị.

- Giao thức đường hầm datagram giữa gateway mạng nhà và bộ định tuyến gateway mạng ngoài. Phía gửi thực hiện đóng gói và chuyển tiếp datagram gốc của đối tác giao tiếp; phía nhận, bộ định tuyến gateway thực hiện mở gói, biên dịch NAT và chuyển tiếp datagram gốc tới thiết bị di động.

Thảo luận trước cung cấp đủ phần tử để thiết bị di động duy trì kết nối đang diễn ra với đối tác giao tiếp khi di chuyển giữa các mạng. Khi thiết bị chuyển vùng từ mạng ngoài này sang mạng ngoài khác, thông tin mạng ngoài mới cần được cập nhật trong HSS mạng nhà, và điểm cuối đường hầm gateway mạng nhà–gateway mạng ngoài cần được dời. Nhưng thiết bị di động có thấy luồng datagram bị gián đoạn khi di chuyển giữa các mạng không? Miễn là thời gian giữa khi thiết bị di động ngắt kết nối khỏi một mạng ngoài và gắn vào mạng ngoài tiếp theo ngắn, ít datagram sẽ bị mất. Nhớ lại Chương 3: kết nối đầu cuối có thể mất datagram do tắc nghẽn mạng. Do đó, mất datagram thỉnh thoảng trong một kết nối khi thiết bị di chuyển giữa các mạng không hề là vấn đề thảm khốc. Nếu cần giao tiếp không mất gói, cơ chế tầng cao hơn sẽ phục hồi từ mất datagram, dù mất do tắc nghẽn mạng hay do tính di động thiết bị.

Thảo luận trên cố ý ở mức khái quát. Cách định tuyến gián tiếp được dùng trong chuẩn Mobile IP [RFC 5944], cũng như trong mạng 4G LTE [Sauter 2014]. Chi tiết của chúng, đặc biệt quy trình đường hầm áp dụng, hơi khác chút so với thảo luận khái quát trên.

**Định tuyến trực tiếp tới thiết bị di động**

Cách định tuyến gián tiếp minh họa ở Hình 7.26 chịu một kém hiệu quả gọi là *vấn đề định tuyến tam giác* (triangle routing problem) — datagram gửi tới thiết bị di động phải được chuyển tiếp trước tới mạng nhà rồi tới mạng ngoài, ngay cả khi tồn tại tuyến hiệu quả hơn nhiều giữa đối tác giao tiếp và thiết bị di động đang chuyển vùng. Trong trường hợp xấu nhất, hãy tưởng tượng người dùng di động đang chuyển vùng trên chính mạng là mạng nhà của đồng nghiệp nước ngoài mà người dùng di động đang ghé thăm. Hai người ngồi cạnh nhau và trao đổi dữ liệu. Datagram giữa người dùng di động và đồng nghiệp nước ngoài sẽ được chuyển tới mạng nhà của người dùng di động rồi quay lại mạng ngoài!

Định tuyến trực tiếp khắc phục kém hiệu quả của định tuyến tam giác, nhưng đánh đổi bằng độ phức tạp thêm. Trong cách định tuyến trực tiếp, thể hiện Hình 7.27, đối tác giao tiếp trước hết khám phá mạng ngoài nơi thiết bị di động đang cư trú. Việc này bằng cách truy vấn HSS trên mạng nhà của thiết bị di động, giả sử (như định tuyến gián tiếp) mạng ngoài của thiết bị di động đã được đăng ký trong HSS. Điều này thể hiện ở bước 1 và 2 trong Hình 7.27. Đối tác giao tiếp sau đó đường hầm datagram từ mạng của mình trực tiếp tới bộ định tuyến gateway trên mạng ngoài của thiết bị di động.

Trong khi định tuyến trực tiếp khắc phục vấn đề định tuyến tam giác, nó đưa ra hai thách thức quan trọng thêm:

- Cần giao thức vị trí người dùng di động để đối tác giao tiếp truy vấn HSS lấy mạng ngoài của thiết bị di động (bước 1 và 2 trong Hình 7.27). Điều này ngoài giao thức cần để thiết bị di động đăng ký vị trí với HSS của nó.

- Khi thiết bị di động di chuyển từ mạng ngoài này sang mạng ngoài khác, đối tác giao tiếp biết chuyển tiếp datagram tới mạng ngoài mới thế nào? Với định tuyến gián tiếp, vấn đề này dễ giải bằng cập nhật HSS trên mạng nhà và đổi điểm cuối đường hầm kết thúc tại bộ định tuyến gateway của mạng ngoài mới. Tuy nhiên, với định tuyến trực tiếp, thay đổi mạng ngoài không xử lý dễ như vậy, vì HSS chỉ được đối tác giao tiếp truy vấn lúc bắt đầu phiên. Do đó, cần thêm cơ chế giao thức để chủ động cập nhật đối tác giao tiếp mỗi khi thiết bị di động di chuyển. Hai bài tập cuối chương khám phá giải pháp cho vấn đề này.

![Hình 7.27](images/fig_7_27.png)

*Hình 7.27 ♦ Định tuyến trực tiếp tới thiết bị di động*

Nhãn trên hình: Gateway mạng nhà; Mạng ngoài 79.129/16; Mạng nhà 128.119/16; Gateway mạng ngoài; Home Subscriber Service; Đối tác giao tiếp; Trình quản lý tính di động; NAT IP: 10.0.0.99; IMSI 78:4f:43:98:d9:27; IP cố định: 128.119.40.186; các bước 1, 2, 3, 4.