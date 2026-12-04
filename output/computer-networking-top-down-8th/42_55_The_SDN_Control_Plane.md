## 5.5 Mặt phẳng điều khiển SDN

các máy chủ công khai khác trong công ty của bạn, gồm cả máy chủ thư (mail server). Theo cách này, nếu Alice muốn duyệt máy chủ Web của bạn, hệ thống phân giải tên miền (DNS) sẽ liên hệ máy chủ DNS của bạn, tìm địa chỉ IP của máy chủ Web và đưa cho Alice. Alice sau đó có thể thiết lập kết nối TCP trực tiếp với máy chủ Web của bạn. Tuy nhiên, vẫn còn một bước cần thiết và quan trọng khác để cho phép người bên ngoài khắp thế giới truy cập máy chủ Web của bạn. Hãy xem điều gì xảy ra khi Alice, đã biết địa chỉ IP của máy chủ Web, gửi một datagram IP (ví dụ phân đoạn (Segment) TCP SYN) tới địa chỉ đó. Datagram này sẽ được định tuyến qua Internet, đi qua một loạt bộ định tuyến (Router) ở nhiều AS khác nhau, rồi cuối cùng tới máy chủ Web của bạn. Khi bất kỳ Router nào nhận datagram, nó sẽ tra mục trong bảng chuyển tiếp (forwarding table) để xác định nên chuyển tiếp datagram ra cổng ra nào. Do đó, mỗi Router cần biết sự tồn tại của tiền tố /24 của công ty bạn (hoặc một mục tổng hợp nào đó). Router làm sao biết tiền tố của công ty bạn? Như chúng ta vừa thấy, nó biết qua BGP! Cụ thể, khi công ty bạn ký hợp đồng với ISP địa phương và được cấp một tiền tố (tức một dải địa chỉ), ISP địa phương sẽ dùng BGP để quảng bá tiền tố của bạn tới các ISP mà nó kết nối. Các ISP đó lần lượt dùng BGP để lan truyền quảng bá. Cuối cùng, mọi Router trên Internet sẽ biết tiền tố của bạn (hoặc một tổng hợp bao gồm tiền tố của bạn) và nhờ vậy có thể chuyển tiếp datagram đích tới máy chủ Web và thư của bạn một cách thích hợp.

Trong mục này, chúng ta sẽ đi sâu vào mặt phẳng điều khiển SDN — logic toàn mạng điều khiển chuyển tiếp gói tin (packet) giữa các thiết bị hỗ trợ SDN trong mạng, cũng như cấu hình và quản lý các thiết bị này và dịch vụ của chúng. Phần học ở đây xây dựng trên thảo luận trước về chuyển tiếp SDN tổng quát ở Mục 4.4, vì vậy bạn có thể muốn ôn lại mục đó, cùng Mục 5.1 của chương này, trước khi tiếp tục. Như ở Mục 4.4, chúng ta lại dùng thuật ngữ trong tài liệu SDN và gọi các thiết bị chuyển tiếp của mạng là “bộ chuyển mạch gói tin” (packet switch) (hoặc gọn là bộ chuyển mạch (Switch), với “gói tin” được hiểu ngầm), vì quyết định chuyển tiếp có thể dựa trên địa chỉ nguồn/đích tầng mạng, địa chỉ nguồn/đích tầng liên kết, cũng như nhiều giá trị khác trong các trường tiêu đề gói tin (header) ở tầng vận chuyển, tầng mạng và tầng liên kết.

Bốn đặc tính then chốt của kiến trúc SDN có thể được xác định [Kreutz 2015]:

- **Chuyển tiếp theo luồng (flow-based forwarding).** Chuyển tiếp gói tin bởi các bộ chuyển mạch do SDN điều khiển có thể dựa trên bất kỳ số lượng giá trị trường tiêu đề nào trong tiêu đề tầng vận chuyển, tầng mạng hoặc tầng liên kết. Ở Mục 4.4 chúng ta thấy trừu tượng hóa OpenFlow 1.0 cho phép chuyển tiếp dựa trên mười một giá trị trường tiêu đề khác nhau. Điều này tương phản mạnh với cách tiếp cận chuyển tiếp truyền thống dựa trên Router mà chúng ta đã học ở Mục 5.2–5.4, nơi chuyển tiếp datagram IP chỉ dựa trên địa chỉ IP đích của datagram. Nhớ lại từ Hình 5.2 rằng các quy tắc chuyển tiếp gói tin được chỉ định trong bảng luồng (flow table) của bộ chuyển mạch; công việc của mặt phẳng điều khiển SDN là tính toán, quản lý và cài đặt các mục bảng luồng trên mọi bộ chuyển mạch trong mạng.

- **Tách mặt phẳng dữ liệu và mặt phẳng điều khiển.** Sự tách này thể hiện rõ ở Hình 5.2 và 5.14. Mặt phẳng dữ liệu (data plane) gồm các bộ chuyển mạch của mạng — thiết bị tương đối đơn giản (nhưng nhanh) thực thi các quy tắc “khớp cộng hành động” (match plus action) trong bảng luồng của chúng. Mặt phẳng điều khiển (control plane) gồm máy chủ và phần mềm xác định và quản lý bảng luồng của các bộ chuyển mạch.

- **Chức năng điều khiển mạng: bên ngoài các bộ chuyển mạch mặt phẳng dữ liệu.** Vì chữ “S” trong SDN là “software” (phần mềm), có lẽ không lạ khi mặt phẳng điều khiển SDN được hiện thực hóa bằng phần mềm. Tuy nhiên, không giống Router truyền thống, phần mềm này chạy trên các máy chủ vừa tách biệt vừa ở xa so với các bộ chuyển mạch của mạng. Như Hình 5.14 cho thấy, bản thân mặt phẳng điều khiển gồm hai thành phần — một bộ điều khiển SDN (hoặc hệ điều hành mạng (network operating system) [Gude 2008]) và một tập ứng dụng điều khiển mạng (network-control application). Bộ điều khiển duy trì thông tin trạng thái mạng chính xác (ví dụ trạng thái của liên kết từ xa, bộ chuyển mạch và máy chủ); cung cấp thông tin này cho các ứng dụng điều khiển mạng chạy trong mặt phẳng điều khiển; và cung cấp phương tiện để các ứng dụng này giám sát, lập trình và điều khiển các thiết bị mạng bên dưới. Mặc dù bộ điều khiển trong Hình 5.14 được vẽ như một máy chủ trung tâm đơn lẻ, trên thực tế bộ điều khiển chỉ tập trung về mặt logic; thường nó được triển khai trên nhiều máy chủ mang lại hiệu năng mở rộng phối hợp và tính sẵn sàng (availability) cao.

- **Mạng có thể lập trình.** Mạng được lập trình thông qua các ứng dụng điều khiển mạng chạy trong mặt phẳng điều khiển. Các ứng dụng này là “bộ não” của mặt phẳng điều khiển SDN, dùng các API do bộ điều khiển SDN cung cấp để chỉ định và điều khiển mặt phẳng dữ liệu trong thiết bị mạng. Ví dụ, một ứng dụng điều khiển mạng định tuyến có thể xác định các đường đi đầu-cuối giữa nguồn và đích (ví dụ bằng cách chạy thuật toán Dijkstra dùng thông tin trạng thái nút và trạng thái liên kết mà bộ điều khiển SDN duy trì). Một ứng dụng mạng khác có thể thực hiện kiểm soát truy cập (access control), tức xác định gói tin nào bị chặn tại bộ chuyển mạch, như ví dụ thứ ba ở Mục 4.4.3. Một ứng dụng nữa có thể cho các bộ chuyển mạch chuyển tiếp gói tin theo cách thực hiện cân bằng tải máy chủ (server load balancing) (ví dụ thứ hai ở Mục 4.4.3).

Từ thảo luận này, ta thấy SDN biểu thị sự “tách rời” đáng kể chức năng mạng — các bộ chuyển mạch mặt phẳng dữ liệu, bộ điều khiển SDN và ứng dụng điều khiển mạng là các thực thể riêng, mỗi bên có thể do nhà cung cấp và tổ chức khác nhau cung cấp. Điều này tương phản với mô hình trước SDN, trong đó bộ chuyển mạch/Router (cùng phần mềm mặt phẳng điều khiển nhúng và hiện thực giao thức) là khối nguyên khối, tích hợp theo chiều dọc và do một nhà cung cấp bán. Sự tách rời chức năng mạng trong SDN đã được ví với tiến trình trước đó từ máy tính mainframe (phần cứng, phần mềm hệ thống và ứng dụng do một nhà cung cấp) sang máy tính cá nhân (với phần cứng, hệ điều hành và ứng dụng tách riêng). Việc tách phần cứng máy tính, phần mềm hệ thống và ứng dụng đã dẫn tới hệ sinh thái mở phong phú, thúc đẩy đổi mới ở cả ba lĩnh vực; một hy vọng với SDN là nó sẽ tiếp tục thúc đẩy và cho phép đổi mới phong phú như vậy. Với hiểu biết về kiến trúc SDN trong Hình 5.14, nhiều câu hỏi tự nhiên nảy sinh. Bảng luồng thực sự được tính ở đâu và như thế nào? Các bảng này được cập nhật thế nào để phản ứng sự kiện tại thiết bị do SDN điều khiển (ví dụ liên kết gắn kèm lên/xuống)? Và các mục bảng luồng tại nhiều bộ chuyển mạch được phối hợp sao để có chức năng toàn mạng điều phối và nhất quán (ví dụ đường đi đầu-cuối chuyển tiếp gói tin từ nguồn tới đích, hoặc tường lửa phân tán phối hợp)? Vai trò của mặt phẳng điều khiển SDN là cung cấp những khả năng này và nhiều khả năng khác. Định tuyến; ứng dụng điều khiển mạng

![Hình 5.14](images/fig_5_14.png)

*Hình 5.14 ♦ Các thành phần kiến trúc SDN: bộ chuyển mạch do SDN điều khiển, bộ điều khiển SDN, ứng dụng điều khiển mạng*

Nhãn trên hình: Mặt phẳng điều khiển; Mặt phẳng dữ liệu; Bộ chuyển mạch do SDN điều khiển; Kiểm soát truy cập; Bộ cân bằng tải (Load Balancer); API hướng bắc (northbound API); API hướng nam (southbound API); Bộ điều khiển SDN (hệ điều hành mạng); Định tuyến.

### 5.5.1 Mặt phẳng điều khiển SDN: Bộ điều khiển SDN và ứng dụng điều khiển mạng SDN

Hãy bắt đầu thảo luận mặt phẳng điều khiển SDN ở mức trừu tượng, bằng cách xem xét các khả năng tổng quát mà mặt phẳng điều khiển phải cung cấp. Như ta sẽ thấy, cách tiếp cận trừu tượng, “từ nguyên lý” này sẽ dẫn ta tới kiến trúc tổng thể phản ánh cách mặt phẳng điều khiển SDN đã được hiện thực trên thực tế. Như đã nói, mặt phẳng điều khiển SDN chia rộng thành hai thành phần — bộ điều khiển SDN và các ứng dụng điều khiển mạng SDN. Hãy khám phá bộ điều khiển trước. Nhiều bộ điều khiển SDN đã được phát triển kể từ bộ điều khiển SDN sớm nhất [Gude 2008]; xem [Kreutz 2015] để có khảo sát rất đầy đủ. Hình 5.15 cho góc nhìn chi tiết hơn về một bộ điều khiển SDN tổng quát. Chức năng của bộ điều khiển có thể được tổ chức rộng thành ba tầng. Hãy xem các tầng này theo cách hiếm khi dùng — từ dưới lên:

- **Một tầng truyền thông:** giao tiếp giữa bộ điều khiển SDN và thiết bị mạng được điều khiển. Rõ ràng, nếu bộ điều khiển SDN sẽ điều khiển hoạt động của bộ chuyển mạch, máy chủ hoặc thiết bị khác hỗ trợ SDN ở xa, cần một giao thức để truyền thông tin giữa bộ điều khiển và thiết bị đó. Ngoài ra, thiết bị phải có thể báo các sự kiện quan sát cục bộ cho bộ điều khiển (ví dụ thông điệp báo liên kết gắn kèm lên hoặc xuống, thiết bị vừa gia nhập mạng, hoặc heartbeat báo thiết bị đang hoạt động). Các sự kiện này cung cấp cho bộ điều khiển SDN góc nhìn trạng thái mạng cập nhật. Giao thức này tạo tầng thấp nhất trong kiến trúc bộ điều khiển, như Hình 5.15. Giao tiếp giữa bộ điều khiển và thiết bị được điều khiển đi qua cái được gọi là giao diện hướng nam (southbound interface) của bộ điều khiển. Ở Mục 5.5.2, ta sẽ học OpenFlow — một giao thức cụ thể cung cấp chức năng giao tiếp này. OpenFlow được hiện thực trong hầu hết, nếu không phải tất cả, bộ điều khiển SDN.

- **Một tầng quản lý trạng thái toàn mạng.** Các quyết định điều khiển cuối cùng của mặt phẳng điều khiển SDN — ví dụ cấu hình bảng luồng trên mọi bộ chuyển mạch để đạt chuyển tiếp đầu-cuối mong muốn, hiện thực cân bằng tải, hoặc một khả năng tường lửa cụ thể — sẽ đòi hỏi bộ điều khiển có thông tin cập nhật về trạng thái máy chủ, liên kết, bộ chuyển mạch và thiết bị SDN khác của mạng. Bảng luồng của bộ chuyển mạch chứa bộ đếm mà giá trị cũng có thể hữu ích cho ứng dụng điều khiển mạng; các giá trị đó do đó phải sẵn có cho ứng dụng. Vì mục tiêu cuối của mặt phẳng điều khiển là xác định bảng luồng cho các thiết bị được điều khiển, bộ điều khiển cũng có thể giữ bản sao các bảng này. Các mảnh thông tin này đều là ví dụ của “trạng thái” toàn mạng do bộ điều khiển SDN duy trì.

- **Giao diện tới tầng ứng dụng điều khiển mạng.** Bộ điều khiển tương tác với ứng dụng điều khiển mạng qua giao diện hướng bắc (northbound interface) của nó. API

này cho phép ứng dụng điều khiển mạng đọc/ghi trạng thái mạng và bảng luồng trong tầng quản lý trạng thái. Ứng dụng có thể đăng ký được thông báo khi xảy ra sự kiện đổi trạng thái, để phản ứng với thông báo sự kiện mạng gửi từ thiết bị do SDN điều khiển. Có thể cung cấp nhiều loại API; ta sẽ thấy hai bộ điều khiển SDN phổ biến giao tiếp với ứng dụng qua giao diện yêu cầu–phản hồi REST [Fielding 2000].

Ta đã lưu ý nhiều lần rằng bộ điều khiển SDN có thể được coi là “tập trung về mặt logic”, tức bộ điều khiển có thể được nhìn từ bên ngoài (ví dụ từ góc nhìn thiết bị do SDN điều khiển và ứng dụng điều khiển mạng bên ngoài) Định tuyến; Kiểm soát truy cập; Bộ cân bằng tải

![Hình 5.15](images/fig_5_15.png)

*Hình 5.15 ♦ Các thành phần của một bộ điều khiển SDN*

Nhãn trên hình: Định tuyến; Kiểm soát truy cập; Bộ cân bằng tải; Giao diện, trừu tượng hóa cho ứng dụng điều khiển mạng; Đồ thị mạng; API RESTful; Intent; Truyền thông tới/từ thiết bị được điều khiển; Quản lý trạng thái phân tán, bền vững toàn mạng; Thông tin trạng thái liên kết; Thông tin máy chủ; Thông tin bộ chuyển mạch; Thống kê; Bảng luồng; OpenFlow; SNMP; Bộ điều khiển SDN; API hướng bắc; API hướng nam.

như một dịch vụ nguyên khối duy nhất. Tuy nhiên, các dịch vụ này và cơ sở dữ liệu lưu thông tin trạng thái trong thực tế được hiện thực bởi một tập máy chủ phân tán vì khả năng chịu lỗi (fault tolerance), tính sẵn sàng cao, hoặc vì hiệu năng. Với chức năng bộ điều khiển do một tập máy chủ hiện thực, ngữ nghĩa của các thao tác nội bộ bộ điều khiển (ví dụ duy trì thứ tự thời gian logic của sự kiện, nhất quán, đồng thuận, v.v.) phải được xem xét [Panda 2013]. Các mối quan tâm này phổ biến trong nhiều hệ phân tán; xem [Lamport 1989, Lampson 1996] cho lời giải thanh lịch. Các bộ điều khiển hiện đại như OpenDaylight [OpenDaylight 2020] và ONOS [ONOS 2020] (xem hộp bên) đặt trọng tâm lớn vào kiến trúc bộ điều khiển tập trung về mặt logic nhưng phân tán về mặt vật lý, cung cấp dịch vụ mở rộng và tính sẵn sàng cao cho cả thiết bị được điều khiển lẫn ứng dụng điều khiển mạng. Kiến trúc trong Hình 5.15 gần giống kiến trúc bộ điều khiển NOX đề xuất ban đầu năm 2008 [Gude 2008], cũng như OpenDaylight [OpenDaylight 2020] và ONOS [ONOS 2020] ngày nay (xem hộp bên). Ta sẽ xem ví dụ hoạt động bộ điều khiển ở Mục 5.5.3. Trước hết, hãy xem giao thức OpenFlow, giao thức sớm nhất và hiện là một trong số vài giao thức có thể dùng giữa bộ điều khiển SDN và thiết bị được điều khiển, nằm ở tầng truyền thông của bộ điều khiển.

### 5.5.2 Giao thức OpenFlow

Giao thức OpenFlow [OpenFlow 2009, ONF 2020] hoạt động giữa bộ điều khiển SDN và bộ chuyển mạch hoặc thiết bị khác do SDN điều khiển, hiện thực API OpenFlow mà ta đã học ở Mục 4.4. Giao thức OpenFlow chạy trên TCP, với số cổng mặc định 6653. Trong các thông điệp quan trọng từ bộ điều khiển tới bộ chuyển mạch được điều khiển có:

- **Configuration.** Thông điệp này cho phép bộ điều khiển truy vấn và đặt tham số cấu hình của bộ chuyển mạch.

- **Modify-State.** Thông điệp này do bộ điều khiển dùng để thêm/xóa hoặc sửa mục trong bảng luồng của bộ chuyển mạch, và đặt thuộc tính cổng bộ chuyển mạch.

- **Read-State.** Thông điệp này do bộ điều khiển dùng để thu thập thống kê và giá trị bộ đếm từ bảng luồng và cổng của bộ chuyển mạch.

- **Send-Packet.** Thông điệp này do bộ điều khiển dùng để gửi một gói tin cụ thể ra cổng chỉ định tại bộ chuyển mạch được điều khiển. Bản thân thông điệp chứa gói tin cần gửi trong tải trọng dữ liệu (payload).

Trong các thông điệp từ bộ chuyển mạch do SDN điều khiển tới bộ điều khiển có:

- **Flow-Removed.** Thông điệp này báo bộ điều khiển một mục bảng luồng đã bị xóa, ví dụ do hết thời gian chờ hoặc do thông điệp modify-state nhận được.

- **Port-status.** Thông điệp này do bộ chuyển mạch dùng để báo bộ điều khiển thay đổi trạng thái cổng.

- **Packet-in.** Nhớ lại từ Mục 4.4 rằng gói tin tới cổng bộ chuyển mạch và không khớp mục bảng luồng nào được gửi tới bộ điều khiển để xử lý thêm. Gói tin đã khớp cũng có thể được gửi tới bộ điều khiển, như một hành động thực hiện khi khớp. Thông điệp packet-in dùng để gửi các gói tin đó tới bộ điều khiển.

Các thông điệp OpenFlow bổ sung được định nghĩa trong [OpenFlow 2009, ONF 2020].

> **MẠNG TOÀN CẦU ĐỊNH NGHĨA BẰNG PHẦN MỀM CỦA GOOGLE (GOOGLE'S SOFTWARE-DEFINED GLOBAL NETWORK)**
>
> Nhớ lại từ nghiên cứu tình huống ở Mục 2.6: Google triển khai mạng WAN chuyên dụng nối các trung tâm dữ liệu và cụm máy chủ (tại IXP và ISP). Mạng này, gọi là B4, có mặt phẳng điều khiển SDN do Google thiết kế, xây trên OpenFlow. Mạng của Google có thể vận hành liên kết WAN ở mức sử dụng gần 70% trong dài hạn (tăng hai đến ba lần so với mức sử dụng liên kết điển hình) và chia luồng ứng dụng trên nhiều đường đi theo ưu tiên ứng dụng và nhu cầu luồng hiện có [Jain 2013]. Mạng Google B4 đặc biệt phù hợp SDN: (i) Google kiểm soát mọi thiết bị từ máy chủ biên tại IXP và ISP tới Router lõi mạng; (ii) ứng dụng ngốn băng thông (bandwidth) nhất là sao chép dữ liệu quy mô lớn giữa các site, có thể nhường cho ứng dụng tương tác ưu tiên cao hơn khi tắc nghẽn tài nguyên; (iii) với chỉ vài chục trung tâm dữ liệu được nối, điều khiển tập trung là khả thi. Mạng B4 của Google dùng bộ chuyển mạch tự chế, mỗi bộ hiện thực phiên bản OpenFlow mở rộng nhẹ, với tác nhân OpenFlow cục bộ (Open Flow Agent — OFA) tương tự tinh thần tác nhân điều khiển ở Hình 5.2. Mỗi OFA kết nối tới bộ điều khiển OpenFlow (Open Flow Controller — OFC) trên máy chủ điều khiển mạng (network control server — NCS), qua mạng “ngoài băng” (out of band) riêng, tách khỏi mạng mang lưu lượng trung tâm dữ liệu giữa các trung tâm dữ liệu. OFC vì vậy cung cấp dịch vụ NCS dùng để giao tiếp với bộ chuyển mạch được điều khiển, tương tự tinh thần tầng thấp nhất trong kiến trúc SDN ở Hình 5.15. Trong B4, OFC còn thực hiện chức năng quản lý trạng thái, giữ trạng thái nút và liên kết trong cơ sở dữ liệu thông tin mạng (Network Information Base — NIB). Hiện thực OFC của Google dựa trên bộ điều khiển SDN ONIX [Koponen 2010]. Hai giao thức định tuyến, BGP (định tuyến giữa các trung tâm dữ liệu) và IS-IS (họ hàng gần OSPF, định tuyến trong trung tâm dữ liệu), được hiện thực. Paxos [Chandra 2007] dùng để chạy bản sao nóng thành phần NCS chống lỗi. Một ứng dụng điều khiển mạng kỹ thuật lưu lượng (traffic engineering), nằm logic phía trên tập máy chủ điều khiển mạng, tương tác với các máy chủ này để cấp phát băng thông toàn mạng cho nhóm luồng ứng dụng. Với B4, SDN đã bước một bước quan trọng vào mạng vận hành của nhà cung cấp mạng toàn cầu. Xem [Jain 2013; Hong 2018] để mô tả chi tiết B4.

> **Nguyên tắc trong thực tiễn (PRINCIPLES IN PRACTICE)**

### 5.5.3 Tương tác mặt phẳng dữ liệu và mặt phẳng điều khiển: Một ví dụ

Để củng cố hiểu biết về tương tác giữa bộ chuyển mạch do SDN điều khiển và bộ điều khiển SDN, hãy xem ví dụ Hình 5.16, trong đó thuật toán Dijkstra (đã học ở Mục 5.2) dùng để xác định tuyến đường ngắn nhất. Kịch bản SDN trong Hình 5.16 có hai khác biệt quan trọng so với kịch bản điều khiển từng router trước đó ở Mục 5.2.1 và 5.3, nơi thuật toán Dijkstra được hiện thực trong từng Router và cập nhật trạng thái liên kết được flood giữa mọi Router:

- Thuật toán Dijkstra chạy như ứng dụng riêng, bên ngoài các bộ chuyển mạch gói tin.

- Các bộ chuyển mạch gửi cập nhật liên kết tới bộ điều khiển SDN chứ không gửi cho nhau.

Trong ví dụ này, giả sử liên kết giữa bộ chuyển mạch s1 và s2 xuống; định tuyến đường ngắn nhất được hiện thực, do đó các quy tắc chuyển tiếp luồng vào và ra tại s1, s3 và s4 bị ảnh hưởng, nhưng hoạt động của s2

![Hình 5.16](images/fig_5_16.png)

*Hình 5.16 ♦ Kịch bản bộ điều khiển SDN: Thay đổi trạng thái liên kết*

Nhãn trên hình: Đồ thị mạng; API RESTful; Intent; Thống kê; Bảng luồng; OpenFlow; SNMP; Định tuyến trạng thái liên kết Dijkstra; s1, s2, s3, s4; Thông tin trạng thái liên kết; Thông tin máy chủ; Thông tin bộ chuyển mạch.

không đổi. Giả sử thêm OpenFlow là giao thức tầng truyền thông, và mặt phẳng điều khiển không làm chức năng nào khác ngoài định tuyến trạng thái liên kết.

1. Bộ chuyển mạch s1, gặp lỗi liên kết giữa nó và s2, báo bộ điều khiển SDN thay đổi trạng thái liên kết bằng thông điệp port-status OpenFlow.
2. Bộ điều khiển SDN nhận thông điệp OpenFlow báo thay đổi trạng thái liên kết, và báo trình quản lý trạng thái liên kết, cập nhật cơ sở dữ liệu trạng thái liên kết.
3. Ứng dụng điều khiển mạng hiện thực định tuyến trạng thái liên kết Dijkstra đã đăng ký được thông báo khi trạng thái liên kết đổi. Ứng dụng đó nhận thông báo thay đổi trạng thái liên kết.
4. Ứng dụng định tuyến trạng thái liên kết tương tác trình quản lý trạng thái liên kết để lấy trạng thái liên kết cập nhật; nó cũng có thể tham vấn thành phần khác trong tầng quản lý trạng thái. Sau đó tính đường đi có chi phí nhỏ nhất mới.
5. Ứng dụng định tuyến trạng thái liên kết rồi tương tác trình quản lý bảng luồng, xác định bảng luồng cần cập nhật.
6. Trình quản lý bảng luồng dùng giao thức OpenFlow cập nhật mục bảng luồng tại các bộ chuyển mạch bị ảnh hưởng — s1 (giờ định tuyến gói tin đích s2 qua s4), s2 (giờ bắt đầu nhận gói tin từ s1 qua bộ chuyển mạch trung gian s4), và s4 (phải chuyển tiếp gói tin từ s1 đích s2).

Ví dụ đơn giản nhưng minh họa cách mặt phẳng điều khiển SDN cung cấp dịch vụ mặt phẳng điều khiển (ở đây là định tuyến tầng mạng) trước đây được hiện thực bằng điều khiển từng router trên từng Router. Ta dễ thấy ISP hỗ trợ SDN có thể chuyển từ định tuyến đường chi phí nhỏ nhất sang cách định tuyến tinh chỉnh hơn. Thật vậy, vì bộ điều khiển có thể tùy ý tinh chỉnh bảng luồng, nó có thể hiện thực bất kỳ hình thức chuyển tiếp nào — chỉ bằng cách đổi phần mềm điều khiển ứng dụng. Sự dễ đổi này nên đối chiếu với mặt phẳng điều khiển điều khiển từng router truyền thống, nơi phải đổi phần mềm trên mọi Router (có thể do nhiều nhà cung cấp độc lập cung cấp cho ISP).

### 5.5.4 SDN: Quá khứ và tương lai

Dù quan tâm mạnh tới SDN là hiện tượng tương đối gần đây, gốc kỹ thuật của SDN, và đặc biệt sự tách mặt phẳng dữ liệu và mặt phẳng điều khiển, đi xa hơn nhiều. Năm 2004, [Feamster 2004, Lakshman 2004, RFC 3746] đều tranh luận tách mặt phẳng dữ liệu và mặt phẳng điều khiển của mạng. [van der Merwe 1998] mô tả khung điều khiển cho mạng ATM [Black 1995] với nhiều bộ điều khiển, mỗi bộ điều khiển một số bộ chuyển mạch ATM. Dự án Ethane [Casado 2007] tiên phong ý tưởng mạng gồm các bộ chuyển mạch Ethernet đơn giản theo luồng với bảng luồng khớp-cộng-hành động, bộ điều khiển tập trung quản lý cho phép luồng và định tuyến, và chuyển tiếp gói tin không khớp từ bộ chuyển mạch lên bộ điều khiển. Mạng hơn 300 bộ chuyển mạch Ethane vận hành năm 2007. Ethane nhanh chóng tiến hóa thành dự án OpenFlow, và phần còn lại (như người ta hay nói) là lịch sử! Nhiều nỗ lực nghiên cứu hướt tới kiến trúc và khả năng SDN tương lai. Như đã thấy, cuộc cách mạng SDN đang dẫn tới thay thế đột phá bộ chuyển mạch và Router nguyên khối chuyên dụng (có cả mặt phẳng dữ liệu và điều khiển) bằng phần cứng chuyển mạch hàng hóa đơn giản và mặt phẳng điều khiển phần mềm tinh vi. Khái quát hóa SDN gọi là ảo hóa chức năng mạng (network functions virtualization — NFV) (đã bàn ở Mục 4.5) cũng nhằm thay thế đột phá các hộp trung gian (middlebox) tinh vi (ví dụ hộp trung gian có phần cứng chuyên dụng và phần mềm độc quyền cho bộ nhớ đệm/dịch vụ media) bằng máy chủ hàng hóa, chuyển mạch và lưu trữ đơn giản. Một hướng nghiên cứu quan trọng khác mở rộng khái niệm SDN từ môi trường nội AS sang liên AS [Gupta 2014].

> **NGHIÊN CỨU TÌNH HUỐNG BỘ ĐIỀU KHIỂN SDN: BỘ ĐIỀU KHIỂN OPENDAYLIGHT VÀ ONOS (SDN CONTROLLER CASE STUDIES: THE OPENDAYLIGHT AND ONOS CONTROLLERS)**
>
> Những ngày đầu SDN, chỉ có một giao thức SDN (OpenFlow [McKeown 2008; OpenFlow 2009]) và một bộ điều khiển SDN (NOX [Gude 2008]). Kể đó, số bộ điều khiển SDN đặc biệt tăng [Kreutz 2015]. Một số bộ điều khiển SDN theo công ty và độc quyền, đặc biệt khi điều khiển mạng độc quyền nội bộ (ví dụ trong hoặc giữa các trung tâm dữ liệu của công ty). Nhưng còn nhiều bộ điều khiển mã nguồn mở hơn, hiện thực bằng nhiều ngôn ngữ lập trình [Erickson 2013]. Gần đây nhất, bộ điều khiển OpenDaylight [OpenDaylight 2020] và ONOS [ONOS 2020] nhận hỗ trợ ngành đáng kể. Cả hai đều mã nguồn mở và đang phát triển cùng Linux Foundation.
>
> **Bộ điều khiển OpenDaylight**
>
> Hình 5.17 trình bày góc nhìn đơn giản hóa nền tảng bộ điều khiển OpenDaylight (ODL) [OpenDaylight 2020, Eckel 2017]. Chức năng mạng cơ bản (Basic Network Functions) của ODL là trái tim bộ điều khiển, tương ứng chặt với khả năng quản lý trạng thái toàn mạng ở Hình 5.15. Tầng trừu tượng hóa dịch vụ (Service Abstraction Layer — SAL) là trung tâm thần kinh bộ điều khiển, cho phép thành phần bộ điều khiển và ứng dụng gọi dịch vụ lẫn nhau, truy cập dữ liệu cấu hình và vận hành, và đăng ký sự kiện chúng phát sinh. SAL còn cung cấp giao diện trừu tượng thống nhất cho các giao thức cụ thể giữa bộ điều khiển ODL và thiết bị được điều khiển. Các giao thức này gồm OpenFlow (đã đề cập ở Mục 4.5),

> **Nguyên tắc trong thực tiễn (PRINCIPLES IN PRACTICE)**

và giao thức quản lý mạng đơn giản (Simple Network Management Protocol — SNMP) và giao thức cấu hình mạng (Network Configuration — NETCONF), cả hai sẽ được học ở Mục 5.7. Giao thức quản lý cơ sở dữ liệu Open vSwitch (Open vSwitch Database Management Protocol — OVSDB) dùng quản lý chuyển mạch trung tâm dữ liệu, lĩnh vực ứng dụng quan trọng của công nghệ SDN. Ta sẽ giới thiệu mạng trung tâm dữ liệu ở Chương 6. Điều phối mạng (Network Orchestrations) và ứng dụng xác định cách chuyển tiếp mặt phẳng dữ liệu và dịch vụ khác, như tường lửa và cân bằng tải, được thực hiện trên thiết bị được điều khiển. ODL cung cấp hai cách ứng dụng tương tác với dịch vụ bộ điều khiển gốc (và do đó với thiết bị) và với nhau. Trong cách tiếp cận dẫn động API (API-Driven — AD-SAL), như Hình 5.17, ứng dụng giao tiếp với module bộ điều khiển qua API yêu cầu–phản hồi REST chạy trên HTTP. Bản phát hành đầu của OpenDaylight chỉ có AD-SAL. Khi ODL được dùng ngày càng nhiều cho cấu hình và quản lý mạng, các bản sau giới thiệu cách tiếp cận mô hình hóa (Model-Driven — MD-SAL). Ở đây ngôn ngữ mô hình hóa dữ liệu YANG [RFC 6020] định nghĩa mô hình dữ liệu cấu hình và trạng thái vận hành của thiết bị, giao thức và mạng. Thiết bị sau đó được cấu hình và quản lý bằng thao tác dữ liệu này qua giao thức NETCONF.

![Hình 5.17](images/fig_5_17.png)

*Hình 5.17 ♦ Góc nhìn đơn giản hóa bộ điều khiển OpenDaylight*

Nhãn trên hình: API REST/RESTCONF/NETCONF; Dịch vụ nâng cao; Chức năng mạng cơ bản; Xử lý topo; Quản lý bộ chuyển mạch; Quản lý thống kê; AAA; Khám phá thiết bị; Quản lý quy tắc chuyển tiếp; Theo dõi máy chủ; Điều phối mạng và ứng dụng; API hướng bắc; API hướng nam và giao thức; Plugin; Tầng trừu tượng hóa dịch vụ (SAL) — nhắn tin; OpenFlow | NETCONF | SNMP | OVSDB; Kỹ thuật lưu lượng; Tường lửa; Cân bằng tải; kho dữ liệu cấu hình và vận hành.

**Bộ điều khiển ONOS**

Hình 5.18 trình bày góc nhìn đơn giản hóa bộ điều khiển ONOS [ONOS 2020]. Tương tự bộ điều khiển chuẩn ở Hình 5.15, có thể xác định ba tầng trong bộ điều khiển ONOS:

- **Trừu tượng hóa và giao thức hướng bắc.** Đặc trưng riêng của ONOS là khung intent, cho phép ứng dụng yêu cầu dịch vụ mức cao (ví dụ thiết lập kết nối giữa máy chủ A và máy chủ B, hoặc ngược lại không cho máy chủ A và B giao tiếp) mà không cần biết chi tiết dịch vụ được thực hiện thế nào. Thông tin trạng thái cung cấp cho ứng dụng điều khiển mạng qua API hướng bắc đồng bộ (qua truy vấn) hoặc bất đồng bộ (qua callback listener, ví dụ khi trạng thái mạng đổi).

- **Lõi phân tán.** Trạng thái liên kết, máy chủ và thiết bị của mạng được duy trì trong lõi phân tán ONOS. ONOS triển khai như dịch vụ trên tập máy chủ nối mạng, mỗi máy chủ chạy bản sao giống hệt phần mềm ONOS; tăng số máy chủ tăng dung lượng dịch vụ. Lõi ONOS

![Hình 5.18](images/fig_5_18.png)

*Hình 5.18 ♦ Kiến trúc bộ điều khiển ONOS*

Nhãn trên hình: Intent; API REST; Máy chủ; Đường đi; Topo; Thiết bị; Liên kết; Quy tắc luồng; Thống kê; Thiết bị | Liên kết | Máy chủ | Luồng | Gói tin; OpenFlow | Netconf | OVSDB; Ứng dụng điều khiển mạng; Trừu tượng hóa và giao thức hướng bắc; Lõi phân tán ONOS; Trừu tượng hóa và giao thức hướng nam.