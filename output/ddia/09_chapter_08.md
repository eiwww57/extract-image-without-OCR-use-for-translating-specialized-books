# Chương 8: Những rắc rối của Hệ thống phân tán (The Trouble with Distributed Systems)

![Bản đồ minh họa Chương 8](image_0293_00.jpeg)

> *"Này anh bạn mới quen / Mạng đang giật lag đấy / Nhưng đây là dữ liệu của tôi / Vậy nên cứ lưu thử xem sao"*
> — Kyle Kingsbury, *Carly Rae Jepsen and the Perils of Network Partitions* (2013)

Một chủ đề xuyên suốt trong vài chương gần đây là cách các hệ thống xử lý khi có sự cố xảy ra. Chẳng hạn, chúng ta đã thảo luận về chuyển đổi dự phòng bản sao (*replica failover*, mục "Xử lý sự cố mất nút" ở trang 156), độ trễ nhân bản (*replication lag*, mục "Các vấn đề với độ trễ nhân bản" ở trang 161), và kiểm soát xử lý đồng thời cho các giao dịch (mục "Các mức độ cô lập yếu" ở trang 233). Khi hiểu rõ các trường hợp biên (*edge cases*) khác nhau có thể xảy ra trong hệ thống thực tế, chúng ta sẽ xử lý chúng tốt hơn.

Tuy nhiên, dù đã nói rất nhiều về các lỗi (*faults*), những chương vừa qua vẫn còn quá lạc quan. Thực tế còn u tối hơn nhiều. Giờ đây, chúng ta sẽ đẩy sự bi quan lên mức tối đa và giả định rằng bất cứ điều gì có thể sai sót đều sẽ sai sót.[^1] (Những kỹ sư vận hành hệ thống dày dạn kinh nghiệm sẽ nói với bạn rằng đó là một giả định hoàn toàn hợp lý. Nếu bạn khéo léo hỏi thăm, họ có thể kể cho bạn nghe những câu chuyện rùng rợn trong khi vẫn đang xuýt xoa với những vết sẹo từ các trận chiến trong quá khứ.)

Làm việc với hệ thống phân tán khác biệt về bản chất so với việc viết phần mềm trên một máy tính đơn lẻ — và sự khác biệt chính là có vô vàn cách thức mới mẻ và "thú vị" để mọi thứ trục trặc [1, 2]. Trong chương này, chúng ta sẽ nếm trải những vấn đề phát sinh trong thực tế, đồng thời hiểu rõ những gì chúng ta có thể và không thể tin cậy.

Cuối cùng, nhiệm vụ của chúng ta với tư cách là kỹ sư là xây dựng các hệ thống hoàn thành đúng công việc của mình (tức là đáp ứng các cam kết mà người dùng mong đợi), bất chấp mọi thứ đều có thể hỏng hóc. Trong Chương 9, chúng ta sẽ xem xét một số ví dụ về các thuật toán có thể cung cấp những cam kết như vậy trong hệ thống phân tán. Nhưng trước hết, trong chương này, chúng ta phải hiểu những thách thức mà mình đang đối mặt.

Chương này là một cái nhìn tổng quan đầy bi quan và ảm đạm về những điều có thể trục trặc trong một hệ thống phân tán. Chúng ta sẽ tìm hiểu các vấn đề với mạng máy tính ("Mạng không đáng tin cậy" ở trang 277); các vấn đề về đồng hồ và thời gian ("Đồng hồ không đáng tin cậy" ở trang 287); và chúng ta sẽ thảo luận xem chúng có thể tránh được đến mức độ nào. Hậu quả của tất cả những vấn đề này rất dễ gây mất phương hướng, vì vậy chúng ta sẽ khám phá cách tư duy về trạng thái của một hệ thống phân tán và cách suy luận về những gì đã xảy ra ("Tri thức, Sự thật và Lời nói dối" ở trang 300).

[^1]: Với một ngoại lệ: chúng ta sẽ giả định rằng các lỗi không phải là lỗi Byzantine (xem mục "Lỗi Byzantine" ở trang 304).

## Lỗi và Hỏng hóc một phần (Faults and Partial Failures)

Khi bạn viết một chương trình trên một máy tính đơn lẻ, nó thường hành xử theo cách khá dễ đoán: hoặc là nó chạy, hoặc là nó không chạy. Phần mềm có lỗi (*buggy*) có thể tạo cảm giác rằng máy tính đôi khi "đang có một ngày tồi tệ" (một vấn đề thường được khắc phục bằng cách khởi động lại), nhưng đó chủ yếu chỉ là hệ quả của việc viết phần mềm cẩu thả. Không có lý do nền tảng nào khiến phần mềm trên một máy tính đơn lẻ lại hoạt động chập chờn: khi phần cứng hoạt động bình thường, cùng một thao tác luôn cho ra cùng một kết quả (nó mang tính tất định — *deterministic*).

Nếu có sự cố phần cứng (ví dụ: hỏng bộ nhớ hoặc lỏng đầu nối), hậu quả thường là toàn bộ hệ thống sụp đổ hoàn toàn (ví dụ: *kernel panic*, "màn hình xanh chết chóc", hoặc không thể khởi động). Một máy tính đơn lẻ với phần mềm tốt thường hoặc là hoạt động đầy đủ chức năng, hoặc là hỏng hoàn toàn, chứ không nằm ở trạng thái lấp lửng ở giữa. Đây là một lựa chọn có chủ đích trong thiết kế máy tính: nếu một lỗi nội bộ xảy ra, chúng ta thà để máy tính sập hoàn toàn còn hơn là trả về một kết quả sai, bởi vì kết quả sai rất khó xử lý và dễ gây nhầm lẫn.

Do đó, máy tính che giấu thực tế vật lý đầy bất định mà nó được xây dựng trên đó và trình bày một mô hình hệ thống lý tưởng hóa hoạt động với sự hoàn hảo toán học. Một chỉ thị CPU luôn làm cùng một việc; nếu bạn ghi dữ liệu vào bộ nhớ hoặc đĩa, dữ liệu đó vẫn nguyên vẹn và không bị hỏng một cách ngẫu nhiên. Mục tiêu thiết kế tính toán luôn chính xác này có từ thời chiếc máy tính kỹ thuật số đầu tiên [3].

Khi bạn viết phần mềm chạy trên nhiều máy tính được kết nối qua mạng, tình huống sẽ khác biệt về bản chất. Trong các hệ thống phân tán, chúng ta không còn hoạt động trong một mô hình hệ thống lý tưởng hóa nữa — chúng ta không có lựa chọn nào khác ngoài việc đối mặt với thực tế hỗn độn của thế giới vật lý. Và trong thế giới vật lý, một loạt các sự cố đáng kinh ngạc có thể xảy ra, như được minh họa bởi giai thoại sau [4]:

> *"Trong kinh nghiệm ít ỏi của mình, tôi đã từng đối phó với các phân vùng mạng kéo dài trong một trung tâm dữ liệu (DC) đơn lẻ, lỗi PDU [bộ phân phối nguồn], lỗi Switch, việc vô tình ngắt bật nguồn cả tủ rack, lỗi đường trục (backbone) toàn bộ DC, mất điện toàn bộ DC, và một tài xế bị hạ đường huyết đâm chiếc xe bán tải Ford của mình thẳng vào hệ thống HVAC [sưởi ấm, thông gió và điều hòa không khí] của DC. Và tôi thậm chí còn không phải là dân vận hành (ops)."*
> — Coda Hale

Trong một hệ thống phân tán, rất có thể có một số phần của hệ thống bị hỏng theo một cách khó lường nào đó, ngay cả khi các phần khác của hệ thống vẫn đang hoạt động bình thường. Điều này được gọi là **hỏng hóc một phần (partial failure)**. Khó khăn nằm ở chỗ các hỏng hóc một phần mang tính **bất định (nondeterministic)**: nếu bạn cố gắng làm bất cứ điều gì liên quan đến nhiều nút (node) và mạng, đôi khi nó có thể hoạt động và đôi khi lại thất bại một cách khó lường. Như chúng ta sẽ thấy, bạn thậm chí có thể không biết liệu một việc gì đó có thành công hay không, vì thời gian để một thông điệp đi qua mạng cũng mang tính bất định! Chính tính bất định và khả năng xảy ra hỏng hóc một phần này là thứ khiến hệ thống phân tán trở nên khó làm việc [5].

### Điện toán đám mây và Siêu máy tính (Cloud Computing and Supercomputing)

Có một phổ các triết lý về cách xây dựng các hệ thống tính toán quy mô lớn:

- Ở một đầu của thang đo là lĩnh vực tính toán hiệu năng cao (*high-performance computing* — HPC). Các siêu máy tính với hàng nghìn CPU thường được dùng cho các tác vụ tính toán khoa học chuyên sâu, chẳng hạn như dự báo thời tiết hoặc động lực học phân tử (mô phỏng chuyển động của các nguyên tử và phân tử).
- Ở thái cực kia là điện toán đám mây (*cloud computing*), khái niệm không được định nghĩa quá chặt chẽ [6] nhưng thường gắn liền với các trung tâm dữ liệu đa thuê bao (*multi-tenant datacenters*), các máy tính phổ thông (*commodity computers*) kết nối với nhau bằng mạng IP (thường là Ethernet), cấp phát tài nguyên linh hoạt theo nhu cầu, và tính phí theo mức sử dụng.
- Các trung tâm dữ liệu doanh nghiệp truyền thống nằm ở đâu đó giữa hai thái cực này.

Đi kèm với những triết lý này là những cách tiếp cận rất khác nhau để xử lý lỗi. Trong một siêu máy tính, một tác vụ thường lưu điểm kiểm tra (*checkpoint*) trạng thái tính toán của nó xuống bộ nhớ bền vững theo định kỳ. Nếu một nút gặp sự cố, giải pháp phổ biến là chỉ cần dừng toàn bộ tải công việc của cụm. Sau khi nút bị lỗi được sửa chữa, quá trình tính toán được khởi động lại từ điểm kiểm tra gần nhất [7, 8]. Như vậy, một siêu máy tính giống một máy tính đơn nút hơn là một hệ thống phân tán: nó xử lý hỏng hóc một phần bằng cách để nó leo thang thành hỏng hóc toàn bộ — nếu bất kỳ phần nào của hệ thống bị lỗi, cứ để mọi thứ sập luôn (giống như *kernel panic* trên một máy đơn).

Trong cuốn sách này, chúng ta tập trung vào các hệ thống dùng để triển khai các dịch vụ internet, vốn thường trông rất khác so với siêu máy tính:

- Nhiều ứng dụng liên quan đến internet hoạt động trực tuyến (*online*), theo nghĩa là chúng cần có khả năng phục vụ người dùng với độ trễ (Latency) thấp bất cứ lúc nào. Việc làm cho dịch vụ không khả dụng — ví dụ như dừng cụm để sửa chữa — là không thể chấp nhận được. Ngược lại, các tác vụ ngoại tuyến (xử lý theo lô — *batch*) như mô phỏng thời tiết có thể dừng lại và khởi động lại với tác động khá thấp.
- Siêu máy tính thường được xây dựng từ phần cứng chuyên dụng, nơi mỗi nút khá đáng tin cậy, và các nút giao tiếp thông qua bộ nhớ dùng chung và truy cập bộ nhớ trực tiếp từ xa (RDMA). Mặt khác, các nút trong dịch vụ đám mây được xây dựng từ các máy phổ thông, vốn có thể cung cấp hiệu năng tương đương với chi phí thấp hơn nhờ tính kinh tế theo quy mô, nhưng cũng có tỷ lệ hỏng hóc cao hơn.
- Các mạng trung tâm dữ liệu lớn thường dựa trên IP và Ethernet, được sắp xếp theo cấu trúc liên kết Clos (*Clos topologies*) để cung cấp băng thông (Bandwidth) phân đôi cao [9]. Siêu máy tính thường sử dụng các cấu trúc liên kết mạng chuyên dụng, chẳng hạn như lưới đa chiều (*multi-dimensional meshes*) và hình xuyến (*toruses*) [10], mang lại hiệu năng tốt hơn cho các tải công việc HPC có mẫu giao tiếp đã biết trước.
- Hệ thống càng lớn, khả năng một trong các thành phần của nó bị hỏng càng cao. Theo thời gian, những thứ hỏng được sửa và những thứ mới lại hỏng, nhưng trong một hệ thống có hàng nghìn nút, việc giả định rằng luôn có thứ gì đó đang bị hỏng là hoàn toàn hợp lý [7]. Khi chiến lược xử lý lỗi chỉ đơn giản là bỏ cuộc, một hệ thống lớn có thể tốn phần lớn thời gian để khôi phục sau lỗi thay vì thực hiện công việc hữu ích [8]. Nếu hệ thống có thể chịu được các nút bị lỗi mà vẫn tiếp tục hoạt động như một tổng thể, đó là một tính năng rất hữu ích cho việc vận hành và bảo trì: ví dụ, bạn có thể thực hiện nâng cấp cuốn chiếu (*rolling upgrade* — xem Chương 4), khởi động lại từng nút một, trong khi dịch vụ vẫn tiếp tục phục vụ người dùng mà không bị gián đoạn. Trong môi trường đám mây, nếu một máy ảo hoạt động không tốt, bạn có thể chỉ cần hủy (*kill*) nó và yêu cầu một máy mới (với hy vọng máy mới sẽ nhanh hơn).
- Trong một triển khai phân tán theo địa lý (giữ dữ liệu gần người dùng về mặt địa lý để giảm độ trễ truy cập), giao tiếp rất có thể đi qua internet, vốn chậm và kém tin cậy hơn so với mạng nội bộ. Siêu máy tính thường giả định rằng tất cả các nút của chúng nằm gần nhau.

Nếu muốn hệ thống phân tán hoạt động được, chúng ta phải chấp nhận khả năng xảy ra hỏng hóc một phần và xây dựng các cơ chế có **khả năng chịu lỗi (fault tolerance)** vào trong phần mềm. Nói cách khác, chúng ta cần xây dựng một hệ thống đáng tin cậy từ các thành phần không đáng tin cậy. (Như đã thảo luận trong mục "Độ tin cậy" ở trang 6, không có cái gọi là độ tin cậy hoàn hảo, vì vậy chúng ta sẽ cần hiểu giới hạn của những gì mình có thể hứa hẹn một cách thực tế.)

Ngay cả trong các hệ thống nhỏ hơn chỉ gồm vài nút, việc nghĩ về hỏng hóc một phần cũng rất quan trọng. Trong một hệ thống nhỏ, rất có khả năng hầu hết các thành phần đều hoạt động đúng trong phần lớn thời gian. Tuy nhiên, sớm hay muộn, một phần nào đó của hệ thống sẽ gặp lỗi, và phần mềm sẽ phải xử lý nó bằng cách nào đó. Việc xử lý lỗi phải là một phần của thiết kế phần mềm, và bạn (với tư cách là người vận hành phần mềm) cần biết phải mong đợi hành vi gì từ phần mềm khi có lỗi xảy ra. Sẽ là thiếu khôn ngoan nếu giả định rằng lỗi rất hiếm gặp và chỉ biết cầu mong điều tốt đẹp nhất. Điều quan trọng là phải xem xét nhiều loại lỗi có thể xảy ra — ngay cả những lỗi khá khó xảy ra — và chủ động tạo ra những tình huống như vậy trong môi trường kiểm thử của bạn để xem điều gì xảy ra. Trong hệ thống phân tán, sự hoài nghi, bi quan và cảnh giác cao độ luôn mang lại quả ngọt.

### Xây dựng Hệ thống đáng tin cậy từ các Thành phần không đáng tin cậy

Bạn có thể tự hỏi liệu điều này có hợp lý không — theo trực giác, có vẻ như một hệ thống chỉ có thể đáng tin cậy bằng thành phần kém tin cậy nhất của nó (mắt xích yếu nhất). Thực tế không phải vậy: từ lâu trong ngành máy tính đã có ý tưởng xây dựng một hệ thống đáng tin cậy hơn từ một nền tảng bên dưới kém tin cậy hơn [11]. Ví dụ:

- Mã sửa lỗi (*error-correcting codes*) cho phép dữ liệu số được truyền đi chính xác qua một kênh truyền thông đôi khi bị sai một vài bit, ví dụ do nhiễu sóng vô tuyến trên mạng không dây [12].
- IP (*Internet Protocol*) là không đáng tin cậy: nó có thể làm rơi, làm trễ, nhân bản hoặc đảo lộn thứ tự các gói tin (Packet). TCP (*Transmission Control Protocol*) cung cấp một tầng vận chuyển đáng tin cậy hơn bên trên IP: nó đảm bảo rằng các Packet bị mất được truyền lại, các bản trùng lặp bị loại bỏ, và các Packet được lắp ghép lại đúng theo thứ tự đã gửi.

Mặc dù hệ thống có thể đáng tin cậy hơn các thành phần bên dưới nó, luôn có một giới hạn về việc nó có thể đáng tin cậy hơn đến mức nào. Ví dụ, mã sửa lỗi có thể xử lý một số lượng nhỏ lỗi bit đơn, nhưng nếu tín hiệu của bạn bị nhiễu nhấn chìm, có một giới hạn cơ bản về lượng dữ liệu bạn có thể truyền qua kênh truyền thông của mình [13]. TCP có thể che giấu việc mất Packet, trùng lặp và đảo lộn thứ tự khỏi bạn, nhưng nó không thể dùng phép màu để xóa bỏ độ trễ trong mạng. Mặc dù hệ thống ở tầng cao hơn dù đáng tin cậy hơn nhưng vẫn không hoàn hảo, nó vẫn hữu ích vì nó giải quyết một số lỗi rắc rối ở tầng thấp, nhờ đó các lỗi còn lại thường dễ suy luận và xử lý hơn. Chúng ta sẽ khám phá sâu hơn vấn đề này trong mục "Lập luận đầu-cuối (The end-to-end argument)" ở trang 519.

## Mạng không đáng tin cậy (Unreliable Networks)

Như đã thảo luận trong phần giới thiệu của Phần II, các hệ thống phân tán mà chúng ta tập trung vào trong cuốn sách này là các hệ thống **không dùng chung tài nguyên (shared-nothing)**: tức là một nhóm các máy được kết nối với nhau qua mạng. Mạng là cách duy nhất để các máy đó có thể giao tiếp — chúng ta giả định rằng mỗi máy có bộ nhớ và đĩa riêng, và một máy không thể truy cập vào bộ nhớ hay đĩa của máy khác (ngoại trừ việc gửi yêu cầu tới một dịch vụ qua mạng).

Shared-nothing không phải là cách duy nhất để xây dựng hệ thống, nhưng nó đã trở thành phương pháp thống trị để xây dựng các dịch vụ internet, vì nhiều lý do: nó tương đối rẻ vì không đòi hỏi phần cứng đặc biệt, nó có thể tận dụng các dịch vụ điện toán đám mây phổ thông, và nó có thể đạt được độ tin cậy cao thông qua sự dư thừa (*redundancy*) trên nhiều trung tâm dữ liệu phân tán về mặt địa lý.

Internet và hầu hết các mạng nội bộ trong trung tâm dữ liệu (thường là Ethernet) là **mạng gói tin bất đồng bộ (asynchronous packet networks)**. Trong loại mạng này, một nút có thể gửi một thông điệp (một Packet) tới một nút khác, nhưng mạng không đưa ra bất kỳ đảm bảo nào về thời điểm nó sẽ đến nơi, hoặc liệu nó có đến nơi hay không. Nếu bạn gửi một yêu cầu và mong đợi một phản hồi, nhiều điều có thể trục trặc (một số được minh họa trong Hình 8-1):

1. Yêu cầu của bạn có thể đã bị mất (có lẽ ai đó đã rút cáp mạng).
2. Yêu cầu của bạn có thể đang nằm chờ trong hàng đợi và sẽ được giao sau (có lẽ mạng hoặc bên nhận đang bị quá tải).
3. Nút ở xa có thể đã bị hỏng (có lẽ nó bị sập hoặc bị tắt nguồn).
4. Nút ở xa có thể đã tạm thời ngừng phản hồi (có lẽ nó đang trải qua một khoảng dừng thu gom rác dài — *garbage collection pause*; xem mục "Tạm dừng tiến trình" ở trang 295), nhưng nó sẽ bắt đầu phản hồi trở lại sau đó.
5. Nút ở xa có thể đã xử lý yêu cầu của bạn, nhưng phản hồi đã bị mất trên đường truyền (có lẽ một bộ chuyển mạch mạng — Switch — đã bị cấu hình sai).
6. Nút ở xa có thể đã xử lý yêu cầu của bạn, nhưng phản hồi đã bị trễ và sẽ được giao sau (có lẽ mạng hoặc chính máy của bạn đang bị quá tải).

> **Sơ đồ minh họa (Hình 8-1):**
> - Client gửi yêu cầu qua Mạng tới Service.
> - (a) Yêu cầu bị mất trên đường đi.
> - (b) Service bị sập hoặc tạm ngưng.
> - (c) Phản hồi bị mất trên đường về.
>
![Hình 8-1](images/fig_8_1.png)

> **Hình 8-1.** Nếu bạn gửi một yêu cầu và không nhận được phản hồi, không thể phân biệt được liệu (a) yêu cầu đã bị mất, (b) nút ở xa bị sập, hay (c) phản hồi đã bị mất.

Bên gửi thậm chí không thể biết liệu Packet đã được giao hay chưa: lựa chọn duy nhất là bên nhận gửi lại một thông điệp phản hồi, mà thông điệp đó đến lượt nó cũng có thể bị mất hoặc bị trễ. Những vấn đề này là **không thể phân biệt được** trong một mạng bất đồng bộ: thông tin duy nhất bạn có là bạn chưa nhận được phản hồi nào cả.

Nếu bạn gửi một yêu cầu đến một nút khác và không nhận được phản hồi, không thể nào biết được lý do tại sao. Cách thông thường để xử lý vấn đề này là đặt **thời gian chờ (timeout)**: sau một khoảng thời gian nào đó, bạn từ bỏ việc chờ đợi và giả định rằng phản hồi sẽ không đến. Tuy nhiên, khi một timeout xảy ra, bạn vẫn không biết liệu nút ở xa có nhận được yêu cầu của bạn hay chưa (và nếu yêu cầu vẫn đang nằm trong hàng đợi ở đâu đó, nó vẫn có thể được giao đến bên nhận, ngay cả khi bên gửi đã từ bỏ nó).

### Lỗi mạng trong thực tế

Chúng ta đã xây dựng mạng máy tính hàng thập kỷ — người ta có thể hy vọng rằng đến bây giờ chúng ta đã tìm ra cách làm cho chúng đáng tin cậy. Tuy nhiên, có vẻ như chúng ta vẫn chưa thành công. Có một số nghiên cứu có hệ thống, cùng rất nhiều bằng chứng thực tế, cho thấy các sự cố mạng có thể phổ biến đến đáng ngạc nhiên, ngay cả trong các môi trường được kiểm soát chặt chẽ như một trung tâm dữ liệu do một công ty duy nhất vận hành [14].

Một nghiên cứu tại một trung tâm dữ liệu cỡ vừa ghi nhận khoảng 12 sự cố mạng mỗi tháng, trong đó một nửa làm ngắt kết nối một máy đơn lẻ, và một nửa làm ngắt kết nối cả một tủ rack [15]. Một nghiên cứu khác đo lường tỷ lệ lỗi của các thành phần như *top-of-rack switch*, *aggregation switch* và bộ cân bằng tải (Load Balancer) [16]. Nghiên cứu này phát hiện rằng việc bổ sung thiết bị mạng dự phòng không làm giảm lỗi nhiều như bạn kỳ vọng, vì nó không bảo vệ được trước lỗi do con người (ví dụ: cấu hình sai Switch), vốn là nguyên nhân chính gây ra sự cố ngừng hoạt động (*outages*).

Các dịch vụ đám mây công cộng như EC2 nổi tiếng vì thường xuyên gặp các trục trặc mạng thoáng qua [14], còn các mạng trung tâm dữ liệu tư nhân được quản lý tốt có thể là môi trường ổn định hơn. Tuy vậy, không ai miễn nhiễm với các vấn đề mạng: chẳng hạn, một sự cố trong quá trình nâng cấp phần mềm cho Switch có thể kích hoạt việc cấu hình lại cấu trúc liên kết mạng, khiến các Packet mạng bị trễ hơn một phút [17]. Cá mập có thể cắn đứt và làm hỏng cáp quang biển [18]. Những lỗi đáng ngạc nhiên khác bao gồm một card mạng đôi khi làm rơi tất cả các Packet đi vào nhưng vẫn gửi thành công các Packet đi ra [19]: chỉ vì một liên kết mạng hoạt động theo một chiều không đảm bảo rằng nó cũng hoạt động theo chiều ngược lại.

> **Phân vùng mạng (Network partitions)**
>
> Khi một phần của mạng bị cắt đứt khỏi phần còn lại do lỗi mạng, hiện tượng đó đôi khi được gọi là *phân vùng mạng (network partition)* hoặc *netsplit*. Trong cuốn sách này, chúng ta nhìn chung sẽ gắn bó với thuật ngữ tổng quát hơn là *lỗi mạng (network fault)*, để tránh nhầm lẫn với các phân vùng (*partitions / shards*) của một hệ thống lưu trữ, như đã thảo luận trong Chương 6.

Ngay cả khi lỗi mạng hiếm gặp trong môi trường của bạn, thực tế rằng lỗi *có thể* xảy ra đồng nghĩa với việc phần mềm của bạn cần có khả năng xử lý chúng. Bất cứ khi nào có bất kỳ giao tiếp nào diễn ra qua mạng, nó đều có thể thất bại — không có cách nào né tránh được. Nếu việc xử lý lỗi mạng không được định nghĩa và kiểm thử, những điều tồi tệ tùy ý có thể xảy ra: ví dụ, cụm có thể rơi vào trạng thái tắc nghẽn (Deadlock) và vĩnh viễn không thể phục vụ yêu cầu, ngay cả khi mạng đã phục hồi [20], hoặc thậm chí nó có thể xóa sạch toàn bộ dữ liệu của bạn [21]. Nếu phần mềm bị đặt vào một tình huống không lường trước, nó có thể làm những điều bất ngờ tùy ý.

Xử lý lỗi mạng không nhất thiết đồng nghĩa với việc chịu đựng (*tolerating*) chúng: nếu mạng của bạn bình thường khá đáng tin cậy, một cách tiếp cận hợp lệ có thể chỉ là hiển thị thông báo lỗi cho người dùng trong khi mạng đang gặp sự cố. Tuy nhiên, bạn *cần* biết phần mềm của mình phản ứng thế nào với các sự cố mạng và đảm bảo rằng hệ thống có thể phục hồi từ chúng. Việc chủ động kích hoạt lỗi mạng và kiểm thử phản ứng của hệ thống là hoàn toàn hợp lý (đây chính là ý tưởng đằng sau Chaos Monkey; xem mục "Độ tin cậy" ở trang 6).

### Phát hiện lỗi (Detecting Faults)

Nhiều hệ thống cần tự động phát hiện các nút bị lỗi. Ví dụ:

- Một Load Balancer cần ngừng gửi yêu cầu tới một nút đã chết (tức là loại nó ra khỏi vòng xoay phục vụ).
- Trong một cơ sở dữ liệu phân tán sử dụng mô hình nhân bản chính - phụ (single-leader replication), nếu nút chính (*leader*) bị lỗi, một trong các nút phụ (*followers*) cần được thăng cấp lên làm leader mới (xem mục "Xử lý sự cố mất nút" ở trang 156).

Không may là sự bất định của mạng khiến việc xác định xem một nút có đang hoạt động hay không trở nên khó khăn. Trong một số trường hợp cụ thể, bạn có thể nhận được phản hồi rõ ràng cho biết có thứ gì đó không hoạt động:

- Nếu bạn có thể kết nối tới máy mà nút đó lẽ ra đang chạy, nhưng không có tiến trình nào đang lắng nghe trên cổng đích (ví dụ, vì tiến trình đã bị sập), hệ điều hành sẽ nhiệt tình đóng hoặc từ chối kết nối TCP bằng cách gửi lại một Packet `RST` hoặc `FIN`. Tuy nhiên, nếu nút bị sập ngay trong khi đang xử lý yêu cầu của bạn, bạn không có cách nào biết được thực sự bao nhiêu dữ liệu đã được nút ở xa xử lý [22].
- Nếu tiến trình của một nút bị sập (hoặc bị quản trị viên hủy) nhưng hệ điều hành của nút đó vẫn đang chạy, một script có thể thông báo cho các nút khác về sự cố sập để một nút khác có thể nhanh chóng tiếp quản mà không phải đợi timeout hết hạn. Ví dụ, HBase làm điều này [23].
- Nếu bạn có quyền truy cập vào giao diện quản lý của các Switch mạng trong trung tâm dữ liệu, bạn có thể truy vấn chúng để phát hiện lỗi liên kết ở cấp độ phần cứng (ví dụ, nếu máy ở xa bị tắt nguồn). Lựa chọn này bị loại trừ nếu bạn kết nối qua internet, hoặc nếu bạn ở trong một trung tâm dữ liệu dùng chung không có quyền truy cập vào bản thân các Switch, hoặc nếu bạn không thể tiếp cận giao diện quản lý do sự cố mạng.
- Nếu một bộ định tuyến (Router) chắc chắn rằng địa chỉ IP bạn đang cố kết nối không thể truy cập được, nó có thể trả lời bạn bằng một Packet `ICMP Destination Unreachable`. Tuy nhiên, bản thân Router cũng không có năng lực phát hiện lỗi thần kỳ nào — nó cũng chịu những giới hạn tương tự như các thành phần khác tham gia vào mạng.

Phản hồi nhanh chóng về việc một nút ở xa bị sập là rất hữu ích, nhưng bạn không thể trông cậy vào nó. Ngay cả khi TCP xác nhận rằng một Packet đã được giao, ứng dụng có thể đã sập trước khi kịp xử lý nó. Nếu bạn muốn chắc chắn rằng một yêu cầu đã thành công, bạn cần một phản hồi xác nhận từ chính ứng dụng đó [24].

Ngược lại, nếu có điều gì đó trục trặc, bạn có thể nhận được thông báo lỗi ở một tầng nào đó của ngăn xếp mạng, nhưng nhìn chung bạn phải giả định rằng mình sẽ không nhận được bất kỳ phản hồi nào cả. Bạn có thể thử lại vài lần (TCP tự động thử lại một cách trong suốt, nhưng bạn cũng có thể thử lại ở tầng ứng dụng), đợi một khoảng timeout trôi qua, và cuối cùng tuyên bố nút đó đã chết nếu bạn không nhận được hồi âm trong khoảng timeout đó.

### Thời gian chờ và Độ trễ không giới hạn (Timeouts and Unbounded Delays)

Nếu timeout là cách chắc chắn duy nhất để phát hiện lỗi, vậy timeout nên dài bao nhiêu? Không may là không có câu trả lời đơn giản nào. Một timeout dài đồng nghĩa với việc phải chờ lâu mới tuyên bố một nút đã chết (và trong thời gian này, người dùng có thể phải chờ đợi hoặc thấy thông báo lỗi). Một timeout ngắn phát hiện lỗi nhanh hơn, nhưng mang lại rủi ro cao hơn là tuyên bố nhầm một nút đã chết khi thực tế nó chỉ đang bị chậm tạm thời (ví dụ, do một đợt tăng đột biến tải trên nút hoặc trên mạng).

Tuyên bố nhầm một nút đã chết quá sớm rất có vấn đề: nếu nút đó thực sự vẫn còn sống và đang thực hiện một hành động nào đó (ví dụ: gửi một email), và một nút khác tiếp quản, hành động đó có thể bị thực hiện hai lần. Chúng ta sẽ thảo luận chi tiết hơn về vấn đề này trong mục "Tri thức, Sự thật và Lời nói dối" ở trang 300, và trong các Chương 9 và 11.

Khi một nút bị tuyên bố đã chết, trách nhiệm của nó cần được chuyển giao sang các nút khác, điều này đặt thêm tải lên các nút khác và lên mạng. Nếu hệ thống vốn đang vật lộn với tải cao, việc tuyên bố các nút chết quá sớm có thể làm vấn đề trầm trọng hơn. Cụ thể, có thể xảy ra trường hợp nút đó thực sự chưa chết mà chỉ phản hồi chậm do quá tải; việc chuyển tải của nó sang các nút khác có thể gây ra **lỗi dây chuyền (cascading failure)** (trong trường hợp cực đoan, tất cả các nút đều tuyên bố lẫn nhau là đã chết, và mọi thứ ngừng hoạt động).

Hãy tưởng tượng một hệ thống giả định với một mạng đảm bảo độ trễ tối đa cho các Packet — mọi Packet hoặc được giao trong khoảng thời gian $d$, hoặc bị mất, nhưng việc giao không bao giờ mất lâu hơn $d$. Hơn nữa, giả sử bạn có thể đảm bảo rằng một nút không bị lỗi luôn xử lý một yêu cầu trong khoảng thời gian $r$. Trong trường hợp này, bạn có thể đảm bảo rằng mọi yêu cầu thành công đều nhận được phản hồi trong thời gian $2d + r$ — và nếu bạn không nhận được phản hồi trong khoảng thời gian đó, bạn biết rằng hoặc mạng hoặc nút ở xa đang không hoạt động. Nếu điều này là sự thật, $2d + r$ sẽ là một giá trị timeout hợp lý để sử dụng.

Tiếc thay, hầu hết các hệ thống chúng ta làm việc cùng không có bất kỳ đảm bảo nào trong số đó: mạng bất đồng bộ có **độ trễ không giới hạn (unbounded delays)** (tức là chúng cố gắng giao Packet nhanh nhất có thể, nhưng không có giới hạn trên cho thời gian một Packet có thể mất để đến nơi), và hầu hết các triển khai máy chủ không thể đảm bảo chúng có thể xử lý yêu cầu trong một khoảng thời gian tối đa nào đó (xem mục "Đảm bảo thời gian phản hồi" ở trang 298). Để phát hiện lỗi, việc hệ thống nhanh trong *hầu hết* thời gian là chưa đủ: nếu timeout của bạn thấp, chỉ cần một đợt tăng đột biến thoáng qua trong thời gian khứ hồi (*round-trip time*) cũng đủ để làm hệ thống mất cân bằng.

#### Tắc nghẽn mạng và xếp hàng đợi (Network congestion and queueing)

Khi lái xe ô tô, thời gian di chuyển trên đường bộ thường biến động nhiều nhất do tắc nghẽn giao thông. Tương tự, sự biến thiên của độ trễ Packet trên mạng máy tính thường xuyên nhất là do **xếp hàng đợi (queueing)** [25]:

- Nếu nhiều nút khác nhau đồng thời cố gắng gửi Packet tới cùng một đích, Switch mạng phải xếp chúng vào hàng đợi và đẩy chúng vào liên kết mạng đích từng cái một (như minh họa trong Hình 8-2). Trên một liên kết mạng bận rộn, một Packet có thể phải đợi một lúc mới có được lượt (điều này gọi là *tắc nghẽn mạng — network congestion*). Nếu lượng dữ liệu đi vào quá lớn khiến hàng đợi của Switch bị đầy, Packet sẽ bị hủy bỏ, do đó nó cần được gửi lại — mặc dù mạng vẫn đang hoạt động bình thường.
- Khi một Packet đến máy đích, nếu tất cả các nhân CPU hiện đang bận, yêu cầu đến từ mạng sẽ được hệ điều hành xếp vào hàng đợi cho đến khi ứng dụng sẵn sàng xử lý nó. Tùy thuộc vào tải trên máy, việc này có thể mất một khoảng thời gian dài tùy ý.
- Trong các môi trường ảo hóa, một hệ điều hành đang chạy thường bị tạm dừng trong hàng chục mili-giây trong khi một máy ảo (VM) khác sử dụng nhân CPU. Trong thời gian này, VM không thể tiêu thụ bất kỳ dữ liệu nào từ mạng, vì vậy dữ liệu đến được bộ giám sát máy ảo (*virtual machine monitor*) xếp hàng đợi (lưu đệm) [26], làm tăng thêm sự biến thiên của độ trễ mạng.
- TCP thực hiện **kiểm soát luồng (flow control)** (còn được gọi là tránh tắc nghẽn — *congestion avoidance* hoặc áp suất ngược — *backpressure*), trong đó một nút tự giới hạn tốc độ gửi của chính mình để tránh làm quá tải liên kết mạng hoặc nút nhận [27]. Điều này đồng nghĩa với việc phải xếp hàng đợi thêm ở bên gửi ngay cả trước khi dữ liệu đi vào mạng.

> **Sơ đồ minh họa (Hình 8-2):**
> - Các liên kết đầu vào (Input links): Cổng 1, Cổng 2, Cổng 4 đều có các Packet gửi qua bộ chuyển mạch (Switch fabric) tới hàng đợi đầu ra (Output queues) của Cổng 3, khiến hàng đợi tại Cổng 3 bị dồn ứ và có thể đầy tràn.
>
![Hình 8-2](images/fig_8_2.png)

> **Hình 8-2.** Nếu nhiều máy gửi lưu lượng mạng đến cùng một đích, hàng đợi Switch của đích đó có thể bị đầy. Ở đây, các cổng 1, 2 và 4 đều đang cố gửi Packet tới cổng 3.

Hơn nữa, TCP coi một Packet là bị mất nếu nó không được xác nhận (*acknowledged*) trong một khoảng timeout nào đó (được tính toán từ các thời gian khứ hồi quan sát được), và các Packet bị mất sẽ tự động được truyền lại. Mặc dù ứng dụng không nhìn thấy việc mất Packet và truyền lại, nó *có* thấy độ trễ phát sinh (chờ timeout hết hạn, và sau đó chờ Packet được truyền lại nhận được xác nhận).

#### TCP so với UDP

Một số ứng dụng nhạy cảm với Latency, chẳng hạn như hội nghị truyền hình và Thoại qua IP (*Voice over IP* — VoIP), sử dụng UDP thay vì TCP. Đó là sự đánh đổi giữa độ tin cậy và sự biến thiên của độ trễ: vì UDP không thực hiện kiểm soát luồng và không truyền lại các Packet bị mất, nó tránh được một số nguyên nhân gây ra độ trễ mạng biến thiên (mặc dù nó vẫn chịu ảnh hưởng của hàng đợi Switch và độ trễ lập lịch).

UDP là một lựa chọn tốt trong các tình huống mà dữ liệu đến muộn là vô giá trị. Ví dụ, trong một cuộc gọi điện thoại VoIP, có lẽ không có đủ thời gian để truyền lại một Packet bị mất trước khi dữ liệu của nó đến hạn phải phát ra loa. Trong trường hợp này, việc truyền lại Packet là vô nghĩa — thay vào đó, ứng dụng phải lấp đầy khe thời gian của Packet bị thiếu bằng sự im lặng (gây ra một khoảng ngắt ngắn trong âm thanh) và tiếp tục với luồng dữ liệu. Việc thử lại diễn ra ở tầng con người thay thế. ("Bạn có thể nhắc lại được không? Âm thanh vừa bị ngắt một lát.")

Tất cả những yếu tố này góp phần vào sự biến thiên của độ trễ mạng. Độ trễ xếp hàng đợi có biên độ đặc biệt rộng khi hệ thống ở gần công suất tối đa: một hệ thống còn nhiều công suất dự phòng có thể dễ dàng xả sạch các hàng đợi, trong khi ở một hệ thống có mức sử dụng cao, các hàng đợi dài có thể tích tụ rất nhanh chóng.

Trong các đám mây công cộng và trung tâm dữ liệu đa thuê bao, tài nguyên được chia sẻ giữa nhiều khách hàng: các liên kết mạng và Switch, và thậm chí card mạng cùng CPU của mỗi máy (khi chạy trên máy ảo), đều được dùng chung. Các tải công việc xử lý theo lô như MapReduce (xem Chương 10) có thể dễ dàng làm bão hòa các liên kết mạng. Vì bạn không có quyền kiểm soát hay cái nhìn sâu vào việc sử dụng tài nguyên dùng chung của các khách hàng khác, độ trễ mạng có thể biến động rất mạnh nếu ai đó gần bạn (một "người hàng xóm ồn ào" — *noisy neighbor*) đang sử dụng rất nhiều tài nguyên [28, 29].

Trong những môi trường như vậy, bạn chỉ có thể chọn timeout bằng thực nghiệm: đo lường phân phối của thời gian khứ hồi mạng trong một khoảng thời gian dài, và trên nhiều máy, để xác định mức độ biến thiên dự kiến của độ trễ. Sau đó, có tính đến đặc điểm ứng dụng của bạn, bạn có thể xác định một sự đánh đổi phù hợp giữa độ trễ phát hiện lỗi và rủi ro timeout quá sớm.

Thậm chí tốt hơn, thay vì sử dụng các timeout hằng số được cấu hình cứng, hệ thống có thể liên tục đo lường thời gian phản hồi và mức biến thiên độ trễ (**Jitter**) của chúng, đồng thời tự động điều chỉnh timeout theo phân phối thời gian phản hồi quan sát được. Điều này có thể được thực hiện bằng **bộ phát hiện lỗi Phi Accrual** (*Phi Accrual failure detector*) [30], chẳng hạn được dùng trong Akka và Cassandra [31]. Timeout truyền lại của TCP cũng hoạt động tương tự [27].

### Mạng đồng bộ so với Mạng bất đồng bộ (Synchronous Versus Asynchronous Networks)

Hệ thống phân tán sẽ đơn giản hơn nhiều nếu chúng ta có thể tin cậy vào mạng để giao các Packet với một độ trễ tối đa cố định nào đó, và không làm rơi Packet. Tại sao chúng ta không thể giải quyết điều này ở tầng phần cứng và làm cho mạng trở nên đáng tin cậy để phần mềm không cần phải lo lắng về nó?

Để trả lời câu hỏi này, thật thú vị khi so sánh mạng trung tâm dữ liệu với mạng điện thoại cố định truyền thống (không phải di động, không phải VoIP), vốn cực kỳ đáng tin cậy: các khung âm thanh bị trễ và cuộc gọi bị rớt rất hiếm khi xảy ra. Một cuộc gọi điện thoại đòi hỏi Latency đầu-cuối thấp ổn định và đủ Bandwidth để truyền các mẫu âm thanh giọng nói của bạn. Chẳng phải sẽ thật tuyệt nếu có được độ tin cậy và tính dễ đoán tương tự trong mạng máy tính sao?

Khi bạn thực hiện một cuộc gọi qua mạng điện thoại, nó thiết lập một **kênh truyền (circuit)**: một lượng Bandwidth cố định, được đảm bảo sẽ được cấp phát cho cuộc gọi, dọc theo toàn bộ tuyến đường giữa hai người gọi. Kênh truyền này vẫn được giữ nguyên cho đến khi cuộc gọi kết thúc [32]. Ví dụ, một mạng ISDN chạy ở tốc độ cố định 4.000 khung dữ liệu (Frame) mỗi giây. Khi một cuộc gọi được thiết lập, nó được cấp phát 16 bit không gian trong mỗi Frame (theo mỗi chiều). Như vậy, trong suốt thời lượng cuộc gọi, mỗi bên được đảm bảo có thể gửi chính xác 16 bit dữ liệu âm thanh mỗi 250 micro-giây [33, 34].

Loại mạng này mang tính **đồng bộ (synchronous)**: ngay cả khi dữ liệu đi qua nhiều Router, nó không bị xếp hàng đợi, bởi vì 16 bit không gian cho cuộc gọi đã được đặt chỗ sẵn ở chặng tiếp theo (*next hop*) của mạng. Và vì không có việc xếp hàng đợi, Latency đầu-cuối tối đa của mạng là cố định. Chúng ta gọi đây là **độ trễ có giới hạn (bounded delay)**.

#### Chẳng lẽ chúng ta không thể đơn giản làm cho độ trễ mạng trở nên dễ đoán được sao?

Lưu ý rằng một kênh truyền (*circuit*) trong mạng điện thoại rất khác với một kết nối TCP: một kênh truyền là một lượng Bandwidth cố định được đặt trước mà không ai khác có thể sử dụng trong khi kênh truyền đang được thiết lập, trong khi các Packet của một kết nối TCP tận dụng một cách cơ hội (*opportunistically*) bất kỳ Bandwidth mạng nào đang rảnh. Bạn có thể đưa cho TCP một khối dữ liệu có kích thước biến thiên (ví dụ: một email hoặc một trang web), và nó sẽ cố gắng truyền đi trong thời gian ngắn nhất có thể. Khi một kết nối TCP nhàn rỗi, nó không sử dụng bất kỳ Bandwidth nào.[^2]

Nếu các mạng trung tâm dữ liệu và internet là mạng chuyển mạch kênh (*circuit-switched networks*), thì có thể thiết lập một thời gian khứ hồi tối đa được đảm bảo khi một kênh truyền được dựng lên. Tuy nhiên, chúng không phải vậy: Ethernet và IP là các giao thức **chuyển mạch gói (packet-switched)**, vốn chịu cảnh xếp hàng đợi và do đó có độ trễ không giới hạn trong mạng. Các giao thức này không có khái niệm về kênh truyền.

Tại sao các mạng trung tâm dữ liệu và internet lại sử dụng chuyển mạch gói? Câu trả lời là chúng được tối ưu hóa cho **lưu lượng bùng phát theo đợt (bursty traffic)**. Một kênh truyền rất tốt cho cuộc gọi âm thanh hoặc video, vốn cần truyền một số lượng bit mỗi giây khá ổn định trong suốt thời gian gọi. Mặt khác, việc yêu cầu một trang web, gửi một email, hoặc truyền một tệp tin không có yêu cầu Bandwidth cụ thể nào — chúng ta chỉ muốn nó hoàn thành nhanh nhất có thể.

Nếu bạn muốn truyền một tệp qua một kênh truyền, bạn sẽ phải đoán một mức cấp phát Bandwidth. Nếu bạn đoán quá thấp, việc truyền tải sẽ chậm một cách không cần thiết, để lãng phí công suất mạng chưa dùng đến. Nếu bạn đoán quá cao, kênh truyền không thể thiết lập được (vì mạng không thể cho phép tạo một kênh truyền nếu mức cấp phát Bandwidth của nó không thể được đảm bảo). Do đó, sử dụng kênh truyền cho các luồng truyền dữ liệu bùng phát sẽ gây lãng phí công suất mạng và làm việc truyền tải chậm đi một cách không cần thiết. Ngược lại, TCP tự động điều chỉnh tốc độ truyền dữ liệu một cách linh hoạt theo công suất mạng khả dụng.

Đã có một số nỗ lực xây dựng các mạng lai hỗ trợ cả chuyển mạch kênh và chuyển mạch gói, chẳng hạn như ATM.[^3] InfiniBand có một số điểm tương đồng [35]: nó triển khai kiểm soát luồng đầu-cuối ở tầng liên kết (*link layer*), giúp giảm nhu cầu xếp hàng đợi trong mạng, mặc dù nó vẫn có thể bị trễ do tắc nghẽn liên kết [36]. Với việc sử dụng cẩn thận chất lượng dịch vụ (QoS — ưu tiên và lập lịch các Packet) và kiểm soát tiếp nhận (*admission control* — giới hạn tốc độ bên gửi), có thể mô phỏng chuyển mạch kênh trên mạng gói tin, hoặc cung cấp độ trễ có giới hạn về mặt thống kê [25, 32].

### Độ trễ và Mức sử dụng tài nguyên (Latency and Resource Utilization)

Tổng quát hơn, bạn có thể coi độ trễ biến thiên là hệ quả của việc **phân chia tài nguyên động (dynamic resource partitioning)**. Giả sử bạn có một đường dây giữa hai tổng đài điện thoại có thể tải tối đa 10.000 cuộc gọi đồng thời. Mỗi kênh truyền được chuyển mạch qua đường dây này chiếm một trong các khe cuộc gọi đó. Do đó, bạn có thể coi đường dây là một tài nguyên có thể được chia sẻ bởi tối đa 10.000 người dùng đồng thời. Tài nguyên được chia nhỏ theo cách **tĩnh**: ngay cả khi bạn là cuộc gọi duy nhất trên đường dây ngay lúc này, và tất cả 9.999 khe còn lại không được sử dụng, kênh truyền của bạn vẫn chỉ được cấp phát cùng một lượng Bandwidth cố định như khi đường dây đang được sử dụng hết công suất.

Ngược lại, internet chia sẻ Bandwidth mạng một cách **động**. Các bên gửi chen chúc và xô đẩy nhau để đưa Packet của họ qua đường dây nhanh nhất có thể, và các Switch mạng quyết định Packet nào được gửi (tức là cấp phát Bandwidth) từ khoảnh khắc này sang khoảnh khắc khác. Cách tiếp cận này có nhược điểm là xếp hàng đợi, nhưng ưu điểm là nó tối đa hóa mức sử dụng đường dây. Đường dây có chi phí cố định, vì vậy nếu bạn sử dụng nó tốt hơn, mỗi byte bạn gửi qua đường dây sẽ rẻ hơn.

Một tình huống tương tự xảy ra với CPU: nếu bạn chia sẻ động mỗi nhân CPU giữa nhiều luồng (*thread*), một luồng đôi khi phải đợi trong hàng đợi chạy của hệ điều hành trong khi một luồng khác đang chạy, nên một luồng có thể bị tạm dừng trong những khoảng thời gian khác nhau. Tuy nhiên, điều này tận dụng phần cứng tốt hơn so với việc bạn cấp phát một số chu kỳ CPU cố định cho mỗi luồng (xem mục "Đảm bảo thời gian phản hồi" ở trang 298). Việc tận dụng phần cứng tốt hơn cũng là một động lực quan trọng để sử dụng máy ảo.

Các đảm bảo về Latency có thể đạt được trong một số môi trường nhất định, nếu tài nguyên được phân chia tĩnh (ví dụ: phần cứng chuyên dụng và cấp phát Bandwidth độc quyền). Tuy nhiên, điều đó đi kèm với cái giá là giảm mức sử dụng tài nguyên — nói cách khác, nó đắt đỏ hơn. Mặt khác, mô hình đa thuê bao với phân chia tài nguyên động mang lại mức sử dụng tốt hơn, nên rẻ hơn, nhưng có nhược điểm là độ trễ biến thiên. Độ trễ biến thiên trong mạng không phải là một quy luật của tự nhiên, mà đơn giản là kết quả của một sự đánh đổi giữa chi phí và lợi ích.

Tuy nhiên, chất lượng dịch vụ (QoS) như vậy hiện không được bật trong các trung tâm dữ liệu đa thuê bao và đám mây công cộng, hoặc khi giao tiếp qua internet.[^4] Công nghệ đang được triển khai hiện nay không cho phép chúng ta đưa ra bất kỳ đảm bảo nào về độ trễ hay độ tin cậy của mạng: chúng ta phải giả định rằng tắc nghẽn mạng, xếp hàng đợi và độ trễ không giới hạn sẽ xảy ra. Hệ quả là không có giá trị "đúng" nào cho timeout — chúng cần được xác định bằng thực nghiệm.

[^2]: Ngoại trừ có lẽ một Packet *keepalive* thỉnh thoảng, nếu tính năng TCP keepalive được bật.
[^3]: *Asynchronous Transfer Mode* (ATM) từng là đối thủ cạnh tranh của Ethernet vào thập niên 1980 [32], nhưng nó không được đón nhận rộng rãi bên ngoài các tổng đài lõi của mạng điện thoại. Nó không liên quan gì đến máy rút tiền tự động (*automatic teller machine*), mặc dù dùng chung từ viết tắt. Có lẽ ở một vũ trụ song song nào đó, internet được xây dựng dựa trên thứ gì đó giống ATM — ở vũ trụ đó, các cuộc gọi video qua internet hẳn đáng tin cậy hơn nhiều so với ở thế giới của chúng ta, vì chúng không bị rơi và trễ Packet.
[^4]: Các thỏa thuận kết nối ngang hàng (*peering agreements*) giữa các nhà cung cấp dịch vụ internet và việc thiết lập tuyến đường thông qua Giao thức Cổng Biên (*Border Gateway Protocol* — BGP) mang nhiều nét tương đồng với chuyển mạch kênh hơn là bản thân IP. Ở cấp độ này, có thể mua Bandwidth chuyên dụng. Tuy nhiên, định tuyến internet hoạt động ở cấp độ các mạng, chứ không phải các kết nối riêng lẻ giữa các máy chủ, và ở quy mô thời gian dài hơn nhiều.

## Đồng hồ không đáng tin cậy (Unreliable Clocks)

Đồng hồ và thời gian rất quan trọng. Các ứng dụng phụ thuộc vào đồng hồ theo nhiều cách để trả lời những câu hỏi như sau:

1. Yêu cầu này đã quá thời gian chờ (*timed out*) chưa?
2. Thời gian phản hồi ở phân vị thứ 99 (*99th percentile*) của dịch vụ này là bao nhiêu?
3. Dịch vụ này đã xử lý trung bình bao nhiêu truy vấn mỗi giây trong năm phút vừa qua?
4. Người dùng đã dành bao lâu trên trang web của chúng ta?
5. Bài viết này được xuất bản khi nào?
6. Vào ngày và giờ nào thì email nhắc nhở nên được gửi đi?
7. Khi nào mục nhập bộ nhớ đệm (*Cache*) này hết hạn?
8. Dấu thời gian (*timestamp*) trên thông báo lỗi này trong tệp nhật ký (*log file*) là gì?

Các ví dụ 1–4 đo lường **khoảng thời gian** (*durations* — ví dụ: khoảng thời gian giữa lúc một yêu cầu được gửi đi và lúc nhận được phản hồi), trong khi các ví dụ 5–8 mô tả **thời điểm** (*points in time* — các sự kiện xảy ra vào một ngày cụ thể, tại một giờ cụ thể).

Trong một hệ thống phân tán, thời gian là một vấn đề hóc búa, bởi vì giao tiếp không diễn ra tức thời: một thông điệp cần thời gian để đi qua mạng từ máy này sang máy khác. Thời điểm một thông điệp được nhận luôn muộn hơn thời điểm nó được gửi, nhưng do độ trễ biến thiên trong mạng, chúng ta không biết muộn hơn bao nhiêu. Thực tế này đôi khi khiến việc xác định thứ tự xảy ra của các sự kiện trở nên khó khăn khi có nhiều máy tham gia.

Hơn nữa, mỗi máy trên mạng đều có đồng hồ riêng, vốn là một thiết bị phần cứng thực thụ: thường là một bộ dao động tinh thể thạch anh (*quartz crystal oscillator*). Các thiết bị này không chính xác hoàn hảo, nên mỗi máy có khái niệm thời gian riêng, có thể chạy nhanh hơn hoặc chậm hơn một chút so với các máy khác. Có thể đồng bộ hóa các đồng hồ ở một mức độ nào đó: cơ chế được sử dụng phổ biến nhất là Giao thức Thời gian Mạng (*Network Time Protocol* — **NTP**), cho phép điều chỉnh đồng hồ máy tính theo thời gian được báo cáo bởi một nhóm máy chủ [37]. Các máy chủ này đến lượt mình lại lấy thời gian từ một nguồn chính xác hơn, chẳng hạn như bộ thu GPS.

### Đồng hồ đơn điệu so với Đồng hồ thời gian trong ngày (Monotonic Versus Time-of-Day Clocks)

Máy tính hiện đại có ít nhất hai loại đồng hồ khác nhau: *đồng hồ thời gian trong ngày (time-of-day clock)* và *đồng hồ đơn điệu (monotonic clock)*. Mặc dù cả hai đều đo thời gian, việc phân biệt chúng rất quan trọng vì chúng phục vụ các mục đích khác nhau.

#### Đồng hồ thời gian trong ngày (Time-of-day clocks)

Một đồng hồ thời gian trong ngày làm đúng những gì bạn kỳ vọng theo trực giác về một chiếc đồng hồ: nó trả về ngày và giờ hiện tại theo một lịch nào đó (còn được gọi là *wall-clock time* — thời gian đồng hồ treo tường). Ví dụ, `clock_gettime(CLOCK_REALTIME)` trên Linux[^5] và `System.currentTimeMillis()` trong Java trả về số giây (hoặc mili-giây) kể từ mốc thời gian (*epoch*): nửa đêm UTC ngày 1 tháng 1 năm 1970, theo lịch Gregory, không tính giây nhuận (*leap seconds*). Một số hệ thống sử dụng các ngày khác làm điểm tham chiếu.

Đồng hồ thời gian trong ngày thường được đồng bộ hóa với NTP, nghĩa là một dấu thời gian từ máy này (lý tưởng nhất) mang cùng ý nghĩa với một dấu thời gian trên máy khác. Tuy nhiên, đồng hồ thời gian trong ngày cũng có nhiều điểm kỳ quặc khác nhau, như được mô tả trong phần tiếp theo. Cụ thể, nếu đồng hồ cục bộ chạy quá nhanh so với máy chủ NTP, nó có thể bị buộc đặt lại và có vẻ như nhảy lùi về một thời điểm trước đó. Những bước nhảy này, cũng như việc chúng thường bỏ qua giây nhuận, khiến đồng hồ thời gian trong ngày không phù hợp để đo khoảng thời gian đã trôi qua [38]. Đồng hồ thời gian trong ngày trong lịch sử cũng từng có độ phân giải khá thô, ví dụ như nhảy tiến từng bước 10 ms trên các hệ thống Windows cũ hơn [39]. Trên các hệ thống gần đây, đây ít khi là vấn đề nữa.

#### Đồng hồ đơn điệu (Monotonic clocks)

Một **đồng hồ đơn điệu** phù hợp để đo một khoảng thời gian (*duration* / *time interval*), chẳng hạn như timeout hoặc thời gian phản hồi của một dịch vụ: chẳng hạn, `clock_gettime(CLOCK_MONOTONIC)` trên Linux và `System.nanoTime()` trong Java là các đồng hồ đơn điệu. Tên gọi này bắt nguồn từ việc chúng được đảm bảo luôn tiến về phía trước (trong khi một đồng hồ thời gian trong ngày có thể nhảy lùi về quá khứ).

Bạn có thể kiểm tra giá trị của đồng hồ đơn điệu tại một thời điểm, làm một việc gì đó, rồi kiểm tra lại đồng hồ tại một thời điểm sau đó. Hiệu số giữa hai giá trị cho bạn biết bao nhiêu thời gian đã trôi qua giữa hai lần kiểm tra. Tuy nhiên, giá trị tuyệt đối của đồng hồ là vô nghĩa: nó có thể là số nano-giây kể từ khi máy tính được khởi động, hoặc một con số tùy ý tương tự. Cụ thể, việc so sánh các giá trị đồng hồ đơn điệu từ hai máy tính khác nhau là hoàn toàn vô nghĩa, vì chúng không mang cùng ý nghĩa.

Trên một máy chủ có nhiều socket CPU, có thể có một bộ định thời (*timer*) riêng cho mỗi CPU, không nhất thiết phải đồng bộ với các CPU khác. Hệ điều hành bù đắp cho mọi sai lệch và cố gắng cung cấp một góc nhìn đơn điệu về đồng hồ cho các luồng ứng dụng, ngay cả khi chúng được lập lịch chạy trên các CPU khác nhau. Tuy nhiên, vẫn nên đón nhận sự đảm bảo về tính đơn điệu này với một sự thận trọng nhất định [40].

NTP có thể điều chỉnh tần số mà đồng hồ đơn điệu tiến lên phía trước (quá trình này gọi là *slewing the clock* — điều chỉnh tốc độ đồng hồ từ từ) nếu nó phát hiện tinh thể thạch anh cục bộ của máy tính đang chạy nhanh hơn hoặc chậm hơn máy chủ NTP. Theo mặc định, NTP cho phép tăng tốc hoặc làm chậm tốc độ đồng hồ tối đa 0,05%, nhưng NTP không thể làm cho đồng hồ đơn điệu nhảy vọt về phía trước hoặc lùi lại phía sau. Độ phân giải của đồng hồ đơn điệu thường khá tốt: trên hầu hết các hệ thống, chúng có thể đo các khoảng thời gian ở mức micro-giây hoặc nhỏ hơn.

Trong một hệ thống phân tán, việc sử dụng đồng hồ đơn điệu để đo thời gian đã trôi qua (ví dụ: timeout) thường là ổn, vì nó không giả định bất kỳ sự đồng bộ hóa nào giữa đồng hồ của các nút khác nhau và không nhạy cảm với các sai số nhỏ trong phép đo.

### Đồng bộ hóa đồng hồ và Độ chính xác (Clock Synchronization and Accuracy)

Đồng hồ đơn điệu không cần đồng bộ hóa, nhưng đồng hồ thời gian trong ngày cần được thiết lập theo một máy chủ NTP hoặc nguồn thời gian bên ngoài khác để trở nên hữu ích. Tiếc thay, các phương pháp của chúng ta để giúp một chiếc đồng hồ báo đúng giờ không hề đáng tin cậy hay chính xác như bạn mong đợi — đồng hồ phần cứng và NTP có thể là những thứ rất đỏng đảnh. Dưới đây chỉ là một vài ví dụ:

- Đồng hồ thạch anh trong máy tính không chính xác lắm: nó bị **trôi** (*drift* — chạy nhanh hơn hoặc chậm hơn mức lẽ ra phải thế). Độ trôi đồng hồ thay đổi tùy theo nhiệt độ của máy. Google giả định độ trôi đồng hồ là 200 ppm (phần triệu) cho các máy chủ của mình [41], tương đương với độ trôi 6 ms đối với đồng hồ được đồng bộ lại với máy chủ mỗi 30 giây, hoặc độ trôi 17 giây đối với đồng hồ được đồng bộ lại mỗi ngày một lần. Độ trôi này giới hạn độ chính xác tốt nhất có thể đạt được, ngay cả khi mọi thứ đều hoạt động bình thường.
- Nếu đồng hồ của máy tính chênh lệch quá nhiều so với máy chủ NTP, nó có thể từ chối đồng bộ hóa, hoặc đồng hồ cục bộ sẽ bị buộc đặt lại [37]. Bất kỳ ứng dụng nào quan sát thời gian trước và sau khi đặt lại này có thể thấy thời gian đi lùi hoặc đột ngột nhảy vọt về phía trước.
- Nếu một nút vô tình bị tường lửa (Firewall) chặn kết nối tới các máy chủ NTP, lỗi cấu hình này có thể không bị phát hiện trong một thời gian dài. Bằng chứng thực tế cho thấy điều này thực sự xảy ra ngoài đời.
- Sự đồng bộ hóa NTP chỉ có thể tốt bằng độ trễ mạng, nên có một giới hạn về độ chính xác của nó khi bạn đang ở trên một mạng bị tắc nghẽn với độ trễ Packet biến thiên. Một thí nghiệm cho thấy có thể đạt được sai số tối thiểu 35 ms khi đồng bộ hóa qua internet [42], mặc dù các đợt tăng đột biến thỉnh thoảng trong độ trễ mạng dẫn đến sai số khoảng một giây. Tùy vào cấu hình, độ trễ mạng lớn có thể khiến NTP client bỏ cuộc hoàn toàn.
- Một số máy chủ NTP bị sai hoặc cấu hình sai, báo cáo thời gian lệch hàng giờ đồng hồ [43, 44]. Các NTP client khá bền bỉ, vì chúng truy vấn nhiều máy chủ và bỏ qua các giá trị ngoại lai (*outliers*). Tuy vậy, việc đặt cược tính đúng đắn của hệ thống vào thời gian mà bạn được một người lạ trên internet báo cho vẫn có phần đáng lo ngại.
- **Giây nhuận (Leap seconds)** tạo ra một phút dài 59 giây hoặc 61 giây, điều này làm rối tung các giả định về thời gian trong các hệ thống không được thiết kế có tính đến giây nhuận [45]. Việc giây nhuận từng làm sập nhiều hệ thống lớn [38, 46] cho thấy các giả định sai lầm về đồng hồ có thể dễ dàng lẻn vào hệ thống đến mức nào. Cách tốt nhất để xử lý giây nhuận có thể là khiến các máy chủ NTP "nói dối", bằng cách thực hiện điều chỉnh giây nhuận dần dần trong suốt cả một ngày (gọi là *smearing* — dàn trải) [47, 48], mặc dù hành vi thực tế của máy chủ NTP rất khác nhau trong thực tế [49].
- Trong các máy ảo, đồng hồ phần cứng được ảo hóa, điều này đặt ra những thách thức bổ sung cho các ứng dụng cần giữ thời gian chính xác [50]. Khi một nhân CPU được chia sẻ giữa các máy ảo, mỗi VM bị tạm dừng trong hàng chục mili-giây trong khi một VM khác đang chạy. Từ góc nhìn của một ứng dụng, khoảng dừng này tự biểu hiện như thể đồng hồ đột ngột nhảy vọt về phía trước [26].
- Nếu bạn chạy phần mềm trên các thiết bị mà bạn không kiểm soát hoàn toàn (ví dụ: thiết bị di động hoặc thiết bị nhúng), bạn có lẽ không thể tin tưởng đồng hồ phần cứng của thiết bị chút nào. Một số người dùng cố tình chỉnh đồng hồ phần cứng sang ngày và giờ sai, ví dụ để lách các giới hạn thời gian trong trò chơi. Kết quả là đồng hồ có thể bị đặt về một thời điểm rất xa trong quá khứ hoặc tương lai.

Có thể đạt được độ chính xác đồng hồ rất cao nếu bạn đủ quan tâm để đầu tư nguồn lực đáng kể. Chẳng hạn, dự thảo quy định MiFID II của châu Âu dành cho các tổ chức tài chính yêu cầu tất cả các quỹ giao dịch tần suất cao (*high-frequency trading*) phải đồng bộ hóa đồng hồ của họ trong phạm vi 100 micro-giây so với UTC, nhằm giúp gỡ lỗi các bất thường thị trường như "sự cố sụt giảm chớp nhoáng" (*flash crashes*) và giúp phát hiện thao túng thị trường [51]. Độ chính xác như vậy có thể đạt được bằng cách sử dụng bộ thu GPS, Giao thức Thời gian Chính xác (*Precision Time Protocol* — **PTP**) [52], cùng việc triển khai và giám sát cẩn thận. Tuy nhiên, nó đòi hỏi nỗ lực và chuyên môn đáng kể, và có rất nhiều cách khiến việc đồng bộ đồng hồ gặp trục trặc. Nếu tiến trình nền (*daemon*) NTP của bạn bị cấu hình sai, hoặc tường lửa đang chặn lưu lượng NTP, sai số đồng hồ do trôi có thể nhanh chóng trở nên lớn.

### Dựa dẫm vào Đồng hồ đã đồng bộ hóa (Relying on Synchronized Clocks)

Vấn đề với đồng hồ là trong khi chúng có vẻ đơn giản và dễ sử dụng, chúng lại có một số lượng cạm bẫy đáng kinh ngạc: một ngày có thể không có đúng 86.400 giây, đồng hồ thời gian trong ngày có thể lùi lại trong thời gian, và thời gian trên một nút có thể rất khác so với thời gian trên một nút khác.

Trước đó trong chương này, chúng ta đã thảo luận về việc mạng làm rơi và làm trễ Packet một cách tùy ý. Mặc dù mạng cư xử tốt trong hầu hết thời gian, phần mềm phải được thiết kế dựa trên giả định rằng mạng thỉnh thoảng sẽ gặp lỗi, và phần mềm phải xử lý các lỗi đó một cách uyển chuyển. Điều tương tự cũng đúng với đồng hồ: mặc dù chúng hoạt động khá tốt trong hầu hết thời gian, phần mềm vững chắc cần phải chuẩn bị sẵn sàng để đối phó với đồng hồ sai.

Một phần của vấn đề là đồng hồ sai rất dễ bị bỏ qua không ai hay biết. Nếu CPU của một máy bị lỗi hoặc mạng của nó bị cấu hình sai, rất có thể nó sẽ không hoạt động chút nào, nên sẽ nhanh chóng được phát hiện và sửa chữa. Mặt khác, nếu đồng hồ thạch anh của nó bị lỗi hoặc NTP client của nó bị cấu hình sai, hầu hết mọi thứ vẫn có vẻ hoạt động bình thường, mặc dù đồng hồ của nó dần trôi ngày càng xa khỏi thực tế. Nếu một phần mềm nào đó đang dựa vào đồng hồ được đồng bộ hóa chính xác, kết quả nhiều khả năng sẽ là mất dữ liệu âm thầm và tinh vi hơn là một vụ sập hệ thống kịch tính [53, 54].

Do đó, nếu bạn sử dụng phần mềm đòi hỏi đồng hồ đồng bộ hóa, điều thiết yếu là bạn cũng phải giám sát cẩn thận độ lệch đồng hồ giữa tất cả các máy. Bất kỳ nút nào có đồng hồ trôi quá xa so với các nút khác nên bị tuyên bố là đã chết và loại khỏi cụm. Việc giám sát như vậy đảm bảo bạn phát hiện ra các đồng hồ hỏng trước khi chúng kịp gây ra quá nhiều thiệt hại.

#### Dấu thời gian để sắp xếp thứ tự sự kiện (Timestamps for ordering events)

Hãy xem xét một tình huống cụ thể mà ở đó việc dựa vào đồng hồ rất hấp dẫn, nhưng lại nguy hiểm: sắp xếp thứ tự các sự kiện trên nhiều nút. Ví dụ, nếu hai client cùng ghi vào một cơ sở dữ liệu phân tán, ai đến trước? Thao tác ghi nào là mới hơn?

Hình 8-3 minh họa một cách sử dụng nguy hiểm của đồng hồ thời gian trong ngày trong một cơ sở dữ liệu có mô hình nhân bản đa chính (*multi-leader replication* — ví dụ này tương tự Hình 5-9). Client A ghi `x = 1` trên nút 1; thao tác ghi được nhân bản sang nút 3; client B tăng `x` trên nút 3 (lúc này ta có `x = 2`); và cuối cùng, cả hai thao tác ghi đều được nhân bản sang nút 2.

> **Sơ đồ minh họa (Hình 8-3):**
> - Client A gửi `set x = 1` tới Node 1 (tại thời điểm 42.004 theo đồng hồ của Node 1).
> - Node 1 nhân bản `x = 1` sang Node 3.
> - Client B gửi `increment x += 1` tới Node 3 (tại thời điểm 42.003 theo đồng hồ của Node 3, vì đồng hồ Node 3 chậm hơn một chút). Kết quả là `x = 2` với dấu thời gian 42.003.
> - Cả hai thao tác ghi được nhân bản sang Node 2: Node 2 nhận `x = 1 (42.004)` và `x = 2 (42.003)`, nên tưởng rằng `x = 1` mới hơn và loại bỏ `x = 2`.
>
![Hình 8-3](images/fig_8_3.png)

> **Hình 8-3.** Thao tác ghi của client B về mặt nhân quả xảy ra sau thao tác ghi của client A, nhưng thao tác ghi của B lại có dấu thời gian sớm hơn.

Trong Hình 8-3, khi một thao tác ghi được nhân bản sang các nút khác, nó được gắn thẻ một dấu thời gian theo đồng hồ thời gian trong ngày trên nút nơi thao tác ghi bắt nguồn. Sự đồng bộ hóa đồng hồ trong ví dụ này là rất tốt: độ lệch (*skew*) giữa nút 1 và nút 3 nhỏ hơn 3 ms, có lẽ còn tốt hơn mức bạn có thể kỳ vọng trong thực tế.

Tuy vậy, các dấu thời gian trong Hình 8-3 vẫn thất bại trong việc sắp xếp đúng thứ tự các sự kiện: thao tác ghi `x = 1` có dấu thời gian là 42.004 giây, nhưng thao tác ghi `x = 2` có dấu thời gian là 42.003 giây, mặc dù `x = 2` rõ ràng xảy ra muộn hơn. Khi nút 2 nhận được hai sự kiện này, nó sẽ kết luận sai lầm rằng `x = 1` là giá trị mới hơn và loại bỏ thao tác ghi `x = 2`. Hệ quả là thao tác tăng giá trị của client B sẽ bị mất.

Chiến lược giải quyết xung đột này được gọi là **lần ghi cuối thắng (last write wins — LWW)**, và nó được sử dụng rộng rãi trong cả mô hình nhân bản đa chính lẫn các cơ sở dữ liệu không có nút chính (*leaderless databases*) như Cassandra [53] và Riak [54] (xem mục "Lần ghi cuối thắng (loại bỏ các thao tác ghi đồng thời)" ở trang 186). Một số triển khai tạo dấu thời gian trên client thay vì trên server, nhưng điều này không thay đổi các vấn đề cố hữu với LWW:

- Các thao tác ghi cơ sở dữ liệu có thể biến mất một cách bí ẩn: một nút có đồng hồ chạy chậm không thể ghi đè lên các giá trị đã được ghi trước đó bởi một nút có đồng hồ chạy nhanh cho đến khi khoảng lệch đồng hồ giữa các nút trôi qua [54, 55]. Kịch bản này có thể khiến một lượng dữ liệu tùy ý bị âm thầm loại bỏ mà không có bất kỳ lỗi nào được báo cáo cho ứng dụng.
- LWW không thể phân biệt giữa các thao tác ghi xảy ra tuần tự liên tiếp nhanh chóng (trong Hình 8-3, thao tác tăng của client B chắc chắn xảy ra sau thao tác ghi của client A) và các thao tác ghi thực sự đồng thời (không bên ghi nào biết về bên kia). Cần có các cơ chế theo dõi quan hệ nhân quả bổ sung, chẳng hạn như *version vectors*, để ngăn chặn vi phạm tính nhân quả (xem mục "Phát hiện các thao tác ghi đồng thời" ở trang 184).
- Có khả năng hai nút độc lập tạo ra các thao tác ghi có cùng dấu thời gian, đặc biệt khi đồng hồ chỉ có độ phân giải mili-giây. Cần có thêm một giá trị phân thắng bại (*tiebreaker value* — có thể đơn giản là một số ngẫu nhiên lớn) để giải quyết các xung đột như vậy, nhưng cách tiếp cận này cũng có thể dẫn đến vi phạm tính nhân quả [53].

Do đó, mặc dù việc giải quyết xung đột bằng cách giữ lại giá trị "mới nhất" và loại bỏ các giá trị khác rất hấp dẫn, điều quan trọng là phải nhận thức rằng định nghĩa về "mới nhất" phụ thuộc vào đồng hồ thời gian trong ngày cục bộ, thứ rất có thể bị sai. Ngay cả với các đồng hồ được đồng bộ hóa chặt chẽ qua NTP, bạn vẫn có thể gửi một Packet tại dấu thời gian 100 ms (theo đồng hồ của bên gửi) và khiến nó đến nơi tại dấu thời gian 99 ms (theo đồng hồ của bên nhận) — khiến sự việc trông như thể Packet đã đến nơi trước khi nó được gửi đi, một điều bất khả thi.

Liệu việc đồng bộ hóa NTP có thể được làm cho chính xác đủ mức những sự sắp xếp thứ tự sai lầm như vậy không thể xảy ra? Có lẽ là không, vì bản thân độ chính xác đồng bộ hóa của NTP bị giới hạn bởi thời gian khứ hồi mạng, bên cạnh các nguồn sai số khác như độ trôi thạch anh. Để sắp xếp thứ tự chính xác, bạn sẽ cần nguồn đồng hồ chính xác hơn đáng kể so với thứ bạn đang đo (cụ thể là độ trễ mạng).

Cái gọi là **đồng hồ logic (logical clocks)** [56, 57], vốn dựa trên các bộ đếm tăng dần thay vì tinh thể thạch anh dao động, là một giải pháp thay thế an toàn hơn để sắp xếp thứ tự các sự kiện (xem mục "Phát hiện các thao tác ghi đồng thời" ở trang 184). Đồng hồ logic không đo thời gian trong ngày hay số giây đã trôi qua, mà chỉ đo thứ tự tương đối của các sự kiện (liệu một sự kiện xảy ra trước hay sau một sự kiện khác). Ngược lại, đồng hồ thời gian trong ngày và đồng hồ đơn điệu, vốn đo thời gian thực tế trôi qua, còn được gọi là **đồng hồ vật lý (physical clocks)**. Chúng ta sẽ xem xét thêm về việc sắp xếp thứ tự trong mục "Đảm bảo thứ tự" ở trang 339.

#### Giá trị đọc đồng hồ có một khoảng tin cậy (Clock readings have a confidence interval)

Bạn có thể đọc được đồng hồ thời gian trong ngày của một máy với độ phân giải micro-giây hoặc thậm chí nano-giây. Nhưng ngay cả khi bạn có thể nhận được phép đo chi tiết đến vậy, điều đó không có nghĩa là giá trị đó thực sự chính xác đến độ tinh vi như thế. Thực tế, rất có thể là không — như đã đề cập trước đó, độ trôi ở một đồng hồ thạch anh kém chính xác có thể dễ dàng lên tới vài mili-giây, ngay cả khi bạn đồng bộ hóa với một máy chủ NTP trên mạng nội bộ mỗi phút một lần. Với một máy chủ NTP trên internet công cộng, độ chính xác tốt nhất có thể có lẽ chỉ ở mức hàng chục mili-giây, và sai số có thể dễ dàng vọt lên hơn 100 ms khi có tắc nghẽn mạng [57].

Do đó, việc coi một giá trị đọc đồng hồ là một điểm thời gian duy nhất là không hợp lý — nó giống một khoảng thời gian hơn, nằm trong một **khoảng tin cậy (confidence interval)**: chẳng hạn, một hệ thống có thể tin cậy 95% rằng thời gian hiện tại nằm giữa 10,3 và 10,5 giây sau mốc phút, nhưng nó không biết chính xác hơn thế [58]. Nếu chúng ta chỉ biết thời gian với sai số $\pm 100$ ms, các chữ số micro-giây trong dấu thời gian về cơ bản là vô nghĩa.

Giới hạn bất định (*uncertainty bound*) có thể được tính toán dựa trên nguồn thời gian của bạn. Nếu bạn có bộ thu GPS hoặc đồng hồ nguyên tử (cesi) gắn trực tiếp vào máy tính, phạm vi sai số dự kiến được nhà sản xuất báo cáo. Nếu bạn lấy thời gian từ một máy chủ, độ bất định dựa trên độ trôi thạch anh dự kiến kể từ lần đồng bộ cuối với máy chủ, cộng với độ bất định của máy chủ NTP, cộng với thời gian khứ hồi mạng tới máy chủ (ở mức xấp xỉ bậc nhất, và giả định bạn tin tưởng máy chủ đó).

Tiếc thay, hầu hết các hệ thống không phơi bày độ bất định này: ví dụ, khi bạn gọi `clock_gettime()`, giá trị trả về không cho bạn biết sai số dự kiến của dấu thời gian, nên bạn không biết liệu khoảng tin cậy của nó là năm mili-giây hay năm năm. Một ngoại lệ thú vị là **TrueTime API** của Google trong Spanner [41], vốn báo cáo tường minh khoảng tin cậy trên đồng hồ cục bộ. Khi bạn hỏi nó thời gian hiện tại, bạn nhận lại hai giá trị: `[earliest, latest]`, tương ứng là dấu thời gian sớm nhất có thể và muộn nhất có thể. Dựa trên các tính toán độ bất định của mình, đồng hồ biết rằng thời gian thực tế hiện tại nằm đâu đó trong khoảng đó. Độ rộng của khoảng này phụ thuộc, cùng với các yếu tố khác, vào việc đã bao lâu kể từ lần cuối đồng hồ thạch anh cục bộ được đồng bộ hóa với một nguồn đồng hồ chính xác hơn.

#### Đồng hồ đồng bộ hóa cho ảnh chụp nhanh toàn cục (Synchronized clocks for global snapshots)

Trong mục "Cô lập ảnh chụp nhanh và Đọc lặp lại được" ở trang 237, chúng ta đã thảo luận về *cô lập ảnh chụp nhanh (snapshot isolation)*, một tính năng rất hữu ích trong các cơ sở dữ liệu cần hỗ trợ cả các giao dịch đọc-ghi nhỏ, nhanh lẫn các giao dịch chỉ đọc lớn, chạy lâu (ví dụ: để sao lưu hoặc phân tích). Nó cho phép các giao dịch chỉ đọc nhìn thấy cơ sở dữ liệu ở một trạng thái nhất quán tại một thời điểm cụ thể, mà không cần khóa và gây cản trở các giao dịch đọc-ghi.

Triển khai phổ biến nhất của cô lập ảnh chụp nhanh đòi hỏi một mã định danh giao dịch (*transaction ID*) tăng đơn điệu. Nếu một thao tác ghi xảy ra muộn hơn ảnh chụp nhanh (tức là thao tác ghi có transaction ID lớn hơn ảnh chụp nhanh), thao tác ghi đó sẽ vô hình đối với giao dịch ảnh chụp nhanh. Trên một cơ sở dữ liệu đơn nút, một bộ đếm đơn giản là đủ để tạo transaction ID.

Tuy nhiên, khi một cơ sở dữ liệu được phân tán trên nhiều máy, có khả năng nằm ở nhiều trung tâm dữ liệu, một transaction ID tăng đơn điệu toàn cục (trên tất cả các phân vùng) rất khó tạo ra, vì nó đòi hỏi sự phối hợp. Transaction ID phải phản ánh tính nhân quả: nếu giao dịch B đọc một giá trị được ghi bởi giao dịch A, thì B phải có transaction ID cao hơn A — nếu không, ảnh chụp nhanh sẽ không nhất quán. Với rất nhiều giao dịch nhỏ, tốc độ cao, việc tạo transaction ID trong một hệ thống phân tán trở thành một nút thắt cổ chai không thể chấp nhận được.[^6]

Liệu chúng ta có thể dùng dấu thời gian từ các đồng hồ thời gian trong ngày đã đồng bộ hóa làm transaction ID không? Nếu chúng ta có thể làm cho sự đồng bộ hóa đủ tốt, chúng sẽ có các tính chất phù hợp: các giao dịch sau có dấu thời gian cao hơn. Vấn đề, tất nhiên, là sự bất định về độ chính xác của đồng hồ.

Spanner triển khai cô lập ảnh chụp nhanh xuyên suốt các trung tâm dữ liệu theo cách này [59, 60]. Nó sử dụng khoảng tin cậy của đồng hồ do TrueTime API báo cáo, và dựa trên nhận xét sau: nếu bạn có hai khoảng tin cậy, mỗi khoảng gồm một dấu thời gian sớm nhất và muộn nhất có thể ($A = [A_{\text{earliest}}, A_{\text{latest}}]$ và $B = [B_{\text{earliest}}, B_{\text{latest}}]$), và hai khoảng đó không chồng lấn nhau (tức là $A_{\text{earliest}} < A_{\text{latest}} < B_{\text{earliest}} < B_{\text{latest}}$), thì B chắc chắn xảy ra sau A — không thể nghi ngờ gì. Chỉ khi hai khoảng chồng lấn nhau thì chúng ta mới không chắc chắn A và B xảy ra theo thứ tự nào.

Để đảm bảo dấu thời gian giao dịch phản ánh tính nhân quả, Spanner cố tình chờ đợi một khoảng thời gian bằng độ dài của khoảng tin cậy trước khi xác nhận (*commit*) một giao dịch đọc-ghi. Bằng cách đó, nó đảm bảo rằng bất kỳ giao dịch nào có thể đọc dữ liệu đó đều diễn ra ở một thời điểm đủ muộn về sau, sao cho khoảng tin cậy của chúng không chồng lấn. Để giữ thời gian chờ ngắn nhất có thể, Spanner cần giữ độ bất định của đồng hồ nhỏ nhất có thể; cho mục đích này, Google triển khai một bộ thu GPS hoặc đồng hồ nguyên tử trong mỗi trung tâm dữ liệu, cho phép đồng bộ hóa đồng hồ trong phạm vi khoảng 7 ms [41].

Sử dụng đồng bộ hóa đồng hồ cho ngữ nghĩa giao dịch phân tán là một lĩnh vực đang được tích cực nghiên cứu [57, 61, 62]. Những ý tưởng này rất thú vị, nhưng chúng vẫn chưa được triển khai trong các cơ sở dữ liệu phổ thông bên ngoài Google.

### Tạm dừng tiến trình (Process Pauses)

Hãy xem xét một ví dụ khác về việc sử dụng đồng hồ nguy hiểm trong một hệ thống phân tán. Giả sử bạn có một cơ sở dữ liệu với một leader duy nhất cho mỗi phân vùng. Chỉ leader mới được phép chấp nhận các thao tác ghi. Làm thế nào một nút biết rằng mình vẫn là leader (rằng nó chưa bị các nút khác tuyên bố là đã chết), và rằng nó có thể chấp nhận các thao tác ghi một cách an toàn?

Một lựa chọn là để leader xin một **quyền thuê (lease)** từ các nút khác, thứ tương tự như một khóa có timeout [63]. Chỉ một nút có thể giữ quyền thuê tại bất kỳ thời điểm nào — do đó, khi một nút có được quyền thuê, nó biết mình là leader trong một khoảng thời gian nào đó, cho đến khi quyền thuê hết hạn. Để tiếp tục làm leader, nút đó phải định kỳ gia hạn quyền thuê trước khi nó hết hạn. Nếu nút bị lỗi, nó ngừng gia hạn quyền thuê, nên một nút khác có thể tiếp quản khi quyền thuê hết hạn. Bạn có thể hình dung vòng lặp xử lý yêu cầu trông giống như sau:

> `while (true) {`
> `    request = getIncomingRequest();`
> `    // Đảm bảo quyền thuê luôn còn lại ít nhất 10 giây`
> `    if (lease.expiryTimeMillis - System.currentTimeMillis() < 10000) {`
> `        lease = lease.renew();`
> `    }`
> `    if (lease.isValid()) {`
> `        process(request);`
> `    }`
> `}`

Đoạn mã này có gì sai? Thứ nhất, nó dựa vào các đồng hồ được đồng bộ hóa: thời điểm hết hạn trên quyền thuê được thiết lập bởi một máy khác (nơi thời điểm hết hạn có thể được tính bằng thời gian hiện tại cộng thêm 30 giây, chẳng hạn), và nó đang được so sánh với đồng hồ hệ thống cục bộ. Nếu các đồng hồ bị lệch nhau hơn vài giây, đoạn mã này sẽ bắt đầu hành xử kỳ quặc.

Thứ hai, ngay cả khi chúng ta thay đổi giao thức để chỉ sử dụng đồng hồ đơn điệu cục bộ, vẫn còn một vấn đề khác: đoạn mã giả định rằng có rất ít thời gian trôi qua giữa thời điểm nó kiểm tra thời gian (`System.currentTimeMillis()`) và thời điểm yêu cầu được xử lý (`process(request)`). Thông thường đoạn mã này chạy rất nhanh, nên khoảng đệm 10 giây là quá đủ để đảm bảo quyền thuê không hết hạn giữa chừng khi đang xử lý một yêu cầu.

Tuy nhiên, điều gì xảy ra nếu có một **khoảng dừng bất ngờ** trong quá trình thực thi của chương trình? Ví dụ, hãy tưởng tượng luồng (*thread*) dừng lại 15 giây quanh dòng `lease.isValid()` trước khi cuối cùng mới tiếp tục. Trong trường hợp đó, rất có khả năng quyền thuê đã hết hạn vào lúc yêu cầu được xử lý, và một nút khác đã tiếp quản làm leader rồi. Tuy nhiên, không có gì báo cho luồng này biết rằng nó đã bị tạm dừng lâu như vậy, nên đoạn mã này sẽ không nhận ra quyền thuê đã hết hạn cho đến lần lặp tiếp theo của vòng lặp — mà đến lúc đó, nó có thể đã làm điều gì đó không an toàn khi xử lý yêu cầu mất rồi.

Liệu giả định rằng một luồng có thể bị tạm dừng lâu như vậy có điên rồ không? Tiếc là không. Có nhiều lý do khiến điều này có thể xảy ra:

- Nhiều môi trường thực thi ngôn ngữ lập trình (như Máy ảo Java — JVM) có bộ thu gom rác (**garbage collector — GC**) thỉnh thoảng cần phải dừng tất cả các luồng đang chạy. Những khoảng dừng GC "dừng cả thế giới" (*stop-the-world*) này đôi khi được biết là kéo dài tới vài phút [64]! Ngay cả những bộ thu gom rác được gọi là "đồng thời" (*concurrent*) như CMS của HotSpot JVM cũng không thể chạy song song hoàn toàn với mã ứng dụng — ngay cả chúng cũng cần phải dừng cả thế giới theo định kỳ [65]. Mặc dù các khoảng dừng thường có thể được giảm bớt bằng cách thay đổi mẫu cấp phát bộ nhớ hoặc tinh chỉnh cấu hình GC [66], chúng ta phải giả định điều tồi tệ nhất nếu muốn đưa ra các đảm bảo vững chắc.
- Trong các môi trường ảo hóa, một máy ảo có thể bị **tạm ngưng** (*suspended* — tạm dừng thực thi tất cả các tiến trình và lưu nội dung bộ nhớ ra đĩa) và **khôi phục** (*resumed* — nạp lại nội dung bộ nhớ và tiếp tục thực thi). Khoảng dừng này có thể xảy ra tại bất kỳ thời điểm nào trong quá trình thực thi của một tiến trình và có thể kéo dài tùy ý. Tính năng này đôi khi được dùng để di trú sống (*live migration*) các máy ảo từ máy chủ vật lý này sang máy chủ vật lý khác mà không cần khởi động lại, trong trường hợp đó độ dài khoảng dừng phụ thuộc vào tốc độ các tiến trình đang ghi vào bộ nhớ [67]. Trên các thiết bị người dùng cuối như máy tính xách tay, việc thực thi cũng có thể bị tạm ngưng và khôi phục tùy ý, ví dụ khi người dùng đóng nắp máy tính.
- Khi hệ điều hành chuyển ngữ cảnh (*context-switch*) sang một luồng khác, hoặc khi trình siêu giám sát (*hypervisor*) chuyển sang một máy ảo khác (khi chạy trong máy ảo), luồng đang chạy hiện tại có thể bị tạm dừng tại bất kỳ điểm tùy ý nào trong mã. Trong trường hợp máy ảo, thời gian CPU tiêu tốn cho các máy ảo khác được gọi là *steal time*. Nếu máy đang chịu tải nặng — tức là có một hàng dài các luồng đang chờ chạy — có thể mất một khoảng thời gian trước khi luồng bị tạm dừng được chạy lại.
- Nếu ứng dụng thực hiện truy cập đĩa đồng bộ (*synchronous disk access*), một luồng có thể bị tạm dừng để chờ một thao tác I/O đĩa chậm hoàn tất [68]. Trong nhiều ngôn ngữ, truy cập đĩa có thể xảy ra một cách bất ngờ, ngay cả khi mã nguồn không đề cập tường minh đến việc truy cập tệp — ví dụ, bộ nạp lớp của Java (*classloader*) nạp lười (*lazily*) các tệp class khi chúng được sử dụng lần đầu, điều có thể xảy ra bất cứ lúc nào trong quá trình chạy chương trình. Các khoảng dừng I/O và khoảng dừng GC thậm chí có thể cấu kết với nhau để cộng dồn độ trễ [69]. Nếu "đĩa" thực chất là một hệ thống tệp mạng hoặc thiết bị khối qua mạng (như EBS của Amazon), độ trễ I/O còn chịu thêm sự biến thiên của độ trễ mạng [29].
- Nếu hệ điều hành được cấu hình cho phép tráo đổi ra đĩa (*swapping to disk* / *paging*), một lần truy cập bộ nhớ đơn giản có thể dẫn đến lỗi trang (*page fault*) đòi hỏi phải nạp một trang từ đĩa vào bộ nhớ. Luồng bị tạm dừng trong khi thao tác I/O chậm chạp này diễn ra. Nếu áp lực bộ nhớ cao, điều này đến lượt nó có thể đòi hỏi một trang khác phải bị đẩy ra đĩa. Trong những tình huống cực đoan, hệ điều hành có thể dành phần lớn thời gian để tráo đổi trang vào và ra khỏi bộ nhớ mà chẳng làm được mấy việc thực chất (hiện tượng này gọi là *thrashing*). Để tránh vấn đề này, tính năng paging thường bị tắt trên các máy chủ (nếu bạn thà hủy một tiến trình để giải phóng bộ nhớ còn hơn chịu rủi ro thrashing).
- Một tiến trình Unix có thể bị tạm dừng bằng cách gửi cho nó tín hiệu `SIGSTOP`, ví dụ bằng cách nhấn Ctrl-Z trong shell. Tín hiệu này ngay lập tức ngăn tiến trình nhận thêm bất kỳ chu kỳ CPU nào cho đến khi nó được tiếp tục bằng `SIGCONT`, lúc đó nó tiếp tục chạy tại nơi nó đã dừng lại. Ngay cả khi môi trường của bạn bình thường không sử dụng `SIGSTOP`, nó vẫn có thể bị gửi nhầm bởi một kỹ sư vận hành.

Tất cả những sự kiện này có thể chiếm quyền ưu tiên (*preempt*) của luồng đang chạy tại bất kỳ điểm nào và tiếp tục cho nó chạy lại vào một thời điểm sau đó, mà luồng thậm chí không hề hay biết. Vấn đề này tương tự như việc làm cho mã đa luồng trên một máy đơn trở nên an toàn luồng (*thread-safe*): bạn không thể giả định bất cứ điều gì về thời gian, bởi vì việc chuyển ngữ cảnh tùy ý và xử lý song song (parallelism) có thể xảy ra.

Khi viết mã đa luồng trên một máy đơn, chúng ta có các công cụ khá tốt để làm cho nó an toàn luồng: mutex, semaphore, bộ đếm nguyên tử (*atomic counters*), cấu trúc dữ liệu không khóa (*lock-free data structures*), hàng đợi chặn (*blocking queues*), v.v. Tiếc thay, những công cụ này không chuyển đổi trực tiếp sang hệ thống phân tán được, bởi vì một hệ thống phân tán không có bộ nhớ dùng chung — chỉ có các thông điệp được gửi qua một mạng không đáng tin cậy.

Một nút trong hệ thống phân tán phải giả định rằng quá trình thực thi của nó có thể bị tạm dừng trong một khoảng thời gian đáng kể tại bất kỳ điểm nào, ngay cả ở giữa một hàm. Trong suốt khoảng dừng đó, phần còn lại của thế giới vẫn tiếp tục chuyển động và thậm chí có thể tuyên bố nút bị tạm dừng là đã chết vì nó không phản hồi. Cuối cùng, nút bị tạm dừng có thể tiếp tục chạy, mà thậm chí không nhận ra rằng mình vừa "ngủ quên" cho đến khi nó kiểm tra đồng hồ vào lúc nào đó sau này.

#### Đảm bảo thời gian phản hồi (Response time guarantees)

Trong nhiều ngôn ngữ lập trình và hệ điều hành, các luồng và tiến trình có thể tạm dừng trong một khoảng thời gian không giới hạn, như đã thảo luận. Những nguyên nhân gây tạm dừng đó có thể bị loại bỏ nếu bạn cố gắng đủ nhiều.

Một số phần mềm chạy trong các môi trường mà việc không phản hồi trong một khoảng thời gian quy định có thể gây ra thiệt hại nghiêm trọng: các máy tính điều khiển máy bay, tên lửa, rô-bốt, ô tô và các vật thể vật lý khác phải phản hồi nhanh chóng và dễ đoán đối với các tín hiệu đầu vào từ cảm biến của chúng. Trong các hệ thống này, có một thời hạn (*deadline*) quy định mà phần mềm phải phản hồi trước lúc đó; nếu nó không đáp ứng được thời hạn, điều đó có thể gây ra hỏng hóc toàn bộ hệ thống. Đây là những hệ thống được gọi là **hệ thống thời gian thực cứng (hard real-time systems)**.

> **Thời gian thực có thực sự là "thời gian thực" không?**
>
> Trong các hệ thống nhúng, *thời gian thực (real-time)* có nghĩa là một hệ thống được thiết kế và kiểm thử cẩn thận để đáp ứng các đảm bảo thời gian quy định trong mọi hoàn cảnh. Ý nghĩa này trái ngược với cách dùng mơ hồ hơn của thuật ngữ *real-time* trên web, nơi nó mô tả các máy chủ đẩy dữ liệu tới client và xử lý luồng mà không có ràng buộc thời gian phản hồi cứng (xem Chương 11).

Ví dụ, nếu các cảm biến trên xe hơi của bạn phát hiện bạn đang gặp tai nạn, bạn hẳn không muốn việc bung túi khí bị trì hoãn do một khoảng dừng GC không đúng lúc trong hệ thống kích hoạt túi khí.

Việc cung cấp các đảm bảo thời gian thực trong một hệ thống đòi hỏi sự hỗ trợ từ tất cả các tầng của ngăn xếp phần mềm: cần một hệ điều hành thời gian thực (**RTOS**) cho phép lập lịch các tiến trình với lượng thời gian CPU được đảm bảo cấp phát trong các khoảng thời gian quy định; các hàm thư viện phải ghi rõ thời gian thực thi trường hợp xấu nhất (*worst-case execution times*); việc cấp phát bộ nhớ động có thể bị hạn chế hoặc cấm hoàn toàn (có tồn tại các bộ thu gom rác thời gian thực, nhưng ứng dụng vẫn phải đảm bảo không giao cho GC quá nhiều việc để làm); và một khối lượng lớn công việc kiểm thử và đo lường phải được thực hiện để đảm bảo các cam kết đang được đáp ứng.

Tất cả những điều này đòi hỏi một lượng lớn công sức bổ sung và hạn chế nghiêm ngặt phạm vi các ngôn ngữ lập trình, thư viện và công cụ có thể sử dụng (vì hầu hết các ngôn ngữ và công cụ không cung cấp đảm bảo thời gian thực). Vì những lý do này, việc phát triển các hệ thống thời gian thực rất đắt đỏ, và chúng thường được sử dụng phổ biến nhất trong các thiết bị nhúng an toàn tối quan trọng (*safety-critical*). Hơn nữa, "thời gian thực" không đồng nghĩa với "hiệu năng cao" — trên thực tế, các hệ thống thời gian thực có thể có Throughput thấp hơn, vì chúng phải ưu tiên phản hồi đúng hạn lên trên hết thảy (xem thêm mục "Độ trễ và Mức sử dụng tài nguyên" ở trang 286).

Đối với hầu hết các hệ thống xử lý dữ liệu phía máy chủ (*server-side*), các đảm bảo thời gian thực đơn giản là không kinh tế và không phù hợp. Hệ quả là các hệ thống này phải chịu đựng các khoảng dừng và sự bất ổn định của đồng hồ xuất phát từ việc vận hành trong một môi trường không phải thời gian thực.

#### Giới hạn tác động của việc thu gom rác (Limiting the impact of garbage collection)

Tác động tiêu cực của các khoảng dừng tiến trình có thể được giảm thiểu mà không cần viện đến các đảm bảo lập lịch thời gian thực đắt đỏ. Các môi trường thực thi ngôn ngữ có một mức độ linh hoạt nhất định xung quanh thời điểm chúng lập lịch thu gom rác, bởi vì chúng có thể theo dõi tốc độ cấp phát đối tượng và lượng bộ nhớ trống còn lại theo thời gian.

Một ý tưởng mới nổi là coi các khoảng dừng GC như những đợt ngừng hoạt động có kế hoạch ngắn hạn của một nút, và để các nút khác xử lý yêu cầu từ client trong khi một nút đang thu gom rác. Nếu môi trường thực thi có thể cảnh báo ứng dụng rằng một nút sắp cần một khoảng dừng GC, ứng dụng có thể ngừng gửi các yêu cầu mới tới nút đó, đợi nó xử lý xong các yêu cầu đang dở dang, rồi thực hiện GC trong khi không có yêu cầu nào đang được xử lý. Mẹo này che giấu các khoảng dừng GC khỏi client và giảm các phân vị cao của thời gian phản hồi [70, 71]. Một số hệ thống giao dịch tài chính nhạy cảm với Latency [72] sử dụng cách tiếp cận này.

Một biến thể của ý tưởng này là chỉ sử dụng bộ thu gom rác cho các đối tượng vòng đời ngắn (vốn thu gom rất nhanh) và khởi động lại các tiến trình theo định kỳ, trước khi chúng tích tụ đủ các đối tượng vòng đời dài đòi hỏi một lần GC toàn phần (*full GC*) [65, 73]. Có thể khởi động lại từng nút một, và chuyển lưu lượng ra khỏi nút trước khi thực hiện khởi động lại có kế hoạch, giống như trong một lần nâng cấp cuốn chiếu (xem Chương 4).

Những biện pháp này không thể ngăn chặn hoàn toàn các khoảng dừng thu gom rác, nhưng chúng có thể giảm thiểu một cách hữu ích tác động của chúng lên ứng dụng.

[^5]: Mặc dù đồng hồ này được gọi là `real-time` (thời gian thực), nó không liên quan gì đến các hệ thống điều hành thời gian thực, như đã thảo luận trong mục "Đảm bảo thời gian phản hồi" ở trang 298.
[^6]: Có những bộ tạo số tuần tự phân tán, chẳng hạn như Snowflake của Twitter, tạo ra các ID duy nhất tăng xấp xỉ đơn điệu theo cách có thể mở rộng (ví dụ: bằng cách cấp phát các khối không gian ID cho các nút khác nhau). Tuy nhiên, chúng thường không thể đảm bảo một thứ tự nhất quán với tính nhân quả, vì quy mô thời gian mà các khối ID được gán dài hơn quy mô thời gian của các thao tác đọc và ghi cơ sở dữ liệu. Xem thêm mục "Đảm bảo thứ tự" ở trang 339.

## Tri thức, Sự thật và Lời nói dối (Knowledge, Truth, and Lies)

Từ đầu chương đến giờ, chúng ta đã khám phá những điểm khác biệt giữa hệ thống phân tán và các chương trình chạy trên một máy tính đơn lẻ: không có bộ nhớ dùng chung, chỉ có việc truyền thông điệp qua một mạng không đáng tin cậy với độ trễ biến thiên, và các hệ thống có thể gặp phải hỏng hóc một phần, đồng hồ không đáng tin cậy cũng như các khoảng dừng xử lý.

Hậu quả của tất cả những vấn đề này gây mất phương hướng sâu sắc nếu bạn chưa quen với hệ thống phân tán. Một nút trong mạng không thể biết chắc chắn bất cứ điều gì — nó chỉ có thể đưa ra phỏng đoán dựa trên các thông điệp mà nó nhận được (hoặc không nhận được) qua mạng. Một nút chỉ có thể tìm hiểu trạng thái của một nút khác (nó đang lưu trữ dữ liệu gì, liệu nó có đang hoạt động bình thường không, v.v.) bằng cách trao đổi thông điệp với nút đó. Nếu một nút ở xa không phản hồi, không có cách nào biết được nó đang ở trạng thái nào, vì các sự cố trong mạng không thể phân biệt một cách đáng tin cậy với các sự cố tại một nút.

Những cuộc thảo luận về các hệ thống này gần như mang tính triết học: Chúng ta biết điều gì là đúng hay sai trong hệ thống của mình? Chúng ta có thể chắc chắn đến mức nào về tri thức đó, nếu các cơ chế nhận thức và đo lường đều không đáng tin cậy? Liệu các hệ thống phần mềm có nên tuân theo những quy luật mà chúng ta kỳ vọng ở thế giới vật lý, chẳng hạn như nhân và quả?

May mắn thay, chúng ta không cần phải đi xa đến mức tìm hiểu ý nghĩa của cuộc sống. Trong một hệ thống phân tán, chúng ta có thể phát biểu rõ các giả định mình đưa ra về hành vi (gọi là **mô hình hệ thống — system model**) và thiết kế hệ thống thực tế sao cho nó đáp ứng các giả định đó. Các thuật toán có thể được chứng minh là hoạt động chính xác trong một mô hình hệ thống nhất định. Điều này có nghĩa là hành vi đáng tin cậy hoàn toàn có thể đạt được, ngay cả khi mô hình hệ thống bên dưới cung cấp rất ít đảm bảo.

Tuy nhiên, mặc dù có thể làm cho phần mềm hành xử tốt trong một mô hình hệ thống không đáng tin cậy, việc đó không hề đơn giản. Trong phần còn lại của chương này, chúng ta sẽ khám phá sâu hơn các khái niệm về tri thức và sự thật trong hệ thống phân tán, điều sẽ giúp chúng ta tư duy về các loại giả định có thể đưa ra và các đảm bảo mà mình có thể muốn cung cấp. Trong Chương 9, chúng ta sẽ tiếp tục xem xét một số ví dụ về các thuật toán hệ thống phân tán cung cấp những đảm bảo cụ thể dưới những giả định cụ thể.

### Sự thật được định nghĩa bởi Đa số (The Truth Is Defined by the Majority)

Hãy tưởng tượng một mạng có lỗi bất đối xứng (*asymmetric fault*): một nút có thể nhận tất cả các thông điệp gửi đến nó, nhưng bất kỳ thông điệp nào đi ra từ nút đó đều bị rơi hoặc bị trễ [19]. Mặc dù nút đó đang hoạt động hoàn toàn bình thường và đang nhận yêu cầu từ các nút khác, các nút khác không thể nghe thấy phản hồi của nó. Sau một khoảng timeout, các nút khác tuyên bố nó đã chết, vì chúng không nghe được tin tức gì từ nút đó. Tình huống diễn ra như một cơn ác mộng: nút bị ngắt kết nối một nửa bị kéo ra nghĩa địa, vừa giãy giụa vừa hét lên "Tôi chưa chết!" — nhưng vì không ai nghe thấy tiếng hét của nó, đám tang vẫn tiếp tục diễn ra với sự quyết tâm lạnh lùng.

Trong một kịch bản ít ác mộng hơn một chút, nút bị ngắt kết nối một nửa có thể nhận ra rằng các thông điệp mình gửi đi không được các nút khác xác nhận, và do đó hiểu rằng hẳn phải có lỗi trong mạng. Dẫu vậy, nút đó vẫn bị các nút khác tuyên bố nhầm là đã chết, và nó không thể làm gì để thay đổi điều đó.

Trong một kịch bản thứ ba, hãy tưởng tượng một nút trải qua một khoảng dừng thu gom rác *stop-the-world* kéo dài. Tất cả các luồng của nút bị GC chiếm quyền và tạm dừng trong một phút, hệ quả là không có yêu cầu nào được xử lý và không có phản hồi nào được gửi đi. Các nút khác chờ đợi, thử lại, mất kiên nhẫn, và cuối cùng tuyên bố nút đó đã chết rồi đưa nó lên xe tang. Cuối cùng, quá trình GC kết thúc và các luồng của nút tiếp tục chạy như thể chưa có chuyện gì xảy ra. Các nút khác ngỡ ngàng khi thấy nút tưởng đã chết bất ngờ ngóc đầu dậy khỏi quan tài, hoàn toàn khỏe mạnh, và bắt đầu vui vẻ trò chuyện với những người xung quanh. Ban đầu, nút vừa chạy GC thậm chí còn không nhận ra cả một phút đã trôi qua và mình đã bị tuyên bố là đã chết — từ góc nhìn của nó, hầu như chẳng có chút thời gian nào trôi qua kể từ lần cuối nó nói chuyện với các nút khác.

Bài học rút ra từ những câu chuyện này là một nút không nhất thiết có thể tin vào phán đoán của chính mình về một tình huống. Một hệ thống phân tán không thể dựa hoàn toàn vào một nút đơn lẻ, bởi vì một nút có thể bị lỗi bất cứ lúc nào, có khả năng khiến hệ thống bị kẹt và không thể phục hồi. Thay vào đó, nhiều thuật toán phân tán dựa vào một **quorum**, tức là việc bỏ phiếu giữa các nút (xem mục "Quorum cho việc đọc và ghi" ở trang 179): các quyết định đòi hỏi một số lượng phiếu bầu tối thiểu nào đó từ nhiều nút nhằm giảm sự phụ thuộc vào bất kỳ nút cụ thể nào.

Điều đó bao gồm cả các quyết định về việc tuyên bố một nút đã chết. Nếu một quorum các nút tuyên bố một nút khác đã chết, thì nút đó *bắt buộc* phải bị coi là đã chết, ngay cả khi bản thân nút đó vẫn cảm thấy mình đang rất sống động. Nút cá nhân đó phải tuân theo quyết định của quorum và rút lui.

Phổ biến nhất, quorum là một **đa số tuyệt đối** gồm hơn một nửa số nút (mặc dù các loại quorum khác cũng có thể tồn tại). Một quorum đa số cho phép hệ thống tiếp tục hoạt động nếu các nút riêng lẻ bị lỗi (với ba nút, có thể chịu được một lỗi; với năm nút, có thể chịu được hai lỗi). Tuy nhiên, nó vẫn an toàn, bởi vì chỉ có thể có duy nhất một đa số trong hệ thống — không thể cùng lúc tồn tại hai đa số có quyết định trái ngược nhau. Chúng ta sẽ thảo luận chi tiết hơn về việc sử dụng quorum khi đi vào các thuật toán đồng thuận (*consensus*) ở Chương 9.

### Nút chính và Khóa (The leader and the lock)

Thường xuyên, một hệ thống đòi hỏi chỉ được phép có duy nhất một thực thể nắm giữ một vai trò nào đó. Ví dụ:

- Chỉ một nút được phép làm leader cho một phân vùng cơ sở dữ liệu, để tránh hiện tượng *chia tách não bộ (split brain)* (xem mục "Xử lý sự cố mất nút" ở trang 156).
- Chỉ một giao dịch hoặc client được phép giữ khóa cho một tài nguyên hoặc đối tượng cụ thể, để ngăn việc ghi đồng thời vào nó và làm hỏng dữ liệu.
- Chỉ một người dùng được phép đăng ký một tên người dùng (*username*) cụ thể, vì username phải định danh duy nhất cho một người dùng.

Việc triển khai điều này trong một hệ thống phân tán đòi hỏi sự cẩn trọng: ngay cả khi một nút tin rằng mình là "người được chọn" (leader của phân vùng, chủ sở hữu của khóa, bộ xử lý yêu cầu cho người dùng đã giành được username thành công), điều đó không nhất thiết có nghĩa là một quorum các nút đồng ý! Một nút có thể trước đây từng là leader, nhưng nếu các nút khác tuyên bố nó đã chết trong thời gian đó (ví dụ: do gián đoạn mạng hoặc khoảng dừng GC), nó có thể đã bị giáng chức và một leader khác có thể đã được bầu lên rồi.

Nếu một nút tiếp tục hành động như "người được chọn", mặc dù đa số các nút đã tuyên bố nó đã chết, nó có thể gây ra sự cố trong một hệ thống không được thiết kế cẩn thận. Một nút như vậy có thể gửi thông điệp tới các nút khác với tư cách tự phong của mình, và nếu các nút khác tin nó, toàn bộ hệ thống có thể làm điều gì đó sai trái.

Ví dụ, Hình 8-4 cho thấy một lỗi hỏng dữ liệu do triển khai khóa không đúng cách. (Lỗi này không phải lý thuyết suông: HBase từng gặp phải vấn đề này [74, 75].) Giả sử bạn muốn đảm bảo rằng một tệp trong dịch vụ lưu trữ chỉ có thể được truy cập bởi một client tại một thời điểm, vì nếu nhiều client cố ghi vào nó, tệp sẽ bị hỏng. Bạn cố gắng triển khai điều này bằng cách yêu cầu client phải xin một quyền thuê (*lease*) từ dịch vụ khóa trước khi truy cập tệp.

> **Sơ đồ minh họa (Hình 8-4):**
> - Client 1 xin quyền thuê (get lease) từ Lock service (khóa thuộc về Client 1).
> - Client 1 gặp khoảng dừng GC *stop-the-world* kéo dài; trong lúc đó quyền thuê hết hạn (lease expired).
> - Client 2 xin quyền thuê từ Lock service và được cấp (khóa thuộc về Client 2), rồi ghi dữ liệu vào Storage.
> - Client 1 tỉnh dậy sau GC, vẫn tưởng mình đang giữ quyền thuê hợp lệ, và tiến hành ghi vào Storage, làm hỏng tệp dữ liệu.
>
![Hình 8-4](images/fig_8_4.png)

> **Hình 8-4.** Triển khai sai một khóa phân tán: client 1 tin rằng mình vẫn có quyền thuê hợp lệ, mặc dù nó đã hết hạn, và do đó làm hỏng một tệp trong bộ lưu trữ.

Vấn đề này là một ví dụ về những gì chúng ta đã thảo luận trong mục "Tạm dừng tiến trình" ở trang 295: nếu client đang giữ quyền thuê bị tạm dừng quá lâu, quyền thuê của nó sẽ hết hạn. Một client khác có thể xin được quyền thuê cho cùng tệp đó, và bắt đầu ghi vào tệp. Khi client bị tạm dừng quay trở lại, nó tin (một cách sai lầm) rằng mình vẫn có quyền thuê hợp lệ và tiếp tục ghi vào tệp. Kết quả là các thao tác ghi của hai client đụng độ nhau và làm hỏng tệp.

#### Thẻ rào chắn (Fencing tokens)

Khi sử dụng khóa hoặc quyền thuê để bảo vệ quyền truy cập vào một tài nguyên nào đó, chẳng hạn như dịch vụ lưu trữ tệp trong Hình 8-4, chúng ta cần đảm bảo rằng một nút đang mang niềm tin sai lầm mình là "người được chọn" không thể phá hoại phần còn lại của hệ thống. Một kỹ thuật khá đơn giản đạt được mục tiêu này được gọi là **rào chắn (fencing)**, và được minh họa trong Hình 8-5.

> **Sơ đồ minh họa (Hình 8-5):**
> - Client 1 xin quyền thuê từ Lock service và nhận được thẻ rào chắn `token: 33`.
> - Client 1 gặp khoảng dừng GC *stop-the-world*; quyền thuê hết hạn.
> - Client 2 xin quyền thuê từ Lock service và nhận được `token: 34`, sau đó gửi yêu cầu ghi kèm `token: 34` tới Storage (được chấp nhận).
> - Client 1 tỉnh dậy và gửi yêu cầu ghi kèm `token: 33` tới Storage; Storage từ chối yêu cầu này vì đã xử lý một thao tác ghi với thẻ mới hơn (`34`).
>
![Hình 8-5](images/fig_8_5.png)

> **Hình 8-5.** Làm cho việc truy cập bộ lưu trữ trở nên an toàn bằng cách chỉ cho phép các thao tác ghi theo thứ tự tăng dần của thẻ rào chắn (*fencing tokens*).

Hãy giả định rằng mỗi lần máy chủ khóa cấp một khóa hoặc quyền thuê, nó cũng trả về một **thẻ rào chắn (fencing token)**, là một con số tăng lên mỗi khi một khóa được cấp (ví dụ: được tăng bởi dịch vụ khóa). Sau đó, chúng ta có thể yêu cầu rằng mỗi khi một client gửi yêu cầu ghi tới dịch vụ lưu trữ, nó phải đính kèm fencing token hiện tại của mình.

Trong Hình 8-5, client 1 nhận được quyền thuê với token là 33, nhưng sau đó nó rơi vào một khoảng dừng dài và quyền thuê hết hạn. Client 2 nhận được quyền thuê với token là 34 (con số luôn tăng) rồi gửi yêu cầu ghi tới dịch vụ lưu trữ, kèm theo token 34. Sau đó, client 1 hồi sinh và gửi thao tác ghi của mình tới dịch vụ lưu trữ, kèm theo giá trị token 33. Tuy nhiên, máy chủ lưu trữ nhớ rằng nó đã xử lý một thao tác ghi với số token cao hơn (34), nên nó từ chối yêu cầu mang token 33.

Nếu ZooKeeper được sử dụng làm dịch vụ khóa, mã giao dịch `zxid` hoặc phiên bản nút `cversion` có thể được dùng làm fencing token. Vì chúng được đảm bảo tăng đơn điệu, chúng có đầy đủ các tính chất cần thiết [74].

Lưu ý rằng cơ chế này đòi hỏi bản thân tài nguyên phải đóng vai trò chủ động trong việc kiểm tra token bằng cách từ chối bất kỳ thao tác ghi nào có token cũ hơn token đã được xử lý — việc chỉ dựa vào chuyện các client tự kiểm tra trạng thái khóa của mình là không đủ. Đối với các tài nguyên không hỗ trợ tường minh fencing token, bạn vẫn có thể lách qua giới hạn này (ví dụ, trong trường hợp dịch vụ lưu trữ tệp, bạn có thể đưa fencing token vào ngay trong tên tệp). Tuy nhiên, một dạng kiểm tra nào đó là cần thiết để tránh xử lý các yêu cầu nằm ngoài sự bảo vệ của khóa.

Việc kiểm tra token ở phía máy chủ thoạt nhìn có vẻ là một nhược điểm, nhưng thực chất đó là một điều tốt: thật thiếu khôn ngoan nếu một dịch vụ giả định rằng các client của nó sẽ luôn cư xử đúng mực, bởi vì các client thường được vận hành bởi những người có mục tiêu ưu tiên rất khác với mục tiêu ưu tiên của những người vận hành dịch vụ [76]. Do đó, mọi dịch vụ đều nên tự bảo vệ mình khỏi những client vô tình gây lạm dụng.

### Lỗi Byzantine (Byzantine Faults)

Fencing token có thể phát hiện và chặn một nút đang vô tình hành động sai lầm (ví dụ: vì nó chưa phát hiện ra rằng quyền thuê của mình đã hết hạn). Tuy nhiên, nếu nút đó cố tình muốn phá hoại các đảm bảo của hệ thống, nó có thể dễ dàng làm vậy bằng cách gửi các thông điệp với một fencing token giả mạo.

Trong cuốn sách này, chúng ta giả định rằng các nút *không đáng tin cậy nhưng trung thực*: chúng có thể chậm hoặc không bao giờ phản hồi (do lỗi), và trạng thái của chúng có thể bị lỗi thời (do khoảng dừng GC hoặc độ trễ mạng), nhưng chúng ta giả định rằng nếu một nút *có* phản hồi, nó đang nói "sự thật": theo hiểu biết tốt nhất của mình, nó đang chơi đúng luật của giao thức.

Các bài toán hệ thống phân tán trở nên khó hơn nhiều nếu có rủi ro rằng các nút có thể "nói dối" (gửi các phản hồi sai hoặc bị hỏng tùy ý) — ví dụ, nếu một nút có thể tuyên bố đã nhận được một thông điệp cụ thể trong khi thực tế không hề nhận. Hành vi như vậy được gọi là **lỗi Byzantine (Byzantine fault)**, và bài toán đạt được sự đồng thuận trong môi trường thiếu tin cậy này được gọi là **Bài toán các Tướng lĩnh Byzantine (Byzantine Generals Problem)** [77].

> **Bài toán các Tướng lĩnh Byzantine**
>
> Bài toán các Tướng lĩnh Byzantine là sự tổng quát hóa của cái gọi là *Bài toán Hai vị Tướng (Two Generals Problem)* [78], vốn hình dung một tình huống trong đó hai vị tướng quân đội cần thống nhất một kế hoạch tác chiến. Vì họ đóng trại ở hai địa điểm khác nhau, họ chỉ có thể liên lạc bằng người đưa tin, và những người đưa tin đôi khi bị trễ hoặc mất tích (giống như các Packet trong mạng). Chúng ta sẽ thảo luận về bài toán đồng thuận này trong Chương 9.
>
> Trong phiên bản Byzantine của bài toán, có $n$ vị tướng cần thống nhất ý kiến, và nỗ lực của họ bị cản trở bởi thực tế rằng có một số kẻ phản bội ở giữa họ. Hầu hết các vị tướng đều trung thành, và do đó gửi các thông điệp trung thực, nhưng những kẻ phản bội có thể cố gắng lừa dối và gây nhầm lẫn cho những người khác bằng cách gửi các thông điệp giả mạo hoặc sai sự thật (trong khi cố gắng không bị phát hiện). Không ai biết trước ai là kẻ phản bội.
>
> *Byzantium* là một thành phố Hy Lạp cổ đại, sau này trở thành Constantinople, tại nơi ngày nay là Istanbul ở Thổ Nhĩ Kỳ. Không có bất kỳ bằng chứng lịch sử nào cho thấy các vị tướng của Byzantium dễ âm mưu và phản trắc hơn những nơi khác. Thay vào đó, tên gọi này bắt nguồn từ tính từ *Byzantine* theo nghĩa quá phức tạp, quan liêu, quỷ quyệt, vốn đã được sử dụng trong chính trị từ rất lâu trước khi có máy tính [79]. Lamport muốn chọn một quốc tịch không xúc phạm bất kỳ độc giả nào, và ông được khuyên rằng gọi nó là *Bài toán các Tướng lĩnh Albania* không phải là một ý kiến hay cho lắm [80].

Một hệ thống có khả năng **chịu lỗi Byzantine (Byzantine fault-tolerant)** nếu nó tiếp tục hoạt động chính xác ngay cả khi một số nút đang trục trặc và không tuân thủ giao thức, hoặc nếu những kẻ tấn công ác ý đang can thiệp vào mạng. Mối lo ngại này phù hợp trong một số hoàn cảnh cụ thể. Ví dụ:

- Trong môi trường hàng không vũ trụ, dữ liệu trong bộ nhớ máy tính hoặc thanh ghi CPU có thể bị hỏng do bức xạ, dẫn đến việc nó phản hồi tới các nút khác theo những cách khó lường tùy ý. Vì một sự cố hệ thống sẽ rất đắt giá (ví dụ: máy bay rơi làm thiệt mạng mọi người trên khoang, hoặc tên lửa va chạm với Trạm Vũ trụ Quốc tế), các hệ thống điều khiển bay phải chịu được lỗi Byzantine [81, 82].
- Trong một hệ thống có nhiều tổ chức cùng tham gia, một số bên tham gia có thể tìm cách gian lận hoặc lừa đảo những bên khác. Trong hoàn cảnh như vậy, việc một nút chỉ đơn giản tin tưởng thông điệp của nút khác là không an toàn, vì chúng có thể được gửi đi với ý đồ xấu. Chẳng hạn, các mạng ngang hàng (*peer-to-peer networks*) như Bitcoin và các blockchain khác có thể được coi là một cách để khiến các bên không tin tưởng lẫn nhau đồng ý xem một giao dịch có xảy ra hay không, mà không cần dựa vào một cơ quan trung ương [83].

Tuy nhiên, trong các loại hệ thống mà chúng ta thảo luận ở cuốn sách này, chúng ta thường có thể giả định một cách an toàn rằng không có lỗi Byzantine. Trong trung tâm dữ liệu của bạn, tất cả các nút đều do tổ chức của bạn kiểm soát (nên hy vọng là có thể tin tưởng được) và mức độ bức xạ đủ thấp để việc hỏng bộ nhớ không phải là vấn đề lớn. Các giao thức giúp hệ thống chịu lỗi Byzantine khá phức tạp [84], và các hệ thống nhúng chịu lỗi dựa vào sự hỗ trợ từ tầng phần cứng [81]. Trong hầu hết các hệ thống dữ liệu phía máy chủ, chi phí triển khai các giải pháp chịu lỗi Byzantine khiến chúng trở nên không thực tế.

Các ứng dụng web *thực sự* cần lường trước hành vi tùy ý và ác ý của các client nằm dưới quyền kiểm soát của người dùng cuối, chẳng hạn như trình duyệt web. Đây là lý do tại sao việc kiểm tra tính hợp lệ đầu vào (*input validation*), làm sạch dữ liệu (*sanitization*) và thoát ký tự đầu ra (*output escaping*) lại quan trọng đến vậy: ví dụ, để ngăn chặn *SQL injection* và *cross-site scripting* (XSS). Tuy nhiên, ở đây chúng ta thường không dùng các giao thức chịu lỗi Byzantine, mà đơn giản đặt máy chủ làm cơ quan có thẩm quyền quyết định hành vi nào của client được phép và không được phép. Trong các mạng ngang hàng, nơi không có cơ quan trung ương như vậy, khả năng chịu lỗi Byzantine mới có ý nghĩa hơn.

Một lỗi lập trình (*bug*) trong phần mềm có thể được coi là một lỗi Byzantine, nhưng nếu bạn triển khai cùng một phần mềm lên tất cả các nút, thì một thuật toán chịu lỗi Byzantine không thể cứu bạn được. Hầu hết các thuật toán chịu lỗi Byzantine đòi hỏi một siêu đa số (*supermajority*) gồm hơn hai phần ba số nút phải hoạt động chính xác (tức là nếu bạn có bốn nút, tối đa một nút được phép trục trặc). Để dùng cách tiếp cận này chống lại lỗi phần mềm, bạn sẽ phải có bốn bản triển khai độc lập của cùng một phần mềm và hy vọng rằng một lỗi chỉ xuất hiện ở một trong bốn bản triển khai đó.

Tương tự, sẽ thật hấp dẫn nếu một giao thức có thể bảo vệ chúng ta khỏi các lỗ hổng bảo mật, sự xâm nhập và các cuộc tấn công ác ý. Tiếc thay, điều này cũng không thực tế: trong hầu hết các hệ thống, nếu kẻ tấn công có thể xâm nhập một nút, chúng có lẽ có thể xâm nhập tất cả các nút, bởi vì chúng có lẽ đang chạy cùng một phần mềm. Do đó, các cơ chế truyền thống (xác thực, kiểm soát truy cập, mã hóa, Firewall, v.v.) vẫn tiếp tục là lớp bảo vệ chính chống lại kẻ tấn công.

#### Những dạng "nói dối" nhẹ hơn (Weak forms of lying)

Mặc dù chúng ta giả định rằng các nút nhìn chung là trung thực, việc bổ sung vào phần mềm các cơ chế phòng vệ trước những dạng "nói dối" nhẹ hơn — ví dụ như các thông điệp không hợp lệ do lỗi phần cứng, lỗi phần mềm và cấu hình sai — là rất đáng giá. Những cơ chế bảo vệ như vậy không phải là khả năng chịu lỗi Byzantine toàn diện, vì chúng sẽ không trụ vững trước một đối thủ quyết tâm, nhưng dù sao chúng vẫn là những bước đi đơn giản và thực dụng hướng tới độ tin cậy tốt hơn. Ví dụ:

- Các Packet mạng đôi khi thực sự bị hỏng do sự cố phần cứng hoặc lỗi trong hệ điều hành, trình điều khiển (*driver*), Router, v.v. Thông thường, các Packet bị hỏng sẽ bị bắt bởi mã kiểm tra (*checksums*) tích hợp sẵn trong TCP và UDP, nhưng đôi khi chúng lọt qua được lớp phát hiện [85, 86, 87]. Các biện pháp đơn giản thường đủ để bảo vệ trước sự hư hỏng như vậy, chẳng hạn như mã kiểm tra trong giao thức tầng ứng dụng.
- Một ứng dụng truy cập công khai phải làm sạch cẩn thận mọi đầu vào từ người dùng, ví dụ kiểm tra xem một giá trị có nằm trong phạm vi hợp lý hay không và giới hạn kích thước chuỗi để ngăn chặn tấn công từ chối dịch vụ (*denial of service*) thông qua việc cấp phát bộ nhớ lớn. Một dịch vụ nội bộ nằm sau tường lửa có thể nới lỏng hơn một chút trong việc kiểm tra đầu vào, nhưng một số bước kiểm tra tính hợp lý cơ bản (*sanity-checking*) đối với các giá trị (ví dụ trong quá trình phân tích cú pháp giao thức [85]) là một ý kiến hay.
- Các NTP client có thể được cấu hình với nhiều địa chỉ máy chủ. Khi đồng bộ hóa, client liên hệ tất cả chúng, ước tính sai số của chúng, và kiểm tra xem đa số máy chủ có đồng ý về một khoảng thời gian nào đó hay không. Miễn là hầu hết các máy chủ đều ổn, một máy chủ NTP cấu hình sai đang báo cáo thời gian không chính xác sẽ bị phát hiện như một giá trị ngoại lai và bị loại khỏi quá trình đồng bộ hóa [37]. Việc sử dụng nhiều máy chủ giúp NTP bền bỉ hơn so với việc chỉ dùng một máy chủ duy nhất.

### Mô hình Hệ thống và Thực tế (System Model and Reality)

Nhiều thuật toán đã được thiết kế để giải quyết các bài toán hệ thống phân tán — chẳng hạn, chúng ta sẽ xem xét các giải pháp cho bài toán đồng thuận trong Chương 9. Để trở nên hữu ích, các thuật toán này cần chịu được nhiều loại lỗi khác nhau của hệ thống phân tán mà chúng ta đã thảo luận trong chương này. Các thuật toán cần được viết theo cách không phụ thuộc quá nhiều vào chi tiết của cấu hình phần cứng và phần mềm nơi chúng chạy. Điều này đến lượt nó đòi hỏi chúng ta phải hình thức hóa bằng cách nào đó các loại lỗi mà mình kỳ vọng sẽ xảy ra trong một hệ thống. Chúng ta làm điều này bằng cách định nghĩa một **mô hình hệ thống (system model)**, là một sự trừu tượng hóa mô tả những gì một thuật toán có thể giả định.

Liên quan đến các giả định về thời gian, có ba mô hình hệ thống thường được sử dụng:

**Mô hình đồng bộ (Synchronous model)**
: Mô hình đồng bộ giả định độ trễ mạng có giới hạn, khoảng dừng tiến trình có giới hạn và sai số đồng hồ có giới hạn. Điều này không ngụ ý các đồng hồ được đồng bộ chính xác hay độ trễ mạng bằng không; nó chỉ có nghĩa là bạn biết độ trễ mạng, các khoảng dừng và độ trôi đồng hồ sẽ không bao giờ vượt quá một giới hạn trên cố định nào đó [88]. Mô hình đồng bộ không phải là một mô hình thực tế cho hầu hết các hệ thống thực tiễn, bởi vì (như đã thảo luận trong chương này) các độ trễ và khoảng dừng không giới hạn vẫn xảy ra.

**Mô hình đồng bộ một phần (Partially synchronous model)**
: Tính đồng bộ một phần có nghĩa là một hệ thống hành xử như một hệ thống đồng bộ trong hầu hết thời gian, nhưng đôi khi nó vượt quá các giới hạn về độ trễ mạng, khoảng dừng tiến trình và độ trôi đồng hồ [88]. Đây là một mô hình thực tế của nhiều hệ thống: hầu hết thời gian, mạng và tiến trình cư xử khá tốt — nếu không chúng ta đã chẳng bao giờ làm được việc gì — nhưng chúng ta phải tính đến thực tế rằng mọi giả định về thời gian thỉnh thoảng có thể bị phá vỡ. Khi điều này xảy ra, độ trễ mạng, khoảng dừng và sai số đồng hồ có thể trở nên lớn tùy ý.

**Mô hình bất đồng bộ (Asynchronous model)**
: Trong mô hình này, một thuật toán không được phép đưa ra bất kỳ giả định nào về thời gian — thực tế, nó thậm chí còn không có đồng hồ (nên nó không thể sử dụng timeout). Một số thuật toán có thể được thiết kế cho mô hình bất đồng bộ, nhưng nó rất gò bó.

Hơn nữa, bên cạnh các vấn đề thời gian, chúng ta phải xem xét lỗi của các nút. Ba mô hình hệ thống phổ biến nhất cho nút là:

**Lỗi dừng-sập (Crash-stop faults)**
: Trong mô hình dừng-sập, một thuật toán có thể giả định rằng một nút chỉ có thể bị lỗi theo một cách duy nhất, đó là bị sập (*crashing*). Điều này có nghĩa là nút có thể đột ngột ngừng phản hồi vào bất kỳ lúc nào, và sau đó nút đó biến mất vĩnh viễn — nó không bao giờ quay trở lại.

**Lỗi sập-phục hồi (Crash-recovery faults)**
: Chúng ta giả định rằng các nút có thể bị sập vào bất kỳ lúc nào, và có lẽ bắt đầu phản hồi trở lại sau một khoảng thời gian chưa biết. Trong mô hình sập-phục hồi, các nút được giả định có bộ nhớ bền vững (*stable storage* — tức là bộ nhớ đĩa không bay hơi) được bảo toàn qua các lần sập, trong khi trạng thái trong bộ nhớ RAM được giả định là bị mất.

**Lỗi Byzantine (tùy ý) (Byzantine (arbitrary) faults)**
: Các nút có thể làm bất cứ điều gì một cách tuyệt đối, bao gồm cả việc cố gắng đánh lừa và qua mặt các nút khác, như đã mô tả trong phần trước.

Để mô hình hóa các hệ thống thực tế, **mô hình đồng bộ một phần với lỗi sập-phục hồi** nhìn chung là mô hình hữu ích nhất. Nhưng các thuật toán phân tán đối phó với mô hình đó như thế nào?

#### Tính đúng đắn của một thuật toán (Correctness of an algorithm)

Để định nghĩa thế nào là một thuật toán đúng đắn, chúng ta có thể mô tả các **tính chất (properties)** của nó. Ví dụ, đầu ra của một thuật toán sắp xếp có tính chất là với bất kỳ hai phần tử phân biệt nào của danh sách đầu ra, phần tử nằm bên trái hơn luôn nhỏ hơn phần tử nằm bên phải hơn. Đó đơn giản là một cách hình thức để định nghĩa một danh sách đã được sắp xếp nghĩa là gì.

Tương tự, chúng ta có thể viết ra các tính chất mình muốn ở một thuật toán phân tán để định nghĩa thế nào là đúng đắn. Ví dụ, nếu chúng ta đang tạo các fencing token cho một khóa (xem mục "Thẻ rào chắn" ở trang 303), chúng ta có thể yêu cầu thuật toán phải có các tính chất sau:

**Tính duy nhất (Uniqueness)**
: Không có hai yêu cầu xin fencing token nào trả về cùng một giá trị.

**Chuỗi đơn điệu (Monotonic sequence)**
: Nếu yêu cầu $x$ trả về token $t_x$, và yêu cầu $y$ trả về token $t_y$, và $x$ hoàn tất trước khi $y$ bắt đầu, thì $t_x < t_y$.

**Tính sẵn sàng (Availability)**
: Một nút gửi yêu cầu xin fencing token và không bị sập cuối cùng sẽ nhận được một phản hồi.

Một thuật toán là **đúng đắn** trong một mô hình hệ thống nào đó nếu nó luôn thỏa mãn các tính chất của mình trong mọi tình huống mà chúng ta giả định có thể xảy ra trong mô hình hệ thống đó. Nhưng điều này có ý nghĩa thế nào? Nếu tất cả các nút đều sập, hoặc mọi độ trễ mạng đột nhiên trở nên dài vô hạn, thì chẳng có thuật toán nào có thể làm được bất cứ việc gì.

#### Tính an toàn và Tính sống (Safety and liveness)

Để làm rõ tình huống này, rất đáng để phân biệt giữa hai loại tính chất khác nhau: **tính an toàn (safety)** và **tính sống (liveness)**. Trong ví dụ vừa nêu, *tính duy nhất* và *chuỗi đơn điệu* là các tính chất an toàn, còn *tính sẵn sàng* là một tính chất sống.

Điều gì phân biệt hai loại tính chất này? Một dấu hiệu nhận biết là các tính chất sống thường bao gồm từ *"cuối cùng" (eventually)* trong định nghĩa của chúng. (Và vâng, bạn đoán đúng rồi đấy — *tính nhất quán cuối cùng (eventual consistency)* là một tính chất sống [89].)

Tính an toàn thường được định nghĩa một cách không chính thức là *không có điều gì xấu xảy ra*, và tính sống là *cuối cùng thì một điều gì đó tốt đẹp sẽ xảy ra*. Tuy nhiên, tốt nhất không nên quá câu nệ vào những định nghĩa không chính thức đó, bởi vì ý nghĩa của "tốt" và "xấu" mang tính chủ quan. Các định nghĩa thực sự của tính an toàn và tính sống mang tính chính xác và toán học [90]:

- Nếu một tính chất an toàn bị vi phạm, chúng ta có thể chỉ ra một thời điểm cụ thể mà tại đó nó bị phá vỡ (ví dụ, nếu tính duy nhất bị vi phạm, chúng ta có thể xác định thao tác cụ thể mà một fencing token trùng lặp đã được trả về). Sau khi một tính chất an toàn bị vi phạm, sự vi phạm đó không thể đảo ngược — thiệt hại đã xảy ra rồi.
- Một tính chất sống hoạt động theo chiều ngược lại: nó có thể không đúng tại một thời điểm nào đó (ví dụ, một nút có thể đã gửi yêu cầu nhưng chưa nhận được phản hồi), nhưng luôn có hy vọng rằng nó có thể được thỏa mãn trong tương lai (cụ thể là bằng cách nhận được phản hồi).

Một ưu điểm của việc phân biệt giữa tính chất an toàn và tính chất sống là nó giúp chúng ta đối phó với các mô hình hệ thống khó nhằn. Đối với các thuật toán phân tán, thông thường người ta yêu cầu rằng **các tính chất an toàn phải luôn được giữ vững**, trong mọi tình huống có thể của một mô hình hệ thống [88]. Tức là, ngay cả khi tất cả các nút sập, hoặc toàn bộ mạng bị lỗi, thuật toán vẫn phải đảm bảo không trả về kết quả sai (tức là các tính chất an toàn vẫn được thỏa mãn).

Tuy nhiên, với các tính chất sống, chúng ta được phép đưa ra các điều kiện ràng buộc (*caveats*): ví dụ, chúng ta có thể nói rằng một yêu cầu chỉ cần nhận được phản hồi nếu đa số các nút chưa bị sập, và chỉ khi mạng cuối cùng phục hồi sau sự cố ngừng hoạt động. Định nghĩa của mô hình đồng bộ một phần đòi hỏi rằng cuối cùng hệ thống phải quay trở lại trạng thái đồng bộ — tức là bất kỳ giai đoạn gián đoạn mạng nào cũng chỉ kéo dài trong một khoảng thời gian hữu hạn rồi được sửa chữa.

#### Ánh xạ mô hình hệ thống sang thế giới thực (Mapping system models to the real world)

Các tính chất an toàn, tính sống và mô hình hệ thống rất hữu ích để suy luận về tính đúng đắn của một thuật toán phân tán. Tuy nhiên, khi triển khai một thuật toán trong thực tế, những sự thật hỗn độn của đời thực lại quay trở lại cắn bạn một lần nữa, và trở nên rõ ràng rằng mô hình hệ thống chỉ là một sự trừu tượng hóa được đơn giản hóa của thực tế.

Ví dụ, các thuật toán trong mô hình sập-phục hồi nhìn chung giả định rằng dữ liệu trong bộ nhớ bền vững sống sót qua các lần sập. Tuy nhiên, điều gì xảy ra nếu dữ liệu trên đĩa bị hỏng, hoặc dữ liệu bị xóa sạch do lỗi phần cứng hay cấu hình sai [91]? Điều gì xảy ra nếu một máy chủ gặp lỗi phần sụn (*firmware bug*) và không nhận ra các ổ cứng của nó khi khởi động lại, mặc dù các ổ đĩa vẫn được gắn đúng cách vào máy chủ [92]? Các thuật toán quorum (xem mục "Quorum cho việc đọc và ghi" ở trang 179) dựa vào việc một nút nhớ được dữ liệu mà nó tuyên bố đã lưu trữ. Nếu một nút có thể mắc chứng mất trí nhớ (*amnesia*) và quên mất dữ liệu đã lưu trước đó, điều đó phá vỡ điều kiện quorum, và từ đó phá vỡ tính đúng đắn của thuật toán. Có lẽ cần một mô hình hệ thống mới, trong đó chúng ta giả định rằng bộ nhớ bền vững *hầu hết* sống sót qua các lần sập, nhưng đôi khi có thể bị mất. Nhưng mô hình đó lại trở nên khó suy luận hơn.

Mô tả lý thuyết của một thuật toán có thể tuyên bố rằng một số điều nhất định đơn giản được giả định là không xảy ra — và trong các hệ thống phi Byzantine, chúng ta thực sự phải đưa ra một số giả định về những lỗi nào có thể và không thể xảy ra. Tuy nhiên, một bản triển khai thực tế vẫn có thể phải bao gồm mã để xử lý trường hợp xảy ra một điều từng được giả định là bất khả thi, ngay cả khi việc xử lý đó rút cục chỉ là `printf("Sucks to be you")` và `exit(666)` — tức là để một người vận hành dọn dẹp mớ hỗn độn [93]. (Đây có lẽ chính là sự khác biệt giữa khoa học máy tính và kỹ thuật phần mềm.)

Điều đó không có nghĩa là các mô hình hệ thống trừu tượng, lý thuyết là vô giá trị — hoàn toàn ngược lại. Chúng cực kỳ hữu ích trong việc chắt lọc sự phức tạp của các hệ thống thực tế xuống một tập hợp các lỗi có thể quản lý được mà chúng ta có thể suy luận, để chúng ta có thể hiểu bài toán và cố gắng giải quyết nó một cách có hệ thống. Chúng ta có thể chứng minh các thuật toán là đúng đắn bằng cách chỉ ra rằng các tính chất của chúng luôn được giữ vững trong một mô hình hệ thống nào đó.

Chứng minh một thuật toán đúng đắn không có nghĩa là bản triển khai của nó trên một hệ thống thực tế chắc chắn sẽ luôn hành xử đúng. Nhưng đó là một bước khởi đầu rất tốt, bởi vì phân tích lý thuyết có thể phanh phui các vấn đề trong một thuật toán mà có thể ẩn giấu rất lâu trong một hệ thống thực, và chỉ lộ ra cắn bạn khi các giả định của bạn (ví dụ: về thời gian) bị đánh bại do những hoàn cảnh bất thường. Phân tích lý thuyết và kiểm thử thực nghiệm đều quan trọng như nhau.

## Tóm tắt (Summary)

Trong chương này, chúng ta đã thảo luận về một loạt các vấn đề có thể xảy ra trong hệ thống phân tán, bao gồm:

- Bất cứ khi nào bạn cố gửi một Packet qua mạng, nó có thể bị mất hoặc bị trễ tùy ý. Tương tự, phản hồi cũng có thể bị mất hoặc bị trễ, nên nếu bạn không nhận được phản hồi, bạn không thể biết liệu thông điệp đã đến nơi hay chưa.
- Đồng hồ của một nút có thể bị lệch đáng kể so với các nút khác (bất chấp nỗ lực hết mình của bạn để thiết lập NTP), nó có thể đột ngột nhảy tiến hoặc lùi về quá khứ, và việc dựa vào nó rất nguy hiểm vì nhiều khả năng bạn không có thước đo tốt về khoảng sai số của đồng hồ mình.
- Một tiến trình có thể tạm dừng trong một khoảng thời gian đáng kể tại bất kỳ điểm nào trong quá trình thực thi (có lẽ do bộ thu gom rác *stop-the-world*), bị các nút khác tuyên bố là đã chết, rồi sau đó hồi sinh trở lại mà không hề nhận ra mình đã bị tạm dừng.

Thực tế rằng các hỏng hóc một phần như vậy có thể xảy ra là đặc điểm định hình nên hệ thống phân tán. Bất cứ khi nào phần mềm cố gắng làm bất cứ điều gì liên quan đến các nút khác, luôn có khả năng nó thỉnh thoảng sẽ thất bại, hoặc chạy chậm ngẫu nhiên, hoặc không phản hồi chút nào (và cuối cùng bị timeout). Trong hệ thống phân tán, chúng ta cố gắng xây dựng khả năng chịu đựng hỏng hóc một phần vào trong phần mềm, để hệ thống như một tổng thể có thể tiếp tục hoạt động ngay cả khi một số bộ phận cấu thành của nó bị hỏng.

Để chịu được lỗi, bước đầu tiên là phát hiện ra chúng, nhưng ngay cả điều đó cũng khó. Hầu hết các hệ thống không có cơ chế chính xác để phát hiện xem một nút có bị lỗi hay không, nên hầu hết các thuật toán phân tán dựa vào timeout để xác định xem một nút ở xa có còn khả dụng hay không. Tuy nhiên, timeout không thể phân biệt giữa lỗi mạng và lỗi nút, và độ trễ mạng biến thiên đôi khi khiến một nút bị nghi ngờ nhầm là đã sập. Hơn nữa, đôi khi một nút có thể ở trong trạng thái suy giảm hiệu năng (*degraded state*): ví dụ, một card mạng Gigabit đột ngột tụt xuống thông lượng 1 Kb/s do lỗi driver [94]. Một nút "đi khập khiễng" nhưng chưa chết như vậy thậm chí có thể khó xử lý hơn cả một nút đã chết hẳn.

Một khi lỗi đã được phát hiện, việc làm cho hệ thống chịu đựng được nó cũng không hề dễ dàng: không có biến toàn cục, không có bộ nhớ dùng chung, không có tri thức chung hay bất kỳ loại trạng thái dùng chung nào khác giữa các máy. Các nút thậm chí không thể đồng thuận về việc bây giờ là mấy giờ, chứ đừng nói đến những thứ sâu sắc hơn. Cách duy nhất thông tin có thể truyền từ nút này sang nút khác là gửi nó qua mạng không đáng tin cậy. Các quyết định lớn không thể được đưa ra một cách an toàn bởi một nút đơn lẻ, nên chúng ta cần các giao thức huy động sự trợ giúp từ các nút khác và cố gắng đạt được sự đồng thuận từ một quorum.

Nếu bạn đã quen viết phần mềm trong sự hoàn hảo toán học lý tưởng hóa của một máy tính đơn lẻ, nơi cùng một thao tác luôn trả về cùng một kết quả một cách tất định, thì việc chuyển sang thực tế vật lý hỗn độn của hệ thống phân tán có thể là một cú sốc nhẹ. Ngược lại, các kỹ sư hệ thống phân tán thường coi một bài toán là tầm thường nếu nó có thể giải quyết trên một máy tính đơn lẻ [5], và quả thực ngày nay một máy tính đơn lẻ có thể làm được rất nhiều thứ [95]. Nếu bạn có thể tránh mở chiếc hộp Pandora và đơn giản giữ mọi thứ trên một máy đơn, nhìn chung việc đó rất đáng làm. Tuy nhiên, như đã thảo luận trong phần giới thiệu của Phần II, khả năng mở rộng (Scalability) không phải là lý do duy nhất để muốn sử dụng hệ thống phân tán. Khả năng chịu lỗi (Fault Tolerance) và độ trễ thấp (bằng cách đặt dữ liệu gần người dùng về mặt địa lý) là những mục tiêu quan trọng không kém, và những thứ đó không thể đạt được chỉ với một nút đơn lẻ.

Trong chương này, chúng ta cũng đã đi theo một số nhánh rẽ để khám phá xem liệu tính không đáng tin cậy của mạng, đồng hồ và tiến trình có phải là một quy luật tất yếu của tự nhiên hay không. Chúng ta thấy rằng không phải vậy: hoàn toàn có thể đưa ra các đảm bảo phản hồi thời gian thực cứng và độ trễ có giới hạn trong mạng, nhưng làm vậy rất đắt đỏ và dẫn đến mức sử dụng tài nguyên phần cứng thấp hơn. Hầu hết các hệ thống không tối quan trọng về an toàn đều chọn rẻ và không đáng tin cậy thay vì đắt đỏ và đáng tin cậy. Chúng ta cũng đã đề cập sơ qua đến siêu máy tính, thứ giả định các thành phần đáng tin cậy và do đó phải dừng lại và khởi động lại toàn bộ khi một thành phần bị lỗi. Ngược lại, hệ thống phân tán có thể chạy mãi mãi mà không bị gián đoạn ở cấp độ dịch vụ, bởi vì mọi lỗi và bảo trì đều có thể được xử lý ở cấp độ nút — ít nhất là về mặt lý thuyết. (Trong thực tế, nếu một thay đổi cấu hình sai được triển khai đồng loạt lên tất cả các nút, điều đó vẫn sẽ quật ngã một hệ thống phân tán.)

Chương này hoàn toàn xoay quanh các vấn đề, và đã mang lại cho chúng ta một bức tranh ảm đạm. Trong chương tiếp theo, chúng ta sẽ chuyển sang các giải pháp, và thảo luận về một số thuật toán đã được thiết kế để đối phó với tất cả những vấn đề trong hệ thống phân tán.

## Tài liệu tham khảo (References)

[1] Mark Cavage: “There’s Just No Getting Around It: You're Building a Distributed System,” *ACM Queue*, volume 11, number 4, pages 80-89, April 2013. doi:10.1145/2466486.2482856

[2] Jay Kreps: “Getting Real About Distributed System Reliability,” *blog.empathybox.com*, March 19, 2012.

[3] Sydney Padua: *The Thrilling Adventures of Lovelace and Babbage: The (Mostly) True Story of the First Computer*. Particular Books, April 2015. ISBN: 978-0-141-98151-2

[4] Coda Hale: “You Can’t Sacrifice Partition Tolerance,” *codahale.com*, October 7, 2010.

[5] Jeff Hodges: “Notes on Distributed Systems for Young Bloods,” *somethingsimilar.com*, January 14, 2013.

[6] Antonio Regalado: “Who Coined ‘Cloud Computing’?,” *technologyreview.com*, October 31, 2011.

[7] Luiz André Barroso, Jimmy Clidaras, and Urs Hölzle: “The Datacenter as a Computer: An Introduction to the Design of Warehouse-Scale Machines, Second Edition,” *Synthesis Lectures on Computer Architecture*, volume 8, number 3, Morgan & Claypool Publishers, July 2013. doi:10.2200/S00516ED2V01Y201306CAC024, ISBN: 978-1-627-05010-4

[8] David Fiala, Frank Mueller, Christian Engelmann, et al.: “Detection and Correction of Silent Data Corruption for Large-Scale High-Performance Computing,” at *International Conference for High Performance Computing, Networking, Storage and Analysis (SC12)*, November 2012.

[9] Arjun Singh, Joon Ong, Amit Agarwal, et al.: “Jupiter Rising: A Decade of Clos Topologies and Centralized Control in Google’s Datacenter Network,” at *Annual Conference of the ACM Special Interest Group on Data Communication (SIGCOMM)*, August 2015. doi:10.1145/2785956.2787508

[10] Glenn K. Lockwood: “Hadoop’s Uncomfortable Fit in HPC,” *glennklockwood.blogspot.co.uk*, May 16, 2014.

[11] John von Neumann: “Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components,” in *Automata Studies (AM-34)*, edited by Claude E. Shannon and John McCarthy, Princeton University Press, 1956. ISBN: 978-0-691-07916-5

[12] Richard W. Hamming: *The Art of Doing Science and Engineering*. Taylor & Francis, 1997. ISBN: 978-9-056-99500-3

[13] Claude E. Shannon: “A Mathematical Theory of Communication,” *The Bell System Technical Journal*, volume 27, number 3, pages 379-423 and 623-656, July 1948.

[14] Peter Bailis and Kyle Kingsbury: “The Network Is Reliable,” *ACM Queue*, volume 12, number 7, pages 48-55, July 2014. doi:10.1145/2639988.2639988

[15] Joshua B. Leners, Trinabh Gupta, Marcos K. Aguilera, and Michael Walfish: “Taming Uncertainty in Distributed Systems with Help from the Network,” at *10th European Conference on Computer Systems (EuroSys)*, April 2015. doi:10.1145/2741948.2741976

[16] Phillipa Gill, Navendu Jain, and Nachiappan Nagappan: “Understanding Network Failures in Data Centers: Measurement, Analysis, and Implications,” at *ACM SIGCOMM Conference*, August 2011. doi:10.1145/2018436.2018477

[17] Mark Imbriaco: “Downtime Last Saturday,” *github.com*, December 26, 2012.

[18] Will Oremus: “The Global Internet Is Being Attacked by Sharks, Google Confirms,” *slate.com*, August 15, 2014.

[19] Marc A. Donges: “Re: bnx2 cards Intermittantly Going Offline,” Message to Linux netdev mailing list, *spinics.net*, September 13, 2012.

[20] Kyle Kingsbury: “Call Me Maybe: Elasticsearch,” *aphyr.com*, June 15, 2014.

[21] Salvatore Sanfilippo: “A Few Arguments About Redis Sentinel Properties and Fail Scenarios,” *antirez.com*, October 21, 2014.

[22] Bert Hubert: “The Ultimate SO_LINGER Page, or: Why Is My TCP Not Reliable,” *blog.netherlabs.nl*, January 18, 2009.

[23] Nicolas Liochon: “CAP: If All You Have Is a Timeout, Everything Looks Like a Partition,” *blog.thislongrun.com*, May 25, 2015.

[24] Jerome H. Saltzer, David P. Reed, and David D. Clark: “End-To-End Arguments in System Design,” *ACM Transactions on Computer Systems*, volume 2, number 4, pages 277-288, November 1984. doi:10.1145/357401.357402

[25] Matthew P. Grosvenor, Malte Schwarzkopf, Ionel Gog, et al.: “Queues Don’t Matter When You Can JUMP Them!,” at *12th USENIX Symposium on Networked Systems Design and Implementation (NSDI)*, May 2015.

[26] Guohui Wang and T. S. Eugene Ng: “The Impact of Virtualization on Network Performance of Amazon EC2 Data Center,” at *29th IEEE International Conference on Computer Communications (INFOCOM)*, March 2010. doi:10.1109/INFCOM.2010.5461931

[27] Van Jacobson: “Congestion Avoidance and Control,” at *ACM Symposium on Communications Architectures and Protocols (SIGCOMM)*, August 1988. doi:10.1145/52324.52356

[28] Brandon Philips: “etcd: Distributed Locking and Service Discovery,” at *Strange Loop*, September 2014.

[29] Steve Newman: “A Systematic Look at EC2 I/O,” *blog.scalyr.com*, October 16, 2012.

[30] Naohiro Hayashibara, Xavier Défago, Rami Yared, and Takuya Katayama: “The Accrual Failure Detector,” Japan Advanced Institute of Science and Technology, School of Information Science, Technical Report IS-RR-2004-010, May 2004.

[31] Jeffrey Wang: “Phi Accrual Failure Detector,” *ternarysearch.blogspot.co.uk*, August 11, 2013.

[32] Srinivasan Keshav: *An Engineering Approach to Computer Networking: ATM Networks, the Internet, and the Telephone Network*. Addison-Wesley Professional, May 1997. ISBN: 978-0-201-63442-6

[33] Cisco, “Integrated Services Digital Network,” *docwiki.cisco.com*.

[34] Othmar Kyas: *ATM Networks*. International Thomson Publishing, 1995. ISBN: 978-1-850-32128-6

[35] “InfiniBand FAQ,” Mellanox Technologies, December 22, 2014.

[36] Jose Renato Santos, Yoshio Turner, and G. (John) Janakiraman: “End-to-End Congestion Control for InfiniBand,” at *22nd Annual Joint Conference of the IEEE Computer and Communications Societies (INFOCOM)*, April 2003. Also published by HP Laboratories Palo Alto, Tech Report HPL-2002-359. doi:10.1109/INFCOM.2003.1208949

[37] Ulrich Windl, David Dalton, Marc Martinec, and Dale R. Worley: “The NTP FAQ and HOWTO,” *ntp.org*, November 2006.

[38] John Graham-Cumming: “How and why the leap second affected Cloudflare DNS,” *blog.cloudflare.com*, January 1, 2017.

[39] David Holmes: “Inside the Hotspot VM: Clocks, Timers and Scheduling Events — Part I- Windows,” *blogs.oracle.com*, October 2, 2006.

[40] Steve Loughran: “Time on Multi-Core, Multi-Socket Servers,” *steveloughran.blogspot.co.uk*, September 17, 2015.

[41] James C. Corbett, Jeffrey Dean, Michael Epstein, et al.: “Spanner: Google’s Globally-Distributed Database,” at *10th USENIX Symposium on Operating System Design and Implementation (OSDI)*, October 2012.

[42] M. Caporaloni and R. Ambrosini: “How Closely Can a Personal Computer Clock Track the UTC Timescale Via the Internet?,” *European Journal of Physics*, volume 23, number 4, pages L17-L21, June 2012. doi:10.1088/0143-0807/23/4/103

[43] Nelson Minar: “A Survey of the NTP Network,” *alumni.media.mit.edu*, December 1999.

[44] Viliam Holub: “Synchronizing Clocks in a Cassandra Cluster Pt. 1 - The Problem,” *blog.logentries.com*, March 14, 2014.

[45] Poul-Henning Kamp: “The One-Second War (What Time Will You Die?),” *ACM Queue*, volume 9, number 4, pages 44-48, April 2011. doi:10.1145/1966989.1967009

[46] Nelson Minar: “Leap Second Crashes Half the Internet,” *somebits.com*, July 3, 2012.

[47] Christopher Pascoe: “Time, Technology and Leaping Seconds,” *googleblog.blogspot.co.uk*, September 15, 2011.

[48] Mingxue Zhao and Jeff Barr: “Look Before You Leap - The Coming Leap Second and AWS,” *aws.amazon.com*, May 18, 2015.

[49] Darryl Veitch and Kanthaiah Vijayalayan: “Network Timing and the 2015 Leap Second,” at *17th International Conference on Passive and Active Measurement (PAM)*, April 2016. doi:10.1007/978-3-319-30505-9_29

[50] “Timekeeping in VMware Virtual Machines,” Information Guide, VMware, Inc., December 2011.

[51] “MiFID II / MiFIR: Regulatory Technical and Implementing Standards - Annex I (Draft),” European Securities and Markets Authority, Report ESMA/2015/1464, September 2015.

[52] Luke Bigum: “Solving MiFID II Clock Synchronisation With Minimum Spend (Part 1),” *lmax.com*, November 27, 2015.

[53] Kyle Kingsbury: “Call Me Maybe: Cassandra,” *aphyr.com*, September 24, 2013.

[54] John Daily: “Clocks Are Bad, or, Welcome to the Wonderful World of Distributed Systems,” *basho.com*, November 12, 2013.

[55] Kyle Kingsbury: “The Trouble with Timestamps,” *aphyr.com*, October 12, 2013.

[56] Leslie Lamport: “Time, Clocks, and the Ordering of Events in a Distributed System,” *Communications of the ACM*, volume 21, number 7, pages 558-565, July 1978. doi:10.1145/359545.359563

[57] Sandeep Kulkarni, Murat Demirbas, Deepak Madeppa, et al.: “Logical Physical Clocks and Consistent Snapshots in Globally Distributed Databases,” State University of New York at Buffalo, Computer Science and Engineering Technical Report 2014-04, May 2014.

[58] Justin Sheehy: “There Is No Now: Problems With Simultaneity in Distributed Systems,” *ACM Queue*, volume 13, number 3, pages 36-41, March 2015. doi:10.1145/2733108

[59] Murat Demirbas: “Spanner: Google’s Globally-Distributed Database,” *muratbuffalo.blogspot.co.uk*, July 4, 2013.

[60] Dahlia Malkhi and Jean-Philippe Martin: “Spanner’s Concurrency Control,” *ACM SIGACT News*, volume 44, number 3, pages 73-77, September 2013. doi:10.1145/2527748.2527767

[61] Manuel Bravo, Nuno Diegues, Jingna Zeng, et al.: “On the Use of Clocks to Enforce Consistency in the Cloud,” *IEEE Data Engineering Bulletin*, volume 38, number 1, pages 18-31, March 2015.

[62] Spencer Kimball: “Living Without Atomic Clocks,” *cockroachlabs.com*, February 17, 2016.

[63] Cary G. Gray and David R. Cheriton: “Leases: An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency,” at *12th ACM Symposium on Operating Systems Principles (SOSP)*, December 1989. doi:10.1145/74850.74870

[64] Todd Lipcon: “Avoiding Full GCs in Apache HBase with MemStore-Local Allocation Buffers: Part 1,” *blog.cloudera.com*, February 24, 2011.

[65] Martin Thompson: “Java Garbage Collection Distilled,” *mechanicalsympathy.blogspot.co.uk*, July 16, 2013.

[66] Alexey Ragozin: “How to Tame Java GC Pauses? Surviving 16GiB Heap and Greater,” *java.dzone.com*, June 28, 2011.

[67] Christopher Clark, Keir Fraser, Steven Hand, et al.: “Live Migration of Virtual Machines,” at *2nd USENIX Symposium on Networked Systems Design & Implementation (NSDI)*, May 2005.

[68] Mike Shaver: “fsyncers and Curveballs,” *shaver.off.net*, May 25, 2008.

[69] Zhenyun Zhuang and Cuong Tran: “Eliminating Large JVM GC Pauses Caused by Background IO Traffic,” *engineering.linkedin.com*, February 10, 2016.

[70] David Terei and Amit Levy: “Blade: A Data Center Garbage Collector,” arXiv:1504.02578, April 13, 2015.

[71] Martin Maas, Tim Harris, Krste Asanović, and John Kubiatowicz: “Trash Day: Coordinating Garbage Collection in Distributed Systems,” at *15th USENIX Workshop on Hot Topics in Operating Systems (HotOS)*, May 2015.

[72] “Predictable Low Latency,” Cinnober Financial Technology AB, *cinnober.com*, November 24, 2013.

[73] Martin Fowler: “The LMAX Architecture,” *martinfowler.com*, July 12, 2011.

[74] Flavio P. Junqueira and Benjamin Reed: *ZooKeeper: Distributed Process Coordination*. O’Reilly Media, 2013. ISBN: 978-1-449-36130-3

[75] Enis Söztutar: “HBase and HDFS: Understanding Filesystem Usage in HBase,” at *HBaseCon*, June 2013.

[76] Caitie McCaffrey: “Clients Are Jerks: AKA How Halo 4 DoSed the Services at Launch & How We Survived,” *caitiem.com*, June 23, 2015.

[77] Leslie Lamport, Robert Shostak, and Marshall Pease: “The Byzantine Generals Problem,” *ACM Transactions on Programming Languages and Systems (TOPLAS)*, volume 4, number 3, pages 382-401, July 1982. doi:10.1145/357172.357176

[78] Jim N. Gray: “Notes on Data Base Operating Systems,” in *Operating Systems: An Advanced Course*, Lecture Notes in Computer Science, volume 60, edited by R. Bayer, R. M. Graham, and G. Seegmüller, pages 393-481, Springer-Verlag, 1978. ISBN: 978-3-540-08755-7

[79] Brian Palmer: “How Complicated Was the Byzantine Empire?,” *slate.com*, October 20, 2011.

[80] Leslie Lamport: “My Writings,” *research.microsoft.com*, December 16, 2014. This page can be found by searching the web for the 23-character string obtained by removing the hyphens from the string `allla-mport-spubso-ntheweb`.

[81] John Rushby: “Bus Architectures for Safety-Critical Embedded Systems,” at *1st International Workshop on Embedded Software (EMSOFT)*, October 2001.

[82] Jake Edge: “ELC: SpaceX Lessons Learned,” *lwn.net*, March 6, 2013.

[83] Andrew Miller and Joseph J. LaViola, Jr.: “Anonymous Byzantine Consensus from Moderately-Hard Puzzles: A Model for Bitcoin,” University of Central Florida, Technical Report CS-TR-14-01, April 2014.

[84] James Mickens: “The Saddest Moment,” *USENIX ;login: logout*, May 2013.

[85] Evan Gilman: “The Discovery of Apache ZooKeeper’s Poison Packet,” *pagerduty.com*, May 7, 2015.

[86] Jonathan Stone and Craig Partridge: “When the CRC and TCP Checksum Disagree,” at *ACM Conference on Applications, Technologies, Architectures, and Protocols for Computer Communication (SIGCOMM)*, August 2000. doi:10.1145/347059.347561

[87] Evan Jones: “How Both TCP and Ethernet Checksums Fail,” *evanjones.ca*, October 5, 2015.

[88] Cynthia Dwork, Nancy Lynch, and Larry Stockmeyer: “Consensus in the Presence of Partial Synchrony,” *Journal of the ACM*, volume 35, number 2, pages 288-323, April 1988. doi:10.1145/42282.42283

[89] Peter Bailis and Ali Ghodsi: “Eventual Consistency Today: Limitations, Extensions, and Beyond,” *ACM Queue*, volume 11, number 3, pages 55-63, March 2013. doi:10.1145/2460276.2462076

[90] Bowen Alpern and Fred B. Schneider: “Defining Liveness,” *Information Processing Letters*, volume 21, number 4, pages 181-185, October 1985. doi:10.1016/0020-0190(85)90056-0

[91] Flavio P. Junqueira: “Dude, Where’s My Metadata?,” *fpj.me*, May 28, 2015.

[92] Scott Sanders: “January 28th Incident Report,” *github.com*, February 3, 2016.

[93] Jay Kreps: “A Few Notes on Kafka and Jepsen,” *blog.empathybox.com*, September 25, 2013.

[94] Thanh Do, Mingzhe Hao, Tanakorn Leesatapornwongsa, et al.: “Limplock: Understanding the Impact of Limpware on Scale-out Cloud Systems,” at *4th ACM Symposium on Cloud Computing (SoCC)*, October 2013. doi:10.1145/2523616.2523627

[95] Frank McSherry, Michael Isard, and Derek G. Murray: “Scalability! But at What COST?,” at *15th USENIX Workshop on Hot Topics in Operating Systems (HotOS)*, May 2015.
