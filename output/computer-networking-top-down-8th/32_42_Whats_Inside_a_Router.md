## 4.2 Bên trong Router có gì?

Ta lưu ý ngắn gọn ở đây rằng các nhà nghiên cứu và thực hành viên mạng máy tính thường dùng lẫn hai thuật ngữ chuyển tiếp (forwarding) và chuyển mạch (switching); trong sách giáo khoa này chúng tôi cũng sẽ dùng cả hai thuật ngữ đó thay cho nhau. Khi đang nói về thuật ngữ, cũng đáng đề cập thêm hai thuật ngữ khác thường bị dùng lẫn, nhưng chúng tôi sẽ dùng cẩn thận hơn. Chúng tôi dành thuật ngữ *thiết bị chuyển mạch gói tin* (packet switch) để chỉ một thiết bị chuyển mạch gói tin (packet switching) tổng quát chuyển một gói tin (packet) từ giao diện liên kết vào sang giao diện liên kết ra, theo các giá trị trong trường tiêu đề gói tin (header) của gói tin. Một số thiết bị chuyển mạch gói tin, gọi là các bộ chuyển mạch tầng liên kết (link-layer switches) (xem ở Chương 6), căn cứ quyết định chuyển tiếp vào giá trị trong các trường của khung dữ liệu (frame) tầng liên kết; vì vậy các bộ chuyển mạch (Switch) được gọi là thiết bị tầng liên kết (tầng 2). Các thiết bị chuyển mạch gói tin khác, gọi là Router, căn cứ quyết định chuyển tiếp vào giá trị trường tiêu đề trong datagram tầng mạng. Router do đó là thiết bị tầng mạng (tầng 3). (Để thấy rõ sự phân biệt quan trọng này, bạn có thể xem lại Mục 1.5.2, nơi ta thảo luận datagram tầng mạng và khung dữ liệu tầng liên kết cùng quan hệ giữa chúng.) Vì trọng tâm chương này là tầng mạng, phần lớn chúng tôi sẽ dùng thuật ngữ Router thay cho thiết bị chuyển mạch gói tin.

Giờ khi đã tổng quan mặt phẳng dữ liệu (data plane) và mặt phẳng điều khiển (control plane) trong tầng mạng, sự phân biệt quan trọng giữa chuyển tiếp và định tuyến (routing), cùng các dịch vụ và chức năng của tầng mạng, hãy chuyển sự chú ý sang chức năng chuyển tiếp — việc chuyển gói tin thực tế từ các liên kết vào của Router sang các liên kết ra thích hợp tại Router đó. Hình 4.4 cho thấy cái nhìn mức cao về kiến trúc Router tổng quát. Có thể nhận diện bốn thành phần của Router:

![Hình 4.4](images/fig_4_4.png)

*Hình 4.4 ♦ Kiến trúc Router*

Nhãn trên hình: Cổng vào (input port); Cổng ra (output port); Bộ xử lý định tuyến (routing processor); Định tuyến, quản trị — mặt phẳng điều khiển (phần mềm); Mặt phẳng dữ liệu chuyển tiếp (phần cứng); Kết cấu chuyển mạch (switching fabric).

- **Cổng vào (input port).** Một cổng vào thực hiện vài chức năng then chốt. Nó thực hiện chức năng tầng vật lý khi kết thúc một liên kết vật lý vào tại Router; điều này được thể hiện trong hộp ngoài cùng bên trái của cổng vào và hộp ngoài cùng bên phải của cổng ra trong Hình 4.4. Cổng vào còn thực hiện các chức năng tầng liên kết cần thiết để tương tác với tầng liên kết ở phía kia của liên kết vào; điều này được biểu diễn bởi các hộp giữa ở cổng vào và cổng ra. Có lẽ quan trọng nhất, chức năng tra cứu (lookup) cũng được thực hiện tại cổng vào; tra cứu sẽ diễn ra trong hộp ngoài cùng bên phải của cổng vào. Chính tại đây bảng chuyển tiếp (forwarding table) được tham chiếu để xác định cổng ra của Router mà gói tin đến sẽ được chuyển tiếp qua kết cấu chuyển mạch (switching fabric). Các gói điều khiển (ví dụ gói mang thông tin giao thức định tuyến) được chuyển tiếp từ cổng vào tới bộ xử lý định tuyến. Lưu ý rằng thuật ngữ “port” ở đây — chỉ các giao diện cổng vào và cổng ra vật lý của Router — hoàn toàn khác với các cổng phần mềm (software port) gắn với ứng dụng mạng và socket đã thảo luận ở Chương 2 và 3. Trên thực tế, số cổng mà Router hỗ trợ có thể từ con số tương đối nhỏ trên Router doanh nghiệp, đến hàng trăm cổng 10 Gbps trên Router ở biên ISP, nơi số đường vào thường lớn nhất. Ví dụ Router biên Juniper MX2020 hỗ trợ tới 800 cổng Ethernet 100 Gbps, với dung lượng hệ thống Router tổng thể 800 Tbps [Juniper MX 2020 2020].

- **Kết cấu chuyển mạch (switching fabric).** Kết cấu chuyển mạch nối các cổng vào của Router với các cổng ra. Kết cấu chuyển mạch này nằm hoàn toàn trong Router — một mạng bên trong Router!

- **Cổng ra (output port).** Cổng ra lưu các gói tin nhận từ kết cấu chuyển mạch và truyền các gói tin đó trên liên kết ra bằng cách thực hiện các chức năng tầng liên kết và tầng vật lý cần thiết. Khi liên kết hai chiều (tức mang lưu lượng cả hai hướng), cổng ra thường được ghép cặp với cổng vào của cùng liên kết đó trên cùng một line card.

- **Bộ xử lý định tuyến (routing processor).** Bộ xử lý định tuyến thực hiện các chức năng mặt phẳng điều khiển. Trong Router truyền thống, nó chạy các giao thức định tuyến (ta sẽ học ở Mục 5.3 và 5.4), duy trì bảng định tuyến và thông tin trạng thái liên kết đính kèm, và tính bảng chuyển tiếp cho Router. Trong Router SDN, bộ xử lý định tuyến chịu trách nhiệm giao tiếp với bộ điều khiển từ xa để (trong số các hoạt động khác) nhận các mục bảng chuyển tiếp do bộ điều khiển từ xa tính toán, và cài đặt các mục này vào cổng vào của Router. Bộ xử lý định tuyến còn thực hiện các chức năng quản trị mạng (network management) mà ta sẽ học ở Mục 5.7.

Cổng vào, cổng ra và kết cấu chuyển mạch của Router gần như luôn được hiện thực hóa bằng phần cứng, như Hình 4.4. Để hiểu vì sao cần hiện thực phần cứng, xét một liên kết vào 100 Gbps và một datagram IP 64 byte: cổng vào chỉ có 5,12 ns để xử lý datagram trước khi datagram khác có thể đến. Nếu N cổng được gộp trên một line card (như thường làm trên thực tế), pipeline xử lý datagram phải chạy nhanh hơn N lần — quá

nhanh để hiện thực bằng phần mềm. Phần cứng chuyển tiếp có thể được hiện thực bằng thiết kế phần cứng riêng của nhà cung cấp Router, hoặc dùng chip silicon thương mại (ví dụ do các công ty như Intel và Broadcom bán). Trong khi mặt phẳng dữ liệu hoạt động ở thang thời gian nan giây, các chức năng điều khiển của Router — chạy giao thức định tuyến, phản ứng với liên kết đính kèm lên/xuống, giao tiếp với bộ điều khiển từ xa (trong trường hợp SDN) và thực hiện quản trị — hoạt động ở thang mili giây hoặc giây. Các chức năng mặt phẳng điều khiển này do đó thường hiện thực bằng phần mềm và chạy trên bộ xử lý định tuyến (thường là CPU truyền thống).

Trước khi đi sâu chi tiết bên trong Router, hãy quay lại phép ví ở đầu chương, khi chuyển tiếp gói tin được so với xe vào và ra nút giao thông. Giả sử nút giao thông là bùng binh (roundabout), và khi xe vào bùng binh cần một ít xử lý. Hãy xem xét thông tin nào cần cho việc xử lý này:

- **Chuyển tiếp theo đích (destination-based forwarding).** Giả sử xe dừng tại trạm vào và chỉ đích cuối (không phải bùng binh cục bộ, mà đích cuối cùng của hành trình). Nhân viên tại trạm vào tra đích cuối, xác định lối ra bùng binh dẫn tới đích cuối đó, và báo tài xế dùng lối ra nào.

- **Chuyển tiếp tổng quát (generalized forwarding).** Nhân viên cũng có thể xác định đường ra của xe dựa trên nhiều yếu tố khác ngoài đích. Ví dụ lối ra được chọn có thể phụ thuộc xuất phát của xe, ví dụ bang cấp biển số. Xe từ một tập bang nhất định có thể được chỉ dùng một lối ra (dẫn tới đích qua đường chậm), trong khi xe từ bang khác dùng lối ra khác (qua đường cao tốc). Cùng quyết định có thể dựa trên hãng, kiểu và năm sản xuất xe. Hoặc xe không đạt tiêu chuẩn lưu thông có thể bị chặn không cho qua bùng binh. Trong chuyển tiếp tổng quát, vô số yếu tố có thể góp phần vào lựa chọn lối ra của nhân viên đối với một xe.

Khi xe đã vào bùng binh (có thể chứa xe khác từ các đường vào khác hướng tới các lối ra khác), cuối cùng xe rời qua lối ra được chỉ định, nơi có thể gặp xe khác cũng rời bùng binh tại lối đó. Ta dễ nhận ra các thành phần Router chính trong Hình 4.4 qua phép ví — đường vào và trạm vào tương ứng cổng vào (có tra cứu để xác định cổng ra cục bộ); bùng binh tương ứng kết cấu chuyển mạch; đường ra bùng binh tương ứng cổng ra. Với phép ví này, hữu ích nếu xem nút nghẽn có thể xảy ra ở đâu. Điều gì xảy ra nếu xe đến rất nhanh (ví dụ bùng binh ở Đức hoặc Ý!) nhưng nhân viên trạm chậm? Nhân viên phải làm nhanh cỡ nào để không tắc trên đường vào? Dù nhân viên rất nhanh, điều gì nếu xe qua bùng binh chậm — vẫn có thể tắc? Và nếu phần lớn xe vào từ mọi nhánh đều muốn rời cùng một lối ra — có thể tắc tại lối ra hoặc chỗ khác? Bùng binh nên vận hành thế nào nếu ta muốn ưu tiên xe khác nhau, hoặc chặn một số xe không cho vào? Đây đều là câu hỏi then chốt tương tự mà người thiết kế Router và Switch phải đối mặt. Ở các mục con sau, ta sẽ xem chức năng Router chi tiết hơn. [Turner 1988; McKeown 1997a; Partridge 1998; Iyer 2008; Serpanos 2011; Zilberman 2019] thảo luận các kiến trúc Router cụ thể. Để cụ thể và đơn giản, ban đầu trong mục này ta giả sử quyết định chuyển tiếp chỉ dựa trên địa chỉ đích của gói tin, chứ không dựa trên tập tổng quát các trường tiêu đề gói tin. Ta sẽ xét chuyển tiếp gói tin tổng quát hơn ở Mục 4.4.

### 4.2.1 Xử lý cổng vào và chuyển tiếp theo đích

Hình 4.5 cho cái nhìn chi tiết hơn về xử lý cổng vào. Như vừa nói, chức năng kết thúc đường dây (line-termination) và xử lý tầng liên kết của cổng vào hiện thực tầng vật lý và tầng liên kết cho liên kết vào đó. Tra cứu tại cổng vào là trung tâm hoạt động Router — tại đây Router dùng bảng chuyển tiếp để tra cổng ra mà gói tin đến sẽ được chuyển qua kết cấu chuyển mạch. Bảng chuyển tiếp được tính và cập nhật bởi bộ xử lý định tuyến (dùng giao thức định tuyến để tương tác với bộ xử lý định tuyến ở Router khác), hoặc nhận từ bộ điều khiển SDN từ xa. Bảng chuyển tiếp được sao chép từ bộ xử lý định tuyến sang các line card qua một bus riêng (ví dụ bus PCI), biểu thị bằng đường nét đứt từ bộ xử lý định tuyến tới các line card cổng vào trong Hình 4.4. Với bản sao bóng (shadow copy) như vậy trên mỗi line card, quyết định chuyển tiếp có thể được đưa ra cục bộ tại từng cổng vào mà không gọi bộ xử lý định tuyến tập trung theo từng gói tin, tránh nút thắt xử lý tập trung.

Giờ xét trường hợp “đơn giản” nhất: cổng ra mà gói tin vào được chuyển mạch căn cứ địa chỉ đích của gói tin. Với địa chỉ IP 32 bit, hiện thực cưỡng bức bảng chuyển tiếp sẽ có một mục cho mọi địa chỉ đích có thể. Vì có hơn 4 tỷ địa chỉ có thể, lựa chọn này hoàn toàn không khả thi.

![Hình 4.5](images/fig_4_5.png)

*Hình 4.5 ♦ Xử lý cổng vào*

Nhãn trên hình: Kết thúc đường dây; Xử lý tầng liên kết (giao thức, mở gói dữ liệu); Tra cứu, chuyển tiếp, xếp hàng; Kết cấu chuyển mạch.

Để minh họa cách xử lý vấn đề quy mô, giả sử Router có bốn liên kết, đánh số 0 đến 3, và gói tin được chuyển tiếp tới giao diện liên kết như sau:

| Dải địa chỉ đích | Giao diện liên kết |
| :--- | :--- |
| 11001000 00010111 00010000 00000000 đến 11001000 00010111 00010111 11111111 | 0 |
| 11001000 00010111 00011000 00000000 đến 11001000 00010111 00011000 11111111 | 1 |
| 11001000 00010111 00011001 00000000 đến 11001000 00010111 00011111 11111111 | 2 |
| Các trường hợp khác | 3 |

Rõ ràng với ví dụ này không cần 4 tỷ mục trong bảng chuyển tiếp. Ta có thể dùng bảng chuyển tiếp chỉ bốn mục:

| Tiền tố | Giao diện liên kết |
| :--- | :--- |
| 11001000 00010111 00010 | 0 |
| 11001000 00010111 00011000 | 1 |
| 11001000 00010111 00011 | 2 |
| Các trường hợp khác | 3 |

Với kiểu bảng chuyển tiếp này, Router khớp một tiền tố của địa chỉ đích gói tin với các mục trong bảng; nếu khớp, Router chuyển tiếp gói tin tới liên kết gắn với lần khớp đó. Ví dụ giả sử địa chỉ đích gói tin là 11001000 00010111 00010110 10100001; vì tiền tố 21 bit của địa chỉ khớp mục đầu trong bảng, Router chuyển tiếp gói tin tới giao diện liên kết 0. Nếu tiền tố không khớp một trong ba mục đầu, Router chuyển tiếp gói tin tới giao diện mặc định 3.

Dù nghe có vẻ đơn giản, có một điểm tinh tế rất quan trọng. Bạn có thể nhận thấy địa chỉ đích có thể khớp nhiều hơn một mục. Ví dụ 24 bit đầu của địa chỉ 11001000 00010111 00011000 10101010 khớp mục thứ hai trong bảng, và 21 bit đầu khớp mục thứ ba. Khi có nhiều lần khớp, Router dùng quy tắc khớp tiền tố dài nhất (longest prefix match); tức tìm mục khớp dài nhất trong bảng và chuyển tiếp gói tin tới giao diện liên kết gắn với lần khớp tiền tố dài nhất đó. Ta sẽ thấy chính xác vì sao dùng quy tắc khớp tiền tố dài nhất khi học địa chỉ hóa Internet chi tiết hơn ở Mục 4.3.

Đã có bảng chuyển tiếp, tra cứu về mặt khái niệm đơn giản — logic phần cứng chỉ duyệt bảng chuyển tiếp tìm lần khớp tiền tố dài nhất. Nhưng ở tốc độ truyền Gigabit, tra cứu phải hoàn tất trong nan giây (nhớ ví dụ trước: liên kết 10 Gbps và datagram IP 64 byte). Vì vậy không chỉ tra cứu phải bằng phần cứng, mà cần kỹ thuật vượt tìm tuyến tính qua bảng lớn; khảo sát thuật toán tra cứu nhanh xem [Gupta 2001, Ruiz-Sanchez 2001]. Cũng phải chú ý đặc biệt tới thời gian truy cập bộ nhớ, dẫn tới thiết kế nhúng DRAM trên chip và SRAM nhanh hơn (dùng làm cache DRAM). Trên thực tế, bộ nhớ CAM nội dung ba trạng thái (Ternary Content Addressable Memories, TCAM) cũng thường dùng cho tra cứu [Yu 2004]. Với TCAM, địa chỉ IP 32 bit đưa vào bộ nhớ, và bộ nhớ trả nội dung mục bảng chuyển tiếp cho địa chỉ đó trong thời gian gần như hằng số. Router và Switch dòng Cisco Catalyst 6500 và 7600 có thể chứa trên một triệu mục bảng chuyển tiếp TCAM [Cisco TCAM 2014].

Sau khi cổng ra của gói tin được xác định qua tra cứu, gói tin có thể được gửi vào kết cấu chuyển mạch. Trong một số thiết kế, gói tin có thể tạm bị chặn không vào kết cấu chuyển mạch nếu gói từ cổng vào khác đang dùng kết cấu. Gói bị chặn được xếp hàng tại cổng vào và được lên lịch qua kết cấu sau. Ta sẽ xem kỹ hơn chặn, xếp hàng và lập lịch gói tin (cả cổng vào và cổng ra) ngay sau.

Dù “tra cứu” có lẽ là hành động quan trọng nhất trong xử lý cổng vào, còn nhiều việc khác: (1) xử lý tầng vật lý và tầng liên kết như đã nói; (2) phải kiểm tra số phiên bản, checksum và trường time-to-live của gói tin — ta sẽ học ở Mục 4.3 — và ghi lại hai trường sau; (3) cập nhật bộ đếm phục vụ quản trị mạng (ví dụ số datagram IP nhận được).

Kết thúc phần xử lý cổng vào, ta lưu ý các bước tra địa chỉ IP đích (“khớp”) rồi gửi gói tin vào kết cấu chuyển mạch tới cổng ra chỉ định (“hành động”) là trường hợp cụ thể của trừu tượng tổng quát hơn “khớp cộng hành động” (match plus action) thực hiện ở nhiều thiết bị mạng, không chỉ Router. Ở bộ chuyển mạch tầng liên kết (Chương 6), địa chỉ đích tầng liên kết được tra và có thể thực hiện thêm hành động ngoài gửi khung vào kết cấu chuyển mạch hướng cổng ra. Ở tường lửa (firewall) (Chương 8) — thiết bị lọc gói vào được chọn — gói vào có tiêu đề khớp tiêu chí (ví dụ kết hợp địa chỉ IP nguồn/đích và số cổng tầng vận chuyển) có thể bị loại (hành động). Ở bộ dịch địa chỉ mạng (network address translator, NAT) (Mục 4.3), gói vào có số cổng tầng vận chuyển khớp giá trị cho trước sẽ được ghi lại số cổng trước khi chuyển tiếp (hành động). Thật vậy, trừu tượng “khớp cộng hành động” [Bosshart 2013] vừa mạnh vừa phổ biến trên thiết bị mạng ngày nay, và là trung tâm của chuyển tiếp tổng quát mà ta sẽ học ở Mục 4.4.

### 4.2.2 Chuyển mạch

Kết cấu chuyển mạch là trung tâm của Router, vì qua kết cấu này gói tin thực sự được chuyển mạch (tức chuyển tiếp) từ cổng vào tới cổng ra. Chuyển mạch có thể thực hiện theo nhiều cách, như Hình 4.6:

![Hình 4.6](images/fig_4_6.png)

*Hình 4.6 ♦ Ba kỹ thuật chuyển mạch*

Nhãn trên hình: Cổng vào A, B, C; Cổng ra X, Y, Z; Bộ nhớ; Bus; Mạng nối (interconnection network); Chú giải: cổng vào, cổng ra.

- **Chuyển mạch qua bộ nhớ.** Router đơn giản, sớm nhất là máy tính truyền thống, chuyển mạch giữa cổng vào và cổng ra được điều khiển trực tiếp bởi CPU (bộ xử lý định tuyến). Cổng vào và cổng ra hoạt động như thiết bị I/O truyền thống trong hệ điều hành truyền thống. Cổng vào có gói đến trước hết báo bộ xử lý định tuyến bằng ngắt. Gói tin được sao chép từ cổng vào vào bộ nhớ bộ xử lý. Bộ xử lý định tuyến trích địa chỉ đích từ tiêu đề, tra cổng ra thích hợp trong bảng chuyển tiếp, và sao chép gói tin vào bộ đệm cổng ra. Trong kịch bản này, nếu băng thông bộ nhớ cho phép tối đa B gói mỗi giây ghi hoặc đọc từ bộ nhớ, thì thông lượng chuyển tiếp tổng thể (tốc độ gói tin được chuyển từ cổng vào sang cổng ra) phải nhỏ hơn B/2. Lưu ý hai gói tin không thể được chuyển tiếp đồng thời, dù đích cổng ra khác nhau, vì chỉ một thao tác đọc/ghi bộ nhớ có thể diễn ra một lúc trên bus hệ thống dùng chung.

Một số Router hiện đại vẫn chuyển mạch qua bộ nhớ. Khác biệt lớn so với Router sớm là tra địa chỉ đích và lưu gói tin vào vị trí bộ nhớ thích hợp do xử lý trên line card cổng vào. Theo nhiều nghĩa, Router chuyển mạch qua bộ nhớ giống đa bộ xử lý dùng chung bộ nhớ, với xử lý trên line card chuyển mạch (ghi) gói tin vào bộ nhớ cổng ra thích hợp. Dòng switch Cisco Catalyst 8500 [Cisco 8500 2020] chuyển mạch gói tin nội bộ qua bộ nhớ dùng chung.

- **Chuyển mạch qua bus.** Trong cách này, cổng vào chuyển gói tin trực tiếp tới cổng ra qua bus dùng chung, không cần bộ xử lý định tuyến can thiệp. Thường bằng cách cổng vào ghép nhãn nội bộ chuyển mạch (switch-internal label, tiêu đề) vào gói tin chỉ cổng ra cục bộ mà gói được chuyển tới, rồi truyền gói lên bus. Mọi cổng ra nhận gói tin, nhưng chỉ cổng khớp nhãn giữ gói. Nhãn được gỡ ở cổng ra vì chỉ dùng trong Switch để qua bus. Nếu nhiều gói đến Router cùng lúc, mỗi gói ở cổng vào khác, tất cả trừ một phải chờ vì chỉ một gói có thể qua bus một lúc. Vì mọi gói phải qua một bus, tốc độ chuyển mạch Router bị giới hạn bởi tốc độ bus; trong phép ví bùng binh, như thể bùng binh chỉ chứa một xe. Dù vậy, chuyển mạch qua bus thường đủ cho Router trong mạng cục bộ và doanh nghiệp nhỏ. Router Cisco 6500 [Cisco 6500 2020] chuyển mạch gói tin nội bộ qua backplane bus 32 Gbps.

- **Chuyển mạch qua mạng nối.** Một cách vượt giới hạn băng thông của bus dùng chung đơn là dùng mạng nối phức tạp hơn, như từng dùng để nối bộ xử lý trong kiến trúc đa bộ xử lý. Bộ chuyển mạch chéo (crossbar switch) là mạng nối gồm 2N bus nối N cổng vào với N cổng ra, như Hình 4.6. Mỗi bus dọc giao bus ngang tại crosspoint, có thể mở hoặc đóng bất kỳ lúc nào bởi bộ điều khiển kết cấu chuyển mạch (logic là phần của kết cấu). Khi gói từ cổng A cần chuyển tới cổng Y, bộ điều khiển đóng crosspoint giao bus A và Y, cổng A gửi gói lên bus của nó, chỉ bus Y nhận. Lưu ý gói từ cổng B có thể chuyển tới cổng X đồng thời, vì gói A→Y và B→X dùng bus vào và ra khác. Khác hai cách chuyển mạch trước, crossbar có thể chuyển tiếp nhiều gói song song. Crossbar không chặn (non-blocking) — gói chuyển tới cổng ra không bị chặn không tới cổng đó miễn không có gói khác đang chuyển tới cùng cổng. Tuy nhiên, nếu hai gói từ hai cổng vào khác cùng đích một cổng ra, một gói phải chờ ở cổng vào vì chỉ một gói có thể gửi trên một bus nhất định một lúc. Dòng switch Cisco 12000 [Cisco 12000 2020] dùng mạng chuyển mạch crossbar; dòng Cisco 7600 có thể cấu hình bus hoặc crossbar [Cisco 7600 2020].

Các mạng nối phức tạp hơn dùng nhiều tầng phần tử chuyển mạch để gói từ cổng vào khác có thể đồng thời tiến tới cùng cổng ra qua kết cấu đa tầng. Xem [Tobagi 1990] để khảo sát kiến trúc switch. Cisco CRS dùng chiến lược chuyển mạch ba tầng không chặn. Dung lượng chuyển mạch Router còn có thể mở rộng bằng cách chạy nhiều kết cấu chuyển mạch song song. Trong cách này, cổng vào và cổng ra nối tới N kết cấu chuyển mạch chạy song song. Cổng vào chia gói tin thành K mảnh nhỏ hơn, và gửi (“phun”, spray) các mảnh qua K trong số N kết cấu tới cổng ra đã chọn, nơi ghép lại K mảnh thành gói tin gốc.

### 4.2.3 Xử lý cổng ra

Xử lý cổng ra, như Hình 4.7, lấy gói tin đã lưu trong bộ nhớ cổng ra và truyền trên liên kết ra. Việc này gồm chọn (tức lập lịch) và lấy gói khỏi hàng đợi để truyền, và thực hiện chức năng truyền tầng liên kết và tầng vật lý cần thiết.

![Hình 4.7](images/fig_4_7.png)

*Hình 4.7 ♦ Xử lý cổng ra*

Nhãn trên hình: Kết thúc đường dây; Xử lý tầng liên kết (giao thức, đóng gói dữ liệu); Xếp hàng (quản lý bộ đệm); Kết cấu chuyển mạch.

### 4.2.4 Hàng đợi hình thành ở đâu?

Nếu xét chức năng cổng vào và cổng ra cùng cấu hình Hình 4.6, rõ ràng hàng đợi gói tin có thể hình thành cả ở cổng vào và cổng ra, tương tự ta đã nhận diện trường hợp xe chờ tại đầu vào và đầu ra nút giao thông trong phép ví bùng binh. Vị trí và mức xếp hàng (ở hàng đợi cổng vào hay cổng ra) phụ thuộc tải lưu lượng, tốc độ tương đối của kết cấu chuyển mạch và tốc độ đường dây. Hãy xem các hàng đợi này chi tiết hơn, vì khi hàng đợi dài, bộ nhớ Router có thể cạn và mất gói tin xảy ra khi không còn bộ nhớ lưu gói đến. Nhớ trong thảo luận trước ta nói gói tin “bị mất trong mạng” hoặc “bị loại tại Router.” Chính tại các hàng đợi trong Router này gói tin thực sự bị loại và mất.

Giả sử tốc độ đường dây vào và ra (tốc độ truyền) đều bằng R<sub>line</sub> gói mỗi giây, và có N cổng vào và N cổng ra. Để đơn giản, giả sử mọi gói cùng độ dài cố định, và gói đến cổng vào theo cách đồng bộ: thời gian gửi một gói trên mọi liên kết bằng thời gian nhận một gói, và trong khoảng đó chỉ có thể có không hoặc một gói đến trên liên kết vào. Gọi tốc độ chuyển kết cấu chuyển mạch R<sub>switch</sub> là tốc độ gói tin có thể chuyển từ cổng vào sang cổng ra. Nếu R<sub>switch</sub> nhanh hơn R<sub>line</sub> đúng N lần, xếp hàng ở cổng vào có thể bỏ qua được. Vì ngay cả trường hợp xấu nhất khi cả N đường vào nhận gói và mọi gói cần chuyển tới cùng một cổng ra, mỗi lô N gói (mỗi cổng vào một gói) có thể được xử lý qua kết cấu chuyển mạch trước khi lô kế đến.

#### Xếp hàng tại cổng vào

Nhưng điều gì nếu kết cấu chuyển mạch không đủ nhanh (so với tốc độ đường dây vào) để chuyển mọi gói đến qua kết cấu không trễ? Khi đó xếp hàng cũng có thể ở cổng vào, vì gói phải vào hàng đợi cổng vào chờ lượt qua kết cấu tới cổng ra. Để minh họa hệ quả quan trọng, xét kết cấu crossbar và giả sử (1) mọi tốc độ liên kết giống nhau, (2) một gói có thể chuyển từ bất kỳ cổng vào nào tới cổng ra cho trước trong cùng thời gian nhận một gói trên liên kết vào, và (3) gói được chuyển từ hàng đợi vào tới hàng đợi ra mong muốn theo FCFS. Nhiều gói có thể chuyển song song nếu cổng ra khác nhau. Tuy nhiên, nếu hai gói ở đầu hai hàng đợi vào cùng đích một hàng đợi ra, một gói bị chặn và phải chờ ở hàng đợi cổng vào — kết cấu chỉ chuyển một gói tới một cổng ra một lúc. Hình 4.8 minh họa ví dụ hai gói (tô đậm) ở đầu hàng đợi vào cùng đích cổng ra phía trên bên phải. Giả sử kết cấu chọn chuyển gói ở đầu hàng đợi trên-trái. Khi đó gói tô đậm ở hàng dưới-trái phải chờ. Không chỉ gói tô đậm đó chờ — gói tô nhạt phía sau trong hàng dưới-trái cũng phải chờ, dù không tranh chấp cổng ra giữa-phải (đích của gói tô nhạt). Hiện tượng này gọi là chặn đầu hàng (head-of-line, HOL) blocking trên switch xếp hàng cổng vào — gói xếp hàng trong hàng đợi cổng vào phải chờ chuyển qua kết cấu (dù cổng ra của nó rảnh) vì bị chặn bởi gói khác ở đầu hàng. [Karol 1987] chỉ ra do HOL blocking, hàng đợi cổng vào có thể tăng không giới hạn (nói không chính thức tương đương mất gói đáng kể) dưới một số giả định ngay khi tốc độ đến gói trên liên kết vào đạt chỉ 58 phần trăm dung lượng. Một số giải pháp HOL blocking được thảo luận trong [McKeown 1997].

![Hình 4.8](images/fig_4_8.png)

*Hình 4.8 ♦ Chặn đầu hàng (HOL) tại switch xếp hàng cổng vào*

Nhãn trên hình: Kết cấu chuyển mạch; Tranh chấp cổng ra tại thời điểm t — một gói tô đậm có thể được chuyển; Gói xanh nhạt gặp chặn đầu hàng HOL; Chú giải: hướng tới cổng ra trên / giữa / dưới.

#### Xếp hàng tại cổng ra

Tiếp theo xét xếp hàng có thể xảy ra ở cổng ra không. Giả sử R<sub>switch</sub> lại nhanh hơn R<sub>line</sub> đúng N lần và gói đến mỗi trong N cổng vào đều đích cùng một cổng ra. Trong thời gian gửi một gói lên liên kết ra, N gói mới sẽ đến cổng ra này (mỗi cổng vào một gói). Vì cổng ra chỉ truyền một gói trong một đơn vị thời gian (thời gian truyền gói), N gói đến phải xếp hàng (chờ) truyền trên liên kết ra. Rồi trong thời gian truyền chỉ một trong N gói vừa xếp hàng, có thể có thêm N gói đến. Cứ thế. Vậy hàng đợi gói tin có thể hình thành ở cổng ra ngay cả khi kết cấu chuyển mạch nhanh hơn tốc độ đường dây cổng đúng N lần. Cuối cùng số gói xếp hàng có thể lớn đến cạn bộ nhớ cổng ra.

![Hình 4.9](images/fig_4_9.png)

*Hình 4.9 ♦ Xếp hàng tại cổng ra*

Nhãn trên hình: Tranh chấp cổng ra tại thời điểm t; Một đơn vị thời gian gói tin sau; Kết cấu chuyển mạch.

Khi không đủ bộ nhớ đệm gói đến, phải quyết định hoặc loại gói đến (chính sách drop-tail), hoặc gỡ một hoặc nhiều gói đã xếp hàng để nhường chỗ cho gói mới đến. Đôi khi có lợi nếu loại (hoặc đánh dấu tiêu đề) gói trước khi bộ đệm đầy để gửi tín hiệu tắc nghẽn tới bên gửi. Đánh dấu có thể dùng bit Thông báo tắc nghẽn tường minh (Explicit Congestion Notification) đã học ở Mục 3.7.2. Nhiều chính sách chủ động loại và đánh dấu gói tin (gọi chung là thuật toán quản lý hàng đợi chủ động, active queue management, AQM) đã được đề xuất và phân tích [Labrador 1999, Hollot 2002]. Một trong các thuật toán AQM được nghiên cứu và triển khai rộng nhất là Phát hiện sớm ngẫu nhiên (Random Early Detection, RED) [Christiansen 2001]. Các chính sách AQM gần đây gồm PIE (Proportional Integral controller Enhanced [RFC 8033]) và CoDel [Nichols 2012]. Hình 4.9 minh họa xếp hàng cổng ra. Tại thời điểm t, một gói đến mỗi cổng vào, mọi gói đều đích cổng ra trên cùng. Giả sử tốc độ đường dây giống nhau và switch chạy gấp ba tốc độ đường dây, một đơn vị thời gian sau (thời gian cần nhận hoặc gửi một gói), cả ba gói ban đầu đã chuyển tới cổng ra và xếp hàng chờ truyền. Ở đơn vị thời gian kế, một trong ba gói được truyền trên liên kết ra. Trong ví dụ, hai gói mới đến phía vào của kết cấu chuyển mạch; một gói đích cổng ra trên cùng. Hệ quả xếp hàng như vậy là bộ lập lịch gói tin tại cổng ra phải chọn một gói trong số các gói xếp hàng để truyền — chủ đề ta sẽ xem ở mục sau.

#### Bao nhiêu bộ đệm là “đủ”?

Nghiên cứu trên cho thấy hàng đợi gói tin hình thành khi burst gói đến cổng vào hoặc (khả năng cao hơn) cổng ra của Router, và tốc độ đến gói tạm thời vượt tốc độ chuyển tiếp gói tin. Càng lâu chênh lệch này kéo dài, hàng đợi càng dài, đến khi bộ đệm cổng đầy và gói tin bị loại. Một câu hỏi tự nhiên là nên cấp bao nhiêu bộ đệm cho một cổng. Hóa ra câu trả lời phức tạp hơn nhiều so với tưởng tượng và có thể dạy ta khá nhiều về tương tác tinh tế giữa các bên gửi nhận biết tắc nghẽn ở biên mạng và lõi mạng!

Trong nhiều năm, quy tắc kinh nghiệm [RFC 3439] cho kích thước bộ đệm là lượng bộ đệm (B) bằng thời gian vòng trung bình (round-trip time, RTT, ví dụ 250 msec) nhân dung lượng liên kết (C). Vậy liên kết 10 Gbps với RTT 250 msec cần bộ đệm B = RTT × C = 2,5 Gbit. Kết quả này dựa trên phân tích động học xếp hàng của số lượng tương đối nhỏ luồng TCP [Villamizar 1994]. Các nỗ lực lý thuyết và thực nghiệm gần đây hơn [Appenzeller 2004], tuy nhiên, gợi ý khi số lượng lớn luồng TCP độc lập (N) đi qua một liên kết, lượng bộ đệm cần là B = RTT × C / (2N). Trong mạng lõi, nơi thường có nhiều luồng TCP qua liên kết backbone lớn, giá trị N có thể lớn, làm giảm đáng kể kích thước bộ đệm cần thiết. [Appenzeller 2004; Wischik 2005; Beheshti 2008] có thảo luận dễ đọc về bài toán kích thước bộ đệm từ góc lý thuyết, hiện thực và vận hành.

Dễ nghĩ bộ đệm lớn hơn luôn tốt hơn — bộ đệm lớn cho Router hấp thụ biến động lớn hơn của tốc độ đến gói, từ đó giảm tỷ lệ mất gói. Nhưng bộ đệm lớn cũng có nghĩa độ trễ xếp hàng có thể dài hơn. Với game thủ và người dùng hội nghị tương tác, vài chục mili giây đã quan trọng. Tăng bộ đệm mỗi hop gấp 10 để giảm mất gói có thể tăng độ trễ đầu cuối–đầu cuối gấp 10! RTT tăng cũng khiến bên gửi TCP kém phản ứng và chậm hơn với tắc nghẽn sắp xảy ra và/hoặc mất gói. Các cân nhắc về độ trễ cho thấy bộ đệm là con dao hai lưỡi — bộ đệm có thể hấp thụ biến động thống kê ngắn hạn của lưu lượng nhưng cũng có thể làm tăng độ trễ và các mối quan ngại đi kèm. Bộ đệm hơi giống muối — đủ muối làm món ngon hơn, quá nhiều thì không ăn được!

Trong thảo luận trên, ta ngầm giả định nhiều bên gửi độc lập tranh băng thông và bộ đệm tại liên kết tắc nghẽn. Giả định này có lẽ rất phù hợp với Router trong lõi mạng, nhưng ở biên mạng có thể không đúng. Hình 4.10(a) cho thấy Router gia đình gửi phân đoạn TCP tới máy chủ game từ xa. Theo [Nichols 2012], giả sử cần 20 ms truyền một gói tin (chứa phân đoạn TCP của game thủ), độ trễ xếp hàng ở chỗ khác trên đường tới máy chủ game không đáng kể, và RTT là 200 ms. Như Hình 4.10(b), giả sử tại t = 0, một burst 25 gói đến hàng đợi. Một gói xếp hàng được truyền mỗi 20 ms, nên tại t = 200 ms, ACK đầu tiên đến đúng lúc gói thứ 21 đang được truyền. Sự đến ACK này khiến bên gửi TCP gửi thêm một gói, được xếp hàng tại liên kết ra của Router gia đình. Tại t = 220, ACK kế đến, và phân đoạn TCP khác được game thủ giải phóng và xếp hàng khi gói thứ 22 đang truyền, cứ thế. Bạn nên tự thuyết phục rằng trong kịch bản này, đồng hồ ACK (ACK clocking) dẫn tới gói mới đến hàng đợi mỗi khi một gói xếp hàng được gửi, khiến kích thước hàng đợi tại liên kết ra Router gia đình luôn là năm gói! Tức đường ống đầu cuối–đầu cuối đầy (giao gói tới đích ở tốc độ nút thắt đường đi — một gói mỗi 20 ms), nhưng độ trễ xếp hàng ổn định và dai dẳng. Kết quả game thủ không hài lòng với độ trễ, và phụ huynh (thậm chí biết Wireshark!) bối rối vì không hiểu sao độ trễ dai dẳng và quá dài dù không có lưu lượng khác trên mạng gia đình.

Kịch bản độ trễ dài do bộ đệm dai dẳng này gọi là bufferbloat, cho thấy không chỉ thông lượng quan trọng mà độ trễ tối thiểu cũng quan trọng [Kleinrock 2018], và tương tác giữa bên gửi ở biên mạng và hàng đợi trong mạng thực sự phức tạp và tinh tế. Chuẩn DOCSIS 3.1 cho mạng cáp mà ta sẽ học ở Chương 6 vừa bổ sung cơ chế AQM cụ thể [RFC 8033, RFC 8034] để chống bufferbloat trong khi vẫn giữ hiệu năng thông lượng bulk.

![Hình 4.10](images/fig_4_10.png)

*Hình 4.10 ♦ Bufferbloat: hàng đợi dai dẳng*

Nhãn trên hình: RTT 250 ms; Thời gian (ms); Độ dài hàng đợi; Mạng gia đình (a); Internet (b).

### 4.2.5 Lập lịch gói tin

Giờ quay lại câu hỏi thứ tự các gói tin xếp hàng được truyền trên liên kết ra. Vì bạn chắc chắn đã phải xếp hàng dài nhiều lần và quan sát khách chờ được phục vụ thế nào, bạn không lạ gì nhiều kỷ luật xếp hàng (queueing discipline) thường dùng trong Router. Có đến trước phục vụ trước (first-come-first-served, FCFS, còn gọi là nhập trước xuất trước, first-in-first-out, FIFO). Người Anh nổi tiếng với xếp hàng FCFS kiên nhẫn và trật tự tại bến xe buýt và chợ (“Ồ, bạn đang xếp hàng à?”). Quốc gia khác vận hành theo ưu tiên, một lớp khách chờ được phục vụ ưu tiên hơn lớp khác. Còn có xếp hàng vòng (round-robin), khách lại chia lớp (như xếp hàng ưu tiên) nhưng mỗi lớp được phục vụ luân phiên.

#### Nhập trước xuất trước (FIFO)

Hình 4.11 cho mô hình trừu tượng xếp hàng của kỷ luật lập lịch liên kết FIFO. Gói tin đến hàng đợi ra liên kết chờ truyền nếu liên kết đang bận truyền gói khác. Nếu không đủ không gian đệm cho gói đến, chính sách loại gói của hàng đợi quyết định gói bị loại (mất) hay gỡ gói khác để nhường chỗ, như đã nói. Trong thảo luận dưới đây, ta bỏ qua việc loại gói. Khi gói tin được truyền hoàn toàn trên liên kết ra (tức được phục vụ) nó được gỡ khỏi hàng đợi. Kỷ luật lập lịch FIFO (còn gọi first-come-first-served hay FCFS) chọn gói tin để truyền trên liên kết theo đúng thứ tự chúng đến hàng đợi ra liên kết. Ta đều quen xếp hàng FIFO ở trung tâm dịch vụ: khách đến vào cuối một hàng duy nhất, giữ thứ tự, và được phục vụ khi tới đầu hàng. Hình 4.12 cho thấy hàng đợi FIFO đang hoạt động. Gói đến được biểu thị bằng mũi tên đánh số phía trên timeline trên, số chỉ thứ tự đến. Gói rời được thể hiện dưới timeline dưới. Thời gian gói ở trong phục vụ (đang truyền) được chỉ bởi hình chữ nhật tô bên giữa hai timeline. Trong

![Hình 4.11](images/fig_4_11.png)

*Hình 4.11 ♦ Trừu tượng hóa xếp hàng FIFO*

Nhãn trên hình: Đến; Rời; Hàng đợi (khu chờ); Liên kết (máy phục vụ).

các ví dụ ở đây, giả sử mỗi gói tin cần ba đơn vị thời gian để truyền. Theo kỷ luật FIFO, gói tin rời theo đúng thứ tự đến. Lưu ý sau khi gói 4 rời, liên kết nhàn rỗi (vì gói 1 đến 4 đã truyền và gỡ khỏi hàng đợi) cho đến khi gói 5 đến.

#### Xếp hàng ưu tiên

Theo xếp hàng ưu tiên (priority queuing), gói tin đến hàng đợi ra liên kết được phân loại lớp ưu tiên khi đến hàng đợi, như Hình 4.13. Trên thực tế, nhà vận hành mạng có thể cấu hình hàng đợi để gói mang thông tin quản trị mạng (ví dụ theo số cổng TCP/UDP nguồn hoặc đích) được ưu tiên hơn lưu lượng người dùng; ngoài ra gói thoại qua IP thời gian thực (voice-over-IP) có thể ưu tiên hơn lưu lượng không thời gian thực như thư điện tử. Mỗi lớp ưu tiên thường có hàng đợi riêng. Khi chọn gói tin để truyền, ưu tiên

![Hình 4.12](images/fig_4_12.png)

*Hình 4.12 ♦ Hàng đợi FIFO đang hoạt động*

Nhãn trên hình: Thời gian; Đến; Rời; Gói tin đang phục vụ; t = 0, 2, 4, 6, 8, 10, 12, 14; Các gói 1–5.

![Hình 4.13](images/fig_4_13.png)

*Hình 4.13 ♦ Mô hình xếp hàng ưu tiên*

Nhãn trên hình: Đến; Rời; Hàng đợi ưu tiên thấp (khu chờ); Phân loại; Hàng đợi ưu tiên cao (khu chờ); Liên kết (máy phục vụ).

> **TRUNG TÍNH MẠNG (NET NEUTRALITY)**
>
> Ta đã thấy cơ chế lập lịch gói tin (ví dụ kỷ luật lập lịch lưu lượng ưu tiên như strict priority và WFQ) có thể dùng để cung cấp mức dịch vụ khác nhau cho các “lớp” lưu lượng khác nhau. Định nghĩa chính xác “lớp” lưu lượng do ISP quyết định, nhưng có thể dựa trên bất kỳ tập trường nào trong tiêu đề datagram IP. Ví dụ trường cổng trong tiêu đề datagram IP có thể phân loại datagram theo “dịch vụ well-known” gắn với cổng đó: datagram quản trị mạng SNMP (cổng 161) có thể được gán lớp ưu tiên cao hơn datagram thư điện tử IMAP (cổng 143 hoặc 993) và vì vậy nhận dịch vụ tốt hơn. ISP cũng có thể dùng địa chỉ IP nguồn của datagram để ưu tiên datagram do một số công ty gửi (có lẽ đã trả ISP để được đặc quyền) hơn datagram từ công ty khác (chưa trả); một ISP

> **Nguyên tắc trong thực tiễn (PRINCIPLES IN PRACTICE)**

kỷ luật xếp hàng sẽ truyền một gói tin từ lớp ưu tiên cao nhất có hàng đợi không rỗng (tức có gói tin chờ truyền). Lựa chọn giữa các gói cùng lớp ưu tiên thường theo FIFO. Hình 4.14 minh họa hoạt động hàng đợi ưu tiên với hai lớp ưu tiên. Gói 1, 3 và 4 thuộc lớp ưu tiên cao; gói 2 và 5 thuộc lớp ưu tiên thấp. Gói 1 đến và thấy liên kết rảnh, bắt đầu truyền. Trong lúc truyền gói 1, gói 2 và 3 đến và xếp hàng ở hàng đợi ưu tiên thấp và cao. Sau khi truyền gói 1, gói 3 (ưu tiên cao) được chọn truyền thay vì gói 2 (dù đến sớm hơn nhưng ưu tiên thấp). Cuối truyền gói 3, gói 2 bắt đầu truyền. Gói 4 (ưu tiên cao) đến trong lúc truyền gói 2 (ưu tiên thấp). Theo kỷ luật xếp hàng ưu tiên không tiền hậm (non-preemptive), truyền một gói tin không bị ngắt một khi đã

![Hình 4.14](images/fig_4_14.png)

*Hình 4.14 ♦ Hàng đợi ưu tiên đang hoạt động*

Nhãn trên hình: Đến; Rời; Gói tin đang phục vụ; t = 0, 2, 4, 6, 8, 10, 12, 14; Các gói 1–5.

> Có thể thậm chí chặn lưu lượng có địa chỉ IP nguồn thuộc một công ty hoặc quốc gia nhất định. Có nhiều cơ chế cho ISP cung cấp mức dịch vụ khác nhau cho các lớp lưu lượng. Câu hỏi thực sự là chính sách và luật pháp nào quyết định ISP thực sự được làm gì. Dĩ nhiên luật khác nhau theo quốc gia; xem [Smithsonian 2017] để khảo sát ngắn. Ở đây ta xét ngắn chính sách Mỹ về cái được gọi là “trung tính mạng” (net neutrality). Thuật ngữ “trung tính mạng” không có định nghĩa chính xác, nhưng Sắc lệnh tháng 3 năm 2015 về Bảo vệ và Thúc đẩy Internet mở [FCC 2015] của Ủy ban Truyền thông Liên bang Mỹ đưa ra ba quy tắc “rõ ràng, ranh giới sáng” thường được gắn với trung tính mạng:

> - “Không chặn. … Người cung cấp dịch vụ truy cập Internet băng rộng … không được chặn nội dung, ứng dụng, dịch vụ hoặc thiết bị hợp pháp, không gây hại, trừ khi quản lý mạng hợp lý.”
>
> - “Không bóp băng thông (throttling). … Người cung cấp dịch vụ truy cập Internet băng rộng … không được làm suy giảm hoặc hạ chất lượng lưu lượng Internet hợp pháp dựa trên nội dung, ứng dụng, dịch vụ Internet hoặc việc dùng thiết bị không gây hại, trừ khi quản lý mạng hợp lý.”
>
> - “Không ưu tiên trả phí. … Người cung cấp dịch vụ truy cập Internet băng rộng … không được thực hiện ưu tiên trả phí. ‘Ưu tiên trả phí’ chỉ việc quản lý mạng của nhà cung cấp băng rộng để trực tiếp hoặc gián tiếp ưu ái một số lưu lượng hơn lưu lượng khác, gồm qua kỹ thuật như định hình lưu lượng (traffic shaping), ưu tiên, dự trữ tài nguyên hoặc các hình thức quản lý lưu lượng ưu tiên khác, …”
>
> Thú vị là trước Sắc lệnh, hành vi ISP vi phạm hai quy tắc đầu đã được quan sát [Faulhaber 2012]. Năm 2005, một ISP ở North Carolina đồng ý ngừng chặn khách dùng Vonage, dịch vụ thoại qua IP cạnh tranh dịch vụ điện thoại của họ. Năm 2007, Comcast bị kết luận can thiệp lưu lượng BitTorrent P2P bằng cách tạo và gửi nội bộ gói TCP RST tới bên gửi và nhận BitTorrent, khiến họ đóng kết nối BitTorrent [FCC 2008]. Hai phe tranh luận trung tính mạng đều lập luận mạnh, chủ yếu về mức lợi ích trung tính mạng mang lại cho khách hàng đồng thời thúc đẩy đổi mới. Xem [Peha 2006, Faulhaber 2012, Economides 2017, Madhyastha 2017]. Sắc lệnh FCC 2015 về Bảo vệ và Thúc đẩy Internet mở, cấm ISP chặn, bóp băng thông hoặc ưu tiên trả phí, đã được thay bằng Sắc lệnh FCC 2017 Khôi phục tự do Internet [FCC 2017], hoàn nguyên các cấm đó và thay vào đó nhấn mạnh minh bạch ISP.
>
> Với sự quan tâm và thay đổi nhiều như vậy, có lẽ an toàn nói ta chưa gần đọc hết chương cuối về trung tính mạng tại Hoa Kỳ hay nơi khác.

đã bắt đầu. Trong trường hợp này, gói 4 xếp hàng chờ truyền và bắt đầu được truyền sau khi truyền gói 2 hoàn tất.

#### Vòng (round robin) và xếp hàng công bằng có trọng số (WFQ)

Theo kỷ luật xếp hàng vòng (round robin), gói tin được phân lớp như xếp hàng ưu tiên. Tuy nhiên, thay vì ưu tiên dịch vụ nghiêm giữa các lớp, bộ lập lịch round robin luân phiên phục vụ các lớp. Ở dạng round robin đơn giản nhất, gói lớp 1 được truyền, rồi gói lớp 2, rồi gói lớp 1, rồi gói lớp 2, cứ thế. Kỷ luật xếp hàng được gọi là work-conserving sẽ không bao giờ để liên kết nhàn rỗi khi còn gói tin (bất kỳ lớp nào) xếp hàng chờ truyền. Kỷ luật round robin work-conserving tìm gói của một lớp nhưng không thấy sẽ ngay kiểm tra lớp kế trong chuỗi round robin. Hình 4.15 minh họa hoạt động hàng đợi round robin hai lớp. Trong ví dụ, gói 1, 2 và 4 thuộc lớp 1; gói 3 và 5 thuộc lớp thứ hai. Gói 1 bắt đầu truyền ngay khi đến hàng đợi ra. Gói 2 và 3 đến trong lúc truyền gói 1 nên xếp hàng chờ truyền. Sau truyền gói 1, bộ lập lịch liên kết tìm gói lớp 2 nên truyền gói 3. Sau truyền gói 3, bộ lập lịch tìm gói lớp 1 nên truyền gói 2. Sau truyền gói 2, gói 4 là gói duy nhất còn xếp hàng; vì vậy được truyền ngay sau gói 2.

![Hình 4.15](images/fig_4_15.png)

*Hình 4.15 ♦ Hàng đợi vòng hai lớp đang hoạt động*

Nhãn trên hình: Đến; Rời; Gói tin đang phục vụ; t = 0, 2, 4, 6, 8, 10, 12, 14; Các gói 1–5.

Dạng tổng quát hóa xếp hàng round robin đã được triển khai rộng trong Router là kỷ luật xếp hàng công bằng có trọng số (weighted fair queuing, WFQ) [Demers 1990; Parekh 1993. WFQ được minh họa ở Hình 4.16. Ở đây gói đến được phân loại và xếp hàng vào khu chờ theo lớp thích hợp. Như lập lịch round robin, bộ lập lịch WFQ phục vụ các lớp theo vòng tròn — trước phục vụ lớp 1, rồi lớp 2, rồi lớp 3, rồi (giả sử ba lớp) lặp lại mẫu phục vụ. WFQ cũng là kỷ luật xếp hàng work-conserving và