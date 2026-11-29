# Phần II: Dữ liệu phân tán (Distributed Data)

> *"Đối với một công nghệ thành công, thực tế phải được đặt lên trên quan hệ công chúng, bởi lẽ tự nhiên không thể bị đánh lừa."*
> — Richard Feynman, *Báo cáo Ủy ban Rogers* (1986)

Trong Phần I của cuốn sách này, chúng ta đã thảo luận về các khía cạnh của hệ thống dữ liệu khi dữ liệu được lưu trữ trên một máy đơn lẻ. Giờ đây, sang Phần II, chúng ta nâng lên một cấp độ mới và đặt câu hỏi: điều gì sẽ xảy ra nếu có nhiều máy cùng tham gia vào quá trình lưu trữ và truy xuất dữ liệu?

Có nhiều lý do khiến bạn muốn phân tán một cơ sở dữ liệu ra nhiều máy khác nhau:

- **Khả năng mở rộng (Scalability):** Nếu dung lượng dữ liệu, tải đọc (read load) hoặc tải ghi (write load) của bạn tăng vượt quá khả năng xử lý của một máy đơn lẻ, bạn có thể phân bổ tải đó ra nhiều máy.
- **Khả năng chịu lỗi / Tính sẵn sàng cao (Fault tolerance / High availability):** Nếu ứng dụng của bạn cần tiếp tục hoạt động ngay cả khi một máy (hoặc nhiều máy, hoặc hệ thống mạng, hoặc toàn bộ một trung tâm dữ liệu — datacenter) gặp sự cố, bạn có thể sử dụng nhiều máy để tạo ra sự dự phòng (redundancy). Khi một máy gặp sự cố, máy khác có thể tiếp quản.
- **Độ trễ (Latency):** Nếu bạn có người dùng trên khắp thế giới, bạn có thể muốn đặt máy chủ tại nhiều địa điểm khác nhau trên toàn cầu để mỗi người dùng được phục vụ từ một trung tâm dữ liệu gần họ về mặt địa lý. Điều đó giúp người dùng không phải chờ đợi các gói tin (packet) mạng đi vòng quanh nửa thế giới.

## Mở rộng để đáp ứng tải cao hơn (Scaling to Higher Load)

Nếu tất cả những gì bạn cần là mở rộng để đáp ứng tải cao hơn, cách tiếp cận đơn giản nhất là mua một cỗ máy mạnh hơn (đôi khi được gọi là **mở rộng theo chiều dọc** — *vertical scaling* hay *scaling up*). Nhiều CPU, nhiều thanh RAM và nhiều ổ đĩa có thể được kết nối với nhau dưới cùng một hệ điều hành, và một kết nối liên thông (interconnect) tốc độ cao cho phép bất kỳ CPU nào cũng có thể truy cập vào bất kỳ phần bộ nhớ hoặc ổ đĩa nào. Trong loại kiến trúc bộ nhớ dùng chung (*shared-memory architecture*) này, tất cả các thành phần có thể được xem như một máy duy nhất [1].[^ii-1]

[^ii-1]: Trong một cỗ máy lớn, mặc dù bất kỳ CPU nào cũng có thể truy cập bất kỳ phần bộ nhớ nào, một số dải bộ nhớ nằm gần một CPU hơn so với các CPU khác (đây gọi là kiến trúc truy cập bộ nhớ không đồng nhất — *nonuniform memory access*, hay NUMA [1]). Để sử dụng hiệu quả kiến trúc này, quá trình xử lý cần được chia nhỏ sao cho mỗi CPU chủ yếu truy cập vào vùng bộ nhớ nằm gần nó — điều này có nghĩa là việc phân vùng (partitioning) vẫn cần thiết, ngay cả khi bề ngoài đang chạy trên một máy duy nhất.

Vấn đề với cách tiếp cận bộ nhớ dùng chung là chi phí tăng nhanh hơn mức tuyến tính: một cỗ máy có số CPU gấp đôi, RAM gấp đôi và dung lượng đĩa gấp đôi so với một máy khác thường có giá đắt hơn gấp đôi rất nhiều. Và do các điểm nghẽn cổ chai (bottleneck), một cỗ máy có kích thước gấp đôi không hẳn đã xử lý được lượng tải gấp đôi. Kiến trúc bộ nhớ dùng chung có thể mang lại khả năng chịu lỗi ở mức hạn chế — các dòng máy cao cấp có linh kiện thay thế nóng (*hot-swappable*, bạn có thể thay ổ đĩa, thanh RAM và thậm chí cả CPU mà không cần tắt máy) — nhưng nó chắc chắn bị giới hạn trong một vị trí địa lý duy nhất.

Một cách tiếp cận khác là kiến trúc đĩa dùng chung (*shared-disk architecture*), sử dụng nhiều máy với CPU và RAM độc lập, nhưng lưu trữ dữ liệu trên một mảng đĩa dùng chung giữa các máy, được kết nối qua mạng tốc độ cao.[^ii-2] Kiến trúc này được sử dụng cho một số tác vụ kho dữ liệu (data warehousing), nhưng sự tranh chấp tài nguyên (contention) và chi phí phụ trội của việc khóa (locking) làm hạn chế khả năng mở rộng của cách tiếp cận đĩa dùng chung [2].

[^ii-2]: Thiết bị lưu trữ gắn mạng (Network Attached Storage — NAS) hoặc mạng khu vực lưu trữ (Storage Area Network — SAN).

### Kiến trúc Không dùng chung (Shared-Nothing Architectures)

Ngược lại, kiến trúc không dùng chung (*shared-nothing architectures*) [3] (đôi khi được gọi là **mở rộng theo chiều ngang** — *horizontal scaling* hay *scaling out*) đã trở nên rất phổ biến. Trong cách tiếp cận này, mỗi máy vật lý hoặc máy ảo chạy phần mềm cơ sở dữ liệu được gọi là một *nút mạng (node)*. Mỗi nút sử dụng CPU, RAM và ổ đĩa của riêng nó một cách độc lập. Mọi sự phối hợp giữa các nút đều được thực hiện ở tầng phần mềm, thông qua một mạng thông thường.

Hệ thống không dùng chung không đòi hỏi phần cứng đặc biệt nào, vì vậy bạn có thể sử dụng bất kỳ loại máy nào có tỷ lệ giá thành/hiệu năng tốt nhất. Bạn có thể phân tán dữ liệu ra nhiều khu vực địa lý khác nhau, nhờ đó giảm độ trễ cho người dùng và có khả năng sống sót ngay cả khi mất toàn bộ một trung tâm dữ liệu. Với việc triển khai máy ảo trên nền tảng đám mây, bạn không cần phải vận hành ở quy mô của Google: ngay cả với các công ty nhỏ, một kiến trúc phân tán đa khu vực (multi-region) giờ đây hoàn toàn khả thi.

Trong phần này của cuốn sách, chúng ta tập trung vào kiến trúc không dùng chung — không phải vì chúng nhất thiết là lựa chọn tốt nhất cho mọi trường hợp sử dụng, mà bởi vì chúng đòi hỏi sự cẩn trọng cao nhất từ bạn, người lập trình ứng dụng. Nếu dữ liệu của bạn được phân tán trên nhiều nút, bạn cần nhận thức được những ràng buộc và sự đánh đổi xảy ra trong một hệ thống phân tán như vậy — cơ sở dữ liệu không thể che giấu những điều này khỏi bạn một cách kỳ diệu được.

Mặc dù kiến trúc không dùng chung phân tán có nhiều ưu điểm, nó thường kéo theo sự phức tạp bổ sung cho ứng dụng và đôi khi làm hạn chế khả năng biểu đạt của các mô hình dữ liệu mà bạn có thể sử dụng. Trong một số trường hợp, một chương trình đơn luồng (single-threaded) đơn giản có thể đạt hiệu năng cao hơn đáng kể so với một cụm máy (cluster) có hơn 100 nhân CPU [4]. Mặt khác, các hệ thống không dùng chung có thể cực kỳ mạnh mẽ. Những chương tiếp theo sẽ đi sâu vào chi tiết các vấn đề phát sinh khi dữ liệu được phân tán.

## Nhân bản dữ liệu và Phân vùng (Replication Versus Partitioning)

Có hai cách phổ biến để phân tán dữ liệu trên nhiều nút:

- **Nhân bản dữ liệu (Replication):** Lưu giữ một bản sao của cùng một dữ liệu trên nhiều nút khác nhau, có thể ở các vị trí khác nhau. Nhân bản dữ liệu mang lại sự dự phòng: nếu một số nút không khả dụng, dữ liệu vẫn có thể được phục vụ từ các nút còn lại. Nhân bản cũng giúp cải thiện hiệu năng. Chúng ta sẽ thảo luận về nhân bản dữ liệu trong Chương 5.
- **Phân vùng (Partitioning):** Chia nhỏ một cơ sở dữ liệu lớn thành các tập hợp con nhỏ hơn gọi là *phân vùng (partition)* để các phân vùng khác nhau có thể được gán cho các nút khác nhau (còn gọi là **phân mảnh cơ sở dữ liệu — sharding**). Chúng ta sẽ thảo luận về phân vùng trong Chương 6.

Đây là hai cơ chế riêng biệt, nhưng chúng thường song hành cùng nhau, như minh họa trong Hình II-1.

![Hình II-1](images/fig_II_1.png)

> **Hình II-1.** Một cơ sở dữ liệu được chia thành hai phân vùng (Partition 1, Partition 2), với hai bản sao (Replica 1, Replica 2) cho mỗi phân vùng. (Mỗi cặp bản sao của cùng một phân vùng lưu giữ bản sao của cùng một dữ liệu.)

Với sự hiểu biết về những khái niệm đó, chúng ta có thể thảo luận về những sự đánh đổi khó khăn mà bạn cần thực hiện trong một hệ thống phân tán. Chúng ta sẽ bàn về giao dịch (transaction) trong Chương 7, vì điều đó sẽ giúp bạn hiểu tất cả những sự cố có thể xảy ra trong một hệ thống dữ liệu và những gì bạn có thể làm để xử lý chúng. Chúng ta sẽ kết thúc phần này của cuốn sách bằng cách thảo luận về những giới hạn căn bản của các hệ thống phân tán trong Chương 8 và Chương 9.

Sau này, trong Phần III của cuốn sách, chúng ta sẽ thảo luận cách bạn có thể kết hợp nhiều kho lưu trữ dữ liệu (có thể là phân tán) và tích hợp chúng thành một hệ thống lớn hơn, đáp ứng nhu cầu của một ứng dụng phức tạp. Nhưng trước hết, hãy nói về dữ liệu phân tán.

### Tài liệu tham khảo (Phần II)

- [1] Ulrich Drepper: “What Every Programmer Should Know About Memory,” akkadia.org, November 21, 2007.
- [2] Ben Stopford: “Shared Nothing vs. Shared Disk Architectures: An Independent View,” benstopford.com, November 24, 2009.
- [3] Michael Stonebraker: “The Case for Shared Nothing,” *IEEE Database Engineering Bulletin*, volume 9, number 1, pages 4-9, March 1986.
- [4] Frank McSherry, Michael Isard, and Derek G. Murray: “Scalability! But at What COST?,” at 15th USENIX Workshop on Hot Topics in Operating Systems (HotOS), May 2015.

---

# Chương 5: Nhân bản dữ liệu (Replication)

![Bản đồ minh họa Chương 5](image_0171_00.jpeg)

> *"Sự khác biệt lớn nhất giữa một thứ có thể gặp trục trặc và một thứ không thể nào gặp trục trặc là khi một thứ không thể nào gặp trục trặc lại gặp trục trặc, người ta thường không thể tiếp cận hay sửa chữa nó được."*
> — Douglas Adams, *Mostly Harmless* (1992)

**Nhân bản dữ liệu (Replication)** có nghĩa là lưu giữ một bản sao của cùng một dữ liệu trên nhiều máy được kết nối với nhau qua mạng. Như đã thảo luận trong phần giới thiệu Phần II, có một số lý do khiến bạn muốn nhân bản dữ liệu:

- Giữ dữ liệu gần người dùng về mặt địa lý (và nhờ đó giảm **độ trễ — Latency**)
- Cho phép hệ thống tiếp tục hoạt động ngay cả khi một số thành phần của nó gặp sự cố (và nhờ đó tăng **tính sẵn sàng — Availability**)
- Mở rộng theo chiều ngang số lượng máy có thể phục vụ các truy vấn đọc (và nhờ đó tăng **thông lượng — Throughput** đọc)

Trong chương này, chúng ta sẽ giả định rằng tập dữ liệu của bạn đủ nhỏ để mỗi máy có thể chứa một bản sao của toàn bộ tập dữ liệu. Sang Chương 6, chúng ta sẽ nới lỏng giả định đó và thảo luận về việc phân vùng (*sharding*) đối với các tập dữ liệu quá lớn cho một máy đơn lẻ. Trong các chương sau nữa, chúng ta sẽ bàn về nhiều loại lỗi khác nhau có thể xảy ra trong một hệ thống dữ liệu được nhân bản và cách xử lý chúng.

Nếu dữ liệu mà bạn đang nhân bản không thay đổi theo thời gian, thì việc nhân bản rất dễ dàng: bạn chỉ cần sao chép dữ liệu sang mọi nút một lần là xong. Toàn bộ cái khó của nhân bản nằm ở việc xử lý các *thay đổi* đối với dữ liệu được nhân bản, và đó chính là nội dung của chương này. Chúng ta sẽ thảo luận ba thuật toán phổ biến để nhân bản các thay đổi giữa các nút: nhân bản **đơn lãnh đạo (single-leader)**, **đa lãnh đạo (multi-leader)** và **không lãnh đạo (leaderless)**. Hầu hết mọi cơ sở dữ liệu phân tán đều sử dụng một trong ba cách tiếp cận này. Tất cả chúng đều có những ưu điểm và nhược điểm khác nhau mà chúng ta sẽ xem xét chi tiết.

Có rất nhiều sự đánh đổi cần cân nhắc khi nhân bản: ví dụ như nên dùng nhân bản đồng bộ (*synchronous*) hay bất đồng bộ (*asynchronous*), và cách xử lý các bản sao (replica) bị lỗi. Đó thường là các tùy chọn cấu hình trong cơ sở dữ liệu, và mặc dù chi tiết có thể khác nhau tùy từng cơ sở dữ liệu, các nguyên lý chung đều tương tự nhau qua nhiều cách triển khai khác nhau. Chúng ta sẽ thảo luận hệ quả của những lựa chọn đó trong chương này.

Nhân bản cơ sở dữ liệu là một chủ đề cũ — các nguyên lý cốt lõi không thay đổi nhiều kể từ khi chúng được nghiên cứu vào thập niên 1970 [1], bởi vì các giới hạn căn bản của mạng vẫn giữ nguyên. Tuy nhiên, bên ngoài giới nghiên cứu, nhiều lập trình viên trong một thời gian dài vẫn mặc định rằng một cơ sở dữ liệu chỉ gồm một nút duy nhất. Việc sử dụng phổ biến các cơ sở dữ liệu phân tán chỉ mới diễn ra gần đây hơn. Vì nhiều lập trình viên ứng dụng còn mới mẻ với lĩnh vực này, đã có rất nhiều hiểu lầm xoay quanh các vấn đề như **tính nhất quán cuối cùng (eventual consistency)**. Trong mục "Các vấn đề với độ trễ nhân bản" (trang 161), chúng ta sẽ làm rõ hơn về tính nhất quán cuối cùng và thảo luận những đảm bảo như *đọc lại dữ liệu của chính mình (read-your-writes)* và *đọc đơn điệu (monotonic reads)*.

## Lãnh đạo và Các nút theo sau (Leaders and Followers)

Mỗi nút lưu trữ một bản sao của cơ sở dữ liệu được gọi là một **bản sao (replica)**. Khi có nhiều bản sao, một câu hỏi tất yếu nảy sinh: làm thế nào để chúng ta đảm bảo rằng tất cả dữ liệu đều có mặt trên tất cả các bản sao?

Mọi thao tác ghi (write) vào cơ sở dữ liệu đều phải được xử lý bởi mọi bản sao; nếu không, các bản sao sẽ không còn chứa cùng một dữ liệu nữa. Giải pháp phổ biến nhất cho việc này được gọi là **nhân bản dựa trên lãnh đạo (leader-based replication)** (còn được biết đến là nhân bản *chủ động/bị động — active/passive* hoặc *chính-phụ — master-slave*) và được minh họa trong Hình 5-1. Cách thức hoạt động như sau:

1. Một trong các bản sao được chỉ định làm **lãnh đạo (leader)** (còn gọi là *master* hoặc *primary*). Khi các client muốn ghi vào cơ sở dữ liệu, chúng phải gửi yêu cầu đến leader, và leader trước tiên sẽ ghi dữ liệu mới vào bộ nhớ cục bộ của nó.
2. Các bản sao còn lại được gọi là **các nút theo sau (followers)** (*read replicas*, *slaves*, *secondaries*, hoặc *hot standbys*).[^5-1] Bất cứ khi nào leader ghi dữ liệu mới vào bộ nhớ cục bộ, nó cũng gửi thay đổi dữ liệu đó tới tất cả các follower như một phần của *nhật ký nhân bản (replication log)* hoặc *luồng thay đổi (change stream)*. Mỗi follower nhận nhật ký từ leader và cập nhật bản sao cơ sở dữ liệu cục bộ của mình tương ứng, bằng cách áp dụng tất cả các thao tác ghi theo đúng thứ tự mà chúng đã được xử lý trên leader.
3. Khi một client muốn đọc từ cơ sở dữ liệu, nó có thể truy vấn leader hoặc bất kỳ follower nào. Tuy nhiên, các thao tác ghi chỉ được chấp nhận trên leader (các follower ở trạng thái chỉ đọc — *read-only* — dưới góc nhìn của client).

[^5-1]: Những người khác nhau có định nghĩa khác nhau cho các máy chủ dự phòng nóng (*hot*), ấm (*warm*) và lạnh (*cold standby*). Ví dụ, trong PostgreSQL, *hot standby* dùng để chỉ một bản sao có nhận truy vấn đọc từ client, trong khi *warm standby* xử lý các thay đổi từ leader nhưng không xử lý bất kỳ truy vấn nào từ client. Trong phạm vi cuốn sách này, sự khác biệt đó không quan trọng.

![Hình 5-1](images/fig_5_1.png)

> **Hình 5-1.** Nhân bản dựa trên lãnh đạo (*master-slave*).
> Ví dụ minh họa: Người dùng 1234 cập nhật ảnh đại diện mới thông qua truy vấn đọc-ghi gửi tới Leader (`update users set picture_url = 'me-new.jpg' where user_id = 1234`). Leader gửi luồng nhân bản thay đổi dữ liệu (`table: users, primary key: 1234, column: picture_url, old_value: me-old.jpg, new_value: me-new.jpg, transaction: 987654321`) tới các Follower. Người dùng 2345 đọc hồ sơ của người dùng 1234 thông qua truy vấn chỉ đọc tới Follower (`select * from users where user_id = 1234`).

Chế độ nhân bản này là tính năng tích hợp sẵn của nhiều cơ sở dữ liệu quan hệ, chẳng hạn như PostgreSQL (từ phiên bản 9.0), MySQL, Oracle Data Guard [2] và AlwaysOn Availability Groups của SQL Server [3]. Nó cũng được sử dụng trong một số cơ sở dữ liệu phi quan hệ, bao gồm MongoDB, RethinkDB và Espresso [4]. Cuối cùng, nhân bản dựa trên lãnh đạo không chỉ giới hạn ở cơ sở dữ liệu: các trình môi giới thông điệp phân tán (distributed message broker) như Kafka [5] và hàng đợi sẵn sàng cao (highly available queues) của RabbitMQ [6] cũng sử dụng nó. Một số hệ thống tệp mạng và thiết bị khối được nhân bản (replicated block devices) như DRBD cũng hoạt động tương tự.

### Nhân bản Đồng bộ và Bất đồng bộ (Synchronous Versus Asynchronous Replication)

Một chi tiết quan trọng của hệ thống nhân bản là quá trình nhân bản diễn ra **đồng bộ (synchronous)** hay **bất đồng bộ (asynchronous)**. (Trong các cơ sở dữ liệu quan hệ, đây thường là một tùy chọn cấu hình; các hệ thống khác thường được lập trình cứng theo một trong hai kiểu.)

Hãy nghĩ về những gì xảy ra trong Hình 5-1, khi người dùng một trang web cập nhật ảnh đại diện của họ. Tại một thời điểm nào đó, client gửi yêu cầu cập nhật tới leader; ngay sau đó, leader nhận được yêu cầu. Tại một thời điểm tiếp theo, leader chuyển tiếp thay đổi dữ liệu tới các follower. Cuối cùng, leader thông báo cho client rằng việc cập nhật đã thành công. Hình 5-2 minh họa giao tiếp giữa các thành phần khác nhau của hệ thống: client của người dùng, leader và hai follower. Thời gian trôi từ trái sang phải. Một thông điệp yêu cầu hoặc phản hồi được thể hiện bằng mũi tên đậm.

![Hình 5-2](images/fig_5_2.png)

> **Hình 5-2.** Nhân bản dựa trên lãnh đạo với một follower đồng bộ (Follower 1) và một follower bất đồng bộ (Follower 2). Client gửi `update users set picture_url = 'me-new.jpg'` tới Leader; Leader chờ Follower 1 xác nhận đã nhận được dữ liệu thay đổi mới báo thành công cho người dùng, trong khi gửi thay đổi tới Follower 2 một cách bất đồng bộ với độ trễ đáng kể trước khi Follower 2 xử lý xong.

Trong ví dụ ở Hình 5-2, việc nhân bản tới follower 1 là **đồng bộ**: leader chờ cho đến khi follower 1 xác nhận đã nhận được thao tác ghi trước khi báo thành công cho người dùng, và trước khi làm cho thao tác ghi đó hiển thị với các client khác. Việc nhân bản tới follower 2 là **bất đồng bộ**: leader gửi thông điệp đi, nhưng không chờ phản hồi từ follower. Biểu đồ cho thấy có một độ trễ đáng kể trước khi follower 2 xử lý thông điệp.

Thông thường, quá trình nhân bản diễn ra khá nhanh: hầu hết các hệ thống cơ sở dữ liệu áp dụng thay đổi lên các follower chỉ trong chưa đầy một giây. Tuy nhiên, không có gì đảm bảo quá trình đó sẽ mất bao lâu. Có những hoàn cảnh mà follower có thể tụt lại phía sau leader tới vài phút hoặc hơn; ví dụ như khi một follower đang khôi phục sau sự cố, khi hệ thống đang vận hành gần mức công suất tối đa, hoặc khi có sự cố mạng giữa các nút.

Ưu điểm của nhân bản đồng bộ là follower được đảm bảo có một bản sao dữ liệu cập nhật nhất quán với leader. Nếu leader đột ngột gặp sự cố, chúng ta có thể chắc chắn rằng dữ liệu vẫn còn trên follower. Nhược điểm là nếu follower đồng bộ không phản hồi (do bị sập, lỗi mạng hoặc bất kỳ lý do nào khác), thao tác ghi sẽ không thể được xử lý. Leader buộc phải chặn tất cả các thao tác ghi và chờ cho đến khi bản sao đồng bộ khả dụng trở lại.

Vì lý do đó, việc cấu hình *tất cả* các follower đều đồng bộ là điều phi thực tế: chỉ cần một nút ngừng hoạt động cũng sẽ khiến toàn bộ hệ thống bị đình trệ. Trên thực tế, nếu bạn bật nhân bản đồng bộ trên cơ sở dữ liệu, điều đó thường có nghĩa là *một* trong các follower là đồng bộ, còn những follower khác là bất đồng bộ. Nếu follower đồng bộ trở nên không khả dụng hoặc chậm chạp, một trong các follower bất đồng bộ sẽ được chuyển thành đồng bộ. Điều này đảm bảo bạn luôn có bản sao dữ liệu cập nhật mới nhất trên ít nhất hai nút: leader và một follower đồng bộ. Cấu hình này đôi khi còn được gọi là **bán đồng bộ (semi-synchronous)** [7].

Thông thường, nhân bản dựa trên lãnh đạo được cấu hình hoàn toàn bất đồng bộ. Trong trường hợp này, nếu leader gặp sự cố và không thể phục hồi, bất kỳ thao tác ghi nào chưa kịp nhân bản sang các follower đều sẽ bị mất. Điều này có nghĩa là một thao tác ghi không được đảm bảo tính bền vững (*durable*), ngay cả khi nó đã được xác nhận thành công với client. Tuy nhiên, một cấu hình hoàn toàn bất đồng bộ có ưu điểm là leader có thể tiếp tục xử lý các thao tác ghi ngay cả khi tất cả các follower của nó đều bị tụt lại phía sau.

Việc làm suy yếu tính bền vững nghe có vẻ là một sự đánh đổi tồi tệ, nhưng nhân bản bất đồng bộ vẫn được sử dụng rộng rãi, đặc biệt nếu có nhiều follower hoặc nếu chúng phân tán về mặt địa lý. Chúng ta sẽ quay lại vấn đề này trong mục "Các vấn đề với độ trễ nhân bản" (trang 161).

> **Nghiên cứu về Nhân bản dữ liệu**
>
> Việc hệ thống nhân bản bất đồng bộ bị mất dữ liệu nếu leader gặp sự cố có thể là một vấn đề nghiêm trọng, nên các nhà nghiên cứu vẫn tiếp tục tìm tòi những phương pháp nhân bản không làm mất dữ liệu mà vẫn mang lại hiệu năng và tính sẵn sàng tốt. Ví dụ, *nhân bản chuỗi (chain replication)* [8, 9] là một biến thể của nhân bản đồng bộ đã được triển khai thành công trong một số hệ thống như Microsoft Azure Storage [10, 11].
>
> Có một mối liên hệ chặt chẽ giữa tính nhất quán của nhân bản dữ liệu và *đồng thuận (consensus)* (khiến nhiều nút cùng nhất trí về một giá trị), và chúng ta sẽ khám phá mảng lý thuyết này chi tiết hơn trong Chương 9. Trong chương này, chúng ta sẽ tập trung vào các hình thức nhân bản đơn giản hơn đang được sử dụng phổ biến nhất trong các cơ sở dữ liệu ngoài thực tế.

### Thiết lập các Follower mới (Setting Up New Followers)

Thỉnh thoảng, bạn cần thiết lập các follower mới — có thể để tăng số lượng bản sao, hoặc để thay thế các nút bị lỗi. Làm thế nào để bạn đảm bảo rằng follower mới có một bản sao chính xác dữ liệu của leader?

Việc chỉ sao chép đơn thuần các tệp dữ liệu từ nút này sang nút khác thường không đủ: các client liên tục ghi vào cơ sở dữ liệu và dữ liệu luôn biến động, vì vậy một thao tác sao chép tệp thông thường sẽ nhìn thấy các phần khác nhau của cơ sở dữ liệu tại các thời điểm khác nhau. Kết quả thu được có thể hoàn toàn vô nghĩa.

Bạn có thể làm cho các tệp trên đĩa nhất quán bằng cách khóa (lock) cơ sở dữ liệu (khiến nó không thể nhận thao tác ghi), nhưng điều đó đi ngược lại mục tiêu tính sẵn sàng cao của chúng ta. May mắn thay, việc thiết lập một follower thường có thể thực hiện mà không cần thời gian ngừng hoạt động (downtime). Về mặt khái niệm, quy trình diễn ra như sau:

1. Chụp một **ảnh chụp nhanh nhất quán (consistent snapshot)** của cơ sở dữ liệu trên leader tại một thời điểm nào đó — nếu có thể, không cần khóa toàn bộ cơ sở dữ liệu. Hầu hết các cơ sở dữ liệu đều có tính năng này vì nó cũng cần thiết cho việc sao lưu (backup). Trong một số trường hợp, cần đến công cụ bên thứ ba, chẳng hạn như `innobackupex` cho MySQL [12].
2. Sao chép ảnh chụp nhanh đó sang nút follower mới.
3. Follower kết nối tới leader và yêu cầu toàn bộ các thay đổi dữ liệu đã xảy ra kể từ thời điểm ảnh chụp nhanh được tạo. Điều này đòi hỏi ảnh chụp nhanh phải được gắn với một vị trí chính xác trong nhật ký nhân bản của leader. Vị trí đó có nhiều tên gọi khác nhau: ví dụ, PostgreSQL gọi nó là *số thứ tự nhật ký (log sequence number)*, còn MySQL gọi là *tọa độ binlog (binlog coordinates)*.
4. Khi follower đã xử lý xong lượng thay đổi dữ liệu tồn đọng kể từ lúc chụp ảnh nhanh, ta nói rằng nó đã **bắt kịp (caught up)**. Giờ đây nó có thể tiếp tục xử lý các thay đổi dữ liệu từ leader ngay khi chúng phát sinh.

Các bước thực tế để thiết lập một follower khác nhau đáng kể tùy theo từng cơ sở dữ liệu. Ở một số hệ thống, quy trình này hoàn toàn tự động, trong khi ở những hệ thống khác, nó có thể là một quy trình nhiều bước khá rắc rối mà người quản trị phải thực hiện thủ công.

### Xử lý sự cố ngừng hoạt động của nút (Handling Node Outages)

Bất kỳ nút nào trong hệ thống cũng có thể ngừng hoạt động, có thể bất ngờ do lỗi, hoặc hoàn toàn dễ đoán trước do bảo trì theo kế hoạch (ví dụ: khởi động lại máy để cài bản vá bảo mật nhân hệ điều hành). Khả năng khởi động lại từng nút riêng lẻ mà không gây gián đoạn hệ thống là một lợi thế lớn cho việc vận hành và bảo trì. Vì vậy, mục tiêu của chúng ta là giữ cho toàn bộ hệ thống tiếp tục chạy bất chấp lỗi ở từng nút riêng lẻ, và giữ cho tác động của một sự cố nút ở mức nhỏ nhất có thể.

Làm thế nào để bạn đạt được tính sẵn sàng cao với nhân bản dựa trên lãnh đạo?

#### Lỗi ở Follower: Khôi phục bắt kịp (Catch-up recovery)

Trên đĩa cục bộ của mình, mỗi follower lưu giữ một nhật ký về các thay đổi dữ liệu đã nhận từ leader. Nếu một follower bị sập và được khởi động lại, hoặc nếu kết nối mạng giữa leader và follower bị gián đoạn tạm thời, follower có thể khôi phục khá dễ dàng: từ nhật ký của mình, nó biết giao dịch cuối cùng đã được xử lý trước khi sự cố xảy ra. Do đó, follower có thể kết nối lại với leader và yêu cầu toàn bộ các thay đổi dữ liệu đã diễn ra trong khoảng thời gian bị ngắt kết nối. Khi đã áp dụng các thay đổi này, nó đã bắt kịp leader và có thể tiếp tục nhận luồng thay đổi dữ liệu như trước.

#### Lỗi ở Leader: Chuyển đổi dự phòng (Failover)

Xử lý sự cố của leader phức tạp hơn nhiều: một trong các follower cần được thăng cấp lên làm leader mới, các client cần được cấu hình lại để gửi thao tác ghi tới leader mới, và các follower còn lại cần bắt đầu nhận thay đổi dữ liệu từ leader mới. Quá trình này được gọi là **chuyển đổi dự phòng (failover)**.

Failover có thể diễn ra thủ công (quản trị viên được thông báo rằng leader đã hỏng và thực hiện các bước cần thiết để tạo leader mới) hoặc tự động. Một quy trình failover tự động thường bao gồm các bước sau:

1. **Xác định rằng leader đã hỏng.** Có rất nhiều thứ có thể gặp trục trặc: sập phần mềm, mất điện, sự cố mạng, v.v. Không có cách nào hoàn hảo tuyệt đối để phát hiện chính xác chuyện gì đã xảy ra, nên hầu hết hệ thống đơn giản sử dụng cơ chế *hết thời gian chờ (timeout)*: các nút thường xuyên gửi thông điệp qua lại cho nhau, và nếu một nút không phản hồi trong một khoảng thời gian — chẳng hạn 30 giây — nó được xem là đã chết. (Nếu leader bị tắt có chủ đích để bảo trì theo kế hoạch, điều này không áp dụng.)
2. **Chọn một leader mới.** Việc này có thể được thực hiện thông qua một quy trình bầu chọn (nơi leader được chọn bởi đa số các bản sao còn lại), hoặc một leader mới có thể được chỉ định bởi một nút điều phối đã được bầu từ trước. Ứng viên tốt nhất cho vị trí lãnh đạo thường là bản sao có dữ liệu thay đổi cập nhật nhất từ leader cũ (nhằm giảm thiểu mất mát dữ liệu). Việc khiến tất cả các nút nhất trí về một leader mới là một bài toán *đồng thuận (consensus)*, sẽ được thảo luận chi tiết trong Chương 9.
3. **Cấu hình lại hệ thống để sử dụng leader mới.** Các client giờ đây cần gửi yêu cầu ghi tới leader mới (chúng ta sẽ thảo luận điều này ở mục "Định tuyến yêu cầu", trang 214). Nếu leader cũ quay trở lại, nó có thể vẫn tin rằng mình là leader mà không nhận ra các bản sao khác đã buộc nó phải thoái vị. Hệ thống cần đảm bảo rằng leader cũ trở thành một follower và công nhận leader mới.

Quá trình failover tiềm ẩn rất nhiều rủi ro có thể xảy ra sự cố:

- Nếu sử dụng nhân bản bất đồng bộ, leader mới có thể chưa nhận được hết các thao tác ghi từ leader cũ trước khi nó bị sập. Nếu leader cũ gia nhập lại cụm sau khi leader mới đã được chọn, điều gì nên xảy ra với những thao tác ghi đó? Trong lúc đó, leader mới có thể đã nhận các thao tác ghi xung đột. Giải pháp phổ biến nhất là đơn giản loại bỏ các thao tác ghi chưa được nhân bản của leader cũ, điều này có thể vi phạm kỳ vọng về tính bền vững của client.
- Việc loại bỏ thao tác ghi đặc biệt nguy hiểm nếu các hệ thống lưu trữ khác bên ngoài cơ sở dữ liệu cần được đồng bộ với nội dung của cơ sở dữ liệu. Ví dụ, trong một sự cố tại GitHub [13], một follower MySQL bị lỗi thời đã được thăng cấp làm leader. Cơ sở dữ liệu này dùng bộ đếm tự tăng (*autoincrementing counter*) để gán khóa chính (primary key) cho các hàng mới, nhưng vì bộ đếm của leader mới bị trễ so với leader cũ, nó đã tái sử dụng một số khóa chính từng được leader cũ cấp phát trước đó. Các khóa chính này cũng được dùng trong một kho lưu trữ Redis, nên việc tái sử dụng khóa chính đã dẫn đến sự bất nhất quán giữa MySQL và Redis, khiến một số dữ liệu riêng tư bị lộ cho nhầm người dùng.
- Trong một số kịch bản lỗi nhất định (xem Chương 8), có thể xảy ra tình huống hai nút đều tin rằng mình là leader. Tình huống này gọi là **chia tách não (split brain)** và rất nguy hiểm: nếu cả hai leader đều chấp nhận thao tác ghi mà không có quy trình giải quyết xung đột (xem mục "Nhân bản đa lãnh đạo", trang 168), dữ liệu gần như chắc chắn sẽ bị mất hoặc hỏng. Như một chốt an toàn, một số hệ thống có cơ chế buộc tắt một nút nếu phát hiện có hai leader.[^5-2] Tuy nhiên, nếu cơ chế này không được thiết kế cẩn thận, bạn có thể rơi vào cảnh cả hai nút đều bị tắt [14].
- Khoảng thời gian timeout bao nhiêu là hợp lý trước khi tuyên bố leader đã chết? Timeout càng dài đồng nghĩa thời gian khôi phục càng lâu khi leader gặp sự cố thật. Tuy nhiên, nếu timeout quá ngắn, có thể xảy ra các đợt failover không cần thiết. Ví dụ, một đợt tăng tải đột biến tạm thời có thể làm thời gian phản hồi của nút vượt quá ngưỡng timeout, hoặc một trục trặc mạng có thể làm gói tin đến trễ. Nếu hệ thống vốn đã chật vật với tải cao hoặc sự cố mạng, một đợt failover không cần thiết nhiều khả năng sẽ khiến tình hình tệ hơn chứ không khá lên.

[^5-2]: Cách tiếp cận này được gọi là *rào chắn (fencing)* hoặc, mạnh mẽ hơn, *Bắn vào đầu nút kia (Shoot The Other Node In The Head — STONITH)*. Chúng ta sẽ thảo luận chi tiết hơn về fencing trong mục "Lãnh đạo và ổ khóa" (trang 301).

Không có giải pháp dễ dàng nào cho các vấn đề này. Vì lý do đó, một số đội ngũ vận hành thích thực hiện failover thủ công, ngay cả khi phần mềm hỗ trợ failover tự động.

Những vấn đề này — lỗi nút, mạng không đáng tin cậy, và sự đánh đổi giữa tính nhất quán của bản sao, tính bền vững, tính sẵn sàng và độ trễ — thực chất là những bài toán căn bản trong các hệ thống phân tán. Trong Chương 8 và Chương 9, chúng ta sẽ thảo luận sâu hơn về chúng.

### Triển khai Nhật ký nhân bản (Implementation of Replication Logs)

Nhân bản dựa trên lãnh đạo hoạt động như thế nào bên dưới tầng sâu? Có nhiều phương pháp nhân bản khác nhau được sử dụng trong thực tế, hãy cùng điểm qua từng phương pháp một cách ngắn gọn.

#### Nhân bản dựa trên câu lệnh (Statement-based replication)

Trong trường hợp đơn giản nhất, leader ghi nhật ký mọi yêu cầu ghi (câu lệnh) mà nó thực thi và gửi nhật ký câu lệnh đó tới các follower. Đối với cơ sở dữ liệu quan hệ, điều này có nghĩa là mọi câu lệnh `INSERT`, `UPDATE`, hoặc `DELETE` đều được chuyển tiếp tới các follower, và mỗi follower phân tích cú pháp (*parse*) rồi thực thi câu lệnh SQL đó như thể nó được nhận trực tiếp từ client.

Mặc dù nghe có vẻ hợp lý, có nhiều cách mà phương pháp nhân bản này có thể bị đổ vỡ:

- Bất kỳ câu lệnh nào gọi hàm bất định (*nondeterministic function*), chẳng hạn như `NOW()` để lấy ngày giờ hiện tại hoặc `RAND()` để lấy số ngẫu nhiên, nhiều khả năng sẽ sinh ra một giá trị khác nhau trên mỗi bản sao.
- Nếu các câu lệnh sử dụng cột tự tăng (*autoincrementing*), hoặc nếu chúng phụ thuộc vào dữ liệu đang có sẵn trong cơ sở dữ liệu (ví dụ: `UPDATE ... WHERE <condition>`), chúng phải được thực thi theo *chính xác cùng một thứ tự* trên mỗi bản sao, nếu không chúng có thể tạo ra kết quả khác nhau. Điều này có thể gây hạn chế khi có nhiều giao dịch chạy đồng thời (*concurrently*).
- Các câu lệnh có tác dụng phụ (ví dụ: trigger, stored procedure, hàm do người dùng định nghĩa) có thể dẫn đến các tác dụng phụ khác nhau xảy ra trên mỗi bản sao, trừ phi các tác dụng phụ đó hoàn toàn tất định (*deterministic*).

Có thể khắc phục tạm các vấn đề đó — ví dụ, leader có thể thay thế bất kỳ lời gọi hàm bất định nào bằng một giá trị trả về cố định khi ghi nhật ký câu lệnh, để mọi follower đều nhận được cùng một giá trị. Tuy nhiên, vì có quá nhiều trường hợp biên (*edge case*), các phương pháp nhân bản khác hiện nay thường được ưa chuộng hơn.

Nhân bản dựa trên câu lệnh từng được dùng trong MySQL trước phiên bản 5.1. Ngày nay nó vẫn đôi khi được sử dụng vì khá gọn nhẹ, nhưng mặc định MySQL hiện tự động chuyển sang nhân bản dựa trên hàng (*row-based replication*, sẽ bàn ngay sau đây) nếu có bất kỳ yếu tố bất định nào trong câu lệnh. VoltDB sử dụng nhân bản dựa trên câu lệnh, và đảm bảo tính an toàn bằng cách yêu cầu các giao dịch phải hoàn toàn tất định [15].

#### Truyền nhật ký ghi trước (Write-ahead log — WAL shipping)

Trong Chương 3, chúng ta đã thảo luận cách các bộ máy lưu trữ (*storage engine*) biểu diễn dữ liệu trên đĩa, và nhận thấy rằng thông thường mọi thao tác ghi đều được nối thêm vào cuối một tệp nhật ký (*log*):

- Trong trường hợp bộ máy lưu trữ cấu trúc nhật ký (*log-structured storage engine*, xem "SSTables và LSM-Trees" trang 76), tệp nhật ký này là nơi lưu trữ chính. Các phân đoạn nhật ký được nén gọn (*compacted*) và thu gom rác (*garbage-collected*) ở chế độ nền.
- Trong trường hợp cây B (*B-tree*, xem "B-Trees" trang 79), vốn ghi đè lên từng khối đĩa riêng lẻ, mọi sửa đổi trước hết đều được ghi vào một nhật ký ghi trước (*write-ahead log*) để chỉ mục (*index*) có thể được khôi phục về trạng thái nhất quán sau khi gặp sự cố.

Trong cả hai trường hợp, nhật ký đều là một chuỗi byte chỉ nối thêm (*append-only*) chứa toàn bộ các thao tác ghi vào cơ sở dữ liệu. Chúng ta có thể dùng chính tệp nhật ký đó để xây dựng một bản sao trên nút khác: bên cạnh việc ghi nhật ký ra đĩa, leader cũng gửi nó qua mạng tới các follower.

Khi follower xử lý nhật ký này, nó xây dựng một bản sao của *chính xác cùng các cấu trúc dữ liệu* như trên leader. Phương pháp nhân bản này được sử dụng trong PostgreSQL và Oracle, cùng nhiều hệ thống khác [16].

Nhược điểm chính là nhật ký mô tả dữ liệu ở mức rất thấp: một tệp WAL chứa chi tiết về những byte nào đã bị thay đổi trong những khối đĩa nào. Điều này làm cho quá trình nhân bản gắn chặt với cấu trúc nội tại của bộ máy lưu trữ. Nếu cơ sở dữ liệu thay đổi định dạng lưu trữ từ phiên bản này sang phiên bản khác, thông thường sẽ không thể chạy các phiên bản phần mềm cơ sở dữ liệu khác nhau trên leader và follower.

Điều đó nghe có vẻ là một chi tiết triển khai nhỏ, nhưng nó có thể gây tác động vận hành rất lớn. Nếu giao thức nhân bản cho phép follower dùng phiên bản phần mềm mới hơn leader, bạn có thể thực hiện nâng cấp phần mềm cơ sở dữ liệu không gián đoạn (*zero-downtime upgrade*) bằng cách nâng cấp các follower trước rồi thực hiện failover để đưa một trong các nút đã nâng cấp lên làm leader mới. Nếu giao thức nhân bản không cho phép sự lệch phiên bản này, như thường thấy với WAL shipping, những lần nâng cấp như vậy sẽ đòi hỏi phải ngừng hoạt động hệ thống.

#### Nhân bản nhật ký logic / dựa trên hàng (Logical / row-based log replication)

Một giải pháp thay thế là sử dụng các định dạng nhật ký khác nhau cho việc nhân bản và cho bộ máy lưu trữ, giúp tách rời nhật ký nhân bản khỏi cấu trúc nội tại của bộ máy lưu trữ. Loại nhật ký nhân bản này được gọi là **nhật ký logic (logical log)**, để phân biệt với cách biểu diễn dữ liệu (vật lý) của bộ máy lưu trữ.

Một nhật ký logic cho cơ sở dữ liệu quan hệ thường là một chuỗi các bản ghi mô tả thao tác ghi vào các bảng cơ sở dữ liệu ở mức độ từng hàng (*row*):

- Đối với một hàng được chèn mới, nhật ký chứa giá trị mới của tất cả các cột.
- Đối với một hàng bị xóa, nhật ký chứa đủ thông tin để định danh duy nhất hàng đã bị xóa. Thông thường đây sẽ là khóa chính, nhưng nếu bảng không có khóa chính, giá trị cũ của tất cả các cột cần được ghi lại.
- Đối với một hàng được cập nhật, nhật ký chứa đủ thông tin để định danh duy nhất hàng được cập nhật, cùng với giá trị mới của tất cả các cột (hoặc ít nhất là giá trị mới của tất cả các cột đã thay đổi).

Một giao dịch sửa đổi nhiều hàng sẽ sinh ra nhiều bản ghi nhật ký như vậy, theo sau là một bản ghi cho biết giao dịch đã được xác nhận hoàn tất (*committed*). `binlog` của MySQL (khi được cấu hình dùng nhân bản dựa trên hàng) sử dụng cách tiếp cận này [17].

Vì nhật ký logic được tách rời khỏi cấu trúc nội tại của bộ máy lưu trữ, nó dễ dàng duy trì khả năng tương thích ngược hơn, cho phép leader và follower chạy các phiên bản phần mềm cơ sở dữ liệu khác nhau, hoặc thậm chí các bộ máy lưu trữ khác nhau.

Định dạng nhật ký logic cũng dễ dàng hơn cho các ứng dụng bên ngoài phân tích cú pháp (*parse*). Khía cạnh này rất hữu ích nếu bạn muốn gửi nội dung của một cơ sở dữ liệu sang hệ thống bên ngoài, chẳng hạn như một kho dữ liệu (*data warehouse*) để phân tích ngoại tuyến, hoặc để xây dựng các chỉ mục và bộ nhớ đệm (**Cache**) tùy chỉnh [18]. Kỹ thuật này được gọi là *bắt giữ thay đổi dữ liệu (change data capture)*, và chúng ta sẽ quay lại với nó ở Chương 11.

#### Nhân bản dựa trên trigger (Trigger-based replication)

Các cách tiếp cận nhân bản được mô tả từ đầu đến giờ đều do hệ thống cơ sở dữ liệu tự triển khai, không cần đến bất kỳ mã nguồn ứng dụng nào. Trong nhiều trường hợp, đó chính xác là điều bạn muốn — nhưng có một số hoàn cảnh cần sự linh hoạt cao hơn. Ví dụ: nếu bạn chỉ muốn nhân bản một tập hợp con của dữ liệu, hoặc muốn nhân bản từ loại cơ sở dữ liệu này sang loại khác, hoặc nếu bạn cần logic giải quyết xung đột (xem mục "Xử lý xung đột ghi", trang 171), thì bạn có thể cần đưa việc nhân bản lên tầng ứng dụng.

Một số công cụ, chẳng hạn như Oracle GoldenGate [19], có thể cung cấp các thay đổi dữ liệu cho ứng dụng bằng cách đọc nhật ký của cơ sở dữ liệu. Một giải pháp thay thế là sử dụng các tính năng có sẵn trong nhiều cơ sở dữ liệu quan hệ: *trigger* và *stored procedure*.

Một *trigger* cho phép bạn đăng ký mã ứng dụng tùy chỉnh tự động thực thi khi một thay đổi dữ liệu (giao dịch ghi) xảy ra trong hệ thống cơ sở dữ liệu. Trigger có cơ hội ghi lại thay đổi này vào một bảng riêng biệt, từ đó một tiến trình bên ngoài có thể đọc được. Tiến trình bên ngoài đó sau đó có thể áp dụng bất kỳ logic ứng dụng cần thiết nào và nhân bản thay đổi dữ liệu sang một hệ thống khác. Ví dụ, Databus cho Oracle [20] và Bucardo cho Postgres [21] hoạt động theo cách này.

Nhân bản dựa trên trigger thường có chi phí phụ trội (*overhead*) lớn hơn các phương pháp nhân bản khác, và dễ gặp lỗi cũng như nhiều hạn chế hơn so với tính năng nhân bản tích hợp sẵn của cơ sở dữ liệu. Tuy nhiên, nó vẫn có thể hữu ích nhờ tính linh hoạt của mình.

## Các vấn đề với độ trễ nhân bản (Problems with Replication Lag)

Khả năng chịu lỗi khi nút ngừng hoạt động chỉ là một lý do để muốn nhân bản dữ liệu. Như đã đề cập ở phần giới thiệu Phần II, các lý do khác là **khả năng mở rộng** (xử lý nhiều yêu cầu hơn mức một máy đơn lẻ có thể gánh) và **độ trễ** (đặt các bản sao gần người dùng hơn về mặt địa lý).

Nhân bản dựa trên lãnh đạo đòi hỏi mọi thao tác ghi phải đi qua một nút duy nhất, nhưng các truy vấn chỉ đọc có thể đi tới bất kỳ bản sao nào. Đối với các khối lượng công việc bao gồm phần lớn là đọc và chỉ một tỷ lệ nhỏ là ghi (một mô hình phổ biến trên web), có một lựa chọn rất hấp dẫn: tạo ra nhiều follower, và phân phối các yêu cầu đọc qua các follower đó. Điều này giúp giảm tải cho leader và cho phép các yêu cầu đọc được phục vụ bởi các bản sao ở gần người dùng.

Trong kiến trúc mở rộng khả năng đọc (*read-scaling*) này, bạn có thể tăng năng lực phục vụ các yêu cầu chỉ đọc đơn giản bằng cách thêm nhiều follower hơn. Tuy nhiên, cách tiếp cận này trên thực tế chỉ khả thi với nhân bản bất đồng bộ — nếu bạn cố gắng nhân bản đồng bộ tới tất cả các follower, chỉ một sự cố nút đơn lẻ hoặc sự cố mạng sẽ khiến toàn bộ hệ thống không thể ghi được nữa. Và càng có nhiều nút, xác suất một nút bị sập càng cao, nên cấu hình hoàn toàn đồng bộ sẽ rất thiếu tin cậy.

Đáng tiếc là nếu một ứng dụng đọc từ một follower bất đồng bộ, nó có thể nhìn thấy thông tin lỗi thời nếu follower đó bị tụt lại phía sau. Điều này dẫn đến những sự bất nhất quán rõ rệt trong cơ sở dữ liệu: nếu bạn chạy cùng một truy vấn trên leader và trên một follower tại cùng một thời điểm, bạn có thể nhận được các kết quả khác nhau, vì chưa phải mọi thao tác ghi đều đã được phản ánh trên follower. Sự bất nhất quán này chỉ là trạng thái tạm thời — nếu bạn ngừng ghi vào cơ sở dữ liệu và chờ một lúc, các follower cuối cùng sẽ bắt kịp và trở nên nhất quán với leader. Vì lý do đó, hiệu ứng này được gọi là **tính nhất quán cuối cùng (eventual consistency)** [22, 23].[^5-3]

[^5-3]: Thuật ngữ *eventual consistency* được đặt ra bởi Douglas Terry và cộng sự [24], được Werner Vogels phổ biến rộng rãi [22], và trở thành khẩu hiệu của nhiều dự án NoSQL. Tuy nhiên, không chỉ cơ sở dữ liệu NoSQL mới có tính nhất quán cuối cùng: các follower trong một cơ sở dữ liệu quan hệ nhân bản bất đồng bộ cũng có đặc tính y hệt.

Từ "cuối cùng" (*eventually*) được dùng một cách cố ý mơ hồ: nhìn chung, không có giới hạn nào cho việc một bản sao có thể tụt lại phía sau bao xa. Trong vận hành bình thường, độ trễ giữa lúc một thao tác ghi xảy ra trên leader và lúc nó được phản ánh trên follower — gọi là **độ trễ nhân bản (replication lag)** — có thể chỉ là một phần nhỏ của giây, và không thể nhận ra trên thực tế. Tuy nhiên, nếu hệ thống đang chạy gần hết công suất hoặc có trục trặc trong mạng, độ trễ có thể dễ dàng tăng lên vài giây hoặc thậm chí vài phút. Khi độ trễ lớn như vậy, những bất nhất quán mà nó gây ra không còn là vấn đề lý thuyết nữa mà trở thành vấn đề thực sự đối với ứng dụng. Trong mục này, chúng ta sẽ nêu bật ba ví dụ về các vấn đề dễ xảy ra khi có độ trễ nhân bản và phác thảo một số hướng tiếp cận để giải quyết chúng.

### Đọc dữ liệu của chính mình (Reading Your Own Writes)

Nhiều ứng dụng cho phép người dùng gửi một dữ liệu nào đó rồi xem lại những gì họ vừa gửi. Đây có thể là một bản ghi trong cơ sở dữ liệu khách hàng, hoặc một bình luận trong chuỗi thảo luận, hoặc thứ gì đó tương tự. Khi dữ liệu mới được gửi lên, nó phải được chuyển tới leader, nhưng khi người dùng xem dữ liệu, nó có thể được đọc từ một follower. Điều này đặc biệt phù hợp nếu dữ liệu thường xuyên được xem nhưng chỉ thỉnh thoảng mới được ghi.

Với nhân bản bất đồng bộ, có một vấn đề xảy ra như minh họa ở Hình 5-3: nếu người dùng xem dữ liệu ngay sau khi thực hiện thao tác ghi, dữ liệu mới có thể chưa kịp truyền tới bản sao. Dưới mắt người dùng, có vẻ như dữ liệu họ vừa gửi đã bị mất, và họ hoàn toàn có lý do để không hài lòng.

![Hình 5-3](images/fig_5_3.png)

> **Hình 5-3.** Người dùng thực hiện một thao tác ghi, ngay sau đó là một thao tác đọc từ một bản sao bị cũ dữ liệu. Để ngăn chặn sự bất thường này, chúng ta cần tính nhất quán *đọc sau khi ghi (read-after-write consistency)*.
> Diễn biến minh họa: Người dùng 1234 gửi `insert into comments (author, reply_to, message) values (1234, 55555, 'Sounds good!')` tới Leader và nhận phản hồi `ok`. Leader nhân bản sang Follower 1 và Follower 2 chậm hơn. Ngay sau đó, người dùng 1234 thực hiện `select * from comments where reply_to = 55555` trên Follower 2 và nhận về kết quả rỗng (*no results!*).

Trong tình huống này, chúng ta cần **tính nhất quán đọc sau khi ghi (read-after-write consistency)**, còn được biết đến là **tính nhất quán đọc dữ liệu của chính mình (read-your-writes consistency)** [24]. Đây là một đảm bảo rằng nếu người dùng tải lại trang, họ sẽ luôn nhìn thấy bất kỳ cập nhật nào mà chính họ đã gửi lên. Nó không hứa hẹn gì về dữ liệu của người dùng khác: cập nhật của người khác có thể chưa hiển thị cho đến một thời điểm sau đó. Tuy nhiên, nó trấn an người dùng rằng dữ liệu đầu vào của họ đã được lưu đúng cách.

Làm thế nào để triển khai tính nhất quán đọc sau khi ghi trong một hệ thống nhân bản dựa trên lãnh đạo? Có nhiều kỹ thuật khả thi, chẳng hạn như:

- Khi đọc thứ gì đó mà người dùng *có thể đã sửa đổi*, hãy đọc nó từ leader; nếu không, hãy đọc từ follower. Điều này đòi hỏi bạn phải có cách biết liệu thứ gì đó có thể đã bị sửa đổi hay chưa mà không cần thực sự truy vấn nó. Ví dụ, thông tin hồ sơ cá nhân trên mạng xã hội thông thường chỉ có chủ sở hữu hồ sơ mới được phép chỉnh sửa, không ai khác sửa được. Do đó, một quy tắc đơn giản là: luôn đọc hồ sơ của chính người dùng đó từ leader, còn hồ sơ của mọi người dùng khác thì đọc từ follower.
- Nếu hầu hết mọi thứ trong ứng dụng đều có khả năng được người dùng chỉnh sửa, cách tiếp cận trên sẽ không hiệu quả, vì phần lớn dữ liệu sẽ phải đọc từ leader (làm mất đi lợi ích của việc mở rộng khả năng đọc). Trong trường hợp đó, có thể dùng các tiêu chí khác để quyết định xem có nên đọc từ leader hay không. Ví dụ, bạn có thể theo dõi thời điểm cập nhật gần nhất và, trong vòng một phút sau lần cập nhật cuối, thực hiện mọi thao tác đọc từ leader. Bạn cũng có thể giám sát độ trễ nhân bản trên các follower và chặn các truy vấn tới bất kỳ follower nào bị trễ hơn một phút so với leader.
- Client có thể ghi nhớ dấu thời gian (*timestamp*) của lần ghi gần nhất — khi đó hệ thống có thể đảm bảo rằng bản sao phục vụ mọi thao tác đọc cho người dùng đó đã phản ánh các cập nhật ít nhất là đến dấu thời gian đó. Nếu một bản sao chưa đủ mới, thao tác đọc có thể được chuyển sang bản sao khác xử lý, hoặc truy vấn có thể chờ cho đến khi bản sao bắt kịp. Dấu thời gian này có thể là một *dấu thời gian logic (logical timestamp)* (thứ gì đó biểu thị thứ tự các thao tác ghi, như số thứ tự nhật ký) hoặc đồng hồ hệ thống thực tế (trong trường hợp này, việc đồng bộ hóa đồng hồ trở nên cực kỳ quan trọng; xem mục "Đồng hồ không đáng tin cậy", trang 287).
- Nếu các bản sao của bạn phân tán trên nhiều trung tâm dữ liệu (để gần người dùng về mặt địa lý hoặc tăng tính sẵn sàng), sẽ phát sinh thêm sự phức tạp. Bất kỳ yêu cầu nào cần được leader phục vụ đều phải được định tuyến (*route*) đến trung tâm dữ liệu đang chứa leader.

Một biến chứng khác phát sinh khi cùng một người dùng truy cập dịch vụ của bạn từ nhiều thiết bị khác nhau, ví dụ như trình duyệt web trên máy tính để bàn và ứng dụng di động. Trong trường hợp này, bạn có thể muốn cung cấp **tính nhất quán đọc sau khi ghi xuyên thiết bị (cross-device read-after-write consistency)**: nếu người dùng nhập một thông tin trên thiết bị này rồi xem lại trên thiết bị khác, họ vẫn phải thấy thông tin mình vừa nhập. Trong trường hợp này, có thêm một số vấn đề cần cân nhắc:

- Các cách tiếp cận đòi hỏi ghi nhớ dấu thời gian cập nhật cuối cùng của người dùng trở nên khó khăn hơn, vì mã chạy trên một thiết bị không biết những cập nhật nào đã diễn ra trên thiết bị kia. Siêu dữ liệu (metadata) này sẽ cần phải được lưu trữ tập trung.
- Nếu các bản sao của bạn phân tán trên các trung tâm dữ liệu khác nhau, không có gì đảm bảo rằng kết nối từ các thiết bị khác nhau sẽ được định tuyến tới cùng một trung tâm dữ liệu. (Ví dụ, nếu máy tính để bàn của người dùng sử dụng mạng cáp quang tại nhà còn thiết bị di động sử dụng mạng dữ liệu di động, tuyến đường mạng của hai thiết bị có thể hoàn toàn khác nhau.) Nếu cách tiếp cận của bạn yêu cầu đọc từ leader, trước hết bạn có thể cần định tuyến yêu cầu từ tất cả các thiết bị của một người dùng tới cùng một trung tâm dữ liệu.

### Đọc đơn điệu (Monotonic Reads)

Ví dụ thứ hai của chúng ta về sự bất thường có thể xảy ra khi đọc từ các follower bất đồng bộ là khả năng người dùng nhìn thấy mọi thứ *trôi ngược thời gian*. Điều này có thể xảy ra nếu một người dùng thực hiện nhiều thao tác đọc từ các bản sao khác nhau.

Chẳng hạn, Hình 5-4 cho thấy người dùng 2345 thực hiện cùng một truy vấn hai lần, lần đầu tới một follower có độ trễ thấp, sau đó tới một follower có độ trễ lớn hơn. (Kịch bản này rất dễ xảy ra nếu người dùng làm mới trang web và mỗi yêu cầu được định tuyến tới một máy chủ ngẫu nhiên.) Truy vấn đầu tiên trả về một bình luận vừa được người dùng 1234 thêm vào, nhưng truy vấn thứ hai lại không trả về gì cả vì follower bị trễ hơn chưa kịp nhận thao tác ghi đó. Về bản chất, truy vấn thứ hai đang quan sát hệ thống tại một thời điểm *sớm hơn* so với truy vấn đầu tiên. Chuyện này sẽ không quá tệ nếu truy vấn đầu tiên cũng không trả về gì, vì người dùng 2345 có lẽ sẽ không biết rằng người dùng 1234 vừa thêm một bình luận. Tuy nhiên, sẽ rất khó hiểu đối với người dùng 2345 nếu ban đầu họ thấy bình luận của người dùng 1234 xuất hiện, rồi sau đó lại thấy nó biến mất.

![Hình 5-4](images/fig_5_4.png)

> **Hình 5-4.** Người dùng ban đầu đọc từ một bản sao mới, sau đó đọc từ một bản sao cũ. Thời gian dường như trôi ngược lại.
> Diễn biến minh họa: Người dùng 1234 thực hiện `insert into comments (author, reply_to, message) values (1234, 55555, 'Sounds good!')` trên Leader. Follower 1 nhận thay đổi sớm, Follower 2 nhận muộn hơn. Người dùng 2345 chạy `select * from comments where reply_to = 55555` lần 1 trên Follower 1 thấy bình luận, rồi chạy lại truy vấn đó trên Follower 2 thì nhận kết quả rỗng (*no results!*).

Để ngăn chặn sự bất thường này, chúng ta cần **đọc đơn điệu (monotonic reads)**. Đọc đơn điệu [23] là sự đảm bảo rằng kiểu bất thường này không xảy ra. Đây là một đảm bảo yếu hơn *tính nhất quán mạnh (strong consistency)*, nhưng mạnh hơn *tính nhất quán cuối cùng*. Khi bạn đọc dữ liệu, bạn có thể nhìn thấy một giá trị cũ; đọc đơn điệu chỉ có nghĩa là nếu một người dùng thực hiện nhiều thao tác đọc nối tiếp nhau, họ sẽ không thấy thời gian trôi ngược — tức là họ sẽ không đọc phải dữ liệu cũ hơn sau khi trước đó đã đọc được dữ liệu mới hơn.

Một cách để đạt được đọc đơn điệu là đảm bảo rằng mỗi người dùng luôn thực hiện các thao tác đọc của họ từ *cùng một bản sao* (những người dùng khác nhau có thể đọc từ những bản sao khác nhau). Ví dụ, bản sao có thể được chọn dựa trên hàm băm (*hash*) của ID người dùng, thay vì chọn ngẫu nhiên. Tuy nhiên, nếu bản sao đó gặp sự cố, các truy vấn của người dùng sẽ cần được định tuyến lại sang một bản sao khác.

### Đọc tiền tố nhất quán (Consistent Prefix Reads)

Ví dụ thứ ba của chúng ta về các bất thường do độ trễ nhân bản liên quan đến việc vi phạm *quan hệ nhân quả (causality)*. Hãy tưởng tượng đoạn hội thoại ngắn sau đây giữa ông Poons và bà Cake:

> **Ông Poons:** Bà nhìn trước được tương lai bao xa thế, bà Cake?
> **Bà Cake:** Thường thì khoảng mười giây, ông Poons ạ.

Có một sự phụ thuộc nhân quả giữa hai câu nói đó: bà Cake đã nghe câu hỏi của ông Poons và trả lời nó. Bây giờ, hãy tưởng tượng một người thứ ba đang nghe lỏm cuộc trò chuyện này thông qua các follower. Những lời của bà Cake đi qua một follower có độ trễ thấp, nhưng những lời của ông Poons lại chịu độ trễ nhân bản lâu hơn (xem Hình 5-5). Người quan sát này sẽ nghe thấy như sau:

> **Bà Cake:** Thường thì khoảng mười giây, ông Poons ạ.
> **Ông Poons:** Bà nhìn trước được tương lai bao xa thế, bà Cake?

Đối với người quan sát, trông cứ như thể bà Cake đang trả lời câu hỏi trước cả khi ông Poons kịp đặt câu hỏi. Năng lực ngoại cảm như vậy thật ấn tượng, nhưng vô cùng rối rắm [25].

![Hình 5-5](images/fig_5_5.png)

> **Hình 5-5.** Nếu một số phân vùng được nhân bản chậm hơn các phân vùng khác, người quan sát có thể nhìn thấy câu trả lời trước khi nhìn thấy câu hỏi.

Để ngăn chặn kiểu bất thường này cần một loại đảm bảo khác: **đọc tiền tố nhất quán (consistent prefix reads)** [23]. Đảm bảo này phát biểu rằng nếu một chuỗi các thao tác ghi diễn ra theo một thứ tự nhất định, thì bất kỳ ai đọc các thao tác ghi đó đều sẽ thấy chúng xuất hiện theo đúng thứ tự đó.

Đây là một vấn đề đặc trưng trong các cơ sở dữ liệu được phân vùng (*sharded*), mà chúng ta sẽ thảo luận trong Chương 6. Nếu cơ sở dữ liệu luôn áp dụng các thao tác ghi theo cùng một thứ tự, các thao tác đọc luôn nhìn thấy một tiền tố nhất quán (*consistent prefix*), nên sự bất thường này không thể xảy ra. Tuy nhiên, trong nhiều cơ sở dữ liệu phân tán, các phân vùng khác nhau hoạt động độc lập, nên không có thứ tự toàn cục (*global ordering*) cho các thao tác ghi: khi người dùng đọc từ cơ sở dữ liệu, họ có thể thấy một số phần của cơ sở dữ liệu ở trạng thái cũ hơn và một số phần khác ở trạng thái mới hơn.

Một giải pháp là đảm bảo rằng bất kỳ thao tác ghi nào có liên hệ nhân quả với nhau đều được ghi vào cùng một phân vùng — nhưng trong một số ứng dụng, điều đó không thể thực hiện một cách hiệu quả. Ngoài ra cũng có những thuật toán theo dõi tường minh các phụ thuộc nhân quả, một chủ đề mà chúng ta sẽ quay lại trong mục "Mối quan hệ 'xảy ra trước' và tính đồng thời" (trang 186).

### Các giải pháp cho Độ trễ nhân bản (Solutions for Replication Lag)

Khi làm việc với một hệ thống nhất quán cuối cùng, rất đáng để suy nghĩ xem ứng dụng sẽ hành xử ra sao nếu độ trễ nhân bản tăng lên vài phút hoặc thậm chí vài giờ. Nếu câu trả lời là "không vấn đề gì", thì thật tuyệt. Tuy nhiên, nếu kết quả là trải nghiệm tồi tệ cho người dùng, việc thiết kế hệ thống để cung cấp một đảm bảo mạnh mẽ hơn, chẳng hạn như đọc sau khi ghi, là rất quan trọng. Giả vờ rằng việc nhân bản là đồng bộ trong khi thực tế nó là bất đồng bộ chính là công thức dẫn đến rắc rối về sau.

Như đã thảo luận ở trên, có những cách để ứng dụng tự cung cấp một đảm bảo mạnh hơn cơ sở dữ liệu bên dưới — ví dụ, bằng cách thực hiện một số loại thao tác đọc nhất định trên leader. Tuy nhiên, việc xử lý các vấn đề này trong mã ứng dụng rất phức tạp và dễ sai sót.

Sẽ tốt hơn nhiều nếu các lập trình viên ứng dụng không phải lo lắng về những vấn đề nhân bản tinh vi này và chỉ cần tin tưởng cơ sở dữ liệu "làm điều đúng đắn". Đây chính là lý do **giao dịch (transactions)** tồn tại: chúng là cách để cơ sở dữ liệu cung cấp các đảm bảo mạnh mẽ hơn nhằm giúp ứng dụng trở nên đơn giản hơn.

Giao dịch trên một nút đơn lẻ đã tồn tại từ rất lâu. Tuy nhiên, khi chuyển sang cơ sở dữ liệu phân tán (được nhân bản và phân vùng), nhiều hệ thống đã từ bỏ chúng, cho rằng giao dịch quá đắt đỏ về mặt hiệu năng và tính sẵn sàng, đồng thời khẳng định rằng tính nhất quán cuối cùng là điều tất yếu trong một hệ thống có khả năng mở rộng. Tuyên bố đó có phần đúng, nhưng quá đơn giản hóa vấn đề, và chúng ta sẽ phát triển một góc nhìn sâu sắc, đa chiều hơn xuyên suốt phần còn lại của cuốn sách. Chúng ta sẽ quay lại chủ đề giao dịch trong Chương 7 và Chương 9, và thảo luận một số cơ chế thay thế trong Phần III.

## Nhân bản Đa lãnh đạo (Multi-Leader Replication)

Từ đầu chương đến giờ, chúng ta mới chỉ xem xét các kiến trúc nhân bản sử dụng một leader duy nhất. Mặc dù đó là cách tiếp cận phổ biến, vẫn có những phương án thay thế thú vị.

Nhân bản dựa trên lãnh đạo có một nhược điểm lớn: chỉ có một leader duy nhất, và mọi thao tác ghi đều phải đi qua nó.[^5-4] Nếu bạn không thể kết nối tới leader vì bất kỳ lý do gì, chẳng hạn do gián đoạn mạng giữa bạn và leader, bạn không thể ghi vào cơ sở dữ liệu.

[^5-4]: Nếu cơ sở dữ liệu được phân vùng (xem Chương 6), mỗi phân vùng có một leader. Các phân vùng khác nhau có thể đặt leader của chúng trên các nút khác nhau, nhưng mỗi phân vùng vẫn phải có một nút leader duy nhất.

Một sự mở rộng tự nhiên của mô hình nhân bản dựa trên lãnh đạo là cho phép *nhiều hơn một nút* được phép tiếp nhận thao tác ghi. Quá trình nhân bản vẫn diễn ra theo cách cũ: mỗi nút xử lý một thao tác ghi phải chuyển tiếp thay đổi dữ liệu đó tới tất cả các nút khác. Chúng ta gọi đây là cấu hình **đa lãnh đạo (multi-leader)** (còn được gọi là *master-master* hoặc *active/active replication*). Trong thiết lập này, mỗi leader đồng thời đóng vai trò là một follower đối với các leader khác.

### Các trường hợp sử dụng Nhân bản Đa lãnh đạo (Use Cases for Multi-Leader Replication)

Hiếm khi có lý do chính đáng để sử dụng thiết lập đa lãnh đạo bên trong một trung tâm dữ liệu duy nhất, bởi lợi ích mang lại hiếm khi bù đắp được sự phức tạp tăng thêm. Tuy nhiên, có một số tình huống mà cấu hình này hoàn toàn hợp lý.

#### Vận hành đa trung tâm dữ liệu (Multi-datacenter operation)

Hãy tưởng tượng bạn có một cơ sở dữ liệu với các bản sao đặt ở nhiều trung tâm dữ liệu khác nhau (có thể để chịu được sự cố mất toàn bộ một trung tâm dữ liệu, hoặc để ở gần người dùng hơn). Với thiết lập nhân bản dựa trên lãnh đạo thông thường, leader phải nằm ở một trong các trung tâm dữ liệu, và mọi thao tác ghi đều phải đi qua trung tâm dữ liệu đó.

Trong cấu hình đa lãnh đạo, bạn có thể đặt một leader ở *mỗi* trung tâm dữ liệu. Hình 5-6 minh họa kiến trúc này có thể trông như thế nào. Bên trong mỗi trung tâm dữ liệu, nhân bản leader-follower thông thường được sử dụng; giữa các trung tâm dữ liệu, leader của mỗi trung tâm dữ liệu nhân bản các thay đổi của mình sang các leader ở những trung tâm dữ liệu khác.

![Hình 5-6](images/fig_5_6.png)

**Hình 5-6.** *Nhân bản đa lãnh đạo qua nhiều trung tâm dữ liệu.*

Một số cơ sở dữ liệu hỗ trợ cấu hình đa lãnh đạo theo mặc định, nhưng nó cũng thường được triển khai bằng các công cụ bên ngoài, chẳng hạn như Tungsten Replicator cho MySQL [26], BDR cho PostgreSQL [27], và GoldenGate cho Oracle [19].

Mặc dù nhân bản đa lãnh đạo có nhiều ưu điểm, nó cũng có một nhược điểm lớn: cùng một dữ liệu có thể bị sửa đổi đồng thời ở hai trung tâm dữ liệu khác nhau, và những xung đột ghi (*write conflicts*) đó phải được giải quyết (được chỉ ra là "giải quyết xung đột" — *conflict resolution* trong Hình 5-6). Chúng ta sẽ thảo luận vấn đề này ở mục "Xử lý xung đột ghi" (trang 171).

Vì nhân bản đa lãnh đạo là một tính năng có phần "gắn thêm" (*retrofitted*) trong nhiều cơ sở dữ liệu, thường có những cái bẫy cấu hình tinh vi và những tương tác bất ngờ với các tính năng khác của cơ sở dữ liệu. Ví dụ, khóa tự tăng (*autoincrementing keys*), trigger và các ràng buộc toàn vẹn (*integrity constraints*) có thể gây rắc rối. Vì lý do này, nhân bản đa lãnh đạo thường bị coi là vùng đất nguy hiểm nên tránh nếu có thể [28].

#### Client hoạt động ngoại tuyến (Clients with offline operation)

Một tình huống khác mà nhân bản đa lãnh đạo phù hợp là khi bạn có một ứng dụng cần tiếp tục hoạt động ngay cả khi bị ngắt kết nối khỏi internet.

Ví dụ, hãy xem xét ứng dụng lịch trên điện thoại di động, máy tính xách tay và các thiết bị khác của bạn. Bạn cần xem được các cuộc họp của mình (thực hiện yêu cầu đọc) và nhập các cuộc họp mới (thực hiện yêu cầu ghi) bất cứ lúc nào, bất kể thiết bị của bạn hiện có kết nối internet hay không. Nếu bạn thực hiện bất kỳ thay đổi nào khi đang ngoại tuyến (offline), chúng cần được đồng bộ hóa (*sync*) với máy chủ và các thiết bị khác của bạn vào lần tiếp theo thiết bị trực tuyến.

Trong trường hợp này, mỗi thiết bị có một cơ sở dữ liệu cục bộ đóng vai trò là một leader (nó chấp nhận các yêu cầu ghi), và có một quá trình nhân bản đa lãnh đạo bất đồng bộ (đồng bộ hóa) giữa các bản sao lịch của bạn trên tất cả các thiết bị. Độ trễ nhân bản có thể kéo dài hàng giờ hoặc thậm chí hàng ngày, tùy thuộc vào lúc nào bạn có kết nối internet.

Dưới góc độ kiến trúc, thiết lập này về cơ bản giống hệt nhân bản đa lãnh đạo giữa các trung tâm dữ liệu, nhưng được đẩy đến mức cực đoan: mỗi thiết bị là một "trung tâm dữ liệu", và kết nối mạng giữa chúng cực kỳ thiếu ổn định. Như lịch sử đầy rẫy các triển khai đồng bộ hóa lịch bị lỗi đã chứng minh, nhân bản đa lãnh đạo là một thứ rất khó làm cho đúng.

Có những công cụ hướng tới việc giúp loại cấu hình đa lãnh đạo này trở nên dễ dàng hơn. Chẳng hạn, CouchDB được thiết kế riêng cho chế độ vận hành này [29].

#### Soạn thảo cộng tác (Collaborative editing)

Các ứng dụng soạn thảo cộng tác theo thời gian thực cho phép nhiều người cùng chỉnh sửa một tài liệu đồng thời. Ví dụ, Etherpad [30] và Google Docs [31] cho phép nhiều người cùng lúc chỉnh sửa một văn bản hoặc bảng tính (thuật toán sẽ được bàn ngắn gọn ở mục "Giải quyết xung đột tự động", trang 174).

Chúng ta thường không nghĩ đến soạn thảo cộng tác như một bài toán nhân bản cơ sở dữ liệu, nhưng nó có rất nhiều điểm chung với trường hợp sử dụng chỉnh sửa ngoại tuyến vừa nêu. Khi một người dùng chỉnh sửa tài liệu, các thay đổi được áp dụng tức thì lên bản sao cục bộ của họ (trạng thái của tài liệu trong trình duyệt web hoặc ứng dụng client) và được nhân bản bất đồng bộ tới máy chủ cũng như bất kỳ người dùng nào khác đang cùng chỉnh sửa tài liệu đó.

Nếu bạn muốn đảm bảo sẽ không có xung đột chỉnh sửa nào xảy ra, ứng dụng phải giành được một ổ khóa (*lock*) trên tài liệu trước khi một người dùng có thể chỉnh sửa nó. Nếu một người dùng khác muốn chỉnh sửa cùng tài liệu đó, họ trước tiên phải chờ cho đến khi người dùng đầu tiên xác nhận hoàn tất thay đổi và nhả khóa. Mô hình cộng tác này tương đương với nhân bản đơn lãnh đạo với các giao dịch trên leader. Tuy nhiên, để cộng tác nhanh hơn, bạn có thể muốn làm cho đơn vị thay đổi thật nhỏ (ví dụ: một lần gõ phím) và tránh việc khóa. Cách tiếp cận này cho phép nhiều người dùng chỉnh sửa đồng thời, nhưng nó cũng mang theo toàn bộ các thách thức của nhân bản đa lãnh đạo, bao gồm việc đòi hỏi phải giải quyết xung đột [32].

### Xử lý xung đột ghi (Handling Write Conflicts)

Vấn đề lớn nhất với nhân bản đa lãnh đạo là **xung đột ghi (write conflicts)** có thể xảy ra, nghĩa là cần phải có cơ chế giải quyết xung đột.

Ví dụ, hãy xem xét một trang wiki đang được hai người dùng chỉnh sửa cùng lúc, như minh họa trong Hình 5-7. Người dùng 1 đổi tiêu đề trang từ A thành B, và người dùng 2 đổi tiêu đề từ A thành C tại cùng một thời điểm. Thay đổi của mỗi người dùng đều được áp dụng thành công trên leader cục bộ của họ. Tuy nhiên, khi các thay đổi được nhân bản bất đồng bộ, một xung đột được phát hiện [33]. Vấn đề này không xảy ra trong cơ sở dữ liệu đơn lãnh đạo.

![Hình 5-7](images/fig_5_7.png)

> **Hình 5-7.** Một xung đột ghi gây ra bởi hai leader cập nhật đồng thời cùng một bản ghi.
> Diễn biến minh họa: Ban đầu có trang với `id=123, title: A`. Người dùng 1 gửi `update pages set title = 'B' where id = 123` tới Leader 1. Cùng lúc, Người dùng 2 gửi `update pages set title = 'C' where id = 123` tới Leader 2. Khi Leader 1 và Leader 2 nhân bản chéo sang nhau, Leader 1 gặp xung đột (không thể đổi tiêu đề từ A thành C vì tiêu đề hiện tại đã là B), và Leader 2 cũng gặp xung đột (không thể đổi tiêu đề từ A thành B vì tiêu đề hiện tại đã là C).

#### Phát hiện xung đột đồng bộ so với bất đồng bộ

Trong cơ sở dữ liệu đơn lãnh đạo, người ghi thứ hai sẽ hoặc phải bị chặn và chờ thao tác ghi thứ nhất hoàn tất, hoặc giao dịch ghi thứ hai sẽ bị hủy bỏ (*abort*), buộc người dùng phải thử ghi lại. Mặt khác, trong thiết lập đa lãnh đạo, cả hai thao tác ghi đều thành công, và xung đột chỉ được phát hiện một cách bất đồng bộ tại một thời điểm sau đó. Lúc đó, có thể đã quá muộn để yêu cầu người dùng giải quyết xung đột.

Về nguyên tắc, bạn có thể làm cho việc phát hiện xung đột trở nên đồng bộ — tức là chờ thao tác ghi được nhân bản tới tất cả các bản sao trước khi báo cho người dùng rằng thao tác ghi đã thành công. Tuy nhiên, làm như vậy bạn sẽ đánh mất ưu điểm chính của nhân bản đa lãnh đạo: cho phép mỗi bản sao tiếp nhận thao tác ghi một cách độc lập. Nếu bạn muốn phát hiện xung đột đồng bộ, thà dùng nhân bản đơn lãnh đạo còn hơn.

#### Tránh xung đột (Conflict avoidance)

Chiến lược đơn giản nhất để đối phó với xung đột là *tránh* chúng: nếu ứng dụng có thể đảm bảo rằng mọi thao tác ghi cho một bản ghi cụ thể đều đi qua cùng một leader, thì xung đột không thể xảy ra. Vì nhiều triển khai nhân bản đa lãnh đạo xử lý xung đột khá kém, việc tránh xung đột là một cách tiếp cận thường xuyên được khuyến nghị [34].

Ví dụ, trong một ứng dụng nơi người dùng có thể chỉnh sửa dữ liệu của chính họ, bạn có thể đảm bảo các yêu cầu từ một người dùng cụ thể luôn được định tuyến tới cùng một trung tâm dữ liệu và sử dụng leader trong trung tâm dữ liệu đó để đọc và ghi. Những người dùng khác nhau có thể có các trung tâm dữ liệu "nhà" (*home datacenter*) khác nhau (có thể được chọn dựa trên khoảng cách địa lý tới người dùng), nhưng dưới góc nhìn của bất kỳ một người dùng nào, cấu hình về cơ bản là đơn lãnh đạo.

Tuy nhiên, đôi khi bạn có thể muốn thay đổi leader được chỉ định cho một bản ghi — chẳng hạn vì một trung tâm dữ liệu gặp sự cố và bạn cần định tuyến lại lưu lượng sang trung tâm dữ liệu khác, hoặc vì người dùng đã chuyển đến một địa điểm khác và nay ở gần một trung tâm dữ liệu khác hơn. Trong tình huống này, việc tránh xung đột bị phá vỡ, và bạn phải đối mặt với khả năng xảy ra các thao tác ghi đồng thời trên các leader khác nhau.

#### Hội tụ về một trạng thái nhất quán (Converging toward a consistent state)

Một cơ sở dữ liệu đơn lãnh đạo áp dụng các thao tác ghi theo một thứ tự tuần tự: nếu có nhiều cập nhật cho cùng một trường, thao tác ghi cuối cùng sẽ quyết định giá trị cuối cùng của trường đó.

Trong cấu hình đa lãnh đạo, không có thứ tự xác định nào cho các thao tác ghi, nên không rõ giá trị cuối cùng phải là gì. Trong Hình 5-7, tại leader 1 tiêu đề ban đầu được cập nhật thành B rồi thành C; tại leader 2 nó ban đầu được cập nhật thành C rồi thành B. Không thứ tự nào "đúng hơn" thứ tự nào. Nếu mỗi bản sao đơn giản áp dụng các thao tác ghi theo đúng thứ tự mà nó nhìn thấy, cơ sở dữ liệu sẽ rơi vào trạng thái bất nhất quán: giá trị cuối cùng sẽ là C ở leader 1 và B ở leader 2. Điều đó là không thể chấp nhận được — mọi cơ chế nhân bản đều phải đảm bảo rằng dữ liệu cuối cùng phải giống nhau trên tất cả các bản sao. Vì vậy, cơ sở dữ liệu phải giải quyết xung đột theo một cách **hội tụ (convergent)**, nghĩa là tất cả các bản sao phải đi đến cùng một giá trị cuối cùng khi mọi thay đổi đã được nhân bản xong.

Có nhiều cách để đạt được việc giải quyết xung đột hội tụ:

- Gán cho mỗi thao tác ghi một ID duy nhất (ví dụ: dấu thời gian, một số ngẫu nhiên lớn, một UUID, hoặc giá trị băm của khóa và giá trị), chọn thao tác ghi có ID cao nhất làm người thắng cuộc, và vứt bỏ các thao tác ghi khác. Nếu sử dụng dấu thời gian, kỹ thuật này được gọi là **ghi sau cùng thắng (last write wins — LWW)**. Mặc dù cách tiếp cận này phổ biến, nó cực kỳ dễ gây mất dữ liệu [35]. Chúng ta sẽ thảo luận chi tiết hơn về LWW ở cuối chương này (mục "Phát hiện các thao tác ghi đồng thời", trang 184).
- Gán cho mỗi bản sao một ID duy nhất, và cho phép các thao tác ghi bắt nguồn từ bản sao có số ID cao hơn luôn được ưu tiên hơn các thao tác ghi bắt nguồn từ bản sao có số ID thấp hơn. Cách tiếp cận này cũng đồng nghĩa với việc mất dữ liệu.
- Bằng cách nào đó hợp nhất (*merge*) các giá trị lại với nhau — ví dụ, sắp xếp chúng theo thứ tự bảng chữ cái rồi nối chuỗi lại (trong Hình 5-7, tiêu đề sau khi hợp nhất có thể là một thứ gì đó như `"B/C"`).
- Ghi nhận xung đột vào một cấu trúc dữ liệu tường minh nhằm bảo toàn toàn bộ thông tin, và viết mã ứng dụng để giải quyết xung đột vào một thời điểm sau đó (có thể bằng cách hỏi người dùng).

#### Logic giải quyết xung đột tùy chỉnh (Custom conflict resolution logic)

Vì cách giải quyết xung đột phù hợp nhất có thể phụ thuộc vào từng ứng dụng, hầu hết các công cụ nhân bản đa lãnh đạo đều cho phép bạn viết logic giải quyết xung đột bằng mã ứng dụng. Đoạn mã đó có thể được thực thi *khi ghi* hoặc *khi đọc*:

- **Khi ghi (On write):** Ngay khi hệ thống cơ sở dữ liệu phát hiện một xung đột trong nhật ký các thay đổi được nhân bản, nó sẽ gọi trình xử lý xung đột (*conflict handler*). Chẳng hạn, Bucardo cho phép bạn viết một đoạn mã Perl cho mục đích này. Trình xử lý này thường không thể hỏi ý kiến người dùng — nó chạy trong một tiến trình nền và phải thực thi nhanh chóng.
- **Khi đọc (On read):** Khi phát hiện xung đột, toàn bộ các thao tác ghi gây xung đột đều được lưu trữ lại. Lần tiếp theo dữ liệu được đọc, nhiều phiên bản này của dữ liệu sẽ được trả về cho ứng dụng. Ứng dụng có thể hỏi người dùng hoặc tự động giải quyết xung đột, rồi ghi kết quả trở lại cơ sở dữ liệu. Ví dụ, CouchDB hoạt động theo cách này.

Lưu ý rằng việc giải quyết xung đột thường áp dụng ở mức độ từng hàng hoặc từng tài liệu riêng lẻ, chứ không áp dụng cho cả một giao dịch [36]. Do đó, nếu bạn có một giao dịch thực hiện nhiều thao tác ghi khác nhau một cách nguyên tử (*atomically*, xem Chương 7), mỗi thao tác ghi vẫn được xem xét tách biệt cho mục đích giải quyết xung đột.

> **Giải quyết xung đột tự động (Automatic Conflict Resolution)**
>
> Các quy tắc giải quyết xung đột có thể nhanh chóng trở nên phức tạp, và mã tùy chỉnh rất dễ phát sinh lỗi. Amazon là một ví dụ thường được trích dẫn về những hiệu ứng bất ngờ do trình xử lý xung đột gây ra: trong một khoảng thời gian, logic giải quyết xung đột trên giỏ hàng sẽ giữ lại các món hàng được thêm vào giỏ, nhưng lại không giữ lại việc xóa món hàng khỏi giỏ. Do đó, khách hàng đôi khi thấy các món hàng xuất hiện trở lại trong giỏ hàng của họ dù trước đó đã bị xóa đi [37].
>
> Đã có nhiều nghiên cứu thú vị về việc tự động giải quyết xung đột gây ra bởi các sửa đổi dữ liệu đồng thời. Một vài hướng nghiên cứu đáng chú ý gồm:
>
> - **Kiểu dữ liệu nhân bản không xung đột (Conflict-free replicated datatypes — CRDTs)** [32, 38] là một họ các cấu trúc dữ liệu cho tập hợp (sets), ánh xạ (maps), danh sách có thứ tự (ordered lists), bộ đếm (counters), v.v. có thể được nhiều người dùng chỉnh sửa đồng thời, và tự động giải quyết xung đột theo những cách hợp lý. Một số CRDT đã được triển khai trong Riak 2.0 [39, 40].
> - **Cấu trúc dữ liệu bền vững có thể hợp nhất (Mergeable persistent data structures)** [41] theo dõi lịch sử một cách tường minh, tương tự hệ thống quản lý phiên bản Git, và sử dụng hàm hợp nhất ba chiều (*three-way merge*) (trong khi CRDT sử dụng hợp nhất hai chiều).
> - **Biến đổi vận hành (Operational transformation)** [42] là thuật toán giải quyết xung đột đứng sau các ứng dụng soạn thảo cộng tác như Etherpad [30] và Google Docs [31]. Nó được thiết kế đặc biệt cho việc chỉnh sửa đồng thời một danh sách có thứ tự các phần tử, chẳng hạn như danh sách các ký tự cấu thành một tài liệu văn bản.
>
> Việc triển khai các thuật toán này trong cơ sở dữ liệu vẫn còn khá non trẻ, nhưng nhiều khả năng chúng sẽ được tích hợp vào nhiều hệ thống dữ liệu nhân bản hơn trong tương lai. Giải quyết xung đột tự động có thể làm cho việc đồng bộ hóa dữ liệu đa lãnh đạo trở nên đơn giản hơn nhiều đối với các ứng dụng.

#### Thế nào là một xung đột?

Một số loại xung đột rất hiển nhiên. Trong ví dụ ở Hình 5-7, hai thao tác ghi đồng thời sửa đổi cùng một trường trong cùng một bản ghi, gán cho nó hai giá trị khác nhau. Không có gì phải nghi ngờ rằng đây là một xung đột.

Các loại xung đột khác có thể tinh vi và khó phát hiện hơn nhiều. Chẳng hạn, hãy xem xét một hệ thống đặt phòng họp: nó theo dõi phòng nào được đặt bởi nhóm người nào vào thời gian nào. Ứng dụng này cần đảm bảo rằng mỗi phòng chỉ được đặt bởi một nhóm người tại bất kỳ thời điểm nào (tức là không được có các lượt đặt phòng chồng chéo cho cùng một phòng). Trong trường hợp này, xung đột có thể nảy sinh nếu hai lượt đặt phòng khác nhau được tạo cho cùng một phòng vào cùng một khung giờ. Ngay cả khi ứng dụng kiểm tra tình trạng phòng trống trước khi cho phép người dùng đặt phòng, xung đột vẫn có thể xảy ra nếu hai lượt đặt phòng được thực hiện trên hai leader khác nhau.

Không có một câu trả lời có sẵn nhanh chóng nào cho vấn đề này, nhưng trong các chương tiếp theo chúng ta sẽ lần theo một lộ trình để thấu hiểu sâu sắc bài toán này. Chúng ta sẽ thấy thêm một số ví dụ về xung đột trong Chương 7, và trong Chương 12 chúng ta sẽ thảo luận các cách tiếp cận có khả năng mở rộng để phát hiện và giải quyết xung đột trong một hệ thống nhân bản.

### Các cấu trúc liên kết Nhân bản Đa lãnh đạo (Multi-Leader Replication Topologies)

Một **cấu trúc liên kết nhân bản (replication topology)** mô tả các đường dẫn giao tiếp mà dọc theo đó các thao tác ghi được lan truyền từ nút này sang nút khác. Nếu bạn có hai leader, như trong Hình 5-7, chỉ có một cấu trúc liên kết hợp lý duy nhất: leader 1 phải gửi toàn bộ thao tác ghi của nó cho leader 2, và ngược lại. Khi có nhiều hơn hai leader, nhiều cấu trúc liên kết khác nhau là khả thi. Một số ví dụ được minh họa trong Hình 5-8.

![Hình 5-8](images/fig_5_8.png)

> **Hình 5-8.** Ba cấu trúc liên kết mẫu có thể thiết lập cho nhân bản đa lãnh đạo: (a) Cấu trúc hình vòng (*Circular topology*), (b) Cấu trúc hình sao (*Star topology*), (c) Cấu trúc toàn phần (*All-to-all topology*).

Cấu trúc liên kết tổng quát nhất là **toàn phần (all-to-all)** (Hình 5-8 [c]), trong đó mọi leader đều gửi các thao tác ghi của mình tới mọi leader khác. Tuy nhiên, các cấu trúc liên kết hạn chế hơn cũng được sử dụng: ví dụ, MySQL theo mặc định chỉ hỗ trợ **cấu trúc hình vòng (circular topology)** [34], trong đó mỗi nút nhận thao tác ghi từ một nút và chuyển tiếp các thao tác ghi đó (cộng thêm mọi thao tác ghi của chính nó) tới một nút khác. Một cấu trúc liên kết phổ biến khác có **hình ngôi sao (star)**:[^5-5] một nút gốc được chỉ định sẽ chuyển tiếp các thao tác ghi tới tất cả các nút khác. Cấu trúc hình sao có thể được tổng quát hóa thành dạng cây (*tree*).

[^5-5]: Đừng nhầm lẫn với *lược đồ hình sao (star schema)* (xem "Hình sao và Bông tuyết: Lược đồ cho Phân tích", trang 93), vốn mô tả cấu trúc của một mô hình dữ liệu chứ không phải cấu trúc liên kết giao tiếp giữa các nút.

Trong cấu trúc hình vòng và hình sao, một thao tác ghi có thể cần đi qua nhiều nút trước khi đến được tất cả các bản sao. Vì thế, các nút cần chuyển tiếp những thay đổi dữ liệu mà chúng nhận được từ các nút khác. Để ngăn chặn các vòng lặp nhân bản vô tận, mỗi nút được cấp một định danh duy nhất, và trong nhật ký nhân bản, mỗi thao tác ghi được gắn thẻ (*tag*) bằng định danh của tất cả các nút mà nó đã đi qua [43]. Khi một nút nhận được một thay đổi dữ liệu có gắn thẻ định danh của chính mình, thay đổi dữ liệu đó sẽ bị bỏ qua, vì nút biết rằng mình đã xử lý nó rồi.

Vấn đề với cấu trúc hình vòng và hình sao là nếu chỉ một nút gặp sự cố, nó có thể làm gián đoạn luồng thông điệp nhân bản giữa các nút khác, khiến chúng không thể giao tiếp với nhau cho đến khi nút đó được sửa chữa. Cấu trúc liên kết có thể được cấu hình lại để đi vòng qua nút bị lỗi, nhưng ở hầu hết các hệ thống triển khai, việc cấu hình lại như vậy phải thực hiện thủ công. Khả năng chịu lỗi của một cấu trúc liên kết kết nối dày đặc hơn (như toàn phần) tốt hơn vì nó cho phép các thông điệp đi theo nhiều đường khác nhau, tránh được **điểm lỗi đơn lẻ (SPOF)**.

Mặt khác, cấu trúc toàn phần cũng có những vấn đề riêng. Cụ thể, một số liên kết mạng có thể nhanh hơn các liên kết khác (ví dụ do tắc nghẽn mạng), dẫn đến kết quả là một số thông điệp nhân bản có thể "vượt mặt" (*overtake*) những thông điệp khác, như minh họa trong Hình 5-9.

![Hình 5-9](images/fig_5_9.png)

> **Hình 5-9.** Với nhân bản đa lãnh đạo, các thao tác ghi có thể đến sai thứ tự ở một số bản sao.
> Diễn biến minh họa: Client A gửi `insert into data (key, value) values ('x', 1)` tới Leader 1 (`value = 1`). Leader 1 nhân bản lệnh `insert` tới Leader 2 và Leader 3. Sau khi nhận được `insert`, Client B gửi `update data set value = value + 1 where key = 'x'` tới Leader 3 (`value = 2`). Tuy nhiên, do đường truyền, lệnh `update` phụ thuộc từ Leader 3 lại đến Leader 2 *trước* lệnh `insert` từ Leader 1.

Trong Hình 5-9, client A chèn một hàng vào bảng trên leader 1, và client B cập nhật hàng đó trên leader 3. Tuy nhiên, leader 2 có thể nhận các thao tác ghi theo một thứ tự khác: trước tiên nó có thể nhận được thao tác cập nhật (mà dưới góc nhìn của nó, là cập nhật một hàng không hề tồn tại trong cơ sở dữ liệu) và mãi sau mới nhận được thao tác chèn tương ứng (lẽ ra phải đi trước thao tác cập nhật).

Đây là một vấn đề về quan hệ nhân quả, tương tự như vấn đề chúng ta đã thấy trong mục "Đọc tiền tố nhất quán" (trang 165): thao tác cập nhật phụ thuộc vào thao tác chèn trước đó, vì vậy chúng ta cần đảm bảo rằng mọi nút đều xử lý thao tác chèn trước, rồi mới đến thao tác cập nhật. Việc đơn thuần gắn một dấu thời gian vào mỗi thao tác ghi là không đủ, bởi vì không thể tin tưởng các đồng hồ đủ đồng bộ để sắp xếp chính xác các sự kiện này tại leader 2 (xem Chương 8).

Để sắp xếp đúng các sự kiện này, có thể sử dụng một kỹ thuật gọi là *vectơ phiên bản (version vectors)*, chúng ta sẽ thảo luận ở phần sau của chương này (xem mục "Phát hiện các thao tác ghi đồng thời", trang 184). Tuy nhiên, các kỹ thuật phát hiện xung đột được triển khai rất kém trong nhiều hệ thống nhân bản đa lãnh đạo. Ví dụ, tại thời điểm viết sách, PostgreSQL BDR không cung cấp thứ tự nhân quả cho các thao tác ghi [27], và Tungsten Replicator cho MySQL thậm chí còn không cố gắng phát hiện xung đột [34]. Nếu bạn đang sử dụng một hệ thống nhân bản đa lãnh đạo, bạn rất nên nhận thức được những vấn đề này, đọc kỹ tài liệu hướng dẫn và kiểm thử cơ sở dữ liệu kỹ lưỡng để đảm bảo nó thực sự cung cấp những đảm bảo mà bạn tin rằng nó có.

## Nhân bản Không lãnh đạo (Leaderless Replication)

Các cách tiếp cận nhân bản mà chúng ta đã thảo luận từ đầu chương — nhân bản đơn lãnh đạo và đa lãnh đạo — đều dựa trên ý tưởng rằng client gửi yêu cầu ghi tới một nút (leader), và hệ thống cơ sở dữ liệu đảm nhiệm việc sao chép thao tác ghi đó sang các bản sao khác. Một leader quyết định thứ tự xử lý các thao tác ghi, và các follower áp dụng các thao tác ghi của leader theo đúng thứ tự đó.

Một số hệ thống lưu trữ dữ liệu chọn một hướng tiếp cận khác, từ bỏ hoàn toàn khái niệm leader và cho phép *bất kỳ* bản sao nào cũng có thể trực tiếp tiếp nhận thao tác ghi từ client. Một số hệ thống dữ liệu nhân bản sớm nhất vốn đã không có lãnh đạo [1, 44], nhưng ý tưởng này phần lớn bị lãng quên trong kỷ nguyên thống trị của các cơ sở dữ liệu quan hệ. Nó một lần nữa trở thành một kiến trúc thời thượng cho cơ sở dữ liệu sau khi Amazon sử dụng nó cho hệ thống Dynamo nội bộ của mình [37].[^5-6] Riak, Cassandra và Voldemort là các kho dữ liệu mã nguồn mở với mô hình nhân bản không lãnh đạo lấy cảm hứng từ Dynamo, vì vậy loại cơ sở dữ liệu này còn được gọi là *kiểu Dynamo (Dynamo-style)*.

[^5-6]: Dynamo không được cung cấp cho người dùng bên ngoài Amazon. Một điều dễ gây nhầm lẫn là AWS cung cấp một sản phẩm cơ sở dữ liệu được quản lý tên là DynamoDB, vốn sử dụng một kiến trúc hoàn toàn khác: nó dựa trên nhân bản đơn lãnh đạo.

Trong một số triển khai không lãnh đạo, client gửi trực tiếp các thao tác ghi của mình tới nhiều bản sao, trong khi ở các triển khai khác, một *nút điều phối (coordinator node)* làm việc này thay mặt cho client. Tuy nhiên, khác với cơ sở dữ liệu có lãnh đạo, nút điều phối đó không áp đặt một thứ tự cụ thể nào cho các thao tác ghi. Như chúng ta sẽ thấy, sự khác biệt trong thiết kế này dẫn đến những hệ quả sâu sắc đối với cách sử dụng cơ sở dữ liệu.

### Ghi vào cơ sở dữ liệu khi có nút ngừng hoạt động (Writing to the Database When a Node Is Down)

Hãy tưởng tượng bạn có một cơ sở dữ liệu gồm ba bản sao, và một trong các bản sao hiện không khả dụng — có thể nó đang được khởi động lại để cài bản cập nhật hệ thống. Trong cấu hình dựa trên lãnh đạo, nếu bạn muốn tiếp tục xử lý các thao tác ghi, bạn có thể cần thực hiện failover (xem mục "Xử lý sự cố ngừng hoạt động của nút", trang 156).

Ngược lại, trong cấu hình không lãnh đạo, khái niệm failover không tồn tại. Hình 5-10 minh họa điều gì xảy ra: client (người dùng 1234) gửi thao tác ghi tới cả ba bản sao song song, và hai bản sao khả dụng chấp nhận thao tác ghi đó nhưng bản sao không khả dụng thì bỏ lỡ. Giả sử rằng chỉ cần hai trong số ba bản sao xác nhận thao tác ghi là đủ: sau khi người dùng 1234 nhận được hai phản hồi `ok`, chúng ta coi thao tác ghi đã thành công. Client đơn giản bỏ qua thực tế rằng một trong các bản sao đã bỏ lỡ thao tác ghi đó.

![Hình 5-10](images/fig_5_10.png)

> **Hình 5-10.** Ghi theo quorum, đọc theo quorum và sửa chữa khi đọc (*read repair*) sau sự cố một nút ngừng hoạt động.
> Diễn biến minh họa: Người dùng 1234 gửi `set key = users.1234.picture_url, value = 'me-new.jpg'` song song tới Replica 1, Replica 2 và Replica 3. Replica 1 và Replica 2 ghi thành công (`value = 'me-new.jpg', version = 7`) và trả về `ok`; Replica 3 đang ngoại tuyến (*node offline*) nên giữ giá trị cũ (`value = 'me-old.jpg', version = 6`). Sau đó Replica 3 trực tuyến trở lại. Người dùng 2345 đọc `get key = users.1234.picture_url` từ cả 3 bản sao, nhận `version = 7` từ Replica 1 & 2 và `version = 6` từ Replica 3, sau đó ghi ngược lại giá trị mới `set value = 'me-new.jpg', version = 7` để sửa chữa cho Replica 3.

Bây giờ hãy tưởng tượng nút không khả dụng kia trực tuyến trở lại, và các client bắt đầu đọc từ nó. Bất kỳ thao tác ghi nào diễn ra trong lúc nút ngừng hoạt động đều bị thiếu trên nút đó. Do đó, nếu bạn đọc từ nút đó, bạn có thể nhận được các giá trị *cũ/lỗi thời (stale)* làm phản hồi.

Để giải quyết vấn đề đó, khi một client đọc từ cơ sở dữ liệu, nó không chỉ gửi yêu cầu tới một bản sao: *các yêu cầu đọc cũng được gửi tới nhiều nút song song*. Client có thể nhận được các phản hồi khác nhau từ các nút khác nhau; tức là, giá trị mới nhất từ một nút và giá trị lỗi thời từ một nút khác. Số phiên bản (*version numbers*) được dùng để xác định giá trị nào mới hơn (xem mục "Phát hiện các thao tác ghi đồng thời", trang 184).

#### Sửa chữa khi đọc và chống entropy (Read repair and anti-entropy)

Cơ chế nhân bản phải đảm bảo rằng cuối cùng toàn bộ dữ liệu đều được sao chép sang mọi bản sao. Sau khi một nút không khả dụng trực tuyến trở lại, làm thế nào để nó bắt kịp các thao tác ghi mà nó đã bỏ lỡ?

Hai cơ chế thường được sử dụng trong các kho dữ liệu kiểu Dynamo:

- **Sửa chữa khi đọc (Read repair):** Khi một client thực hiện thao tác đọc từ nhiều nút song song, nó có thể phát hiện ra bất kỳ phản hồi lỗi thời nào. Ví dụ, trong Hình 5-10, người dùng 2345 nhận được giá trị phiên bản 6 từ bản sao 3 và giá trị phiên bản 7 từ bản sao 1 và 2. Client thấy rằng bản sao 3 có giá trị lỗi thời và ghi ngược giá trị mới hơn trở lại bản sao đó. Cách tiếp cận này hoạt động tốt cho các giá trị được đọc thường xuyên.
- **Tiến trình chống entropy (Anti-entropy process):** Ngoài ra, một số kho dữ liệu có một tiến trình chạy nền liên tục tìm kiếm sự khác biệt dữ liệu giữa các bản sao và sao chép bất kỳ dữ liệu nào bị thiếu từ bản sao này sang bản sao khác. Khác với nhật ký nhân bản trong nhân bản dựa trên lãnh đạo, tiến trình chống entropy này không sao chép các thao tác ghi theo một thứ tự cụ thể nào, và có thể có độ trễ đáng kể trước khi dữ liệu được sao chép.

Không phải hệ thống nào cũng triển khai cả hai cơ chế này; ví dụ, Voldemort hiện tại không có tiến trình chống entropy. Lưu ý rằng nếu không có tiến trình chống entropy, các giá trị hiếm khi được đọc có thể bị thiếu trên một số bản sao và do đó bị giảm tính bền vững, vì cơ chế sửa chữa khi đọc chỉ được thực hiện khi giá trị được ứng dụng đọc tới.

### Quorum cho việc đọc và ghi (Quorums for Reading and Writing)

Trong ví dụ ở Hình 5-10, chúng ta đã coi thao tác ghi là thành công mặc dù nó chỉ được xử lý trên hai trong số ba bản sao. Điều gì sẽ xảy ra nếu chỉ một trong số ba bản sao chấp nhận thao tác ghi? Chúng ta có thể đẩy giới hạn này đi xa đến đâu?

Nếu chúng ta biết rằng mọi thao tác ghi thành công đều được đảm bảo có mặt trên ít nhất hai trong số ba bản sao, điều đó có nghĩa là tối đa chỉ có một bản sao bị lỗi thời. Do đó, nếu chúng ta đọc từ ít nhất hai bản sao, chúng ta có thể chắc chắn rằng ít nhất một trong hai bản sao đó đang có dữ liệu mới nhất. Nếu bản sao thứ ba bị sập hoặc phản hồi chậm, các thao tác đọc vẫn có thể tiếp tục trả về giá trị mới nhất.

Tổng quát hơn, nếu có $n$ bản sao, mỗi thao tác ghi phải được xác nhận bởi $w$ nút mới được coi là thành công, và chúng ta phải truy vấn ít nhất $r$ nút cho mỗi thao tác đọc. (Trong ví dụ của chúng ta, $n = 3, w = 2, r = 2$.) Miễn là $w + r > n$, chúng ta kỳ vọng sẽ nhận được một giá trị mới nhất khi đọc, bởi vì ít nhất một trong số $r$ nút mà chúng ta đang đọc phải đang lưu giữ dữ liệu mới nhất. Các thao tác đọc và ghi tuân theo những giá trị $r$ và $w$ này được gọi là **đọc và ghi theo quorum (quorum reads and writes)** [44].[^5-7] Bạn có thể hình dung $r$ và $w$ như số phiếu tối thiểu cần thiết để thao tác đọc hoặc ghi được xem là hợp lệ.

[^5-7]: Đôi khi loại quorum này được gọi là *quorum nghiêm ngặt (strict quorum)*, để đối lập với *quorum lỏng lẻo (sloppy quorums)* (được thảo luận trong mục "Quorum lỏng lẻo và Chuyển giao có gợi ý", trang 183).

Trong các cơ sở dữ liệu kiểu Dynamo, các tham số $n$, $w$ và $r$ thường có thể cấu hình được. Một lựa chọn phổ biến là chọn $n$ là một số lẻ (thường là 3 hoặc 5) và đặt $w = r = (n + 1) / 2$ (làm tròn lên). Tuy nhiên, bạn có thể thay đổi các con số này tùy theo nhu cầu. Ví dụ, một khối lượng công việc có ít thao tác ghi và nhiều thao tác đọc có thể hưởng lợi từ việc đặt $w = n$ và $r = 1$. Điều này giúp thao tác đọc nhanh hơn, nhưng có nhược điểm là chỉ cần một nút gặp sự cố cũng khiến mọi thao tác ghi vào cơ sở dữ liệu đều thất bại.

Có thể có nhiều hơn $n$ nút trong cụm, nhưng bất kỳ giá trị nào cũng chỉ được lưu trữ trên $n$ nút. Điều này cho phép tập dữ liệu được phân vùng, hỗ trợ các tập dữ liệu lớn hơn dung lượng chứa trên một nút. Chúng ta sẽ quay lại với phân vùng trong Chương 6.

Điều kiện quorum, $w + r > n$, cho phép hệ thống chịu được các nút không khả dụng như sau:

![Hình 5-11](images/fig_5_11.png)

> **Hình 5-11.** Nếu $w + r > n$, ít nhất một trong số $r$ bản sao mà bạn đọc từ đó phải đã nhìn thấy thao tác ghi thành công gần nhất.

Nếu có ít hơn số nút $w$ hoặc $r$ yêu cầu khả dụng, các thao tác ghi hoặc đọc sẽ trả về lỗi. Một nút có thể không khả dụng vì nhiều lý do: do nút bị sập (treo máy, mất nguồn), do lỗi khi thực thi thao tác (không thể ghi vì đầy đĩa), do gián đoạn mạng giữa client và nút, hoặc vì bất kỳ lý do nào khác. Chúng ta chỉ quan tâm xem nút có trả về phản hồi thành công hay không và không cần phân biệt giữa các loại lỗi khác nhau.

### Giới hạn của Tính nhất quán Quorum (Limitations of Quorum Consistency)

Nếu bạn có $n$ bản sao, và chọn $w$ cùng $r$ sao cho $w + r > n$, nhìn chung bạn có thể kỳ vọng mọi thao tác đọc đều trả về giá trị được ghi gần nhất cho một khóa. Đó là bởi vì tập hợp các nút mà bạn đã ghi vào và tập hợp các nút mà bạn đọc từ đó chắc chắn phải giao nhau. Nghĩa là, trong số các nút bạn đọc, phải có ít nhất một nút chứa giá trị mới nhất (như minh họa trong Hình 5-11).

Thông thường, $r$ và $w$ được chọn là đa số (hơn $n/2$) số nút, vì điều đó đảm bảo $w + r > n$ trong khi vẫn chịu được tối đa $n/2$ nút bị lỗi. Nhưng quorum không nhất thiết phải là đa số — điều quan trọng duy nhất là tập các nút được dùng bởi thao tác đọc và thao tác ghi phải giao nhau tại ít nhất một nút. Các cách phân bổ quorum khác đều khả thi, mang lại sự linh hoạt nhất định trong việc thiết kế các thuật toán phân tán [45].

Bạn cũng có thể đặt $w$ và $r$ thành các số nhỏ hơn, sao cho $w + r \le n$ (tức là điều kiện quorum không được thỏa mãn). Tuy nhiên, ngay cả khi $w + r > n$, vẫn có thể xảy ra những trường hợp biên (*edge case*) mà giá trị lỗi thời bị trả về. Những trường hợp này phụ thuộc vào cách triển khai, nhưng các kịch bản khả dĩ bao gồm:

- Nếu sử dụng *quorum lỏng lẻo (sloppy quorum)* (xem mục "Quorum lỏng lẻo và Chuyển giao có gợi ý", trang 183), $w$ thao tác ghi có thể nằm trên những nút khác với $r$ thao tác đọc, nên không còn sự giao nhau đảm bảo giữa $r$ nút và $w$ nút nữa [46].
- Nếu hai thao tác ghi xảy ra đồng thời, không rõ thao tác nào diễn ra trước. Trong trường hợp này, giải pháp an toàn duy nhất là hợp nhất các thao tác ghi đồng thời (xem mục "Xử lý xung đột ghi", trang 171). Nếu chọn người thắng dựa trên dấu thời gian (*ghi sau cùng thắng*), các thao tác ghi có thể bị mất do lệch đồng hồ (*clock skew*) [35]. Chúng ta sẽ quay lại chủ đề này ở mục "Phát hiện các thao tác ghi đồng thời" (trang 184).
- Nếu một thao tác ghi diễn ra đồng thời với một thao tác đọc, thao tác ghi có thể mới chỉ được phản ánh trên một số bản sao. Trong trường hợp này, không thể xác định được thao tác đọc sẽ trả về giá trị cũ hay giá trị mới.
- Nếu một thao tác ghi thành công trên một số bản sao nhưng thất bại trên những bản sao khác (ví dụ do đĩa trên một số nút bị đầy), và tính chung chỉ thành công trên ít hơn $w$ bản sao, nó không được hoàn tác (*rolled back*) trên các bản sao đã ghi thành công. Điều này có nghĩa là nếu một thao tác ghi bị báo cáo là thất bại, các thao tác đọc sau đó có thể có hoặc không trả về giá trị từ thao tác ghi đó [47].
- Nếu một nút đang mang giá trị mới bị lỗi, và dữ liệu của nó được khôi phục từ một bản sao đang mang giá trị cũ, số lượng bản sao lưu giữ giá trị mới có thể tụt xuống dưới $w$, phá vỡ điều kiện quorum.
- Ngay cả khi mọi thứ đều hoạt động bình thường, vẫn có những trường hợp biên mà bạn gặp xui xẻo về mặt thời điểm (*timing*), như chúng ta sẽ thấy ở mục "Tính tuyến tính hóa và quorum" (trang 334).

Vì vậy, mặc dù quorum có vẻ như đảm bảo rằng thao tác đọc sẽ trả về giá trị được ghi mới nhất, trên thực tế mọi chuyện không đơn giản như vậy. Các cơ sở dữ liệu kiểu Dynamo thường được tối ưu cho những trường hợp sử dụng có thể chấp nhận *tính nhất quán cuối cùng*. Các tham số $w$ và $r$ cho phép bạn điều chỉnh xác suất đọc phải giá trị lỗi thời, nhưng khôn ngoan nhất là đừng coi chúng như những đảm bảo tuyệt đối.

Đặc biệt, bạn thường sẽ *không* có được các đảm bảo đã thảo luận trong mục "Các vấn đề với độ trễ nhân bản" (trang 161) (đọc dữ liệu của chính mình, đọc đơn điệu, hoặc đọc tiền tố nhất quán), do đó các bất thường đã đề cập trước đó vẫn có thể xảy ra trong ứng dụng. Những đảm bảo mạnh mẽ hơn thường đòi hỏi phải có giao dịch hoặc đồng thuận. Chúng ta sẽ quay lại các chủ đề này trong Chương 7 và Chương 9.

#### Giám sát độ cũ dữ liệu (Monitoring staleness)

Dưới góc độ vận hành, việc giám sát xem cơ sở dữ liệu của bạn có đang trả về kết quả cập nhật hay không là rất quan trọng. Ngay cả khi ứng dụng của bạn có thể chấp nhận các thao tác đọc lỗi thời, bạn vẫn cần nắm được sức khỏe của quá trình nhân bản. Nếu nó bị tụt lại đáng kể, hệ thống cần cảnh báo cho bạn để điều tra nguyên nhân (ví dụ: sự cố mạng hoặc một nút bị quá tải).

Đối với nhân bản dựa trên lãnh đạo, cơ sở dữ liệu thường cung cấp các chỉ số (metrics) về độ trễ nhân bản để bạn đưa vào hệ thống giám sát. Điều này khả thi vì các thao tác ghi được áp dụng lên leader và các follower theo cùng một thứ tự, và mỗi nút đều có một vị trí trong nhật ký nhân bản (số lượng thao tác ghi mà nó đã áp dụng cục bộ). Bằng cách lấy vị trí hiện tại của leader trừ đi vị trí hiện tại của follower, bạn có thể đo lường được mức độ trễ nhân bản.

Tuy nhiên, trong các hệ thống nhân bản không lãnh đạo, không có thứ tự cố định nào mà các thao tác ghi được áp dụng, khiến việc giám sát trở nên khó khăn hơn. Hơn nữa, nếu cơ sở dữ liệu chỉ dùng cơ chế sửa chữa khi đọc (mà không có chống entropy), không có giới hạn nào cho việc một giá trị có thể cũ đến mức nào — nếu một giá trị hiếm khi được đọc, giá trị trả về từ một bản sao cũ có thể đã cổ lỗ sĩ từ lâu.

Đã có một số nghiên cứu về việc đo lường độ cũ của bản sao (*replica staleness*) trong các cơ sở dữ liệu nhân bản không lãnh đạo và dự đoán tỷ lệ phần trăm kỳ vọng của các lượt đọc lỗi thời tùy thuộc vào các tham số $n$, $w$ và $r$ [48]. Đáng tiếc đây vẫn chưa phải là thông lệ phổ biến, nhưng sẽ rất tốt nếu đưa các phép đo độ cũ vào bộ chỉ số chuẩn cho cơ sở dữ liệu. Tính nhất quán cuối cùng là một đảm bảo cố tình mơ hồ, nhưng để vận hành tốt thì việc định lượng được chữ "cuối cùng" là rất quan trọng.

### Quorum lỏng lẻo và Chuyển giao có gợi ý (Sloppy Quorums and Hinted Handoff)

Các cơ sở dữ liệu có quorum được cấu hình phù hợp có thể chịu được sự cố của từng nút riêng lẻ mà không cần đến failover. Chúng cũng có thể chịu được việc từng nút riêng lẻ chạy chậm, bởi vì các yêu cầu không cần phải chờ tất cả $n$ nút phản hồi — chúng có thể trả về ngay khi $w$ hoặc $r$ nút đã phản hồi. Những đặc điểm này khiến các cơ sở dữ liệu nhân bản không lãnh đạo trở nên hấp dẫn đối với các trường hợp sử dụng đòi hỏi tính sẵn sàng cao, độ trễ thấp và có thể chấp nhận thỉnh thoảng đọc phải dữ liệu lỗi thời.

Tuy nhiên, các quorum (như vừa mô tả) vẫn chưa đạt mức chịu lỗi cao nhất có thể. Một sự cố gián đoạn mạng có thể dễ dàng cắt đứt một client khỏi một số lượng lớn các nút cơ sở dữ liệu. Mặc dù các nút đó vẫn còn sống và các client khác vẫn có thể kết nối tới chúng, nhưng đối với một client bị cô lập khỏi các nút cơ sở dữ liệu, chúng chẳng khác nào đã chết. Trong tình huống này, rất có thể số nút còn kết nối được ít hơn $w$ hoặc $r$, nên client không thể đạt được quorum nữa.

Trong một cụm lớn (có số nút nhiều hơn đáng kể so với $n$), nhiều khả năng client vẫn có thể kết nối tới *một số* nút cơ sở dữ liệu trong thời gian gián đoạn mạng, chỉ là không phải những nút mà nó cần để tập hợp đủ quorum cho một giá trị cụ thể. Trong trường hợp đó, các nhà thiết kế cơ sở dữ liệu đối mặt với một sự đánh đổi:

- Liệu có nên trả về lỗi cho tất cả các yêu cầu không thể đạt đủ quorum $w$ hoặc $r$ nút?
- Hay chúng ta nên cứ chấp nhận các thao tác ghi, và ghi tạm chúng vào một số nút kết nối được nhưng *không* nằm trong số $n$ nút nơi giá trị đó thường cư trú?

Cách thứ hai được gọi là **quorum lỏng lẻo (sloppy quorum)** [37]: các thao tác ghi và đọc vẫn yêu cầu $w$ và $r$ phản hồi thành công, nhưng những phản hồi đó có thể đến từ các nút *không* nằm trong số $n$ nút "chính chủ" (*home nodes*) được chỉ định cho một giá trị. Lấy một ví dụ tương tự: nếu bạn lỡ khóa trái cửa ngoài nhà mình, bạn có thể gõ cửa nhà hàng xóm và hỏi nhờ xem mình có thể ngủ nhờ trên ghế sofa của họ tạm thời hay không.

Khi sự cố mạng được khắc phục, bất kỳ thao tác ghi nào mà một nút đã tạm thời chấp nhận thay mặt cho nút khác đều được gửi trả về các nút "chính chủ" thích hợp. Quá trình này gọi là **chuyển giao có gợi ý (hinted handoff)**. (Một khi bạn tìm lại được chìa khóa nhà mình, người hàng xóm sẽ lịch sự mời bạn rời khỏi ghế sofa của họ để về nhà.)

Quorum lỏng lẻo đặc biệt hữu ích để tăng tính sẵn sàng cho thao tác ghi: miễn là có *bất kỳ* $w$ nút nào khả dụng, cơ sở dữ liệu vẫn có thể chấp nhận thao tác ghi. Tuy nhiên, điều này có nghĩa là ngay cả khi $w + r > n$, bạn cũng không thể chắc chắn sẽ đọc được giá trị mới nhất cho một khóa, bởi vì giá trị mới nhất có thể đã được ghi tạm lên một số nút nằm ngoài tập $n$ [47]. Do đó, một quorum lỏng lẻo thực chất không phải là quorum theo nghĩa truyền thống. Nó chỉ là một sự đảm bảo về tính bền vững, cụ thể là dữ liệu đang được lưu trữ trên $w$ nút ở đâu đó. Không có gì đảm bảo rằng một thao tác đọc trên $r$ nút sẽ nhìn thấy nó cho đến khi quá trình chuyển giao có gợi ý hoàn tất.

Quorum lỏng lẻo là tùy chọn trong mọi triển khai Dynamo phổ biến. Trong Riak nó được bật mặc định, còn trong Cassandra và Voldemort nó bị tắt mặc định [46, 49, 50].

#### Vận hành đa trung tâm dữ liệu (Multi-datacenter operation)

Trước đó chúng ta đã thảo luận về nhân bản xuyên trung tâm dữ liệu như một trường hợp sử dụng cho nhân bản đa lãnh đạo (xem mục "Nhân bản Đa lãnh đạo", trang 168). Nhân bản không lãnh đạo cũng phù hợp cho vận hành đa trung tâm dữ liệu, vì nó được thiết kế để chịu đựng các thao tác ghi đồng thời xung đột, gián đoạn mạng và các đợt tăng vọt độ trễ.

Cassandra và Voldemort triển khai hỗ trợ đa trung tâm dữ liệu ngay bên trong mô hình không lãnh đạo thông thường: số lượng bản sao $n$ bao gồm các nút ở tất cả các trung tâm dữ liệu, và trong phần cấu hình bạn có thể chỉ định muốn đặt bao nhiêu trong số $n$ bản sao đó ở mỗi trung tâm dữ liệu. Mỗi thao tác ghi từ client được gửi tới tất cả các bản sao bất kể trung tâm dữ liệu nào, nhưng client thường chỉ chờ xác nhận từ một quorum các nút bên trong trung tâm dữ liệu cục bộ của mình để không bị ảnh hưởng bởi độ trễ và gián đoạn trên đường truyền liên trung tâm dữ liệu. Các thao tác ghi có độ trễ cao hơn tới các trung tâm dữ liệu khác thường được cấu hình chạy bất đồng bộ, dù cấu hình cho phép khá nhiều sự linh hoạt [50, 51].

Riak giữ mọi giao tiếp giữa client và các nút cơ sở dữ liệu cục bộ bên trong một trung tâm dữ liệu, vì vậy $n$ mô tả số lượng bản sao trong một trung tâm dữ liệu. Việc nhân bản liên trung tâm dữ liệu giữa các cụm cơ sở dữ liệu diễn ra bất đồng bộ ở chế độ nền, theo phong cách tương tự như nhân bản đa lãnh đạo [52].

### Phát hiện các thao tác ghi đồng thời (Detecting Concurrent Writes)

Các cơ sở dữ liệu kiểu Dynamo cho phép nhiều client ghi đồng thời vào cùng một khóa, đồng nghĩa với việc xung đột sẽ xảy ra ngay cả khi sử dụng quorum nghiêm ngặt. Tình huống này tương tự nhân bản đa lãnh đạo (xem mục "Xử lý xung đột ghi", trang 171), mặc dù trong các cơ sở dữ liệu kiểu Dynamo xung đột cũng có thể phát sinh trong quá trình sửa chữa khi đọc hoặc chuyển giao có gợi ý.

Vấn đề là các sự kiện có thể đến theo thứ tự khác nhau tại các nút khác nhau, do độ trễ mạng biến thiên và lỗi cục bộ. Chẳng hạn, Hình 5-12 cho thấy hai client A và B đồng thời ghi vào khóa `X` trong một kho lưu trữ ba nút:

- Nút 1 nhận thao tác ghi từ A, nhưng không bao giờ nhận được thao tác ghi từ B do một sự cố gián đoạn tạm thời.
- Nút 2 nhận thao tác ghi từ A trước, rồi mới nhận thao tác ghi từ B.
- Nút 3 nhận thao tác ghi từ B trước, rồi mới nhận thao tác ghi từ A.

![Hình 5-12](images/fig_5_12.png)

> **Hình 5-12.** Các thao tác ghi đồng thời trong một kho dữ liệu kiểu Dynamo: không có một thứ tự xác định rõ ràng nào.
> Diễn biến minh họa: Client A gửi `set X = A` (tới Nút 1, 2, 3); Client B gửi `set X = B` (Nút 1 không phản hồi, Nút 3 nhận trước A, Nút 2 nhận sau A). Khi thực hiện `get X` sau đó, Nút 1 và Nút 3 có giá trị cuối là `A`, trong khi Nút 2 có giá trị cuối là `B`.

Nếu mỗi nút đơn giản ghi đè giá trị cho một khóa bất cứ khi nào nhận được yêu cầu ghi từ client, các nút sẽ trở nên bất nhất quán vĩnh viễn, như minh họa ở yêu cầu `get` cuối cùng trong Hình 5-12: nút 2 cho rằng giá trị cuối cùng của `X` là `B`, trong khi các nút khác lại cho rằng giá trị là `A`.

Để đạt được tính nhất quán cuối cùng, các bản sao phải *hội tụ* về cùng một giá trị. Chúng làm điều đó như thế nào? Người ta có thể hy vọng các cơ sở dữ liệu nhân bản sẽ tự động xử lý việc này, nhưng đáng tiếc là hầu hết các triển khai làm khá tệ: nếu muốn tránh mất dữ liệu, bạn — người lập trình ứng dụng — cần hiểu rất rõ về cơ chế xử lý xung đột bên trong cơ sở dữ liệu của mình.

Chúng ta đã lướt qua một số kỹ thuật giải quyết xung đột ở mục "Xử lý xung đột ghi" (trang 171). Trước khi khép lại chương này, hãy cùng khám phá vấn đề này chi tiết hơn một chút.

#### Ghi sau cùng thắng — loại bỏ các thao tác ghi đồng thời (Last write wins — discarding concurrent writes)

Một cách tiếp cận để đạt được sự hội tụ cuối cùng là tuyên bố rằng mỗi bản sao chỉ cần lưu giữ giá trị "mới nhất" (*recent*) và cho phép các giá trị "cũ hơn" bị ghi đè và vứt bỏ. Khi đó, miễn là chúng ta có cách xác định rành mạch thao tác ghi nào là "mới hơn", và mọi thao tác ghi cuối cùng đều được sao chép sang mọi bản sao, các bản sao cuối cùng sẽ hội tụ về cùng một giá trị.

Như dấu ngoặc kép quanh chữ "mới nhất" đã ngụ ý, ý tưởng này thực chất khá dễ gây hiểu lầm. Trong ví dụ ở Hình 5-12, không client nào biết về client kia khi gửi yêu cầu ghi tới các nút cơ sở dữ liệu, nên không rõ thao tác nào xảy ra trước. Thực tế, nói thao tác nào xảy ra "trước" đều vô nghĩa: chúng ta gọi các thao tác ghi đó là **đồng thời (concurrent)**, nên thứ tự của chúng là không xác định.

Mặc dù các thao tác ghi không có thứ tự tự nhiên, chúng ta có thể áp đặt một thứ tự tùy ý lên chúng. Chẳng hạn, chúng ta có thể gắn một dấu thời gian vào mỗi thao tác ghi, chọn dấu thời gian lớn nhất làm "mới nhất", và vứt bỏ mọi thao tác ghi có dấu thời gian sớm hơn. Thuật toán giải quyết xung đột này, được gọi là **ghi sau cùng thắng (last write wins — LWW)**, là phương pháp giải quyết xung đột duy nhất được hỗ trợ trong Cassandra [53], và là một tính năng tùy chọn trong Riak [35].

LWW đạt được mục tiêu hội tụ cuối cùng, nhưng phải trả giá bằng tính bền vững: nếu có nhiều thao tác ghi đồng thời vào cùng một khóa, ngay cả khi tất cả chúng đều được báo là thành công cho client (vì đã ghi được lên $w$ bản sao), chỉ *một* trong các thao tác ghi đó sống sót còn những thao tác khác sẽ bị âm thầm vứt bỏ. Hơn thế nữa, LWW thậm chí có thể làm rơi cả những thao tác ghi *không* đồng thời, như chúng ta sẽ thảo luận trong mục "Dấu thời gian để sắp xếp sự kiện" (trang 291).

Có một số tình huống, chẳng hạn như lưu đệm (**Caching**), nơi việc mất thao tác ghi có lẽ là chấp nhận được. Nếu việc mất dữ liệu là không thể chấp nhận, LWW là một lựa chọn tồi để giải quyết xung đột. Cách an toàn duy nhất khi sử dụng một cơ sở dữ liệu có LWW là đảm bảo rằng một khóa chỉ được ghi *một lần* và sau đó được coi là bất biến (*immutable*), nhờ đó tránh được mọi cập nhật đồng thời vào cùng một khóa. Ví dụ, một cách dùng Cassandra được khuyến nghị là sử dụng UUID làm khóa, qua đó cấp cho mỗi thao tác ghi một khóa duy nhất [53].

#### Mối quan hệ "xảy ra trước" và tính đồng thời (The "happens-before" relationship and concurrency)

Làm thế nào để chúng ta quyết định liệu hai thao tác có đồng thời hay không? Để xây dựng trực giác, hãy xem một vài ví dụ:

- Trong Hình 5-9, hai thao tác ghi *không* đồng thời: thao tác chèn của A *xảy ra trước* (*happens before*) thao tác tăng giá trị của B, bởi vì giá trị mà B tăng lên chính là giá trị được chèn bởi A. Nói cách khác, thao tác của B xây dựng dựa trên thao tác của A, nên thao tác của B chắc chắn phải xảy ra sau. Ta cũng nói rằng B *phụ thuộc nhân quả (causally dependent)* vào A.
- Ngược lại, hai thao tác ghi trong Hình 5-12 là *đồng thời*: khi mỗi client bắt đầu thao tác, nó không hề biết rằng một client khác cũng đang thực hiện thao tác trên cùng khóa đó. Do đó, không có sự phụ thuộc nhân quả nào giữa hai thao tác.

Một thao tác A *xảy ra trước* một thao tác B khác nếu B biết về A, hoặc phụ thuộc vào A, hoặc xây dựng dựa trên A theo một cách nào đó. Việc một thao tác có xảy ra trước thao tác khác hay không là chìa khóa để định nghĩa ý nghĩa của *tính đồng thời (concurrency)*. Thực tế, chúng ta có thể phát biểu đơn giản rằng hai thao tác là *đồng thời* nếu không thao tác nào xảy ra trước thao tác kia (tức là không bên nào biết về bên kia) [54].

Vì vậy, bất cứ khi nào bạn có hai thao tác A và B, có ba khả năng xảy ra: hoặc A xảy ra trước B, hoặc B xảy ra trước A, hoặc A và B là đồng thời. Thứ chúng ta cần là một thuật toán cho biết liệu hai thao tác có đồng thời hay không. Nếu một thao tác xảy ra trước thao tác kia, thao tác sau nên ghi đè thao tác trước, nhưng nếu hai thao tác đồng thời, chúng ta có một xung đột cần được giải quyết.

> **Tính đồng thời, Thời gian và Thuyết tương đối**
>
> Có vẻ như hai thao tác nên được gọi là đồng thời nếu chúng diễn ra "tại cùng một thời điểm" — nhưng thực chất, việc chúng có thực sự chồng chéo nhau về mặt thời gian vật lý hay không không hề quan trọng. Do các vấn đề về đồng hồ trong hệ thống phân tán, thực tế rất khó để biết hai sự kiện có xảy ra vào chính xác cùng một thời điểm hay không — một vấn đề chúng ta sẽ thảo luận chi tiết hơn trong Chương 8.
>
> Để định nghĩa tính đồng thời, thời gian chính xác không quan trọng: chúng ta đơn giản gọi hai thao tác là đồng thời nếu cả hai đều không hay biết về nhau, bất kể thời gian vật lý mà chúng đã diễn ra. Người ta đôi khi liên hệ nguyên lý này với thuyết tương đối hẹp trong vật lý [54], vốn đưa ra ý tưởng rằng thông tin không thể truyền đi nhanh hơn tốc độ ánh sáng. Hệ quả là hai sự kiện xảy ra cách nhau một khoảng cách không thể nào tác động lẫn nhau nếu khoảng thời gian giữa hai sự kiện ngắn hơn thời gian để ánh sáng đi hết khoảng cách đó.
>
> Trong các hệ thống máy tính, hai thao tác có thể đồng thời ngay cả khi tốc độ ánh sáng về nguyên tắc cho phép thao tác này tác động tới thao tác kia. Ví dụ, nếu mạng bị chậm hoặc bị gián đoạn vào lúc đó, hai thao tác có thể xảy ra cách nhau một khoảng thời gian mà vẫn là đồng thời, bởi vì sự cố mạng đã ngăn cản thao tác này biết được về thao tác kia.

#### Nắm bắt mối quan hệ xảy ra trước (Capturing the happens-before relationship)

Hãy xem xét một thuật toán xác định xem hai thao tác có đồng thời hay không, hoặc một thao tác có xảy ra trước thao tác kia hay không. Để giữ mọi thứ đơn giản, hãy bắt đầu với một cơ sở dữ liệu chỉ có *một bản sao*. Một khi đã tìm ra cách làm trên một bản sao duy nhất, chúng ta có thể tổng quát hóa cách tiếp cận này sang một cơ sở dữ liệu không lãnh đạo có nhiều bản sao.

Hình 5-13 cho thấy hai client đang đồng thời thêm các món hàng vào cùng một giỏ hàng. (Nếu ví dụ đó khiến bạn thấy quá tầm thường, hãy tưởng tượng thay vào đó là hai kiểm soát viên không lưu đang đồng thời thêm máy bay vào khu vực mà họ theo dõi.) Ban đầu, giỏ hàng trống. Tính chung lại, hai client thực hiện năm thao tác ghi vào cơ sở dữ liệu:

1. Client 1 thêm `milk` (sữa) vào giỏ. Đây là thao tác ghi đầu tiên cho khóa đó, nên máy chủ lưu thành công và gán cho nó phiên bản 1 (`version 1`). Máy chủ cũng phản hồi lại giá trị đó cho client, kèm theo số phiên bản.
2. Client 2 thêm `eggs` (trứng) vào giỏ, không biết rằng client 1 đã đồng thời thêm `milk` (client 2 nghĩ rằng `eggs` của nó là món duy nhất trong giỏ). Máy chủ gán phiên bản 2 cho thao tác ghi này, và lưu `eggs` cùng `milk` thành hai giá trị tách biệt. Sau đó nó trả về cả hai giá trị cho client, kèm theo số phiên bản là 2.
3. Client 1, hoàn toàn không hay biết về thao tác ghi của client 2, muốn thêm `flour` (bột mì) vào giỏ, nên nó nghĩ nội dung giỏ hàng hiện tại phải là `[milk, flour]`. Nó gửi giá trị này lên máy chủ, kèm theo số phiên bản 1 mà máy chủ đã đưa cho client 1 trước đó. Từ số phiên bản, máy chủ biết được rằng thao tác ghi `[milk, flour]` thay thế giá trị trước đó là `[milk]` nhưng lại đồng thời với `[eggs]`. Do đó, máy chủ gán phiên bản 3 cho `[milk, flour]`, ghi đè giá trị phiên bản 1 `[milk]`, nhưng giữ lại giá trị phiên bản 2 `[eggs]` và trả về cả hai giá trị còn lại cho client.
4. Trong lúc đó, client 2 muốn thêm `ham` (giăm bông) vào giỏ, không hay biết rằng client 1 vừa thêm `flour`. Client 2 đã nhận được hai giá trị `[milk]` và `[eggs]` từ máy chủ trong phản hồi trước, nên giờ đây client hợp nhất hai giá trị đó và thêm `ham` để tạo thành giá trị mới `[eggs, milk, ham]`. Nó gửi giá trị đó lên máy chủ, kèm theo số phiên bản trước đó là 2. Máy chủ phát hiện phiên bản 2 ghi đè lên `[eggs]` nhưng đồng thời với `[milk, flour]`, nên hai giá trị còn lại là `[milk, flour]` với phiên bản 3, và `[eggs, milk, ham]` với phiên bản 4.
5. Cuối cùng, client 1 muốn thêm `bacon` (thịt xông khói). Trước đó nó đã nhận `[milk, flour]` và `[eggs]` từ máy chủ ở phiên bản 3, nên nó hợp nhất chúng, thêm `bacon`, và gửi giá trị cuối cùng `[milk, flour, eggs, bacon]` lên máy chủ, kèm theo số phiên bản 3. Thao tác này ghi đè lên `[milk, flour]` (lưu ý rằng `[eggs]` đã bị ghi đè ở bước trước rồi) nhưng đồng thời với `[eggs, milk, ham]`, nên máy chủ giữ lại hai giá trị đồng thời này.

![Hình 5-13](images/fig_5_13.png)

> **Hình 5-13.** Nắm bắt các phụ thuộc nhân quả giữa hai client đồng thời chỉnh sửa một giỏ hàng. (Mỗi yêu cầu `set key: cart` đều kèm theo `value` và `version` trước đó; máy chủ trả về `ok`, số `version` mới từ 1 đến 5 và tập các giá trị đồng thời hiện có.)

Luồng dữ liệu giữa các thao tác trong Hình 5-13 được minh họa bằng đồ thị trong Hình 5-14. Các mũi tên chỉ ra thao tác nào xảy ra trước thao tác nào, theo nghĩa là thao tác sau biết về hoặc phụ thuộc vào thao tác trước. Trong ví dụ này, các client không bao giờ cập nhật hoàn toàn dữ liệu trên máy chủ, vì luôn có một thao tác khác diễn ra đồng thời. Nhưng các phiên bản cũ của giá trị cuối cùng đều bị ghi đè, và không có thao tác ghi nào bị mất.

![Hình 5-14](images/fig_5_14.png)

> **Hình 5-14.** Đồ thị các phụ thuộc nhân quả trong Hình 5-13: từ `empty` phân nhánh thành `[milk]` (`+ milk`) và `[eggs]` (`+ eggs`); `[milk]` nối tiếp sang `[milk, flour]` (`+ flour`) rồi hợp nhất với `[eggs]` để thành `[milk, flour, eggs, bacon]` (`+ bacon`); còn `[eggs]` hợp nhất với `[milk]` để thành `[eggs, milk, ham]` (`+ ham`).

Lưu ý rằng máy chủ có thể xác định liệu hai thao tác có đồng thời hay không chỉ bằng cách nhìn vào số phiên bản — nó không cần phải diễn giải bản thân giá trị (nên giá trị có thể là bất kỳ cấu trúc dữ liệu nào). Thuật toán hoạt động như sau:

- Máy chủ duy trì một số phiên bản cho mỗi khóa, tăng số phiên bản mỗi khi khóa đó được ghi, và lưu giữ số phiên bản mới cùng với giá trị được ghi.
- Khi một client đọc một khóa, máy chủ trả về tất cả các giá trị chưa bị ghi đè, cũng như số phiên bản mới nhất. Client *phải* đọc một khóa trước khi ghi.
- Khi một client ghi một khóa, nó *phải* đính kèm số phiên bản từ lần đọc trước đó, và phải hợp nhất tất cả các giá trị mà nó nhận được ở lần đọc trước đó. (Phản hồi từ một yêu cầu ghi có thể giống như một lần đọc, trả về toàn bộ các giá trị hiện tại, điều này cho phép chúng ta xâu chuỗi nhiều thao tác ghi như trong ví dụ giỏ hàng.)
- Khi máy chủ nhận được một thao tác ghi với một số phiên bản cụ thể, nó có thể ghi đè lên tất cả các giá trị có số phiên bản đó trở xuống (vì nó biết chúng đã được hợp nhất vào giá trị mới), nhưng nó phải giữ lại tất cả các giá trị có số phiên bản cao hơn (vì những giá trị đó đồng thời với thao tác ghi đang tới).

Khi một thao tác ghi đính kèm số phiên bản từ lần đọc trước, điều đó cho chúng ta biết thao tác ghi này dựa trên trạng thái trước đó nào. Nếu bạn thực hiện một thao tác ghi mà không đính kèm số phiên bản, nó đồng thời với mọi thao tác ghi khác, nên nó sẽ không ghi đè bất cứ thứ gì — nó sẽ chỉ được trả về như một trong các giá trị ở những lần đọc sau.

#### Hợp nhất các giá trị được ghi đồng thời (Merging concurrently written values)

Thuật toán này đảm bảo không có dữ liệu nào bị âm thầm đánh rơi, nhưng đáng tiếc là nó đòi hỏi các client phải làm thêm việc: nếu nhiều thao tác xảy ra đồng thời, client phải dọn dẹp sau đó bằng cách hợp nhất các giá trị được ghi đồng thời. Riak gọi các giá trị đồng thời này là **anh chị em (siblings)**.

Hợp nhất các giá trị sibling về bản chất là cùng một bài toán với giải quyết xung đột trong nhân bản đa lãnh đạo, vốn đã được chúng ta thảo luận trước đó (xem mục "Xử lý xung đột ghi", trang 171). Một cách đơn giản là chỉ chọn một trong các giá trị dựa trên số phiên bản hoặc dấu thời gian (ghi sau cùng thắng), nhưng điều đó đồng nghĩa với mất dữ liệu. Vì vậy, bạn có thể cần làm điều gì đó thông minh hơn trong mã ứng dụng.

Với ví dụ giỏ hàng, một cách hợp nhất các sibling hợp lý là lấy phép hợp (*union*). Trong Hình 5-14, hai sibling cuối cùng là `[milk, flour, eggs, bacon]` và `[eggs, milk, ham]`; lưu ý rằng `milk` và `eggs` xuất hiện ở cả hai, dù mỗi thứ chỉ được ghi một lần. Giá trị sau khi hợp nhất có thể là `[milk, flour, eggs, bacon, ham]`, không bị trùng lặp.

Tuy nhiên, nếu bạn muốn cho phép mọi người cũng có thể *xóa* món hàng khỏi giỏ, chứ không chỉ thêm vào, thì việc lấy phép hợp của các sibling có thể không cho ra kết quả đúng: nếu bạn hợp nhất hai giỏ hàng sibling mà một món hàng đã bị xóa ở chỉ một trong hai giỏ, thì món hàng bị xóa đó sẽ xuất hiện trở lại trong phép hợp của hai sibling [37].

Để ngăn chặn vấn đề này, một món hàng không thể đơn giản bị xóa hẳn khỏi cơ sở dữ liệu khi người dùng bỏ nó ra; thay vào đó, hệ thống phải để lại một dấu hiệu đánh dấu với số phiên bản thích hợp để chỉ ra rằng món hàng đã bị xóa khi hợp nhất các sibling. Dấu hiệu xóa như vậy được gọi là **bia mộ (tombstone)**. (Trước đây chúng ta đã thấy tombstone trong ngữ cảnh nén gọn nhật ký ở mục "Chỉ mục Băm", trang 72.)

Vì việc hợp nhất các sibling trong mã ứng dụng rất phức tạp và dễ gây lỗi, đã có những nỗ lực thiết kế các cấu trúc dữ liệu có thể tự động thực hiện việc hợp nhất này, như đã bàn trong mục "Giải quyết xung đột tự động" (trang 174). Chẳng hạn, hỗ trợ kiểu dữ liệu của Riak sử dụng họ cấu trúc dữ liệu CRDT [38, 39, 55] có thể tự động hợp nhất các sibling theo những cách hợp lý, bao gồm cả việc bảo toàn các thao tác xóa.

#### Vectơ phiên bản (Version vectors)

Ví dụ trong Hình 5-13 chỉ sử dụng một bản sao duy nhất. Thuật toán thay đổi như thế nào khi có nhiều bản sao, nhưng không có leader?

Hình 5-13 dùng một số phiên bản đơn lẻ để nắm bắt các phụ thuộc giữa các thao tác, nhưng điều đó là không đủ khi có nhiều bản sao cùng tiếp nhận thao tác ghi đồng thời. Thay vào đó, chúng ta cần sử dụng một số phiên bản *cho mỗi bản sao* cũng như cho mỗi khóa. Mỗi bản sao tự tăng số phiên bản của riêng nó khi xử lý một thao tác ghi, đồng thời theo dõi các số phiên bản mà nó đã nhìn thấy từ từng bản sao khác. Thông tin này cho biết giá trị nào cần ghi đè và giá trị nào cần giữ lại làm sibling.

Tập hợp các số phiên bản từ tất cả các bản sao được gọi là một **vectơ phiên bản (version vector)** [56]. Có một vài biến thể của ý tưởng này đang được sử dụng, nhưng thú vị nhất có lẽ là *vectơ phiên bản chấm (dotted version vector)* [57], được dùng trong Riak 2.0 [58, 59]. Chúng ta sẽ không đi sâu vào chi tiết, nhưng cách nó hoạt động khá giống với những gì ta thấy trong ví dụ giỏ hàng.

Giống như các số phiên bản trong Hình 5-13, vectơ phiên bản được gửi từ các bản sao cơ sở dữ liệu tới client khi giá trị được đọc, và cần được gửi trả lại cơ sở dữ liệu khi một giá trị được ghi sau đó. (Riak mã hóa vectơ phiên bản thành một chuỗi mà nó gọi là *ngữ cảnh nhân quả — causal context*.) Vectơ phiên bản cho phép cơ sở dữ liệu phân biệt giữa các thao tác ghi đè và các thao tác ghi đồng thời. Cũng giống như trong ví dụ một bản sao, ứng dụng có thể cần hợp nhất các sibling. Cấu trúc vectơ phiên bản đảm bảo rằng việc đọc từ một bản sao rồi sau đó ghi ngược trở lại một bản sao khác là an toàn. Làm vậy có thể tạo ra các sibling, nhưng không có dữ liệu nào bị mất miễn là các sibling được hợp nhất đúng cách.

> **Vectơ phiên bản và Đồng hồ vectơ (Version vectors and vector clocks)**
>
> Một vectơ phiên bản đôi khi còn được gọi là *đồng hồ vectơ (vector clock)*, mặc dù chúng không hoàn toàn giống nhau. Sự khác biệt khá tinh tế — vui lòng xem các tài liệu tham khảo để biết chi tiết [57, 60, 61]. Nói ngắn gọn, khi so sánh trạng thái của các bản sao, vectơ phiên bản là cấu trúc dữ liệu đúng đắn để sử dụng.

## Tổng kết (Summary)

Trong chương này, chúng ta đã xem xét vấn đề nhân bản dữ liệu. Nhân bản dữ liệu có thể phục vụ nhiều mục đích:

- **Tính sẵn sàng cao (High availability):** Giữ cho hệ thống tiếp tục chạy, ngay cả khi một máy (hoặc nhiều máy, hoặc toàn bộ một trung tâm dữ liệu) ngừng hoạt động.
- **Vận hành ngoại tuyến / mất kết nối (Disconnected operation):** Cho phép ứng dụng tiếp tục làm việc khi có sự cố gián đoạn mạng.
- **Độ trễ (Latency):** Đặt dữ liệu gần người dùng về mặt địa lý, để người dùng tương tác với nó nhanh hơn.
- **Khả năng mở rộng (Scalability):** Có khả năng xử lý khối lượng lượt đọc lớn hơn mức một máy đơn lẻ có thể gánh, bằng cách thực hiện các thao tác đọc trên các bản sao.

Dù mang một mục tiêu đơn giản — giữ một bản sao của cùng một dữ liệu trên nhiều máy — nhân bản hóa ra lại là một bài toán hóc búa đáng kinh ngạc. Nó đòi hỏi phải suy nghĩ cẩn trọng về tính đồng thời và về tất cả những thứ có thể gặp trục trặc, cũng như xử lý hệ quả của những lỗi đó. Tối thiểu, chúng ta cần đối phó với các nút không khả dụng và sự cố gián đoạn mạng (và đó là còn chưa kể đến những loại lỗi âm thầm nguy hiểm hơn, như hỏng dữ liệu thầm lặng do lỗi phần mềm).

Chúng ta đã thảo luận ba cách tiếp cận chính để nhân bản dữ liệu:

- **Nhân bản đơn lãnh đạo (Single-leader replication):** Client gửi mọi thao tác ghi tới một nút duy nhất (leader), nút này gửi một luồng sự kiện thay đổi dữ liệu tới các bản sao khác (followers). Thao tác đọc có thể thực hiện trên bất kỳ bản sao nào, nhưng đọc từ follower có thể bị cũ dữ liệu.
- **Nhân bản đa lãnh đạo (Multi-leader replication):** Client gửi mỗi thao tác ghi tới một trong nhiều nút leader, bất kỳ nút nào trong số đó đều có thể chấp nhận ghi. Các leader gửi luồng sự kiện thay đổi dữ liệu cho nhau và cho mọi nút follower.
- **Nhân bản không lãnh đạo (Leaderless replication):** Client gửi mỗi thao tác ghi tới nhiều nút, và đọc từ nhiều nút song song để phát hiện và sửa chữa các nút có dữ liệu cũ.

Mỗi cách tiếp cận đều có ưu điểm và nhược điểm riêng. Nhân bản đơn lãnh đạo phổ biến vì khá dễ hiểu và không phải lo lắng về việc giải quyết xung đột. Nhân bản đa lãnh đạo và không lãnh đạo có thể bền bỉ hơn trước sự hiện diện của các nút lỗi, gián đoạn mạng và các đợt tăng vọt độ trễ — nhưng cái giá phải trả là khó suy luận hơn và chỉ cung cấp các đảm bảo nhất quán rất yếu.

Quá trình nhân bản có thể là đồng bộ hoặc bất đồng bộ, điều này ảnh hưởng sâu sắc đến hành vi của hệ thống khi có lỗi xảy ra. Mặc dù nhân bản bất đồng bộ có thể rất nhanh khi hệ thống chạy trơn tru, điều quan trọng là phải tính trước chuyện gì xảy ra khi độ trễ nhân bản tăng lên và các máy chủ gặp sự cố. Nếu một leader bị hỏng và bạn thăng cấp một follower được cập nhật bất đồng bộ lên làm leader mới, dữ liệu vừa xác nhận hoàn tất gần đây có thể bị mất.

Chúng ta đã điểm qua một số hiệu ứng kỳ lạ có thể gây ra bởi độ trễ nhân bản, và thảo luận một vài mô hình nhất quán hữu ích để quyết định cách một ứng dụng nên hành xử khi có độ trễ nhân bản:

- **Tính nhất quán đọc sau khi ghi (Read-after-write consistency):** Người dùng phải luôn nhìn thấy dữ liệu mà chính họ đã gửi lên.
- **Đọc đơn điệu (Monotonic reads):** Sau khi người dùng đã nhìn thấy dữ liệu tại một thời điểm, về sau họ không nên nhìn thấy dữ liệu từ một thời điểm sớm hơn nữa.
- **Đọc tiền tố nhất quán (Consistent prefix reads):** Người dùng phải nhìn thấy dữ liệu ở một trạng thái hợp lý về mặt nhân quả: ví dụ, thấy một câu hỏi và câu trả lời của nó theo đúng thứ tự.

Cuối cùng, chúng ta đã thảo luận về các vấn đề đồng thời vốn có trong các cách tiếp cận nhân bản đa lãnh đạo và không lãnh đạo: vì chúng cho phép nhiều thao tác ghi diễn ra đồng thời, xung đột có thể xảy ra. Chúng ta đã xem xét một thuật toán mà cơ sở dữ liệu có thể dùng để xác định xem một thao tác có xảy ra trước thao tác khác hay không, hoặc liệu chúng có xảy ra đồng thời không. Chúng ta cũng đã chạm tới các phương pháp giải quyết xung đột bằng cách hợp nhất các cập nhật đồng thời lại với nhau.

Trong chương tiếp theo, chúng ta sẽ tiếp tục xem xét dữ liệu được phân tán trên nhiều máy, thông qua cơ chế song hành với nhân bản: chia nhỏ một tập dữ liệu lớn thành các phân vùng.

## Tài liệu tham khảo (Chương 5)

- [1] Bruce G. Lindsay, Patricia Griffiths Selinger, C. Galtieri, et al.: “Notes on Distributed Databases,” IBM Research, Research Report RJ2571(33471), July 1979.
- [2] “Oracle Active Data Guard Real-Time Data Protection and Availability,” Oracle White Paper, June 2013.
- [3] “AlwaysOn Availability Groups,” in *SQL Server Books Online*, Microsoft, 2012.
- [4] Lin Qiao, Kapil Surlaker, Shirshanka Das, et al.: “On Brewing Fresh Espresso: LinkedIn’s Distributed Data Serving Platform,” at *ACM International Conference on Management of Data (SIGMOD)*, June 2013.
- [5] Jun Rao: “Intra-Cluster Replication for Apache Kafka,” at *ApacheCon North America*, February 2013.
- [6] “Highly Available Queues,” in *RabbitMQ Server Documentation*, Pivotal Software, Inc., 2014.
- [7] Yoshinori Matsunobu: “Semi-Synchronous Replication at Facebook,” yoshinorimatsunobu.blogspot.co.uk, April 1, 2014.
- [8] Robbert van Renesse and Fred B. Schneider: “Chain Replication for Supporting High Throughput and Availability,” at *6th USENIX Symposium on Operating System Design and Implementation (OSDI)*, December 2004.
- [9] Jeff Terrace and Michael J. Freedman: “Object Storage on CRAQ: High-Throughput Chain Replication for Read-Mostly Workloads,” at *USENIX Annual Technical Conference (ATC)*, June 2009.
- [10] Brad Calder, Ju Wang, Aaron Ogus, et al.: “Windows Azure Storage: A Highly Available Cloud Storage Service with Strong Consistency,” at *23rd ACM Symposium on Operating Systems Principles (SOSP)*, October 2011.
- [11] Andrew Wang: “Windows Azure Storage,” umbrant.com, February 4, 2016.
- [12] “Percona Xtrabackup - Documentation,” Percona LLC, 2014.
- [13] Jesse Newland: “GitHub Availability This Week,” github.com, September 14, 2012.
- [14] Mark Imbriaco: “Downtime Last Saturday,” github.com, December 26, 2012.
- [15] John Hugg: “‘All in’ with Determinism for Performance and Testing in Distributed Systems,” at *Strange Loop*, September 2015.
- [16] Amit Kapila: “WAL Internals of PostgreSQL,” at *PostgreSQL Conference (PGCon)*, May 2012.
- [17] *MySQL Internals Manual*. Oracle, 2014.
- [18] Yogeshwer Sharma, Philippe Ajoux, Petchean Ang, et al.: “Wormhole: Reliable Pub-Sub to Support Geo-Replicated Internet Services,” at *12th USENIX Symposium on Networked Systems Design and Implementation (NSDI)*, May 2015.
- [19] “Oracle GoldenGate 12c: Real-Time Access to Real-Time Information,” Oracle White Paper, October 2013.
- [20] Shirshanka Das, Chavdar Botev, Kapil Surlaker, et al.: “All Aboard the Databus!,” at *ACM Symposium on Cloud Computing (SoCC)*, October 2012.
- [21] Greg Sabino Mullane: “Version 5 of Bucardo Database Replication System,” blog.endpoint.com, June 23, 2014.
- [22] Werner Vogels: “Eventually Consistent,” *ACM Queue*, volume 6, number 6, pages 14-19, October 2008. doi:10.1145/1466443.1466448
- [23] Douglas B. Terry: “Replicated Data Consistency Explained Through Baseball,” Microsoft Research, Technical Report MSR-TR-2011-137, October 2011.
- [24] Douglas B. Terry, Alan J. Demers, Karin Petersen, et al.: “Session Guarantees for Weakly Consistent Replicated Data,” at *3rd International Conference on Parallel and Distributed Information Systems (PDIS)*, September 1994. doi:10.1109/PDIS.1994.331722
- [25] Terry Pratchett: *Reaper Man: A Discworld Novel*. Victor Gollancz, 1991. ISBN: 978-0-575-04979-6
- [26] “Tungsten Replicator,” Continuent, Inc., 2014.
- [27] “BDR 0.10.0 Documentation,” The PostgreSQL Global Development Group, bdr-project.org, 2015.
- [28] Robert Hodges: “If You *Must* Deploy Multi-Master Replication, Read This First,” scale-out-blog.blogspot.co.uk, March 30, 2012.
- [29] J. Chris Anderson, Jan Lehnardt, and Noah Slater: *CouchDB: The Definitive Guide*. O’Reilly Media, 2010. ISBN: 978-0-596-15589-6
- [30] AppJet, Inc.: “Etherpad and EasySync Technical Manual,” github.com, March 26, 2011.
- [31] John Day-Richter: “What’s Different About the New Google Docs: Making Collaboration Fast,” googledrive.blogspot.com, 23 September 2010.
- [32] Martin Kleppmann and Alastair R. Beresford: “A Conflict-Free Replicated JSON Datatype,” arXiv:1608.03960, August 13, 2016.
- [33] Frazer Clement: “Eventual Consistency - Detecting Conflicts,” messagepassing.blogspot.co.uk, October 20, 2011.
- [34] Robert Hodges: “State of the Art for MySQL Multi-Master Replication,” at *Percona Live: MySQL Conference & Expo*, April 2013.
- [35] John Daily: “Clocks Are Bad, or, Welcome to the Wonderful World of Distributed Systems,” basho.com, November 12, 2013.
- [36] Riley Berton: “Is Bi-Directional Replication (BDR) in Postgres Transactional?,” sdf.org, January 4, 2016.
- [37] Giuseppe DeCandia, Deniz Hastorun, Madan Jampani, et al.: “Dynamo: Amazon’s Highly Available Key-Value Store,” at *21st ACM Symposium on Operating Systems Principles (SOSP)*, October 2007.
- [38] Marc Shapiro, Nuno Preguiça, Carlos Baquero, and Marek Zawirski: “A Comprehensive Study of Convergent and Commutative Replicated Data Types,” INRIA Research Report no. 7506, January 2011.
- [39] Sam Elliott: “CRDTs: An UPDATE (or Maybe Just a PUT),” at *RICON West*, October 2013.
- [40] Russell Brown: “A Bluffers Guide to CRDTs in Riak,” gist.github.com, October 28, 2013.
- [41] Benjamin Farinier, Thomas Gazagnaire, and Anil Madhavapeddy: “Mergeable Persistent Data Structures,” at *26es Journées Francophones des Langages Applicatifs (JFLA)*, January 2015.
- [42] Chengzheng Sun and Clarence Ellis: “Operational Transformation in Real-Time Group Editors: Issues, Algorithms, and Achievements,” at *ACM Conference on Computer Supported Cooperative Work (CSCW)*, November 1998.
- [43] Lars Hofhansl: “HBASE-7709: Infinite Loop Possible in Master/Master Replication,” issues.apache.org, January 29, 2013.
- [44] David K. Gifford: “Weighted Voting for Replicated Data,” at *7th ACM Symposium on Operating Systems Principles (SOSP)*, December 1979. doi:10.1145/800215.806583
- [45] Heidi Howard, Dahlia Malkhi, and Alexander Spiegelman: “Flexible Paxos: Quorum Intersection Revisited,” arXiv:1608.06696, August 24, 2016.
- [46] Joseph Blomstedt: “Re: Absolute Consistency,” email to riak-users mailing list, lists.basho.com, January 11, 2012.
- [47] Joseph Blomstedt: “Bringing Consistency to Riak,” at *RICON West*, October 2012.
- [48] Peter Bailis, Shivaram Venkataraman, Michael J. Franklin, et al.: “Quantifying Eventual Consistency with PBS,” *Communications of the ACM*, volume 57, number 8, pages 93-102, August 2014. doi:10.1145/2632792
- [49] Jonathan Ellis: “Modern Hinted Handoff,” datastax.com, December 11, 2012.
- [50] “Project Voldemort Wiki,” github.com, 2013.
- [51] “Apache Cassandra 2.0 Documentation,” DataStax, Inc., 2014.
- [52] “Riak Enterprise: Multi-Datacenter Replication.” Technical whitepaper, Basho Technologies, Inc., September 2014.
- [53] Jonathan Ellis: “Why Cassandra Doesn’t Need Vector Clocks,” datastax.com, September 2, 2013.
- [54] Leslie Lamport: “Time, Clocks, and the Ordering of Events in a Distributed System,” *Communications of the ACM*, volume 21, number 7, pages 558-565, July 1978. doi:10.1145/359545.359563
- [55] Joel Jacobson: “Riak 2.0: Data Types,” blog.joeljacobson.com, March 23, 2014.
- [56] D. Stott Parker Jr., Gerald J. Popek, Gerard Rudisin, et al.: “Detection of Mutual Inconsistency in Distributed Systems,” *IEEE Transactions on Software Engineering*, volume 9, number 3, pages 240-247, May 1983. doi:10.1109/TSE.1983.236733
- [57] Nuno Preguiça, Carlos Baquero, Paulo Sérgio Almeida, et al.: “Dotted Version Vectors: Logical Clocks for Optimistic Replication,” arXiv:1011.5808, November 26, 2010.
- [58] Sean Cribbs: “A Brief History of Time in Riak,” at *RICON*, October 2014.
- [59] Russell Brown: “Vector Clocks Revisited Part 2: Dotted Version Vectors,” basho.com, November 10, 2015.
- [60] Carlos Baquero: “Version Vectors Are Not Vector Clocks,” haslab.wordpress.com, July 8, 2011.
- [61] Reinhard Schwarz and Friedemann Mattern: “Detecting Causal Relationships in Distributed Computations: In Search of the Holy Grail,” *Distributed Computing*, volume 7, number 3, pages 149-174, March 1994. doi:10.1007/BF02277859
