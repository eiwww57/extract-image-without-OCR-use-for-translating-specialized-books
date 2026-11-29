# Chương 12: Tương lai của các hệ thống dữ liệu (The Future of Data Systems)

![Bản đồ minh họa Chương 12](image_0509_00.jpeg)

> *Nếu một vật được định hướng tới một mục đích khác như là cứu cánh của nó, thì cứu cánh tối hậu của nó không thể chỉ nằm ở việc bảo toàn sự tồn tại của chính nó. Do đó, một vị thuyền trưởng không coi mục đích tối hậu là bảo toàn con tàu được giao phó cho mình, bởi con tàu được định hướng tới một mục đích khác, đó là việc hàng hải.*
> *(Thường được trích dẫn là: Nếu mục tiêu cao nhất của một vị thuyền trưởng là bảo toàn con tàu của mình, ông ta sẽ giữ nó trong cảng mãi mãi.)*
> — Thánh Thomas Aquinas, *Summa Theologica* (1265–1274)

Cho đến nay, cuốn sách này chủ yếu mô tả mọi thứ như chúng đang tồn tại ở hiện tại. Trong chương cuối cùng này, chúng ta sẽ chuyển góc nhìn hướng về tương lai và thảo luận xem mọi thứ *nên* như thế nào: tôi sẽ đề xuất một số ý tưởng và cách tiếp cận mà tôi tin rằng có thể cải thiện một cách căn bản cách chúng ta thiết kế và xây dựng ứng dụng. Những ý kiến và suy đoán về tương lai tất nhiên mang tính chủ quan, vì vậy tôi sẽ sử dụng ngôi thứ nhất (*tôi*) trong chương này khi viết về quan điểm cá nhân của mình. Bạn hoàn toàn có thể không đồng tình và hình thành quan điểm riêng, nhưng tôi hy vọng các ý tưởng trong chương này ít nhất sẽ là điểm khởi đầu cho một cuộc thảo luận mang tính xây dựng và mang lại sự rõ ràng cho những khái niệm thường bị nhầm lẫn.

Mục tiêu của cuốn sách này đã được phác thảo trong Chương 1: khám phá cách tạo ra các ứng dụng và hệ thống đáng tin cậy, có khả năng mở rộng (scalable) và dễ bảo trì. Những chủ đề này đã xuyên suốt tất cả các chương: chẳng hạn, chúng ta đã thảo luận nhiều thuật toán về khả năng chịu lỗi (fault tolerance) giúp cải thiện độ tin cậy, phân vùng (partitioning) để cải thiện khả năng mở rộng (scalability), và các cơ chế tiến hóa cùng trừu tượng hóa giúp cải thiện khả năng bảo trì. Trong chương này, chúng ta sẽ kết hợp tất cả những ý tưởng đó lại và phát triển chúng để hình dung về tương lai. Mục tiêu của chúng ta là khám phá cách thiết kế những ứng dụng tốt hơn những gì đang có ngày nay — vững chắc, đúng đắn, có khả năng tiến hóa, và sau cùng là mang lại lợi ích cho nhân loại.

---

## Tích hợp dữ liệu (Data Integration)

Một chủ đề lặp đi lặp lại trong cuốn sách này là với bất kỳ bài toán nào, luôn có nhiều giải pháp khác nhau, mỗi giải pháp đều có những ưu điểm, nhược điểm và sự đánh đổi riêng. Ví dụ, khi thảo luận về các công cụ lưu trữ (storage engines) ở Chương 3, chúng ta đã thấy lưu trữ có cấu trúc nhật ký (log-structured storage), cây B-tree và lưu trữ hướng cột (column-oriented storage). Khi thảo luận về nhân bản dữ liệu (replication) ở Chương 5, chúng ta đã thấy các cách tiếp cận một nút chính (single-leader), nhiều nút chính (multi-leader) và không có nút chính (leaderless).

Nếu bạn có một bài toán như "Tôi muốn lưu trữ một số dữ liệu và tra cứu lại sau này", không có một giải pháp đúng duy nhất nào, mà có nhiều cách tiếp cận khác nhau, mỗi cách phù hợp với những hoàn cảnh khác nhau. Một phần mềm cụ thể thường phải chọn một cách tiếp cận nhất định. Việc làm cho chỉ một nhánh mã nguồn trở nên vững chắc và đạt hiệu năng tốt đã đủ khó rồi — cố gắng làm mọi thứ trong một phần mềm duy nhất gần như chắc chắn sẽ khiến việc triển khai trở nên kém cỏi. Do đó, lựa chọn công cụ phần mềm phù hợp nhất cũng phụ thuộc vào hoàn cảnh. Mỗi phần mềm, ngay cả cái gọi là cơ sở dữ liệu "đa dụng" (general-purpose), đều được thiết kế cho một mẫu hình sử dụng (usage pattern) cụ thể.

Trước vô vàn lựa chọn thay thế như vậy, thách thức đầu tiên là tìm ra sự tương ứng giữa các sản phẩm phần mềm và những hoàn cảnh mà chúng phù hợp. Các nhà cung cấp phần mềm thường ngần ngại nói cho bạn biết những loại tải công việc (workload) mà phần mềm của họ xử lý kém, nhưng hy vọng các chương trước đã trang bị cho bạn một số câu hỏi cần đặt ra để đọc hiểu ẩn ý và nắm rõ hơn các sự đánh đổi.

Tuy nhiên, ngay cả khi bạn hiểu hoàn hảo sự tương ứng giữa các công cụ và hoàn cảnh sử dụng chúng, vẫn còn một thách thức khác: trong các ứng dụng phức tạp, dữ liệu thường được sử dụng theo nhiều cách khác nhau. Khó có một phần mềm duy nhất nào phù hợp với mọi hoàn cảnh sử dụng dữ liệu, vì vậy bạn chắc chắn sẽ phải ghép nối nhiều phần mềm khác nhau lại với nhau để cung cấp đầy đủ chức năng cho ứng dụng của mình.

### Kết hợp các công cụ chuyên biệt bằng cách dẫn xuất dữ liệu

Ví dụ, một nhu cầu phổ biến là tích hợp cơ sở dữ liệu OLTP với một chỉ mục tìm kiếm toàn văn (full-text search index) để xử lý các truy vấn theo từ khóa bất kỳ. Mặc dù một số cơ sở dữ liệu (như PostgreSQL) có tích hợp tính năng lập chỉ mục toàn văn, vốn có thể đủ dùng cho các ứng dụng đơn giản [1], các tính năng tìm kiếm tinh vi hơn đòi hỏi những công cụ truy xuất thông tin chuyên biệt. Ngược lại, các chỉ mục tìm kiếm nhìn chung không phù hợp để làm hệ thống ghi nhận dữ liệu gốc (system of record) bền vững, do đó nhiều ứng dụng cần kết hợp hai công cụ khác nhau để đáp ứng toàn bộ yêu cầu.

Chúng ta đã đề cập đến vấn đề tích hợp các hệ thống dữ liệu trong mục "Keeping Systems in Sync" ở trang 452. Khi số lượng các biểu diễn khác nhau của dữ liệu tăng lên, bài toán tích hợp trở nên khó khăn hơn. Bên cạnh cơ sở dữ liệu và chỉ mục tìm kiếm, có thể bạn cần lưu giữ các bản sao dữ liệu trong các hệ thống phân tích (kho dữ liệu — data warehouse, hoặc các hệ thống xử lý theo lô — batch processing và xử lý luồng — stream processing); duy trì bộ nhớ đệm (cache) hoặc các phiên bản phi chuẩn hóa (denormalized) của đối tượng được dẫn xuất từ dữ liệu gốc; đưa dữ liệu qua các hệ thống học máy (machine learning), phân loại, xếp hạng hoặc gợi ý; hoặc gửi thông báo dựa trên các thay đổi của dữ liệu.

Tôi thường xuyên thấy các kỹ sư phần mềm đưa ra những tuyên bố kiểu như: "Theo kinh nghiệm của tôi, 99% mọi người chỉ cần X" hoặc "...không cần X" (với nhiều giá trị khác nhau của X). Tôi nghĩ những tuyên bố như vậy phản ánh nhiều về kinh nghiệm của người nói hơn là tính hữu dụng thực tế của một công nghệ. Phạm vi những việc bạn có thể muốn làm với dữ liệu rộng đến chóng mặt. Điều mà một người coi là tính năng mờ nhạt và vô nghĩa hoàn toàn có thể là yêu cầu cốt lõi đối với người khác. Nhu cầu tích hợp dữ liệu thường chỉ trở nên rõ ràng nếu bạn thu nhỏ tầm nhìn lại và xem xét các luồng dữ liệu (dataflows) trên toàn bộ một tổ chức.

#### Lập luận về các luồng dữ liệu

Khi các bản sao của cùng một dữ liệu cần được duy trì trong nhiều hệ thống lưu trữ khác nhau để phục vụ các mẫu hình truy cập khác nhau, bạn cần hết sức rõ ràng về đầu vào và đầu ra: dữ liệu được ghi vào đâu trước tiên, và những biểu diễn nào được dẫn xuất từ nguồn nào? Làm thế nào để bạn đưa dữ liệu đến đúng nơi, đúng định dạng?

Ví dụ, bạn có thể sắp xếp để dữ liệu được ghi trước tiên vào một cơ sở dữ liệu đóng vai trò hệ thống ghi nhận gốc, thu thập các thay đổi được thực hiện đối với cơ sở dữ liệu đó (xem "Change Data Capture" ở trang 454), rồi áp dụng các thay đổi đó vào chỉ mục tìm kiếm theo đúng cùng một thứ tự. Nếu thu thập dữ liệu thay đổi (change data capture - CDC) là cách duy nhất để cập nhật chỉ mục, bạn có thể yên tâm rằng chỉ mục hoàn toàn được dẫn xuất từ hệ thống ghi nhận gốc, và do đó nhất quán với nó (trừ khi có lỗi trong phần mềm). Ghi vào cơ sở dữ liệu là cách duy nhất để cung cấp đầu vào mới cho hệ thống này.

Việc cho phép ứng dụng ghi trực tiếp vào cả chỉ mục tìm kiếm lẫn cơ sở dữ liệu sẽ dẫn đến vấn đề như minh họa ở Hình 11-4, trong đó hai client gửi các thao tác ghi xung đột đồng thời, và hai hệ thống lưu trữ xử lý chúng theo thứ tự khác nhau. Trong trường hợp này, cả cơ sở dữ liệu lẫn chỉ mục tìm kiếm đều không "chịu trách nhiệm" quyết định thứ tự các thao tác ghi, nên chúng có thể đưa ra những quyết định trái ngược nhau và trở nên bất nhất vĩnh viễn với nhau.

Nếu bạn có thể điều hướng toàn bộ đầu vào của người dùng đi qua một hệ thống duy nhất chịu trách nhiệm quyết định thứ tự cho mọi thao tác ghi, việc dẫn xuất các biểu diễn dữ liệu khác bằng cách xử lý các thao tác ghi theo đúng thứ tự đó sẽ trở nên dễ dàng hơn nhiều. Đây là một ứng dụng của cách tiếp cận nhân bản máy trạng thái (state machine replication) mà chúng ta đã thấy trong "Total Order Broadcast" ở trang 348. Việc bạn dùng CDC hay nhật ký tìm nguồn sự kiện (event sourcing log) không quan trọng bằng chính nguyên lý quyết định một thứ tự toàn phần (total order). Việc cập nhật một hệ thống dữ liệu dẫn xuất dựa trên nhật ký sự kiện thường có thể được thiết kế sao cho mang tính tất định (deterministic) và lũy đẳng (idempotent) (xem "Idempotence" ở trang 478), giúp việc phục hồi sau sự cố trở nên khá dễ dàng.

#### Dữ liệu dẫn xuất so với giao dịch phân tán

Cách tiếp cận cổ điển để giữ cho các hệ thống dữ liệu khác nhau nhất quán với nhau liên quan đến các giao dịch phân tán (distributed transactions), như đã thảo luận trong "Atomic Commit and Two-Phase Commit (2PC)" ở trang 354. Cách tiếp cận sử dụng các hệ thống dữ liệu dẫn xuất thể hiện ra sao khi so sánh với giao dịch phân tán?

Ở mức độ trừu tượng, chúng đạt được mục tiêu tương tự bằng những phương tiện khác nhau. Giao dịch phân tán quyết định thứ tự các thao tác ghi bằng cách sử dụng khóa (locks) để loại trừ lẫn nhau (xem "Two-Phase Locking (2PL)" ở trang 257), trong khi CDC và event sourcing sử dụng một bản nhật ký (log) để sắp xếp thứ tự. Giao dịch phân tán sử dụng cam kết nguyên tử (atomic commit) để đảm bảo các thay đổi có hiệu lực đúng một lần (exactly once), trong khi các hệ thống dựa trên nhật ký thường dựa vào cơ chế thử lại tất định (deterministic retry) và tính lũy đẳng (idempotency).

Sự khác biệt lớn nhất là các hệ thống giao dịch thường cung cấp tính tuyến tính hóa (linearizability) (xem "Linearizability" ở trang 324), hàm ý những đảm bảo hữu ích như đọc lại chính dữ liệu mình vừa ghi (reading your own writes) (xem "Reading Your Own Writes" ở trang 162). Mặt khác, các hệ thống dữ liệu dẫn xuất thường được cập nhật bất đồng bộ, nên mặc định chúng không mang lại cùng các đảm bảo về mặt thời gian như vậy.

Trong những môi trường giới hạn sẵn sàng trả cái giá của giao dịch phân tán, chúng đã được sử dụng thành công. Tuy nhiên, tôi cho rằng giao thức XA có khả năng chịu lỗi và đặc tính hiệu năng kém (xem "Distributed Transactions in Practice" ở trang 360), điều này hạn chế nghiêm trọng tính hữu dụng của nó. Tôi tin rằng có thể tạo ra một giao thức tốt hơn cho giao dịch phân tán, nhưng việc đưa một giao thức như vậy vào sử dụng rộng rãi và tích hợp với các công cụ hiện có sẽ rất thách thức, và khó có thể xảy ra sớm.

Trong bối cảnh thiếu sự hỗ trợ rộng rãi cho một giao thức giao dịch phân tán tốt, tôi tin rằng dữ liệu dẫn xuất dựa trên nhật ký là cách tiếp cận hứa hẹn nhất để tích hợp các hệ thống dữ liệu khác nhau. Tuy nhiên, những đảm bảo như đọc lại dữ liệu mình vừa ghi là rất hữu ích, và tôi không cho rằng việc bảo mọi người "tính nhất quán cuối cùng (eventual consistency) là không thể tránh khỏi — hãy chấp nhận và học cách sống chung với nó" là điều mang tính xây dựng (ít nhất là nếu không có hướng dẫn tốt về cách xử lý nó). Trong mục "Hướng tới tính đúng đắn" ở trang 515, chúng ta sẽ thảo luận một số cách tiếp cận để triển khai các đảm bảo mạnh hơn trên nền các hệ thống dẫn xuất bất đồng bộ, và hướng tới một điểm cân bằng giữa giao dịch phân tán và các hệ thống dựa trên nhật ký bất đồng bộ.

#### Giới hạn của việc sắp xếp thứ tự toàn phần

Với các hệ thống đủ nhỏ, việc xây dựng một nhật ký sự kiện được sắp xếp thứ tự toàn phần hoàn toàn khả thi (như được chứng minh bởi sự phổ biến của các cơ sở dữ liệu với cơ chế nhân bản một nút chính, vốn xây dựng chính xác một nhật ký như vậy). Tuy nhiên, khi hệ thống được mở rộng sang các tải công việc lớn hơn và phức tạp hơn, các giới hạn bắt đầu xuất hiện:

- Trong hầu hết các trường hợp, việc xây dựng một nhật ký có thứ tự toàn phần đòi hỏi mọi sự kiện phải đi qua một nút chính (leader node) duy nhất để quyết định thứ tự. Nếu thông lượng (throughput) của các sự kiện lớn hơn khả năng xử lý của một máy đơn lẻ, bạn cần phân vùng nó ra nhiều máy (xem "Partitioned Logs" ở trang 446). Khi đó, thứ tự của các sự kiện ở hai phân vùng khác nhau là không rõ ràng.
- Nếu các máy chủ được phân bố trên nhiều trung tâm dữ liệu (datacenter) phân tán về mặt địa lý, chẳng hạn để chịu được việc cả một trung tâm dữ liệu ngừng hoạt động, bạn thường có một nút chính riêng trong mỗi trung tâm dữ liệu, bởi vì độ trễ (latency) mạng khiến việc điều phối đồng bộ liên trung tâm dữ liệu trở nên kém hiệu quả (xem "Multi-Leader Replication" ở trang 168). Điều này hàm ý một thứ tự không xác định đối với các sự kiện phát sinh ở hai trung tâm dữ liệu khác nhau.
- Khi các ứng dụng được triển khai dưới dạng kiến trúc vi dịch vụ (microservices) (xem "Dataflow Through Services: REST and RPC" ở trang 131), một lựa chọn thiết kế phổ biến là triển khai mỗi dịch vụ và trạng thái bền vững của nó như một đơn vị độc lập, không có trạng thái bền vững nào được chia sẻ giữa các dịch vụ. Khi hai sự kiện phát sinh ở các dịch vụ khác nhau, không có thứ tự xác định nào cho các sự kiện đó.
- Một số ứng dụng duy trì trạng thái phía client được cập nhật ngay lập tức khi có đầu vào từ người dùng (không cần chờ xác nhận từ máy chủ), và thậm chí tiếp tục hoạt động ngoại tuyến (offline) (xem "Clients with offline operation" ở trang 170). Với những ứng dụng như vậy, client và máy chủ rất có khả năng nhìn thấy các sự kiện theo những thứ tự khác nhau.

Về mặt hình thức, việc quyết định một thứ tự toàn phần của các sự kiện được gọi là phát quảng bá thứ tự toàn phần (total order broadcast), vốn tương đương với sự đồng thuận (consensus) (xem "Consensus algorithms and total order broadcast" ở trang 366). Hầu hết các thuật toán đồng thuận được thiết kế cho các tình huống mà thông lượng của một nút đơn lẻ đủ để xử lý toàn bộ luồng sự kiện, và các thuật toán này không cung cấp cơ chế để nhiều nút chia sẻ công việc sắp xếp thứ tự các sự kiện. Thiết kế các thuật toán đồng thuận có thể mở rộng vượt quá thông lượng của một nút đơn lẻ và hoạt động tốt trong môi trường phân tán địa lý vẫn là một bài toán nghiên cứu mở.

#### Sắp xếp thứ tự sự kiện để nắm bắt quan hệ nhân quả

Trong những trường hợp không có mối liên hệ nhân quả (causal link) nào giữa các sự kiện, việc thiếu một thứ tự toàn phần không phải là vấn đề lớn, vì các sự kiện đồng thời có thể được sắp xếp tùy ý. Một số trường hợp khác rất dễ xử lý: chẳng hạn, khi có nhiều bản cập nhật cho cùng một đối tượng, chúng có thể được sắp xếp thứ tự toàn phần bằng cách định tuyến (route) tất cả các bản cập nhật cho một ID đối tượng cụ thể vào cùng một phân vùng nhật ký.

Tuy nhiên, các phụ thuộc nhân quả (causal dependencies) đôi khi phát sinh theo những cách tinh vi hơn (xem thêm "Ordering and Causality" ở trang 339). Ví dụ, hãy xét một dịch vụ mạng xã hội và hai người dùng từng hẹn hò nhưng vừa chia tay. Một người hủy kết bạn với người kia, sau đó gửi một tin nhắn cho những người bạn còn lại để phàn nàn về người yêu cũ của mình. Ý định của người dùng này là người yêu cũ không được nhìn thấy tin nhắn khiếm nhã đó, vì tin nhắn được gửi *sau khi* trạng thái bạn bè đã bị thu hồi.

Tuy nhiên, trong một hệ thống lưu trữ trạng thái bạn bè ở một nơi và tin nhắn ở một nơi khác, sự phụ thuộc thứ tự giữa sự kiện hủy kết bạn và sự kiện gửi tin nhắn có thể bị mất. Nếu phụ thuộc nhân quả không được nắm bắt, một dịch vụ gửi thông báo về tin nhắn mới có thể xử lý sự kiện gửi tin nhắn *trước* sự kiện hủy kết bạn, và do đó gửi nhầm thông báo cho người yêu cũ. Trong ví dụ này, các thông báo thực chất là một phép kết nối (join) giữa tin nhắn và danh sách bạn bè, khiến nó liên quan đến các vấn đề thời gian của phép kết nối mà chúng ta đã thảo luận trước đây (xem "Time-dependence of joins" ở trang 475).

Đáng tiếc là dường như không có câu trả lời đơn giản nào cho bài toán này [2, 3]. Các hướng tiếp cận khởi đầu bao gồm:

- Dấu thời gian logic (logical timestamps) có thể cung cấp thứ tự toàn phần mà không cần điều phối (xem "Sequence Number Ordering" ở trang 343), vì vậy chúng có thể hữu ích trong những trường hợp không thể thực hiện phát quảng bá thứ tự toàn phần. Tuy nhiên, chúng vẫn đòi hỏi bên nhận phải xử lý các sự kiện được giao sai thứ tự, và đòi hỏi phải truyền kèm thêm siêu dữ liệu (metadata).
- Nếu bạn có thể ghi nhật ký một sự kiện để lưu lại trạng thái của hệ thống mà người dùng đã nhìn thấy trước khi đưa ra quyết định, và gắn cho sự kiện đó một định danh duy nhất, thì bất kỳ sự kiện nào sau đó đều có thể tham chiếu đến định danh sự kiện đó để ghi nhận phụ thuộc nhân quả [4]. Chúng ta sẽ quay lại ý tưởng này trong mục "Đọc cũng là sự kiện" ở trang 513.
- Các thuật toán giải quyết xung đột (xem "Automatic Conflict Resolution" ở trang 174) giúp xử lý các sự kiện được giao theo một thứ tự không mong muốn. Chúng hữu ích cho việc duy trì trạng thái, nhưng không giúp ích gì nếu các hành động có tác dụng phụ ra bên ngoài (như gửi thông báo cho người dùng).

Có lẽ theo thời gian, các mẫu hình phát triển ứng dụng sẽ xuất hiện cho phép nắm bắt hiệu quả các phụ thuộc nhân quả và duy trì trạng thái dẫn xuất một cách chính xác, mà không buộc mọi sự kiện đều phải đi qua nút thắt cổ chai của phát quảng bá thứ tự toàn phần.

### Xử lý theo lô và xử lý luồng (Batch and Stream Processing)

Tôi muốn nói rằng mục tiêu của tích hợp dữ liệu là đảm bảo dữ liệu cuối cùng nằm ở đúng dạng tại mọi nơi cần thiết. Để làm được điều đó cần tiêu thụ đầu vào, biến đổi, kết nối (join), lọc, tổng hợp, huấn luyện mô hình, đánh giá, và cuối cùng ghi ra các đầu ra phù hợp. Bộ xử lý theo lô (batch processor) và bộ xử lý luồng (stream processor) là những công cụ để đạt được mục tiêu này.

Đầu ra của các tiến trình theo lô và theo luồng là các tập dữ liệu dẫn xuất như chỉ mục tìm kiếm, khung nhìn cụ thể hóa (materialized views), gợi ý hiển thị cho người dùng, các chỉ số tổng hợp, v.v. (xem "The Output of Batch Workflows" ở trang 411 và "Uses of Stream Processing" ở trang 465). Như chúng ta đã thấy ở Chương 10 và Chương 11, xử lý theo lô và xử lý luồng có rất nhiều nguyên lý chung, và điểm khác biệt cơ bản nhất là bộ xử lý luồng hoạt động trên các tập dữ liệu không giới hạn (unbounded) trong khi đầu vào của tiến trình theo lô có kích thước hữu hạn đã biết trước. Cũng có nhiều khác biệt chi tiết trong cách triển khai các công cụ xử lý, nhưng những ranh giới này đang bắt đầu mờ đi. Spark thực hiện xử lý luồng trên nền một công cụ xử lý theo lô bằng cách chia luồng thành các lô siêu nhỏ (microbatches), trong khi Apache Flink thực hiện xử lý theo lô trên nền một công cụ xử lý luồng [5]. Về nguyên tắc, loại xử lý này có thể được mô phỏng trên nền loại kia, mặc dù các đặc tính hiệu năng khác nhau: ví dụ, chia lô siêu nhỏ có thể cho hiệu năng kém trên các cửa sổ nhảy (hopping windows) hoặc cửa sổ trượt (sliding windows) [6].

#### Duy trì trạng thái dẫn xuất

Xử lý theo lô mang đậm sắc thái lập trình hàm (functional) (ngay cả khi mã nguồn không được viết bằng ngôn ngữ lập trình hàm): nó khuyến khích các hàm thuần túy, tất định có đầu ra chỉ phụ thuộc vào đầu vào và không có tác dụng phụ nào ngoài các đầu ra tường minh, coi đầu vào là bất biến (immutable) và đầu ra là chỉ thêm vào cuối (append-only). Xử lý luồng cũng tương tự, nhưng mở rộng các toán tử (operators) để cho phép trạng thái được quản lý và có khả năng chịu lỗi (xem "Rebuilding state after a failure" ở trang 478).

Nguyên lý về các hàm tất định với đầu vào và đầu ra được xác định rõ ràng không chỉ tốt cho khả năng chịu lỗi (xem "Idempotence" ở trang 478), mà còn đơn giản hóa việc lập luận về các luồng dữ liệu trong một tổ chức [7]. Bất kể dữ liệu dẫn xuất là chỉ mục tìm kiếm, mô hình thống kê hay bộ nhớ đệm, việc tư duy theo hướng các đường ống dữ liệu (data pipelines) dẫn xuất thứ này từ thứ khác — đẩy các thay đổi trạng thái trong một hệ thống đi qua mã ứng dụng hàm và áp dụng các hiệu ứng lên các hệ thống dẫn xuất — là rất hữu ích.

Về nguyên tắc, các hệ thống dữ liệu dẫn xuất có thể được duy trì một cách đồng bộ, giống như cách cơ sở dữ liệu quan hệ cập nhật đồng bộ các chỉ mục phụ (secondary indexes) trong cùng một giao dịch với thao tác ghi vào bảng đang được lập chỉ mục. Tuy nhiên, tính bất đồng bộ mới là thứ giúp các hệ thống dựa trên nhật ký sự kiện trở nên vững chắc: nó cho phép cô lập lỗi ở một phần của hệ thống tại chỗ, trong khi các giao dịch phân tán sẽ hủy bỏ toàn bộ nếu bất kỳ một bên tham gia nào gặp sự cố, nên chúng có xu hướng khuếch đại lỗi bằng cách lan truyền chúng sang phần còn lại của hệ thống (xem "Limitations of distributed transactions" ở trang 363).

Chúng ta đã thấy trong "Partitioning and Secondary Indexes" ở trang 206 rằng các chỉ mục phụ thường vượt qua ranh giới phân vùng. Một hệ thống phân vùng có chỉ mục phụ hoặc cần gửi thao tác ghi tới nhiều phân vùng (nếu chỉ mục phân vùng theo từ khóa — term-partitioned) hoặc gửi thao tác đọc tới tất cả các phân vùng (nếu chỉ mục phân vùng theo tài liệu — document-partitioned). Giao tiếp liên phân vùng như vậy cũng đạt độ tin cậy và khả năng mở rộng tốt nhất nếu chỉ mục được duy trì một cách bất đồng bộ [8] (xem thêm "Xử lý dữ liệu đa phân vùng" ở trang 514).

#### Xử lý lại dữ liệu cho quá trình tiến hóa ứng dụng

Khi duy trì dữ liệu dẫn xuất, cả xử lý theo lô và xử lý luồng đều hữu ích. Xử lý luồng cho phép các thay đổi ở đầu vào được phản ánh vào các khung nhìn dẫn xuất với độ trễ thấp, trong khi xử lý theo lô cho phép xử lý lại (reprocess) lượng lớn dữ liệu lịch sử đã tích lũy để dẫn xuất ra các khung nhìn mới trên một tập dữ liệu hiện có.

Đặc biệt, việc xử lý lại dữ liệu hiện có cung cấp một cơ chế tốt để bảo trì hệ thống, giúp hệ thống tiến hóa để hỗ trợ các tính năng mới và các yêu cầu thay đổi (xem Chương 4). Nếu không xử lý lại, quá trình tiến hóa lược đồ (schema evolution) bị giới hạn ở những thay đổi đơn giản như thêm một trường tùy chọn mới vào bản ghi, hoặc thêm một loại bản ghi mới. Điều này đúng trong cả ngữ cảnh lược đồ khi ghi (schema-on-write) lẫn lược đồ khi đọc (schema-on-read) (xem "Schema flexibility in the document model" ở trang 39). Mặt khác, với việc xử lý lại, bạn có thể tái cấu trúc một tập dữ liệu sang một mô hình hoàn toàn khác để phục vụ tốt hơn các yêu cầu mới.

> **Di trú lược đồ trên đường sắt (Schema Migrations on Railways)**
>
> Các cuộc "di trú lược đồ" quy mô lớn cũng xảy ra trong các hệ thống phi máy tính. Chẳng hạn, vào những ngày đầu xây dựng đường sắt ở Anh thế kỷ 19, có nhiều tiêu chuẩn cạnh tranh nhau về khổ đường ray (khoảng cách giữa hai thanh ray). Các đoàn tàu được chế tạo cho khổ đường này không thể chạy trên đường ray của khổ đường khác, điều này hạn chế khả năng kết nối trong mạng lưới tàu hỏa [9].
>
> Sau khi một khổ đường tiêu chuẩn duy nhất cuối cùng được quyết định vào năm 1846, các tuyến đường ray có khổ khác phải được chuyển đổi — nhưng làm thế nào để thực hiện việc này mà không phải đóng cửa tuyến tàu trong nhiều tháng hoặc nhiều năm?
>
> Giải pháp là trước tiên chuyển đổi đường ray sang *khổ kép* (dual gauge hoặc mixed gauge) bằng cách lắp thêm một thanh ray thứ ba. Việc chuyển đổi này có thể thực hiện dần dần, và khi hoàn tất, các đoàn tàu thuộc cả hai khổ đều có thể chạy trên tuyến đó, sử dụng hai trong số ba thanh ray. Cuối cùng, một khi tất cả các đoàn tàu đã được chuyển sang khổ tiêu chuẩn, thanh ray dành cho khổ phi tiêu chuẩn có thể được tháo bỏ.
>
> Việc "xử lý lại" các đường ray hiện có theo cách này, và cho phép phiên bản cũ và mới cùng tồn tại song song, giúp có thể thay đổi khổ đường dần dần trong suốt nhiều năm. Tuy nhiên, đó vẫn là một công việc tốn kém, đó là lý do tại sao các khổ đường phi tiêu chuẩn vẫn còn tồn tại đến ngày nay. Ví dụ, hệ thống tàu BART ở Vùng Vịnh San Francisco sử dụng một khổ đường khác với phần lớn nước Mỹ.

Các khung nhìn dẫn xuất cho phép tiến hóa dần dần. Nếu muốn tái cấu trúc một tập dữ liệu, bạn không cần phải thực hiện việc di trú như một cú chuyển đổi đột ngột. Thay vào đó, bạn có thể duy trì lược đồ cũ và lược đồ mới song song nhau như hai khung nhìn được dẫn xuất độc lập từ cùng một dữ liệu nền tảng. Sau đó, bạn có thể bắt đầu chuyển một lượng nhỏ người dùng sang khung nhìn mới để kiểm tra hiệu năng và phát hiện lỗi, trong khi phần lớn người dùng vẫn tiếp tục được định tuyến đến khung nhìn cũ. Dần dần, bạn có thể tăng tỷ lệ người dùng truy cập khung nhìn mới, và cuối cùng có thể loại bỏ khung nhìn cũ [10].

Vẻ đẹp của quá trình di trú dần dần như vậy là mọi giai đoạn của tiến trình đều dễ dàng đảo ngược nếu có sự cố xảy ra: bạn luôn có một hệ thống đang hoạt động để quay lui về. Bằng cách giảm thiểu rủi ro gây ra thiệt hại không thể đảo ngược, bạn có thể tự tin hơn khi tiến về phía trước, và do đó cải tiến hệ thống của mình nhanh hơn [11].

#### Kiến trúc Lambda (The lambda architecture)

Nếu xử lý theo lô được dùng để xử lý lại dữ liệu lịch sử, và xử lý luồng được dùng để xử lý các cập nhật gần đây, vậy làm thế nào để kết hợp cả hai? *Kiến trúc Lambda* (lambda architecture) [12] là một đề xuất trong lĩnh vực này đã thu hút nhiều sự chú ý.

Ý tưởng cốt lõi của kiến trúc Lambda là dữ liệu đầu vào nên được ghi lại bằng cách nối thêm các sự kiện bất biến vào một tập dữ liệu luôn tăng trưởng, tương tự như event sourcing (xem "Event Sourcing" ở trang 457). Từ các sự kiện này, các khung nhìn tối ưu cho việc đọc được dẫn xuất ra. Kiến trúc Lambda đề xuất chạy song song hai hệ thống khác nhau: một hệ thống xử lý theo lô như Hadoop MapReduce, và một hệ thống xử lý luồng riêng biệt như Storm.

Trong cách tiếp cận Lambda, bộ xử lý luồng tiêu thụ các sự kiện và nhanh chóng tạo ra một bản cập nhật xấp xỉ cho khung nhìn; bộ xử lý theo lô sau đó tiêu thụ cùng tập hợp sự kiện đó và tạo ra một phiên bản chính xác của khung nhìn dẫn xuất. Lý giải đằng sau thiết kế này là xử lý theo lô đơn giản hơn và do đó ít lỗi hơn, trong khi bộ xử lý luồng được cho là kém tin cậy hơn và khó đạt khả năng chịu lỗi hơn (xem "Fault Tolerance" ở trang 476). Hơn nữa, tiến trình luồng có thể dùng các thuật toán xấp xỉ nhanh trong khi tiến trình theo lô dùng các thuật toán chính xác nhưng chậm hơn.

Kiến trúc Lambda là một ý tưởng có tầm ảnh hưởng lớn, giúp định hình thiết kế các hệ thống dữ liệu theo hướng tốt hơn, đặc biệt bằng cách phổ biến nguyên lý dẫn xuất các khung nhìn trên các luồng sự kiện bất biến và xử lý lại sự kiện khi cần. Tuy nhiên, tôi cũng cho rằng nó có một số vấn đề thực tế:

- Phải duy trì cùng một logic để chạy trên cả khung xử lý theo lô và khung xử lý luồng là một nỗ lực bổ sung đáng kể. Mặc dù các thư viện như Summingbird [13] cung cấp một lớp trừu tượng cho các phép tính có thể chạy trong cả ngữ cảnh theo lô lẫn theo luồng, sự phức tạp vận hành khi gỡ lỗi, tinh chỉnh và bảo trì hai hệ thống khác nhau vẫn còn nguyên đó [14].
- Vì đường ống luồng và đường ống theo lô tạo ra các đầu ra riêng biệt, chúng cần được hợp nhất lại để phản hồi yêu cầu của người dùng. Việc hợp nhất này khá dễ nếu phép tính là một phép tổng hợp đơn giản trên cửa sổ lật (tumbling window), nhưng nó trở nên khó khăn hơn đáng kể nếu khung nhìn được dẫn xuất bằng các phép toán phức tạp hơn như kết nối (join) và phiên hóa (sessionization), hoặc nếu đầu ra không phải là chuỗi thời gian (time series).
- Mặc dù việc có khả năng xử lý lại toàn bộ tập dữ liệu lịch sử rất tuyệt vời, nhưng làm điều đó thường xuyên sẽ rất tốn kém trên các tập dữ liệu lớn. Do đó, đường ống theo lô thường cần được thiết lập để xử lý các lô tăng dần (ví dụ: dữ liệu của một giờ vào cuối mỗi giờ) thay vì xử lý lại toàn bộ. Điều này làm nảy sinh các vấn đề đã thảo luận trong "Reasoning About Time" ở trang 468, chẳng hạn như xử lý các sự kiện đến muộn (stragglers) và xử lý các cửa sổ cắt ngang ranh giới giữa các lô. Việc chia nhỏ dần một phép tính theo lô làm tăng độ phức tạp, khiến nó trở nên giống với tầng luồng hơn — điều đi ngược lại mục tiêu giữ cho tầng theo lô đơn giản nhất có thể.

#### Hợp nhất xử lý theo lô và xử lý luồng

Các công trình gần đây hơn đã cho phép tận hưởng lợi ích của kiến trúc Lambda mà không gặp phải nhược điểm của nó, bằng cách cho phép cả tính toán theo lô (xử lý lại dữ liệu lịch sử) và tính toán theo luồng (xử lý sự kiện khi chúng đến) được triển khai trong *cùng một hệ thống* [15].

Việc hợp nhất xử lý theo lô và xử lý luồng trong một hệ thống đòi hỏi các tính năng sau, vốn đang ngày càng trở nên phổ biến rộng rãi:

- Khả năng phát lại (replay) các sự kiện lịch sử thông qua chính công cụ xử lý đang đảm nhận luồng các sự kiện gần đây. Ví dụ, các trình môi giới thông điệp dựa trên nhật ký (log-based message brokers) có khả năng phát lại thông điệp (xem "Replaying old messages" ở trang 451), và một số bộ xử lý luồng có thể đọc đầu vào từ một hệ thống tệp phân tán như HDFS.
- Ngữ nghĩa đúng một lần (exactly-once semantics) cho bộ xử lý luồng — nghĩa là đảm bảo đầu ra giống như thể không có lỗi nào xảy ra, ngay cả khi thực tế đã có lỗi xảy ra (xem "Fault Tolerance" ở trang 476). Giống như xử lý theo lô, điều này đòi hỏi phải loại bỏ đầu ra dở dang của bất kỳ tác vụ nào bị lỗi.
- Các công cụ để chia cửa sổ theo *thời gian sự kiện* (event time), chứ không phải theo thời gian xử lý (processing time), vì thời gian xử lý là vô nghĩa khi xử lý lại các sự kiện lịch sử (xem "Reasoning About Time" ở trang 468). Chẳng hạn, Apache Beam cung cấp một API để biểu diễn các phép tính như vậy, sau đó có thể chạy bằng Apache Flink hoặc Google Cloud Dataflow.

---

## Tách rời cơ sở dữ liệu (Unbundling Databases)

Ở mức độ trừu tượng nhất, cơ sở dữ liệu, Hadoop và hệ điều hành đều thực hiện cùng một chức năng: chúng lưu trữ một số dữ liệu, và cho phép bạn xử lý cũng như truy vấn dữ liệu đó [16]. Cơ sở dữ liệu lưu trữ dữ liệu trong các bản ghi thuộc một mô hình dữ liệu nào đó (các hàng trong bảng, tài liệu, đỉnh trong đồ thị, v.v.) trong khi hệ thống tệp của hệ điều hành lưu trữ dữ liệu trong các tệp — nhưng về cốt lõi, cả hai đều là hệ thống "quản lý thông tin" [17]. Như chúng ta đã thấy ở Chương 10, hệ sinh thái Hadoop phần nào giống như một phiên bản phân tán của Unix.

Tất nhiên, có nhiều khác biệt thực tế. Ví dụ, nhiều hệ thống tệp không xử lý tốt một thư mục chứa 10 triệu tệp nhỏ, trong khi một cơ sở dữ liệu chứa 10 triệu bản ghi nhỏ là chuyện hoàn toàn bình thường và không có gì đáng kể. Tuy nhiên, những điểm tương đồng và khác biệt giữa hệ điều hành và cơ sở dữ liệu rất đáng để khám phá.

Unix và cơ sở dữ liệu quan hệ đã tiếp cận bài toán quản lý thông tin với những triết lý rất khác nhau. Unix xem mục đích của mình là cung cấp cho lập trình viên một lớp trừu tượng phần cứng hợp lý nhưng ở mức khá thấp, trong khi cơ sở dữ liệu quan hệ muốn mang lại cho lập trình viên ứng dụng một lớp trừu tượng cấp cao giúp che giấu sự phức tạp của cấu trúc dữ liệu trên đĩa, xử lý đồng thời (concurrency), phục hồi sau sự cố, v.v. Unix phát triển đường ống (pipes) và các tệp chỉ là chuỗi byte, trong khi cơ sở dữ liệu phát triển SQL và giao dịch (transactions).

Cách tiếp cận nào tốt hơn? Tất nhiên, điều đó phụ thuộc vào bạn muốn gì. Unix "đơn giản hơn" theo nghĩa nó là một lớp bọc khá mỏng quanh tài nguyên phần cứng; cơ sở dữ liệu quan hệ "đơn giản hơn" theo nghĩa một câu truy vấn khai báo (declarative query) ngắn gọn có thể khai thác cả một hạ tầng mạnh mẽ (tối ưu hóa truy vấn, chỉ mục, phương pháp kết nối, kiểm soát đồng thời, nhân bản, v.v.) mà người viết truy vấn không cần phải hiểu chi tiết cài đặt.

Sự giằng co giữa hai triết lý này đã kéo dài hàng thập kỷ (cả Unix và mô hình quan hệ đều xuất hiện vào đầu thập niên 1970) và vẫn chưa ngã ngũ. Chẳng hạn, tôi diễn giải phong trào NoSQL là muốn áp dụng cách tiếp cận kiểu Unix với các lớp trừu tượng cấp thấp vào lĩnh vực lưu trữ dữ liệu OLTP phân tán. Trong phần này, tôi sẽ cố gắng dung hòa hai triết lý đó, với hy vọng chúng ta có thể kết hợp những tinh hoa của cả hai thế giới.

### Kết hợp các công nghệ lưu trữ dữ liệu

Trong suốt cuốn sách này, chúng ta đã thảo luận nhiều tính năng do cơ sở dữ liệu cung cấp và cách chúng hoạt động, bao gồm:

- Chỉ mục phụ (secondary indexes), cho phép bạn tìm kiếm bản ghi hiệu quả dựa trên giá trị của một trường (xem "Other Indexing Structures" ở trang 85).
- Khung nhìn cụ thể hóa (materialized views), là một dạng bộ nhớ đệm tính toán trước cho kết quả truy vấn (xem "Aggregation: Data Cubes and Materialized Views" ở trang 101).
- Nhật ký nhân bản (replication logs), giúp giữ cho các bản sao dữ liệu trên những nút khác luôn được cập nhật (xem "Implementation of Replication Logs" ở trang 158).
- Chỉ mục tìm kiếm toàn văn, cho phép tìm kiếm từ khóa trong văn bản (xem "Full-text search and fuzzy indexes" ở trang 88) và được tích hợp sẵn trong một số cơ sở dữ liệu quan hệ [1].

Ở Chương 10 và Chương 11, những chủ đề tương tự cũng xuất hiện. Chúng ta đã nói về việc xây dựng chỉ mục tìm kiếm toàn văn (xem "The Output of Batch Workflows" ở trang 411), về bảo trì khung nhìn cụ thể hóa (xem "Maintaining materialized views" ở trang 467), và về nhân bản thay đổi từ cơ sở dữ liệu sang các hệ thống dữ liệu dẫn xuất (xem "Change Data Capture" ở trang 454). Dường như có sự tương đồng giữa các tính năng được tích hợp sẵn trong cơ sở dữ liệu với các hệ thống dữ liệu dẫn xuất mà mọi người đang xây dựng bằng bộ xử lý theo lô và bộ xử lý luồng.

#### Tạo một chỉ mục

Hãy nghĩ về những gì xảy ra khi bạn chạy `CREATE INDEX` để tạo một chỉ mục mới trong cơ sở dữ liệu quan hệ. Cơ sở dữ liệu phải quét qua một ảnh chụp nhanh nhất quán (consistent snapshot) của bảng, trích ra tất cả các giá trị trường đang được lập chỉ mục, sắp xếp chúng và ghi chỉ mục ra đĩa. Sau đó, nó phải xử lý phần tồn đọng các thao tác ghi đã được thực hiện kể từ khi ảnh chụp nhanh nhất quán được lấy (giả sử bảng không bị khóa trong lúc tạo chỉ mục, để các thao tác ghi vẫn có thể tiếp tục). Một khi hoàn tất, cơ sở dữ liệu phải tiếp tục cập nhật chỉ mục bất cứ khi nào có giao dịch ghi vào bảng.

Quá trình này giống một cách đáng kinh ngạc với việc thiết lập một bản sao phụ mới (follower replica) (xem "Setting Up New Followers" ở trang 155), và cũng rất giống với việc khởi tạo thu thập dữ liệu thay đổi (CDC) trong một hệ thống luồng (xem "Initial snapshot" ở trang 455). Bất cứ khi nào bạn chạy `CREATE INDEX`, cơ sở dữ liệu về cơ bản đang xử lý lại tập dữ liệu hiện có (như đã thảo luận trong "Xử lý lại dữ liệu cho quá trình tiến hóa ứng dụng" ở trang 496) và dẫn xuất chỉ mục như một khung nhìn mới trên dữ liệu hiện có. Dữ liệu hiện có có thể là một ảnh chụp nhanh trạng thái thay vì một nhật ký ghi lại mọi thay đổi từng xảy ra, nhưng hai thứ này có liên hệ mật thiết với nhau (xem "State, Streams, and Immutability" ở trang 459).

#### Siêu cơ sở dữ liệu của mọi thứ

Dưới góc nhìn này, tôi nghĩ rằng luồng dữ liệu xuyên suốt toàn bộ một tổ chức bắt đầu trông giống như một cơ sở dữ liệu khổng lồ [7]. Bất cứ khi nào một tiến trình theo lô, theo luồng hoặc ETL vận chuyển dữ liệu từ nơi này và dạng này sang nơi khác và dạng khác, nó đang hành xử giống như phân hệ cơ sở dữ liệu giữ cho các chỉ mục hoặc khung nhìn cụ thể hóa luôn cập nhật.

Nhìn theo cách này, các bộ xử lý theo lô và theo luồng giống như những bản cài đặt tinh vi của trigger, thủ tục lưu trữ (stored procedures) và các trình bảo trì khung nhìn cụ thể hóa. Các hệ thống dữ liệu dẫn xuất mà chúng duy trì giống như các loại chỉ mục khác nhau. Chẳng hạn, một cơ sở dữ liệu quan hệ có thể hỗ trợ chỉ mục B-tree, chỉ mục băm (hash indexes), chỉ mục không gian (xem "Multicolumn indexes" ở trang 87) và các loại chỉ mục khác. Trong kiến trúc mới nổi của các hệ thống dữ liệu dẫn xuất, thay vì triển khai những tiện ích đó như các tính năng của một sản phẩm cơ sở dữ liệu tích hợp duy nhất, chúng được cung cấp bởi nhiều phần mềm khác nhau, chạy trên các máy khác nhau, được quản trị bởi các đội ngũ khác nhau.

Những phát triển này sẽ đưa chúng ta đến đâu trong tương lai? Nếu chúng ta xuất phát từ tiền đề rằng không có một mô hình dữ liệu hay định dạng lưu trữ duy nhất nào phù hợp cho mọi mẫu hình truy cập, tôi suy đoán rằng có hai hướng đi mà qua đó các công cụ lưu trữ và xử lý khác nhau vẫn có thể được kết hợp thành một hệ thống gắn kết:

*Cơ sở dữ liệu liên hợp (Federated databases): hợp nhất thao tác đọc*
: Có thể cung cấp một giao diện truy vấn thống nhất cho nhiều loại công cụ lưu trữ và phương thức xử lý nền tảng khác nhau — một cách tiếp cận được gọi là *cơ sở dữ liệu liên hợp* (federated database) hoặc *polystore* [18, 19]. Ví dụ, tính năng foreign data wrapper của PostgreSQL phù hợp với mẫu hình này [20]. Các ứng dụng cần một mô hình dữ liệu hoặc giao diện truy vấn chuyên biệt vẫn có thể truy cập trực tiếp vào các công cụ lưu trữ nền tảng, trong khi những người dùng muốn kết hợp dữ liệu từ các nơi rời rạc có thể làm điều đó dễ dàng thông qua giao diện liên hợp. Một giao diện truy vấn liên hợp đi theo truyền thống quan hệ về một hệ thống tích hợp duy nhất với ngôn ngữ truy vấn cấp cao và ngữ nghĩa tao nhã, nhưng có phần cài đặt phức tạp.

*Cơ sở dữ liệu tách rời (Unbundled databases): hợp nhất thao tác ghi*
: Trong khi liên hợp giải quyết việc truy vấn chỉ đọc trên nhiều hệ thống khác nhau, nó không có câu trả lời tốt cho việc đồng bộ hóa các thao tác ghi trên những hệ thống đó. Chúng ta đã nói rằng trong phạm vi một cơ sở dữ liệu đơn lẻ, tạo một chỉ mục nhất quán là một tính năng có sẵn. Khi kết hợp nhiều hệ thống lưu trữ, chúng ta cũng cần đảm bảo rằng mọi thay đổi dữ liệu đều đến đúng tất cả các nơi cần đến, ngay cả khi có lỗi xảy ra. Việc làm cho các hệ thống lưu trữ dễ dàng ghép nối với nhau một cách đáng tin cậy (ví dụ thông qua CDC và nhật ký sự kiện) giống như *tách rời* (unbundling) các tính năng bảo trì chỉ mục của cơ sở dữ liệu theo cách có thể đồng bộ hóa thao tác ghi giữa các công nghệ rời rạc [7, 21]. Cách tiếp cận tách rời đi theo truyền thống Unix gồm các công cụ nhỏ làm tốt một việc duy nhất [22], giao tiếp qua một API cấp thấp đồng nhất (đường ống), và có thể được kết hợp bằng một ngôn ngữ cấp cao hơn (shell) [16].

#### Làm cho việc tách rời vận hành hiệu quả

Liên hợp và tách rời là hai mặt của cùng một đồng xu: kết hợp một hệ thống đáng tin cậy, có khả năng mở rộng và dễ bảo trì từ các thành phần đa dạng. Truy vấn chỉ đọc liên hợp đòi hỏi ánh xạ từ mô hình dữ liệu này sang mô hình dữ liệu khác, việc này cần chút suy nghĩ nhưng rốt cuộc là một bài toán khá dễ quản lý. Tôi cho rằng việc giữ cho các thao tác ghi vào nhiều hệ thống lưu trữ luôn đồng bộ là bài toán kỹ thuật khó hơn, nên tôi sẽ tập trung vào nó.

Cách tiếp cận truyền thống để đồng bộ hóa thao tác ghi đòi hỏi giao dịch phân tán qua các hệ thống lưu trữ không đồng nhất [18], điều mà tôi nghĩ là giải pháp sai lầm (xem "Dữ liệu dẫn xuất so với giao dịch phân tán" ở trang 492). Các giao dịch bên trong một hệ thống lưu trữ hoặc hệ thống xử lý luồng đơn lẻ thì khả thi, nhưng khi dữ liệu vượt qua ranh giới giữa các công nghệ khác nhau, tôi tin rằng một nhật ký sự kiện bất đồng bộ với các thao tác ghi lũy đẳng là một cách tiếp cận vững chắc và thực tế hơn nhiều.

Ví dụ, giao dịch phân tán được sử dụng bên trong một số bộ xử lý luồng để đạt ngữ nghĩa đúng một lần (xem "Atomic commit revisited" ở trang 477), và điều này có thể hoạt động khá tốt. Tuy nhiên, khi một giao dịch cần liên quan đến các hệ thống được viết bởi những nhóm người khác nhau (ví dụ khi dữ liệu được ghi từ một bộ xử lý luồng vào một kho khóa-giá trị phân tán hoặc chỉ mục tìm kiếm), việc thiếu một giao thức giao dịch được chuẩn hóa khiến việc tích hợp khó khăn hơn nhiều. Một nhật ký sự kiện có thứ tự với các bên tiêu thụ lũy đẳng (idempotent consumers) (xem "Idempotence" ở trang 478) là một lớp trừu tượng đơn giản hơn nhiều, và do đó khả thi hơn nhiều để triển khai qua các hệ thống không đồng nhất [7].

Ưu điểm lớn của tích hợp dựa trên nhật ký là *sự liên kết lỏng* (loose coupling) giữa các thành phần khác nhau, thể hiện theo hai cách:

1. Ở cấp độ *hệ thống*, các luồng sự kiện bất đồng bộ giúp toàn bộ hệ thống vững chắc hơn trước sự cố ngừng hoạt động hoặc suy giảm hiệu năng của từng thành phần riêng lẻ. Nếu một bên tiêu thụ chạy chậm hoặc gặp lỗi, nhật ký sự kiện có thể đệm các thông điệp (xem "Disk space usage" ở trang 450), cho phép bên sản xuất và các bên tiêu thụ khác tiếp tục chạy bình thường mà không bị ảnh hưởng. Bên tiêu thụ bị lỗi có thể đuổi kịp khi được sửa, nên nó không bỏ lỡ dữ liệu nào, và lỗi được cô lập. Ngược lại, tương tác đồng bộ của các giao dịch phân tán có xu hướng làm leo thang các lỗi cục bộ thành sự cố diện rộng (xem "Limitations of distributed transactions" ở trang 363).
2. Ở cấp độ *con người*, việc tách rời các hệ thống dữ liệu cho phép các thành phần phần mềm và dịch vụ khác nhau được phát triển, cải tiến và bảo trì độc lập với nhau bởi các đội ngũ khác nhau. Sự chuyên môn hóa cho phép mỗi đội tập trung làm tốt một việc, với các giao diện được định nghĩa rõ ràng tới hệ thống của các đội khác. Nhật ký sự kiện cung cấp một giao diện đủ mạnh để nắm bắt các tính chất nhất quán khá chặt chẽ (nhờ tính bền vững và thứ tự của các sự kiện), nhưng cũng đủ tổng quát để áp dụng cho hầu hết mọi loại dữ liệu.

#### Hệ thống tách rời so với hệ thống tích hợp

Nếu việc tách rời thực sự trở thành xu hướng của tương lai, nó sẽ không thay thế cơ sở dữ liệu ở dạng hiện tại — chúng vẫn sẽ cần thiết hơn bao giờ hết. Cơ sở dữ liệu vẫn được yêu cầu để duy trì trạng thái trong các bộ xử lý luồng, và để phục vụ các truy vấn đối với đầu ra của bộ xử lý theo lô và theo luồng (xem "The Output of Batch Workflows" ở trang 411 và "Processing Streams" ở trang 464). Các công cụ truy vấn chuyên biệt sẽ tiếp tục giữ vai trò quan trọng cho các tải công việc cụ thể: ví dụ, các công cụ truy vấn trong kho dữ liệu MPP được tối ưu cho các truy vấn phân tích thăm dò và xử lý loại tải công việc này rất tốt (xem "Comparing Hadoop to Distributed Databases" ở trang 414).

Sự phức tạp khi vận hành nhiều phần hạ tầng khác nhau có thể là một vấn đề: mỗi phần mềm đều có đường cong học tập, vấn đề cấu hình và những đặc thù vận hành riêng, nên đáng để triển khai càng ít thành phần chuyển động càng tốt. Một sản phẩm phần mềm tích hợp duy nhất cũng có thể đạt hiệu năng tốt hơn và dễ dự đoán hơn đối với các loại tải công việc mà nó được thiết kế để phục vụ, so với một hệ thống gồm nhiều công cụ mà bạn tự kết hợp bằng mã ứng dụng [23]. Như tôi đã nói trong Lời nói đầu, việc xây dựng cho quy mô mà bạn không cần tới là sự lãng phí công sức và có thể khóa chặt bạn vào một thiết kế thiếu linh hoạt. Thực chất, đó là một dạng tối ưu hóa sớm (premature optimization).

Mục tiêu của tách rời không phải là cạnh tranh với từng cơ sở dữ liệu riêng lẻ về mặt hiệu năng cho các tải công việc cụ thể; mục tiêu là cho phép bạn kết hợp nhiều cơ sở dữ liệu khác nhau để đạt hiệu năng tốt cho một phạm vi tải công việc rộng hơn nhiều so với những gì một phần mềm đơn lẻ có thể làm được. Đó là về bề rộng, chứ không phải bề sâu — cùng tinh thần với sự đa dạng của các mô hình lưu trữ và xử lý mà chúng ta đã thảo luận trong "Comparing Hadoop to Distributed Databases" ở trang 414. Do đó, nếu có một công nghệ duy nhất làm được mọi thứ bạn cần, nhiều khả năng bạn nên dùng sản phẩm đó thay vì cố tự triển khai lại từ các thành phần cấp thấp hơn. Những lợi thế của việc tách rời và kết hợp chỉ phát huy tác dụng khi không có phần mềm đơn lẻ nào đáp ứng được mọi yêu cầu của bạn.

#### Điều gì còn thiếu?

Các công cụ để kết hợp các hệ thống dữ liệu đang ngày càng tốt hơn, nhưng tôi nghĩ còn thiếu một mảnh ghép lớn: chúng ta vẫn chưa có thứ tương đương với Unix shell cho cơ sở dữ liệu tách rời (tức là một ngôn ngữ cấp cao để kết hợp các hệ thống lưu trữ và xử lý một cách đơn giản và mang tính khai báo).

Ví dụ, tôi sẽ rất thích nếu chúng ta có thể chỉ cần khai báo `mysql | elasticsearch`, tương tự như đường ống Unix [22], thứ sẽ đóng vai trò tương đương với `CREATE INDEX` trong mô hình tách rời: nó sẽ lấy toàn bộ tài liệu trong một cơ sở dữ liệu MySQL và lập chỉ mục chúng trong một cụm Elasticsearch. Sau đó, nó sẽ liên tục thu thập mọi thay đổi được thực hiện trên cơ sở dữ liệu và tự động áp dụng chúng vào chỉ mục tìm kiếm, mà chúng ta không cần phải viết mã ứng dụng tùy chỉnh. Loại tích hợp này nên khả thi với hầu hết mọi loại hệ thống lưu trữ hoặc lập chỉ mục.

Tương tự, sẽ thật tuyệt nếu có thể tính toán trước và cập nhật bộ nhớ đệm dễ dàng hơn. Hãy nhớ lại rằng một khung nhìn cụ thể hóa về bản chất là một bộ nhớ đệm được tính toán trước, vì vậy bạn có thể hình dung việc tạo một bộ nhớ đệm bằng cách đặc tả khai báo các khung nhìn cụ thể hóa cho các truy vấn phức tạp, bao gồm cả truy vấn đệ quy trên đồ thị (xem "Graph-Like Data Models" ở trang 49) và logic ứng dụng. Đang có những nghiên cứu giai đoạn đầu thú vị trong lĩnh vực này, chẳng hạn như *differential dataflow* [24, 25], và tôi hy vọng những ý tưởng này sẽ sớm bước vào các hệ thống sản xuất thực tế.

### Thiết kế ứng dụng xoay quanh luồng dữ liệu

Cách tiếp cận tách rời cơ sở dữ liệu bằng cách kết hợp các hệ thống lưu trữ và xử lý chuyên biệt với mã ứng dụng cũng đang dần được biết đến với tên gọi cách tiếp cận "lộn ngược cơ sở dữ liệu" (database inside-out) [26], theo tựa đề một bài nói chuyện hội nghị của tôi vào năm 2014 [27]. Tuy nhiên, gọi đó là một "kiến trúc mới" thì quá khoa trương. Tôi xem nó như một mẫu hình thiết kế, một điểm khởi đầu cho thảo luận, và chúng ta đặt cho nó một cái tên đơn giản chỉ để có thể trao đổi về nó thuận tiện hơn.

Những ý tưởng này không phải của riêng tôi; chúng chỉ là sự tổng hòa từ ý tưởng của nhiều người khác mà tôi nghĩ chúng ta nên học hỏi. Đặc biệt, có rất nhiều điểm giao thoa với các ngôn ngữ luồng dữ liệu (dataflow languages) như Oz [28] và Juttle [29], các ngôn ngữ lập trình phản ứng hàm (functional reactive programming - FRP) như Elm [30, 31], và các ngôn ngữ lập trình logic như Bloom [32]. Thuật ngữ *unbundling* (tách rời) trong ngữ cảnh này được Jay Kreps đề xuất [7].

Ngay cả bảng tính (spreadsheets) cũng có khả năng lập trình luồng dữ liệu vượt xa hầu hết các ngôn ngữ lập trình phổ thông [33]. Trong một bảng tính, bạn có thể đặt một công thức vào một ô (ví dụ, tổng của các ô trong một cột khác), và bất cứ khi nào bất kỳ đầu vào nào của công thức thay đổi, kết quả của công thức sẽ tự động được tính toán lại. Đây chính xác là điều chúng ta muốn ở cấp độ hệ thống dữ liệu: khi một bản ghi trong cơ sở dữ liệu thay đổi, chúng ta muốn bất kỳ chỉ mục nào cho bản ghi đó được tự động cập nhật, và bất kỳ khung nhìn đệm hay phép tổng hợp nào phụ thuộc vào bản ghi đó đều được tự động làm mới. Bạn không phải bận tâm đến các chi tiết kỹ thuật về cách việc làm mới này diễn ra, mà có thể đơn giản tin tưởng rằng nó hoạt động chính xác. Vì vậy, tôi cho rằng hầu hết các hệ thống dữ liệu vẫn còn điều phải học từ những tính năng mà VisiCalc đã có từ năm 1979 [34].

Điểm khác biệt so với bảng tính là các hệ thống dữ liệu ngày nay cần có khả năng chịu lỗi, khả năng mở rộng và lưu trữ dữ liệu bền vững. Chúng cũng cần có khả năng tích hợp các công nghệ rời rạc được viết bởi nhiều nhóm người khác nhau theo thời gian, và tái sử dụng các thư viện cũng như dịch vụ hiện có: thật phi thực tế khi kỳ vọng mọi phần mềm đều được phát triển bằng một ngôn ngữ, khung làm việc (framework) hay công cụ cụ thể duy nhất. Trong phần này, tôi sẽ mở rộng những ý tưởng này và khám phá một số cách xây dựng ứng dụng xoay quanh ý tưởng về cơ sở dữ liệu tách rời và luồng dữ liệu.

#### Mã ứng dụng như một hàm dẫn xuất

Khi một tập dữ liệu được dẫn xuất từ một tập dữ liệu khác, nó đi qua một dạng hàm biến đổi nào đó. Ví dụ:

- Một chỉ mục phụ là một dạng tập dữ liệu dẫn xuất với hàm biến đổi khá thẳng thắn: với mỗi hàng hoặc tài liệu trong bảng gốc, nó lấy ra các giá trị trong các cột hoặc trường đang được lập chỉ mục, và sắp xếp theo các giá trị đó (giả sử là chỉ mục B-tree hoặc SSTable, vốn được sắp xếp theo khóa, như đã thảo luận ở Chương 3).
- Một chỉ mục tìm kiếm toàn văn được tạo ra bằng cách áp dụng nhiều hàm xử lý ngôn ngữ tự nhiên như nhận diện ngôn ngữ, tách từ (word segmentation), đưa từ về gốc (stemming hoặc lemmatization), sửa lỗi chính tả và nhận diện từ đồng nghĩa, tiếp theo là xây dựng một cấu trúc dữ liệu để tra cứu hiệu quả (như chỉ mục đảo — inverted index).
- Trong một hệ thống học máy, chúng ta có thể coi mô hình được dẫn xuất từ dữ liệu huấn luyện bằng cách áp dụng các hàm trích xuất đặc trưng (feature extraction) và phân tích thống kê khác nhau. Khi mô hình được áp dụng cho dữ liệu đầu vào mới, đầu ra của mô hình được dẫn xuất từ đầu vào và mô hình (và do đó, gián tiếp, từ dữ liệu huấn luyện).
- Một bộ nhớ đệm thường chứa bản tổng hợp dữ liệu ở đúng dạng mà nó sẽ được hiển thị trong giao diện người dùng (UI). Việc nạp dữ liệu vào bộ nhớ đệm do đó đòi hỏi kiến thức về những trường nào được tham chiếu trong UI; những thay đổi trong UI có thể đòi hỏi cập nhật định nghĩa cách nạp bộ nhớ đệm và xây dựng lại bộ nhớ đệm.

Hàm dẫn xuất cho một chỉ mục phụ phổ biến đến mức nó được tích hợp sẵn vào nhiều cơ sở dữ liệu như một tính năng cốt lõi, và bạn có thể gọi nó chỉ bằng cách viết `CREATE INDEX`. Đối với lập chỉ mục toàn văn, các tính năng ngôn ngữ cơ bản cho các ngôn ngữ phổ biến có thể được tích hợp sẵn trong cơ sở dữ liệu, nhưng những tính năng tinh vi hơn thường đòi hỏi tinh chỉnh theo từng miền nghiệp vụ cụ thể. Trong học máy, kỹ nghệ đặc trưng (feature engineering) nổi tiếng là phụ thuộc chặt chẽ vào từng ứng dụng cụ thể, và thường phải kết hợp kiến thức chi tiết về tương tác người dùng và việc triển khai ứng dụng [35].

Khi hàm tạo ra một tập dữ liệu dẫn xuất không phải là một hàm rập khuôn chuẩn mực như tạo chỉ mục phụ, mã nguồn tùy chỉnh là bắt buộc để xử lý các khía cạnh đặc thù của ứng dụng. Và chính phần mã nguồn tùy chỉnh này là nơi nhiều cơ sở dữ liệu gặp khó khăn. Mặc dù các cơ sở dữ liệu quan hệ thường hỗ trợ trigger, thủ tục lưu trữ và hàm do người dùng định nghĩa (user-defined functions), vốn có thể dùng để thực thi mã ứng dụng bên trong cơ sở dữ liệu, nhưng chúng phần nào chỉ là phần bổ sung phụ trong thiết kế cơ sở dữ liệu (xem "Transmitting Event Streams" ở trang 440).

#### Tách biệt mã ứng dụng và trạng thái

Về mặt lý thuyết, cơ sở dữ liệu có thể đóng vai trò là môi trường triển khai cho mã ứng dụng tùy ý, giống như một hệ điều hành. Tuy nhiên, trên thực tế chúng tỏ ra không phù hợp cho mục đích này. Chúng không tương thích tốt với các yêu cầu phát triển ứng dụng hiện đại, như quản lý thư viện phụ thuộc và gói phần mềm, kiểm soát phiên bản, nâng cấp cuốn chiếu (rolling upgrades), khả năng tiến hóa, giám sát, thu thập chỉ số (metrics), gọi tới các dịch vụ mạng và tích hợp với các hệ thống bên ngoài.

Mặt khác, các công cụ triển khai và quản lý cụm như Mesos, YARN, Docker, Kubernetes và các công cụ khác được thiết kế chuyên biệt cho mục đích chạy mã ứng dụng. Bằng cách tập trung làm tốt một việc duy nhất, chúng có thể làm việc đó tốt hơn nhiều so với một cơ sở dữ liệu cung cấp khả năng thực thi hàm do người dùng định nghĩa như một trong rất nhiều tính năng của nó. Tôi nghĩ hợp lý hơn cả là có một số phần của hệ thống chuyên về lưu trữ dữ liệu bền vững, và những phần khác chuyên về chạy mã ứng dụng. Hai phần có thể tương tác với nhau trong khi vẫn giữ được sự độc lập.

Hầu hết các ứng dụng web ngày nay được triển khai dưới dạng các dịch vụ phi trạng thái (stateless services), trong đó bất kỳ yêu cầu nào của người dùng cũng có thể được định tuyến tới bất kỳ máy chủ ứng dụng nào, và máy chủ sẽ quên mọi thứ về yêu cầu đó ngay sau khi gửi phản hồi. Kiểu triển khai này rất tiện lợi, vì các máy chủ có thể được thêm vào hoặc gỡ bỏ tùy ý, nhưng trạng thái phải đi đâu đó: thường là vào một cơ sở dữ liệu. Xu hướng chung là giữ logic ứng dụng phi trạng thái tách biệt khỏi việc quản lý trạng thái (cơ sở dữ liệu): không đặt logic ứng dụng vào cơ sở dữ liệu và không đặt trạng thái bền vững vào ứng dụng [36]. Như mọi người trong cộng đồng lập trình hàm hay đùa: "Chúng tôi tin vào sự tách biệt giữa Church và nhà nước (state)" [37].[^fn1]

Trong mô hình ứng dụng web điển hình này, cơ sở dữ liệu đóng vai trò như một loại biến dùng chung có thể thay đổi (mutable shared variable) được truy cập đồng bộ qua mạng. Ứng dụng có thể đọc và cập nhật biến đó, còn cơ sở dữ liệu lo việc làm cho nó bền vững, cung cấp một mức độ kiểm soát đồng thời và khả năng chịu lỗi nhất định.

Tuy nhiên, trong hầu hết các ngôn ngữ lập trình, bạn không thể đăng ký nhận thông báo khi một biến có thể thay đổi bị thay đổi — bạn chỉ có thể đọc nó định kỳ. Không giống như trong bảng tính, các bên đọc biến không được thông báo nếu giá trị của biến thay đổi. (Bạn có thể tự cài đặt các thông báo như vậy trong mã của mình — đây được gọi là mẫu hình người quan sát, *observer pattern* — nhưng hầu hết các ngôn ngữ không có mẫu hình này như một tính năng tích hợp sẵn.) Các cơ sở dữ liệu đã kế thừa cách tiếp cận thụ động này đối với dữ liệu có thể thay đổi: nếu bạn muốn biết nội dung cơ sở dữ liệu đã thay đổi hay chưa, thường lựa chọn duy nhất của bạn là thăm dò định kỳ (poll — tức là lặp lại truy vấn theo chu kỳ). Việc đăng ký nhận thay đổi mới chỉ bắt đầu xuất hiện như một tính năng (xem "API support for change streams" ở trang 456).

[^fn1]: Giải thích một câu nói đùa hiếm khi làm nó hay hơn, nhưng tôi không muốn ai cảm thấy bị bỏ sót. Ở đây, *Church* ám chỉ nhà toán học Alonzo Church, người đã tạo ra phép tính lambda (lambda calculus), một dạng tính toán sơ khai làm nền tảng cho hầu hết các ngôn ngữ lập trình hàm. Phép tính lambda không có trạng thái khả biến (tức không có biến nào có thể bị ghi đè), nên có thể nói trạng thái khả biến tách biệt khỏi công trình của Church. (Chú thích của tác giả — chơi chữ với cụm "separation of church and state": tách biệt giáo hội và nhà nước.)

#### Luồng dữ liệu: Sự tương tác qua lại giữa thay đổi trạng thái và mã ứng dụng

Tư duy về ứng dụng theo hướng luồng dữ liệu hàm ý việc thương lượng lại mối quan hệ giữa mã ứng dụng và quản lý trạng thái. Thay vì coi cơ sở dữ liệu là một biến thụ động bị ứng dụng thao túng, chúng ta nghĩ nhiều hơn về sự tương tác qua lại và cộng tác giữa trạng thái, các thay đổi trạng thái và đoạn mã xử lý chúng. Mã ứng dụng phản hồi lại các thay đổi trạng thái ở một nơi bằng cách kích hoạt các thay đổi trạng thái ở một nơi khác.

Chúng ta đã thấy mạch tư duy này trong "Databases and Streams" ở trang 451, nơi chúng ta thảo luận việc coi nhật ký thay đổi của cơ sở dữ liệu như một luồng sự kiện mà chúng ta có thể đăng ký theo dõi. Các hệ thống truyền thông điệp như mô hình actor (xem "Message-Passing Dataflow" ở trang 136) cũng có khái niệm phản hồi lại các sự kiện này. Ngay từ thập niên 1980, mô hình không gian bộ (tuple spaces) đã khám phá việc biểu diễn các phép tính phân tán dưới dạng các tiến trình quan sát sự thay đổi trạng thái và phản ứng lại chúng [38, 39]. Như đã thảo luận, những điều tương tự cũng xảy ra bên trong cơ sở dữ liệu khi một trigger được kích hoạt do thay đổi dữ liệu, hoặc khi một chỉ mục phụ được cập nhật để phản ánh thay đổi trong bảng đang được lập chỉ mục.

Tách rời cơ sở dữ liệu đồng nghĩa với việc lấy ý tưởng này và áp dụng nó vào việc tạo ra các tập dữ liệu dẫn xuất bên ngoài cơ sở dữ liệu chính: bộ nhớ đệm, chỉ mục tìm kiếm toàn văn, học máy hoặc các hệ thống phân tích. Chúng ta có thể sử dụng các hệ thống xử lý luồng và truyền thông điệp cho mục đích này. Điều quan trọng cần ghi nhớ là việc duy trì dữ liệu dẫn xuất không giống với việc thực thi tác vụ bất đồng bộ, vốn là mục đích thiết kế truyền thống của các hệ thống truyền thông điệp (xem "Logs compared to traditional messaging" ở trang 448):

- Khi duy trì dữ liệu dẫn xuất, thứ tự của các thay đổi trạng thái thường rất quan trọng (nếu nhiều khung nhìn được dẫn xuất từ một nhật ký sự kiện, chúng cần xử lý các sự kiện theo cùng một thứ tự để duy trì sự nhất quán với nhau). Như đã thảo luận trong "Acknowledgments and redelivery" ở trang 445, nhiều trình môi giới thông điệp (message brokers) không có tính chất này khi gửi lại các thông điệp chưa được xác nhận. Ghi kép (dual writes) cũng bị loại bỏ (xem "Keeping Systems in Sync" ở trang 452).
- Khả năng chịu lỗi là yếu tố then chốt đối với dữ liệu dẫn xuất: chỉ cần mất một thông điệp duy nhất cũng khiến tập dữ liệu dẫn xuất bị lệch vĩnh viễn so với nguồn dữ liệu của nó. Cả việc giao thông điệp lẫn cập nhật trạng thái dẫn xuất đều phải đáng tin cậy. Chẳng hạn, nhiều hệ thống actor mặc định lưu trạng thái actor và thông điệp trong bộ nhớ, nên chúng sẽ bị mất nếu máy chạy actor gặp sự cố.

Thứ tự thông điệp ổn định và xử lý thông điệp chịu lỗi là những đòi hỏi khá khắt khe, nhưng chúng ít tốn kém hơn và vững chắc hơn nhiều về mặt vận hành so với giao dịch phân tán. Các bộ xử lý luồng hiện đại có thể cung cấp các đảm bảo về thứ tự và độ tin cậy này ở quy mô lớn, và chúng cho phép mã ứng dụng chạy dưới dạng các toán tử luồng (stream operators). Đoạn mã ứng dụng này có thể thực hiện việc xử lý tùy ý mà các hàm dẫn xuất tích hợp sẵn trong cơ sở dữ liệu thường không cung cấp. Giống như các công cụ Unix được nối chuỗi bằng đường ống, các toán tử luồng có thể được kết hợp để xây dựng các hệ thống lớn xoay quanh luồng dữ liệu. Mỗi toán tử nhận đầu vào là các luồng thay đổi trạng thái, và tạo ra đầu ra là các luồng thay đổi trạng thái khác.

#### Bộ xử lý luồng và các dịch vụ

Phong cách phát triển ứng dụng đang thịnh hành hiện nay là chia nhỏ chức năng thành một tập hợp các dịch vụ giao tiếp qua các yêu cầu mạng đồng bộ như REST API (xem "Dataflow Through Services: REST and RPC" ở trang 131). Ưu điểm của kiến trúc hướng dịch vụ như vậy so với một ứng dụng nguyên khối (monolithic) duy nhất chủ yếu nằm ở khả năng mở rộng về mặt tổ chức thông qua sự liên kết lỏng: các đội khác nhau có thể làm việc trên các dịch vụ khác nhau, giúp giảm nỗ lực phối hợp giữa các đội (miễn là các dịch vụ có thể được triển khai và cập nhật độc lập).

Việc kết hợp các toán tử luồng thành các hệ thống luồng dữ liệu có nhiều đặc điểm tương đồng với cách tiếp cận Microservices [40]. Tuy nhiên, cơ chế giao tiếp nền tảng lại rất khác: các luồng thông điệp bất đồng bộ một chiều thay vì các tương tác yêu cầu/phản hồi đồng bộ. Bên cạnh những ưu điểm đã liệt kê trong "Message-Passing Dataflow" ở trang 136, chẳng hạn như khả năng chịu lỗi tốt hơn, các hệ thống luồng dữ liệu cũng có thể đạt hiệu năng tốt hơn.

Ví dụ, giả sử một khách hàng đang mua một món hàng được định giá bằng một loại tiền tệ nhưng thanh toán bằng một loại tiền tệ khác. Để thực hiện quy đổi tiền tệ, bạn cần biết tỷ giá hối đoái hiện tại. Thao tác này có thể được triển khai theo hai cách [40, 41]:

1. Trong cách tiếp cận Microservices, đoạn mã xử lý giao dịch mua hàng có thể sẽ truy vấn một dịch vụ hoặc cơ sở dữ liệu tỷ giá hối đoái để lấy tỷ giá hiện tại cho một loại tiền tệ cụ thể.
2. Trong cách tiếp cận luồng dữ liệu, đoạn mã xử lý giao dịch mua hàng sẽ đăng ký trước vào một luồng các bản cập nhật tỷ giá hối đoái, và ghi lại tỷ giá hiện tại vào một cơ sở dữ liệu cục bộ bất cứ khi nào nó thay đổi. Khi cần xử lý giao dịch mua hàng, nó chỉ cần truy vấn cơ sở dữ liệu cục bộ.

Cách tiếp cận thứ hai đã thay thế một yêu cầu mạng đồng bộ tới dịch vụ khác bằng một truy vấn tới cơ sở dữ liệu cục bộ (có thể nằm trên cùng một máy, thậm chí trong cùng một tiến trình).[^fn2] Cách tiếp cận luồng dữ liệu không chỉ nhanh hơn mà còn vững chắc hơn trước sự cố của dịch vụ khác. Yêu cầu mạng nhanh nhất và đáng tin cậy nhất chính là không có yêu cầu mạng nào cả!

Thay cho RPC, giờ đây chúng ta có một phép kết nối luồng (stream join) giữa các sự kiện mua hàng và các sự kiện cập nhật tỷ giá hối đoái (xem "Stream-table join (stream enrichment)" ở trang 473). Phép kết nối này phụ thuộc vào thời gian: nếu các sự kiện mua hàng được xử lý lại vào một thời điểm sau đó, tỷ giá hối đoái sẽ đã thay đổi. Nếu muốn tái tạo lại đầu ra ban đầu, bạn sẽ cần lấy tỷ giá hối đoái lịch sử tại thời điểm mua hàng ban đầu. Bất kể bạn truy vấn một dịch vụ hay đăng ký theo dõi luồng cập nhật tỷ giá, bạn đều sẽ cần xử lý sự phụ thuộc thời gian này (xem "Time-dependence of joins" ở trang 475).

Việc đăng ký theo dõi một luồng thay đổi, thay vì truy vấn trạng thái hiện tại khi cần, đưa chúng ta đến gần hơn với một mô hình tính toán giống bảng tính: khi một mẩu dữ liệu nào đó thay đổi, bất kỳ dữ liệu dẫn xuất nào phụ thuộc vào nó đều có thể được cập nhật nhanh chóng. Vẫn còn nhiều câu hỏi mở, chẳng hạn xung quanh các vấn đề như phép kết nối phụ thuộc thời gian, nhưng tôi tin rằng việc xây dựng ứng dụng xoay quanh các ý tưởng về luồng dữ liệu là một hướng đi rất hứa hẹn.

[^fn2]: Trong cách tiếp cận Microservices, bạn có thể tránh yêu cầu mạng đồng bộ bằng cách lưu đệm tỷ giá hối đoái cục bộ trong dịch vụ xử lý mua hàng. Tuy nhiên, để giữ cho bộ nhớ đệm đó luôn mới, bạn sẽ cần thăm dò định kỳ các tỷ giá hối đoái cập nhật, hoặc đăng ký theo dõi một luồng thay đổi — và đó chính xác là những gì diễn ra trong cách tiếp cận luồng dữ liệu.

### Quan sát trạng thái dẫn xuất

Ở mức độ trừu tượng, các hệ thống luồng dữ liệu được thảo luận trong phần trước cung cấp cho bạn một quy trình để tạo các tập dữ liệu dẫn xuất (như chỉ mục tìm kiếm, khung nhìn cụ thể hóa và mô hình dự đoán) và giữ cho chúng luôn cập nhật. Hãy gọi quy trình đó là *đường dẫn ghi* (write path): bất cứ khi nào một thông tin nào đó được ghi vào hệ thống, nó có thể đi qua nhiều giai đoạn xử lý theo lô và theo luồng, và cuối cùng mọi tập dữ liệu dẫn xuất đều được cập nhật để tích hợp dữ liệu vừa được ghi. Hình 12-1 minh họa một ví dụ về việc cập nhật chỉ mục tìm kiếm.

![Hình 12-1](images/fig_12_1.png)

> **Hình 12-1.** Trong một chỉ mục tìm kiếm, các thao tác ghi (cập nhật tài liệu) gặp các thao tác đọc (truy vấn).

Nhưng ngay từ đầu tại sao bạn lại tạo ra tập dữ liệu dẫn xuất? Rất có thể là vì bạn muốn truy vấn lại nó vào một thời điểm sau đó. Đây là *đường dẫn đọc* (read path): khi phục vụ yêu cầu của người dùng, bạn đọc từ tập dữ liệu dẫn xuất, có thể thực hiện thêm một số xử lý trên kết quả và dựng câu trả lời cho người dùng.

Gộp chung lại, đường dẫn ghi và đường dẫn đọc bao trọn toàn bộ hành trình của dữ liệu, từ điểm nó được thu thập cho đến điểm nó được tiêu thụ (có lẽ bởi một con người khác). Đường dẫn ghi là phần hành trình được *tính toán trước* — tức là được thực hiện ngay lập tức (eager) ngay khi dữ liệu đi vào, bất kể đã có ai yêu cầu xem nó hay chưa. Đường dẫn đọc là phần hành trình chỉ diễn ra khi có ai đó yêu cầu. Nếu bạn quen thuộc với các ngôn ngữ lập trình hàm, bạn có thể nhận thấy đường dẫn ghi tương tự như *đánh giá háo hức* (eager evaluation), còn đường dẫn đọc tương tự như *đánh giá lười biếng* (lazy evaluation).

Tập dữ liệu dẫn xuất chính là nơi đường dẫn ghi và đường dẫn đọc gặp nhau, như minh họa trong Hình 12-1. Nó đại diện cho sự đánh đổi giữa khối lượng công việc cần làm tại thời điểm ghi và khối lượng công việc cần làm tại thời điểm đọc.

#### Khung nhìn cụ thể hóa và bộ nhớ đệm

Một chỉ mục tìm kiếm toàn văn là một ví dụ điển hình: đường dẫn ghi cập nhật chỉ mục, và đường dẫn đọc tìm kiếm từ khóa trong chỉ mục. Cả thao tác đọc và thao tác ghi đều cần làm một số việc. Thao tác ghi cần cập nhật các mục chỉ mục cho tất cả các từ xuất hiện trong tài liệu. Thao tác đọc cần tìm kiếm từng từ trong câu truy vấn, và áp dụng logic Boolean để tìm các tài liệu chứa tất cả các từ trong truy vấn (toán tử `AND`), hoặc bất kỳ từ đồng nghĩa nào của từng từ (toán tử `OR`).

Nếu bạn không có chỉ mục, một truy vấn tìm kiếm sẽ phải quét qua toàn bộ tài liệu (như `grep`), việc này sẽ rất tốn kém nếu bạn có một số lượng lớn tài liệu. Không có chỉ mục nghĩa là ít việc hơn trên đường dẫn ghi (không có chỉ mục để cập nhật), nhưng nhiều việc hơn rất nhiều trên đường dẫn đọc.

Mặt khác, bạn có thể hình dung việc tính toán trước kết quả tìm kiếm cho *tất cả các truy vấn có thể xảy ra*. Trong trường hợp đó, bạn sẽ có ít việc hơn để làm trên đường dẫn đọc: không cần logic Boolean, chỉ việc tìm kết quả cho truy vấn của bạn và trả về. Tuy nhiên, đường dẫn ghi sẽ tốn kém hơn nhiều: tập hợp các truy vấn tìm kiếm có thể được hỏi là vô hạn, và do đó việc tính toán trước mọi kết quả tìm kiếm có thể có sẽ đòi hỏi thời gian và không gian lưu trữ vô hạn. Điều đó sẽ không khả thi.[^fn3]

Một lựa chọn khác là chỉ tính toán trước kết quả tìm kiếm cho một tập cố định gồm các truy vấn phổ biến nhất, để chúng có thể được phục vụ nhanh chóng mà không cần đi vào chỉ mục. Các truy vấn ít phổ biến vẫn có thể được phục vụ từ chỉ mục. Cách này thường được gọi là *bộ nhớ đệm* (cache) các truy vấn phổ biến, mặc dù chúng ta cũng có thể gọi nó là một khung nhìn cụ thể hóa, vì nó sẽ cần được cập nhật khi có tài liệu mới xuất hiện cần được đưa vào kết quả của một trong các truy vấn phổ biến đó.

Từ ví dụ này, chúng ta có thể thấy rằng chỉ mục không phải là ranh giới khả dĩ duy nhất giữa đường dẫn ghi và đường dẫn đọc. Lưu đệm các kết quả tìm kiếm phổ biến là khả thi, và quét kiểu `grep` không cần chỉ mục cũng khả thi trên một số lượng nhỏ tài liệu. Nhìn theo cách này, vai trò của bộ nhớ đệm, chỉ mục và khung nhìn cụ thể hóa rất đơn giản: chúng dịch chuyển ranh giới giữa đường dẫn đọc và đường dẫn ghi. Chúng cho phép chúng ta làm nhiều việc hơn trên đường dẫn ghi, bằng cách tính toán trước kết quả, nhằm tiết kiệm công sức trên đường dẫn đọc.

Việc dịch chuyển ranh giới giữa công việc thực hiện trên đường dẫn ghi và đường dẫn đọc thực chất chính là chủ đề của ví dụ về Twitter ở đầu cuốn sách này, trong mục "Describing Load" ở trang 11. Trong ví dụ đó, chúng ta cũng đã thấy ranh giới giữa đường dẫn ghi và đường dẫn đọc có thể được vạch ra khác nhau như thế nào đối với người nổi tiếng so với người dùng bình thường. Sau 500 trang, chúng ta đã đi hết một vòng tròn hoàn chỉnh!

[^fn3]: Nói một cách bớt đùa cợt hơn: tập hợp các truy vấn tìm kiếm phân biệt có kết quả khác rỗng là hữu hạn, giả sử kho văn bản (corpus) là hữu hạn. Tuy nhiên, số lượng đó sẽ tăng theo hàm mũ của số lượng từ vựng trong kho văn bản, điều này vẫn là tin khá xấu.

#### Client có trạng thái và khả năng hoạt động ngoại tuyến

Tôi thấy ý tưởng về một ranh giới giữa đường dẫn ghi và đường dẫn đọc rất thú vị vì chúng ta có thể thảo luận việc dịch chuyển ranh giới đó và khám phá ý nghĩa thực tế của sự dịch chuyển ấy. Hãy cùng xem xét ý tưởng này trong một ngữ cảnh khác.

Sự phổ biến rộng khắp của các ứng dụng web trong hai thập kỷ qua đã dẫn chúng ta đến một số giả định nhất định về phát triển ứng dụng vốn rất dễ bị coi là hiển nhiên. Đặc biệt, mô hình client/server — trong đó các client phần lớn là phi trạng thái còn máy chủ nắm thẩm quyền đối với dữ liệu — phổ biến đến mức chúng ta gần như quên mất sự tồn tại của bất kỳ thứ gì khác. Tuy nhiên, công nghệ không ngừng tiến lên, và tôi nghĩ thỉnh thoảng việc đặt câu hỏi lại hiện trạng là điều quan trọng.

Theo truyền thống, trình duyệt web là các client phi trạng thái chỉ có thể làm những việc hữu ích khi bạn có kết nối internet (gần như việc duy nhất bạn có thể làm ngoại tuyến là cuộn lên xuống trong một trang mà bạn đã tải trước đó khi đang trực tuyến). Tuy nhiên, các ứng dụng web JavaScript "trang đơn" (single-page) gần đây đã có thêm nhiều khả năng lưu giữ trạng thái, bao gồm tương tác giao diện người dùng phía client và lưu trữ cục bộ bền vững ngay trong trình duyệt web. Các ứng dụng di động cũng tương tự, có thể lưu trữ rất nhiều trạng thái trên thiết bị và không cần một chuyến khứ hồi tới máy chủ cho hầu hết các tương tác người dùng.

Những năng lực thay đổi này đã dẫn đến sự quan tâm trở lại đối với các ứng dụng *ưu tiên ngoại tuyến* (offline-first), làm mọi thứ có thể bằng cơ sở dữ liệu cục bộ trên chính thiết bị đó mà không cần kết nối internet, và đồng bộ hóa với các máy chủ từ xa ở chế độ nền khi có kết nối mạng [42]. Vì các thiết bị di động thường có kết nối mạng di động chậm và không ổn định, sẽ là một lợi thế lớn cho người dùng nếu giao diện của họ không phải chờ đợi các yêu cầu mạng đồng bộ, và nếu các ứng dụng chủ yếu hoạt động được khi ngoại tuyến (xem "Clients with offline operation" ở trang 170).

Khi chúng ta rời bỏ giả định về các client phi trạng thái nói chuyện với một cơ sở dữ liệu trung tâm để hướng tới trạng thái được duy trì trên các thiết bị của người dùng cuối, một thế giới cơ hội mới mở ra. Cụ thể, chúng ta có thể coi trạng thái trên thiết bị là một bộ nhớ đệm của trạng thái trên máy chủ. Các điểm ảnh (pixels) trên màn hình là một khung nhìn cụ thể hóa trên các đối tượng mô hình (model objects) trong ứng dụng client; các đối tượng mô hình lại là một bản sao cục bộ của trạng thái trong một trung tâm dữ liệu từ xa [27].

#### Đẩy các thay đổi trạng thái tới client

Trong một trang web điển hình, nếu bạn tải trang trong trình duyệt web và dữ liệu sau đó thay đổi trên máy chủ, trình duyệt sẽ không biết về sự thay đổi đó cho đến khi bạn tải lại trang. Trình duyệt chỉ đọc dữ liệu tại một thời điểm, giả định rằng nó tĩnh — nó không đăng ký nhận các bản cập nhật từ máy chủ. Do đó, trạng thái trên thiết bị là một bộ nhớ đệm cũ kỹ không được cập nhật trừ khi bạn chủ động thăm dò các thay đổi. (Các giao thức đăng ký nguồn cấp dựa trên HTTP như RSS thực chất chỉ là một dạng thăm dò cơ bản.)

Các giao thức mới hơn đã vượt ra khỏi mẫu hình yêu cầu/phản hồi cơ bản của HTTP: *server-sent events* (`EventSource` API) và *WebSockets* cung cấp các kênh giao tiếp mà qua đó trình duyệt web có thể giữ một kết nối TCP mở tới máy chủ, và máy chủ có thể chủ động đẩy (push) thông điệp tới trình duyệt chừng nào kết nối còn duy trì. Điều này mang lại cơ hội để máy chủ chủ động thông báo cho client của người dùng cuối về bất kỳ thay đổi nào đối với trạng thái mà nó lưu trữ cục bộ, giảm thiểu sự cũ kỹ của trạng thái phía client.

Theo mô hình đường dẫn ghi và đường dẫn đọc của chúng ta, việc chủ động đẩy các thay đổi trạng thái tới tận thiết bị client đồng nghĩa với việc *mở rộng đường dẫn ghi đi suốt tới tận người dùng cuối*. Khi một client mới được khởi tạo lần đầu, nó vẫn cần dùng đường dẫn đọc để lấy trạng thái ban đầu, nhưng sau đó nó có thể dựa vào một luồng các thay đổi trạng thái do máy chủ gửi tới.

Những ý tưởng chúng ta đã thảo luận xoay quanh xử lý luồng và truyền thông điệp không bị giới hạn ở việc chỉ chạy trong trung tâm dữ liệu: chúng ta có thể đưa các ý tưởng này đi xa hơn, và mở rộng chúng tới tận thiết bị của người dùng cuối [43]. Các thiết bị sẽ ngoại tuyến trong một khoảng thời gian nào đó, và không thể nhận bất kỳ thông báo thay đổi trạng thái nào từ máy chủ trong thời gian ấy. Nhưng chúng ta đã giải quyết vấn đề đó rồi: trong mục "Consumer offsets" ở trang 449, chúng ta đã thảo luận cách một bên tiêu thụ của trình môi giới thông điệp dựa trên nhật ký có thể kết nối lại sau khi gặp sự cố hoặc mất kết nối, và đảm bảo nó không bỏ lỡ bất kỳ thông điệp nào đã đến trong lúc bị ngắt kết nối. Kỹ thuật tương tự cũng hoạt động cho từng người dùng riêng lẻ, trong đó mỗi thiết bị là một bên đăng ký nhỏ cho một luồng sự kiện nhỏ.

#### Luồng sự kiện đầu cuối (End-to-end event streams)

Các công cụ gần đây để phát triển client có trạng thái và giao diện người dùng, chẳng hạn như ngôn ngữ Elm [30] và bộ công cụ React, Flux, Redux của Facebook [44], vốn đã quản lý trạng thái nội bộ phía client bằng cách đăng ký một luồng các sự kiện đại diện cho đầu vào của người dùng hoặc phản hồi từ máy chủ, được cấu trúc tương tự như event sourcing (xem "Event Sourcing" ở trang 457). Sẽ rất tự nhiên nếu mở rộng mô hình lập trình này để cho phép máy chủ đẩy các sự kiện thay đổi trạng thái vào đường ống sự kiện phía client này.

Nhờ vậy, các thay đổi trạng thái có thể chảy qua một đường dẫn ghi đầu cuối (end-to-end): từ tương tác trên một thiết bị kích hoạt thay đổi trạng thái, qua các nhật ký sự kiện và nhiều hệ thống dữ liệu dẫn xuất cùng bộ xử lý luồng, đi suốt tới giao diện người dùng của một người đang quan sát trạng thái trên một thiết bị khác. Các thay đổi trạng thái này có thể được lan truyền với độ trễ khá thấp — chẳng hạn, dưới một giây từ đầu tới cuối.

Một số ứng dụng, như nhắn tin tức thời và trò chơi trực tuyến, vốn đã có kiến trúc "thời gian thực" như vậy (theo nghĩa các tương tác có độ trễ thấp, không phải theo nghĩa "Response time guarantees" ở trang 298). Nhưng tại sao chúng ta không xây dựng mọi ứng dụng theo cách này?

Thách thức nằm ở chỗ giả định về các client phi trạng thái và các tương tác yêu cầu/phản hồi đã ăn sâu vào các cơ sở dữ liệu, thư viện, khung làm việc và giao thức của chúng ta. Nhiều kho dữ liệu hỗ trợ các thao tác đọc và ghi trong đó một yêu cầu trả về một phản hồi, nhưng ít kho hỗ trợ khả năng đăng ký nhận thay đổi — tức là một yêu cầu trả về một luồng các phản hồi theo thời gian (xem "API support for change streams" ở trang 456). Để mở rộng đường dẫn ghi tới tận người dùng cuối, chúng ta cần tư duy lại một cách căn bản cách xây dựng nhiều hệ thống này: rời xa tương tác yêu cầu/phản hồi và hướng tới luồng dữ liệu xuất bản/đăng ký (publish/subscribe) [27]. Tôi nghĩ rằng những lợi ích về giao diện người dùng phản hồi nhanh hơn và hỗ trợ ngoại tuyến tốt hơn sẽ khiến công sức đó hoàn toàn xứng đáng. Nếu bạn đang thiết kế các hệ thống dữ liệu, tôi hy vọng bạn sẽ luôn ghi nhớ lựa chọn đăng ký nhận thay đổi, chứ không chỉ truy vấn trạng thái hiện tại.

#### Đọc cũng là sự kiện

Chúng ta đã thảo luận rằng khi một bộ xử lý luồng ghi dữ liệu dẫn xuất vào một kho lưu trữ (cơ sở dữ liệu, bộ nhớ đệm hoặc chỉ mục), và khi các yêu cầu của người dùng truy vấn kho lưu trữ đó, kho lưu trữ đóng vai trò là ranh giới giữa đường dẫn ghi và đường dẫn đọc. Kho lưu trữ cho phép các truy vấn đọc truy cập ngẫu nhiên vào dữ liệu mà nếu không có nó thì sẽ phải quét toàn bộ nhật ký sự kiện.

Trong nhiều trường hợp, việc lưu trữ dữ liệu tách biệt khỏi hệ thống luồng. Nhưng hãy nhớ rằng các bộ xử lý luồng cũng cần duy trì trạng thái để thực hiện các phép tổng hợp và phép kết nối (xem "Stream Joins" ở trang 472). Trạng thái này thông thường được ẩn bên trong bộ xử lý luồng, nhưng một số khung làm việc cho phép các client bên ngoài truy vấn nó [45], biến chính bộ xử lý luồng thành một dạng cơ sở dữ liệu đơn giản.

Tôi muốn đưa ý tưởng đó đi xa hơn nữa. Như đã thảo luận cho tới nay, các thao tác ghi vào kho lưu trữ đi qua một nhật ký sự kiện, trong khi các thao tác đọc là những yêu cầu mạng thoáng qua đi thẳng tới các nút lưu trữ dữ liệu đang được truy vấn. Đây là một thiết kế hợp lý, nhưng không phải là thiết kế khả dĩ duy nhất.

Cũng có thể biểu diễn *các yêu cầu đọc dưới dạng luồng sự kiện*, và gửi cả sự kiện đọc lẫn sự kiện ghi đi qua một bộ xử lý luồng; bộ xử lý phản hồi các sự kiện đọc bằng cách phát kết quả của phép đọc ra một luồng đầu ra [46]. Khi cả thao tác ghi và thao tác đọc đều được biểu diễn dưới dạng sự kiện, và được định tuyến tới cùng một toán tử luồng để xử lý, thực chất chúng ta đang thực hiện một phép kết nối luồng-bảng (stream-table join) giữa luồng truy vấn đọc và cơ sở dữ liệu. Sự kiện đọc cần được gửi tới phân vùng cơ sở dữ liệu nắm giữ dữ liệu (xem "Request Routing" ở trang 214), giống như các bộ xử lý theo lô và theo luồng cần đồng phân vùng (copartition) đầu vào trên cùng một khóa khi thực hiện kết nối (xem "Reduce-Side Joins and Grouping" ở trang 403).

Sự tương ứng giữa việc phục vụ yêu cầu và việc thực hiện phép kết nối này mang tính khá căn bản [47]. Một yêu cầu đọc dùng một lần chỉ đưa yêu cầu đi qua toán tử kết nối rồi quên ngay lập tức; một yêu cầu đăng ký theo dõi (subscribe) là một phép kết nối bền vững với các sự kiện quá khứ và tương lai ở phía bên kia của phép kết nối.

Việc ghi lại nhật ký các sự kiện đọc cũng có thể mang lại lợi ích liên quan đến việc theo dõi phụ thuộc nhân quả và nguồn gốc dữ liệu (data provenance) trong toàn hệ thống: nó cho phép bạn tái dựng lại những gì người dùng đã nhìn thấy trước khi họ đưa ra một quyết định cụ thể. Ví dụ, trong một cửa hàng trực tuyến, nhiều khả năng ngày giao hàng dự kiến và tình trạng tồn kho hiển thị cho khách hàng sẽ ảnh hưởng đến việc họ có chọn mua món hàng hay không [4]. Để phân tích mối liên hệ này, bạn cần ghi lại kết quả truy vấn của người dùng về tình trạng giao hàng và tồn kho. Việc ghi các sự kiện đọc vào bộ lưu trữ bền vững do đó cho phép theo dõi các phụ thuộc nhân quả tốt hơn (xem "Sắp xếp thứ tự sự kiện để nắm bắt quan hệ nhân quả" ở trang 493), nhưng nó phát sinh thêm chi phí lưu trữ và I/O. Tối ưu hóa các hệ thống như vậy để giảm chi phí phụ trội vẫn là một bài toán nghiên cứu mở [2]. Nhưng nếu bạn đã ghi nhật ký các yêu cầu đọc cho mục đích vận hành, như một tác dụng phụ của quá trình xử lý yêu cầu, thì việc biến nhật ký đó thành nguồn phát của các yêu cầu cũng không phải là một thay đổi quá lớn.

#### Xử lý dữ liệu đa phân vùng

Đối với các truy vấn chỉ chạm tới một phân vùng duy nhất, công sức gửi truy vấn qua một luồng và thu thập luồng phản hồi có lẽ là quá mức cần thiết. Tuy nhiên, ý tưởng này mở ra khả năng thực thi phân tán các truy vấn phức tạp cần kết hợp dữ liệu từ nhiều phân vùng, tận dụng hạ tầng định tuyến thông điệp, phân vùng và kết nối vốn đã được cung cấp sẵn bởi các bộ xử lý luồng.

Tính năng RPC phân tán (distributed RPC) của Storm hỗ trợ mẫu hình sử dụng này (xem "Message passing and RPC" ở trang 468). Ví dụ, nó đã được dùng để tính số người đã nhìn thấy một URL trên Twitter — tức là phép hợp (union) của các tập người theo dõi của tất cả những ai đã tweet URL đó [48]. Vì tập hợp người dùng Twitter được phân vùng, phép tính này đòi hỏi kết hợp kết quả từ nhiều phân vùng.

Một ví dụ khác của mẫu hình này xuất hiện trong phòng chống gian lận: để đánh giá rủi ro xem một sự kiện mua hàng cụ thể có gian lận hay không, bạn có thể kiểm tra điểm uy tín của địa chỉ IP, địa chỉ email, địa chỉ thanh toán, địa chỉ giao hàng của người dùng, v.v. Mỗi cơ sở dữ liệu uy tín này bản thân nó lại được phân vùng, và do đó việc thu thập điểm số cho một sự kiện mua hàng cụ thể đòi hỏi một chuỗi các phép kết nối với các tập dữ liệu được phân vùng khác nhau [49].

Các đồ thị thực thi truy vấn nội bộ của cơ sở dữ liệu MPP cũng có những đặc điểm tương tự (xem "Comparing Hadoop to Distributed Databases" ở trang 414). Nếu bạn cần thực hiện loại phép kết nối đa phân vùng này, có lẽ sẽ đơn giản hơn nếu dùng một cơ sở dữ liệu có sẵn tính năng này thay vì tự triển khai nó bằng bộ xử lý luồng. Tuy nhiên, việc coi các truy vấn như những luồng dữ liệu mang lại một lựa chọn để triển khai các ứng dụng quy mô lớn chạm tới giới hạn của các giải pháp đóng gói sẵn thông thường.

---

## Hướng tới tính đúng đắn (Aiming for Correctness)

Với các dịch vụ phi trạng thái chỉ đọc dữ liệu, nếu có gì đó trục trặc thì cũng không phải chuyện quá lớn: bạn có thể sửa lỗi và khởi động lại dịch vụ, mọi thứ sẽ trở lại bình thường. Các hệ thống có trạng thái như cơ sở dữ liệu thì không đơn giản như vậy: chúng được thiết kế để ghi nhớ mọi thứ mãi mãi (ít nhiều là thế), nên nếu có gì đó sai sót, hậu quả cũng có khả năng kéo dài mãi mãi — điều đó đồng nghĩa với việc chúng đòi hỏi sự suy xét cẩn trọng hơn nhiều [50].

Chúng ta muốn xây dựng những ứng dụng đáng tin cậy và *đúng đắn* (correct) — tức là các chương trình có ngữ nghĩa được định nghĩa rõ ràng và thấu hiểu tường tận, ngay cả khi đối mặt với nhiều loại sự cố khác nhau. Trong khoảng bốn thập kỷ qua, các tính chất giao dịch gồm tính nguyên tử (atomicity), tính cô lập (isolation) và tính bền vững (durability) (Chương 7) đã là những công cụ được lựa chọn để xây dựng các ứng dụng đúng đắn. Tuy nhiên, những nền tảng đó yếu hơn vẻ bề ngoài: bằng chứng là sự nhầm lẫn xung quanh các mức cô lập yếu (xem "Weak Isolation Levels" ở trang 233). Ở một số lĩnh vực, giao dịch đang bị loại bỏ hoàn toàn và thay thế bằng các mô hình mang lại hiệu năng và khả năng mở rộng tốt hơn, nhưng có ngữ nghĩa lộn xộn hơn nhiều (xem ví dụ "Leaderless Replication" ở trang 177).

Tính nhất quán (Consistency) thường xuyên được nhắc đến, nhưng lại được định nghĩa rất sơ sài (xem "Consistency" ở trang 224 và Chương 9). Một số người khẳng định rằng chúng ta nên "đón nhận tính nhất quán yếu" vì mục tiêu tính sẵn sàng (availability) tốt hơn, trong khi lại thiếu một ý niệm rõ ràng về việc điều đó thực sự có nghĩa là gì trong thực tế. Đối với một chủ đề quan trọng như vậy, sự hiểu biết và các phương pháp kỹ thuật của chúng ta lại lỏng lẻo đến đáng ngạc nhiên.

Ví dụ, rất khó để xác định liệu chạy một ứng dụng cụ thể ở một mức cô lập giao dịch hay cấu hình nhân bản dữ liệu cụ thể có an toàn hay không [51, 52]. Thường thì các giải pháp đơn giản có vẻ hoạt động đúng khi mức độ xử lý đồng thời (concurrency) thấp và không có sự cố, nhưng lại bộc lộ nhiều lỗi tinh vi trong những hoàn cảnh khắc nghiệt hơn. Chẳng hạn, các thí nghiệm *Jepsen* của Kyle Kingsbury [53] đã làm nổi bật sự khác biệt rõ rệt giữa các đảm bảo an toàn mà một số sản phẩm tuyên bố với hành vi thực tế của chúng khi có sự cố mạng và sập nút. Ngay cả khi các sản phẩm hạ tầng như cơ sở dữ liệu không có lỗi, mã ứng dụng vẫn cần sử dụng đúng các tính năng mà chúng cung cấp, điều này rất dễ sai sót nếu cấu hình khó hiểu (như trường hợp của các mức cô lập yếu, cấu hình quorum, v.v.).

Nếu ứng dụng của bạn có thể chấp nhận thỉnh thoảng làm hỏng hoặc mất dữ liệu theo những cách khó lường, cuộc sống sẽ đơn giản hơn nhiều, và bạn có thể chỉ cần chắp tay cầu nguyện mọi chuyện tốt đẹp. Mặt khác, nếu bạn cần những đảm bảo mạnh mẽ hơn về tính đúng đắn, thì tính tuần tự hóa (serializability) và cam kết nguyên tử (atomic commit) là những cách tiếp cận đã được khẳng định, nhưng chúng đi kèm cái giá: chúng thường chỉ hoạt động trong một trung tâm dữ liệu duy nhất (loại trừ các kiến trúc phân tán địa lý), và chúng giới hạn quy mô cũng như các đặc tính chịu lỗi mà bạn có thể đạt được.

Mặc dù cách tiếp cận giao dịch truyền thống sẽ không biến mất, tôi cũng tin rằng nó không phải là lời giải cuối cùng trong việc làm cho ứng dụng trở nên đúng đắn và có khả năng chống chịu trước sự cố. Trong phần này, tôi sẽ đề xuất một số cách tư duy về tính đúng đắn trong bối cảnh các kiến trúc luồng dữ liệu.

### Lập luận đầu cuối cho cơ sở dữ liệu (The End-to-End Argument for Databases)

Chỉ vì một ứng dụng sử dụng một hệ thống dữ liệu cung cấp các tính chất an toàn tương đối mạnh, chẳng hạn như các giao dịch tuần tự hóa (serializable transactions), điều đó không có nghĩa là ứng dụng được đảm bảo sẽ miễn nhiễm với mất mát hoặc hư hỏng dữ liệu. Ví dụ, nếu một ứng dụng có lỗi khiến nó ghi dữ liệu sai, hoặc xóa dữ liệu khỏi cơ sở dữ liệu, thì các giao dịch tuần tự hóa cũng không thể cứu bạn. Ví dụ này nghe có vẻ tầm thường, nhưng rất đáng để xem xét nghiêm túc: lỗi ứng dụng vẫn xảy ra, và con người thì mắc sai lầm. Tôi đã dùng ví dụ này trong mục "State, Streams, and Immutability" ở trang 459 để lập luận ủng hộ dữ liệu bất biến và chỉ thêm vào cuối, vì việc phục hồi sau những sai lầm như vậy sẽ dễ dàng hơn nếu bạn tước bỏ khả năng của mã lỗi trong việc phá hủy dữ liệu tốt.

Mặc dù tính bất biến rất hữu ích, tự bản thân nó không phải là thuốc chữa bách bệnh. Hãy xem xét một ví dụ tinh vi hơn về sự hư hỏng dữ liệu có thể xảy ra.

#### Thực thi một thao tác đúng một lần (Exactly-once execution)

Trong mục "Fault Tolerance" ở trang 476, chúng ta đã gặp một ý tưởng gọi là ngữ nghĩa *đúng một lần* (exactly-once) hoặc *hiệu quả như một lần* (effectively-once). Nếu có sự cố xảy ra khi đang xử lý một thông điệp, bạn có thể chọn bỏ cuộc (vứt bỏ thông điệp — tức là chấp nhận mất dữ liệu) hoặc thử lại. Nếu bạn thử lại, có rủi ro là lần đầu tiên thực chất đã thành công, nhưng bạn không nhận được thông báo thành công đó, và thế là thông điệp bị xử lý hai lần. Xử lý hai lần là một dạng hư hỏng dữ liệu: thật không mong muốn nếu tính tiền khách hàng hai lần cho cùng một dịch vụ (thu quá tiền của họ) hoặc tăng một bộ đếm hai lần (báo cáo khống một chỉ số nào đó).

Trong ngữ cảnh này, *đúng một lần* có nghĩa là sắp xếp phép tính sao cho hiệu ứng cuối cùng giống như thể không có lỗi nào xảy ra, ngay cả khi thao tác thực sự đã được thử lại do một lỗi nào đó. Trước đây chúng ta đã thảo luận một vài cách tiếp cận để đạt được mục tiêu này. Một trong những cách hiệu quả nhất là làm cho thao tác có *tính lũy đẳng (idempotency)* (xem "Idempotence" ở trang 478); nghĩa là đảm bảo nó mang lại cùng một kết quả, bất kể được thực thi một lần hay nhiều lần. Tuy nhiên, việc biến một thao tác vốn không tự nhiên lũy đẳng trở nên lũy đẳng đòi hỏi công sức và sự cẩn trọng: bạn có thể cần duy trì thêm siêu dữ liệu (như tập hợp các ID thao tác đã cập nhật một giá trị), và đảm bảo cơ chế rào chắn (fencing) khi chuyển đổi dự phòng (failover) từ nút này sang nút khác (xem "The leader and the lock" ở trang 301).

#### Triệt tiêu trùng lặp (Duplicate suppression)

Cùng một mẫu hình cần phải triệt tiêu các bản sao trùng lặp cũng xuất hiện ở nhiều nơi khác ngoài xử lý luồng. Ví dụ, TCP sử dụng số thứ tự (sequence numbers) trên các gói tin (packets) để sắp xếp chúng đúng thứ tự tại bên nhận, và để xác định xem có gói tin nào bị mất hoặc bị trùng lặp trên mạng hay không. Bất kỳ gói tin nào bị mất sẽ được truyền lại và bất kỳ bản trùng lặp nào sẽ bị ngăn xếp TCP loại bỏ trước khi chuyển dữ liệu lên ứng dụng.

Tuy nhiên, cơ chế triệt tiêu trùng lặp này chỉ hoạt động trong phạm vi của *một kết nối TCP duy nhất*. Hãy tưởng tượng kết nối TCP đó là kết nối của một client tới cơ sở dữ liệu, và nó đang thực thi giao dịch trong Ví dụ 12-1. Trong nhiều cơ sở dữ liệu, một giao dịch được gắn với kết nối của client (nếu client gửi nhiều truy vấn, cơ sở dữ liệu biết chúng thuộc cùng một giao dịch vì chúng được gửi trên cùng một kết nối TCP). Nếu client bị gián đoạn mạng và hết thời gian chờ kết nối (timeout) sau khi đã gửi `COMMIT`, nhưng trước khi nhận được phản hồi từ máy chủ cơ sở dữ liệu, nó sẽ không biết liệu giao dịch đã được cam kết hay bị hủy bỏ (Hình 8-1).

> **Ví dụ 12-1.** Một giao dịch chuyển tiền không lũy đẳng từ tài khoản này sang tài khoản khác
>
> `BEGIN TRANSACTION;`
> `UPDATE accounts SET balance = balance + 11.00 WHERE account_id = 1234;`
> `UPDATE accounts SET balance = balance - 11.00 WHERE account_id = 4321;`
> `COMMIT;`

Client có thể kết nối lại với cơ sở dữ liệu và thử lại giao dịch, nhưng lúc này nó đã nằm ngoài phạm vi triệt tiêu trùng lặp của TCP. Vì giao dịch trong Ví dụ 12-1 không lũy đẳng, hoàn toàn có thể xảy ra chuyện 22 đô-la bị chuyển đi thay vì 11 đô-la như mong muốn. Do đó, mặc dù Ví dụ 12-1 là một ví dụ kinh điển cho tính nguyên tử của giao dịch, nó thực chất không đúng đắn, và các ngân hàng thực tế không hoạt động theo cách này [3].

Các giao thức cam kết hai pha (two-phase commit — xem "Atomic Commit and Two-Phase Commit (2PC)" ở trang 354) phá vỡ mối ánh xạ 1:1 giữa một kết nối TCP và một giao dịch, vì chúng phải cho phép một điều phối viên giao dịch (transaction coordinator) kết nối lại với cơ sở dữ liệu sau một sự cố mạng và chỉ thị cho nó cam kết hay hủy bỏ một giao dịch đang ở trạng thái nghi ngờ (in-doubt).

Liệu điều này có đủ để đảm bảo giao dịch sẽ chỉ được thực thi đúng một lần không? Đáng tiếc là không. Ngay cả khi chúng ta có thể triệt tiêu các giao dịch trùng lặp giữa client cơ sở dữ liệu và máy chủ cơ sở dữ liệu, chúng ta vẫn phải lo lắng về mạng lưới giữa thiết bị của người dùng cuối và máy chủ ứng dụng.

Ví dụ, nếu client của người dùng cuối là trình duyệt web, nó có thể dùng một yêu cầu `HTTP POST` để gửi chỉ thị tới máy chủ. Có thể người dùng đang dùng kết nối dữ liệu di động yếu, và họ gửi được yêu cầu `POST` thành công, nhưng tín hiệu trở nên quá yếu trước khi họ kịp nhận phản hồi từ máy chủ. Trong trường hợp này, người dùng có thể sẽ thấy một thông báo lỗi, và họ có thể thử lại thủ công. Trình duyệt web cảnh báo: "Bạn có chắc chắn muốn gửi lại biểu mẫu này không?" — và người dùng chọn có, vì họ muốn thao tác đó diễn ra. (Mẫu hình Post/Redirect/Get [54] giúp tránh thông báo cảnh báo này trong điều kiện vận hành bình thường, nhưng nó không giúp ích gì nếu yêu cầu `POST` bị hết thời gian chờ.) Dưới góc nhìn của máy chủ web, lần thử lại là một yêu cầu riêng biệt, và dưới góc nhìn của cơ sở dữ liệu, đó là một giao dịch riêng biệt. Các cơ chế khử trùng lặp thông thường không giúp ích được gì.

#### Định danh thao tác (Operation identifiers)

Để làm cho thao tác trở nên lũy đẳng xuyên suốt nhiều chặng giao tiếp mạng, việc chỉ dựa vào cơ chế giao dịch do cơ sở dữ liệu cung cấp là chưa đủ — bạn cần xem xét luồng đầu cuối của yêu cầu. Ví dụ, bạn có thể tạo một định danh duy nhất cho một thao tác (như một UUID) và đính kèm nó như một trường biểu mẫu ẩn (hidden form field) trong ứng dụng client, hoặc tính giá trị băm (hash) của tất cả các trường biểu mẫu liên quan để dẫn xuất ra ID thao tác [3].

Nếu trình duyệt web gửi yêu cầu `POST` hai lần, cả hai yêu cầu sẽ có cùng một ID thao tác. Sau đó, bạn có thể truyền ID thao tác đó xuyên suốt xuống tận cơ sở dữ liệu và kiểm tra để đảm bảo bạn chỉ thực thi duy nhất một thao tác với một ID cho trước, như minh họa trong Ví dụ 12-2.

> **Ví dụ 12-2.** Triệt tiêu các yêu cầu trùng lặp bằng một ID duy nhất
>
> `ALTER TABLE requests ADD UNIQUE (request_id);`
>
> `BEGIN TRANSACTION;`
> `INSERT INTO requests (request_id, from_account, to_account, amount)`
> `VALUES ('0286FDB8-D7E1-423F-B40B-792B3608036C', 4321, 1234, 11.00);`
> `UPDATE accounts SET balance = balance + 11.00 WHERE account_id = 1234;`
> `UPDATE accounts SET balance = balance - 11.00 WHERE account_id = 4321;`
> `COMMIT;`

Ví dụ 12-2 dựa vào một ràng buộc duy nhất (uniqueness constraint) trên cột `request_id`. Nếu một giao dịch cố gắng chèn một ID đã tồn tại, lệnh `INSERT` sẽ thất bại và giao dịch bị hủy bỏ, ngăn không cho nó có hiệu lực hai lần. Các cơ sở dữ liệu quan hệ nhìn chung có thể duy trì ràng buộc duy nhất một cách chính xác, ngay cả ở các mức cô lập yếu (trong khi một thao tác kiểm tra-rồi-chèn ở cấp ứng dụng có thể thất bại dưới mức cô lập không tuần tự hóa, như đã thảo luận trong "Write Skew and Phantoms" ở trang 246).

Bên cạnh việc triệt tiêu các yêu cầu trùng lặp, bảng `requests` trong Ví dụ 12-2 còn đóng vai trò như một dạng nhật ký sự kiện, gợi mở theo hướng của event sourcing (xem "Event Sourcing" ở trang 457). Các thao tác cập nhật số dư tài khoản thực chất không nhất thiết phải diễn ra trong cùng một giao dịch với việc chèn sự kiện, vì chúng mang tính dư thừa và có thể được dẫn xuất từ sự kiện yêu cầu ở một bên tiêu thụ hạ nguồn — miễn là sự kiện được xử lý đúng một lần, điều này một lần nữa có thể được thực thi bằng ID yêu cầu.

#### Lập luận đầu cuối (The end-to-end argument)

Kịch bản triệt tiêu giao dịch trùng lặp này chỉ là một ví dụ của một nguyên lý tổng quát hơn gọi là *lập luận đầu cuối* (end-to-end argument), được Saltzer, Reed và Clark phát biểu vào năm 1984 [55]:

> Chức năng đang xét chỉ có thể được triển khai hoàn chỉnh và đúng đắn với sự hiểu biết và trợ giúp của ứng dụng đứng tại các điểm đầu cuối của hệ thống truyền thông. Do đó, việc cung cấp chức năng đang xét đó như một tính năng của chính bản thân hệ thống truyền thông là điều bất khả thi. (Đôi khi một phiên bản không hoàn chỉnh của chức năng do hệ thống truyền thông cung cấp có thể hữu ích như một sự cải thiện hiệu năng.)

Trong ví dụ của chúng ta, chức năng đang xét là triệt tiêu trùng lặp. Chúng ta đã thấy rằng TCP triệt tiêu các gói tin trùng lặp ở cấp độ kết nối TCP, và một số bộ xử lý luồng cung cấp cái gọi là ngữ nghĩa đúng một lần ở cấp độ xử lý thông điệp, nhưng chừng đó là chưa đủ để ngăn người dùng gửi một yêu cầu trùng lặp nếu yêu cầu đầu tiên bị hết thời gian chờ. Tự bản thân TCP, giao dịch cơ sở dữ liệu và bộ xử lý luồng không thể loại trừ hoàn toàn các bản trùng lặp này. Giải quyết bài toán đòi hỏi một giải pháp đầu cuối: một định danh giao dịch được truyền suốt từ client của người dùng cuối xuống đến cơ sở dữ liệu.

Lập luận đầu cuối cũng áp dụng cho việc kiểm tra tính toàn vẹn của dữ liệu: các mã kiểm tra (checksums) tích hợp trong Ethernet, TCP và TLS có thể phát hiện hư hỏng của các gói tin trên mạng, nhưng chúng không thể phát hiện hư hỏng do lỗi trong phần mềm ở hai đầu gửi và nhận của kết nối mạng, hoặc hư hỏng trên các ổ đĩa nơi dữ liệu được lưu trữ. Nếu bạn muốn bắt được mọi nguồn gây hư hỏng dữ liệu có thể xảy ra, bạn cũng cần các mã kiểm tra đầu cuối.

Một lập luận tương tự cũng đúng với mã hóa [55]: mật khẩu trên mạng WiFi tại nhà bạn bảo vệ khỏi những kẻ nghe lén lưu lượng WiFi của bạn, nhưng không bảo vệ khỏi những kẻ tấn công ở nơi khác trên internet; TLS/SSL giữa client của bạn và máy chủ bảo vệ khỏi những kẻ tấn công trên mạng, nhưng không bảo vệ khỏi việc máy chủ bị xâm nhập. Chỉ có mã hóa và xác thực đầu cuối (end-to-end encryption and authentication) mới có thể bảo vệ khỏi tất cả những điều này.

Mặc dù các tính năng cấp thấp (triệt tiêu trùng lặp của TCP, mã kiểm tra của Ethernet, mã hóa WiFi) tự thân không thể cung cấp các tính năng đầu cuối mong muốn, chúng vẫn hữu ích vì chúng làm giảm xác suất xảy ra sự cố ở các tầng cao hơn. Chẳng hạn, các yêu cầu HTTP sẽ thường xuyên bị biến dạng nếu chúng ta không có TCP sắp xếp lại các gói tin đúng thứ tự. Chúng ta chỉ cần nhớ rằng các tính năng tin cậy cấp thấp tự thân không đủ để đảm bảo tính đúng đắn đầu cuối.

#### Áp dụng tư duy đầu cuối trong các hệ thống dữ liệu

Điều này đưa tôi quay lại luận điểm ban đầu của mình: chỉ vì một ứng dụng sử dụng một hệ thống dữ liệu cung cấp các tính chất an toàn tương đối mạnh, như giao dịch tuần tự hóa, không có nghĩa là ứng dụng được đảm bảo miễn nhiễm với mất mát hoặc hư hỏng dữ liệu. Bản thân ứng dụng cũng cần áp dụng các biện pháp đầu cuối, chẳng hạn như triệt tiêu trùng lặp.

Điều đó thật đáng tiếc, bởi các cơ chế chịu lỗi rất khó để làm cho đúng. Các cơ chế tin cậy cấp thấp, như những cơ chế trong TCP, hoạt động khá tốt, nên những lỗi cấp cao hơn còn sót lại xảy ra khá hiếm hoi. Sẽ thật tuyệt nếu gói gọn được bộ máy chịu lỗi cấp cao còn lại vào một lớp trừu tượng để mã ứng dụng không cần bận tâm đến nó — nhưng tôi e rằng chúng ta vẫn chưa tìm ra lớp trừu tượng phù hợp.

Giao dịch từ lâu đã được xem là một lớp trừu tượng tốt, và tôi thực sự tin rằng chúng hữu ích. Như đã thảo luận trong phần mở đầu Chương 7, chúng gom hàng loạt vấn đề có thể xảy ra (ghi đồng thời, vi phạm ràng buộc, sập nút, gián đoạn mạng, hỏng đĩa) và thu gọn lại thành hai kết quả có thể có: cam kết (commit) hoặc hủy bỏ (abort). Đó là một sự đơn giản hóa khổng lồ cho mô hình lập trình, nhưng tôi e rằng nó vẫn chưa đủ.

Giao dịch rất tốn kém, đặc biệt là khi chúng liên quan đến các công nghệ lưu trữ không đồng nhất (xem "Distributed Transactions in Practice" ở trang 360). Khi chúng ta từ chối dùng giao dịch phân tán vì chúng quá tốn kém, chúng ta lại phải tự cài đặt lại các cơ chế chịu lỗi trong mã ứng dụng. Như nhiều ví dụ xuyên suốt cuốn sách này đã chỉ ra, việc lập luận về xử lý đồng thời và lỗi cục bộ (partial failure) rất khó khăn và phản trực giác, nên tôi nghi ngờ rằng hầu hết các cơ chế ở cấp ứng dụng đều không hoạt động đúng đắn. Hệ quả là dữ liệu bị mất hoặc hư hỏng. Vì những lý do này, tôi nghĩ rất đáng để khám phá các lớp trừu tượng chịu lỗi giúp dễ dàng cung cấp các tính chất đúng đắn đầu cuối đặc thù cho ứng dụng, đồng thời vẫn duy trì hiệu năng tốt và đặc tính vận hành tốt trong môi trường phân tán quy mô lớn.

### Thực thi các ràng buộc (Enforcing Constraints)

Hãy cùng suy nghĩ về tính đúng đắn trong bối cảnh các ý tưởng xoay quanh việc tách rời cơ sở dữ liệu ("Tách rời cơ sở dữ liệu" ở trang 499). Chúng ta đã thấy rằng việc triệt tiêu trùng lặp đầu cuối có thể đạt được bằng một ID yêu cầu được truyền suốt từ client tới cơ sở dữ liệu ghi nhận thao tác ghi. Còn các loại ràng buộc khác thì sao?

Cụ thể, hãy tập trung vào *ràng buộc duy nhất* (uniqueness constraints) — chẳng hạn như ràng buộc mà chúng ta đã dựa vào trong Ví dụ 12-2. Trong mục "Constraints and uniqueness guarantees" ở trang 330, chúng ta đã thấy nhiều ví dụ khác về các tính năng ứng dụng cần thực thi tính duy nhất: tên người dùng hoặc địa chỉ email phải định danh duy nhất một người dùng, một dịch vụ lưu trữ tệp không thể có nhiều hơn một tệp cùng tên, và hai người không thể đặt cùng một chỗ ngồi trên chuyến bay hoặc trong rạp hát. Các loại ràng buộc khác cũng rất tương tự: chẳng hạn, đảm bảo số dư tài khoản không bao giờ âm, bạn không bán nhiều hàng hơn số lượng đang có trong kho, hoặc một phòng họp không có các lịch đặt chồng chéo nhau. Các kỹ thuật thực thi tính duy nhất thường cũng có thể được sử dụng cho những loại ràng buộc này.

#### Ràng buộc duy nhất đòi hỏi sự đồng thuận

Ở Chương 9, chúng ta đã thấy rằng trong môi trường phân tán, việc thực thi một ràng buộc duy nhất đòi hỏi sự đồng thuận (consensus): nếu có nhiều yêu cầu đồng thời mang cùng một giá trị, hệ thống bằng cách nào đó cần quyết định xem thao tác xung đột nào được chấp nhận, và từ chối các thao tác khác vì vi phạm ràng buộc.

Cách phổ biến nhất để đạt được sự đồng thuận này là chỉ định một nút duy nhất làm nút chính (leader), và giao cho nó phụ trách đưa ra mọi quyết định. Cách đó hoạt động ổn chừng nào bạn không ngại việc điều hướng mọi yêu cầu đi qua một nút duy nhất (ngay cả khi client đang ở nửa bên kia của thế giới), và chừng nào nút đó không gặp sự cố. Nếu bạn cần chịu được việc nút chính gặp sự cố, bạn lại quay về bài toán đồng thuận một lần nữa (xem "Single-leader replication and consensus" ở trang 367).

Việc kiểm tra tính duy nhất có thể được mở rộng theo chiều ngang bằng cách phân vùng dựa trên giá trị cần duy nhất. Ví dụ, nếu bạn cần đảm bảo tính duy nhất theo `request_id`, như trong Ví dụ 12-2, bạn có thể đảm bảo mọi yêu cầu có cùng `request_id` được định tuyến tới cùng một phân vùng (xem Chương 6). Nếu bạn cần tên người dùng phải duy nhất, bạn có thể phân vùng theo giá trị băm của tên người dùng.

Tuy nhiên, cơ chế nhân bản nhiều nút chính bất đồng bộ (asynchronous multi-master replication) bị loại trừ, vì có thể xảy ra chuyện các nút chính khác nhau đồng thời chấp nhận các thao tác ghi xung đột, và do đó các giá trị không còn duy nhất nữa (xem "Implementing Linearizable Systems" ở trang 332). Nếu bạn muốn có thể từ chối *ngay lập tức* bất kỳ thao tác ghi nào vi phạm ràng buộc, sự điều phối đồng bộ là không thể tránh khỏi [56].

#### Tính duy nhất trong truyền thông điệp dựa trên nhật ký

Nhật ký đảm bảo rằng tất cả các bên tiêu thụ đều nhìn thấy các thông điệp theo cùng một thứ tự — một đảm bảo có tên gọi hình thức là phát quảng bá thứ tự toàn phần (total order broadcast) và tương đương với sự đồng thuận (xem "Total Order Broadcast" ở trang 348). Trong cách tiếp cận cơ sở dữ liệu tách rời với truyền thông điệp dựa trên nhật ký, chúng ta có thể dùng một cách tiếp cận rất tương đồng để thực thi các ràng buộc duy nhất.

Một bộ xử lý luồng tiêu thụ tuần tự tất cả các thông điệp trong một phân vùng nhật ký trên một luồng (thread) duy nhất (xem "Logs compared to traditional messaging" ở trang 448). Do đó, nếu nhật ký được phân vùng dựa trên giá trị cần duy nhất, một bộ xử lý luồng có thể quyết định một cách rõ ràng và tất định xem thao tác nào trong số nhiều thao tác xung đột đến trước. Chẳng hạn, trong trường hợp nhiều người dùng cố gắng đăng ký cùng một tên người dùng [57]:

1. Mọi yêu cầu đăng ký tên người dùng được mã hóa thành một thông điệp, và được nối vào một phân vùng xác định bởi giá trị băm của tên người dùng.
2. Một bộ xử lý luồng đọc tuần tự các yêu cầu trong nhật ký, sử dụng một cơ sở dữ liệu cục bộ để theo dõi những tên người dùng nào đã bị chiếm. Với mỗi yêu cầu cho một tên người dùng còn trống, nó ghi nhận tên đó đã bị chiếm và phát một thông điệp thành công ra luồng đầu ra. Với mỗi yêu cầu cho một tên người dùng đã bị chiếm, nó phát một thông điệp từ chối ra luồng đầu ra.
3. Client đã yêu cầu tên người dùng theo dõi luồng đầu ra và chờ thông điệp thành công hoặc từ chối tương ứng với yêu cầu của mình.

Thuật toán này về cơ bản giống như trong mục "Implementing linearizable storage using total order broadcast" ở trang 350. Nó dễ dàng mở rộng tới thông lượng yêu cầu lớn bằng cách tăng số lượng phân vùng, vì mỗi phân vùng có thể được xử lý độc lập.

Cách tiếp cận này không chỉ hoạt động cho ràng buộc duy nhất, mà còn cho nhiều loại ràng buộc khác. Nguyên lý cơ bản của nó là bất kỳ thao tác ghi nào có khả năng xung đột đều được định tuyến tới cùng một phân vùng và được xử lý tuần tự. Như đã thảo luận trong "What is a conflict?" ở trang 174 và "Write Skew and Phantoms" ở trang 246, định nghĩa về xung đột có thể phụ thuộc vào ứng dụng, nhưng bộ xử lý luồng có thể dùng logic tùy ý để kiểm tra tính hợp lệ của một yêu cầu. Ý tưởng này tương tự như cách tiếp cận tiên phong của Bayou vào thập niên 1990 [58].

#### Xử lý yêu cầu đa phân vùng

Việc đảm bảo một thao tác được thực thi nguyên tử, trong khi vẫn thỏa mãn các ràng buộc, trở nên thú vị hơn khi có nhiều phân vùng tham gia. Trong Ví dụ 12-2, có khả năng liên quan tới ba phân vùng: phân vùng chứa `request_id`, phân vùng chứa tài khoản người nhận tiền, và phân vùng chứa tài khoản người trả tiền. Không có lý do gì khiến ba thứ đó phải nằm trên cùng một phân vùng, vì chúng hoàn toàn độc lập với nhau.

Trong cách tiếp cận truyền thống đối với cơ sở dữ liệu, việc thực thi giao dịch này đòi hỏi một cam kết nguyên tử trên cả ba phân vùng, điều này về bản chất ép nó vào một thứ tự toàn phần đối với tất cả các giao dịch khác trên bất kỳ phân vùng nào trong số đó. Vì giờ đây có sự điều phối liên phân vùng, các phân vùng khác nhau không còn có thể được xử lý độc lập nữa, nên thông lượng nhiều khả năng sẽ bị ảnh hưởng.

Tuy nhiên, hóa ra tính đúng đắn tương đương có thể đạt được với các nhật ký phân vùng, và *không cần* cam kết nguyên tử:

1. Yêu cầu chuyển tiền từ tài khoản A sang tài khoản B được client cấp cho một `request_id` duy nhất, và được nối vào một phân vùng nhật ký dựa trên `request_id`.
2. Một bộ xử lý luồng đọc nhật ký các yêu cầu. Với mỗi thông điệp yêu cầu, nó phát ra hai thông điệp tới các luồng đầu ra: một chỉ thị ghi nợ (debit) cho tài khoản người trả A (được phân vùng theo A), và một chỉ thị ghi có (credit) cho tài khoản người nhận B (được phân vùng theo B). `request_id` ban đầu được đính kèm trong các thông điệp phát ra đó.
3. Các bộ xử lý tiếp theo tiêu thụ các luồng chỉ thị ghi có và ghi nợ, khử trùng lặp theo `request_id`, và áp dụng các thay đổi vào số dư tài khoản.

Bước 1 và bước 2 là bắt buộc vì nếu client gửi trực tiếp các chỉ thị ghi có và ghi nợ, điều đó sẽ đòi hỏi một cam kết nguyên tử trên cả hai phân vùng để đảm bảo hoặc cả hai cùng xảy ra hoặc không cái nào xảy ra. Để tránh nhu cầu về một giao dịch phân tán, trước tiên chúng ta ghi nhật ký bền vững yêu cầu như một thông điệp duy nhất, và sau đó dẫn xuất các chỉ thị ghi có và ghi nợ từ thông điệp đầu tiên đó. Thao tác ghi đơn đối tượng (single-object writes) mang tính nguyên tử trong hầu hết mọi hệ thống dữ liệu (xem "Single-object writes" ở trang 230), và do đó yêu cầu hoặc xuất hiện trong nhật ký hoặc không, mà không cần bất kỳ cam kết nguyên tử đa phân vùng nào.

Nếu bộ xử lý luồng ở bước 2 gặp sự cố, nó tiếp tục xử lý từ điểm kiểm tra (checkpoint) gần nhất của mình. Khi làm vậy, nó không bỏ sót bất kỳ thông điệp yêu cầu nào, nhưng có thể xử lý lại một số yêu cầu nhiều lần và tạo ra các chỉ thị ghi có và ghi nợ trùng lặp. Tuy nhiên, vì nó mang tính tất định, nó sẽ chỉ tạo ra chính xác lại các chỉ thị đó, và các bộ xử lý ở bước 3 có thể dễ dàng khử trùng lặp chúng bằng `request_id` đầu cuối.

Nếu bạn muốn đảm bảo tài khoản người trả không bị thấu chi bởi giao dịch chuyển tiền này, bạn có thể có thêm một bộ xử lý luồng (được phân vùng theo số tài khoản người trả) duy trì số dư tài khoản và kiểm tra tính hợp lệ của các giao dịch. Chỉ những giao dịch hợp lệ mới được đưa vào nhật ký yêu cầu ở bước 1.

Bằng cách chia nhỏ giao dịch đa phân vùng thành hai giai đoạn được phân vùng khác nhau và sử dụng `request_id` đầu cuối, chúng ta đã đạt được cùng một tính chất đúng đắn (mỗi yêu cầu được áp dụng đúng một lần cho cả tài khoản người trả và người nhận), ngay cả khi có sự cố, và không cần dùng đến giao thức cam kết nguyên tử. Ý tưởng sử dụng nhiều giai đoạn được phân vùng khác nhau tương tự như những gì chúng ta đã thảo luận trong "Xử lý dữ liệu đa phân vùng" ở trang 514 (xem thêm "Concurrency control" ở trang 462).

### Tính kịp thời và Tính toàn vẹn (Timeliness and Integrity)

Một tính chất tiện lợi của các giao dịch là chúng thường có tính tuyến tính hóa (xem "Linearizability" ở trang 324): nghĩa là một bên ghi chờ cho đến khi giao dịch được cam kết, và ngay sau đó các thao tác ghi của nó hiển thị tức thì với mọi bên đọc. Điều này không đúng khi tách rời một thao tác qua nhiều giai đoạn của các bộ xử lý luồng: các bên tiêu thụ của một nhật ký vốn dĩ bất đồng bộ theo thiết kế, nên bên gửi không chờ cho đến khi thông điệp của nó được các bên tiêu thụ xử lý xong. Tuy nhiên, một client vẫn có thể chờ một thông điệp xuất hiện trên luồng đầu ra. Đây là điều chúng ta đã làm trong mục "Tính duy nhất trong truyền thông điệp dựa trên nhật ký" ở trang 522 khi kiểm tra xem một ràng buộc duy nhất có được thỏa mãn hay không.

Trong ví dụ này, tính đúng đắn của việc kiểm tra tính duy nhất không phụ thuộc vào việc bên gửi thông điệp có chờ kết quả hay không. Việc chờ đợi chỉ có mục đích thông báo đồng bộ cho bên gửi biết việc kiểm tra tính duy nhất có thành công hay không, nhưng thông báo này có thể được tách rời khỏi các hiệu ứng của việc xử lý thông điệp.

Tổng quát hơn, tôi nghĩ thuật ngữ *tính nhất quán* (consistency) đang gộp chung hai yêu cầu khác nhau mà chúng ta nên xem xét tách biệt:

*Tính kịp thời (Timeliness)*
: Tính kịp thời có nghĩa là đảm bảo người dùng quan sát hệ thống ở trạng thái cập nhật mới nhất. Trước đây chúng ta đã thấy rằng nếu người dùng đọc từ một bản sao dữ liệu cũ, họ có thể quan sát thấy hệ thống ở trạng thái bất nhất (xem "Problems with Replication Lag" ở trang 161). Tuy nhiên, sự bất nhất đó chỉ là *tạm thời*, và cuối cùng sẽ được giải quyết chỉ bằng cách chờ đợi và thử lại. Định lý CAP (xem "The Cost of Linearizability" ở trang 335) sử dụng *tính nhất quán* theo nghĩa tuyến tính hóa, vốn là một cách mạnh mẽ để đạt được tính kịp thời. Các tính chất kịp thời yếu hơn như nhất quán đọc-sau-khi-ghi (read-after-write consistency — xem "Reading Your Own Writes" ở trang 162) cũng có thể hữu ích.

*Tính toàn vẹn (Integrity)*
: Tính toàn vẹn có nghĩa là không có sự hư hỏng dữ liệu; tức là không mất dữ liệu, và không có dữ liệu mâu thuẫn hoặc sai lệch. Cụ thể, nếu một tập dữ liệu dẫn xuất nào đó được duy trì như một khung nhìn trên dữ liệu nền tảng (xem "Deriving current state from the event log" ở trang 458), phép dẫn xuất phải chính xác. Ví dụ, một chỉ mục cơ sở dữ liệu phải phản ánh chính xác nội dung của cơ sở dữ liệu — một chỉ mục bị thiếu mất một số bản ghi thì không mấy hữu ích.

Nếu tính toàn vẹn bị vi phạm, sự bất nhất là *vĩnh viễn*: chờ đợi và thử lại sẽ không thể sửa được lỗi hỏng cơ sở dữ liệu trong hầu hết các trường hợp. Thay vào đó, cần phải kiểm tra và sửa chữa tường minh. Trong bối cảnh các giao dịch ACID (xem "The Meaning of ACID" ở trang 223), tính nhất quán thường được hiểu là một dạng khái niệm toàn vẹn đặc thù cho ứng dụng. Tính nguyên tử và tính bền vững là những công cụ quan trọng để bảo toàn tính toàn vẹn.

Nói ngắn gọn thành khẩu hiệu: vi phạm tính kịp thời là *"tính nhất quán cuối cùng"* (eventual consistency), trong khi vi phạm tính toàn vẹn là *"tính bất nhất vĩnh viễn"* (perpetual inconsistency).

Tôi khẳng định rằng trong hầu hết các ứng dụng, *tính toàn vẹn quan trọng hơn tính kịp thời rất nhiều*. Vi phạm tính kịp thời có thể gây khó chịu và bối rối, nhưng vi phạm tính toàn vẹn có thể gây ra thảm họa. Ví dụ, trên sao kê thẻ tín dụng của bạn, chẳng có gì ngạc nhiên nếu một giao dịch bạn thực hiện trong vòng 24 giờ qua chưa xuất hiện — việc các hệ thống này có một độ trễ nhất định là bình thường. Chúng ta biết rằng các ngân hàng đối soát và thanh toán giao dịch bất đồng bộ, và tính kịp thời không quá quan trọng ở đây [3]. Tuy nhiên, sẽ rất tệ nếu số dư trên sao kê không bằng tổng các giao dịch cộng với số dư sao kê kỳ trước (lỗi cộng trừ), hoặc nếu một giao dịch đã trừ tiền của bạn nhưng không trả cho người bán (tiền biến mất). Những vấn đề như vậy sẽ là vi phạm tính toàn vẹn của hệ thống.

#### Tính đúng đắn của các hệ thống luồng dữ liệu

Các giao dịch ACID thường cung cấp cả đảm bảo về tính kịp thời (ví dụ: tính tuyến tính hóa) lẫn tính toàn vẹn (ví dụ: cam kết nguyên tử). Do đó, nếu bạn tiếp cận tính đúng đắn của ứng dụng dưới góc độ giao dịch ACID, sự phân biệt giữa tính kịp thời và tính toàn vẹn khá là không đáng kể.

Mặt khác, một tính chất thú vị của các hệ thống luồng dữ liệu dựa trên sự kiện mà chúng ta đã thảo luận trong chương này là chúng *tách rời tính kịp thời và tính toàn vẹn*. Khi xử lý các luồng sự kiện một cách bất đồng bộ, không có đảm bảo nào về tính kịp thời, trừ khi bạn chủ động xây dựng các bên tiêu thụ chờ thông điệp đến rồi mới trả về. Nhưng tính toàn vẹn thực chất lại là trọng tâm của các hệ thống luồng.

Ngữ nghĩa đúng một lần hoặc hiệu quả như một lần (xem "Fault Tolerance" ở trang 476) là một cơ chế để bảo toàn tính toàn vẹn. Nếu một sự kiện bị mất, hoặc nếu một sự kiện có hiệu lực hai lần, tính toàn vẹn của hệ thống dữ liệu có thể bị vi phạm. Do đó, việc giao thông điệp có khả năng chịu lỗi và triệt tiêu trùng lặp (ví dụ: các thao tác lũy đẳng) rất quan trọng để duy trì tính toàn vẹn của hệ thống dữ liệu khi đối mặt với sự cố.

Như chúng ta đã thấy trong phần trước, các hệ thống xử lý luồng đáng tin cậy có thể bảo toàn tính toàn vẹn mà không cần giao dịch phân tán và giao thức cam kết nguyên tử, nghĩa là chúng có tiềm năng đạt được tính đúng đắn tương đương với hiệu năng và độ vững chắc vận hành tốt hơn nhiều. Chúng ta đã đạt được tính toàn vẹn này thông qua sự kết hợp của các cơ chế:

- Biểu diễn nội dung của thao tác ghi dưới dạng một thông điệp duy nhất, thứ có thể dễ dàng được ghi một cách nguyên tử — một cách tiếp cận rất ăn khớp với event sourcing (xem "Event Sourcing" ở trang 457).
- Dẫn xuất tất cả các bản cập nhật trạng thái khác từ thông điệp duy nhất đó bằng các hàm dẫn xuất tất định, tương tự như thủ tục lưu trữ (xem "Actual Serial Execution" ở trang 252 và "Mã ứng dụng như một hàm dẫn xuất" ở trang 505).
- Truyền một ID yêu cầu do client tạo xuyên suốt tất cả các cấp độ xử lý này, cho phép triệt tiêu trùng lặp đầu cuối và tính lũy đẳng.
- Biến các thông điệp thành bất biến và cho phép dữ liệu dẫn xuất được xử lý lại theo thời gian, giúp việc phục hồi sau lỗi trở nên dễ dàng hơn (xem "Advantages of immutable events" ở trang 460).

Sự kết hợp các cơ chế này đối với tôi dường như là một hướng đi rất hứa hẹn để xây dựng các ứng dụng chịu lỗi trong tương lai.

#### Các ràng buộc được diễn giải lỏng lẻo (Loosely interpreted constraints)

Như đã thảo luận trước đó, việc thực thi một ràng buộc duy nhất đòi hỏi sự đồng thuận, thường được triển khai bằng cách điều hướng mọi sự kiện trong một phân vùng cụ thể đi qua một nút duy nhất. Giới hạn này là không thể tránh khỏi nếu chúng ta muốn dạng ràng buộc duy nhất truyền thống, và xử lý luồng cũng không thể né tránh nó.

Tuy nhiên, một điều nữa cần nhận ra là nhiều ứng dụng thực tế thực ra có thể vận hành ổn thỏa với những khái niệm về tính duy nhất lỏng lẻo hơn nhiều:

- Nếu hai người đồng thời đăng ký cùng một tên người dùng hoặc đặt cùng một chỗ ngồi, bạn có thể gửi cho một trong hai người một thông điệp xin lỗi và đề nghị họ chọn một tên hoặc chỗ khác. Loại thay đổi để sửa chữa một sai sót này được gọi là *giao dịch bù trừ* (compensating transaction) [59, 60].
- Nếu khách hàng đặt mua nhiều mặt hàng hơn số lượng bạn có trong kho, bạn có thể nhập thêm hàng, xin lỗi khách hàng vì sự chậm trễ và tặng họ một mã giảm giá. Thực chất đây cũng chính là việc bạn phải làm nếu, giả sử, một chiếc xe nâng cán qua một số mặt hàng trong kho, khiến số lượng hàng thực tế ít hơn số lượng bạn nghĩ mình đang có [61]. Do đó, quy trình xin lỗi vốn dĩ đã phải là một phần trong quy trình nghiệp vụ của bạn rồi, nên có lẽ không cần thiết phải đòi hỏi một ràng buộc tuyến tính hóa cho số lượng hàng tồn kho.
- Tương tự, nhiều hãng hàng không bán vượt số ghế (overbook) trên máy bay với kỳ vọng một số hành khách sẽ lỡ chuyến, và nhiều khách sạn nhận đặt vượt số phòng với kỳ vọng một số khách sẽ hủy phòng. Trong những trường hợp này, ràng buộc "mỗi người một ghế" bị cố tình vi phạm vì lý do kinh doanh, và các quy trình bù đắp (hoàn tiền, nâng hạng, bố trí phòng miễn phí ở khách sạn lân cận) được thiết lập để xử lý các tình huống cung không đủ cầu. Ngay cả khi không bán vượt số chỗ, các quy trình xin lỗi và bồi thường vẫn cần thiết để xử lý các chuyến bay bị hủy do thời tiết xấu hoặc nhân viên đình công — khắc phục những sự cố như vậy chỉ là một phần bình thường của việc kinh doanh [3].
- Nếu ai đó rút nhiều tiền hơn số tiền họ có trong tài khoản, ngân hàng có thể thu phí thấu chi và yêu cầu họ trả lại số tiền nợ. Bằng cách giới hạn tổng số tiền rút mỗi ngày, rủi ro cho ngân hàng được kiểm soát trong giới hạn.

Trong nhiều bối cảnh kinh doanh, việc tạm thời vi phạm một ràng buộc và khắc phục sau bằng cách xin lỗi thực ra là điều chấp nhận được. Chi phí của lời xin lỗi (tính bằng tiền hoặc uy tín) có thể khác nhau, nhưng thường khá thấp: bạn không thể thu hồi một email đã gửi, nhưng bạn có thể gửi một email tiếp theo để đính chính. Nếu bạn lỡ tính tiền thẻ tín dụng hai lần, bạn có thể hoàn lại một lần, và chi phí đối với bạn chỉ là phí xử lý giao dịch và có lẽ là một lời phàn nàn từ khách hàng. Một khi tiền mặt đã được chi ra từ máy ATM, bạn không thể trực tiếp lấy lại nó, mặc dù về nguyên tắc bạn có thể cử người thu hồi nợ đến đòi lại tiền nếu tài khoản bị thấu chi và khách hàng không chịu hoàn trả.

Chi phí của lời xin lỗi có chấp nhận được hay không là một quyết định kinh doanh. Nếu chấp nhận được, mô hình truyền thống kiểm tra mọi ràng buộc trước cả khi ghi dữ liệu là sự gò bó không cần thiết, và một ràng buộc tuyến tính hóa là không cần thiết. Hoàn toàn có thể là một lựa chọn hợp lý khi cứ tiến hành ghi một cách lạc quan (optimistically), và kiểm tra ràng buộc sau đó. Bạn vẫn có thể đảm bảo việc kiểm tra hợp lệ diễn ra *trước* khi làm những việc tốn kém để khắc phục, nhưng điều đó không hàm ý bạn phải kiểm tra hợp lệ trước cả khi ghi dữ liệu.

Những ứng dụng này *vẫn* đòi hỏi tính toàn vẹn: bạn sẽ không muốn làm mất một lượt đặt chỗ, hoặc để tiền biến mất do ghi có và ghi nợ không khớp. Nhưng chúng *không* đòi hỏi tính kịp thời trong việc thực thi ràng buộc: nếu bạn đã bán nhiều hàng hơn số lượng trong kho, bạn có thể vá lỗi sau đó bằng cách xin lỗi. Làm như vậy tương tự như các cách tiếp cận giải quyết xung đột mà chúng ta đã thảo luận trong "Handling Write Conflicts" ở trang 171.

#### Các hệ thống dữ liệu tránh điều phối (Coordination-avoiding data systems)

Giờ đây chúng ta đã có hai nhận xét thú vị:

1. Các hệ thống luồng dữ liệu có thể duy trì các đảm bảo về tính toàn vẹn trên dữ liệu dẫn xuất mà không cần cam kết nguyên tử, tính tuyến tính hóa hay điều phối đồng bộ liên phân vùng.
2. Mặc dù các ràng buộc duy nhất nghiêm ngặt đòi hỏi tính kịp thời và sự điều phối, nhiều ứng dụng thực tế lại hoàn toàn ổn với các ràng buộc lỏng lẻo có thể tạm thời bị vi phạm và sửa chữa sau, miễn là tính toàn vẹn được bảo toàn xuyên suốt.

Gộp hai nhận xét này lại có nghĩa là các hệ thống luồng dữ liệu có thể cung cấp các dịch vụ quản lý dữ liệu cho nhiều ứng dụng mà *không cần điều phối* (coordination), trong khi vẫn mang lại các đảm bảo tính toàn vẹn mạnh mẽ. Những *hệ thống dữ liệu tránh điều phối* như vậy có sức hấp dẫn rất lớn: chúng có thể đạt hiệu năng và khả năng chịu lỗi tốt hơn so với các hệ thống cần thực hiện điều phối đồng bộ [56].

Ví dụ, một hệ thống như vậy có thể vận hành phân tán trên nhiều trung tâm dữ liệu theo cấu hình nhiều nút chính (multi-leader), nhân bản bất đồng bộ giữa các vùng (regions). Bất kỳ một trung tâm dữ liệu nào cũng có thể tiếp tục hoạt động độc lập với các trung tâm khác, vì không cần sự điều phối đồng bộ liên vùng. Một hệ thống như thế sẽ có các đảm bảo tính kịp thời yếu — nó không thể đạt tính tuyến tính hóa nếu không đưa vào sự điều phối — nhưng nó vẫn có thể có các đảm bảo tính toàn vẹn mạnh mẽ.

Trong bối cảnh này, các giao dịch tuần tự hóa vẫn hữu ích như một phần của việc duy trì trạng thái dẫn xuất, nhưng chúng có thể chạy trong một phạm vi nhỏ nơi chúng hoạt động tốt [8]. Các giao dịch phân tán không đồng nhất như giao dịch XA (xem "Distributed Transactions in Practice" ở trang 360) không còn cần thiết nữa. Sự điều phối đồng bộ vẫn có thể được đưa vào ở những nơi thực sự cần thiết (ví dụ để thực thi các ràng buộc nghiêm ngặt trước một thao tác không thể phục hồi), nhưng không cần thiết phải bắt mọi thứ trả giá cho sự điều phối nếu chỉ một phần nhỏ của ứng dụng cần đến nó [43].

Một cách nhìn khác về sự điều phối và các ràng buộc: chúng làm giảm số lời xin lỗi bạn phải đưa ra do sự bất nhất, nhưng cũng có khả năng làm giảm hiệu năng và tính sẵn sàng của hệ thống, và do đó có khả năng làm *tăng* số lời xin lỗi bạn phải đưa ra do sự cố ngừng hoạt động. Bạn không thể giảm số lời xin lỗi xuống bằng không, nhưng bạn có thể hướng tới việc tìm ra sự đánh đổi tốt nhất cho nhu cầu của mình — điểm ngọt (sweet spot) nơi không có quá nhiều sự bất nhất lẫn quá nhiều vấn đề về tính sẵn sàng.

### Tin tưởng, nhưng phải kiểm chứng (Trust, but Verify)

Mọi cuộc thảo luận của chúng ta về tính đúng đắn, tính toàn vẹn và khả năng chịu lỗi đều dựa trên giả định rằng một số thứ có thể hỏng, nhưng những thứ khác thì không. Chúng ta gọi những giả định này là *mô hình hệ thống* (system model — xem "Mapping system models to the real world" ở trang 309): chẳng hạn, chúng ta nên giả định rằng các tiến trình có thể bị sập, máy móc có thể đột ngột mất điện, và mạng có thể làm trễ hoặc đánh rơi thông điệp một cách tùy ý. Nhưng chúng ta có thể giả định rằng dữ liệu đã ghi ra đĩa sẽ không bị mất sau `fsync`, dữ liệu trong bộ nhớ không bị hỏng, và phép nhân của CPU luôn trả về kết quả đúng.

Những giả định này khá hợp lý, vì chúng đúng trong hầu hết thời gian, và sẽ rất khó làm được việc gì nếu chúng ta cứ phải liên tục lo lắng về việc máy tính của mình tính sai. Theo truyền thống, các mô hình hệ thống áp dụng cách tiếp cận nhị phân đối với lỗi: chúng ta giả định một số thứ *có thể* xảy ra, và một số thứ khác *không bao giờ* xảy ra. Trong thực tế, đó là vấn đề xác suất: một số thứ dễ xảy ra hơn, những thứ khác ít khả năng xảy ra hơn. Câu hỏi đặt ra là liệu những vi phạm đối với giả định của chúng ta có xảy ra đủ thường xuyên đến mức chúng ta có thể gặp phải trong thực tế hay không.

Chúng ta đã thấy dữ liệu có thể bị hỏng khi nằm yên không đụng tới trên đĩa (xem "Replication and Durability" ở trang 227), và sự hư hỏng dữ liệu trên mạng đôi khi có thể qua mặt được mã kiểm tra TCP (xem "Weak forms of lying" ở trang 306). Có lẽ đây là điều chúng ta nên chú ý nhiều hơn?

Một ứng dụng mà tôi từng làm việc trước đây có thu thập báo cáo sự cố (crash reports) từ các client, và một số báo cáo chúng tôi nhận được chỉ có thể giải thích bằng hiện tượng lật bit ngẫu nhiên (random bit-flips) trong bộ nhớ của các thiết bị đó. Nghe có vẻ khó tin, nhưng nếu bạn có đủ nhiều thiết bị đang chạy phần mềm của mình, ngay cả những điều cực kỳ khó xảy ra cũng thực sự xảy ra. Bên cạnh lỗi hỏng bộ nhớ ngẫu nhiên do lỗi phần cứng hoặc bức xạ, một số mẫu hình truy cập bộ nhớ bệnh lý nhất định có thể làm lật bit ngay cả trong bộ nhớ không hề có lỗi phần cứng [62] — một hiệu ứng có thể bị lợi dụng để phá vỡ các cơ chế bảo mật trong hệ điều hành [63] (kỹ thuật này được gọi là *rowhammer*). Một khi bạn nhìn kỹ vào, phần cứng không hẳn là lớp trừu tượng hoàn hảo như vẻ ngoài của nó. Nói cho rõ, hiện tượng lật bit ngẫu nhiên vẫn rất hiếm trên phần cứng hiện đại [64]. Tôi chỉ muốn chỉ ra rằng chúng không nằm ngoài khả năng có thể xảy ra, và vì vậy chúng xứng đáng nhận được sự chú ý.

#### Duy trì tính toàn vẹn khi đối mặt với lỗi phần mềm

Bên cạnh những vấn đề phần cứng như vậy, luôn có rủi ro từ lỗi phần mềm (software bugs), thứ sẽ không bị phát hiện bởi các mã kiểm tra cấp thấp của mạng, bộ nhớ hay hệ thống tệp. Ngay cả những phần mềm cơ sở dữ liệu được sử dụng rộng rãi cũng có lỗi: chính mắt tôi đã chứng kiến các trường hợp MySQL thất bại trong việc duy trì đúng ràng buộc duy nhất [65] và mức cô lập tuần tự hóa của PostgreSQL biểu hiện bất thường lệch ghi (write skew anomalies) [66], mặc dù MySQL và PostgreSQL đều là những cơ sở dữ liệu vững chắc, được đánh giá cao và đã qua thử lửa bởi nhiều người trong nhiều năm. Ở các phần mềm ít trưởng thành hơn, tình hình có khả năng còn tệ hơn nhiều. Bất chấp những nỗ lực đáng kể trong việc thiết kế cẩn thận, kiểm thử và rà soát mã nguồn, lỗi vẫn len lỏi vào được. Dù chúng hiếm gặp và cuối cùng cũng được tìm thấy rồi sửa chữa, vẫn tồn tại một khoảng thời gian mà những lỗi đó có thể làm hỏng dữ liệu.

Khi nói đến mã ứng dụng, chúng ta phải giả định có *nhiều* lỗi hơn nữa, vì hầu hết các ứng dụng không nhận được mức độ rà soát và kiểm thử gần bằng mã nguồn cơ sở dữ liệu. Nhiều ứng dụng thậm chí còn không sử dụng đúng các tính năng mà cơ sở dữ liệu cung cấp để bảo toàn tính toàn vẹn, như khóa ngoại (foreign key) hoặc ràng buộc duy nhất [36]. Tính nhất quán theo nghĩa của ACID (xem "Consistency" ở trang 224) dựa trên ý tưởng rằng cơ sở dữ liệu khởi đầu ở một trạng thái nhất quán, và một giao dịch biến đổi nó từ trạng thái nhất quán này sang một trạng thái nhất quán khác. Do đó, chúng ta kỳ vọng cơ sở dữ liệu luôn ở trong trạng thái nhất quán. Tuy nhiên, khái niệm này chỉ có ý nghĩa nếu bạn giả định rằng giao dịch không có lỗi. Nếu ứng dụng sử dụng cơ sở dữ liệu sai cách theo một phương diện nào đó, chẳng hạn sử dụng một mức cô lập yếu một cách thiếu an toàn, tính toàn vẹn của cơ sở dữ liệu không thể được đảm bảo.

#### Đừng chỉ mù quáng tin vào những gì họ hứa

Với việc cả phần cứng lẫn phần mềm không phải lúc nào cũng đạt được sự lý tưởng như chúng ta mong muốn, dường như sự hư hỏng dữ liệu là điều sớm muộn cũng không thể tránh khỏi. Do đó, ít nhất chúng ta nên có cách phát hiện xem dữ liệu có bị hỏng hay không để có thể sửa chữa nó và cố gắng truy tìm nguồn gốc của lỗi.

Việc kiểm tra tính toàn vẹn của dữ liệu được gọi là *kiểm toán* (auditing). Như đã thảo luận trong "Advantages of immutable events" ở trang 460, kiểm toán không chỉ dành cho các ứng dụng tài chính. Tuy nhiên, khả năng kiểm toán (auditability) cực kỳ quan trọng trong tài chính chính xác là vì mọi người đều biết sai sót luôn xảy ra, và tất cả chúng ta đều nhận thức được sự cần thiết phải phát hiện và khắc phục vấn đề.

Các hệ thống trưởng thành cũng có xu hướng cân nhắc khả năng những điều khó xảy ra lại trục trặc, và quản lý rủi ro đó. Chẳng hạn, các hệ thống lưu trữ quy mô lớn như HDFS và Amazon S3 không tin tưởng hoàn toàn vào ổ đĩa: chúng chạy các tiến trình nền liên tục đọc lại các tệp, so sánh chúng với các bản sao khác và di chuyển tệp từ đĩa này sang đĩa khác, nhằm giảm thiểu rủi ro hư hỏng âm thầm (silent corruption) [67]. Nếu bạn muốn chắc chắn rằng dữ liệu của mình vẫn còn ở đó, bạn phải thực sự đọc nó lên và kiểm tra. Phần lớn thời gian nó vẫn sẽ ở đó, nhưng nếu không, bạn thực sự muốn phát hiện ra điều đó sớm hơn là muộn. Theo cùng lập luận đó, điều quan trọng là thỉnh thoảng hãy thử khôi phục từ các bản sao lưu (backups) của bạn — nếu không, bạn có thể chỉ phát hiện ra bản sao lưu của mình bị hỏng khi đã quá muộn và bạn đã mất dữ liệu. Đừng chỉ mù quáng tin rằng mọi thứ đều đang hoạt động ổn.

#### Văn hóa kiểm chứng

Các hệ thống như HDFS và S3 vẫn phải giả định rằng ổ đĩa hoạt động đúng trong hầu hết thời gian — đó là một giả định hợp lý, nhưng không đồng nghĩa với việc giả định chúng *luôn luôn* hoạt động đúng. Tuy nhiên, hiện nay không có nhiều hệ thống áp dụng cách tiếp cận "tin tưởng, nhưng phải kiểm chứng" theo kiểu liên tục tự kiểm toán chính mình như vậy. Nhiều hệ thống mặc định rằng các đảm bảo đúng đắn là tuyệt đối và không hề dự phòng cho khả năng xảy ra hư hỏng dữ liệu hiếm gặp. Tôi hy vọng trong tương lai chúng ta sẽ thấy nhiều hệ thống tự xác thực (self-validating) hoặc tự kiểm toán (self-auditing) hơn, liên tục tự kiểm tra tính toàn vẹn của chính mình thay vì dựa vào niềm tin mù quáng [68].

Tôi e rằng văn hóa của các cơ sở dữ liệu ACID đã dẫn chúng ta tới việc phát triển ứng dụng trên nền tảng tin tưởng mù quáng vào công nghệ (như cơ chế giao dịch), và bỏ qua bất kỳ hình thức kiểm toán nào trong quá trình đó. Vì công nghệ chúng ta tin tưởng hoạt động đủ tốt trong hầu hết thời gian, các cơ chế kiểm toán không được coi là đáng để đầu tư. Nhưng rồi bối cảnh cơ sở dữ liệu đã thay đổi: các đảm bảo nhất quán yếu hơn trở thành chuẩn mực dưới ngọn cờ NoSQL, và các công nghệ lưu trữ ít trưởng thành hơn được sử dụng rộng rãi. Thế nhưng, vì các cơ chế kiểm toán chưa được phát triển, chúng ta vẫn tiếp tục xây dựng ứng dụng trên nền tảng niềm tin mù quáng, mặc dù cách tiếp cận này giờ đây đã trở nên nguy hiểm hơn nhiều. Hãy dành một chút thời gian suy nghĩ về việc thiết kế hướng tới khả năng kiểm toán.

#### Thiết kế hướng tới khả năng kiểm toán (Designing for auditability)

Nếu một giao dịch làm thay đổi nhiều đối tượng trong cơ sở dữ liệu, rất khó để nói sau khi sự việc đã rồi rằng giao dịch đó có ý nghĩa gì. Ngay cả khi bạn thu thập nhật ký giao dịch (xem "Change Data Capture" ở trang 454), các thao tác chèn, cập nhật và xóa trong nhiều bảng khác nhau không nhất thiết mang lại bức tranh rõ ràng về *lý do* những thay đổi đó được thực hiện. Lời gọi logic ứng dụng đã quyết định các thay đổi đó chỉ mang tính thoáng qua và không thể tái tạo lại được.

Ngược lại, các hệ thống dựa trên sự kiện có thể cung cấp khả năng kiểm toán tốt hơn. Trong cách tiếp cận event sourcing, đầu vào của người dùng vào hệ thống được biểu diễn dưới dạng một sự kiện bất biến duy nhất, và mọi cập nhật trạng thái phát sinh đều được dẫn xuất từ sự kiện đó. Phép dẫn xuất có thể được làm cho tất định và lặp lại được, sao cho việc chạy cùng một nhật ký sự kiện qua cùng một phiên bản mã dẫn xuất sẽ cho ra cùng các bản cập nhật trạng thái. Việc tường minh hóa luồng dữ liệu (xem "Philosophy of batch process outputs" ở trang 413) giúp nguồn gốc dữ liệu (provenance) rõ ràng hơn nhiều, từ đó khiến việc kiểm tra tính toàn vẹn trở nên khả thi hơn nhiều.

Đối với nhật ký sự kiện, chúng ta có thể dùng hàm băm để kiểm tra xem bộ lưu trữ sự kiện có bị hỏng hay không. Đối với bất kỳ trạng thái dẫn xuất nào, chúng ta có thể chạy lại các bộ xử lý theo lô và theo luồng đã dẫn xuất nó từ nhật ký sự kiện để kiểm tra xem có nhận được cùng một kết quả hay không, hoặc thậm chí chạy một phép dẫn xuất dự phòng song song.

Một luồng dữ liệu tất định và được định nghĩa rõ ràng cũng giúp việc gỡ lỗi và truy vết quá trình thực thi của hệ thống để xác định nguyên nhân hành vi dễ dàng hơn [4, 69]. Nếu có điều gì bất ngờ xảy ra, việc có năng lực chẩn đoán để tái tạo chính xác hoàn cảnh đã dẫn đến sự kiện bất ngờ đó — một dạng năng lực gỡ lỗi du hành thời gian (time-travel debugging) — là vô cùng giá trị.

#### Một lần nữa về lập luận đầu cuối

Nếu chúng ta không thể tin tưởng hoàn toàn rằng từng thành phần riêng lẻ của hệ thống sẽ miễn nhiễm với hư hỏng — rằng mọi phần cứng đều không có lỗi và mọi phần mềm đều không có bug — thì ít nhất chúng ta phải định kỳ kiểm tra tính toàn vẹn của dữ liệu. Nếu không kiểm tra, chúng ta sẽ không phát hiện ra hư hỏng cho đến khi quá muộn và nó đã gây ra thiệt hại ở hạ nguồn, lúc đó việc truy tìm nguyên nhân sẽ khó khăn và tốn kém hơn nhiều.

Việc kiểm tra tính toàn vẹn của các hệ thống dữ liệu tốt nhất nên được thực hiện theo cách đầu cuối (xem "Lập luận đầu cuối cho cơ sở dữ liệu" ở trang 516): càng đưa được nhiều hệ thống vào một phép kiểm tra tính toàn vẹn, càng ít cơ hội để sự hư hỏng lọt lưới tại một công đoạn nào đó trong quy trình. Nếu chúng ta có thể kiểm tra rằng toàn bộ một đường ống dữ liệu dẫn xuất là đúng đắn từ đầu đến cuối, thì mọi ổ đĩa, mạng lưới, dịch vụ và thuật toán dọc theo đường đi đều được bao hàm ngầm định trong phép kiểm tra đó.

Việc có các phép kiểm tra tính toàn vẹn đầu cuối liên tục mang lại cho bạn sự tự tin cao hơn về tính đúng đắn của hệ thống, điều này ngược lại cho phép bạn tiến bước nhanh hơn [70]. Giống như kiểm thử tự động (automated testing), kiểm toán làm tăng khả năng phát hiện lỗi nhanh chóng, và do đó giảm thiểu rủi ro rằng một thay đổi đối với hệ thống hoặc một công nghệ lưu trữ mới sẽ gây ra thiệt hại. Nếu không sợ thực hiện thay đổi, bạn có thể giúp ứng dụng tiến hóa tốt hơn nhiều để đáp ứng các yêu cầu thay đổi.

#### Các công cụ cho hệ thống dữ liệu có khả năng kiểm toán

Hiện tại, không nhiều hệ thống dữ liệu đặt khả năng kiểm toán làm mối quan tâm hàng đầu. Một số ứng dụng tự triển khai cơ chế kiểm toán riêng, chẳng hạn bằng cách ghi nhật ký mọi thay đổi vào một bảng kiểm toán (audit table) riêng biệt, nhưng việc đảm bảo tính toàn vẹn của nhật ký kiểm toán và trạng thái cơ sở dữ liệu vẫn còn khó khăn. Một nhật ký giao dịch có thể được làm cho chống giả mạo (tamper-proof) bằng cách định kỳ ký số nó bằng mô-đun bảo mật phần cứng (hardware security module), nhưng điều đó không đảm bảo rằng ngay từ đầu các giao dịch đúng đã đi vào nhật ký.

Sẽ rất thú vị nếu sử dụng các công cụ mật mã học để *chứng minh* tính toàn vẹn của một hệ thống theo cách vững chắc trước hàng loạt vấn đề phần cứng và phần mềm, và thậm chí trước các hành vi ác ý tiềm tàng. Tiền mã hóa (cryptocurrencies), chuỗi khối (blockchains) và các công nghệ sổ cái phân tán (distributed ledger) như Bitcoin, Ethereum, Ripple, Stellar và nhiều hệ thống khác [71, 72, 73] đã ra đời để khám phá lĩnh vực này.

Tôi không đủ chuyên môn để bình luận về giá trị của các công nghệ này với tư cách là tiền tệ hay cơ chế giao kết hợp đồng. Tuy nhiên, dưới góc độ hệ thống dữ liệu, chúng chứa đựng một số ý tưởng thú vị. Về bản chất, chúng là các cơ sở dữ liệu phân tán, có mô hình dữ liệu và cơ chế giao dịch, trong đó các bản sao khác nhau có thể được lưu trữ bởi các tổ chức không tin tưởng lẫn nhau. Các bản sao liên tục kiểm tra tính toàn vẹn của nhau và sử dụng giao thức đồng thuận để thống nhất về các giao dịch cần được thực thi.

Tôi hơi hoài nghi về khía cạnh chịu lỗi Byzantine của các công nghệ này (xem "Byzantine Faults" ở trang 304), và tôi thấy kỹ thuật bằng chứng công việc (proof of work — ví dụ như đào Bitcoin) cực kỳ lãng phí. Thông lượng giao dịch của Bitcoin khá thấp, mặc dù vì lý do chính trị và kinh tế nhiều hơn là lý do kỹ thuật. Tuy nhiên, khía cạnh kiểm tra tính toàn vẹn lại rất thú vị.

Việc kiểm toán và kiểm tra tính toàn vẹn bằng mật mã thường dựa vào *cây Merkle* (Merkle trees) [74], là các cây chứa giá trị băm có thể được dùng để chứng minh một cách hiệu quả rằng một bản ghi xuất hiện trong một tập dữ liệu nào đó (và một vài thứ khác). Bên ngoài cơn sốt tiền mã hóa, *tính minh bạch chứng chỉ* (certificate transparency) là một công nghệ bảo mật dựa vào cây Merkle để kiểm tra tính hợp lệ của các chứng chỉ TLS/SSL [75, 76].

Tôi có thể hình dung các thuật toán kiểm tra tính toàn vẹn và kiểm toán, giống như các thuật toán của tính minh bạch chứng chỉ và sổ cái phân tán, sẽ trở nên được sử dụng rộng rãi hơn trong các hệ thống dữ liệu nói chung. Sẽ cần một số công sức để làm cho chúng có khả năng mở rộng ngang bằng với các hệ thống không có kiểm toán mật mã, và giữ cho chi phí hiệu năng phụ trội ở mức thấp nhất có thể. Nhưng tôi nghĩ đây là một lĩnh vực thú vị đáng theo dõi trong tương lai.

---

## Làm điều đúng đắn (Doing the Right Thing)

Trong phần cuối cùng của cuốn sách này, tôi muốn lùi lại một bước. Xuyên suốt cuốn sách, chúng ta đã xem xét hàng loạt kiến trúc khác nhau cho các hệ thống dữ liệu, đánh giá ưu nhược điểm của chúng, và khám phá các kỹ thuật để xây dựng ứng dụng đáng tin cậy, có khả năng mở rộng và dễ bảo trì. Tuy nhiên, chúng ta đã bỏ sót một phần quan trọng và căn bản của cuộc thảo luận, điều mà giờ đây tôi muốn bổ sung vào.

Mỗi hệ thống được xây dựng vì một mục đích; mỗi hành động chúng ta thực hiện đều có cả những hệ quả có chủ đích lẫn không chủ đích. Mục đích có thể đơn giản chỉ là kiếm tiền, nhưng hệ quả đối với thế giới có thể vươn xa hơn rất nhiều so với mục đích ban đầu đó. Chúng ta, những kỹ sư xây dựng nên các hệ thống này, có trách nhiệm cân nhắc kỹ lưỡng những hệ quả đó và quyết định một cách có ý thức xem chúng ta muốn sống trong một thế giới như thế nào.

Chúng ta nói về dữ liệu như một thứ trừu tượng, nhưng hãy nhớ rằng nhiều tập dữ liệu là *về con người*: hành vi của họ, sở thích của họ, danh tính của họ. Chúng ta phải đối xử với dữ liệu đó bằng lòng nhân ái và sự tôn trọng. Người dùng cũng là con người, và phẩm giá con người là tối thượng.

Phát triển phần mềm ngày càng liên quan đến việc đưa ra những lựa chọn đạo đức quan trọng. Đã có những bộ quy tắc hướng dẫn giúp các kỹ sư phần mềm định hướng trong những vấn đề này, chẳng hạn như Bộ Quy tắc Đạo đức và Thực hành Nghề nghiệp Kỹ thuật Phần mềm của ACM [77], nhưng chúng hiếm khi được thảo luận, áp dụng và thực thi trong thực tế. Kết quả là các kỹ sư và quản lý sản phẩm đôi khi có thái độ rất hời hợt đối với quyền riêng tư và những hệ quả tiêu cực tiềm ẩn của sản phẩm [78, 79, 80].

Một công nghệ tự thân nó không tốt hay xấu — điều quan trọng là cách nó được sử dụng và cách nó tác động đến con người. Điều này đúng với một hệ thống phần mềm như công cụ tìm kiếm, không khác gì với một vũ khí như khẩu súng. Tôi nghĩ không đủ nếu kỹ sư phần mềm chỉ tập trung độc quyền vào công nghệ và phớt lờ hệ quả của nó: trách nhiệm đạo đức cũng là phần chúng ta phải gánh vác. Lập luận về đạo đức rất khó, nhưng nó quá quan trọng để có thể làm ngơ.

### Phân tích dự đoán (Predictive Analytics)

Ví dụ, phân tích dự đoán (predictive analytics) là một phần lớn trong cơn sốt "Dữ liệu lớn" (Big Data). Dùng phân tích dữ liệu để dự báo thời tiết, hay sự lây lan của dịch bệnh, là một chuyện [81]; dự đoán xem một phạm nhân có khả năng tái phạm hay không, một người xin vay vốn có khả năng vỡ nợ hay không, hay một khách hàng bảo hiểm có khả năng đòi bồi thường tốn kém hay không, lại là chuyện hoàn toàn khác. Những việc sau có tác động trực tiếp đến cuộc sống của từng cá nhân con người.

Đương nhiên, các mạng lưới thanh toán muốn ngăn chặn giao dịch gian lận, ngân hàng muốn tránh các khoản nợ xấu, hãng hàng không muốn ngăn chặn không tặc, và công ty muốn tránh tuyển phải những người kém hiệu quả hoặc không đáng tin cậy. Theo quan điểm của họ, chi phí của một cơ hội kinh doanh bị bỏ lỡ là thấp, nhưng chi phí của một khoản nợ xấu hoặc một nhân viên có vấn đề lại cao hơn nhiều, nên việc các tổ chức muốn thận trọng là điều tự nhiên. Khi còn nghi ngờ, họ thà nói *không* còn hơn.

Tuy nhiên, khi việc ra quyết định bằng thuật toán trở nên phổ biến hơn, một người bị một thuật toán nào đó gán nhãn (chính xác hoặc sai lầm) là có rủi ro cao có thể phải hứng chịu hàng loạt quyết định "không" như vậy. Việc bị loại trừ một cách có hệ thống khỏi cơ hội việc làm, đi lại bằng đường hàng không, bảo hiểm, thuê nhà, dịch vụ tài chính và các khía cạnh thiết yếu khác của xã hội là một sự hạn chế lớn đối với tự do cá nhân đến mức nó được gọi là *"nhà tù thuật toán"* (algorithmic prison) [82]. Ở các quốc gia tôn trọng nhân quyền, hệ thống tư pháp hình sự suy đoán vô tội cho đến khi chứng minh được có tội; ngược lại, các hệ thống tự động có thể loại trừ một người khỏi việc tham gia xã hội một cách có hệ thống và tùy tiện mà không cần bất kỳ bằng chứng phạm tội nào, và gần như không có cơ hội kháng cáo.

#### Thiên kiến và phân biệt đối xử

Các quyết định do thuật toán đưa ra không nhất thiết tốt hơn hay tệ hơn các quyết định do con người đưa ra. Mỗi người đều có khả năng mang những thiên kiến (biases), ngay cả khi họ chủ động cố gắng chống lại chúng, và các thông lệ phân biệt đối xử có thể trở nên thể chế hóa về mặt văn hóa. Có niềm hy vọng rằng việc dựa các quyết định trên dữ liệu, thay vì đánh giá chủ quan và cảm tính của con người, có thể công bằng hơn và mang lại cơ hội tốt hơn cho những người thường bị bỏ qua trong hệ thống truyền thống [83].

Khi phát triển các hệ thống phân tích dự đoán, chúng ta không chỉ tự động hóa quyết định của con người bằng cách dùng phần mềm để quy định các luật khi nào nói có hoặc không; chúng ta thậm chí còn để chính các quy luật đó được suy luận ra từ dữ liệu. Tuy nhiên, các mẫu hình mà những hệ thống này học được rất mờ ám: ngay cả khi có một mối tương quan nào đó trong dữ liệu, chúng ta cũng có thể không biết tại sao. Nếu có một thiên kiến có hệ thống trong đầu vào của thuật toán, hệ thống nhiều khả năng sẽ học và khuếch đại thiên kiến đó ở đầu ra [84].

Ở nhiều quốc gia, luật chống phân biệt đối xử nghiêm cấm việc đối xử khác biệt với mọi người dựa trên các đặc điểm được bảo vệ như sắc tộc, tuổi tác, giới tính, xu hướng tính dục, tình trạng khuyết tật hoặc tín ngưỡng. Các đặc trưng khác trong dữ liệu của một người có thể được phân tích, nhưng điều gì xảy ra nếu chúng có tương quan với các đặc điểm được bảo vệ? Chẳng hạn, ở những khu dân cư bị phân tách về mặt chủng tộc, mã bưu chính (postal code) hoặc thậm chí địa chỉ IP của một người là yếu tố dự đoán rất mạnh về chủng tộc.

Đặt vấn đề như vậy, thật nực cười khi tin rằng một thuật toán bằng cách nào đó có thể nhận dữ liệu đầu vào thiên lệch và tạo ra đầu ra công bằng, vô tư từ đó [85]. Thế nhưng niềm tin này dường như lại thường được ngầm hiểu bởi những người ủng hộ việc ra quyết định dựa trên dữ liệu, một thái độ từng bị châm biếm là *"học máy giống như rửa tiền cho thiên kiến"* [86]. Các hệ thống phân tích dự đoán chỉ đơn thuần ngoại suy từ quá khứ; nếu quá khứ có sự phân biệt đối xử, chúng sẽ mã hóa sự phân biệt đối xử đó thành quy luật. Nếu chúng ta muốn tương lai tốt đẹp hơn quá khứ, trí tưởng tượng đạo đức là điều bắt buộc, và đó là thứ chỉ con người mới có thể cung cấp [87]. Dữ liệu và mô hình phải là công cụ của chúng ta, chứ không phải ông chủ của chúng ta.

#### Trách nhiệm và giải trình

Việc ra quyết định tự động mở ra câu hỏi về trách nhiệm và trách nhiệm giải trình (accountability) [87]. Nếu một con người mắc sai lầm, họ có thể phải chịu trách nhiệm, và người bị ảnh hưởng bởi quyết định đó có thể khiếu nại. Thuật toán cũng mắc sai lầm, nhưng ai là người chịu trách nhiệm nếu chúng làm sai [88]? Khi một chiếc xe tự lái gây ra tai nạn, ai chịu trách nhiệm? Nếu một thuật toán chấm điểm tín dụng tự động phân biệt đối xử có hệ thống đối với những người thuộc một chủng tộc hoặc tôn giáo cụ thể, có cách nào để khiếu nại cứu xét không? Nếu một quyết định của hệ thống học máy của bạn bị tòa án xem xét lại, bạn có thể giải thích cho thẩm phán hiểu thuật toán đã đưa ra quyết định đó như thế nào không?

Các cơ quan xếp hạng tín dụng là một ví dụ lâu đời về việc thu thập dữ liệu để đưa ra quyết định về con người. Điểm tín dụng xấu khiến cuộc sống trở nên khó khăn, nhưng ít nhất điểm tín dụng thông thường được dựa trên các dữ kiện liên quan về lịch sử vay mượn thực tế của một người, và mọi sai sót trong hồ sơ đều có thể được đính chính (mặc dù các cơ quan này thường không làm việc đó trở nên dễ dàng). Tuy nhiên, các thuật toán chấm điểm dựa trên học máy thường sử dụng phạm vi đầu vào rộng hơn nhiều và mờ ám hơn nhiều, khiến việc hiểu một quyết định cụ thể đã hình thành như thế nào và liệu ai đó có đang bị đối xử bất công hay phân biệt đối xử hay không trở nên khó khăn hơn [89]. Một điểm tín dụng tóm tắt câu hỏi *"Trong quá khứ bạn đã hành xử thế nào?"* trong khi phân tích dự đoán thường hoạt động trên cơ sở *"Ai giống bạn, và những người giống bạn đã hành xử thế nào trong quá khứ?"*

Việc đánh đồng với hành vi của người khác hàm ý việc rập khuôn (stereotyping) con người, ví dụ dựa trên nơi họ sống (một đại diện rất sát cho chủng tộc và tầng lớp kinh tế xã hội). Vậy còn những người bị xếp nhầm vào nhóm không đúng thì sao? Hơn nữa, nếu một quyết định bị sai do dữ liệu sai lệch, việc khiếu nại sửa sai gần như là bất khả thi [87].

Rất nhiều dữ liệu mang bản chất thống kê, nghĩa là ngay cả khi phân phối xác suất trên tổng thể là đúng, các trường hợp cá nhân vẫn hoàn toàn có thể sai. Ví dụ, nếu tuổi thọ trung bình ở quốc gia của bạn là 80 tuổi, điều đó không có nghĩa là bạn được kỳ vọng sẽ lăn ra chết đúng vào sinh nhật lần thứ 80 của mình. Từ con số trung bình và phân phối xác suất, bạn không thể nói trước được nhiều về độ tuổi mà một cá nhân cụ thể sẽ sống tới. Tương tự, đầu ra của một hệ thống dự đoán mang tính xác suất và hoàn toàn có thể sai trong từng trường hợp cá nhân.

Niềm tin mù quáng vào quyền năng tối thượng của dữ liệu trong việc ra quyết định không chỉ là ảo tưởng, mà còn thực sự nguy hiểm. Khi việc ra quyết định dựa trên dữ liệu ngày càng phổ biến, chúng ta sẽ cần tìm ra cách làm cho các thuật toán có trách nhiệm giải trình và minh bạch, cách tránh củng cố những thiên kiến sẵn có, và cách sửa chữa chúng khi chúng chắc chắn mắc sai lầm. Chúng ta cũng sẽ cần tìm cách ngăn dữ liệu bị sử dụng để làm hại con người, và thay vào đó hiện thực hóa tiềm năng tích cực của nó. Chẳng hạn, phân tích dữ liệu có thể bộc lộ các đặc điểm tài chính và xã hội trong đời sống của mọi người. Một mặt, sức mạnh này có thể được dùng để tập trung viện trợ và hỗ trợ giúp đỡ những người cần nhất. Mặt khác, nó đôi khi bị các doanh nghiệp trục lợi sử dụng để nhận diện những người dễ bị tổn thương và bán cho họ những sản phẩm rủi ro như các khoản vay lãi suất cắt cổ và những tấm bằng đại học vô giá trị [87, 90].

#### Vòng lặp phản hồi (Feedback loops)

Ngay cả với các ứng dụng dự đoán có tác động ít sâu rộng tức thì đến con người hơn, như các hệ thống gợi ý (recommendation systems), vẫn có những vấn đề khó khăn mà chúng ta phải đối mặt. Khi các dịch vụ trở nên giỏi dự đoán nội dung người dùng muốn xem, chúng có thể dẫn đến việc chỉ hiển thị cho mọi người những quan điểm mà họ vốn đã đồng tình, tạo ra các *buồng vang* (echo chambers) nơi định kiến, thông tin sai lệch và sự phân cực có thể sinh sôi nảy nở. Chúng ta đã và đang chứng kiến tác động của các buồng vang mạng xã hội lên các chiến dịch tranh cử [91].

Khi phân tích dự đoán ảnh hưởng đến cuộc sống của con người, những vấn đề đặc biệt tai hại nảy sinh do *các vòng lặp phản hồi tự củng cố* (self-reinforcing feedback loops). Ví dụ, hãy xét trường hợp các nhà tuyển dụng sử dụng điểm tín dụng để đánh giá ứng viên tiềm năng. Bạn có thể là một người lao động giỏi với điểm tín dụng tốt, nhưng bỗng nhiên rơi vào khó khăn tài chính do một biến cố ngoài tầm kiểm soát. Khi bạn trễ hạn thanh toán hóa đơn, điểm tín dụng của bạn bị ảnh hưởng, và bạn sẽ ít có cơ hội tìm được việc làm hơn. Tình trạng thất nghiệp đẩy bạn về phía nghèo đói, điều này càng làm điểm số của bạn tệ hơn, khiến việc tìm kiếm việc làm càng trở nên khó khăn hơn nữa [87]. Đó là một vòng xoáy đi xuống do những giả định độc hại, ẩn sau lớp ngụy trang của sự chặt chẽ toán học và dữ liệu.

Chúng ta không phải lúc nào cũng dự đoán được khi nào những vòng lặp phản hồi như vậy xảy ra. Tuy nhiên, nhiều hệ quả có thể được dự đoán bằng cách tư duy về *toàn bộ hệ thống* (không chỉ các bộ phận được máy tính hóa, mà cả con người tương tác với nó) — một cách tiếp cận được gọi là *tư duy hệ thống* (systems thinking) [92]. Chúng ta có thể cố gắng hiểu cách một hệ thống phân tích dữ liệu phản ứng với các hành vi, cấu trúc hoặc đặc điểm khác nhau. Liệu hệ thống có củng cố và khuếch đại những khác biệt sẵn có giữa con người với nhau (ví dụ: làm người giàu giàu thêm hay người nghèo nghèo đi), hay nó cố gắng chống lại sự bất công? Và ngay cả với những ý định tốt đẹp nhất, chúng ta vẫn phải cảnh giác trước những hệ quả ngoài ý muốn.

### Quyền riêng tư và Theo dõi (Privacy and Tracking)

Bên cạnh những vấn đề của phân tích dự đoán — tức là dùng dữ liệu để đưa ra các quyết định tự động về con người — còn có những vấn đề đạo đức nằm ngay ở bản thân việc thu thập dữ liệu. Mối quan hệ giữa các tổ chức thu thập dữ liệu và những người có dữ liệu bị thu thập là gì?

Khi một hệ thống chỉ lưu trữ dữ liệu mà người dùng đã nhập vào một cách tường minh, bởi vì họ muốn hệ thống lưu trữ và xử lý dữ liệu đó theo một cách nhất định, hệ thống đang thực hiện một dịch vụ *cho* người dùng: người dùng chính là khách hàng. Nhưng khi hoạt động của người dùng bị theo dõi và ghi nhật ký như một tác dụng phụ của những việc khác họ đang làm, mối quan hệ trở nên kém rõ ràng hơn. Dịch vụ không còn chỉ làm những gì người dùng bảo nó làm nữa, mà nó mang lấy những lợi ích của riêng mình, thứ có thể xung đột với lợi ích của người dùng.

Việc theo dõi dữ liệu hành vi đã trở nên ngày càng quan trọng đối với các tính năng hướng người dùng của nhiều dịch vụ trực tuyến: theo dõi xem kết quả tìm kiếm nào được nhấp vào giúp cải thiện thứ hạng kết quả tìm kiếm; gợi ý "những người thích X cũng thích Y" giúp người dùng khám phá những thứ thú vị và hữu ích; thử nghiệm A/B và phân tích luồng người dùng có thể giúp chỉ ra cách cải thiện giao diện người dùng. Những tính năng đó đòi hỏi một mức độ theo dõi hành vi người dùng nhất định, và người dùng được hưởng lợi từ chúng.

Tuy nhiên, tùy thuộc vào mô hình kinh doanh của một công ty, việc theo dõi thường không dừng lại ở đó. Nếu dịch vụ được tài trợ thông qua quảng cáo, thì các nhà quảng cáo mới là khách hàng thực sự, và lợi ích của người dùng chỉ xếp thứ hai. Dữ liệu theo dõi trở nên chi tiết hơn, các phân tích vươn xa hơn, và dữ liệu được lưu giữ trong thời gian dài để xây dựng hồ sơ chi tiết của từng người cho mục đích tiếp thị. Giờ đây, mối quan hệ giữa công ty và người dùng có dữ liệu bị thu thập bắt đầu trông khá khác biệt. Người dùng được cung cấp một dịch vụ miễn phí và bị dụ dỗ tương tác với nó nhiều nhất có thể. Việc theo dõi người dùng không chủ yếu phục vụ cá nhân đó, mà phục vụ nhu cầu của các nhà quảng cáo đang tài trợ cho dịch vụ. Tôi nghĩ mối quan hệ này có thể được mô tả chính xác bằng một từ mang hàm ý nham hiểm hơn: *giám sát* (surveillance).

#### Giám sát (Surveillance)

Như một thí nghiệm tư duy, hãy thử thay thế từ *dữ liệu* (data) bằng *giám sát* (surveillance), và quan sát xem những cụm từ quen thuộc có còn nghe hay ho như vậy nữa không [93]. Thử câu này xem: "Trong tổ chức vận hành theo giám sát của chúng tôi, chúng tôi thu thập các luồng giám sát thời gian thực và lưu trữ chúng trong kho giám sát. Các nhà khoa học giám sát của chúng tôi sử dụng phân tích tiên tiến và xử lý giám sát để rút ra những hiểu biết mới."

Thí nghiệm tư duy này có tính luận chiến khác thường đối với cuốn sách *Designing Data-Intensive Applications* (Thiết kế các ứng dụng chuyên sâu về giám sát — nguyên văn chơi chữ *Designing Surveillance-Intensive Applications*), nhưng tôi nghĩ những ngôn từ mạnh mẽ là cần thiết để nhấn mạnh điểm này. Trong nỗ lực biến phần mềm thành thứ "nuốt chửng thế giới" [94], chúng ta đã xây dựng nên hạ tầng giám sát hàng loạt lớn nhất mà thế giới từng chứng kiến. Lao nhanh về phía Internet vạn vật (Internet of Things), chúng ta đang tiến rất nhanh tới một thế giới mà mọi không gian có người ở đều chứa ít nhất một chiếc micro kết nối internet, dưới hình dạng điện thoại thông minh, TV thông minh, thiết bị trợ lý điều khiển bằng giọng nói, máy theo dõi trẻ em, và thậm chí cả đồ chơi trẻ em sử dụng nhận dạng giọng nói trên đám mây. Nhiều thiết bị trong số này có hồ sơ bảo mật tệ hại [95].

Ngay cả những chế độ toàn trị và đàn áp nhất cũng chỉ có thể mơ ước đặt một chiếc micro trong mọi căn phòng và ép mọi người phải liên tục mang theo bên mình một thiết bị có khả năng theo dõi vị trí và di chuyển của họ. Thế nhưng chúng ta dường như lại tự nguyện, thậm chí hào hứng, lao mình vào thế giới giám sát toàn diện này. Điểm khác biệt chỉ là dữ liệu đang được thu thập bởi các tập đoàn thay vì các cơ quan chính phủ [96]. Không phải mọi hoạt động thu thập dữ liệu đều nhất thiết bị coi là giám sát, nhưng việc soi xét nó dưới góc độ đó có thể giúp chúng ta hiểu rõ hơn mối quan hệ của mình với bên thu thập dữ liệu.

Tại sao chúng ta dường như lại vui vẻ chấp nhận sự giám sát của các tập đoàn? Có lẽ bạn cảm thấy mình chẳng có gì phải giấu — nói cách khác, bạn hoàn toàn thuận theo các cấu trúc quyền lực hiện hành, bạn không thuộc nhóm thiểu số bị gạt ra bên lề, và bạn không cần phải sợ bị bức hại [97]. Không phải ai cũng may mắn như vậy. Hoặc có lẽ là vì mục đích nghe có vẻ vô hại — đó không phải là sự cưỡng ép và bắt tuân phục lộ liễu, mà chỉ đơn thuần là gợi ý tốt hơn và tiếp thị cá nhân hóa hơn.

Tuy nhiên, khi kết hợp với cuộc thảo luận về phân tích dự đoán ở phần trước, ranh giới đó dường như trở nên kém rõ ràng hơn. Chúng ta đã bắt đầu thấy phí bảo hiểm ô tô được gắn với thiết bị theo dõi trong xe, và quyền lợi bảo hiểm y tế phụ thuộc vào việc người dân đeo thiết bị theo dõi thể chất. Khi sự giám sát được dùng để quyết định những thứ chi phối các khía cạnh quan trọng của cuộc sống, như bảo hiểm hay việc làm, nó bắt đầu trông ít vô hại hơn hẳn. Hơn nữa, phân tích dữ liệu có thể tiết lộ những thứ xâm phạm đời tư đến đáng ngạc nhiên: chẳng hạn, cảm biến chuyển động trong đồng hồ thông minh hoặc vòng đeo tay theo dõi sức khỏe có thể được dùng để suy ra bạn đang gõ gì (ví dụ: mật khẩu) với độ chính xác khá cao [98]. Và các thuật toán phân tích thì chỉ có ngày càng giỏi lên mà thôi.

#### Sự đồng thuận và quyền tự do lựa chọn

Chúng ta có thể lập luận rằng người dùng tự nguyện chọn sử dụng một dịch vụ có theo dõi hoạt động của họ, và họ đã đồng ý với điều khoản dịch vụ cũng như chính sách quyền riêng tư, nên họ đã *đồng thuận* (consent) cho việc thu thập dữ liệu. Chúng ta thậm chí có thể khẳng định người dùng đang nhận được một dịch vụ giá trị để đổi lấy dữ liệu họ cung cấp, và việc theo dõi là cần thiết để cung cấp dịch vụ đó.

Chắc chắn là mạng xã hội, công cụ tìm kiếm và nhiều dịch vụ trực tuyến miễn phí khác mang lại giá trị cho người dùng — nhưng lập luận này có những vấn đề. Người dùng có rất ít kiến thức về việc họ đang nạp dữ liệu gì vào cơ sở dữ liệu của chúng ta, hay dữ liệu đó được lưu giữ và xử lý như thế nào — và hầu hết các chính sách quyền riêng tư làm nhiệm vụ che khuất nhiều hơn là làm sáng tỏ. Không hiểu chuyện gì xảy ra với dữ liệu của mình, người dùng không thể đưa ra bất kỳ sự đồng thuận có ý nghĩa nào. Thông thường, dữ liệu từ một người dùng cũng nói lên nhiều điều về những người khác vốn không phải là người dùng của dịch vụ và chưa từng đồng ý với bất kỳ điều khoản nào. Các tập dữ liệu dẫn xuất mà chúng ta đã thảo luận trong phần này của cuốn sách — trong đó dữ liệu từ toàn bộ cơ sở người dùng có thể đã được kết hợp với dữ liệu theo dõi hành vi và các nguồn dữ liệu bên ngoài — chính xác là loại dữ liệu mà người dùng không thể có bất kỳ sự hiểu biết thực chất nào.

Hơn nữa, dữ liệu được rút trích từ người dùng thông qua một quy trình một chiều, không phải một mối quan hệ có sự có đi có lại thực sự, và không phải một sự trao đổi giá trị công bằng. Không có đối thoại, không có lựa chọn cho người dùng để thương lượng xem họ cung cấp bao nhiêu dữ liệu và nhận lại dịch vụ gì: mối quan hệ giữa dịch vụ và người dùng rất bất đối xứng và phiến diện. Các điều khoản do dịch vụ đặt ra, chứ không phải do người dùng [99].

Đối với một người dùng không đồng ý bị giám sát, lựa chọn thay thế thực sự duy nhất chỉ đơn giản là không sử dụng dịch vụ. Nhưng lựa chọn này cũng không hề tự do: nếu một dịch vụ phổ biến đến mức nó được "hầu hết mọi người coi là thiết yếu cho sự tham gia xã hội cơ bản" [99], thì việc kỳ vọng mọi người từ chối sử dụng dịch vụ là điều phi lý — việc sử dụng nó trên thực tế là bắt buộc. Chẳng hạn, ở hầu hết các cộng đồng xã hội phương Tây, việc mang theo điện thoại thông minh, dùng Facebook để giao lưu và dùng Google để tìm kiếm thông tin đã trở thành chuẩn mực. Đặc biệt khi một dịch vụ có hiệu ứng mạng lưới (network effects), những người chọn không sử dụng nó sẽ phải chịu một cái giá về mặt xã hội. Việc từ chối sử dụng một dịch vụ vì nó theo dõi người dùng chỉ là một lựa chọn khả dĩ cho số ít người có đủ đặc quyền về thời gian và kiến thức để đọc hiểu chính sách quyền riêng tư của nó, và đủ khả năng chấp nhận việc có thể bỏ lỡ các cơ hội giao tiếp xã hội hoặc cơ hội nghề nghiệp nếu tham gia dịch vụ. Đối với những người ở vị thế kém đặc quyền hơn, không có quyền tự do lựa chọn thực sự nào: sự giám sát trở thành điều không thể thoát khỏi.

#### Quyền riêng tư và việc sử dụng dữ liệu

Đôi khi người ta tuyên bố rằng "quyền riêng tư đã chết" với lý do một số người dùng sẵn sàng đăng đủ thứ chuyện về cuộc sống của họ lên mạng xã hội, lúc thì vụn vặt đời thường, lúc lại sâu kín riêng tư. Tuy nhiên, tuyên bố này là sai lầm và dựa trên sự hiểu lầm về từ *quyền riêng tư* (privacy). Có quyền riêng tư không có nghĩa là giữ bí mật mọi thứ; nó có nghĩa là có quyền tự do lựa chọn tiết lộ điều gì cho ai, công khai điều gì, và giữ bí mật điều gì. Quyền riêng tư là một *quyền quyết định* (decision right): nó cho phép mỗi người quyết định mình muốn đứng ở đâu trên phổ từ bí mật đến minh bạch trong từng tình huống [99]. Đó là một khía cạnh quan trọng của tự do và quyền tự chủ của một con người.

Khi dữ liệu bị rút trích từ con người thông qua hạ tầng giám sát, quyền riêng tư không hẳn là bị xói mòn, mà đúng hơn là *bị chuyển giao cho bên thu thập dữ liệu*. Các công ty thu thập dữ liệu về cơ bản nói rằng "hãy tin chúng tôi sẽ làm điều đúng đắn với dữ liệu của bạn", điều đó có nghĩa là quyền quyết định tiết lộ điều gì và giữ bí mật điều gì được chuyển từ cá nhân sang công ty. Các công ty đến lượt mình lại chọn giữ bí mật phần lớn kết quả của hoạt động giám sát này, bởi vì nếu tiết lộ nó ra sẽ bị coi là đáng sợ (creepy), và sẽ làm tổn hại đến mô hình kinh doanh của họ (vốn dựa trên việc biết nhiều về mọi người hơn các công ty khác). Thông tin thầm kín về người dùng chỉ được tiết lộ gián tiếp, chẳng hạn dưới dạng các công cụ nhắm mục tiêu quảng cáo tới những nhóm người cụ thể (như những người đang mắc một căn bệnh nào đó). Ngay cả khi từng người dùng cụ thể không thể bị tái định danh cá nhân từ nhóm người bị nhắm mục tiêu bởi một quảng cáo, họ đã mất quyền tự quyết đối với việc tiết lộ một thông tin thầm kín nào đó, chẳng hạn như việc họ có đang mắc một căn bệnh hay không. Không phải người dùng quyết định điều gì được tiết lộ cho ai dựa trên sở thích cá nhân của họ — mà chính công ty đang thực thi quyền riêng tư đó với mục tiêu tối đa hóa lợi nhuận của mình.

Nhiều công ty đặt mục tiêu là *không bị coi là đáng sợ* — né tránh câu hỏi về việc hoạt động thu thập dữ liệu của họ thực sự xâm phạm đến mức nào, và thay vào đó tập trung vào việc quản lý cảm nhận của người dùng. Và ngay cả những cảm nhận này cũng thường được quản lý một cách tồi tệ: ví dụ, một điều gì đó có thể đúng về mặt sự thật, nhưng nếu nó khơi gợi lại những ký ức đau buồn, người dùng có thể không muốn bị nhắc nhở về nó [100]. Với bất kỳ loại dữ liệu nào, chúng ta nên lường trước khả năng nó bị sai, không mong muốn hoặc không phù hợp theo một cách nào đó, và chúng ta cần xây dựng các cơ chế để xử lý những thất bại đó. Việc một thứ có "không mong muốn" hay "không phù hợp" hay không tất nhiên phụ thuộc vào phán đoán của con người; thuật toán hoàn toàn mù tịt trước những khái niệm như vậy trừ khi chúng ta lập trình tường minh cho chúng tôn trọng nhu cầu của con người. Là những kỹ sư của các hệ thống này, chúng ta phải khiêm tốn, chấp nhận và lập kế hoạch cho những khiếm khuyết như vậy.

Các thiết lập quyền riêng tư cho phép người dùng một dịch vụ trực tuyến kiểm soát những khía cạnh nào trong dữ liệu của họ mà người dùng khác có thể nhìn thấy là một điểm khởi đầu để trao lại một phần quyền kiểm soát cho người dùng. Tuy nhiên, bất kể thiết lập ra sao, bản thân dịch vụ vẫn có quyền truy cập không hạn chế vào dữ liệu, và được tự do sử dụng nó theo bất kỳ cách nào được chính sách quyền riêng tư cho phép. Ngay cả khi dịch vụ hứa không bán dữ liệu cho bên thứ ba, nó thường tự cấp cho mình quyền không giới hạn để xử lý và phân tích dữ liệu ở nội bộ, thường đi xa hơn rất nhiều so với những gì hiển thị công khai cho người dùng.

Sự chuyển giao quyền riêng tư quy mô lớn từ cá nhân sang các tập đoàn như thế này là điều chưa từng có tiền lệ trong lịch sử [99]. Sự giám sát luôn tồn tại, nhưng trước đây nó đắt đỏ và thủ công, chứ không thể mở rộng và tự động hóa. Các mối quan hệ tin cậy cũng luôn tồn tại, ví dụ giữa bệnh nhân và bác sĩ, hoặc giữa bị cáo và luật sư — nhưng trong những trường hợp đó, việc sử dụng dữ liệu bị chi phối nghiêm ngặt bởi các ràng buộc đạo đức, pháp lý và quy định. Các dịch vụ internet đã khiến việc tích lũy lượng khổng lồ thông tin nhạy cảm mà không cần sự đồng thuận có ý nghĩa, và sử dụng nó ở quy mô khổng lồ mà người dùng không hiểu chuyện gì đang xảy ra với dữ liệu riêng tư của họ, trở nên dễ dàng hơn bao giờ hết.

#### Dữ liệu như tài sản và quyền lực

Vì dữ liệu hành vi là sản phẩm phụ của việc người dùng tương tác với một dịch vụ, đôi khi nó được gọi là *"khí thải dữ liệu"* (data exhaust) — ngụ ý rằng dữ liệu đó là thứ phế thải vô giá trị. Nhìn theo cách này, phân tích hành vi và phân tích dự đoán có thể được xem như một hình thức tái chế nhằm rút trích giá trị từ dữ liệu lẽ ra đã bị vứt đi.

Sẽ chính xác hơn nếu nhìn nhận theo chiều ngược lại: dưới góc độ kinh tế, nếu quảng cáo nhắm mục tiêu là thứ trả tiền cho một dịch vụ, thì dữ liệu hành vi về con người chính là *tài sản cốt lõi* của dịch vụ đó. Trong trường hợp này, ứng dụng mà người dùng tương tác chỉ đơn thuần là phương tiện để dụ người dùng nạp ngày càng nhiều thông tin cá nhân hơn vào hạ tầng giám sát [99]. Sự sáng tạo tuyệt vời của con người và các mối quan hệ xã hội thường được thể hiện trên các dịch vụ trực tuyến bị khai thác một cách trơ trẽn bởi cỗ máy rút trích dữ liệu.

Khẳng định rằng dữ liệu cá nhân là một tài sản giá trị được củng cố bởi sự tồn tại của các *nhà môi giới dữ liệu* (data brokers), một ngành công nghiệp mờ ám hoạt động trong bí mật, chuyên thu mua, tổng hợp, phân tích, suy luận và bán lại dữ liệu cá nhân xâm phạm đời tư về con người, chủ yếu cho mục đích tiếp thị [90]. Các công ty khởi nghiệp (startups) được định giá dựa trên số lượng người dùng, dựa trên "lượt xem" (eyeballs) — tức là dựa trên năng lực giám sát của họ.

Vì dữ liệu có giá trị, nhiều người muốn có nó. Tất nhiên các công ty muốn có nó — đó là lý do ngay từ đầu họ thu thập nó. Nhưng các chính phủ cũng muốn có được nó: bằng các thỏa thuận bí mật, cưỡng ép, buộc giao nộp theo pháp lý, hoặc đơn giản là đánh cắp nó [101]. Khi một công ty phá sản, dữ liệu cá nhân mà nó đã thu thập là một trong những tài sản bị đem bán. Hơn nữa, dữ liệu rất khó bảo mật, nên các vụ rò rỉ dữ liệu xảy ra thường xuyên đến đáng ngại [102]. Những quan sát này khiến các nhà phê bình phải nói rằng dữ liệu không chỉ là một tài sản, mà là một *"tài sản độc hại"* (toxic asset) [101], hoặc ít nhất là *"vật liệu nguy hại"* (hazardous material) [103].

Ngay cả khi chúng ta nghĩ rằng mình có khả năng ngăn chặn việc lạm dụng dữ liệu, bất cứ khi nào thu thập dữ liệu, chúng ta cần cân bằng giữa lợi ích với rủi ro dữ liệu rơi vào tay kẻ xấu: hệ thống máy tính có thể bị xâm nhập bởi tội phạm hoặc các cơ quan tình báo nước ngoài thù địch, dữ liệu có thể bị rò rỉ bởi người nội bộ, công ty có thể rơi vào tay ban lãnh đạo vô lương tâm không chia sẻ các giá trị của chúng ta, hoặc đất nước có thể bị tiếp quản bởi một chế độ không ngần ngại ép buộc chúng ta giao nộp dữ liệu. Khi thu thập dữ liệu, chúng ta cần cân nhắc không chỉ môi trường chính trị ngày hôm nay, mà cả mọi chính phủ có thể tồn tại trong tương lai. Không có gì đảm bảo rằng mọi chính phủ được bầu trong tương lai sẽ tôn trọng nhân quyền và quyền tự do dân sự, vì vậy *"việc lắp đặt những công nghệ mà một ngày nào đó có thể tiếp tay cho một nhà nước cảnh sát là thói quen vệ sinh công dân tồi tệ"* [104].

"Tri thức là sức mạnh", như câu ngạn ngữ cổ vẫn nói. Và hơn thế nữa, *"soi xét người khác trong khi tránh để bản thân bị soi xét là một trong những hình thức quyền lực quan trọng nhất"* [105]. Đây là lý do tại sao các chính phủ toàn trị muốn giám sát: nó mang lại cho họ quyền lực để kiểm soát dân chúng. Mặc dù các công ty công nghệ ngày nay không công khai tìm kiếm quyền lực chính trị, lượng dữ liệu và tri thức họ tích lũy được vẫn mang lại cho họ rất nhiều quyền lực đối với cuộc sống của chúng ta, phần lớn trong số đó diễn ra âm thầm, nằm ngoài sự giám sát của công chúng [106].

#### Nhớ về Cách mạng Công nghiệp

Dữ liệu là đặc trưng định hình của kỷ nguyên thông tin. Internet, lưu trữ dữ liệu, xử lý và tự động hóa bằng phần mềm đang tạo ra tác động to lớn lên nền kinh tế toàn cầu và xã hội loài người. Khi cuộc sống hàng ngày và tổ chức xã hội của chúng ta đã thay đổi trong thập kỷ qua, và có lẽ sẽ tiếp tục thay đổi căn bản trong những thập kỷ tới, những sự so sánh với Cách mạng Công nghiệp lập tức hiện lên trong tâm trí [87, 96].

Cách mạng Công nghiệp ra đời nhờ những tiến bộ công nghệ và nông nghiệp lớn lao, và nó đã mang lại tăng trưởng kinh tế bền vững cùng mức sống cải thiện đáng kể về lâu dài. Thế nhưng nó cũng đi kèm với những vấn đề nghiêm trọng: ô nhiễm không khí (do khói và các quy trình hóa học) và nguồn nước (từ chất thải công nghiệp và sinh hoạt) thật khủng khiếp. Các chủ nhà máy sống trong nhung lụa, trong khi công nhân thành thị thường sống trong những khu nhà ở tồi tàn và làm việc nhiều giờ trong điều kiện khắc nghiệt. Lao động trẻ em phổ biến, bao gồm cả những công việc nguy hiểm và trả lương bèo bọt trong các hầm mỏ. Phải mất một thời gian dài trước khi các biện pháp bảo vệ được thiết lập, chẳng hạn như quy định bảo vệ môi trường, quy trình an toàn lao động tại nơi làm việc, cấm lao động trẻ em và kiểm tra vệ sinh an toàn thực phẩm. Chắc chắn chi phí kinh doanh đã tăng lên khi các nhà máy không còn được xả thải ra sông, bán thực phẩm ôi thiu hay bóc lột công nhân. Nhưng toàn xã hội đã hưởng lợi vô cùng to lớn, và ít ai trong chúng ta muốn quay lại thời kỳ trước khi có những quy định đó [87].

Cũng giống như Cách mạng Công nghiệp có một mặt tối cần phải được quản lý, quá trình chuyển đổi của chúng ta sang kỷ nguyên thông tin cũng có những vấn đề lớn mà chúng ta cần đối mặt và giải quyết. Tôi tin rằng việc thu thập và sử dụng dữ liệu là một trong những vấn đề đó. Theo lời của Bruce Schneier [96]:

> Dữ liệu là vấn đề ô nhiễm của kỷ nguyên thông tin, và bảo vệ quyền riêng tư là thách thức môi trường. Hầu như mọi máy tính đều tạo ra thông tin. Nó cứ ở đó, mưng mủ lên. Cách chúng ta xử lý nó — cách chúng ta khoanh vùng và tiêu hủy nó — đóng vai trò trung tâm đối với sức khỏe của nền kinh tế thông tin của chúng ta.

Cũng như ngày nay chúng ta nhìn lại những thập kỷ đầu của thời đại công nghiệp và tự hỏi làm sao tổ tiên chúng ta có thể phớt lờ ô nhiễm trong cơn vội vã xây dựng một thế giới công nghiệp, con cháu chúng ta sẽ nhìn lại chúng ta trong những thập kỷ đầu của kỷ nguyên thông tin này và phán xét chúng ta về cách chúng ta giải quyết thách thức thu thập và lạm dụng dữ liệu. Chúng ta nên cố gắng làm cho chúng tự hào.

#### Pháp luật và tự điều chỉnh

Các đạo luật bảo vệ dữ liệu có thể giúp bảo vệ quyền của cá nhân. Ví dụ, Chỉ thị Bảo vệ Dữ liệu Châu Âu năm 1995 quy định rằng dữ liệu cá nhân phải được *"thu thập cho các mục đích cụ thể, rõ ràng và hợp pháp và không được xử lý thêm theo cách không tương thích với các mục đích đó"*, và hơn nữa dữ liệu phải *"đầy đủ, liên quan và không quá mức so với các mục đích mà chúng được thu thập"* [107]. Tuy nhiên, còn nhiều nghi ngờ về việc liệu đạo luật này có hiệu quả trong bối cảnh internet ngày nay hay không [108].

Những quy tắc này đi ngược lại trực tiếp với triết lý của Dữ liệu lớn (Big Data), vốn chủ trương tối đa hóa việc thu thập dữ liệu, kết hợp nó với các tập dữ liệu khác, thử nghiệm và khám phá để tạo ra những hiểu biết mới. Khám phá đồng nghĩa với việc sử dụng dữ liệu cho những mục đích chưa lường trước được, điều trái ngược với các mục đích "cụ thể và rõ ràng" mà người dùng đã đồng thuận (nếu chúng ta còn có thể nói một cách có ý nghĩa về sự đồng thuận [109]). Các quy định cập nhật hiện đang được xây dựng [89].

Các công ty thu thập nhiều dữ liệu về con người phản đối quy định pháp luật vì cho rằng đó là gánh nặng và cản trở sự đổi mới sáng tạo. Ở một mức độ nào đó, sự phản đối đó có cơ sở. Ví dụ, khi chia sẻ dữ liệu y tế, có những rủi ro rõ ràng đối với quyền riêng tư, nhưng cũng có những cơ hội tiềm năng: biết bao nhiêu cái chết có thể được ngăn chặn nếu phân tích dữ liệu giúp chúng ta chẩn đoán tốt hơn hoặc tìm ra phương pháp điều trị tốt hơn [110]? Quy định quá mức có thể ngăn cản những đột phá như vậy. Rất khó để cân bằng những cơ hội tiềm năng đó với các rủi ro [105].

Về căn bản, tôi nghĩ chúng ta cần một sự chuyển dịch văn hóa trong ngành công nghiệp công nghệ đối với dữ liệu cá nhân. Chúng ta nên ngừng coi người dùng là những chỉ số cần tối ưu hóa, và nhớ rằng họ là những con người xứng đáng được tôn trọng, có phẩm giá và quyền tự chủ. Chúng ta nên tự điều chỉnh các hoạt động thu thập và xử lý dữ liệu của mình để thiết lập và duy trì niềm tin của những người phụ thuộc vào phần mềm của chúng ta [111]. Và chúng ta nên tự nhận lấy trách nhiệm giáo dục người dùng cuối về cách dữ liệu của họ được sử dụng, thay vì giữ họ trong bóng tối.

Chúng ta nên cho phép mỗi cá nhân duy trì quyền riêng tư của mình — tức là quyền kiểm soát đối với dữ liệu của chính họ — và không tước đoạt quyền kiểm soát đó từ họ thông qua sự giám sát. Quyền cá nhân trong việc kiểm soát dữ liệu của mình giống như môi trường tự nhiên của một công viên quốc gia: nếu chúng ta không chủ động bảo vệ và chăm sóc nó, nó sẽ bị phá hủy. Nó sẽ trở thành bi kịch của tài sản chung (tragedy of the commons), và tất cả chúng ta đều sẽ chịu thiệt hại vì điều đó.

Sự giám sát khắp mọi nơi không phải là điều không thể tránh khỏi — chúng ta vẫn có thể ngăn chặn nó. Cụ thể làm thế nào để đạt được điều này là một câu hỏi mở. Để bắt đầu, chúng ta không nên lưu giữ dữ liệu mãi mãi, mà phải xóa sạch nó ngay khi không còn cần thiết nữa [111, 112]. Việc xóa sạch dữ liệu đi ngược lại ý tưởng về tính bất biến (xem "Limitations of immutability" ở trang 463), nhưng vấn đề đó có thể giải quyết được. Một cách tiếp cận hứa hẹn mà tôi thấy là thực thi kiểm soát truy cập thông qua các giao thức mật mã học, chứ không chỉ bằng chính sách trên giấy [113, 114]. Nhìn chung, những thay đổi về văn hóa và thái độ sẽ là điều tất yếu.

---

## Tóm tắt (Summary)

Trong chương này, chúng ta đã thảo luận các cách tiếp cận mới để thiết kế các hệ thống dữ liệu, và tôi đã đưa vào các ý kiến cá nhân cũng như suy đoán của mình về tương lai. Chúng ta bắt đầu với nhận xét rằng không có một công cụ đơn lẻ nào có thể phục vụ hiệu quả mọi trường hợp sử dụng khả dĩ, và do đó các ứng dụng tất yếu cần kết hợp nhiều phần mềm khác nhau để đạt được mục tiêu của mình.

Chúng ta đã thảo luận cách giải quyết bài toán tích hợp dữ liệu này bằng cách sử dụng xử lý theo lô và luồng sự kiện để cho phép các thay đổi dữ liệu chảy giữa các hệ thống khác nhau. Trong cách tiếp cận này, một số hệ thống được chỉ định làm hệ thống ghi nhận gốc, và các dữ liệu khác được dẫn xuất từ chúng thông qua các phép biến đổi. Bằng cách này, chúng ta có thể duy trì các chỉ mục, khung nhìn cụ thể hóa, mô hình học máy, bản tổng hợp thống kê, v.v. Bằng cách làm cho các phép dẫn xuất và biến đổi này bất đồng bộ và liên kết lỏng, một sự cố ở khu vực này được ngăn chặn không lan sang các phần không liên quan của hệ thống, giúp tăng độ vững chắc và khả năng chịu lỗi của toàn bộ hệ thống.

Việc biểu diễn các luồng dữ liệu dưới dạng phép biến đổi từ tập dữ liệu này sang tập dữ liệu khác cũng giúp ứng dụng tiến hóa: nếu bạn muốn thay đổi một trong các bước xử lý, chẳng hạn để thay đổi cấu trúc của chỉ mục hoặc bộ nhớ đệm, bạn chỉ cần chạy lại mã biến đổi mới trên toàn bộ tập dữ liệu đầu vào để dẫn xuất lại đầu ra. Tương tự, nếu có gì đó trục trặc, bạn có thể sửa mã nguồn và xử lý lại dữ liệu để phục hồi.

Các quy trình này khá giống với những gì cơ sở dữ liệu vốn đã làm ở bên trong, nên chúng ta đã định hình lại ý tưởng về các ứng dụng luồng dữ liệu như việc tách rời các thành phần của một cơ sở dữ liệu, và xây dựng ứng dụng bằng cách kết hợp các thành phần liên kết lỏng này. Trạng thái dẫn xuất có thể được cập nhật bằng cách quan sát các thay đổi trong dữ liệu nền tảng. Hơn nữa, bản thân trạng thái dẫn xuất lại có thể được quan sát tiếp bởi các bên tiêu thụ ở hạ nguồn. Chúng ta thậm chí có thể đưa luồng dữ liệu này đi suốt tới tận thiết bị của người dùng cuối đang hiển thị dữ liệu, và nhờ đó xây dựng các giao diện người dùng tự động cập nhật để phản ánh thay đổi dữ liệu và tiếp tục hoạt động khi ngoại tuyến.

Tiếp theo, chúng ta đã thảo luận cách đảm bảo mọi quá trình xử lý này vẫn đúng đắn khi có sự cố xảy ra. Chúng ta đã thấy rằng các đảm bảo tính toàn vẹn mạnh mẽ có thể được triển khai một cách có khả năng mở rộng bằng xử lý sự kiện bất đồng bộ, bằng cách sử dụng định danh thao tác đầu cuối để làm cho thao tác trở nên lũy đẳng và bằng cách kiểm tra các ràng buộc một cách bất đồng bộ. Các client có thể chọn chờ cho đến khi kiểm tra thông qua, hoặc cứ tiếp tục mà không chờ nhưng chấp nhận rủi ro phải xin lỗi về một vi phạm ràng buộc. Cách tiếp cận này có khả năng mở rộng và độ vững chắc tốt hơn nhiều so với cách tiếp cận truyền thống là dùng giao dịch phân tán, và ăn khớp với cách nhiều quy trình kinh doanh vận hành trong thực tế.

Bằng cách cấu trúc ứng dụng xoay quanh luồng dữ liệu và kiểm tra ràng buộc bất đồng bộ, chúng ta có thể tránh được hầu hết sự điều phối và tạo ra các hệ thống duy trì được tính toàn vẹn nhưng vẫn đạt hiệu năng tốt, ngay cả trong các kịch bản phân tán địa lý và khi có sự cố. Sau đó, chúng ta cũng nói đôi chút về việc sử dụng kiểm toán để kiểm chứng tính toàn vẹn của dữ liệu và phát hiện hư hỏng.

Cuối cùng, chúng ta đã lùi lại một bước và xem xét một số khía cạnh đạo đức của việc xây dựng các ứng dụng chuyên sâu về dữ liệu. Chúng ta đã thấy rằng mặc dù dữ liệu có thể được dùng để làm việc tốt, nó cũng có thể gây ra những tổn hại đáng kể: đưa ra các quyết định ảnh hưởng nghiêm trọng đến cuộc sống con người mà rất khó khiếu nại, dẫn đến phân biệt đối xử và bóc lột, bình thường hóa sự giám sát, và làm lộ thông tin thầm kín. Chúng ta cũng đối mặt với rủi ro rò rỉ dữ liệu, và có thể nhận ra rằng một cách sử dụng dữ liệu xuất phát từ ý định tốt lại gây ra những hệ quả ngoài ý muốn. Vì phần mềm và dữ liệu đang có tác động to lớn đến thế giới, những kỹ sư như chúng ta phải nhớ rằng chúng ta mang trách nhiệm hướng tới kiểu thế giới mà chúng ta muốn sống: một thế giới đối xử với con người bằng lòng nhân ái và sự tôn trọng. Tôi hy vọng rằng chúng ta có thể cùng nhau nỗ lực hướng tới mục tiêu đó.

---

## Tài liệu tham khảo (References)

[1] Rachid Belaid: “Postgres Full-Text Search is Good Enough!,” *rachbelaid.com*, July 13, 2015.

[2] Philippe Ajoux, Nathan Bronson, Sanjeev Kumar, et al.: “Challenges to Adopting Stronger Consistency at Scale,” tại *15th USENIX Workshop on Hot Topics in Operating Systems (HotOS)*, May 2015.

[3] Pat Helland and Dave Campbell: “Building on Quicksand,” tại *4th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2009.

[4] Jessica Kerr: “Provenance and Causality in Distributed Systems,” *blog.jessitron.com*, September 25, 2016.

[5] Kostas Tzoumas: “Batch Is a Special Case of Streaming,” *data-artisans.com*, September 15, 2015.

[6] Shinji Kim and Robert Blafford: “Stream Windowing Performance Analysis: Concord and Spark Streaming,” *concord.io*, July 6, 2016.

[7] Jay Kreps: “The Log: What Every Software Engineer Should Know About Real-Time Data’s Unifying Abstraction,” *engineering.linkedin.com*, December 16, 2013.

[8] Pat Helland: “Life Beyond Distributed Transactions: An Apostate’s Opinion,” tại *3rd Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2007.

[9] “Great Western Railway (1835–1948),” *Network Rail Virtual Archive*, *networkrail.co.uk*.

[10] Jacqueline Xu: “Online Migrations at Scale,” *stripe.com*, February 2, 2017.

[11] Molly Bartlett Dishman and Martin Fowler: “Agile Architecture,” tại *O’Reilly Software Architecture Conference*, March 2015.

[12] Nathan Marz and James Warren: *Big Data: Principles and Best Practices of Scalable Real-Time Data Systems*. Manning, 2015. ISBN: 978-1-617-29034-3

[13] Oscar Boykin, Sam Ritchie, Ian O’Connell, and Jimmy Lin: “Summingbird: A Framework for Integrating Batch and Online MapReduce Computations,” tại *40th International Conference on Very Large Data Bases (VLDB)*, September 2014.

[14] Jay Kreps: “Questioning the Lambda Architecture,” *oreilly.com*, July 2, 2014.

[15] Raul Castro Fernandez, Peter Pietzuch, Jay Kreps, et al.: “Liquid: Unifying Nearline and Offline Big Data Integration,” tại *7th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2015.

[16] Dennis M. Ritchie and Ken Thompson: “The UNIX Time-Sharing System,” *Communications of the ACM*, volume 17, number 7, pages 365–375, July 1974. doi:10.1145/361011.361061

[17] Eric A. Brewer and Joseph M. Hellerstein: “CS262a: Advanced Topics in Computer Systems,” bài giảng, University of California, Berkeley, *cs.berkeley.edu*, August 2011.

[18] Michael Stonebraker: “The Case for Polystores,” *wp.sigmod.org*, July 13, 2015.

[19] Jennie Duggan, Aaron J. Elmore, Michael Stonebraker, et al.: “The BigDAWG Polystore System,” *ACM SIGMOD Record*, volume 44, number 2, pages 11–16, June 2015. doi:10.1145/2814710.2814713

[20] Patrycja Dybka: “Foreign Data Wrappers for PostgreSQL,” *vertabelo.com*, March 24, 2015.

[21] David B. Lomet, Alan Fekete, Gerhard Weikum, and Mike Zwilling: “Unbundling Transaction Services in the Cloud,” tại *4th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2009.

[22] Martin Kleppmann and Jay Kreps: “Kafka, Samza and the Unix Philosophy of Distributed Data,” *IEEE Data Engineering Bulletin*, volume 38, number 4, pages 4–14, December 2015.

[23] John Hugg: “Winning Now and in the Future: Where VoltDB Shines,” *voltdb.com*, March 23, 2016.

[24] Frank McSherry, Derek G. Murray, Rebecca Isaacs, and Michael Isard: “Differential Dataflow,” tại *6th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2013.

[25] Derek G. Murray, Frank McSherry, Rebecca Isaacs, et al.: “Naiad: A Timely Dataflow System,” tại *24th ACM Symposium on Operating Systems Principles (SOSP)*, pages 439–455, November 2013. doi:10.1145/2517349.2522738

[26] Gwen Shapira: “We have a bunch of customers who are implementing ‘database inside-out’ concept and they all ask ‘is anyone else doing it? are we crazy?’” *twitter.com*, July 28, 2016.

[27] Martin Kleppmann: “Turning the Database Inside-out with Apache Samza,” tại *Strange Loop*, September 2014.

[28] Peter Van Roy and Seif Haridi: *Concepts, Techniques, and Models of Computer Programming*. MIT Press, 2004. ISBN: 978-0-262-22069-9

[29] “Juttle Documentation,” *juttle.github.io*, 2016.

[30] Evan Czaplicki and Stephen Chong: “Asynchronous Functional Reactive Programming for GUIs,” tại *34th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)*, June 2013. doi:10.1145/2491956.2462161

[31] Engineer Bainomugisha, Andoni Lombide Carreton, Tom van Cutsem, Stijn Mostinckx, and Wolfgang de Meuter: “A Survey on Reactive Programming,” *ACM Computing Surveys*, volume 45, number 4, pages 1–34, August 2013. doi:10.1145/2501654.2501666

[32] Peter Alvaro, Neil Conway, Joseph M. Hellerstein, and William R. Marczak: “Consistency Analysis in Bloom: A CALM and Collected Approach,” tại *5th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2011.

[33] Felienne Hermans: “Spreadsheets Are Code,” tại *Code Mesh*, November 2015.

[34] Dan Bricklin and Bob Frankston: “VisiCalc: Information from Its Creators,” *danbricklin.com*.

[35] D. Sculley, Gary Holt, Daniel Golovin, et al.: “Machine Learning: The High-Interest Credit Card of Technical Debt,” tại *NIPS Workshop on Software Engineering for Machine Learning (SE4AML)*, December 2014.

[36] Peter Bailis, Alan Fekete, Michael J. Franklin, et al.: “Feral Concurrency Control: An Empirical Investigation of Modern Application Integrity,” tại *ACM International Conference on Management of Data (SIGMOD)*, June 2015. doi:10.1145/2723372.2737784

[37] Guy Steele: “Re: Need for Macros (Was Re: Icon),” email gửi danh sách thư IJ1-discuss, *people.csail.mit.edu*, December 24, 2001.

[38] David Gelernter: “Generative Communication in Linda,” *ACM Transactions on Programming Languages and Systems (TOPLAS)*, volume 7, number 1, pages 80–112, January 1985. doi:10.1145/2363.2433

[39] Patrick Th. Eugster, Pascal A. Felber, Rachid Guerraoui, and Anne-Marie Kermarrec: “The Many Faces of Publish/Subscribe,” *ACM Computing Surveys*, volume 35, number 2, pages 114–131, June 2003. doi:10.1145/857076.857078

[40] Ben Stopford: “Microservices in a Streaming World,” tại *QCon London*, March 2016.

[41] Christian Posta: “Why Microservices Should Be Event Driven: Autonomy vs Authority,” *blog.christianposta.com*, May 27, 2016.

[42] Alex Feyerke: “Say Hello to Offline First,” *hood.ie*, November 5, 2013.

[43] Sebastian Burckhardt, Daan Leijen, Jonathan Protzenko, and Manuel Fahndrich: “Global Sequence Protocol: A Robust Abstraction for Replicated Shared State,” tại *29th European Conference on Object-Oriented Programming (ECOOP)*, July 2015. doi:10.4230/LIPIcs.ECOOP.2015.568

[44] Mark Soper: “Clearing Up React Data Management Confusion with Flux, Redux, and Relay,” *medium.com*, December 3, 2015.

[45] Eno Thereska, Damian Guy, Michael Noll, and Neha Narkhede: “Unifying Stream Processing and Interactive Queries in Apache Kafka,” *confluent.io*, October 26, 2016.

[46] Frank McSherry: “Dataflow as Database,” *github.com*, July 17, 2016.

[47] Peter Alvaro: “I See What You Mean,” tại *Strange Loop*, September 2015.

[48] Nathan Marz: “Trident: A High-Level Abstraction for Realtime Computation,” *blog.twitter.com*, August 2, 2012.

[49] Edi Bice: “Low Latency Web Scale Fraud Prevention with Apache Samza, Kafka and Friends,” tại *Merchant Risk Council MRC Vegas Conference*, March 2016.

[50] Charity Majors: “The Accidental DBA,” *charity.wtf*, October 2, 2016.

[51] Arthur J. Bernstein, Philip M. Lewis, and Shiyong Lu: “Semantic Conditions for Correctness at Different Isolation Levels,” tại *16th International Conference on Data Engineering (ICDE)*, February 2000. doi:10.1109/ICDE.2000.839387

[52] Sudhir Jorwekar, Alan Fekete, Krithi Ramamritham, and S. Sudarshan: “Automating the Detection of Snapshot Isolation Anomalies,” tại *33rd International Conference on Very Large Data Bases (VLDB)*, September 2007.

[53] Kyle Kingsbury: Loạt bài viết blog *Jepsen*, *aphyr.com*, 2013–2016.

[54] Michael Jouravlev: “Redirect After Post,” *theserverside.com*, August 1, 2004.

[55] Jerome H. Saltzer, David P. Reed, and David D. Clark: “End-to-End Arguments in System Design,” *ACM Transactions on Computer Systems*, volume 2, number 4, pages 277–288, November 1984. doi:10.1145/357401.357402

[56] Peter Bailis, Alan Fekete, Michael J. Franklin, et al.: “Coordination-Avoiding Database Systems,” *Proceedings of the VLDB Endowment*, volume 8, number 3, pages 185–196, November 2014.

[57] Alex Yarmula: “Strong Consistency in Manhattan,” *blog.twitter.com*, March 17, 2016.

[58] Douglas B. Terry, Marvin M. Theimer, Karin Petersen, et al.: “Managing Update Conflicts in Bayou, a Weakly Connected Replicated Storage System,” tại *15th ACM Symposium on Operating Systems Principles (SOSP)*, pages 172–182, December 1995. doi:10.1145/224056.224070

[59] Jim Gray: “The Transaction Concept: Virtues and Limitations,” tại *7th International Conference on Very Large Data Bases (VLDB)*, September 1981.

[60] Hector Garcia-Molina and Kenneth Salem: “Sagas,” tại *ACM International Conference on Management of Data (SIGMOD)*, May 1987. doi:10.1145/38713.38742

[61] Pat Helland: “Memories, Guesses, and Apologies,” *blogs.msdn.com*, May 15, 2007.

[62] Yoongu Kim, Ross Daly, Jeremie Kim, et al.: “Flipping Bits in Memory Without Accessing Them: An Experimental Study of DRAM Disturbance Errors,” tại *41st Annual International Symposium on Computer Architecture (ISCA)*, June 2014. doi:10.1145/2678373.2665726

[63] Mark Seaborn and Thomas Dullien: “Exploiting the DRAM Rowhammer Bug to Gain Kernel Privileges,” *googleprojectzero.blogspot.co.uk*, March 9, 2015.

[64] Jim N. Gray and Catharine van Ingen: “Empirical Measurements of Disk Failure Rates and Error Rates,” Microsoft Research, MSR-TR-2005-166, December 2005.

[65] Annamalai Gurusami and Daniel Price: “Bug #73170: Duplicates in Unique Secondary Index Because of Fix of Bug#68021,” *bugs.mysql.com*, July 2014.

[66] Gary Fredericks: “Postgres Serializability Bug,” *github.com*, September 2015.

[67] Xiao Chen: “HDFS DataNode Scanners and Disk Checker Explained,” *blog.cloudera.com*, December 20, 2016.

[68] Jay Kreps: “Getting Real About Distributed System Reliability,” *blog.empathybox.com*, March 19, 2012.

[69] Martin Fowler: “The LMAX Architecture,” *martinfowler.com*, July 12, 2011.

[70] Sam Stokes: “Move Fast with Confidence,” *blog.samstokes.co.uk*, July 11, 2016.

[71] “Sawtooth Lake Documentation,” Intel Corporation, *intelledger.github.io*, 2016.

[72] Richard Gendal Brown: “Introducing R3 Corda: A Distributed Ledger Designed for Financial Services,” *gendal.me*, April 5, 2016.

[73] Trent McConaghy, Rodolphe Marques, Andreas Miller, et al.: “BigchainDB: A Scalable Blockchain Database,” *bigchaindb.com*, June 8, 2016.

[74] Ralph C. Merkle: “A Digital Signature Based on a Conventional Encryption Function,” tại *CRYPTO ’87*, August 1987. doi:10.1007/3-540-48184-2_32

[75] Ben Laurie: “Certificate Transparency,” *ACM Queue*, volume 12, number 8, pages 10–19, August 2014. doi:10.1145/2668152.2668154

[76] Mark D. Ryan: “Enhanced Certificate Transparency and End-to-End Encrypted Mail,” tại *Network and Distributed System Security Symposium (NDSS)*, February 2014. doi:10.14722/ndss.2014.23379

[77] “Software Engineering Code of Ethics and Professional Practice,” Association for Computing Machinery, *acm.org*, 1999.

[78] Francois Chollet: “Software development is starting to involve important ethical choices,” *twitter.com*, October 30, 2016.

[79] Igor Perisic: “Making Hard Choices: The Quest for Ethics in Machine Learning,” *engineering.linkedin.com*, November 2016.

[80] John Naughton: “Algorithm Writers Need a Code of Conduct,” *theguardian.com*, December 6, 2015.

[81] Logan Kugler: “What Happens When Big Data Blunders?,” *Communications of the ACM*, volume 59, number 6, pages 15–16, June 2016. doi:10.1145/2911975

[82] Bill Davidow: “Welcome to Algorithmic Prison,” *theatlantic.com*, February 20, 2014.

[83] Don Peck: “They’re Watching You at Work,” *theatlantic.com*, December 2013.

[84] Leigh Alexander: “Is an Algorithm Any Less Racist Than a Human?” *theguardian.com*, August 3, 2016.

[85] Jesse Emspak: “How a Machine Learns Prejudice,” *scientificamerican.com*, December 29, 2016.

[86] Maciej Cegłowski: “The Moral Economy of Tech,” *idlewords.com*, June 2016.

[87] Cathy O’Neil: *Weapons of Math Destruction: How Big Data Increases Inequality and Threatens Democracy*. Crown Publishing, 2016. ISBN: 978-0-553-41881-1

[88] Julia Angwin: “Make Algorithms Accountable,” *nytimes.com*, August 1, 2016.

[89] Bryce Goodman and Seth Flaxman: “European Union Regulations on Algorithmic Decision-Making and a ‘Right to Explanation’,” arXiv:1606.08813, August 31, 2016.

[90] “A Review of the Data Broker Industry: Collection, Use, and Sale of Consumer Data for Marketing Purposes,” Báo cáo chuyên đề, United States Senate Committee on Commerce, Science, and Transportation, *commerce.senate.gov*, December 2013.

[91] Olivia Solon: “Facebook’s Failure: Did Fake News and Polarized Politics Get Trump Elected?” *theguardian.com*, November 10, 2016.

[92] Donella H. Meadows and Diana Wright: *Thinking in Systems: A Primer*. Chelsea Green Publishing, 2008. ISBN: 978-1-603-58055-7

[93] Daniel J. Bernstein: “Listening to a ‘big data’/‘data science’ talk,” *twitter.com*, May 12, 2015.

[94] Marc Andreessen: “Why Software Is Eating the World,” *The Wall Street Journal*, 20 August 2011.

[95] J. M. Porup: “Internet of Things’ Security Is Hilariously Broken and Getting Worse,” *arstechnica.com*, January 23, 2016.

[96] Bruce Schneier: *Data and Goliath: The Hidden Battles to Collect Your Data and Control Your World*. W. W. Norton, 2015. ISBN: 978-0-393-35217-7

[97] The Grugq: “Nothing to Hide,” *grugq.tumblr.com*, April 15, 2016.

[98] Tony Beltramelli: “Deep-Spying: Spying Using Smartwatch and Deep Learning,” Luận văn Thạc sĩ, IT University of Copenhagen, December 2015. Có tại arxiv.org/abs/1512.05616

[99] Shoshana Zuboff: “Big Other: Surveillance Capitalism and the Prospects of an Information Civilization,” *Journal of Information Technology*, volume 30, number 1, pages 75–89, April 2015. doi:10.1057/jit.2015.5

[100] Carina C. Zona: “Consequences of an Insightful Algorithm,” tại *GOTO Berlin*, November 2016.

[101] Bruce Schneier: “Data Is a Toxic Asset, So Why Not Throw It Out?,” *schneier.com*, March 1, 2016.

[102] John E. Dunn: “The UK’s 15 Most Infamous Data Breaches,” *techworld.com*, November 18, 2016.

[103] Cory Scott: “Data is not toxic - which implies no benefit - but rather hazardous material, where we must balance need vs. want,” *twitter.com*, March 6, 2016.

[104] Bruce Schneier: “Mission Creep: When Everything Is Terrorism,” *schneier.com*, July 16, 2013.

[105] Lena Ulbricht and Maximilian von Grafenstein: “Big Data: Big Power Shifts?,” *Internet Policy Review*, volume 5, number 1, March 2016. doi:10.14763/2016.1.406

[106] Ellen P. Goodman and Julia Powles: “Facebook and Google: Most Powerful and Secretive Empires We’ve Ever Known,” *theguardian.com*, September 28, 2016.

[107] Directive 95/46/EC on the protection of individuals with regard to the processing of personal data and on the free movement of such data, *Official Journal of the European Communities* No. L 281/31, *eur-lex.europa.eu*, November 1995.

[108] Brendan Van Alsenoy: “Regulating Data Protection: The Allocation of Responsibility and Risk Among Actors Involved in Personal Data Processing,” Luận án, KU Leuven Centre for IT and IP Law, August 2016.

[109] Michiel Rhoen: “Beyond Consent: Improving Data Protection Through Consumer Protection Law,” *Internet Policy Review*, volume 5, number 1, March 2016. doi:10.14763/2016.1.404

[110] Jessica Leber: “Your Data Footprint Is Affecting Your Life in Ways You Can’t Even Imagine,” *fastcoexist.com*, March 15, 2016.

[111] Maciej Cegłowski: “Haunted by Data,” *idlewords.com*, October 2015.

[112] Sam Thielman: “You Are Not What You Read: Librarians Purge User Data to Protect Privacy,” *theguardian.com*, January 13, 2016.

[113] Conor Friedersdorf: “Edward Snowden’s Other Motive for Leaking,” *theatlantic.com*, May 13, 2014.

[114] Phillip Rogaway: “The Moral Character of Cryptographic Work,” *Cryptology ePrint 2015/1162*, December 2015.
