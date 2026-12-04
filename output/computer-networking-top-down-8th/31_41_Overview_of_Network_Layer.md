dọc theo các Router trên đường đi đầu cuối–đầu cuối (end-to-end) từ host nguồn đến host đích. Chúng tôi sẽ trình bày các thuật toán định tuyến (routing algorithms), cũng như các giao thức định tuyến (routing protocols) như OSPF và BGP đang được dùng rộng rãi trên Internet ngày nay. Theo truyền thống, các giao thức định tuyến thuộc mặt phẳng điều khiển (control plane) và các chức năng chuyển tiếp (forwarding) thuộc mặt phẳng dữ liệu (data plane) đã được hiện thực hóa cùng nhau, dạng khối monolithic, bên trong một Router. Mạng định nghĩa bằng phần mềm (software-defined networking, SDN) tách bạch rõ ràng mặt phẳng dữ liệu và mặt phẳng điều khiển bằng cách hiện thực hóa các chức năng mặt phẳng điều khiển thành một dịch vụ riêng, thường nằm ở một bộ điều khiển (controller) từ xa. Chúng tôi cũng sẽ trình bày các bộ điều khiển SDN ở Chương 5. Sự phân biệt giữa chức năng mặt phẳng dữ liệu và mặt phẳng điều khiển trong tầng mạng là khái niệm quan trọng cần ghi nhớ khi bạn học về tầng mạng — nó sẽ giúp bạn có cấu trúc tư duy về tầng mạng và phản ánh quan điểm hiện đại về vai trò của tầng mạng trong mạng máy tính.

## 4.1 Tổng quan về tầng mạng

Hình 4.1 minh họa một mạng đơn giản với hai host, H1 và H2, và một số Router trên đường đi giữa H1 và H2. Giả sử H1 đang gửi thông tin tới H2, hãy xem xét vai trò của tầng mạng ở các host này và ở các Router nằm giữa. Tầng mạng ở H1 nhận các phân đoạn (segment) từ tầng vận chuyển ở H1, đóng gói từng phân đoạn thành một datagram, rồi gửi các datagram tới Router gần đó, R1. Ở host nhận, H2, tầng mạng nhận datagram từ Router gần đó R2, trích các phân đoạn tầng vận chuyển và chuyển các phân đoạn lên tầng vận chuyển tại H2. Vai trò chính của mặt phẳng dữ liệu ở mỗi Router là chuyển tiếp datagram từ các liên kết vào sang các liên kết ra; vai trò chính của mặt phẳng điều khiển tầng mạng là phối hợp các hành động chuyển tiếp cục bộ, theo từng Router, sao cho datagram cuối cùng được truyền đầu cuối–đầu cuối dọc theo các đường đi gồm chuỗi Router giữa host nguồn và host đích. Lưu ý rằng các Router trong Hình 4.1 được vẽ với ngăn xếp giao thức bị cắt ngắn, tức không có tầng cao hơn phía trên tầng mạng, vì Router không chạy các giao thức tầng ứng dụng và tầng vận chuyển như những gì ta đã xem ở Chương 2 và Chương 3.

### 4.1.1 Chuyển tiếp và định tuyến: Mặt phẳng dữ liệu và mặt phẳng điều khiển

Vai trò chính của tầng mạng trông có vẻ đơn giản đến lừa — chuyển các gói tin (packet) từ host gửi sang host nhận. Để làm vậy, ta có thể nhận diện hai chức năng quan trọng của tầng mạng:

- **Chuyển tiếp (forwarding).** Khi một gói tin đến trên liên kết vào của Router, Router phải đưa gói tin đó sang liên kết ra thích hợp. Ví dụ, một gói tin đến từ Host H1 tới Router R1 trong Hình 4.1 phải được chuyển tiếp tới Router kế tiếp trên đường đi tới H2. Như ta sẽ thấy, chuyển tiếp chỉ là một trong các chức năng (dù là chức năng phổ biến và quan trọng nhất!)

![Hình 4.1](images/fig_4_1.png)

*Hình 4.1 ♦ Tầng mạng*

Nhãn trên hình: Hệ thống đầu cuối H1; Hệ thống đầu cuối H2; Router R1; Router R2; Mạng doanh nghiệp; Ứng dụng; Vận chuyển; Mạng; Liên kết; Vật lý.

được hiện thực hóa trong mặt phẳng dữ liệu. Trong trường hợp tổng quát hơn — ta sẽ đề cập ở Mục 4.4 — một gói tin cũng có thể bị chặn không cho ra khỏi Router (ví dụ nếu gói tin xuất phát từ một host gửi đã biết là độc hại, hoặc nếu gói tin hướng tới một host đích bị cấm), hoặc có thể được nhân bản và gửi qua nhiều liên kết ra.

- **Định tuyến (routing).** Tầng mạng phải xác định tuyến hay đường đi mà các gói tin đi từ bên gửi tới bên nhận. Các thuật toán tính các đường đi này được gọi là các thuật toán định tuyến (routing algorithms). Một thuật toán định tuyến sẽ xác định, ví dụ, đường đi mà gói tin đi từ H1 tới H2 trong Hình 4.1. Định tuyến được hiện thực hóa trong mặt phẳng điều khiển của tầng mạng.

Thuật ngữ *chuyển tiếp* và *định tuyến* thường bị các tác giả thảo luận về tầng mạng dùng lẫn lộn. Trong sách này, chúng tôi dùng hai thuật ngữ đó chính xác hơn. Chuyển tiếp chỉ hành động cục bộ tại Router: chuyển một gói tin từ giao diện liên kết vào sang giao diện liên kết ra thích hợp. Chuyển tiếp diễn ra trên thang thời gian rất ngắn (thường vài nan giây), và do đó thường được hiện thực hóa bằng phần cứng. Định tuyến chỉ quy trình toàn mạng xác định các đường đi đầu cuối–đầu cuối mà gói tin đi từ nguồn đến đích. Định tuyến diễn ra trên thang thời gian dài hơn nhiều (thường là giây), và như ta sẽ thấy, thường được hiện thực hóa bằng phần mềm. Dùng phép ví từ lái xe, xét chuyến đi từ Pennsylvania tới Florida mà người lái của chúng ta đã thực hiện ở Mục 1.3.1. Trong chuyến đi, người lái đi qua nhiều nút giao thông trên đường tới Florida. Ta có thể coi chuyển tiếp là quá trình đi qua một nút giao thông: xe vào nút từ một con đường và quyết định con đường nào để rời nút. Ta có thể coi định tuyến là quá trình lập kế hoạch chuyến đi từ Pennsylvania tới Florida: trước khi lên đường, người lái đã tra bản đồ và chọn một trong nhiều đường đi có thể, mỗi đường gồm một chuỗi đoạn đường nối với nhau tại các nút giao thông.

Một thành phần then chốt trong mọi Router là bảng chuyển tiếp (forwarding table) của nó. Router chuyển tiếp một gói tin bằng cách xem giá trị của một hoặc nhiều trường trong tiêu đề gói tin (header) của gói tin đến, rồi dùng các giá trị tiêu đề đó để tra chỉ mục vào bảng chuyển tiếp. Giá trị lưu trong mục bảng chuyển tiếp tương ứng với các giá trị đó cho biết giao diện liên kết ra tại Router đó mà gói tin phải được chuyển tiếp tới. Ví dụ, trong Hình 4.2, một gói tin có giá trị trường tiêu đề là 0110 đến một Router. Router tra bảng chuyển tiếp và xác định rằng giao diện liên kết ra cho gói tin này là giao diện 2. Router sau đó chuyển tiếp gói tin nội bộ tới giao diện 2. Ở Mục 4.2, ta sẽ đi vào bên trong Router và xem xét chức năng chuyển tiếp chi tiết hơn nhiều. Chuyển tiếp là chức năng then chốt do chức năng mặt phẳng dữ liệu của tầng mạng thực hiện.

#### Mặt phẳng điều khiển: Cách tiếp cận truyền thống

Nhưng chắc hẳn bạn đang thắc mắc: các bảng chuyển tiếp của Router được cấu hình ban đầu như thế nào? Đây là vấn đề then chốt, làm lộ rõ sự tương tác quan trọng giữa chuyển tiếp (ở mặt phẳng dữ liệu) và định tuyến (ở mặt phẳng điều khiển). Như Hình 4.2 cho thấy, thuật toán định tuyến quyết định nội dung các bảng chuyển tiếp của Router. Trong ví dụ này, một thuật toán định tuyến chạy trong từng Router và cả chức năng chuyển tiếp lẫn định tuyến đều nằm trong một Router. Như ta sẽ thấy ở Mục 5.3 và 5.4, chức năng thuật toán định tuyến trong một Router giao tiếp với chức năng thuật toán định tuyến ở các Router khác để tính các giá trị cho bảng chuyển tiếp của mình. Giao tiếp này diễn ra như thế nào? Bằng cách trao đổi các thông điệp định tuyến (routing messages) chứa thông tin định tuyến theo một giao thức định tuyến (routing protocol)! Chúng tôi sẽ trình bày thuật toán và giao thức định tuyến ở Mục 5.2 đến 5.4.

Mục đích khác biệt và riêng của chức năng chuyển tiếp và định tuyến có thể được minh họa thêm bằng cách xét trường hợp giả định (và không thực tế, nhưng về mặt kỹ thuật khả thi) của một mạng mà mọi bảng chuyển tiếp được cấu hình trực tiếp bởi các nhà vận hành mạng con người có mặt tại Router. Trong trường hợp đó, sẽ không cần giao thức định tuyến nào! Tất nhiên, các nhà vận hành con người sẽ cần tương tác với nhau để đảm bảo bảng chuyển tiếp được cấu hình sao cho gói tin tới đúng đích. Cấu hình thủ công cũng dễ sai hơn và phản ứng với thay đổi topology mạng chậm hơn nhiều so với giao thức định tuyến. Vì vậy ta may mắn là mọi mạng đều có cả chức năng chuyển tiếp lẫn định tuyến!

![Hình 4.2](images/fig_4_2.png)

*Hình 4.2 ♦ Thuật toán định tuyến quyết định các giá trị trong bảng chuyển tiếp*

Nhãn trên hình: Tiêu đề gói tin; Bảng chuyển tiếp cục bộ; Giá trị trong tiêu đề gói tin đến; Mặt phẳng điều khiển; Thuật toán định tuyến; Mặt phẳng dữ liệu; Liên kết ra 1, 2, 3.

#### Mặt phẳng điều khiển: Cách tiếp cận SDN

Cách hiện thực hóa chức năng định tuyến như Hình 4.2 — mỗi Router có một thành phần định tuyến giao tiếp với thành phần định tuyến của Router khác — đã là cách tiếp cận truyền thống mà các nhà cung cấp thiết bị định tuyến áp dụng trong sản phẩm của họ, ít nhất cho đến gần đây. Nhận xét của chúng ta rằng con người có thể cấu hình thủ công bảng chuyển tiếp cũng gợi ý rằng có thể có cách khác để chức năng mặt phẳng điều khiển xác định nội dung bảng chuyển tiếp của mặt phẳng dữ liệu. Hình 4.3 cho thấy cách tiếp cận thay thế: một bộ điều khiển từ xa, tách biệt về mặt vật lý, tính toán và phân phối bảng chuyển tiếp để mọi Router sử dụng. Lưu ý rằng các thành phần mặt phẳng dữ liệu của Hình 4.2 và 4.3 là giống nhau. Trong Hình 4.3, tuy nhiên, chức năng định tuyến mặt phẳng điều khiển được tách khỏi Router vật lý — thiết bị định tuyến chỉ thực hiện chuyển tiếp, còn bộ điều khiển từ xa tính toán và phân phối bảng chuyển tiếp. Bộ điều khiển từ xa có thể được triển khai ở trung tâm dữ liệu từ xa với độ tin cậy và dự phòng cao, và có thể do ISP hoặc bên thứ ba quản lý. Router và bộ điều khiển từ xa giao tiếp như thế nào? Bằng cách trao đổi thông điệp chứa bảng chuyển tiếp và các phần thông tin định tuyến khác.

![Hình 4.3](images/fig_4_3.png)

*Hình 4.3 ♦ Bộ điều khiển từ xa quyết định và phân phối các giá trị trong bảng chuyển tiếp*

Nhãn trên hình: Tiêu đề gói tin; Bảng chuyển tiếp cục bộ; Giá trị trong tiêu đề gói tin đến; Bộ điều khiển từ xa; Mặt phẳng điều khiển; Mặt phẳng dữ liệu; Liên kết ra 1, 2, 3.

Cách tiếp cận mặt phẳng điều khiển trong Hình 4.3 nằm ở cốt lõi của SDN, khi mạng được “định nghĩa bằng phần mềm” vì bộ điều khiển tính bảng chuyển tiếp và tương tác với Router được hiện thực hóa bằng phần mềm. Ngày càng nhiều, các hiện thực phần mềm này cũng mở (open), tức tương tự mã hệ điều hành Linux, mã được công bố công khai, cho phép ISP (và các nhà nghiên cứu mạng cùng sinh viên!) đổi mới và đề xuất thay đổi phần mềm điều khiển chức năng tầng mạng. Chúng tôi sẽ trình bày mặt phẳng điều khiển SDN ở Mục 5.5.

### 4.1.2 Mô hình dịch vụ tầng mạng

Trước khi đi sâu vào mặt phẳng dữ liệu của tầng mạng, hãy kết thúc phần giới thiệu bằng cách nhìn rộng hơn và xem xét các loại dịch vụ khác nhau mà tầng mạng có thể cung cấp. Khi tầng vận chuyển ở host gửi truyền một gói tin vào mạng (tức chuyển gói tin xuống tầng mạng ở host gửi), tầng vận chuyển có thể tin cậy vào tầng mạng để giao gói tin tới đích không? Khi nhiều gói tin được gửi, chúng có được giao cho tầng vận chuyển ở host nhận đúng thứ tự đã gửi không? Khoảng thời gian giữa hai lần truyền gói tin liên tiếp có bằng khoảng thời gian giữa hai lần nhận tương ứng không? Mạng có phản hồi gì về tắc nghẽn trong mạng không? Câu trả lời cho những câu hỏi này và các câu khác được quyết định bởi mô hình dịch vụ (service model) mà tầng mạng cung cấp. Mô hình dịch vụ tầng mạng định nghĩa đặc tính của việc giao gói tin đầu cuối–đầu cuối giữa host gửi và host nhận.

Hãy xem xét một số dịch vụ có thể do tầng mạng cung cấp. Các dịch vụ đó có thể gồm:

- **Giao hàng đảm bảo.** Dịch vụ này đảm bảo gói tin do host nguồn gửi cuối cùng sẽ đến host đích.

- **Giao hàng đảm bảo với độ trễ bị chặn.** Dịch vụ này không chỉ đảm bảo giao gói tin mà còn giao trong giới hạn độ trễ host-to-host đã chỉ định (ví dụ trong 100 mili giây).

- **Giao gói tin đúng thứ tự.** Dịch vụ này đảm bảo gói tin đến đích đúng thứ tự đã gửi.

- **Băng thông tối thiểu đảm bảo.** Dịch vụ tầng mạng này mô phỏng hành vi của một liên kết truyền có tốc độ bit xác định (ví dụ 1 Mbps) giữa host gửi và host nhận. Miễn là host gửi truyền bit (trong các gói tin) với tốc độ dưới tốc độ bit đã chỉ định, mọi gói tin cuối cùng đều được giao tới host đích.

- **Bảo mật.** Tầng mạng có thể mã hóa mọi datagram ở nguồn và giải mã ở đích, từ đó cung cấp tính bảo mật (confidentiality) cho mọi phân đoạn tầng vận chuyển.

Đây chỉ là danh sách một phần các dịch vụ mà tầng mạng có thể cung cấp — có vô số biến thể có thể. Tầng mạng của Internet cung cấp một dịch vụ duy nhất, được gọi là dịch vụ *best-effort*. Với dịch vụ best-effort, gói tin không được đảm bảo nhận đúng thứ tự đã gửi, thậm chí cũng không đảm bảo cuối cùng sẽ được giao. Không có đảm bảo về độ trễ đầu cuối–đầu cuối cũng như không có đảm bảo băng thông tối thiểu. Có vẻ như dịch vụ best-effort chỉ là cách nói uyển ngữ cho “không có dịch vụ” — một mạng không giao gói tin nào tới đích vẫn thỏa định nghĩa dịch vụ giao hàng best-effort!

Các kiến trúc mạng khác đã định nghĩa và hiện thực hóa mô hình dịch vụ vượt xa dịch vụ best-effort của Internet. Ví dụ, kiến trúc mạng ATM [Black 1995] cung cấp giao đúng thứ tự, độ trễ bị chặn và băng thông tối thiểu đảm bảo. Cũng đã có các mở rộng mô hình dịch vụ đề xuất cho kiến trúc Internet; ví dụ kiến trúc Intserv [RFC 1633] nhằm cung cấp đảm bảo độ trễ đầu cuối–đầu cuối và truyền thông không tắc nghẽn. Điều thú vị là, bất chấp các lựa chọn thay thế đã phát triển chín chắn, mô hình dịch vụ best-effort cơ bản của Internet kết hợp với cấp phát băng thông (bandwidth) đầy đủ và các giao thức tầng ứng dụng thích ứng băng thông như giao thức DASH ta đã gặp ở Mục 2.6.2 có lẽ đã chứng minh là hơn cả “đủ tốt” để hỗ trợ một dải ứng dụng đáng kinh ngạc, gồm dịch vụ video trực tuyến như Netflix và video-over-IP, ứng dụng hội nghị thời gian thực như Skype và Facetime.

#### Tổng quan Chương 4

Sau khi đã tổng quan về tầng mạng, các mục tiếp theo trong chương này sẽ trình bày thành phần mặt phẳng dữ liệu của tầng mạng. Ở Mục 4.2, ta sẽ đi sâu vào hoạt động phần cứng bên trong Router, gồm xử lý gói tin vào và ra, cơ chế chuyển mạch nội bộ của Router, cùng xếp hàng và lập lịch gói tin. Ở Mục 4.3, ta xem chuyển tiếp IP truyền thống, khi gói tin được chuyển tiếp tới cổng ra dựa trên địa chỉ IP đích. Ta sẽ gặp địa chỉ hóa IP, các giao thức IPv4 và IPv6 nổi tiếng và hơn thế nữa. Ở Mục 4.4, ta trình bày chuyển tiếp tổng quát hơn, khi gói tin có thể được chuyển tiếp tới cổng ra dựa trên rất nhiều giá trị tiêu đề (tức không chỉ dựa trên địa chỉ IP đích). Gói tin có thể bị chặn hoặc nhân bản tại Router, hoặc một số trường tiêu đề có thể bị ghi lại — tất cả dưới sự điều khiển của phần mềm. Hình thức chuyển tiếp tổng quát này là thành phần then chốt của mặt phẳng dữ liệu mạng hiện đại, gồm mặt phẳng dữ liệu trong mạng SDN. Ở Mục 4.5, ta tìm hiểu về các “middlebox” có thể thực hiện chức năng ngoài chuyển tiếp.