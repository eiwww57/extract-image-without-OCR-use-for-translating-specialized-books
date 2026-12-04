Tóm lại, trong tương lai chúng ta chắc chắn sẽ thấy những thay đổi ở tầng mạng của Internet, nhưng các thay đổi đó có khả năng diễn ra trên thang thời gian chậm hơn nhiều so với các thay đổi ở tầng ứng dụng.

## 4.4 Chuyển tiếp tổng quát (generalized forwarding) và mạng định nghĩa bằng phần mềm (SDN)

Hãy nhớ rằng Mục 4.2.1 đã mô tả chuyển tiếp theo đích (destination-based forwarding) là hai bước: tra cứu địa chỉ IP đích (“khớp”), rồi gửi gói tin (Packet) vào khung chuyển mạch (switching fabric) tới cổng ra đã chỉ định (“hành động”). Giờ chúng ta xét mô hình khớp-rồi-hành-động (match-plus-action) tổng quát hơn đáng kể, trong đó bước “khớp” có thể dựa trên nhiều trường tiêu đề gắn với các giao thức khác nhau ở các tầng khác nhau trong ngăn xếp giao thức. Bước “hành động” có thể gồm chuyển tiếp gói tin tới một hoặc nhiều cổng ra (như trong chuyển tiếp theo đích), cân bằng tải (load balancing) gói tin trên nhiều giao diện đi dẫn tới một dịch vụ, ghi lại giá trị tiêu đề (như trong NAT), cố ý chặn hoặc hủy gói tin (như trong tường lửa (Firewall)), gửi gói tin tới máy chủ đặc biệt để xử lý và hành động thêm (như trong DPI), và hơn nữa. Trong chuyển tiếp tổng quát, bảng khớp-rồi-hành-động tổng quát hóa khái niệm bảng chuyển tiếp theo đích mà ta đã gặp ở Mục 4.2.1. Vì quyết định chuyển tiếp có thể dựa trên địa chỉ nguồn và/hoặc đích tầng mạng và/hoặc tầng liên kết, các thiết bị chuyển tiếp trong Hình 4.28 được mô tả chính xác hơn là “bộ chuyển mạch gói tin” (packet switch) thay vì Router tầng 3 hay Switch tầng 2. Do đó, trong phần còn lại của mục này và ở Mục 5.5, chúng tôi gọi các thiết bị đó là bộ chuyển mạch gói tin, theo thuật ngữ đang được chấp nhận rộng rãi trong tài liệu SDN. Hình 4.28 cho thấy bảng khớp-rồi-hành-động trong mỗi bộ chuyển mạch gói tin, với bảng được tính toán, cài đặt và cập nhật bởi bộ điều khiển (controller) từ xa. Chúng tôi lưu ý rằng dù các thành phần điều khiển tại từng bộ chuyển mạch gói tin có thể tương tác với nhau (ví dụ theo cách tương tự Hình 4.2), trên thực tế khả năng khớp-rồi-hành-động tổng quát được triển khai qua bộ điều khiển từ xa tính toán, cài đặt và cập nhật các bảng này. Bạn có thể dành một phút so sánh Hình 4.2, 4.3 và 4.28 — giữa chuyển tiếp theo đích ở Hình 4.2 và 4.3 với chuyển tiếp tổng quát ở Hình 4.28, bạn thấy điểm giống và khác nhau nào? Phần thảo luận chuyển tiếp tổng quát sau đây dựa trên OpenFlow [McKeown 2008, ONF 2020, Casado 2014, Tourrilhes 2014] — chuẩn nổi bật đã tiên phong cho trừu tượng hóa chuyển tiếp khớp-rồi-hành-động và các bộ điều khiển, cũng như bản thân cuộc cách mạng SDN nói chung [Feamster 2013]. Chúng tôi chủ yếu xét OpenFlow 1.0, phiên bản đưa ra các trừu tượng và chức năng SDN then chốt một cách đặc biệt rõ ràng và gọn. Các phiên bản OpenFlow sau bổ sung thêm khả năng nhờ kinh nghiệm triển khai và sử dụng; phiên bản hiện tại và trước đây của chuẩn OpenFlow có tại [ONF 2020]. Mỗi mục trong bảng chuyển tiếp khớp-rồi-hành-động, gọi là bảng luồng (flow table) trong OpenFlow, gồm:

- Một tập giá trị trường tiêu đề mà gói tin đến sẽ được khớp. Như với chuyển tiếp theo đích, khớp bằng phần cứng thường thực hiện nhanh nhất trong bộ nhớ TCAM, với hơn một triệu mục địa chỉ đích có thể [Bosshart 2013]. Gói tin không khớp mục nào trong bảng luồng có thể bị hủy hoặc gửi tới bộ điều khiển từ xa để xử lý thêm. Trên thực tế, bảng luồng có thể được triển khai bằng nhiều bảng luồng vì lý do hiệu năng hoặc chi phí [Bosshart 2013], nhưng ở đây chúng tôi tập trung vào trừu tượng một bảng luồng duy nhất.

![Hình 4.28](images/fig_4_28.png)

*Hình 4.28 ♦ Chuyển tiếp tổng quát: Mỗi bộ chuyển mạch gói tin chứa bảng khớp-rồi-hành-động do bộ điều khiển từ xa tính toán và phân phối*

Nhãn trên hình: Remote Controller; Values in arriving packet's header; Local flow table; Headers; Counters; Actions; Control plane; Data plane; 1; 2; 3.

- Một tập bộ đếm (counter) được cập nhật khi gói tin khớp với các mục bảng luồng. Các bộ đếm này có thể gồm số gói tin đã khớp với mục bảng đó và thời gian kể từ lần cập nhật mục bảng gần nhất.

- Một tập hành động thực hiện khi gói tin khớp một mục bảng luồng. Các hành động có thể là chuyển tiếp gói tin tới một cổng ra cho trước, hủy gói tin, sao chép gói tin và gửi tới nhiều cổng ra, và/hoặc ghi lại các trường tiêu đề được chọn.

Chúng tôi sẽ khảo sát khớp và hành động chi tiết hơn ở Mục 4.4.1 và 4.4.2. Sau đó ở Mục 4.4.3 ta xem cách tập hợp toàn mạng các quy tắc khớp trên từng bộ chuyển mạch gói tin có thể dùng để triển khai nhiều chức năng — định tuyến, chuyển mạch tầng 2, tường lửa, cân bằng tải, mạng ảo, và hơn nữa. Kết lại, chúng tôi lưu ý bảng luồng về bản chất là một API, trừu tượng hóa qua đó hành vi của từng bộ chuyển mạch gói tin có thể được lập trình; ta sẽ thấy ở Mục 4.4.3 rằng hành vi toàn mạng cũng có thể được lập trình tương tự bằng cách lập trình/cấu hình thích hợp các bảng này trên một tập bộ chuyển mạch gói tin [Casado 2014].

### 4.4.1 Khớp (Match)

![Hình 4.29](images/fig_4_29.png)

*Hình 4.29 ♦ Các trường khớp gói tin, bảng luồng OpenFlow 1.0*

Nhãn trên hình: Ingress Port; Src MAC; Dst MAC; Eth Type; VLAN ID; VLAN Pri; IP Src; IP Dst; Proto; IP TOS; TCP/UDP Src Port; TCP/UDP Dst Port; Link layer; Network layer; Transport layer.

Hình 4.29 cho thấy 11 trường tiêu đề gói tin và ID cổng vào (ingress port) có thể khớp trong quy tắc khớp-rồi-hành-động OpenFlow 1.0. Hãy nhớ từ Mục 1.5.2: khung (Frame) tầng liên kết đến bộ chuyển mạch gói tin mang datagram tầng mạng làm tải trọng dữ liệu (Payload), datagram đó thường chứa phân đoạn (Segment) tầng vận chuyển. Nhận xét đầu tiên: trừu tượng khớp của OpenFlow cho phép khớp trên các trường chọn lọc từ ba tầng tiêu đề giao thức (do đó khá táo bạo thách thức nguyên tắc phân tầng đã học ở Mục 1.5). Vì chúng ta chưa đi sâu tầng liên kết, xin nói ngắn gọn địa chỉ MAC nguồn và đích trong Hình 4.29 là địa chỉ tầng liên kết gắn với giao diện gửi và nhận của khung; bằng cách chuyển tiếp theo địa chỉ Ethernet thay vì địa chỉ IP, ta thấy thiết bị hỗ trợ OpenFlow có thể vừa đóng vai Router (thiết bị tầng 3) chuyển tiếp datagram, vừa đóng vai Switch (thiết bị tầng 2) chuyển tiếp khung. Trường loại Ethernet (Ethernet type) tương ứng giao thức tầng trên (ví dụ IP) mà tải trọng khung sẽ được giải đa hợp (de-multiplexed), còn các trường VLAN liên quan mạng cục bộ ảo (virtual local area network) sẽ học ở Chương 6. Tập 12 giá trị có thể khớp trong đặc tả OpenFlow 1.0 đã tăng lên 41 giá trị trong các đặc tả OpenFlow mới hơn [Bosshart 2014]. Cổng vào (ingress port) là cổng nhập trên bộ chuyển mạch gói tin nơi gói tin được nhận. Địa chỉ IP nguồn, địa chỉ IP đích, trường giao thức IP và trường loại dịch vụ IP của gói tin đã được bàn ở Mục 4.3.1. Các trường số cổng nguồn và đích tầng vận chuyển cũng có thể khớp. Các mục bảng luồng cũng có thể có ký tự đại diện (wildcard). Ví dụ địa chỉ IP 128.119.*.* trong bảng luồng sẽ khớp trường địa chỉ tương ứng của mọi datagram có 16 bit đầu địa chỉ là 128.119. Mỗi mục bảng luồng còn có độ ưu tiên (priority) gắn kèm. Nếu một gói tin khớp nhiều mục, khớp và hành động được chọn là của mục có ưu tiên cao nhất mà gói tin khớp. Cuối cùng, ta nhận thấy không phải mọi trường trong tiêu đề IP đều có thể khớp. Ví dụ OpenFlow không cho khớp theo trường TTL hay độ dài datagram. Vì sao một số trường được phép khớp còn số khác thì không? Chắc chắn câu trả lời liên quan đánh đổi giữa chức năng và độ phức tạp. “Nghệ thuật” chọn trừu tượng là cung cấp đủ chức năng để hoàn thành nhiệm vụ (ở đây là triển khai, cấu hình và quản lý nhiều chức năng tầng mạng trước đây được triển khai qua đủ loại thiết bị tầng mạng), mà không làm trừu tượng quá tải chi tiết và tổng quát đến mức phình to và khó dùng. Butler Lampson đã nổi tiếng ghi nhận [Lampson 1983]:

> Làm một việc mỗi lần, và làm cho thật tốt. Một giao diện nên nắm bắt tối thiểu các yếu tố thiết yếu của một trừu tượng. Đừng khái quát hóa; khái quát hóa thường sai.

Với thành công của OpenFlow, có thể suy ra các nhà thiết kế đã chọn trừu tượng khá tốt. Chi tiết thêm về khớp OpenFlow: [ONF 2020].

### 4.4.2 Hành động (Action)

Như Hình 4.28, mỗi mục bảng luồng có danh sách không hoặc nhiều hành động quyết định xử lý áp dụng cho gói tin khớp mục đó. Nếu có nhiều hành động, chúng được thực hiện theo thứ tự trong danh sách.

Trong các hành động quan trọng nhất có:

- **Chuyển tiếp (Forwarding).** Gói tin đến có thể được chuyển tới một cổng vật lý cụ thể, phát sóng trên mọi cổng (trừ cổng gói tin đến) hoặc multicast trên tập cổng chọn. Gói tin có thể được đóng gói và gửi tới bộ điều khiển từ xa của thiết bị. Bộ điều khiển đó có thể (hoặc không) thực hiện hành động trên gói tin, gồm cài mục bảng luồng mới, và có thể trả gói tin về thiết bị để chuyển tiếp theo tập quy tắc bảng luồng đã cập nhật.

- **Hủy (Dropping).** Mục bảng luồng không có hành động cho biết gói tin khớp sẽ bị hủy.

- **Sửa trường (Modify-field).** Giá trị trong 10 trường tiêu đề gói tin (mọi trường tầng 2, 3 và 4 trong Hình 4.29 trừ trường Giao thức IP) có thể được ghi lại trước khi gói tin được chuyển tiếp tới cổng ra đã chọn.

### 4.4.3 Ví dụ OpenFlow về khớp-rồi-hành-động thực tế

Sau khi đã xét cả thành phần khớp và hành động của chuyển tiếp tổng quát, hãy gộp các ý trong bối cảnh mạng mẫu Hình 4.30. Mạng có 6 host (h1, h2, h3, h4, h5 và h6) và ba bộ chuyển mạch gói tin (s1, s2 và s3), mỗi thiết bị có bốn giao diện cục bộ (đánh số 1 đến 4). Chúng ta sẽ xét một số hành vi toàn mạng cần triển khai và các mục bảng luồng trên s1, s2 và s3 để đạt hành vi đó.

![Hình 4.30](images/fig_4_30.png)

*Hình 4.30 ♦ Mạng khớp-rồi-hành-động OpenFlow với ba bộ chuyển mạch gói tin, 6 host và một bộ điều khiển OpenFlow*

Nhãn trên hình: s1; s2; s3; Host h1 10.1.0.1; Host h2 10.1.0.2; Host h3 10.2.0.3; Host h4 10.2.0.4; Host h5 10.3.0.5; Host h6 10.3.0.6; OpenFlow controller; các cổng 1–4 trên từng switch.

**Ví dụ thứ nhất: Chuyển tiếp đơn giản.** Là ví dụ rất đơn giản, giả sử hành vi chuyển tiếp mong muốn là gói tin từ h5 hoặc h6 đi tới h3 hoặc h4 được chuyển từ s3 sang s1, rồi từ s1 sang s2 (hoàn toàn tránh dùng liên kết giữa s3 và s2). Mục bảng luồng trên s1 sẽ là:

**Bảng luồng s1 (Ví dụ 1)**

| Khớp (Match) | Hành động (Action) |
| :--- | :--- |
| Ingress Port = 1 ; IP Src = 10.3.*.* ; IP Dst = 10.2.*.* | Forward(4) |
| … | … |

Dĩ nhiên, ta cũng cần mục bảng luồng trên s3 để datagram gửi từ h5 hoặc h6 được chuyển tới s1 qua giao diện ra 3:

**Bảng luồng s3 (Ví dụ 1)**

| Khớp (Match) | Hành động (Action) |
| :--- | :--- |
| IP Src = 10.3.*.* ; IP Dst = 10.2.*.* | Forward(3) |
| … | … |

Cuối cùng, ta cần mục bảng luồng trên s2 để hoàn tất ví dụ đầu, sao cho datagram đến từ s1 được chuyển tới đích, h3 hoặc h4:

**Bảng luồng s2 (Ví dụ 1)**

| Khớp (Match) | Hành động (Action) |
| :--- | :--- |
| Ingress port = 2 ; IP Dst = 10.2.0.3 | Forward(3) |
| Ingress port = 2 ; IP Dst = 10.2.0.4 | Forward(4) |
| … | … |

**Ví dụ thứ hai: Cân bằng tải.** Là ví dụ thứ hai, xét kịch bản cân bằng tải: datagram từ h3 đi tới 10.1.*.* được chuyển qua liên kết trực tiếp giữa s2 và s1, còn datagram từ h4 đi tới 10.1.*.* được chuyển qua liên kết giữa s2 và s3 (rồi từ s3 sang s1). Lưu ý hành vi này không thể đạt được với chuyển tiếp theo đích của IP. Trong trường hợp này, bảng luồng trên s2 là:

**Bảng luồng s2 (Ví dụ 2)**

| Khớp (Match) | Hành động (Action) |
| :--- | :--- |
| Ingress port = 3; IP Dst = 10.1.*.* | Forward(2) |
| Ingress port = 4; IP Dst = 10.1.*.* | Forward(1) |
| … | … |

Cũng cần mục bảng luồng trên s1 để chuyển tiếp datagram nhận từ s2 tới h1 hoặc h2; và mục trên s3 để chuyển datagram nhận trên giao diện 4 từ s2 qua giao diện 3 hướng tới s1. Bạn thử tự suy ra các mục bảng luồng đó trên s1 và s3.

**Ví dụ thứ ba: Tường lửa.** Là ví dụ thứ ba, xét kịch bản tường lửa: s2 chỉ muốn nhận (trên mọi giao diện) lưu lượng gửi từ các host gắn với s3.

**Bảng luồng s2 (Ví dụ 3)**

| Khớp (Match) | Hành động (Action) |
| :--- | :--- |
| IP Src = 10.3.*.* ; IP Dst = 10.2.0.3 | Forward(3) |
| IP Src = 10.3.*.* ; IP Dst = 10.2.0.4 | Forward(4) |
| … | … |

Nếu không có mục khác trong bảng luồng của s2, chỉ lưu lượng từ 10.3.*.* được chuyển tới các host gắn với s2. Dù ta chỉ xét vài kịch bản cơ bản ở đây, tính linh hoạt và lợi ích của chuyển tiếp tổng quát hy vọng đã rõ. Trong bài tập, chúng ta sẽ khám phá cách bảng luồng tạo nhiều hành vi logic khác nhau, gồm mạng ảo (virtual network) — hai hoặc nhiều mạng tách biệt về logic (mỗi mạng có hành vi chuyển tiếp độc lập và khác biệt) dùng chung tập vật lý bộ chuyển mạch gói tin và liên kết. Ở Mục 5.5, chúng ta sẽ quay lại bảng luồng khi học các bộ điều khiển SDN tính toán và phân phối bảng luồng, cùng giao thức giao tiếp giữa bộ chuyển mạch gói tin và bộ điều khiển. Các bảng luồng khớp-rồi-hành-động ta đã thấy trong mục này thực ra là dạng lập trình hóa hạn chế, chỉ định Router chuyển tiếp và thao tác (ví dụ đổi trường tiêu đề) datagram thế nào, dựa trên khớp giữa giá trị tiêu đề datagram và điều kiện khớp. Người ta có thể hình dung dạng lập trình hóa phong phú hơn — một ngôn ngữ lập trình với các cấu trúc mức cao như biến, phép số học và logic Boolean đa mục đích, biến, hàm và câu lệnh điều kiện, cũng như các cấu trúc dành riêng cho