# 5.7 Quản trị mạng, SNMP và NETCONF/YANG

máy chủ gửi lại thông điệp ICMP báo cổng không tới được (port unreachable ICMP message) (loại 3, mã 3) về nguồn. Khi máy chủ nguồn nhận thông điệp ICMP cụ thể này, nó biết rằng không cần gửi thêm gói thăm dò (probe packet). (Chương trình Traceroute chuẩn thực tế gửi các bộ ba gói tin với cùng một TTL; vì vậy đầu ra Traceroute cung cấp ba kết quả cho mỗi TTL.) Theo cách này, máy chủ nguồn biết số lượng và danh tính các bộ định tuyến (Router) nằm giữa nó và máy chủ đích, cũng như thời gian vòng (round-trip time) giữa hai máy chủ. Lưu ý rằng chương trình khách Traceroute phải có khả năng yêu cầu hệ điều hành tạo datagram UDP với các giá trị TTL cụ thể, và cũng phải có khả năng được hệ điều hành thông báo khi các thông điệp ICMP đến. Giờ bạn đã hiểu Traceroute hoạt động thế nào, bạn có thể quay lại chơi với nó thêm. Phiên bản ICMP mới đã được định nghĩa cho IPv6 trong RFC 4443. Ngoài việc tổ chức lại các định nghĩa loại và mã ICMP hiện có, ICMPv6 còn bổ sung loại và mã mới cần cho các chức năng IPv6 mới. Chúng gồm loại “Packet Too Big” và mã lỗi “unrecognized IPv6 options”.

## 5.7 Quản trị mạng và SNMP, NETCONF/YANG

Sau khi đi tới cuối phần học về tầng mạng, chỉ còn tầng liên kết phía trước, chúng ta đã thấy rõ một mạng gồm nhiều thành phần phần cứng và phần mềm phức tạp, tương tác với nhau — từ liên kết, bộ chuyển mạch (Switch), bộ định tuyến, máy chủ và các thiết bị khác tạo nên phần vật lý của mạng, tới vô số giao thức điều khiển và phối hợp các thiết bị này. Khi hàng trăm hoặc hàng nghìn thành phần như vậy được một tổ chức gom lại thành mạng, công việc của quản trị viên mạng (network administrator) để giữ mạng “hoạt động liên tục” chắc chắn là một thách thức. Ở Mục 5.5 chúng ta thấy bộ điều khiển tập trung về mặt logic có thể hỗ trợ quá trình này trong bối cảnh SDN. Nhưng thách thức quản trị mạng (network management) đã tồn tại từ lâu trước SDN, với một tập công cụ và phương pháp quản trị mạng phong phú giúp quản trị viên giám sát, quản lý và điều khiển mạng. Chúng ta sẽ học các công cụ và kỹ thuật này trong mục này, cũng như các công cụ và kỹ thuật mới đồng tiến hóa cùng SDN. Một câu hỏi thường gặp là “Quản trị mạng là gì?” Định nghĩa một câu (dù khá dài, kiểu câu chạy) được chắt lọc tốt về quản trị mạng từ [Saydam 1996] là:

*Quản trị mạng bao gồm triển khai, tích hợp và phối hợp các yếu tố phần cứng, phần mềm và con người để giám sát, kiểm thử, thăm dò (poll), cấu hình, phân tích, đánh giá và điều khiển mạng cùng tài nguyên thành phần nhằm đáp ứng yêu cầu thời gian thực, hiệu năng vận hành và chất lượng dịch vụ (Quality of Service) với chi phí hợp lý.*

Với định nghĩa rộng như vậy, mục này chỉ đề cập các điều căn bản của quản trị mạng — kiến trúc, giao thức và dữ liệu mà quản trị viên dùng khi thực hiện nhiệm vụ. Chúng ta sẽ không đi sâu quy trình ra quyết định của quản trị viên, nơi các chủ đề như nhận diện lỗi (fault identification) [Labovitz 1997; Steinder 2002; Feamster 2005; Wu 2005; Teixeira 2006], phát hiện bất thường (anomaly detection) [Lakhina 2005; Barford 2009], thiết kế/kỹ thuật mạng để đáp ứng các Thỏa thuận mức dịch vụ (Service Level Agreements — SLA) đã ký kết [Huston 1999a], v.v. được xem xét. Tiêu điểm của chúng ta cố ý hẹp; người đọc quan tâm nên tham khảo các tài liệu đó, các tổng quan xuất sắc trong [Subramanian 2000; Schonwalder 2010; Claise 2019], và phần trình bày chi tiết hơn về quản trị mạng trên trang Web của giáo trình này.

### 5.7.1 Khung quản trị mạng

Hình 5.20 cho thấy các thành phần then chốt của quản trị mạng:

- **Máy chủ quản trị (managing server).** Máy chủ quản trị là một ứng dụng, thường có người quản trị mạng (network managers) tham gia, chạy tại trạm quản trị mạng tập trung trong trung tâm vận hành mạng (network operations center — NOC). Máy chủ quản trị là trung tâm hoạt động của quản trị mạng: nó điều phối thu thập, xử lý, phân tích và chuyển thông tin quản trị mạng cùng các lệnh. Đây là nơi khởi phát hành động để cấu hình, giám sát và điều khiển các thiết bị được quản trị của mạng. Trên thực tế, một mạng có thể có nhiều máy chủ quản trị như vậy.

- **Thiết bị được quản trị (managed device).** Thiết bị được quản trị là một mảnh thiết bị mạng (gồm cả phần mềm của nó) nằm trên mạng được quản trị. Thiết bị được quản trị có thể là máy chủ, bộ định tuyến, bộ chuyển mạch, hộp trung gian (middlebox), modem, nhiệt kế, hoặc thiết bị khác kết nối mạng. Bản thân thiết bị có nhiều thành phần có thể quản trị được (ví dụ giao diện mạng chỉ là một thành phần của máy chủ hoặc bộ định tuyến), và các tham số cấu hình cho các thành phần phần cứng và phần mềm đó (ví dụ giao thức định tuyến nội AS như OSPF).

- **Dữ liệu.** Mỗi thiết bị được quản trị có dữ liệu, còn gọi là “trạng thái” (state), gắn với nó. Có nhiều loại dữ liệu khác nhau. *Dữ liệu cấu hình* là thông tin thiết bị do quản trị viên mạng cấu hình tường minh, ví dụ địa chỉ IP do quản trị viên gán/cấu hình hoặc tốc độ giao diện của thiết bị. *Dữ liệu vận hành* là thông tin thiết bị thu thập khi hoạt động, ví dụ danh sách láng giềng trực tiếp trong giao thức OSPF. *Thống kê thiết bị* là các chỉ báo trạng thái và bộ đếm được cập nhật khi thiết bị vận hành (ví dụ số gói tin bị loại tại một giao diện, hoặc tốc độ quạt làm mát của thiết bị). Quản trị viên mạng có thể truy vấn dữ liệu thiết bị từ xa, và trong một số trường hợp điều khiển thiết bị từ xa bằng cách ghi các giá trị dữ liệu thiết bị, như sẽ thảo luận bên dưới. Như Hình 5.17 đã cho thấy, máy chủ quản trị cũng duy trì bản sao riêng của dữ liệu cấu hình, vận hành và thống kê từ các thiết bị được quản trị, cùng dữ liệu toàn mạng (ví dụ topology mạng).

- **Tác nhân quản trị mạng (network management agent).** Tác nhân quản trị mạng là tiến trình phần mềm chạy trên thiết bị được quản trị, giao tiếp với máy chủ quản trị, thực hiện hành động cục bộ tại thiết bị được quản trị theo lệnh và điều khiển của máy chủ quản trị. Tác nhân quản trị mạng tương tự tác nhân định tuyến mà chúng ta thấy ở Hình 5.2.

- **Giao thức quản trị mạng (network management protocol).** Thành phần cuối của khung quản trị mạng là giao thức quản trị mạng. Giao thức này chạy giữa máy chủ quản trị và các thiết bị được quản trị, cho phép máy chủ quản trị truy vấn trạng thái thiết bị được quản trị và thực hiện hành động tại các thiết bị đó thông qua các tác nhân của chúng. Tác nhân có thể dùng giao thức quản trị mạng để báo máy chủ quản trị về các sự kiện bất thường (ví dụ hỏng thành phần hoặc vi phạm ngưỡng hiệu năng). Cần lưu ý quan trọng rằng giao thức quản trị mạng bản thân nó không quản trị mạng. Thay vào đó, nó cung cấp khả năng mà người quản trị mạng có thể dùng để quản trị (“giám sát, kiểm thử, thăm dò, cấu hình, phân tích, đánh giá và điều khiển”) mạng. Đây là một điểm tinh tế nhưng quan trọng.

![Hình 5.20](images/fig_5_20.png)

*Hình 5.20 ♦ Các thành phần của quản trị mạng*

Nhãn trên hình: Agent; Device data; Managing server/controller; Managed device; Controller-to-device protocol; Khóa: Managed device; Network managers; config. and operational data store.

Trên thực tế, có ba cách thường dùng để nhà vận hành mạng quản trị mạng, dùng các thành phần mô tả ở trên:

- **CLI.** Người vận hành mạng có thể phát trực tiếp lệnh Giao diện dòng lệnh (Command Line Interface — CLI) tới thiết bị. Các lệnh này có thể được gõ trực tiếp trên bàn điều khiển thiết bị được quản trị (nếu người vận hành có mặt vật lý tại thiết bị), hoặc qua kết nối Telnet hoặc secure shell (SSH), có thể thông qua kịch bản (scripting), giữa máy chủ quản trị/bộ điều khiển và thiết bị được quản trị. Lệnh CLI phụ thuộc nhà cung cấp và thiết bị, và có thể khá khó hiểu. Trong khi các “phù thủy” mạng dày dạn kinh nghiệm có thể dùng CLI để cấu hình thiết bị mạng hoàn hảo, việc dùng CLI dễ mắc lỗi và khó tự động hóa hoặc mở rộng hiệu quả cho mạng lớn. Thiết bị mạng hướng người tiêu dùng, như bộ định tuyến không dây gia đình của bạn, có thể cung cấp menu quản trị mà bạn (người quản trị mạng!) truy cập qua HTTP để cấu hình thiết bị đó. Cách này có thể hoạt động tốt với thiết bị đơn, đơn giản và ít lỗi hơn CLI, nhưng cũng không mở rộng được cho mạng cỡ lớn.

- **SNMP/MIB.** Với cách tiếp cận này, người vận hành mạng có thể truy vấn/đặt dữ liệu nằm trong các đối tượng Cơ sở thông tin quản trị (Management Information Base — MIB) bằng Giao thức quản trị mạng đơn giản (Simple Network Management Protocol — SNMP). Một số MIB phụ thuộc thiết bị và nhà cung cấp, trong khi MIB khác (ví dụ số datagram IP bị loại tại bộ định tuyến do lỗi trong tiêu đề gói tin (header) datagram IP, hoặc số phân đoạn (Segment) UDP nhận tại máy chủ) độc lập thiết bị, cung cấp trừu tượng hóa và tính tổng quát. Người vận hành mạng thường dùng cách này để truy vấn và giám sát trạng thái vận hành cùng thống kê thiết bị, rồi dùng CLI để chủ động điều khiển/cấu hình thiết bị. Chúng ta lưu ý quan trọng rằng cả hai cách tiếp cận đều quản trị từng thiết bị riêng lẻ. Chúng ta sẽ học SNMP và MIB, đã dùng từ cuối thập niên 1980, ở Mục 5.7.2 bên dưới. Hội thảo quản trị mạng do Internet Architecture Board triệu tập năm 2002 [RFC 3535] ghi nhận không chỉ giá trị của cách SNMP/MIB để giám sát thiết bị mà còn những hạn chế của nó, đặc biệt về cấu hình thiết bị và quản trị mạng ở quy mô lớn. Điều này dẫn tới cách tiếp cận mới nhất cho quản trị mạng, dùng NETCONF và YANG.

- **NETCONF/YANG.** Cách NETCONF/YANG có góc nhìn trừu tượng hơn, toàn mạng và toàn diện hơn về quản trị mạng, với nhấn mạnh mạnh hơn nhiều vào quản lý cấu hình, gồm chỉ rõ ràng buộc đúng đắn và cung cấp thao tác quản trị nguyên tử (atomic) trên nhiều thiết bị được điều khiển. YANG [RFC 6020] là ngôn ngữ mô hình hóa dữ liệu dùng để mô hình hóa dữ liệu cấu hình và vận hành. Giao thức NETCONF [RFC 6241] dùng để truyền các hành động và dữ liệu tương thích YANG tới/từ/giữa các thiết bị từ xa. Chúng ta đã gặp ngắn NETCONF và YANG trong nghiên cứu tình huống bộ điều khiển OpenDaylight ở Hình 5.17 và sẽ học chúng ở Mục 5.7.3 bên dưới.

### 5.7.2 Giao thức quản trị mạng đơn giản (SNMP) và Cơ sở thông tin quản trị (MIB)

Giao thức quản trị mạng đơn giản phiên bản 3 (SNMPv3) [RFC 3410] là giao thức tầng ứng dụng dùng để chuyển thông điệp điều khiển và thông tin quản trị mạng giữa máy chủ quản trị và tác nhân (agent) thực thi thay mặt máy chủ quản trị đó. Cách dùng SNMP phổ biến nhất là chế độ yêu cầu–phản hồi (request-response), trong đó máy chủ quản trị SNMP gửi yêu cầu tới tác nhân SNMP; tác nhân nhận yêu cầu, thực hiện một số hành động và gửi phản hồi cho yêu cầu. Thường thì yêu cầu dùng để truy vấn (lấy) hoặc sửa đổi (đặt) giá trị đối tượng MIB gắn với thiết bị được quản trị. Cách dùng SNMP phổ biến thứ hai là tác nhân gửi thông điệp không được yêu cầu, gọi là thông điệp trap, tới máy chủ quản trị. Thông điệp trap dùng để báo máy chủ quản trị về tình huống bất thường (ví dụ giao diện liên kết lên hoặc xuống) đã dẫn tới thay đổi giá trị đối tượng MIB.

Đối tượng MIB được chỉ định bằng ngôn ngữ mô tả dữ liệu gọi là SMI (Structure of Management Information — Cấu trúc thông tin quản trị) [RFC 2578; RFC 2579; RFC 2580], một thành phần của khung quản trị mạng đặt tên khá lạ mà tên không gợi chức năng của nó. Ngôn ngữ định nghĩa hình thức được dùng để đảm bảo cú pháp và ngữ nghĩa dữ liệu quản trị mạng được định nghĩa rõ và không mơ hồ. Các đối tượng MIB liên quan được gom vào các module MIB. Tính tới cuối 2019, có hơn 400 RFC liên quan MIB và số module MIB riêng của nhà cung cấp lớn hơn nhiều.

SNMPv3 định nghĩa bảy loại thông điệp, gọi chung là đơn vị dữ liệu giao thức (protocol data unit — PDU), như Bảng 5.2 và mô tả bên dưới. Định dạng PDU được cho ở Hình 5.21.

- Các PDU GetRequest, GetNextRequest và GetBulkRequest đều được gửi từ máy chủ quản trị tới tác nhân để yêu cầu giá trị của một hoặc nhiều đối tượng MIB tại thiết bị được quản trị của tác nhân. Các đối tượng MIB cần lấy giá trị được chỉ định trong phần ràng buộc biến (variable binding) của PDU. GetRequest, GetNextRequest và GetBulkRequest khác nhau về độ chi tiết yêu cầu dữ liệu. GetRequest có thể yêu cầu một tập tùy ý giá trị MIB; nhiều GetNextRequest có thể dùng để duyệt tuần tự một danh sách hoặc bảng đối tượng MIB; GetBulkRequest cho phép trả về một khối dữ liệu lớn, tránh chi phí nếu phải gửi nhiều thông điệp GetRequest hoặc GetNextRequest. Trong cả ba trường hợp, tác nhân phản hồi bằng PDU Response chứa mã định danh đối tượng và giá trị tương ứng.

- PDU SetRequest do máy chủ quản trị dùng để đặt giá trị của một hoặc nhiều đối tượng MIB trên thiết bị được quản trị. Tác nhân trả lời bằng PDU Response với trạng thái lỗi “noError” để xác nhận giá trị đã thực sự được đặt.

- PDU InformRequest do máy chủ quản trị dùng để thông báo cho một máy chủ quản trị khác về thông tin MIB nằm ngoài phạm vi truy cập của máy chủ nhận.

- PDU Response thường được gửi từ thiết bị được quản trị tới máy chủ quản trị để đáp ứng thông điệp yêu cầu từ máy chủ đó, trả về thông tin được yêu cầu.

- Loại PDU SNMPv3 cuối cùng là thông điệp trap. Thông điệp trap được sinh không đồng bộ; tức chúng không sinh ra để đáp ứng yêu cầu nhận được mà đáp ứng một sự kiện mà máy chủ quản trị cần được thông báo. RFC 3418 định nghĩa các loại trap đã biết gồm khởi động lạnh hoặc ấm (cold or warm start) của thiết bị, liên kết lên hoặc xuống, mất láng giềng, hoặc sự kiện lỗi xác thực. Yêu cầu trap nhận được không bắt buộc phải có phản hồi từ máy chủ quản trị.

**Bảng 5.2 ♦ Các loại PDU SNMPv3**

| Loại PDU SNMPv3 | Người gửi–người nhận | Mô tả |
| :--- | :--- | :--- |
| GetRequest | manager-to-agent | lấy giá trị của một hoặc nhiều thực thể đối tượng MIB |
| GetNextRequest | manager-to-agent | lấy giá trị của thực thể đối tượng MIB kế tiếp trong danh sách hoặc bảng |
| GetBulkRequest | manager-to-agent | lấy giá trị trong khối dữ liệu lớn, ví dụ giá trị trong bảng lớn |
| InformRequest | manager-to-manager | báo thực thể quản trị từ xa về giá trị MIB nằm ngoài tầm truy cập của nó |
| SetRequest | manager-to-agent | đặt giá trị của một hoặc nhiều thực thể đối tượng MIB |
| Response | agent-to-manager hoặc manager-to-manager | sinh ra đáp ứng GetRequest, GetNextRequest, GetBulkRequest, SetRequest PDU, hoặc InformRequest |
| SNMPv2-Trap | agent-to-manager | báo manager về sự kiện bất thường |

![Hình 5.21](images/fig_5_21.png)

*Hình 5.21 ♦ Định dạng PDU SNMP*

Nhãn trên hình: PDU type (0–3); Request Id; Error Status (0–5); Error Index; Name; Value; PDU Type (4); Enterprise; Agent Addr; Trap Type (0–7); Specific code; Time stamp; Get/set header; Trap header; Trap information; SNMP PDU; Variables to get/set.

Với tính chất yêu cầu–phản hồi của SNMP, đáng lưu ý ở đây rằng dù PDU SNMP có thể mang qua nhiều giao thức vận chuyển khác nhau, PDU SNMP thường được mang trong tải trọng dữ liệu (payload) của một datagram UDP. Quả thật, RFC 3417 nêu UDP là “ánh xạ vận chuyển ưu tiên” (“the preferred transport mapping”). Tuy nhiên, vì UDP là giao thức vận chuyển không đáng tin, không có đảm bảo yêu cầu hoặc phản hồi của nó sẽ đến đích dự định. Trường request ID của PDU (xem Hình 5.21) do máy chủ quản trị dùng để đánh số yêu cầu gửi tới tác nhân; phản hồi của tác nhân lấy request ID từ yêu cầu nhận được. Vì vậy, trường request ID có thể do máy chủ quản trị dùng để phát hiện yêu cầu hoặc phản hồi bị mất. Việc máy chủ quản trị có gửi lại yêu cầu hay không nếu không nhận phản hồi tương ứng sau một khoảng thời gian nhất định là do máy chủ quản trị quyết định. Cụ thể, chuẩn SNMP không bắt buộc quy trình cụ thể nào cho việc gửi lại, hay thậm chí có gửi lại hay không ngay từ đầu. Nó chỉ yêu cầu máy chủ quản trị “cần hành xử có trách nhiệm về tần suất và thời lượng gửi lại.” Điều này tất nhiên khiến ta tự hỏi một giao thức “có trách nhiệm” nên hành xử thế nào!

SNMP đã tiến hóa qua ba phiên bản. Những người thiết kế SNMPv3 đã nói rằng “SNMPv3 có thể được xem như SNMPv2 với các khả năng bảo mật và quản trị bổ sung” [RFC 3410]. Chắc chắn có thay đổi trong SNMPv3 so với SNMPv2, nhưng không ở đâu những thay đổi đó rõ rệt hơn trong lĩnh vực quản trị và bảo mật. Vai trò trung tâm của bảo mật trong SNMPv3 đặc biệt quan trọng, vì thiếu bảo mật đầy đủ khiến SNMP chủ yếu được dùng để giám sát thay vì điều khiển (ví dụ SetRequest hiếm khi được dùng trong SNMPv1). Một lần nữa, ta thấy bảo mật — chủ đề chúng ta sẽ học chi tiết ở Chương 8 — là mối quan tâm then chốt, nhưng một lần nữa là mối quan tâm có lẽ được nhận ra hơi muộn và chỉ sau đó mới được “gắn thêm.”

#### Cơ sở thông tin quản trị (MIB)

Chúng ta đã học trước đó rằng dữ liệu trạng thái vận hành của thiết bị được quản trị (và ở mức độ nào đó dữ liệu cấu hình) trong cách tiếp cận SNMP/MIB tới quản trị mạng được biểu diễn dưới dạng các đối tượng được gom vào một MIB cho thiết bị đó. Một đối tượng MIB có thể là bộ đếm, ví dụ số datagram IP bị loại tại bộ định tuyến do lỗi trong tiêu đề gói tin datagram IP; hoặc số lỗi carrier sense trên thẻ giao diện Ethernet; thông tin mô tả như phiên bản phần mềm chạy trên máy chủ DNS; thông tin trạng thái như thiết bị cụ thể có hoạt động đúng không; hoặc thông tin đặc thù giao thức như đường định tuyến tới một đích. Các đối tượng MIB liên quan được gom vào các module MIB. Có hơn 400 module MIB được định nghĩa trong các RFC IETF khác nhau; còn nhiều MIB đặc thù thiết bị và nhà cung cấp hơn nữa. [RFC 4293] chỉ định module MIB định nghĩa các đối tượng được quản trị (gồm ipSystemStatsInDelivers) để quản trị các hiện thực Giao thức Internet (IP) và Giao thức Thông điệp Điều khiển Internet (ICMP) kèm theo. [RFC 4022] chỉ định module MIB cho TCP, và [RFC 4113] chỉ định module MIB cho UDP.

Dù đọc các RFC liên quan MIB khá nhàm chán và khô khan, vẫn có ích (tức giống như ăn rau, “tốt cho bạn”) khi xem xét ví dụ một đối tượng MIB. Định nghĩa kiểu đối tượng ipSystemStatsInDelivers từ [RFC 4293] định nghĩa một bộ đếm chỉ đọc 32 bit theo dõi số datagram IP đã nhận tại thiết bị được quản trị và được chuyển giao thành công tới giao thức tầng trên của IP. Trong ví dụ bên dưới, Counter32 là một trong các kiểu dữ liệu cơ bản định nghĩa trong SMI.

```
ipSystemStatsInDelivers OBJECT-TYPE
    SYNTAX Counter32
    MAX-ACCESS read-only
    STATUS current
    DESCRIPTION
        "The total number of datagrams successfully delivered to IP
        user-protocols (including ICMP).

        When tracking interface statistics, the counter of the interface
        to which these datagrams were addressed is incremented.  This
        interface might not be the same as the input interface for some
        of the datagrams.

        Discontinuities in the value of this counter can occur at
        re-initialization of the management system, and at other times
        as indicated by the value of ipSystemStatsDiscontinuityTime."
    ::= { ipSystemStatsEntry 18 }
```

### 5.7.3 Giao thức Cấu hình Mạng (NETCONF) và YANG

Giao thức NETCONF hoạt động giữa máy chủ quản trị và các thiết bị mạng được quản trị, cung cấp nhắn tin để (i) lấy, đặt và sửa đổi dữ liệu cấu hình tại thiết bị được quản trị; (ii) truy vấn dữ liệu vận hành và thống kê tại thiết bị được quản trị; và (iii) đăng ký các thông báo do thiết bị được quản trị sinh ra. Máy chủ quản trị chủ động điều khiển thiết bị được quản trị bằng cách gửi cấu hình, được chỉ định trong tài liệu XML có cấu trúc, và kích hoạt một cấu hình tại thiết bị được quản trị. NETCONF dùng mô hình lời gọi thủ tục từ xa (remote procedure call — RPC), trong đó thông điệp giao thức cũng được mã hóa bằng XML và trao đổi giữa máy chủ quản trị và thiết bị được quản trị qua phiên hướng kết nối, bảo mật như giao thức TLS (Transport Layer Security) (thảo luận ở Chương 8) trên TCP.

Hình 5.22 cho một ví dụ phiên NETCONF. Đầu tiên, máy chủ quản trị thiết lập kết nối bảo mật tới thiết bị được quản trị. (Theo thuật ngữ NETCONF, máy chủ quản trị thực ra được gọi là “client” và thiết bị được quản trị là “server”, vì máy chủ quản trị thiết lập kết nối tới thiết bị được quản trị. Nhưng ở đây chúng ta bỏ qua điều đó để nhất quán với thuật ngữ server/client quản trị mạng lâu đời hơn trong Hình 5.20.) Sau khi kết nối bảo mật được thiết lập, máy chủ quản trị và thiết bị được quản trị trao đổi thông điệp `<hello>`, khai báo “khả năng” (capabilities) của chúng — chức năng NETCONF bổ sung cho đặc tả NETCONF cơ sở trong [RFC 6241]. Tương tác giữa máy chủ quản trị và thiết bị được quản trị có dạng lời gọi thủ tục từ xa, dùng thông điệp `<rpc>` và `<rpc-response>`. Các thông điệp này dùng để lấy, đặt, truy vấn và sửa đổi cấu hình thiết bị, dữ liệu vận hành và thống kê, và để đăng ký thông báo thiết bị. Bản thân thông báo thiết bị được gửi chủ động từ thiết bị được quản trị tới máy chủ quản trị bằng thông điệp NETCONF `<notification>`. Phiên được đóng bằng thông điệp `<close-session>`.

![Hình 5.22](images/fig_5_22.png)

*Hình 5.22 ♦ Phiên NETCONF giữa máy chủ quản trị/bộ điều khiển và thiết bị được quản trị*

Nhãn trên hình: Session initiation, capabilities exchange: `<hello>`; Session close: `<close-session>`; `<rpc>`; `<rpc-reply>`; `<notification>`; Agent; Device data; Managing server/controller; config. and operational data store.

Bảng 5.3 liệt kê một số thao tác NETCONF quan trọng mà máy chủ quản trị có thể thực hiện tại thiết bị được quản trị. Như với SNMP, ta thấy các thao tác để lấy dữ liệu trạng thái vận hành (`<get>`), và cho thông báo sự kiện. Tuy nhiên, các thao tác `<get-config>`, `<edit-config>`, `<lock>` và `<unlock>` thể hiện nhấn mạnh đặc biệt của NETCONF vào cấu hình thiết bị. Dùng các thao tác cơ sở trong Bảng 5.3, cũng có thể tạo một tập giao dịch quản trị mạng tinh vi hơn hoàn thành nguyên tử (tức như một nhóm) và thành công trên một tập thiết bị, hoặc được đảo ngược hoàn toàn và để thiết bị ở trạng thái trước giao dịch. Các giao dịch đa thiết bị như vậy — “cho phép người vận hành tập trung vào cấu hình của mạng như một thể thống nhất thay vì từng thiết bị riêng lẻ” — là yêu cầu quan trọng của nhà vận hành trong [RFC 3535]. Mô tả đầy đủ NETCONF vượt phạm vi ở đây; [RFC 6241, RFC 5277, Claise 2019; Schonwalder 2010] cung cấp phạm vi sâu hơn. Nhưng vì đây là lần đầu ta thấy thông điệp giao thức được định dạng dưới dạng tài liệu XML (thay vì thông điệp truyền thống với trường tiêu đề và phần thân, ví dụ như Hình 5.21 với định dạng PDU SNMP), hãy kết thúc phần học ngắn về NETCONF bằng hai ví dụ.

**Bảng 5.3 ♦ Một số thao tác NETCONF được chọn**

| Thao tác NETCONF | Mô tả |
| :--- | :--- |
| `<get-config>` | Lấy toàn bộ hoặc một phần của một cấu hình cho trước. Thiết bị có thể có nhiều cấu hình. Luôn có cấu hình running mô tả cấu hình hiện tại (đang chạy) của thiết bị. |
| `<get>` | Lấy toàn bộ hoặc một phần cả dữ liệu trạng thái cấu hình và trạng thái vận hành. |
| `<edit-config>` | Thay đổi toàn bộ hoặc một phần cấu hình chỉ định tại thiết bị được quản trị. Nếu chỉ định running, cấu hình hiện tại (đang chạy) của thiết bị sẽ được thay đổi. Nếu thiết bị được quản trị đáp ứng được yêu cầu, `<rpc-reply>` được gửi chứa phần tử `<ok>`; nếu không phản hồi `<rpc-error>` được trả về. Khi lỗi, trạng thái cấu hình thiết bị có thể được rollback về trạng thái trước đó. |
| `<lock>`, `<unlock>` | Thao tác `<lock>` (`<unlock>`) cho phép máy chủ quản trị khóa (mở khóa) toàn bộ hệ thống kho dữ liệu cấu hình (configuration datastore) của thiết bị được quản trị. Khóa dự định ngắn hạn và cho phép client thay đổi mà không lo tương tác với lệnh NETCONF, SNMP hoặc CLI khác từ nguồn khác. |
| `<create-subscription>`, `<notification>` | Thao tác này khởi tạo đăng ký thông báo sự kiện sẽ gửi `<notification>` sự kiện bất đồng bộ cho các sự kiện quan tâm được chỉ định từ thiết bị được quản trị tới máy chủ quản trị, cho đến khi đăng ký bị chấm dứt. |

Trong ví dụ đầu, tài liệu XML gửi từ máy chủ quản trị tới thiết bị được quản trị là lệnh NETCONF `<get>` yêu cầu toàn bộ dữ liệu cấu hình

và vận hành. Với lệnh này, máy chủ có thể tìm hiểu cấu hình của thiết bị.

```
01 <?xml version="1.0" encoding="UTF-8"?>
02 <rpc message-id="101"
03 xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
04   <get/>
05 </rpc>
```

Dù ít người có thể phân tích hoàn toàn XML trực tiếp, ta thấy lệnh NETCONF tương đối dễ đọc với con người, và gợi nhớ HTTP và HTML hơn nhiều so với định dạng thông điệp giao thức ta thấy cho định dạng PDU SNMP ở Hình 5.21. Bản thân thông điệp RPC trải dài dòng 02–05 (chúng ta đã thêm số dòng ở đây cho mục đích sư phạm). RPC có giá trị message ID là 101, khai báo ở dòng 02, và chứa một lệnh NETCONF `<get>` duy nhất. Phản hồi từ thiết bị chứa số ID khớp (101), và toàn bộ dữ liệu cấu hình thiết bị (dĩ nhiên ở định dạng XML), bắt đầu từ dòng 04, cuối cùng với thẻ đóng `</rpc-reply>`.

```
01 <?xml version="1.0" encoding="UTF-8"?>
02 <rpc-reply message-id="101"
03 xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
04 <!-- ... all configuration data returned... -->
...
</rpc-reply>
```

Trong ví dụ thứ hai bên dưới, chỉnh từ [RFC 6241], tài liệu XML gửi từ máy chủ quản trị tới thiết bị được quản trị đặt Đơn vị truyền tối đa (Maximum Transmission Unit — MTU) của giao diện tên “Ethernet0/0” thành 1500 byte:

```
01 <?xml version="1.0" encoding="UTF-8"?>
02 <rpc message-id="101"
03 xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
04   <edit-config>
05     <target>
06       <running/>
07     </target>
08     <config>
09       <top xmlns="http://example.com/schema/1.2/config">
10         <interface>
11           <name>Ethernet0/0</name>
12           <mtu>1500</mtu>
13         </interface>
14       </top>
15     </config>
16   </edit-config>
17 </rpc>
```