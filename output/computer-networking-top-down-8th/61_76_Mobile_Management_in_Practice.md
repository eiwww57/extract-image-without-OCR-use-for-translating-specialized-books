## 7.6 Quản lý tính di động trong thực tế

Ở mục trước, chúng ta đã xác định các thách thức cơ bản then chốt và các giải pháp tiềm năng khi xây dựng kiến trúc mạng hỗ trợ tính di động của thiết bị: các khái niệm mạng nhà và mạng visited; vai trò của mạng nhà như điểm tập trung thông tin và điều khiển cho các thiết bị di động đăng ký với mạng nhà đó; các chức năng mặt phẳng điều khiển (control-plane) mà thực thể quản lý tính di động trên mạng nhà cần để theo dõi thiết bị di động đang roaming giữa các mạng visited; và các cách tiếp cận mặt phẳng dữ liệu (data-plane) với định tuyến trực tiếp và định tuyến gián tiếp (indirect routing) để một host đối tác (correspondent) và một thiết bị di động có thể trao đổi datagram. Giờ hãy xem các nguyên tắc này được đưa vào thực tế thế nào! Ở Mục 7.2.1, chúng ta sẽ nghiên cứu quản lý tính di động trong mạng 4G/5G; ở Mục 7.2.1, chúng ta sẽ xem Mobile IP, vốn đã được đề xuất cho Internet.

### 7.6.1 Quản lý tính di động trong mạng 4G/5G

Nghiên cứu trước về kiến trúc 4G và 5G đang hình thành ở Mục 7.4 đã làm quen ta với mọi thành phần mạng đóng vai trò trung tâm trong quản lý tính di động 4G/5G. Giờ ta minh họa các thành phần đó phối hợp với nhau để cung cấp dịch vụ tính di động trong mạng 4G/5G hiện nay [Sauter 2014; GSMA 2019b], vốn có nguồn gốc từ các mạng thoại và dữ liệu tế bào 3G trước đó [Sauter 2014], và thậm chí từ các mạng chỉ thoại 2G sớm hơn [Mouly 1992]. Điều này giúp ta tổng hợp những gì đã học, cho phép giới thiệu thêm vài chủ đề nâng cao, và cung cấp góc nhìn về những gì có thể chờ đợi cho quản lý tính di động 5G.

Hãy xét kịch bản đơn giản: một người dùng di động (ví dụ hành khách trên ô tô) với smartphone gắn vào mạng 4G/5G visited, bắt đầu phát trực tuyến video HD từ máy chủ từ xa, rồi di chuyển từ vùng phủ sóng của một trạm gốc 4G/5G sang trạm gốc khác. Bốn bước chính trong kịch bản này được thể hiện trong Hình 7.28:

1. Liên kết thiết bị di động và trạm gốc. Thiết bị di động liên kết với một trạm gốc trong mạng visited.
2. Cấu hình mặt phẳng điều khiển các thành phần mạng cho thiết bị di động. Mạng visited và mạng nhà thiết lập trạng thái mặt phẳng điều khiển cho biết thiết bị di động đang cư trú trên mạng visited.
3. Cấu hình mặt phẳng dữ liệu các đường hầm chuyển tiếp cho thiết bị di động. Mạng visited và mạng nhà thiết lập các đường hầm mà qua đó thiết bị di động và máy chủ phát trực tuyến có thể gửi/nhận datagram IP, dùng định tuyến gián tiếp qua Packet Data Network gateway (P-GW) của mạng nhà.
4. Chuyển giao (handover) thiết bị di động từ trạm gốc này sang trạm gốc khác. Thiết bị di động đổi điểm gắn kết vào mạng visited, qua chuyển giao từ trạm gốc này sang trạm gốc khác.

Giờ ta xem xét kỹ hơn từng bước trong bốn bước này.

1. **Liên kết trạm gốc.** Nhớ lại ở Mục 7.4.2, ta đã nghiên cứu thủ tục mà thiết bị di động dùng để liên kết với trạm gốc. Ta biết thiết bị di động lắng nghe trên mọi tần số các tín hiệu chính do các trạm gốc trong vùng phát. Thiết bị di động thu thập dần thêm thông tin về các trạm gốc này, cuối cùng chọn trạm gốc để liên kết, và khởi tạo (bootstrap) kênh báo hiệu mặt phẳng điều khiển với trạm gốc đó. Trong quá trình liên kết này, thiết bị di động cung cấp cho trạm gốc International Mobile Subscriber Identity (IMSI), định danh duy nhất thiết bị di động cũng như mạng nhà và thông tin thuê bao bổ sung khác.

2. **Cấu hình mặt phẳng điều khiển các thành phần mạng LTE cho thiết bị di động.** Sau khi kênh báo hiệu thiết-bị-di-động-tới-trạm-gốc được thiết lập, trạm gốc có thể liên hệ MME trên mạng visited. MME sẽ tra cứu và cấu hình một số thành phần 4G/5G trên cả mạng nhà và mạng visited để thiết lập trạng thái thay mặt cho nút di động (mobile node):

- MME sẽ dùng IMSI và thông tin khác do thiết bị di động cung cấp để lấy thông tin xác thực, mã hóa và dịch vụ mạng khả dụng cho thuê bao đó. Thông tin đó có thể nằm trong bộ nhớ đệm cục bộ của MME, lấy từ MME khác mà thiết bị di động vừa liên hệ, hoặc lấy từ HSS trên mạng nhà của thiết bị di động. Quá trình xác thực lẫn nhau (mutual authentication) (ta sẽ trình bày kỹ hơn ở Mục 8.8) đảm bảo

![Hình 7.28](images/fig_7_28.png)

*Hình 7.28 ♦ Ví dụ kịch bản tính di động 4G/5G*

Nhãn trên hình: Visited Network; PDN gateway (P-GW); Streaming server; Home Network; Internet; PDN gateway (P-GW); Serving gateway (S-GW); Base station; HSS; MME; Base station 2; các bước 1, 3, 4.

mạng visited chắc chắn về danh tính thiết bị di động và thiết bị có thể xác thực mạng mà nó đang gắn vào.

- MME thông báo cho HSS trên mạng nhà của thiết bị di động rằng thiết bị di động giờ cư trú trên mạng visited, và HSS cập nhật cơ sở dữ liệu của nó.

- Trạm gốc và thiết bị di động chọn tham số cho kênh mặt phẳng dữ liệu sẽ thiết lập giữa thiết bị di động và trạm gốc (nhớ rằng kênh báo hiệu mặt phẳng điều khiển đã hoạt động).

3. **Cấu hình mặt phẳng dữ liệu các đường hầm chuyển tiếp cho thiết bị di động.** MME tiếp theo cấu hình mặt phẳng dữ liệu cho thiết bị di động, như Hình 7.29. Hai đường hầm được thiết lập. Một đường hầm nằm giữa trạm gốc và Serving Gateway trên mạng visited. Đường hầm thứ hai nằm giữa Serving Gateway đó và bộ định tuyến PDN Gateway trên mạng nhà của thiết bị di động. 4G LTE hiện thực dạng định tuyến gián tiếp đối xứng này — mọi lưu lượng tới/từ thiết bị di động sẽ được đường hầm qua mạng nhà của thiết bị. Các đường hầm 4G/5G dùng Giao thức đường hầm GPRS (GPRS Tunneling Protocol, GTP), được quy định trong [3GPP GTPv1-U 2019]. Tunnel Endpoint ID (TEID) trong tiêu đề gói tin (Header) GTP chỉ đường hầm mà một datagram thuộc về, cho phép ghép kênh (multiplex) và tách kênh (de-multiplex) nhiều luồng bởi GTP giữa các điểm cuối đường hầm.

Có ích khi so sánh cấu hình đường hầm trong Hình 7.29 (trường hợp thiết bị di động roaming trên mạng visited) với Hình 7.18 (trường hợp tính di động chỉ trong mạng nhà của thiết bị di động). Ta thấy trong cả hai trường hợp, Serving Gateway cùng cư trú với mạng chứa thiết bị di động, nhưng PDN Gateway (luôn là PDN Gateway trên mạng nhà của thiết bị di động) có thể ở mạng khác mạng chứa thiết bị di động. Đây chính là định tuyến gián tiếp.

![Hình 7.29](images/fig_7_29.png)

*Hình 7.29 ♦ Đường hầm trong mạng 4G/5G giữa Serving Gateway trên mạng visited và PDN gateway trên mạng nhà*

Nhãn trên hình: Visited Network; PDN gateway (P-GW); Streaming server; Home Network; Internet; PDN gateway (P-GW); Serving gateway (S-GW); Base station; MME.

Một phương án thay cho định tuyến gián tiếp, gọi là local breakout [GSMA 2019a], đã được quy định, trong đó Serving Gateway thiết lập đường hầm tới PDN Gateway trên mạng visited cục bộ. Tuy nhiên, trong thực tế, local breakout không được dùng rộng rãi [Sauter 2014]. Sau khi các đường hầm được cấu hình và kích hoạt, thiết bị di động có thể chuyển tiếp gói tin tới/từ Internet qua PDN gateway trên mạng nhà của nó!

4. **Quản lý chuyển giao.** Chuyển giao xảy ra khi thiết bị di động đổi liên kết từ trạm gốc này sang trạm gốc khác. Quy trình chuyển giao mô tả dưới đây giống nhau, bất kể thiết bị di động cư trú trên mạng nhà hay đang roaming trên mạng visited. Như Hình 7.30, datagram tới/từ thiết bị ban đầu (trước chuyển giao) được chuyển tiếp tới thiết bị di động qua một trạm gốc (ta gọi là trạm gốc nguồn — source base station), và sau chuyển giao được định tuyến tới thiết bị di động qua trạm gốc khác (ta gọi là trạm gốc đích — target base station). Như ta sẽ thấy, chuyển giao giữa các trạm gốc không chỉ khiến thiết bị di động truyền/nhận qua trạm gốc mới mà còn đổi phía trạm-gốc của đường hầm Serving-Gateway-tới-trạm-gốc trong Hình 7.29. Trong trường hợp chuyển giao đơn giản nhất, khi hai trạm gốc gần nhau và cùng một mạng, mọi thay đổi do chuyển giao tương đối cục bộ. Cụ thể, PDN gateway mà Serving Gateway dùng vẫn hoàn toàn không biết tính di động của thiết bị. Dĩ nhiên, các kịch bản chuyển giao phức tạp hơn sẽ cần cơ chế phức tạp hơn [Sauter 2014; GSMA 2019a].

![Hình 7.30](images/fig_7_30.png)

*Hình 7.30 ♦ Các bước chuyển giao thiết bị di động từ trạm gốc nguồn sang trạm gốc đích*

Nhãn trên hình: PDN gateway (P-GW); Serving gateway (S-GW); MME; Source base station; Target base station; các bước 1, 2, 3, 4, 5, 6, 7.

Có thể có vài lý do để chuyển giao xảy ra. Ví dụ tín hiệu giữa trạm gốc hiện tại và thiết bị di động có thể suy giảm đến mức giao tiếp bị ảnh hưởng nặng. Hoặc một ô có thể quá tải, xử lý lượng lưu lượng lớn; chuyển giao thiết bị di động sang các ô gần ít tắc nghẽn hơn có thể giảm tắc nghẽn đó. Thiết bị di động định kỳ đo đặc tính tín hiệu beacon từ trạm gốc hiện tại cũng như tín hiệu từ các trạm gốc lân cận mà nó có thể “nghe” thấy. Các phép đo này được báo cáo một hoặc hai lần mỗi giây tới trạm gốc hiện tại (nguồn) của thiết bị di động. Dựa trên các phép đo này, tải hiện tại của các thiết bị di động trong các ô lân cận và yếu tố khác, trạm gốc nguồn có thể chọn khởi tạo chuyển giao. Các chuẩn 4G/5G không quy định thuật toán cụ thể mà trạm gốc dùng để quyết định có thực hiện chuyển giao hay không, hoặc chọn trạm gốc đích nào; đây là lĩnh vực nghiên cứu đang hoạt động [Zheng 2008; Alexandris 2016]. Hình 7.30 minh họa các bước khi trạm gốc nguồn quyết định chuyển giao thiết bị di động sang trạm gốc đích.

1. Trạm gốc hiện tại (nguồn) chọn trạm gốc đích và gửi thông điệp Handover Request tới trạm gốc đích.
2. Trạm gốc đích kiểm tra xem nó có đủ tài nguyên để hỗ trợ thiết bị di động và yêu cầu chất lượng dịch vụ (quality of service) của thiết bị hay không. Nếu có, nó cấp phát trước tài nguyên kênh (ví dụ time slot) trên mạng truy nhập vô tuyến và tài nguyên khác cho thiết bị đó. Việc cấp phát trước này giải phóng thiết bị di động khỏi phải trải qua giao thức liên kết trạm gốc tốn thời gian đã bàn trước đó, cho phép thực hiện chuyển giao nhanh nhất có thể. Trạm gốc đích trả lời trạm gốc nguồn bằng thông điệp Handover Request Acknowledge, chứa mọi thông tin tại trạm gốc đích mà thiết bị di động cần để liên kết với trạm gốc mới.
3. Trạm gốc nguồn nhận thông điệp Handover Request Acknowledgement và thông báo cho thiết bị di động danh tính trạm gốc đích cùng thông tin truy cập kênh. Tại thời điểm này, thiết bị di động có thể bắt đầu gửi/nhận datagram tới/từ trạm gốc đích mới. Từ góc nhìn thiết bị di động, chuyển giao đã hoàn tất! Tuy nhiên, vẫn còn một ít việc trong mạng.
4. Trạm gốc nguồn cũng ngừng chuyển tiếp datagram tới thiết bị di động và thay vào đó chuyển tiếp mọi datagram đường hầm nhận được tới trạm gốc đích, sau này sẽ chuyển tiếp các datagram đó tới thiết bị di động.
5. Trạm gốc đích thông báo cho MME rằng nó (trạm gốc đích) sẽ là trạm gốc mới phục vụ thiết bị di động. MME, lượt nó, báo hiệu cho Serving Gateway và trạm gốc đích để cấu hình lại đường hầm Serving-Gateway-tới-trạm-gốc kết thúc tại trạm gốc đích, thay vì tại trạm gốc nguồn.
6. Trạm gốc đích xác nhận lại với trạm gốc nguồn rằng đường hầm đã được cấu hình lại, cho phép trạm gốc nguồn giải phóng tài nguyên gắn với thiết bị di động đó.
7. Tại thời điểm này, trạm gốc đích cũng có thể bắt đầu chuyển datagram tới thiết bị di động, gồm datagram được trạm gốc nguồn chuyển tiếp tới trạm gốc đích trong lúc chuyển giao, cũng như datagram mới đến trên đường hầm đã cấu hình lại từ Serving Gateway. Nó cũng có thể chuyển tiếp datagram đi nhận từ thiết bị di động vào đường hầm tới Serving Gateway.

Cấu hình roaming trong mạng 4G LTE hiện nay, như đã bàn ở trên, cũng sẽ được dùng trong các mạng 5G đang nổi lên [GSMA 2019c]. Tuy nhiên, nhớ lại từ thảo luận ở Mục 7.4.6, mạng 5G sẽ dày đặc hơn, với kích thước ô nhỏ hơn đáng kể. Điều này khiến chuyển giao trở thành chức năng mạng còn quan trọng hơn nữa. Ngoài ra, độ trễ chuyển giao (handover latency) thấp sẽ then chốt cho nhiều ứng dụng 5G thời gian thực. Việc chuyển mặt phẳng điều khiển mạng tế bào sang khung SDN đã học ở Chương 5 [GSMA 2018b; Condoluci 2018] hứa hẹn cho phép hiện thực mặt phẳng điều khiển mạng tế bào 5G dung lượng cao hơn, độ trễ thấp hơn. Việc áp dụng SDN trong bối cảnh 5G là chủ đề nghiên cứu đáng kể [Giust 2015; Ordonez-Lucena 2017; Nguyen 2016].

### 7.6.2 Mobile IP

Internet ngày nay không có hạ tầng triển khai rộng rãi nào cung cấp loại dịch vụ cho người dùng di động “trên đường” mà ta gặp trong mạng tế bào 4G/5G. Nhưng chắc chắn không phải vì thiếu giải pháp kỹ thuật để cung cấp dịch vụ đó trong bối cảnh Internet! Thật vậy, kiến trúc và giao thức Mobile IP [RFC 5944] mà ta sẽ lướt qua dưới đây đã được chuẩn hóa bởi RFC Internet hơn 20 năm, và nghiên cứu tiếp tục về các giải pháp tính di động mới, bảo mật hơn và tổng quát hơn [Venkataramani 2014]. Thay vào đó, có lẽ là thiếu các use case và mô hình kinh doanh thúc đẩy [Arkko 2012] cùng việc phát triển và triển khai kịp thời các giải pháp tính di động thay thế trong mạng tế bào đã làm chùn bước triển khai Mobile IP.

Nhớ lại 20 năm trước, mạng tế bào 2G đã cung cấp giải pháp cho dịch vụ thoại di động (“killer app” cho người dùng di động); ngoài ra, mạng 3G thế hệ tiếp theo hỗ trợ thoại và dữ liệu đang ở chân trời. Có lẽ giải pháp công nghệ kép — dịch vụ di động qua mạng tế bào khi ta thực sự di động và “trên đường” (tức phía ngoài cùng bên phải của phổ tính di động trong Hình 7.24) và dịch vụ Internet qua mạng 802.11 hoặc mạng dây khi ta đứng yên hoặc di chuyển cục bộ

(tức phía ngoài cùng bên trái của phổ tính di động trong Hình 7.24) — mà ta có 20 năm trước và vẫn có hôm nay sẽ tiếp tục trong tương lai.

Dù vậy, vẫn có ích khi lướt qua ngắn gọn chuẩn Mobile IP ở đây, vì nó cung cấp nhiều dịch vụ giống mạng tế bào và hiện thực nhiều nguyên tắc tính di động cơ bản tương tự. Các ấn bản trước của giáo trình này đã có nghiên cứu Mobile IP sâu hơn so với phần ở đây; bạn đọc quan tâm có thể tìm tài liệu đã lùi chiếu trên website giáo trình.

Kiến trúc và giao thức Internet hỗ trợ tính di động, gọi chung là Mobile IP, được định nghĩa chủ yếu trong RFC 5944 cho IPv4. Mobile IP, giống 4G/5G, là chuẩn phức tạp và cần cả cuốn sách để mô tả chi tiết; quả thực có một cuốn như vậy là [Perkins 1998b]. Mục tiêu khiêm tốn ở đây là tổng quan các khía cạnh quan trọng nhất của Mobile IP.

Kiến trúc tổng thể và các thành phần Mobile IP rất giống mạng nhà cung cấp tế bào. Có khái niệm mạnh về mạng nhà, nơi thiết bị di động có địa chỉ IP vĩnh viễn, và các mạng visited (gọi là mạng “foreign” trong Mobile IP), nơi thiết bị di động được cấp care-of-address. Home agent trong Mobile IP có chức năng tương tự HSS LTE: nó theo dõi vị trí thiết bị di động bằng cách nhận cập nhật từ foreign agent trên các mạng foreign mà thiết bị di động đó ghé thăm, giống HSS nhận cập nhật từ các Mobility Management Entity (MME) trên mạng visited mà thiết bị 4G cư trú. Và cả 4G/5G lẫn Mobile IP đều dùng định tuyến gián tiếp tới nút di động, dùng đường hầm để nối các bộ định tuyến gateway trên mạng nhà và mạng visited/foreign.

Bảng 7.3 tóm tắt các thành phần kiến trúc Mobile IP, kèm so sánh với các thành phần tương tự trong mạng 4G/5G:

| Thành phần 4G/5G | Thành phần Mobile IP | Thảo luận |
| :--- | :--- | :--- |
| Mạng nhà (Home network) | Mạng nhà (Home network) | |
| Mạng visited (Visited network) | Mạng foreign (Foreign network) | |
| Định danh IMSI | Địa chỉ IP vĩnh viễn | Thông tin địa chỉ có thể định tuyến toàn cầu duy nhất |
| Home Subscriber Service (HSS) | Home agent | |
| Mobility Management Entity (MME) | Foreign agent | |
| Mặt phẳng dữ liệu: chuyển tiếp gián tiếp qua mạng nhà, đường hầm giữa mạng nhà và mạng visited, và đường hầm trong mạng chứa thiết bị di động | Mặt phẳng dữ liệu: chuyển tiếp gián tiếp qua mạng nhà, đường hầm giữa mạng nhà và mạng visited | |
| Trạm gốc (Base station, eNode-B) | Điểm truy cập (Access Point, AP) | Mobile IP không quy định công nghệ AP cụ thể |
| Mạng truy nhập vô tuyến (Radio Access Network) | WLAN | Mobile IP không quy định công nghệ WLAN cụ thể |

*Bảng 7.3 ♦ Điểm chung giữa kiến trúc 4G/5G và Mobile IP*