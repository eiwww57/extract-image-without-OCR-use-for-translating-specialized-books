# Bảng thuật ngữ (Glossary)

> *Lưu ý rằng các định nghĩa trong bảng thuật ngữ này được trình bày ngắn gọn và đơn giản, nhằm truyền đạt ý tưởng cốt lõi chứ không đi sâu vào toàn bộ các sắc thái tinh tế của từng thuật ngữ. Để biết thêm chi tiết, vui lòng theo dõi các phần tham chiếu trong nội dung chính của sách.*

**asynchronous** (*bất đồng bộ*): Không chờ một tác vụ hoàn tất (ví dụ: gửi dữ liệu qua mạng tới một nút khác) và không đưa ra bất kỳ giả định nào về thời gian tác vụ đó sẽ kéo dài bao lâu. Xem phần “Synchronous Versus Asynchronous Replication” (Nhân bản đồng bộ so với bất đồng bộ) ở trang 153, “Synchronous Versus Asynchronous Networks” (Mạng đồng bộ so với bất đồng bộ) ở trang 284, và “System Model and Reality” (Mô hình hệ thống và thực tế) ở trang 306.

**atomic** (*nguyên tử*):
1. Trong bối cảnh các thao tác đồng thời (*concurrent operations*): mô tả một thao tác có vẻ như có hiệu lực tại một thời điểm duy nhất, sao cho một tiến trình đồng thời khác không bao giờ có thể bắt gặp thao tác đó ở trạng thái “dở dang”. Xem thêm *isolation* (cô lập).
2. Trong bối cảnh các giao dịch (*transactions*): nhóm một tập hợp các thao tác ghi lại với nhau sao cho tất cả đều phải được xác nhận (*commit*) hoặc tất cả đều phải được hoàn tác (*rollback*), ngay cả khi có lỗi xảy ra. Xem phần “Atomicity” (Tính nguyên tử) ở trang 223 và “Atomic Commit and Two-Phase Commit (2PC)” (Xác nhận nguyên tử và Xác nhận hai pha (2PC)) ở trang 354.

**backpressure** (*áp suất ngược*): Buộc bên gửi một dữ liệu nào đó phải chậm lại vì bên nhận không thể theo kịp tốc độ xử lý. Còn được gọi là *kiểm soát luồng (flow control)*. Xem phần “Messaging Systems” (Hệ thống nhắn tin) ở trang 441.

**batch process** (*xử lý theo lô*): Một phép tính toán lấy một tập dữ liệu cố định (và thường rất lớn) làm đầu vào và tạo ra một dữ liệu khác làm đầu ra, mà không làm thay đổi dữ liệu đầu vào. Xem Chương 10.

**bounded** (*bị chặn / có giới hạn*): Có một giới hạn trên hoặc kích thước xác định trước. Ví dụ, được sử dụng trong bối cảnh độ trễ mạng (xem “Timeouts and Unbounded Delays” — Thời gian chờ và độ trễ không giới hạn ở trang 281) và các tập dữ liệu (xem phần giới thiệu Chương 11).

**Byzantine fault** (*lỗi Byzantine*): Một nút (*node*) hoạt động sai lệch theo một cách tùy ý nào đó, chẳng hạn như gửi các thông điệp mâu thuẫn hoặc độc hại tới các nút khác. Xem phần “Byzantine Faults” (Lỗi Byzantine) ở trang 304.

**cache** (*bộ nhớ đệm*): Một thành phần ghi nhớ dữ liệu được sử dụng gần đây nhằm tăng tốc các lượt đọc cùng dữ liệu đó trong tương lai. Nhìn chung, bộ nhớ đệm không đầy đủ toàn bộ dữ liệu: do đó, nếu một dữ liệu nào đó bị thiếu trong bộ nhớ đệm, nó phải được lấy từ một hệ thống lưu trữ dữ liệu bên dưới chậm hơn nhưng có bản sao đầy đủ của dữ liệu đó.

**CAP theorem** (*Định lý CAP*): Một kết quả lý thuyết thường bị hiểu nhầm rộng rãi và không hữu ích trong thực tế. Xem phần “The CAP theorem” (Định lý CAP) ở trang 336.

**causality** (*quan hệ nhân quả*): Sự phụ thuộc giữa các sự kiện phát sinh khi một sự việc “xảy ra trước” (*happens before*) một sự việc khác trong hệ thống. Ví dụ: một sự kiện xảy ra sau là để phản hồi lại một sự kiện trước đó, hoặc được xây dựng dựa trên một sự kiện trước đó, hoặc cần được hiểu dưới góc độ của một sự kiện trước đó. Xem phần “The ‘happens-before’ relationship and concurrency” (Mối quan hệ “xảy ra trước” và xử lý đồng thời) ở trang 186 và “Ordering and Causality” (Thứ tự và quan hệ nhân quả) ở trang 339.

**consensus** (*đồng thuận*): Một bài toán nền tảng trong tính toán phân tán, liên quan đến việc khiến nhiều nút đạt được sự thống nhất về một điều gì đó (ví dụ: nút nào nên làm nút dẫn đầu — *leader* — cho một cụm cơ sở dữ liệu). Bài toán này khó hơn nhiều so với vẻ ngoài ban đầu. Xem phần “Fault-Tolerant Consensus” (Đồng thuận chịu lỗi) ở trang 364.

**data warehouse** (*kho dữ liệu*): Một cơ sở dữ liệu trong đó dữ liệu từ nhiều hệ thống OLTP khác nhau được tổng hợp và chuẩn bị để phục vụ cho mục đích phân tích. Xem phần “Data Warehousing” (Kho dữ liệu) ở trang 91.

**declarative** (*khai báo*): Mô tả các thuộc tính mà một thứ gì đó cần có, chứ không phải các bước chính xác để đạt được nó. Trong bối cảnh truy vấn, trình tối ưu hóa truy vấn (*query optimizer*) sẽ nhận một truy vấn khai báo và tự quyết định cách thức thực thi tốt nhất. Xem phần “Query Languages for Data” (Ngôn ngữ truy vấn dữ liệu) ở trang 42.

**denormalize** (*phi chuẩn hóa*): Đưa một mức độ dư thừa hoặc trùng lặp nhất định vào một tập dữ liệu đã chuẩn hóa, thường dưới dạng bộ nhớ đệm (*cache*) hoặc chỉ mục (*index*), nhằm tăng tốc độ đọc. Một giá trị được phi chuẩn hóa là một dạng kết quả truy vấn được tính toán trước, tương tự như khung nhìn vật chất hóa (*materialized view*). Xem phần “Single-Object and Multi-Object Operations” (Thao tác đơn đối tượng và đa đối tượng) ở trang 228 và “Deriving several views from the same event log” (Tạo nhiều khung nhìn từ cùng một nhật ký sự kiện) ở trang 461.

**derived data** (*dữ liệu phái sinh*): Một tập dữ liệu được tạo ra từ một dữ liệu khác thông qua một quy trình có thể lặp lại, mà bạn có thể chạy lại bất cứ khi nào cần thiết. Thông thường, dữ liệu phái sinh là cần thiết để tăng tốc một kiểu truy cập đọc cụ thể vào dữ liệu. Chỉ mục, bộ nhớ đệm và khung nhìn vật chất hóa là những ví dụ về dữ liệu phái sinh. Xem phần giới thiệu Phần III.

**deterministic** (*tất định*): Mô tả một hàm luôn trả về cùng một đầu ra nếu bạn cung cấp cho nó cùng một đầu vào. Điều này có nghĩa là nó không thể phụ thuộc vào số ngẫu nhiên, thời gian trong ngày, giao tiếp mạng hay các yếu tố không thể đoán trước khác.

**distributed** (*phân tán*): Chạy trên nhiều nút được kết nối với nhau qua mạng. Đặc trưng bởi các lỗi cục bộ (*partial failures*): một phần của hệ thống có thể bị hỏng trong khi các phần khác vẫn hoạt động, và phần mềm thường không thể biết chính xác phần nào đang bị hỏng. Xem phần “Faults and Partial Failures” (Sự cố và lỗi cục bộ) ở trang 274.

**durable** (*bền vững*): Lưu trữ dữ liệu theo cách sao cho bạn tin rằng nó sẽ không bị mất, ngay cả khi xảy ra nhiều loại sự cố khác nhau. Xem phần “Durability” (Tính bền vững) ở trang 226.

**ETL**: Viết tắt của *Extract-Transform-Load* (Trích xuất - Biến đổi - Nạp). Quy trình trích xuất dữ liệu từ cơ sở dữ liệu nguồn, biến đổi nó sang định dạng phù hợp hơn cho các truy vấn phân tích, và nạp vào kho dữ liệu hoặc hệ thống xử lý theo lô. Xem phần “Data Warehousing” (Kho dữ liệu) ở trang 91.

**failover** (*chuyển đổi dự phòng*): Trong các hệ thống có một nút dẫn đầu (*leader*) duy nhất, chuyển đổi dự phòng là quá trình chuyển vai trò dẫn đầu từ nút này sang nút khác. Xem phần “Handling Node Outages” (Xử lý sự cố mất nút) ở trang 156.

**fault-tolerant** (*chịu lỗi*): Có khả năng tự động phục hồi nếu có sự cố xảy ra (ví dụ: nếu một máy bị treo hoặc một liên kết mạng bị đứt). Xem phần “Reliability” (Độ tin cậy) ở trang 6.

**flow control** (*kiểm soát luồng*): Xem *backpressure* (áp suất ngược).

**follower** (*nút theo sau*): Một bản sao (*replica*) không trực tiếp nhận các thao tác ghi từ máy khách (*client*), mà chỉ xử lý các thay đổi dữ liệu nhận được từ một *leader*. Còn được gọi là nút thứ cấp (*secondary*), nút phụ (*slave*), bản sao đọc (*read replica*) hoặc bản dự phòng nóng (*hot standby*). Xem phần “Leaders and Followers” (Nút dẫn đầu và nút theo sau) ở trang 152.

**full-text search** (*tìm kiếm toàn văn*): Tìm kiếm văn bản theo các từ khóa tùy ý, thường đi kèm các tính năng bổ sung như khớp các từ có cách viết gần giống nhau hoặc từ đồng nghĩa. Chỉ mục toàn văn (*full-text index*) là một loại chỉ mục thứ cấp hỗ trợ các truy vấn như vậy. Xem phần “Full-text search and fuzzy indexes” (Tìm kiếm toàn văn và chỉ mục mờ) ở trang 88.

**graph** (*đồ thị*): Một cấu trúc dữ liệu bao gồm các đỉnh (*vertices* — những thực thể bạn có thể tham chiếu tới, còn gọi là *nodes* hoặc *entities*) và các cạnh (*edges* — các kết nối từ đỉnh này sang đỉnh khác, còn gọi là *relationships* hoặc *arcs*). Xem phần “Graph-Like Data Models” (Các mô hình dữ liệu dạng đồ thị) ở trang 49.

**hash** (*băm*): Một hàm biến đổi một đầu vào thành một con số có vẻ ngẫu nhiên. Cùng một đầu vào luôn trả về cùng một con số đầu ra. Hai đầu vào khác nhau rất có khả năng cho ra hai con số đầu ra khác nhau, mặc dù vẫn có khả năng hai đầu vào khác nhau tạo ra cùng một đầu ra (hiện tượng này gọi là xung đột — *collision*). Xem phần “Partitioning by Hash of Key” (Phân vùng theo giá trị băm của khóa) ở trang 203.

**idempotent** (*lũy đẳng*): Mô tả một thao tác có thể được thử lại (*retry*) một cách an toàn; nếu được thực thi nhiều hơn một lần, nó vẫn mang lại tác động tương tự như khi chỉ được thực thi đúng một lần. Xem phần “Idempotence” (Tính lũy đẳng) ở trang 478.

**index** (*chỉ mục*): Một cấu trúc dữ liệu cho phép bạn tìm kiếm hiệu quả tất cả các bản ghi có một giá trị cụ thể ở một trường cụ thể. Xem phần “Data Structures That Power Your Database” (Các cấu trúc dữ liệu vận hành cơ sở dữ liệu của bạn) ở trang 70.

**isolation** (*cô lập*): Trong bối cảnh các giao dịch, mô tả mức độ mà các giao dịch thực thi đồng thời có thể can thiệp lẫn nhau. Mức cô lập tuần tự hóa (*serializable isolation*) cung cấp các đảm bảo mạnh mẽ nhất, nhưng các mức cô lập yếu hơn cũng thường được sử dụng. Xem phần “Isolation” (Tính cô lập) ở trang 225.

**join** (*kết nối / nối bảng*): Tập hợp các bản ghi có điểm chung lại với nhau. Thường được sử dụng nhất trong trường hợp một bản ghi có tham chiếu tới một bản ghi khác (khóa ngoại, tham chiếu tài liệu, một cạnh trong đồ thị) và một truy vấn cần lấy được bản ghi mà tham chiếu đó trỏ tới. Xem phần “Many-to-One and Many-to-Many Relationships” (Quan hệ nhiều-một và nhiều-nhiều) ở trang 33 và “Reduce-Side Joins and Grouping” (Nối và gom nhóm phía Reduce) ở trang 403.

**leader** (*nút dẫn đầu*): Khi dữ liệu hoặc một dịch vụ được nhân bản trên nhiều nút, nút dẫn đầu là bản sao được chỉ định có quyền thực hiện các thay đổi. Một nút dẫn đầu có thể được bầu chọn thông qua một giao thức nào đó, hoặc được quản trị viên chọn thủ công. Còn được gọi là nút chính (*primary* hoặc *master*). Xem phần “Leaders and Followers” (Nút dẫn đầu và nút theo sau) ở trang 152.

**linearizable** (*tuyến tính hóa được*): Hành xử như thể chỉ có một bản sao dữ liệu duy nhất trong hệ thống, và bản sao này được cập nhật bởi các thao tác nguyên tử. Xem phần “Linearizability” (Tính tuyến tính hóa) ở trang 324.

**locality** (*tính cục bộ*): Một kỹ thuật tối ưu hóa hiệu năng: đặt nhiều mẩu dữ liệu ở cùng một nơi nếu chúng thường xuyên cần được truy xuất cùng lúc. Xem phần “Data locality for queries” (Tính cục bộ dữ liệu cho truy vấn) ở trang 41.

**lock** (*khóa*): Một cơ chế nhằm đảm bảo rằng tại một thời điểm chỉ có một luồng (*thread*), nút (*node*) hoặc giao dịch (*transaction*) có thể truy cập vào một tài nguyên nào đó, và bất kỳ thành phần nào khác muốn truy cập vào cùng tài nguyên đó đều phải chờ cho đến khi khóa được giải phóng. Xem phần “Two-Phase Locking (2PL)” (Khóa hai pha (2PL)) ở trang 257 và “The leader and the lock” (Nút dẫn đầu và khóa) ở trang 301.

**log** (*nhật ký*): Một tệp chỉ cho phép ghi nối tiếp (*append-only*) để lưu trữ dữ liệu. Nhật ký ghi trước (*write-ahead log*) được dùng để giúp bộ máy lưu trữ chống chịu sự cố treo máy (xem “Making B-trees reliable” — Làm cho B-tree đáng tin cậy ở trang 82), bộ máy lưu trữ cấu trúc nhật ký (*log-structured storage engine*) sử dụng nhật ký làm định dạng lưu trữ chính (xem “SSTables and LSM-Trees” ở trang 76), nhật ký nhân bản (*replication log*) được dùng để sao chép các thao tác ghi từ nút dẫn đầu sang các nút theo sau (xem “Leaders and Followers” ở trang 152), và nhật ký sự kiện (*event log*) có thể đại diện cho một luồng dữ liệu (xem “Partitioned Logs” — Nhật ký phân vùng ở trang 446).

**materialize** (*vật chất hóa*): Thực hiện một phép tính toán ngay lập tức (*eagerly*) và ghi kết quả ra bộ nhớ lưu trữ, thay vì tính toán theo yêu cầu (*on demand*) khi được hỏi tới. Xem phần “Aggregation: Data Cubes and Materialized Views” (Tổng hợp: Khối dữ liệu và Khung nhìn vật chất hóa) ở trang 101 và “Materialization of Intermediate State” (Vật chất hóa trạng thái trung gian) ở trang 419.

**node** (*nút*): Một thực thể phần mềm đang chạy trên một máy tính, giao tiếp với các nút khác thông qua mạng để hoàn thành một tác vụ nào đó.

**normalized** (*đã chuẩn hóa*): Được cấu trúc theo cách không có sự dư thừa hoặc trùng lặp dữ liệu. Trong một cơ sở dữ liệu đã chuẩn hóa, khi một mẩu dữ liệu nào đó thay đổi, bạn chỉ cần thay đổi nó ở một nơi duy nhất, chứ không phải nhiều bản sao ở nhiều nơi khác nhau. Xem phần “Many-to-One and Many-to-Many Relationships” (Quan hệ nhiều-một và nhiều-nhiều) ở trang 33.

**OLAP**: Viết tắt của *Online analytic processing* (Xử lý phân tích trực tuyến). Mô hình truy cập đặc trưng bởi việc tổng hợp dữ liệu (ví dụ: đếm, tính tổng, tính trung bình) trên một số lượng lớn bản ghi. Xem phần “Transaction Processing or Analytics?” (Xử lý giao dịch hay Phân tích?) ở trang 90.

**OLTP**: Viết tắt của *Online transaction processing* (Xử lý giao dịch trực tuyến). Mô hình truy cập đặc trưng bởi các truy vấn nhanh nhằm đọc hoặc ghi một số lượng nhỏ bản ghi, thường được đánh chỉ mục theo khóa. Xem phần “Transaction Processing or Analytics?” (Xử lý giao dịch hay Phân tích?) ở trang 90.

**partitioning** (*phân vùng*): Chia nhỏ một tập dữ liệu hoặc một phép tính lớn vượt quá khả năng của một máy đơn lẻ thành các phần nhỏ hơn và phân tán chúng ra nhiều máy khác nhau. Còn được gọi là phân mảnh (*sharding*). Xem Chương 6.

**percentile** (*phân vị*): Một cách đo lường sự phân bố của các giá trị bằng cách đếm xem có bao nhiêu giá trị nằm trên hoặc dưới một ngưỡng nào đó. Ví dụ, thời gian phản hồi ở phân vị thứ 95 trong một khoảng thời gian là giá trị thời gian $t$ sao cho 95% số yêu cầu trong khoảng thời gian đó hoàn tất trong thời gian ít hơn $t$, và 5% mất nhiều thời gian hơn $t$. Xem phần “Describing Performance” (Mô tả hiệu năng) ở trang 13.

**primary key** (*khóa chính*): Một giá trị (thường là một con số hoặc một chuỗi) dùng để định danh duy nhất một bản ghi. Trong nhiều ứng dụng, khóa chính được hệ thống tự động tạo ra khi một bản ghi được tạo (ví dụ: tăng tuần tự hoặc ngẫu nhiên); chúng thường không do người dùng tự đặt. Xem thêm *secondary index* (chỉ mục thứ cấp).

**quorum** (*túc số*): Số lượng nút tối thiểu cần phải bỏ phiếu đồng ý cho một thao tác trước khi thao tác đó được coi là thành công. Xem phần “Quorums for reading and writing” (Túc số cho việc đọc và ghi) ở trang 179.

**rebalance** (*cân bằng lại*): Di chuyển dữ liệu hoặc dịch vụ từ nút này sang nút khác nhằm phân bổ tải một cách công bằng. Xem phần “Rebalancing Partitions” (Cân bằng lại các phân vùng) ở trang 209.

**replication** (*nhân bản dữ liệu*): Lưu giữ một bản sao của cùng một dữ liệu trên nhiều nút (*replicas*) để dữ liệu vẫn có thể truy cập được nếu một nút bị mất kết nối. Xem Chương 5.

**schema** (*lược đồ*): Một bản mô tả cấu trúc của một dữ liệu nào đó, bao gồm các trường (*fields*) và kiểu dữ liệu (*datatypes*) của nó. Việc một dữ liệu có tuân thủ lược đồ hay không có thể được kiểm tra tại nhiều thời điểm khác nhau trong vòng đời của dữ liệu (xem “Schema flexibility in the document model” — Tính linh hoạt của lược đồ trong mô hình tài liệu ở trang 39), và một lược đồ có thể thay đổi theo thời gian (xem Chương 4).

**secondary index** (*chỉ mục thứ cấp*): Một cấu trúc dữ liệu bổ sung được duy trì song song với kho lưu trữ dữ liệu chính, cho phép bạn tìm kiếm hiệu quả các bản ghi khớp với một loại điều kiện nhất định. Xem phần “Other Indexing Structures” (Các cấu trúc chỉ mục khác) ở trang 85 và “Partitioning and Secondary Indexes” (Phân vùng và Chỉ mục thứ cấp) ở trang 206.

**serializable** (*tuần tự hóa được*): Một sự đảm bảo rằng nếu nhiều giao dịch thực thi đồng thời, chúng sẽ hành xử giống hệt như thể chúng đã được thực thi lần lượt từng cái một, theo một thứ tự tuần tự nào đó. Xem phần “Serializability” (Tính tuần tự hóa) ở trang 251.

**shared-nothing** (*không chia sẻ tài nguyên*): Một kiến trúc trong đó các nút độc lập — mỗi nút có CPU, bộ nhớ RAM và ổ đĩa riêng — được kết nối với nhau qua mạng thông thường, đối lập với các kiến trúc chia sẻ bộ nhớ (*shared-memory*) hoặc chia sẻ ổ đĩa (*shared-disk*). Xem phần giới thiệu Phần II.

**skew** (*lệch / bất cân xứng*):
1. Tải bị mất cân bằng giữa các phân vùng, khiến một số phân vùng phải chịu rất nhiều yêu cầu hoặc dữ liệu, trong khi các phân vùng khác có ít hơn nhiều. Còn được gọi là điểm nóng (*hot spots*). Xem phần “Skewed Workloads and Relieving Hot Spots” (Tải công việc lệch và giải tỏa điểm nóng) ở trang 205 và “Handling skew” (Xử lý độ lệch) ở trang 407.
2. Một sự bất thường về thời gian khiến các sự kiện xuất hiện theo một thứ tự không mong muốn, không tuần tự. Xem các phần thảo luận về lệch đọc (*read skew*) trong “Snapshot Isolation and Repeatable Read” (Cô lập ảnh chụp nhanh và Đọc lặp lại được) ở trang 237, lệch ghi (*write skew*) trong “Write Skew and Phantoms” (Lệch ghi và Bóng ma) ở trang 246, và lệch đồng hồ (*clock skew*) trong “Timestamps for ordering events” (Dấu thời gian để sắp xếp thứ tự sự kiện) ở trang 291.

**split brain** (*chia tách não*): Một kịch bản trong đó hai nút đồng thời tự cho rằng mình là nút dẫn đầu (*leader*), điều này có thể khiến các đảm bảo của hệ thống bị vi phạm. Xem phần “Handling Node Outages” (Xử lý sự cố mất nút) ở trang 156 và “The Truth Is Defined by the Majority” (Sự thật được định nghĩa bởi đa số) ở trang 300.

**stored procedure** (*thủ tục lưu trữ*): Một cách mã hóa logic của một giao dịch sao cho nó có thể được thực thi hoàn toàn trên máy chủ cơ sở dữ liệu, mà không cần giao tiếp qua lại với máy khách trong suốt quá trình giao dịch. Xem phần “Actual Serial Execution” (Thực thi tuần tự thực sự) ở trang 252.

**stream process** (*xử lý luồng*): Một phép tính toán chạy liên tục, tiếp nhận một luồng sự kiện không bao giờ kết thúc làm đầu vào và tạo ra một đầu ra nào đó từ luồng này. Xem Chương 11.

**synchronous** (*đồng bộ*): Ngược lại với *asynchronous* (bất đồng bộ).

**system of record** (*hệ thống gốc / hệ thống chuẩn*): Một hệ thống lưu giữ phiên bản chính, có thẩm quyền cao nhất của một dữ liệu nào đó, còn được gọi là nguồn chân lý (*source of truth*). Các thay đổi được ghi vào đây trước tiên, và các tập dữ liệu khác có thể được suy xuất từ hệ thống gốc này. Xem phần giới thiệu Phần III.

**timeout** (*hết thời gian chờ*): Một trong những cách đơn giản nhất để phát hiện lỗi, cụ thể là bằng cách quan sát việc không nhận được phản hồi trong một khoảng thời gian nhất định. Tuy nhiên, không thể biết được việc hết thời gian chờ là do sự cố ở nút từ xa hay do vấn đề trên đường truyền mạng. Xem phần “Timeouts and Unbounded Delays” (Thời gian chờ và độ trễ không giới hạn) ở trang 281.

**total order** (*thứ tự toàn phần*): Một cách so sánh các đối tượng (ví dụ: dấu thời gian) cho phép bạn luôn xác định được cái nào lớn hơn và cái nào nhỏ hơn trong hai đối tượng bất kỳ. Một cách sắp xếp thứ tự mà trong đó có một số đối tượng không thể so sánh được với nhau (bạn không thể nói cái nào lớn hơn hay nhỏ hơn) được gọi là thứ tự bộ phận (*partial order*). Xem phần “The causal order is not a total order” (Thứ tự nhân quả không phải là thứ tự toàn phần) ở trang 341.

**transaction** (*giao dịch*): Nhóm nhiều thao tác đọc và ghi lại thành một đơn vị logic, nhằm đơn giản hóa việc xử lý lỗi và các vấn đề đồng thời. Xem Chương 7.

**two-phase commit (2PC)** (*xác nhận hai pha*): Một thuật toán nhằm đảm bảo rằng nhiều nút cơ sở dữ liệu hoặc tất cả cùng xác nhận (*commit*) hoặc tất cả cùng hủy bỏ (*abort*) một giao dịch. Xem phần “Atomic Commit and Two-Phase Commit (2PC)” (Xác nhận nguyên tử và Xác nhận hai pha (2PC)) ở trang 354.

**two-phase locking (2PL)** (*khóa hai pha*): Một thuật toán để đạt được mức cô lập tuần tự hóa (*serializable isolation*), hoạt động bằng cách một giao dịch sẽ lấy khóa trên tất cả dữ liệu mà nó đọc hoặc ghi, và giữ các khóa đó cho đến khi kết thúc giao dịch. Xem phần “Two-Phase Locking (2PL)” (Khóa hai pha (2PL)) ở trang 257.

**unbounded** (*không bị chặn / không giới hạn*): Không có bất kỳ giới hạn trên hay kích thước nào được biết trước. Ngược lại với *bounded* (bị chặn / có giới hạn).
