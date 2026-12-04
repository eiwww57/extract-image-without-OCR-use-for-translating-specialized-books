# 6.6 Mạng trung tâm dữ liệu (Data Center Networking)

Các công ty Internet như Google, Microsoft, Amazon và Alibaba đã xây dựng các trung tâm dữ liệu (data center) khổng lồ, mỗi cơ sở chứa từ hàng chục đến hàng trăm nghìn host. Như đã thảo luận sơ qua trong hộp thông tin ở Mục 1.2, trung tâm dữ liệu không chỉ kết nối với Internet mà còn có các mạng máy tính phức tạp nội bộ, gọi là mạng trung tâm dữ liệu (data center network), để nối các host bên trong với nhau. Trong mục này, chúng tôi giới thiệu ngắn gọn về mạng trung tâm dữ liệu cho các ứng dụng đám mây (cloud). Nói chung, trung tâm dữ liệu phục vụ ba mục đích. Thứ nhất, chúng cung cấp nội dung như trang Web, kết quả tìm kiếm, e-mail hoặc video phát trực tuyến (streaming video) cho người dùng. Thứ hai, chúng đóng vai trò hạ tầng tính toán song song quy mô lớn (massively-parallel computing infrastructures) cho các tác vụ xử lý dữ liệu cụ thể, chẳng hạn tính toán chỉ mục phân tán (distributed index computations) cho công cụ tìm kiếm. Thứ ba, chúng cung cấp điện toán đám mây (cloud computing) cho các công ty khác. Thực vậy, một xu hướng lớn trong điện toán hiện nay là các công ty dùng nhà cung cấp đám mây như Amazon Web Services, Microsoft Azure và Alibaba Cloud để đảm nhận gần như toàn bộ nhu cầu CNTT.

## 6.6.1 Kiến trúc trung tâm dữ liệu (Data Center Architectures)

Thiết kế trung tâm dữ liệu thường được giữ bí mật nghiêm ngặt vì thường mang lại lợi thế cạnh tranh quan trọng cho các công ty điện toán đám mây hàng đầu. Chi phí một trung tâm dữ liệu lớn rất khổng lồ, vượt 12 triệu USD mỗi tháng cho trung tâm 100.000 host vào năm 2009 [Greenberg 2009a]. Trong các khoản chi đó, khoảng 45 phần trăm thuộc về bản thân các host (cần thay thế mỗi 3–4 năm); 25 phần trăm cho hạ tầng, gồm máy biến áp, hệ thống nguồn không gián đoạn (uninterruptable power supplies, UPS), máy phát điện khi mất điện kéo dài và hệ thống làm mát; 15 phần trăm cho chi phí điện năng tiêu thụ; và 15 phần trăm cho mạng, gồm thiết bị mạng (Switch, Router và cân bằng tải (load balancer)), liên kết ra ngoài và chi phí lưu lượng quá cảnh (transit traffic). (Trong các tỷ lệ này, chi phí thiết bị được khấu hao để áp dụng cùng một thước đo chi phí cho mua một lần và chi phí vận hành như điện năng.) Dù mạng không phải khoản chi lớn nhất, đổi mới mạng là chìa khóa giảm tổng chi phí và tối đa hóa hiệu năng [Greenberg 2009a].

Các “ong thợ” trong trung tâm dữ liệu là các host. Host trong trung tâm dữ liệu, gọi là blade, trông giống hộp pizza, thường là host hàng phổ thông gồm CPU, bộ nhớ và ổ đĩa. Host được xếp trong tủ rack; mỗi tủ thường có 20 đến 40 blade. Ở đỉnh mỗi tủ rack có một Switch, đặt tên phù hợp là Switch đỉnh tủ rack (Top of Rack, TOR), nối các host trong tủ với nhau và với các Switch khác trong trung tâm dữ liệu. Cụ thể, mỗi host trong tủ có giao diện mạng nối tới TOR Switch, và mỗi TOR Switch có thêm các cổng có thể nối với Switch khác. Hiện nay host thường dùng kết nối Ethernet 40 Gbps hoặc 100 Gbps tới TOR Switch [FB 2019; Greenberg 2015; Roy 2015; Singh 2015]. Mỗi host cũng được gán một địa chỉ IP nội bộ trong trung tâm dữ liệu.

Mạng trung tâm dữ liệu hỗ trợ hai loại lưu lượng: lưu lượng giữa client bên ngoài và host nội bộ, và lưu lượng giữa các host nội bộ với nhau. Để xử lý luồng giữa client bên ngoài và host nội bộ, mạng trung tâm dữ liệu gồm một hoặc nhiều Router biên (border router) nối mạng trung tâm dữ liệu với Internet công cộng. Mạng trung tâm dữ liệu vì thế nối các tủ rack với nhau và nối các tủ rack với các Router biên. Hình 6.30 cho thấy ví dụ về mạng trung tâm dữ liệu. Thiết kế mạng trung tâm dữ liệu — nghệ thuật thiết kế mạng nối và giao thức nối các tủ rack với nhau và với Router biên — đã trở thành nhánh quan trọng của nghiên cứu mạng máy tính trong những năm gần đây. (Xem tài liệu tham khảo trong mục này.)

### Cân bằng tải (Load Balancing)

Trung tâm dữ liệu đám mây, chẳng hạn do Google, Microsoft, Amazon hay Alibaba vận hành, đồng thời phục vụ nhiều ứng dụng như tìm kiếm, e-mail và video. Để hỗ trợ yêu cầu từ client bên ngoài, mỗi ứng dụng được gắn với địa chỉ IP công khai mà client gửi yêu cầu tới và nhận phản hồi. Bên trong trung tâm dữ liệu, các yêu cầu bên ngoài trước hết

![Hình 6.30](images/fig_6_30.png)

*Hình 6.30 ♦ Mạng trung tâm dữ liệu với topology phân cấp*

Internet

A

1 | 2 | 3 | 4 | 5 | 6 | 7 | 8

C

B

Tủ rack máy chủ

Switch TOR

Switch tầng 2

Switch tầng 1

Router truy cập

Router biên

Cân bằng tải

được chuyển tới cân bằng tải có nhiệm vụ phân phối yêu cầu tới các host, cân bằng tải giữa các host theo mức tải hiện tại [Patel 2013; Eisenbud 2016]. Trung tâm dữ liệu lớn thường có nhiều cân bằng tải; mỗi cái phục vụ một tập ứng dụng đám mây cụ thể. Cân bằng tải như vậy đôi khi được gọi là “Switch tầng 4” (layer-4 switch) vì nó quyết định dựa trên số cổng đích (tầng 4) cùng địa chỉ IP đích trong gói tin (packet). Khi nhận yêu cầu cho một ứng dụng, cân bằng tải chuyển tiếp tới một trong các host xử lý ứng dụng đó. (Host đó có thể gọi host khác hỗ trợ xử lý yêu cầu.) Cân bằng tải không chỉ cân bằng khối lượng công việc trên các host mà còn cung cấp chức năng tương tự NAT (Network Address Translation), dịch địa chỉ IP công khai bên ngoài sang địa chỉ IP nội bộ của host thích hợp, rồi dịch ngược cho gói tin đi hướng về client. Điều này ngăn client liên hệ trực tiếp với host, mang lợi ích bảo mật là che cấu trúc mạng nội bộ và không cho client tương tác trực tiếp với host.

### Kiến trúc phân cấp (Hierarchical Architecture)

Với trung tâm dữ liệu nhỏ chỉ vài nghìn host, mạng đơn giản gồm Router biên, cân bằng tải và vài chục tủ rack nối với nhau bằng một Switch Ethernet duy nhất có thể đủ. Nhưng để mở rộng tới hàng chục đến hàng trăm nghìn host, trung tâm dữ liệu thường dùng hệ thống phân cấp Router và Switch, như topology trong Hình 6.30. Ở đỉnh phân cấp, Router biên nối tới các Router truy cập (access router) (Hình 6.30 chỉ vẽ hai, nhưng có thể có nhiều hơn). Dưới mỗi Router truy cập có ba tầng Switch. Mỗi Router truy cập nối tới một Switch tầng trên (top-tier), và mỗi Switch tầng trên nối tới nhiều Switch tầng hai (second-tier) và một cân bằng tải. Mỗi Switch tầng hai lại nối tới nhiều tủ rack qua TOR Switch của từng tủ (Switch tầng ba). Tất cả liên kết thường dùng Ethernet cho giao thức tầng liên kết và tầng vật lý, với cáp đồng và cáp quang hỗn hợp. Với thiết kế phân cấp như vậy, có thể mở rộng trung tâm dữ liệu tới hàng trăm nghìn host. Vì nhà cung cấp ứng dụng đám mây cần liên tục cung cấp ứng dụng với tính sẵn sàng cao, trung tâm dữ liệu cũng thiết kế thiết bị mạng dự phòng và liên kết dự phòng (không thể hiện trong Hình 6.30). Ví dụ, mỗi TOR Switch có thể nối tới hai Switch tầng 2, và mỗi Router truy cập, Switch tầng 1 và Switch tầng 2 có thể được nhân đôi và tích hợp vào thiết kế [Cisco 2012; Greenberg 2009b]. Trong thiết kế phân cấp Hình 6.30, lưu ý các host dưới mỗi Router truy cập tạo thành một mạng con (subnet) duy nhất. Để cục bộ hóa lưu lượng quảng bá ARP, mỗi mạng con này được chia tiếp thành các mạng con VLAN nhỏ hơn, mỗi mạng gồm vài trăm host [Greenberg 2009a]. Mặc dù kiến trúc phân cấp truyền thống vừa mô tả giải quyết bài toán quy mô, nó bị hạn chế về dung lượng host-to-host [Greenberg 2009b]. Để hiểu hạn chế này, xét lại Hình 6.30, giả sử mỗi host nối TOR Switch bằng liên kết 10 Gbps, trong khi liên kết giữa các Switch là Ethernet 100 Gbps. Hai host cùng tủ luôn giao tiếp được tối đa 10 Gbps, chỉ bị giới hạn bởi tốc độ bộ điều khiển giao diện mạng (network interface controller) của host. Tuy nhiên, nếu có nhiều luồng đồng thời trong mạng trung tâm dữ liệu, tốc độ tối đa giữa hai host khác tủ có thể thấp hơn nhiều. Để hiểu sâu vấn đề này, xét mẫu lưu lượng gồm 40 luồng đồng thời giữa 40 cặp host ở các tủ khác nhau. Cụ thể, giả sử mỗi trong 10 host ở tủ 1 trong Hình 6.30 gửi một luồng tới host tương ứng ở tủ 5. Tương tự có mười luồng đồng thời giữa các cặp host ở tủ 2 và 6, mười luồng giữa tủ 3 và 7, và mười luồng giữa tủ 4 và 8. Nếu mỗi luồng chia đều dung lượng liên kết với các luồng khác đi qua liên kết đó, thì 40 luồng cắt qua liên kết A-to-B 100 Gbps (cũng như liên kết B-to-C 100 Gbps) mỗi luồng chỉ nhận 100 Gbps / 40 = 2,5 Gbps, thấp hơn đáng kể so với 10 Gbps của giao diện mạng. Vấn đề càng nghiêm trọng với luồng giữa host phải đi lên cao hơn trong phân cấp. Có vài giải pháp khả thi:

- Một giải pháp là triển khai Switch và Router tốc độ cao hơn. Nhưng điều đó tăng chi phí trung tâm dữ liệu đáng kể, vì Switch và Router cổng tốc độ cao rất đắt.

- Giải pháp thứ hai, áp dụng khi có thể, là đặt dịch vụ và dữ liệu liên quan gần nhau tối đa (ví dụ cùng tủ hoặc tủ lân cận) [Roy 2015; Singh 2015] để giảm giao tiếp liên tủ qua Switch tầng 2 hoặc tầng 1. Nhưng cách này chỉ đi được một đoạn, vì yêu cầu then chốt ở trung tâm dữ liệu là linh hoạt khi đặt tính toán và dịch vụ [Greenberg 2009b; Farrington 2010]. Ví dụ, công cụ tìm kiếm Internet quy mô lớn có thể chạy trên hàng nghìn host trải nhiều tủ với yêu cầu băng thông lớn giữa mọi cặp host. Tương tự, dịch vụ điện toán đám mây (như Amazon Web Services hay Microsoft Azure) có thể muốn đặt nhiều máy ảo (virtual machine) tạo nên dịch vụ khách hàng lên các host vật lý có dung lượng lớn nhất bất kể vị trí trong trung tâm dữ liệu. Nếu các host vật lý đó nằm nhiều tủ, nút thắt mạng như trên có thể dẫn tới hiệu năng kém.

- Mảnh cuối của giải pháp là tăng kết nối giữa TOR Switch và Switch tầng 2, và giữa Switch tầng 2 và Switch tầng 1. Ví dụ, như Hình 6.31, mỗi TOR Switch có thể nối hai Switch tầng 2, tạo nhiều đường đi tách biệt theo liên kết và Switch giữa các tủ. Trong Hình 6.31 có bốn đường riêng biệt giữa Switch tầng 2 thứ nhất và thứ hai, tổng cộng 400 Gbps giữa hai Switch tầng 2 đó. Tăng mức độ kết nối giữa các tầng mang hai lợi ích lớn: tăng dung lượng và tăng độ tin cậy (nhờ đa dạng đường đi) giữa các Switch. Trong trung tâm dữ liệu Facebook [FB 2014; FB 2019], mỗi TOR nối bốn Switch tầng 2 khác nhau, và mỗi Switch tầng 2 nối bốn Switch tầng 1 khác nhau.

![Hình 6.31](images/fig_6_31.png)

*Hình 6.31 ♦ Topology mạng dữ liệu kết nối dày đặc*

1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16

Tủ rack máy chủ

Switch TOR

Switch tầng 2

Switch tầng 1

Hệ quả trực tiếp của việc tăng kết nối giữa các tầng trong mạng trung tâm dữ liệu là định tuyến đa đường (multi-path routing) có thể trở thành thành phần hạng nhất. Theo mặc định, luồng là luồng đa đường. Một lược đồ rất đơn giản để đạt định tuyến đa đường là Equal Cost Multi Path (ECMP) [RFC 2992], chọn hop kế tiếp ngẫu nhiên dọc các Switch giữa nguồn và đích. Các lược đồ nâng cao dùng cân bằng tải tinh hơn cũng đã được đề xuất [Alizadeh 2014; Noormohammadpour 2018]. Trong khi các lược đồ đó thực hiện định tuyến đa đường ở mức luồng, cũng có thiết kế định tuyến từng gói tin trong một luồng qua nhiều đường [He 2015; Raiciu 2010].

## 6.6.2 Xu hướng mạng trung tâm dữ liệu (Trends in Data Center Networking)

Mạng trung tâm dữ liệu đang tiến hóa nhanh; xu hướng được thúc đẩy bởi giảm chi phí, ảo hóa (virtualization), ràng buộc vật lý, tính mô-đun và tùy biến.

### Giảm chi phí (Cost Reduction)

Để giảm chi phí trung tâm dữ liệu, đồng thời cải thiện độ trễ, thông lượng (throughput) cũng như dễ mở rộng và triển khai, các ông lớn đám mây Internet liên tục triển khai thiết kế mạng trung tâm dữ liệu mới. Một số thiết kế độc quyền, nhưng những thiết kế khác (ví dụ [FB 2019]) mở công khai hoặc mô tả trong tài liệu công khai (ví dụ [Greenberg 2009b; Singh 2015]). Nhiều xu hướng quan trọng có thể được nhận diện. Hình 6.31 minh họa một trong những xu hướng quan trọng nhất — sự nổi lên của mạng phân cấp, nhiều tầng nối các host trong trung tâm dữ liệu. Khái niệm phân cấp này phục vụ cùng mục đích như một Switch crossbar rất, rất lớn đã học ở Mục 4.2.2, cho phép mọi host trong trung tâm dữ liệu giao tiếp với mọi host khác. Như ta đã thấy, mạng nối nhiều tầng này có nhiều ưu điểm hơn một Switch crossbar khái niệm, gồm nhiều đường từ nguồn tới đích và dung lượng tăng (nhờ định tuyến đa đường) cùng độ tin cậy tăng (nhờ nhiều đường tách biệt theo Switch và liên kết giữa hai host bất kỳ).

Mạng nối trung tâm dữ liệu gồm rất nhiều Switch cỡ nhỏ. Ví dụ, trong hạ tầng Jupiter của Google, một cấu hình có 48 liên kết giữa ToR Switch và máy chủ bên dưới, và kết nối lên tới 8 Switch tầng 2; một Switch tầng 2 có liên kết tới 256 ToR Switch và lên tới 16 Switch tầng 1 [Singh 2015]. Trong kiến trúc trung tâm dữ liệu Facebook, mỗi ToR Switch nối tới bốn Switch tầng 2 khác nhau (mỗi cái ở một “spline plane” riêng), và mỗi Switch tầng 2 nối tới 4 trong 48 Switch tầng 1 trong spline plane của nó; có bốn spline plane. Switch tầng 1 và tầng 2 nối xuống số lượng lớn hơn, có thể mở rộng của Switch tầng 2 hoặc ToR Switch bên dưới [FB 2019]. Với một số nhà vận hành trung tâm dữ liệu lớn nhất, các Switch này được xây nội bộ từ silicon thương mại phổ thông (commodity, off-the-shelf, merchant silicon) [Greenberg 2009b; Roy 2015; Singh 2015] thay vì mua từ hãng Switch. Mạng nối nhiều tầng (tiered, multistage) như Hình 6.31 và như triển khai trong các kiến trúc trung tâm dữ liệu nêu trên được gọi là mạng Clos, đặt theo Charles Clos, người nghiên cứu các mạng như vậy [Clos 1953] trong bối cảnh chuyển mạch điện thoại. Kể từ đó, lý thuyết phong phú về mạng Clos đã phát triển, tìm thêm ứng dụng trong mạng trung tâm dữ liệu và mạng nối đa bộ xử lý.

### Điều khiển và quản lý SDN tập trung (Centralized SDN Control and Management)

Vì trung tâm dữ liệu do một tổ chức quản lý, có lẽ tự nhiên khi một số nhà vận hành trung tâm dữ liệu lớn nhất, gồm Google, Microsoft và Facebook, áp dụng ý tưởng điều khiển tập trung theo logic kiểu SDN (software-defined networking). Kiến trúc của họ cũng phản ánh tách biệt rõ mặt phẳng dữ liệu (data plane) — gồm các Switch hàng phổ thông tương đối đơn giản — và mặt phẳng điều khiển phần mềm, như đã thấy ở Mục 5.5. Do quy mô khổng lồ của trung tâm dữ liệu, cấu hình tự động và quản lý trạng thái vận hành, như đã gặp ở Mục 5.7, cũng rất quan trọng.

### Ảo hóa (Virtualization)

Ảo hóa là động lực cho phần lớn sự tăng trưởng của điện toán đám mây và mạng trung tâm dữ liệu nói chung. Máy ảo (Virtual Machine, VM) tách phần mềm chạy ứng dụng khỏi phần cứng vật lý. Sự tách này cũng cho phép di chuyển VM liền mạch giữa các máy chủ vật lý, có thể nằm các tủ rack khác nhau. Ethernet và IP chuẩn có hạn chế khi di chuyển VM mà vẫn duy trì kết nối mạng đang hoạt động qua các máy chủ. Vì mọi mạng trung tâm dữ liệu do một cơ quan quản trị duy nhất, giải pháp thanh lịch là coi toàn bộ mạng trung tâm dữ liệu như một mạng tầng 2 phẳng, đơn. Nhắc lại trong mạng Ethernet điển hình, giao thức ARP duy trì ràng buộc giữa địa chỉ IP và địa chỉ phần cứng (MAC) trên một giao diện. Để mô phỏng hiệu ứng mọi host nối vào một Switch “duy nhất”, cơ chế ARP được sửa để dùng hệ thống truy vấn kiểu DNS (Domain Name System) thay vì quảng bá, và thư mục lưu ánh xạ giữa địa chỉ IP gán cho VM và Switch vật lý mà VM hiện đang kết nối trong mạng trung tâm dữ liệu. Các lược đồ có thể mở rộng triển khai thiết kế cơ bản này đã được đề xuất trong [Mysore 2009; Greenberg 2009b] và triển khai thành công trong trung tâm dữ liệu hiện đại.

### Ràng buộc vật lý (Physical Constraints)

Khác với Internet vùng rộng, mạng trung tâm dữ liệu vận hành trong môi trường không chỉ dung lượng rất cao (liên kết 40 Gbps và 100 Gbps hiện rất phổ biến) mà còn độ trễ cực thấp (micro giây). Do đó, kích thước bộ đệm nhỏ và các giao thức kiểm soát tắc nghẽn như TCP và biến thể của nó không mở rộng tốt trong trung tâm dữ liệu. Ở trung tâm dữ liệu, giao thức kiểm soát tắc nghẽn phải phản ứng nhanh và hoạt động trong chế độ mất gói cực thấp, vì phục hồi mất gói và timeout có thể dẫn tới kém hiệu quả nặng. Nhiều hướng tiếp cận đã được đề xuất và triển khai, từ biến thể TCP riêng cho trung tâm dữ liệu [Alizadeh 2010] đến triển khai công nghệ Remote Direct Memory Access (RDMA) trên Ethernet chuẩn [Zhu 2015; Moshref 2016; Guo 2016]. Lý thuyết lập lịch cũng được áp dụng để phát triển cơ chế tách lập lịch luồng khỏi điều khiển tốc độ, cho phép giao thức kiểm soát tắc nghẽn rất đơn giản trong khi vẫn duy trì mức sử dụng liên kết cao [Alizadeh 2013; Hong 2012].

### Tính mô-đun và tùy biến phần cứng (Hardware Modularity and Customization)

Một xu hướng lớn khác là dùng trung tâm dữ liệu mô-đun (modular data center, MDC) dựa trên container vận chuyển [YouTube 2009; Waldrop 2007]. Trong MDC, nhà máy lắp trong container tiêu chuẩn dài 12 mét một “trung tâm dữ liệu mini” rồi vận chuyển container tới địa điểm trung tâm dữ liệu. Mỗi container có tới vài nghìn host xếp trong hàng chục tủ rack đặt sát nhau. Tại địa điểm trung tâm dữ liệu, nhiều container được nối với nhau và với Internet. Khi container dựng sẵn đã triển khai tại trung tâm dữ liệu, thường khó bảo trì. Vì vậy, mỗi container được thiết kế để suy giảm hiệu năng một cách êm (graceful performance degradation): khi thành phần (máy chủ và Switch) lỗi theo thời gian, container vẫn vận hành nhưng hiệu năng giảm. Khi nhiều thành phần lỗi và hiệu năng xuống dưới ngưỡng, toàn bộ container được tháo và thay bằng container mới. Xây trung tâm dữ liệu từ các container tạo thách thức mạng mới. Với MDC có hai loại mạng: mạng nội container trong từng container và mạng lõi (core network) nối các container [Guo 2009; Farrington 2010]. Trong mỗi container, ở quy mô tới vài nghìn host, có thể xây mạng kết nối đầy đủ bằng Switch Gigabit Ethernet hàng phổ thông giá rẻ. Tuy nhiên, thiết kế mạng lõi nối hàng trăm đến hàng nghìn container đồng thời cung cấp băng thông host-to-host cao giữa các container cho khối lượng công việc điển hình vẫn là bài toán khó. Một kiến trúc lai