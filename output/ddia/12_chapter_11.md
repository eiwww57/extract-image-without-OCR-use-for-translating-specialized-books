# Chương 11: Xử lý Luồng (Stream Processing)

> *"Một hệ thống phức tạp hoạt động được luôn được phát hiện là đã tiến hóa từ một hệ thống đơn giản hoạt động được. Mệnh đề đảo ngược cũng có vẻ đúng: Một hệ thống phức tạp được thiết kế từ đầu không bao giờ hoạt động được và không thể làm cho nó hoạt động được."*
> — John Gall, *Systemantics* (1975)

Trong Chương 10, chúng ta đã thảo luận về xử lý theo lô (*batch processing*) — các kỹ thuật đọc một tập hợp tệp làm đầu vào và tạo ra một tập hợp tệp đầu ra mới. Đầu ra là một dạng dữ liệu phái sinh (*derived data*); tức là một tập dữ liệu có thể được tái tạo lại bằng cách chạy lại tiến trình theo lô nếu cần. Chúng ta đã thấy ý tưởng đơn giản nhưng mạnh mẽ này có thể được sử dụng như thế nào để tạo các chỉ mục tìm kiếm, hệ thống gợi ý, phân tích dữ liệu, v.v.

Tuy nhiên, vẫn còn một giả định lớn xuyên suốt Chương 10: đó là đầu vào mang tính **hữu hạn (bounded)** — tức là có kích thước đã biết và hữu hạn — để tiến trình theo lô biết khi nào nó đã đọc xong đầu vào. Ví dụ, thao tác sắp xếp vốn là trung tâm của MapReduce phải đọc toàn bộ đầu vào trước khi có thể bắt đầu tạo đầu ra: hoàn toàn có thể xảy ra trường hợp bản ghi đầu vào cuối cùng lại là bản ghi có khóa nhỏ nhất, và do đó cần phải là bản ghi đầu ra đầu tiên, nên việc xuất kết quả sớm là điều không thể.

Trong thực tế, rất nhiều dữ liệu mang tính **vô hạn (unbounded)** vì nó đến dần dần theo thời gian: người dùng của bạn đã tạo ra dữ liệu ngày hôm qua và hôm nay, và họ sẽ tiếp tục tạo ra nhiều dữ liệu hơn vào ngày mai. Trừ khi bạn ngừng kinh doanh, quá trình này không bao giờ kết thúc, và do đó tập dữ liệu không bao giờ "hoàn chỉnh" theo bất kỳ nghĩa nào [1]. Vì vậy, các bộ xử lý theo lô phải chia dữ liệu một cách nhân tạo thành các khối có thời lượng cố định: ví dụ, xử lý dữ liệu của cả một ngày vào cuối mỗi ngày, hoặc xử lý dữ liệu của cả một giờ vào cuối mỗi giờ.

Vấn đề với các tiến trình theo lô hàng ngày là những thay đổi ở đầu vào chỉ được phản ánh ở đầu ra sau một ngày, điều này quá chậm đối với nhiều người dùng thiếu kiên nhẫn. Để giảm độ trễ (*latency*), chúng ta có thể chạy việc xử lý thường xuyên hơn — chẳng hạn, xử lý dữ liệu của một giây vào cuối mỗi giây — hoặc thậm chí xử lý liên tục, từ bỏ hoàn toàn các lát cắt thời gian cố định và đơn giản là xử lý mọi sự kiện ngay khi nó xảy ra. Đó chính là ý tưởng đằng sau **xử lý luồng (stream processing)**.

Nhìn chung, một "luồng" (*stream*) đề cập đến dữ liệu được cung cấp dần dần theo thời gian. Khái niệm này xuất hiện ở nhiều nơi: trong `stdin` và `stdout` của Unix, các ngôn ngữ lập trình (danh sách lười — *lazy lists*) [2], các API hệ thống tệp (như `FileInputStream` của Java), các kết nối TCP, truyền tải âm thanh và video qua internet, v.v.

Trong chương này, chúng ta sẽ xem xét các **luồng sự kiện (event streams)** như một cơ chế quản lý dữ liệu: đối trọng vô hạn và được xử lý tăng dần của dữ liệu theo lô mà chúng ta đã thấy ở chương trước. Trước tiên, chúng ta sẽ thảo luận về cách các luồng được biểu diễn, lưu trữ và truyền qua mạng. Trong mục "Cơ sở dữ liệu và Luồng" (trang 451), chúng ta sẽ tìm hiểu mối quan hệ giữa luồng và cơ sở dữ liệu. Và cuối cùng, trong mục "Xử lý Luồng" (trang 464), chúng ta sẽ khám phá các phương pháp và công cụ để xử lý các luồng đó một cách liên tục, cũng như cách chúng có thể được sử dụng để xây dựng ứng dụng.

## Truyền tải Luồng Sự kiện (Transmitting Event Streams)

Trong thế giới xử lý theo lô, đầu vào và đầu ra của một tác vụ là các tệp (có thể nằm trên một hệ thống tệp phân tán). Vậy hình thức tương đương trong xử lý luồng trông như thế nào?

Khi đầu vào là một tệp (một chuỗi các byte), bước xử lý đầu tiên thường là phân tích cú pháp (*parse*) nó thành một chuỗi các bản ghi. Trong ngữ cảnh xử lý luồng, một bản ghi thường được gọi là một **sự kiện (event)**, nhưng về bản chất nó là cùng một thứ: một đối tượng nhỏ, độc lập, bất biến (*immutable*) chứa thông tin chi tiết về điều gì đó đã xảy ra tại một thời điểm nào đó. Một sự kiện thường chứa dấu thời gian (*timestamp*) cho biết thời điểm nó xảy ra theo đồng hồ thời gian thực trong ngày (*time-of-day clock*) (xem mục "Đồng hồ đơn điệu so với Đồng hồ thời gian trong ngày" ở trang 288).

Ví dụ, điều đã xảy ra có thể là một hành động mà người dùng thực hiện, chẳng hạn như xem một trang hoặc thực hiện mua hàng. Nó cũng có thể bắt nguồn từ một cỗ máy, chẳng hạn như phép đo định kỳ từ cảm biến nhiệt độ, hoặc chỉ số sử dụng CPU. Trong ví dụ của mục "Xử lý theo lô với công cụ Unix" ở trang 391, mỗi dòng nhật ký của máy chủ web là một sự kiện.

Một sự kiện có thể được mã hóa dưới dạng chuỗi văn bản, hoặc JSON, hoặc có thể ở một dạng nhị phân nào đó, như đã thảo luận trong Chương 4. Cách mã hóa này cho phép bạn lưu trữ một sự kiện, ví dụ bằng cách nối thêm (*append*) vào một tệp, chèn nó vào một bảng quan hệ, hoặc ghi nó vào một cơ sở dữ liệu tài liệu. Nó cũng cho phép bạn gửi sự kiện qua mạng tới một nút mạng (*node*) khác để xử lý.

Trong xử lý theo lô, một tệp được ghi một lần và sau đó có thể được đọc bởi nhiều tác vụ khác nhau. Tương tự như vậy, trong thuật ngữ xử lý luồng, một sự kiện được tạo một lần bởi một **bên sản xuất (producer)** (còn gọi là *nhà xuất bản - publisher* hoặc *bên gửi - sender*), và sau đó có thể được xử lý bởi nhiều **bên tiêu thụ (consumers)** (*người đăng ký - subscribers* hoặc *bên nhận - recipients*) [3]. Trong một hệ thống tệp, tên tệp xác định một tập hợp các bản ghi liên quan; trong một hệ thống luồng, các sự kiện liên quan thường được nhóm lại thành một **chủ đề (topic)** hoặc **luồng (stream)**.

Về nguyên tắc, một tệp hoặc cơ sở dữ liệu là đủ để kết nối các producer và consumer: một producer ghi mọi sự kiện mà nó tạo ra vào kho dữ liệu (*datastore*), và mỗi consumer định kỳ thăm dò (*poll*) kho dữ liệu để kiểm tra các sự kiện mới xuất hiện kể từ lần chạy trước. Về cơ bản, đây là những gì một tiến trình theo lô thực hiện khi xử lý dữ liệu của cả một ngày vào cuối mỗi ngày. Tuy nhiên, khi chuyển sang xử lý liên tục với độ trễ thấp, việc thăm dò trở nên tốn kém nếu kho dữ liệu không được thiết kế cho loại hình sử dụng này. Bạn thăm dò càng thường xuyên, tỷ lệ phần trăm các yêu cầu trả về sự kiện mới càng thấp, và do đó chi phí phụ trội (*overhead*) càng cao.

Thay vào đó, sẽ tốt hơn nếu các consumer được thông báo khi có sự kiện mới xuất hiện. Các cơ sở dữ liệu truyền thống không hỗ trợ tốt cơ chế thông báo kiểu này: cơ sở dữ liệu quan hệ thường có *trigger*, có thể phản ứng với một thay đổi (ví dụ: một hàng được chèn vào bảng), nhưng chúng bị giới hạn rất nhiều về mặt chức năng và phần nào chỉ là một ý tưởng bổ sung sau trong thiết kế cơ sở dữ liệu [4, 5]. Thay vào đó, các công cụ chuyên dụng đã được phát triển cho mục đích gửi thông báo sự kiện.

### Hệ thống Nhắn tin (Messaging Systems)

Một cách tiếp cận phổ biến để thông báo cho các consumer về các sự kiện mới là sử dụng một **hệ thống nhắn tin (messaging system)**: producer gửi một thông điệp (*message*) chứa sự kiện, sau đó thông điệp này được đẩy (*push*) tới các consumer. Chúng ta đã đề cập sơ qua về các hệ thống này trước đây trong mục "Luồng dữ liệu truyền thông điệp" ở trang 136, nhưng bây giờ chúng ta sẽ đi vào chi tiết hơn.

Một kênh giao tiếp trực tiếp như đường ống Unix (*Unix pipe*) hoặc kết nối TCP giữa producer và consumer sẽ là một cách đơn giản để triển khai hệ thống nhắn tin. Tuy nhiên, hầu hết các hệ thống nhắn tin đều mở rộng mô hình cơ bản này. Cụ thể, đường ống Unix và TCP chỉ kết nối chính xác một bên gửi với một bên nhận, trong khi hệ thống nhắn tin cho phép nhiều nút producer gửi thông điệp tới cùng một topic và cho phép nhiều nút consumer nhận thông điệp trong một topic.

Trong mô hình xuất bản/đăng ký (*publish/subscribe*) này, các hệ thống khác nhau áp dụng nhiều cách tiếp cận đa dạng, và không có một câu trả lời duy nhất nào đúng cho mọi mục đích. Để phân biệt các hệ thống, việc đặt hai câu hỏi sau đặc biệt hữu ích:

1. *Điều gì xảy ra nếu các producer gửi thông điệp nhanh hơn tốc độ xử lý của các consumer?* Nhìn chung, có ba lựa chọn: hệ thống có thể loại bỏ thông điệp (*drop messages*), đệm thông điệp vào một hàng đợi (*buffer messages in a queue*), hoặc áp dụng **áp suất ngược (backpressure)** (còn gọi là *kiểm soát luồng - flow control*; tức là chặn producer không cho gửi thêm thông điệp). Ví dụ, đường ống Unix và TCP sử dụng kiểm soát luồng: chúng có một bộ đệm kích thước cố định nhỏ, và nếu bộ đệm này đầy, bên gửi sẽ bị chặn cho đến khi bên nhận lấy dữ liệu ra khỏi bộ đệm (xem mục "Tắc nghẽn mạng và xếp hàng" ở trang 282). Nếu các thông điệp được đệm trong một hàng đợi, điều quan trọng là phải hiểu chuyện gì xảy ra khi hàng đợi đó phình to. Hệ thống có bị sập nếu hàng đợi không còn nằm vừa trong bộ nhớ, hay nó sẽ ghi thông điệp ra đĩa? Nếu có, việc truy cập đĩa ảnh hưởng như thế nào đến hiệu năng của hệ thống nhắn tin [6]?
2. *Điều gì xảy ra nếu các nút gặp sự cố hoặc tạm thời ngoại tuyến — có thông điệp nào bị mất không?* Cũng giống như cơ sở dữ liệu, tính bền vững (*durability*) có thể đòi hỏi sự kết hợp giữa ghi xuống đĩa và/hoặc nhân bản dữ liệu (*replication*) (xem hộp thông tin "Nhân bản và Tính bền vững" ở trang 227), điều này đi kèm với chi phí. Nếu bạn có thể chấp nhận đôi khi làm mất thông điệp, bạn có thể đạt được thông lượng (*throughput*) cao hơn và độ trễ thấp hơn trên cùng một phần cứng. Việc mất thông điệp có chấp nhận được hay không phụ thuộc rất nhiều vào ứng dụng. Ví dụ, với các chỉ số cảm biến và số liệu đo đạc được truyền định kỳ, việc thỉnh thoảng thiếu một điểm dữ liệu có lẽ không quan trọng, vì một giá trị cập nhật mới sẽ được gửi ngay sau đó ít lâu. Tuy nhiên, hãy cẩn trọng rằng nếu một lượng lớn thông điệp bị loại bỏ, có thể không dễ dàng nhận ra ngay lập tức rằng các số liệu đang bị sai lệch [7]. Nếu bạn đang đếm số lượng sự kiện, việc chúng được gửi đi một cách đáng tin cậy là quan trọng hơn nhiều, vì mỗi thông điệp bị mất đồng nghĩa với các bộ đếm bị sai.

Một đặc tính tuyệt vời của các hệ thống xử lý theo lô mà chúng ta đã khám phá trong Chương 10 là chúng cung cấp một đảm bảo độ tin cậy mạnh mẽ: các tác vụ bị lỗi sẽ tự động được thử lại, và đầu ra dang dở từ các tác vụ bị lỗi sẽ tự động bị hủy bỏ. Điều này có nghĩa là đầu ra giống hệt như thể chưa từng có sự cố nào xảy ra, giúp đơn giản hóa mô hình lập trình. Phần sau của chương này, chúng ta sẽ xem xét cách có thể cung cấp các đảm bảo tương tự trong ngữ cảnh xử lý luồng.

#### Nhắn tin trực tiếp từ producer đến consumer

Một số hệ thống nhắn tin sử dụng giao tiếp mạng trực tiếp giữa các producer và consumer mà không đi qua các nút trung gian:

- **UDP multicast** được sử dụng rộng rãi trong ngành tài chính cho các luồng như bảng giá thị trường chứng khoán, nơi độ trễ thấp là yếu tố sống còn [8]. Mặc dù bản thân UDP là giao thức không đáng tin cậy, các giao thức ở tầng ứng dụng có thể khôi phục các gói tin (*packet*) bị mất (producer phải ghi nhớ các gói tin đã gửi để có thể truyền lại theo yêu cầu).
- Các thư viện nhắn tin không cần broker (*brokerless*) như **ZeroMQ** [9] và **nanomsg** áp dụng cách tiếp cận tương tự, triển khai mô hình nhắn tin publish/subscribe trên nền TCP hoặc IP multicast.
- **StatsD** [10] và **Brubeck** [7] sử dụng giao thức nhắn tin UDP không đáng tin cậy để thu thập các chỉ số từ mọi máy trên mạng và giám sát chúng. (Trong giao thức StatsD, các chỉ số bộ đếm chỉ chính xác nếu tất cả thông điệp đều được nhận; việc sử dụng UDP khiến các chỉ số này tốt nhất cũng chỉ mang tính xấp xỉ [11]. Xem thêm mục "TCP so với UDP" ở trang 283.)
- Nếu consumer cung cấp một dịch vụ trên mạng, producer có thể thực hiện một yêu cầu HTTP hoặc RPC trực tiếp (xem mục "Luồng dữ liệu qua dịch vụ: REST và RPC" ở trang 131) để đẩy thông điệp tới consumer. Đây chính là ý tưởng đằng sau **webhooks** [12], một mẫu thiết kế trong đó một URL gọi lại (*callback URL*) của dịch vụ này được đăng ký với một dịch vụ khác, và dịch vụ kia sẽ gửi yêu cầu tới URL đó bất cứ khi nào có sự kiện xảy ra.

Mặc dù các hệ thống nhắn tin trực tiếp này hoạt động tốt trong những tình huống mà chúng được thiết kế, chúng thường đòi hỏi mã nguồn ứng dụng phải nhận thức được khả năng mất thông điệp. Các lỗi mà chúng có thể chịu đựng khá hạn chế: ngay cả khi các giao thức phát hiện và truyền lại các gói tin bị mất trên mạng, chúng thường giả định rằng producer và consumer luôn trực tuyến liên tục. Nếu một consumer bị ngoại tuyến, nó có thể bỏ lỡ các thông điệp được gửi trong lúc không thể liên lạc. Một số giao thức cho phép producer thử lại các lần gửi thông điệp thất bại, nhưng cách tiếp cận này có thể sụp đổ nếu producer bị sập, làm mất bộ đệm các thông điệp mà nó đáng lẽ phải thử lại.

#### Bộ điều phối thông điệp (Message brokers)

Một giải pháp thay thế được sử dụng rộng rãi là gửi thông điệp thông qua một **bộ điều phối thông điệp (message broker)** (còn gọi là *hàng đợi thông điệp - message queue*), về bản chất là một loại cơ sở dữ liệu được tối ưu hóa để xử lý các luồng thông điệp [13]. Nó chạy như một máy chủ, với các producer và consumer kết nối tới nó như các client. Producer ghi thông điệp vào broker, và consumer nhận chúng bằng cách đọc từ broker.

Bằng cách tập trung dữ liệu tại broker, các hệ thống này có thể dễ dàng chịu đựng hơn việc các client đến rồi đi (kết nối, ngắt kết nối và gặp sự cố), và bài toán về tính bền vững được chuyển sang cho broker. Một số Message Broker chỉ lưu giữ thông điệp trong bộ nhớ, trong khi những hệ thống khác (tùy theo cấu hình) ghi chúng xuống đĩa để không bị mất trong trường hợp broker bị sập. Khi đối mặt với các consumer chậm, chúng thường cho phép xếp hàng không giới hạn (thay vì loại bỏ thông điệp hoặc áp dụng backpressure), mặc dù lựa chọn này cũng có thể phụ thuộc vào cấu hình.

Một hệ quả của việc xếp hàng là các consumer thường hoạt động bất đồng bộ (*asynchronous*): khi một producer gửi thông điệp, thông thường nó chỉ đợi broker xác nhận rằng đã đệm thông điệp chứ không đợi thông điệp được xử lý bởi các consumer. Việc phân phối tới consumer sẽ diễn ra tại một thời điểm không xác định trong tương lai — thường chỉ trong một phần nhỏ của giây, nhưng đôi khi chậm hơn đáng kể nếu có hàng đợi tồn đọng (*queue backlog*).

#### So sánh Message Broker và Cơ sở dữ liệu

Một số Message Broker thậm chí có thể tham gia vào các giao thức cam kết hai pha (*two-phase commit*) bằng cách sử dụng XA hoặc JTA (xem mục "Giao dịch phân tán trong thực tế" ở trang 360). Tính năng này khiến chúng có bản chất khá giống với cơ sở dữ liệu, mặc dù vẫn có những khác biệt thực tế quan trọng giữa Message Broker và cơ sở dữ liệu:

- Cơ sở dữ liệu thường lưu giữ dữ liệu cho đến khi nó bị xóa một cách tường minh, trong khi hầu hết Message Broker tự động xóa thông điệp khi nó đã được gửi thành công tới các consumer. Những Message Broker như vậy không phù hợp để lưu trữ dữ liệu dài hạn.
- Vì nhanh chóng xóa thông điệp, hầu hết Message Broker giả định rằng tập dữ liệu đang làm việc (*working set*) của chúng khá nhỏ — tức là các hàng đợi ngắn. Nếu broker cần đệm một lượng lớn thông điệp vì các consumer xử lý chậm (có thể phải tràn thông điệp ra đĩa nếu chúng không còn nằm vừa trong bộ nhớ), mỗi thông điệp riêng lẻ sẽ mất nhiều thời gian hơn để xử lý, và thông lượng tổng thể có thể bị suy giảm [6].
- Cơ sở dữ liệu thường hỗ trợ các chỉ mục phụ (*secondary indexes*) và nhiều cách tìm kiếm dữ liệu khác nhau, trong khi Message Broker thường hỗ trợ một số cách đăng ký theo dõi tập con các topic khớp với một mẫu nào đó. Cơ chế tuy khác nhau, nhưng về bản chất cả hai đều là cách để client chọn ra phần dữ liệu mà nó muốn biết.
- Khi truy vấn một cơ sở dữ liệu, kết quả thường dựa trên một bản chụp nhanh tại một thời điểm (*point-in-time snapshot*) của dữ liệu; nếu một client khác sau đó ghi thứ gì đó vào cơ sở dữ liệu làm thay đổi kết quả truy vấn, client đầu tiên không hề biết rằng kết quả trước đó của nó đã lỗi thời (trừ khi nó lặp lại truy vấn, hoặc thăm dò thay đổi). Ngược lại, Message Broker không hỗ trợ các truy vấn tùy ý, nhưng chúng thông báo cho client khi dữ liệu thay đổi (tức là khi có thông điệp mới).

Đây là góc nhìn truyền thống về Message Broker, được gói gọn trong các chuẩn như **JMS** [14] và **AMQP** [15], và được triển khai trong các phần mềm như RabbitMQ, ActiveMQ, HornetQ, Qpid, TIBCO Enterprise Message Service, IBM MQ, Azure Service Bus và Google Cloud Pub/Sub [16].

#### Nhiều consumer (Multiple consumers)

Khi nhiều consumer cùng đọc thông điệp trong một topic, có hai mẫu nhắn tin chính được sử dụng, như minh họa trong Hình 11-1:

- **Cân bằng tải (Load balancing):** Mỗi thông điệp được gửi tới *một* trong các consumer, nhờ đó các consumer có thể chia sẻ công việc xử lý các thông điệp trong topic. Broker có thể phân bổ thông điệp tới các consumer một cách tùy ý. Mẫu này hữu ích khi thông điệp tốn nhiều chi phí để xử lý, và bạn muốn có thể thêm các consumer để xử lý song song (*parallelize*). (Trong AMQP, bạn có thể triển khai cân bằng tải bằng cách cho nhiều client cùng tiêu thụ từ một hàng đợi chung, còn trong JMS nó được gọi là *shared subscription*.)
- **Phân tán (Fan-out):** Mỗi thông điệp được gửi tới *tất cả* các consumer. Fan-out cho phép nhiều consumer độc lập cùng "bắt sóng" vào một luồng phát thông điệp chung mà không làm ảnh hưởng lẫn nhau — tương đương trong xử lý luồng của việc có nhiều tác vụ theo lô khác nhau cùng đọc chung một tệp đầu vào. (Tính năng này được cung cấp bởi *topic subscriptions* trong JMS, và *exchange bindings* trong AMQP.)

![Hình 11-1](images/fig_11_1.png)

> *[Hình 11-1]* (a) Cân bằng tải (load balancing): chia sẻ công việc tiêu thụ một topic giữa các consumer (Producer 1, Producer 2 gửi vào Broker, các thông điệp m1..m5 được chia xen kẽ cho Consumer 1 và Consumer 2); (b) Phân tán (fan-out): gửi mỗi thông điệp tới nhiều consumer (cả Consumer 1 và Consumer 2 đều nhận đầy đủ m1..m4).

Hai mẫu này có thể được kết hợp với nhau: ví dụ, hai nhóm consumer riêng biệt có thể cùng đăng ký một topic, sao cho mỗi nhóm tập thể đều nhận được tất cả thông điệp, nhưng bên trong mỗi nhóm chỉ có một nút nhận mỗi thông điệp.

#### Xác nhận và gửi lại (Acknowledgments and redelivery)

Các consumer có thể bị sập bất cứ lúc nào, vì vậy hoàn toàn có thể xảy ra trường hợp broker gửi một thông điệp tới consumer nhưng consumer không bao giờ xử lý nó, hoặc chỉ xử lý một phần trước khi sập. Để đảm bảo thông điệp không bị mất, các Message Broker sử dụng cơ chế **xác nhận (acknowledgments)**: một client phải thông báo tường minh cho broker khi nó đã xử lý xong một thông điệp để broker có thể xóa thông điệp đó khỏi hàng đợi.

Nếu kết nối tới client bị đóng hoặc hết thời gian chờ (*time out*) mà broker chưa nhận được xác nhận, nó giả định rằng thông điệp chưa được xử lý, và do đó nó gửi lại (*redeliver*) thông điệp đó tới một consumer khác. (Lưu ý rằng hoàn toàn có thể xảy ra trường hợp thông điệp thực chất đã được xử lý hoàn toàn, nhưng gói tin xác nhận bị mất trên mạng. Việc xử lý tình huống này đòi hỏi một giao thức cam kết nguyên tử, như đã thảo luận trong mục "Giao dịch phân tán trong thực tế" ở trang 360.)

Khi kết hợp với cân bằng tải, hành vi gửi lại này tạo ra một hiệu ứng thú vị đối với thứ tự của các thông điệp. Trong Hình 11-2, các consumer nhìn chung xử lý thông điệp theo đúng thứ tự mà chúng được gửi bởi các producer. Tuy nhiên, consumer 2 bị sập trong khi đang xử lý thông điệp `m3`, cùng lúc consumer 1 đang xử lý thông điệp `m4`. Thông điệp `m3` chưa được xác nhận sau đó được gửi lại cho consumer 1, dẫn đến việc consumer 1 xử lý các thông điệp theo thứ tự `m4`, `m3`, `m5`. Như vậy, `m3` và `m4` không được phân phối theo đúng thứ tự mà producer 1 đã gửi.

![Hình 11-2](images/fig_11_2.png)

> *[Hình 11-2]* Consumer 2 bị sập trong khi đang xử lý `m3`, nên `m3` được gửi lại cho Consumer 1 ở một thời điểm sau đó (khi Consumer 1 đã nhận và xử lý `m4`).

Ngay cả khi Message Broker cố gắng bảo toàn thứ tự thông điệp (theo yêu cầu của cả hai chuẩn JMS và AMQP), sự kết hợp giữa cân bằng tải và gửi lại tất yếu dẫn đến việc các thông điệp bị đảo thứ tự (*reordered*). Để tránh vấn đề này, bạn có thể sử dụng một hàng đợi riêng cho mỗi consumer (tức là không dùng tính năng cân bằng tải). Việc đảo thứ tự thông điệp không phải là vấn đề nếu các thông điệp hoàn toàn độc lập với nhau, nhưng nó có thể rất quan trọng nếu có các phụ thuộc nhân quả (*causal dependencies*) giữa các thông điệp, như chúng ta sẽ thấy ở phần sau của chương.

### Nhật ký Phân vùng (Partitioned Logs)

Việc gửi một gói tin qua mạng hoặc thực hiện một yêu cầu tới dịch vụ mạng thông thường là một thao tác nhất thời (*transient*) không để lại dấu vết vĩnh viễn. Mặc dù có thể ghi lại nó vĩnh viễn (bằng cách bắt gói tin và ghi nhật ký), chúng ta thường không nghĩ về nó theo cách đó. Ngay cả các Message Broker ghi thông điệp một cách bền vững xuống đĩa cũng nhanh chóng xóa chúng ngay sau khi đã gửi tới các consumer, bởi vì chúng được xây dựng xoay quanh tư duy truyền tin nhất thời.

Các cơ sở dữ liệu và hệ thống tệp lại đi theo hướng ngược lại: mọi thứ được ghi vào cơ sở dữ liệu hoặc tệp thường được kỳ vọng sẽ được lưu trữ vĩnh viễn, ít nhất là cho đến khi có ai đó chủ động chọn xóa nó đi.

Sự khác biệt trong tư duy này có tác động rất lớn đến cách tạo ra dữ liệu phái sinh. Một tính năng cốt lõi của các tiến trình theo lô, như đã thảo luận trong Chương 10, là bạn có thể chạy lại chúng nhiều lần, thử nghiệm các bước xử lý mà không sợ làm hỏng đầu vào (vì đầu vào là chỉ đọc — *read-only*). Điều này không đúng với kiểu nhắn tin AMQP/JMS: việc nhận một thông điệp mang tính phá hủy (*destructive*) nếu xác nhận làm thông điệp bị xóa khỏi broker, do đó bạn không thể chạy lại cùng một consumer và kỳ vọng nhận được cùng một kết quả. Nếu bạn thêm một consumer mới vào hệ thống nhắn tin, nó thường chỉ bắt đầu nhận các thông điệp được gửi sau thời điểm nó đăng ký; mọi thông điệp trước đó đã biến mất và không thể khôi phục. Hãy đối chiếu điều này với tệp và cơ sở dữ liệu, nơi bạn có thể thêm một client mới bất cứ lúc nào, và nó có thể đọc dữ liệu đã được ghi từ rất lâu trong quá khứ (miễn là dữ liệu đó chưa bị ứng dụng ghi đè hoặc xóa bỏ một cách tường minh).

Tại sao chúng ta không thể có một mô hình lai, kết hợp cách tiếp cận lưu trữ bền vững của cơ sở dữ liệu với khả năng thông báo độ trễ thấp của hệ thống nhắn tin? Đó chính là ý tưởng đằng sau các **Message Broker dựa trên nhật ký (log-based message brokers)**.

#### Sử dụng nhật ký để lưu trữ thông điệp

Một **nhật ký (log)** đơn giản là một chuỗi các bản ghi chỉ nối thêm (*append-only*) trên đĩa. Trước đây chúng ta đã thảo luận về nhật ký trong ngữ cảnh của các công cụ lưu trữ cấu trúc nhật ký (*log-structured storage engines*) và nhật ký ghi trước (*write-ahead logs*) ở Chương 3, cũng như trong ngữ cảnh nhân bản dữ liệu ở Chương 5.

Chính cấu trúc tương tự đó có thể được dùng để triển khai một Message Broker: producer gửi một thông điệp bằng cách nối thêm nó vào cuối nhật ký, và consumer nhận thông điệp bằng cách đọc nhật ký một cách tuần tự. Nếu một consumer đọc đến cuối nhật ký, nó sẽ đợi thông báo rằng có thông điệp mới được nối thêm vào. Công cụ `tail -f` của Unix, vốn theo dõi một tệp để xem dữ liệu được nối thêm vào, về cơ bản hoạt động theo cách này.

Để mở rộng quy mô lên thông lượng cao hơn mức mà một ổ đĩa đơn lẻ có thể đáp ứng, nhật ký có thể được **phân vùng (partitioned)** (theo nghĩa của Chương 6). Các phân vùng khác nhau sau đó có thể được đặt trên các máy khác nhau, biến mỗi phân vùng thành một nhật ký riêng biệt có thể đọc và ghi độc lập với các phân vùng khác. Một topic khi đó có thể được định nghĩa là một nhóm các phân vùng cùng mang thông điệp thuộc một loại. Cách tiếp cận này được minh họa trong Hình 11-3.

Bên trong mỗi phân vùng, broker gán một số thứ tự tăng đơn điệu, gọi là **offset**, cho mỗi thông điệp (trong Hình 11-3, các con số trong ô vuông là offset của thông điệp). Số thứ tự như vậy hoàn toàn có ý nghĩa vì một phân vùng là chỉ nối thêm, nên các thông điệp bên trong một phân vùng có thứ tự toàn phần (*totally ordered*). Không có đảm bảo về thứ tự giữa các phân vùng khác nhau.

![Hình 11-3](images/fig_11_3.png)

> *[Hình 11-3]* Các producer gửi thông điệp bằng cách nối thêm chúng vào tệp phân vùng của topic (`Partition 0`, `Partition 1`, `Partition 2`), và các consumer đọc các tệp này một cách tuần tự (ví dụ: Nhóm consumer B theo dõi `offset for B.1 = 5`, `offset for B.2 = 9`).

**Apache Kafka** [17, 18], **Amazon Kinesis Streams** [19], và **DistributedLog** của Twitter [20, 21] là các Message Broker dựa trên nhật ký hoạt động theo cách này. Google Cloud Pub/Sub có kiến trúc tương tự nhưng cung cấp một API kiểu JMS thay vì một lớp trừu tượng nhật ký [16]. Mặc dù các Message Broker này ghi tất cả thông điệp xuống đĩa, chúng vẫn có thể đạt được thông lượng hàng triệu thông điệp mỗi giây bằng cách phân vùng trên nhiều máy, và đạt khả năng chịu lỗi (*fault tolerance*) bằng cách nhân bản thông điệp [22, 23].

#### So sánh nhật ký với nhắn tin truyền thống

Cách tiếp cận dựa trên nhật ký hỗ trợ hiển nhiên cho nhắn tin phân tán (fan-out), bởi vì nhiều consumer có thể đọc nhật ký một cách độc lập mà không ảnh hưởng đến nhau — việc đọc một thông điệp không xóa nó khỏi nhật ký.

Để đạt được cân bằng tải trên một nhóm consumer, thay vì gán từng thông điệp riêng lẻ cho các client consumer, broker có thể gán *toàn bộ các phân vùng* cho các nút trong nhóm consumer. Mỗi client sau đó sẽ tiêu thụ tất cả các thông điệp trong các phân vùng mà nó được gán. Thông thường, khi một consumer được gán một phân vùng nhật ký, nó đọc các thông điệp trong phân vùng đó một cách tuần tự, theo kiểu đơn luồng đơn giản. Cách tiếp cận cân bằng tải thô (*coarse-grained*) này có một số nhược điểm:

- Số lượng nút chia sẻ công việc tiêu thụ một topic tối đa chỉ có thể bằng số lượng phân vùng nhật ký trong topic đó, vì các thông điệp trong cùng một phân vùng đều được gửi tới cùng một nút.[^1]
- Nếu một thông điệp đơn lẻ mất nhiều thời gian để xử lý, nó sẽ làm đình trệ việc xử lý các thông điệp tiếp theo trong phân vùng đó (một dạng *tắc nghẽn đầu hàng - head-of-line blocking*; xem mục "Mô tả Hiệu năng" ở trang 13).

Do đó, trong những tình huống mà thông điệp có chi phí xử lý đắt đỏ và bạn muốn song song hóa việc xử lý theo từng thông điệp, đồng thời thứ tự thông điệp không quá quan trọng, Message Broker kiểu JMS/AMQP sẽ thích hợp hơn. Ngược lại, trong những tình huống có thông lượng thông điệp cao, mỗi thông điệp xử lý nhanh và thứ tự thông điệp là quan trọng, cách tiếp cận dựa trên nhật ký hoạt động cực kỳ hiệu quả.

[^1]: Có thể tạo ra một cơ chế cân bằng tải trong đó hai consumer chia sẻ công việc xử lý một phân vùng bằng cách cả hai cùng đọc toàn bộ tập thông điệp, nhưng một bên chỉ xử lý các thông điệp có offset chẵn trong khi bên kia xử lý các offset lẻ. Hoặc bạn có thể trải việc xử lý thông điệp qua một nhóm luồng (*thread pool*), nhưng cách đó làm phức tạp việc quản lý offset của consumer. Nhìn chung, việc xử lý đơn luồng trên một phân vùng vẫn được ưu tiên hơn, và mức độ song song có thể được tăng lên bằng cách sử dụng nhiều phân vùng hơn.

#### Offset của consumer (Consumer offsets)

Việc tiêu thụ một phân vùng một cách tuần tự giúp dễ dàng biết được những thông điệp nào đã được xử lý: tất cả thông điệp có offset nhỏ hơn offset hiện tại của consumer đều đã được xử lý, và tất cả thông điệp có offset lớn hơn đều chưa được nhìn thấy. Do đó, broker không cần phải theo dõi xác nhận cho từng thông điệp riêng lẻ — nó chỉ cần định kỳ ghi nhận lại offset của consumer. Chi phí ghi sổ giảm bớt cùng các cơ hội gom lô (*batching*) và xử lý đường ống (*pipelining*) trong cách tiếp cận này giúp tăng thông lượng của các hệ thống dựa trên nhật ký.

Offset này thực chất rất giống với *số thứ tự nhật ký (log sequence number)* thường thấy trong cơ chế nhân bản cơ sở dữ liệu đơn leader, vốn đã được chúng ta thảo luận trong mục "Thiết lập các Follower mới" ở trang 155. Trong nhân bản cơ sở dữ liệu, số thứ tự nhật ký cho phép một follower kết nối lại với leader sau khi bị ngắt kết nối và tiếp tục quá trình nhân bản mà không bỏ sót bất kỳ thao tác ghi nào. Chính xác nguyên lý tương tự được áp dụng ở đây: Message Broker đóng vai trò như một cơ sở dữ liệu leader, còn consumer đóng vai trò như một follower.

Nếu một nút consumer gặp sự cố, một nút khác trong nhóm consumer sẽ được gán các phân vùng của consumer bị lỗi đó, và nó bắt đầu tiêu thụ thông điệp tại offset được ghi nhận gần nhất. Nếu consumer trước đó đã xử lý các thông điệp tiếp theo nhưng chưa kịp ghi nhận offset của chúng, những thông điệp đó sẽ được xử lý lần thứ hai khi khởi động lại. Chúng ta sẽ thảo luận các cách giải quyết vấn đề này ở phần sau của chương.

#### Sử dụng dung lượng đĩa (Disk space usage)

Nếu bạn chỉ bao giờ cũng nối thêm vào nhật ký, cuối cùng bạn sẽ hết dung lượng đĩa. Để thu hồi dung lượng đĩa, nhật ký thực chất được chia thành các **phân đoạn (segments)**, và theo thời gian các phân đoạn cũ sẽ bị xóa hoặc chuyển sang kho lưu trữ (*archive storage*). (Chúng ta sẽ thảo luận một cách tinh vi hơn để giải phóng dung lượng đĩa ở phần sau.)

Điều này có nghĩa là nếu một consumer chậm không thể theo kịp tốc độ thông điệp, và nó tụt lại phía sau quá xa đến mức offset của nó trỏ vào một phân đoạn đã bị xóa, nó sẽ bỏ lỡ một số thông điệp. Về mặt hiệu quả, nhật ký triển khai một bộ đệm kích thước hữu hạn biết loại bỏ các thông điệp cũ khi đầy, còn được gọi là *bộ đệm vòng (circular buffer / ring buffer)*. Tuy nhiên, vì bộ đệm đó nằm trên đĩa, nó có thể rất lớn.

Hãy làm một phép tính ước lượng nhanh (*back-of-the-envelope calculation*). Tại thời điểm viết sách, một ổ đĩa cứng dung lượng lớn điển hình có dung lượng 6 TB và thông lượng ghi tuần tự là 150 MB/giây. Nếu bạn ghi thông điệp với tốc độ nhanh nhất có thể, sẽ mất khoảng 11 giờ để lấp đầy ổ đĩa. Như vậy, ổ đĩa có thể đệm lượng thông điệp tương đương 11 giờ, sau đó nó sẽ bắt đầu ghi đè lên các thông điệp cũ. Tỷ lệ này giữ nguyên ngay cả khi bạn sử dụng nhiều ổ đĩa và nhiều máy. Trong thực tế, các hệ thống triển khai hiếm khi sử dụng hết toàn bộ băng thông (*bandwidth*) ghi của đĩa, nên nhật ký thường có thể giữ một bộ đệm dữ liệu cho vài ngày hoặc thậm chí vài tuần.

Bất kể bạn lưu giữ thông điệp trong bao lâu, thông lượng của một nhật ký vẫn ít nhiều không đổi, vì đằng nào mọi thông điệp cũng được ghi xuống đĩa [18]. Hành vi này trái ngược với các hệ thống nhắn tin mặc định giữ thông điệp trong bộ nhớ và chỉ ghi xuống đĩa khi hàng đợi phình quá lớn: các hệ thống đó chạy nhanh khi hàng đợi ngắn và trở nên chậm đi nhiều khi bắt đầu phải ghi xuống đĩa, do đó thông lượng phụ thuộc vào lượng lịch sử được lưu giữ.

#### Khi consumer không theo kịp producer

Ở đầu mục "Hệ thống Nhắn tin" (trang 441), chúng ta đã thảo luận ba lựa chọn về việc phải làm gì nếu consumer không thể theo kịp tốc độ gửi thông điệp của producer: loại bỏ thông điệp, đệm dữ liệu, hoặc áp dụng backpressure. Trong bảng phân loại này, cách tiếp cận dựa trên nhật ký là một dạng đệm dữ liệu với một bộ đệm kích thước lớn nhưng cố định (bị giới hạn bởi dung lượng đĩa khả dụng).

Nếu một consumer tụt lại phía sau quá xa đến mức các thông điệp nó cần đã cũ hơn những gì còn lưu trên đĩa, nó sẽ không thể đọc được những thông điệp đó — vì vậy broker thực chất đã loại bỏ các thông điệp cũ vượt quá sức chứa của bộ đệm. Bạn có thể giám sát xem một consumer đang tụt lại phía sau đầu nhật ký bao xa, và phát cảnh báo nếu nó tụt lại đáng kể. Vì bộ đệm lớn, người vận hành có đủ thời gian để sửa chữa consumer chậm đó và cho phép nó bắt kịp trước khi bắt đầu bị mất thông điệp.

Ngay cả khi một consumer thực sự tụt lại quá xa và bắt đầu mất thông điệp, chỉ duy nhất consumer đó bị ảnh hưởng; nó không làm gián đoạn dịch vụ đối với các consumer khác. Thực tế này là một lợi thế vận hành rất lớn: bạn có thể tiêu thụ thử nghiệm một nhật ký production cho mục đích phát triển, kiểm thử hoặc gỡ lỗi mà không phải lo lắng nhiều về việc làm gián đoạn các dịch vụ production. Khi một consumer bị tắt hoặc bị sập, nó ngừng tiêu tốn tài nguyên — thứ duy nhất còn lại là offset của nó. Hành vi này cũng trái ngược với các Message Broker truyền thống, nơi bạn cần cẩn thận xóa bỏ bất kỳ hàng đợi nào có consumer đã bị tắt — nếu không chúng sẽ tiếp tục tích tụ thông điệp một cách vô ích và chiếm mất bộ nhớ của các consumer vẫn đang hoạt động.

#### Phát lại các thông điệp cũ (Replaying old messages)

Chúng ta đã lưu ý trước đây rằng với các Message Broker kiểu AMQP và JMS, việc xử lý và xác nhận thông điệp là một thao tác mang tính phá hủy, vì nó làm các thông điệp bị xóa trên broker. Mặt khác, trong một Message Broker dựa trên nhật ký, việc tiêu thụ thông điệp giống như đọc từ một tệp hơn: đó là một thao tác chỉ đọc và không làm thay đổi nhật ký.

Tác dụng phụ duy nhất của việc xử lý, bên cạnh bất kỳ đầu ra nào của consumer, là offset của consumer tiến về phía trước. Nhưng offset nằm dưới sự kiểm soát của consumer, nên nó có thể dễ dàng được điều chỉnh nếu cần: ví dụ, bạn có thể khởi chạy một bản sao của consumer với các offset của ngày hôm qua và ghi đầu ra vào một vị trí khác, nhằm xử lý lại lượng thông điệp của ngày hôm qua. Bạn có thể lặp lại việc này bao nhiêu lần tùy thích, thay đổi mã nguồn xử lý mỗi lần.

Khía cạnh này làm cho việc nhắn tin dựa trên nhật ký giống với các tiến trình theo lô ở chương trước hơn, nơi dữ liệu phái sinh được tách biệt rõ ràng khỏi dữ liệu đầu vào thông qua một tiến trình biến đổi có thể lặp lại. Nó cho phép thử nghiệm nhiều hơn và khôi phục dễ dàng hơn từ các lỗi và bug, biến nó thành một công cụ tuyệt vời để tích hợp các luồng dữ liệu trong một tổ chức [24].

## Cơ sở dữ liệu và Luồng (Databases and Streams)

Chúng ta đã rút ra một số so sánh giữa Message Broker và cơ sở dữ liệu. Mặc dù theo truyền thống chúng được coi là các nhóm công cụ tách biệt, chúng ta đã thấy các Message Broker dựa trên nhật ký thành công như thế nào khi lấy ý tưởng từ cơ sở dữ liệu và áp dụng vào việc nhắn tin.

Chúng ta cũng có thể đi theo chiều ngược lại: lấy ý tưởng từ nhắn tin và luồng, rồi áp dụng vào cơ sở dữ liệu. Trước đó, chúng ta đã nói rằng một sự kiện là bản ghi về điều gì đó đã xảy ra tại một thời điểm. Điều đã xảy ra có thể là một hành động của người dùng (ví dụ: gõ một truy vấn tìm kiếm), hoặc một phép đo cảm biến, nhưng nó cũng có thể là *một thao tác ghi vào cơ sở dữ liệu*. Thực tế rằng một thứ gì đó đã được ghi vào cơ sở dữ liệu là một sự kiện có thể được ghi nhận, lưu trữ và xử lý.

Nhận xét này cho thấy mối liên hệ giữa cơ sở dữ liệu và luồng sâu sắc hơn nhiều so với việc chỉ lưu trữ vật lý các nhật ký trên đĩa — nó mang tính nền tảng. Thực tế, một **nhật ký nhân bản (replication log)** (xem mục "Triển khai Nhật ký Nhân bản" ở trang 158) chính là một luồng các sự kiện ghi cơ sở dữ liệu, được tạo ra bởi leader khi nó xử lý các giao dịch. Các follower áp dụng luồng thao tác ghi đó vào bản sao cơ sở dữ liệu của riêng mình và nhờ vậy có được một bản sao chính xác của cùng một dữ liệu. Các sự kiện trong nhật ký nhân bản mô tả những thay đổi dữ liệu đã xảy ra.

Chúng ta cũng đã bắt gặp nguyên lý **nhân bản máy trạng thái (state machine replication)** trong mục "Phát quảng bá Thứ tự Toàn phần" ở trang 348, phát biểu rằng: nếu mọi sự kiện đại diện cho một thao tác ghi vào cơ sở dữ liệu, và mọi bản sao (*replica*) xử lý cùng các sự kiện theo cùng một thứ tự, thì tất cả các bản sao sẽ kết thúc ở cùng một trạng thái cuối cùng. (Việc xử lý một sự kiện được giả định là một thao tác tất định — *deterministic*.) Đó chẳng qua là một trường hợp khác của luồng sự kiện!

Trong phần này, trước tiên chúng ta sẽ xem xét một vấn đề nảy sinh trong các hệ thống dữ liệu không đồng nhất, sau đó khám phá cách giải quyết nó bằng cách đưa các ý tưởng từ luồng sự kiện vào cơ sở dữ liệu.

### Giữ các Hệ thống Đồng bộ (Keeping Systems in Sync)

Như chúng ta đã thấy xuyên suốt cuốn sách này, không có một hệ thống đơn lẻ nào có thể thỏa mãn mọi nhu cầu lưu trữ, truy vấn và xử lý dữ liệu. Trong thực tế, hầu hết các ứng dụng không tầm thường đều cần kết hợp nhiều công nghệ khác nhau để đáp ứng các yêu cầu của mình: ví dụ, sử dụng cơ sở dữ liệu OLTP để phục vụ yêu cầu của người dùng, bộ nhớ đệm (*cache*) để tăng tốc các yêu cầu phổ biến, chỉ mục toàn văn (*full-text index*) để xử lý các truy vấn tìm kiếm, và kho dữ liệu (*data warehouse*) cho mục đích phân tích. Mỗi hệ thống này có bản sao dữ liệu riêng, được lưu trữ dưới dạng biểu diễn riêng được tối ưu hóa cho mục đích riêng của nó.

Khi cùng một dữ liệu hoặc các dữ liệu liên quan xuất hiện ở nhiều nơi khác nhau, chúng cần được giữ đồng bộ với nhau: nếu một mục được cập nhật trong cơ sở dữ liệu, nó cũng cần được cập nhật trong cache, các chỉ mục tìm kiếm và kho dữ liệu. Với kho dữ liệu, việc đồng bộ này thường được thực hiện bởi các tiến trình ETL (xem mục "Kho dữ liệu" ở trang 91), thường bằng cách lấy toàn bộ bản sao của cơ sở dữ liệu, biến đổi nó và nạp hàng loạt vào kho dữ liệu — nói cách khác, là một tiến trình theo lô. Tương tự, chúng ta đã thấy trong mục "Đầu ra của các quy trình xử lý theo lô" ở trang 411 cách các chỉ mục tìm kiếm, hệ thống gợi ý và các hệ thống dữ liệu phái sinh khác có thể được tạo bằng các tiến trình theo lô.

Nếu việc kết xuất toàn bộ cơ sở dữ liệu định kỳ là quá chậm, một giải pháp thay thế đôi khi được sử dụng là **ghi kép (dual writes)**, trong đó mã nguồn ứng dụng chủ động ghi vào từng hệ thống khi dữ liệu thay đổi: ví dụ, đầu tiên ghi vào cơ sở dữ liệu, sau đó cập nhật chỉ mục tìm kiếm, rồi vô hiệu hóa các mục trong cache (hoặc thậm chí thực hiện các thao tác ghi đó đồng thời).

Tuy nhiên, ghi kép có một số vấn đề nghiêm trọng, một trong số đó là **Race Condition** được minh họa trong Hình 11-4. Trong ví dụ này, hai client đồng thời muốn cập nhật một mục `X`: client 1 muốn đặt giá trị thành `A`, và client 2 muốn đặt thành `B`. Cả hai client đầu tiên đều ghi giá trị mới vào cơ sở dữ liệu, sau đó ghi vào chỉ mục tìm kiếm. Do thời điểm xảy ra không may, các yêu cầu bị xen kẽ nhau: cơ sở dữ liệu nhận thao tác ghi từ client 1 đặt giá trị thành `A` trước, sau đó nhận thao tác ghi từ client 2 đặt giá trị thành `B`, nên giá trị cuối cùng trong cơ sở dữ liệu là `B`. Chỉ mục tìm kiếm lại nhận thao tác ghi từ client 2 trước, rồi mới đến client 1, nên giá trị cuối cùng trong chỉ mục tìm kiếm là `A`. Hai hệ thống bây giờ trở nên bất nhất vĩnh viễn với nhau, mặc dù không có lỗi nào xảy ra.

![Hình 11-4](images/fig_11_4.png)

> *[Hình 11-4]* Trong cơ sở dữ liệu, `X` đầu tiên được đặt thành `A` rồi thành `B`, trong khi tại chỉ mục tìm kiếm các thao tác ghi lại đến theo thứ tự ngược lại (`B` trước, `A` sau).

Trừ khi bạn có một cơ chế phát hiện xử lý đồng thời (*concurrency*) bổ sung nào đó, chẳng hạn như vector phiên bản (*version vectors*) mà chúng ta đã thảo luận trong mục "Phát hiện các thao tác ghi đồng thời" ở trang 184, bạn thậm chí sẽ không nhận ra rằng các thao tác ghi đồng thời đã xảy ra — một giá trị sẽ âm thầm ghi đè lên giá trị kia.

Một vấn đề khác của ghi kép là một trong các thao tác ghi có thể thất bại trong khi thao tác kia thành công. Đây là vấn đề về khả năng chịu lỗi hơn là vấn đề xử lý đồng thời, nhưng nó cũng dẫn đến hệ quả là hai hệ thống trở nên bất nhất với nhau. Việc đảm bảo rằng cả hai cùng thành công hoặc cùng thất bại là một trường hợp của bài toán cam kết nguyên tử (*atomic commit*), vốn rất tốn kém để giải quyết (xem mục "Cam kết nguyên tử và Cam kết hai pha (2PC)" ở trang 354).

Nếu bạn chỉ có một cơ sở dữ liệu được nhân bản với một leader duy nhất, thì leader đó quyết định thứ tự các thao tác ghi, nên cách tiếp cận nhân bản máy trạng thái hoạt động hiệu quả giữa các bản sao của cơ sở dữ liệu. Tuy nhiên, trong Hình 11-4 không có một leader duy nhất: cơ sở dữ liệu có thể có một leader và chỉ mục tìm kiếm có thể có một leader, nhưng không bên nào đi theo bên nào, và do đó xung đột có thể xảy ra (xem mục "Nhân bản Đa-Leader" ở trang 168). Tình huống sẽ tốt hơn nhiều nếu thực sự chỉ có *một* leader duy nhất — ví dụ, cơ sở dữ liệu — và nếu chúng ta có thể biến chỉ mục tìm kiếm thành một follower của cơ sở dữ liệu. Nhưng liệu điều này có khả thi trong thực tế không?

### Thu thập Dữ liệu Thay đổi (Change Data Capture)

Vấn đề với nhật ký nhân bản của hầu hết các cơ sở dữ liệu là chúng từ lâu được coi là một chi tiết triển khai nội bộ của cơ sở dữ liệu, chứ không phải một API công khai. Các client được kỳ vọng là sẽ truy vấn cơ sở dữ liệu thông qua mô hình dữ liệu và ngôn ngữ truy vấn của nó, chứ không phải phân tích cú pháp nhật ký nhân bản và cố gắng trích xuất dữ liệu từ đó. Trong nhiều thập kỷ, nhiều cơ sở dữ liệu đơn giản là không có cách nào được tài liệu hóa để lấy nhật ký các thay đổi đã ghi vào chúng. Vì lý do đó, rất khó để lấy tất cả các thay đổi được thực hiện trong một cơ sở dữ liệu và nhân bản chúng sang một công nghệ lưu trữ khác như chỉ mục tìm kiếm, cache hoặc kho dữ liệu.

Gần đây, người ta ngày càng quan tâm đến **thu thập dữ liệu thay đổi (change data capture - CDC)**, là quá trình quan sát tất cả các thay đổi dữ liệu được ghi vào cơ sở dữ liệu và trích xuất chúng dưới dạng có thể nhân bản sang các hệ thống khác. CDC đặc biệt thú vị nếu các thay đổi được cung cấp dưới dạng một luồng, ngay lập tức khi chúng được ghi.

Ví dụ, bạn có thể thu thập các thay đổi trong cơ sở dữ liệu và liên tục áp dụng chính các thay đổi đó vào một chỉ mục tìm kiếm. Nếu nhật ký thay đổi được áp dụng theo cùng một thứ tự, bạn có thể kỳ vọng dữ liệu trong chỉ mục tìm kiếm sẽ khớp với dữ liệu trong cơ sở dữ liệu. Chỉ mục tìm kiếm và bất kỳ hệ thống dữ liệu phái sinh nào khác chỉ đơn giản là các consumer của luồng thay đổi, như minh họa trong Hình 11-5.

![Hình 11-5](images/fig_11_5.png)

> *[Hình 11-5]* Lấy dữ liệu theo đúng thứ tự nó được ghi vào một cơ sở dữ liệu gốc (*system of record*), thông qua Change Data Capture nối vào nhật ký thay đổi dữ liệu (`X=A`, `X=B`), và các consumer đọc nhật ký đó để áp dụng các thay đổi theo cùng một thứ tự cho các hệ thống dữ liệu phái sinh (Chỉ mục tìm kiếm, Kho dữ liệu).

#### Triển khai thu thập dữ liệu thay đổi (Implementing change data capture)

Chúng ta có thể gọi các consumer đọc nhật ký là các *hệ thống dữ liệu phái sinh*, như đã thảo luận trong phần giới thiệu Phần III: dữ liệu lưu trữ trong chỉ mục tìm kiếm và kho dữ liệu chỉ là một góc nhìn khác đối với dữ liệu trong hệ thống gốc (*system of record*). Thu thập dữ liệu thay đổi là một cơ chế đảm bảo rằng mọi thay đổi được thực hiện đối với hệ thống gốc đều được phản ánh trong các hệ thống dữ liệu phái sinh để các hệ thống phái sinh có một bản sao chính xác của dữ liệu.

Về bản chất, thu thập dữ liệu thay đổi biến một cơ sở dữ liệu thành leader (cơ sở dữ liệu mà các thay đổi được thu thập từ đó), và biến các hệ thống còn lại thành follower. Một Message Broker dựa trên nhật ký rất phù hợp để vận chuyển các sự kiện thay đổi từ cơ sở dữ liệu nguồn, vì nó bảo toàn thứ tự của các thông điệp (tránh được vấn đề đảo thứ tự ở Hình 11-2).

Các trigger cơ sở dữ liệu có thể được dùng để triển khai CDC (xem mục "Nhân bản dựa trên trigger" ở trang 161) bằng cách đăng ký các trigger quan sát mọi thay đổi trên các bảng dữ liệu và thêm các mục tương ứng vào một bảng nhật ký thay đổi (*changelog table*). Tuy nhiên, chúng thường mong manh và có chi phí hiệu năng đáng kể. Phân tích cú pháp nhật ký nhân bản có thể là một cách tiếp cận bền bỉ hơn, mặc dù nó cũng đi kèm các thách thức, chẳng hạn như xử lý các thay đổi lược đồ (*schema changes*).

**Databus** của LinkedIn [25], **Wormhole** của Facebook [26], và **Sherpa** của Yahoo! [27] sử dụng ý tưởng này ở quy mô lớn. **Bottled Water** triển khai CDC cho PostgreSQL bằng cách sử dụng một API giải mã nhật ký ghi trước (*write-ahead log*) [28], **Maxwell** và **Debezium** làm điều tương tự cho MySQL bằng cách phân tích cú pháp `binlog` [29, 30, 31], **Mongoriver** đọc `oplog` của MongoDB [32, 33], và **GoldenGate** cung cấp các tính năng tương tự cho Oracle [34, 35].

Giống như Message Broker, CDC thường hoạt động bất đồng bộ: cơ sở dữ liệu gốc không đợi thay đổi được áp dụng cho các consumer trước khi cam kết (*commit*) nó. Thiết kế này có lợi thế vận hành là việc thêm một consumer chậm không ảnh hưởng quá nhiều đến hệ thống gốc, nhưng nó có nhược điểm là mọi vấn đề về độ trễ nhân bản (*replication lag*) đều có thể xảy ra (xem mục "Các vấn đề với độ trễ nhân bản" ở trang 161).

#### Bản chụp nhanh ban đầu (Initial snapshot)

Nếu bạn có nhật ký của *tất cả* các thay đổi từng được thực hiện đối với một cơ sở dữ liệu, bạn có thể tái tạo toàn bộ trạng thái của cơ sở dữ liệu bằng cách phát lại nhật ký. Tuy nhiên, trong nhiều trường hợp, việc giữ tất cả các thay đổi mãi mãi sẽ đòi hỏi quá nhiều dung lượng đĩa, và việc phát lại sẽ mất quá nhiều thời gian, nên nhật ký cần được cắt bớt (*truncated*).

Ví dụ, việc xây dựng một chỉ mục toàn văn mới đòi hỏi một bản sao đầy đủ của toàn bộ cơ sở dữ liệu — chỉ áp dụng nhật ký các thay đổi gần đây là không đủ, vì nó sẽ bị thiếu các mục không được cập nhật gần đây. Do đó, nếu bạn không có toàn bộ lịch sử nhật ký, bạn cần bắt đầu bằng một bản chụp nhanh nhất quán (*consistent snapshot*), như đã thảo luận trước đó trong mục "Thiết lập các Follower mới" ở trang 155. Bản chụp nhanh của cơ sở dữ liệu phải tương ứng với một vị trí hoặc offset đã biết trong nhật ký thay đổi, để bạn biết cần bắt đầu áp dụng các thay đổi từ điểm nào sau khi bản chụp nhanh đã được xử lý xong. Một số công cụ CDC tích hợp sẵn tính năng chụp nhanh này, trong khi các công cụ khác để nó là một thao tác thủ công.

#### Nén nhật ký (Log compaction)

Nếu bạn chỉ có thể giữ một lượng lịch sử nhật ký giới hạn, bạn cần phải trải qua quy trình chụp nhanh mỗi khi muốn thêm một hệ thống dữ liệu phái sinh mới. Tuy nhiên, **nén nhật ký (log compaction)** cung cấp một giải pháp thay thế tốt. Chúng ta đã thảo luận về nén nhật ký trước đây trong mục "Chỉ mục Băm" ở trang 72, trong ngữ cảnh các công cụ lưu trữ cấu trúc nhật ký (xem Hình 3-2 để biết ví dụ).

Nguyên lý rất đơn giản: công cụ lưu trữ định kỳ tìm kiếm các bản ghi nhật ký có cùng khóa, loại bỏ mọi bản trùng lặp và chỉ giữ lại bản cập nhật gần nhất cho mỗi khóa. Quá trình nén và gộp này chạy ở chế độ nền (*background*). Trong một công cụ lưu trữ cấu trúc nhật ký, một bản cập nhật với giá trị null đặc biệt (gọi là *tombstone* - bia mộ) báo hiệu rằng một khóa đã bị xóa, và làm cho nó bị gỡ bỏ trong quá trình nén nhật ký. Nhưng miễn là một khóa không bị ghi đè hoặc xóa, nó sẽ ở lại trong nhật ký mãi mãi. Dung lượng đĩa cần thiết cho một nhật ký đã nén như vậy chỉ phụ thuộc vào nội dung hiện tại của cơ sở dữ liệu, chứ không phụ thuộc vào số lượng thao tác ghi từng xảy ra trong cơ sở dữ liệu. Nếu cùng một khóa bị ghi đè thường xuyên, các giá trị trước đó cuối cùng sẽ được thu gom rác (*garbage-collected*), và chỉ giá trị mới nhất được giữ lại.

Chính ý tưởng tương tự này hoạt động hiệu quả trong ngữ cảnh Message Broker dựa trên nhật ký và CDC. Nếu hệ thống CDC được thiết lập sao cho mọi thay đổi đều có một khóa chính, và mọi bản cập nhật cho một khóa đều thay thế giá trị trước đó của khóa đó, thì chỉ cần giữ lại thao tác ghi gần nhất cho một khóa cụ thể là đủ.

Bây giờ, bất cứ khi nào bạn muốn xây dựng lại một hệ thống dữ liệu phái sinh như chỉ mục tìm kiếm, bạn có thể khởi chạy một consumer mới từ offset `0` của topic đã được nén nhật ký, và quét tuần tự qua tất cả các thông điệp trong nhật ký. Nhật ký được đảm bảo chứa giá trị gần nhất cho mọi khóa trong cơ sở dữ liệu (và có thể cả một số giá trị cũ hơn) — nói cách khác, bạn có thể sử dụng nó để lấy một bản sao đầy đủ nội dung cơ sở dữ liệu mà không cần phải chụp lại một bản chụp nhanh mới từ cơ sở dữ liệu nguồn CDC.

Tính năng nén nhật ký này được hỗ trợ bởi **Apache Kafka**. Như chúng ta sẽ thấy ở phần sau của chương này, nó cho phép Message Broker được sử dụng để lưu trữ bền vững, chứ không chỉ cho mục đích nhắn tin nhất thời.

#### Hỗ trợ API cho các luồng thay đổi (API support for change streams)

Ngày càng có nhiều cơ sở dữ liệu bắt đầu hỗ trợ các luồng thay đổi như một giao diện hạng nhất (*first-class interface*), thay vì các nỗ lực CDC chắp vá và dịch ngược thông thường. Ví dụ, **RethinkDB** cho phép các truy vấn đăng ký nhận thông báo khi kết quả của một truy vấn thay đổi [36], **Firebase** [37] và **CouchDB** [38] cung cấp khả năng đồng bộ dữ liệu dựa trên một nguồn cấp thay đổi (*change feed*) vốn cũng được cung cấp cho các ứng dụng, và **Meteor** sử dụng `oplog` của MongoDB để đăng ký theo dõi các thay đổi dữ liệu và cập nhật giao diện người dùng [39].

**VoltDB** cho phép các giao dịch liên tục xuất dữ liệu từ cơ sở dữ liệu dưới dạng một luồng [40]. Cơ sở dữ liệu biểu diễn một luồng đầu ra trong mô hình dữ liệu quan hệ dưới dạng một bảng mà các giao dịch có thể chèn các bộ (*tuple*) vào, nhưng không thể truy vấn được. Luồng khi đó bao gồm nhật ký các bộ mà các giao dịch đã cam kết ghi vào bảng đặc biệt này, theo đúng thứ tự chúng được cam kết. Các consumer bên ngoài có thể tiêu thụ bất đồng bộ nhật ký này và sử dụng nó để cập nhật các hệ thống dữ liệu phái sinh.

**Kafka Connect** [41] là một nỗ lực nhằm tích hợp các công cụ CDC cho một loạt các hệ thống cơ sở dữ liệu với Kafka. Một khi luồng các sự kiện thay đổi đã nằm trong Kafka, nó có thể được dùng để cập nhật các hệ thống dữ liệu phái sinh như chỉ mục tìm kiếm, và cũng có thể đưa vào các hệ thống xử lý luồng như sẽ thảo luận ở phần sau của chương này.

### Tìm nguồn Sự kiện (Event Sourcing)

Có một số điểm tương đồng giữa các ý tưởng chúng ta vừa thảo luận ở đây với **tìm nguồn sự kiện (event sourcing)**, một kỹ thuật được phát triển trong cộng đồng *thiết kế hướng miền (domain-driven design - DDD)* [42, 43, 44]. Chúng ta sẽ thảo luận ngắn gọn về event sourcing, vì nó kết hợp một số ý tưởng hữu ích và liên quan mật thiết đến các hệ thống luồng.

Tương tự như CDC, event sourcing liên quan đến việc lưu trữ mọi thay đổi đối với trạng thái ứng dụng dưới dạng một nhật ký các sự kiện thay đổi. Sự khác biệt lớn nhất là event sourcing áp dụng ý tưởng này ở một cấp độ trừu tượng khác:

- Trong CDC, ứng dụng sử dụng cơ sở dữ liệu theo cách có thể thay đổi (*mutable*), cập nhật và xóa các bản ghi tùy ý. Nhật ký các thay đổi được trích xuất từ cơ sở dữ liệu ở cấp độ thấp (ví dụ: bằng cách phân tích cú pháp nhật ký nhân bản), điều này đảm bảo thứ tự các thao tác ghi được trích xuất từ cơ sở dữ liệu khớp với thứ tự thực tế mà chúng được ghi, tránh được Race Condition trong Hình 11-4. Ứng dụng đang ghi vào cơ sở dữ liệu không cần phải biết rằng CDC đang diễn ra.
- Trong event sourcing, logic ứng dụng được xây dựng tường minh trên cơ sở các sự kiện bất biến được ghi vào một nhật ký sự kiện. Trong trường hợp này, kho sự kiện (*event store*) là chỉ nối thêm, và các thao tác cập nhật hoặc xóa không được khuyến khích hoặc bị cấm. Các sự kiện được thiết kế để phản ánh những điều đã xảy ra ở cấp độ ứng dụng, thay vì các thay đổi trạng thái ở cấp độ thấp.

Event sourcing là một kỹ thuật mạnh mẽ để mô hình hóa dữ liệu: đứng từ góc độ ứng dụng, việc ghi lại hành động của người dùng dưới dạng các sự kiện bất biến có ý nghĩa hơn nhiều so với việc ghi lại tác động của các hành động đó lên một cơ sở dữ liệu có thể thay đổi. Event sourcing giúp việc tiến hóa ứng dụng theo thời gian dễ dàng hơn, hỗ trợ gỡ lỗi bằng cách giúp hiểu rõ sau sự việc tại sao một điều gì đó lại xảy ra, và bảo vệ trước các lỗi ứng dụng (xem mục "Ưu điểm của các sự kiện bất biến" ở trang 460).

Ví dụ, việc lưu trữ sự kiện *"sinh viên đã hủy đăng ký khóa học"* thể hiện rõ ràng ý định của một hành động đơn lẻ theo cách trung lập, trong khi các tác dụng phụ như *"một mục đã bị xóa khỏi bảng đăng ký, và một lý do hủy đã được thêm vào bảng phản hồi sinh viên"* lại gắn chặt với rất nhiều giả định về cách dữ liệu sẽ được sử dụng về sau. Nếu một tính năng ứng dụng mới được giới thiệu — ví dụ: *"chỗ trống được đề nghị cho người tiếp theo trong danh sách chờ"* — cách tiếp cận event sourcing cho phép tác dụng phụ mới đó dễ dàng được móc nối vào sự kiện hiện có.

Event sourcing tương tự như *mô hình dữ liệu biên niên (chronicle data model)* [45], và cũng có những điểm tương đồng giữa nhật ký sự kiện với bảng sự kiện (*fact table*) mà bạn thấy trong lược đồ hình sao (*star schema*) (xem mục "Lược đồ Hình sao và Bông tuyết: Lược đồ cho Phân tích" ở trang 93). Các cơ sở dữ liệu chuyên dụng như **Event Store** [46] đã được phát triển để hỗ trợ các ứng dụng sử dụng event sourcing, nhưng nhìn chung cách tiếp cận này độc lập với bất kỳ công cụ cụ thể nào. Một cơ sở dữ liệu thông thường hoặc một Message Broker dựa trên nhật ký cũng có thể được sử dụng để xây dựng các ứng dụng theo phong cách này.

#### Suy diễn trạng thái hiện tại từ nhật ký sự kiện

Một nhật ký sự kiện tự nó không hữu ích lắm, bởi vì người dùng thường kỳ vọng được nhìn thấy *trạng thái hiện tại* của một hệ thống, chứ không phải lịch sử các sửa đổi. Ví dụ, trên một trang web mua sắm, người dùng kỳ vọng có thể thấy nội dung hiện tại trong giỏ hàng của họ, chứ không phải một danh sách chỉ nối thêm chứa tất cả các thay đổi họ từng thực hiện với giỏ hàng.

Do đó, các ứng dụng sử dụng event sourcing cần lấy nhật ký các sự kiện (đại diện cho dữ liệu được ghi vào hệ thống) và biến đổi nó thành trạng thái ứng dụng phù hợp để hiển thị cho người dùng (cách thức dữ liệu được đọc từ hệ thống [47]). Phép biến đổi này có thể sử dụng logic tùy ý, nhưng nó phải mang tính tất định để bạn có thể chạy lại nó và suy diễn ra cùng một trạng thái ứng dụng từ nhật ký sự kiện.

Giống như với CDC, việc phát lại nhật ký sự kiện cho phép bạn tái tạo trạng thái hiện tại của hệ thống. Tuy nhiên, việc nén nhật ký cần được xử lý khác đi:

- Một sự kiện CDC cho việc cập nhật một bản ghi thường chứa toàn bộ phiên bản mới của bản ghi đó, vì vậy giá trị hiện tại cho một khóa chính được xác định hoàn toàn bởi sự kiện gần nhất cho khóa chính đó, và quá trình nén nhật ký có thể loại bỏ các sự kiện trước đó cho cùng một khóa.
- Ngược lại, với event sourcing, các sự kiện được mô hình hóa ở cấp độ cao hơn: một sự kiện thường diễn đạt ý định của một hành động người dùng, chứ không phải cơ chế cập nhật trạng thái xảy ra do hành động đó. Trong trường hợp này, các sự kiện sau thường không ghi đè lên các sự kiện trước, và do đó bạn cần toàn bộ lịch sử sự kiện để tái tạo trạng thái cuối cùng. Việc nén nhật ký là không khả thi theo cách tương tự.

Các ứng dụng sử dụng event sourcing thường có một cơ chế nào đó để lưu trữ các bản chụp nhanh (*snapshots*) của trạng thái hiện tại được suy diễn từ nhật ký sự kiện, để không cần phải lặp đi lặp lại việc xử lý toàn bộ nhật ký. Tuy nhiên, đây chỉ là một tối ưu hóa hiệu năng nhằm tăng tốc độ đọc và khôi phục sau sự cố; mục đích cốt lõi vẫn là hệ thống có thể lưu trữ tất cả các sự kiện thô mãi mãi và xử lý lại toàn bộ nhật ký sự kiện bất cứ khi nào cần. Chúng ta sẽ thảo luận về giả định này trong mục "Giới hạn của tính bất biến" ở trang 463.

#### Lệnh và sự kiện (Commands and events)

Triết lý của event sourcing phân biệt cẩn thận giữa *sự kiện (events)* và *lệnh (commands)* [48]. Khi một yêu cầu từ người dùng mới đến, ban đầu nó là một **lệnh**: tại thời điểm này nó vẫn có thể thất bại, ví dụ vì một điều kiện toàn vẹn nào đó bị vi phạm. Ứng dụng trước tiên phải xác thực rằng nó có thể thực thi lệnh đó. Nếu việc xác thực thành công và lệnh được chấp nhận, nó trở thành một **sự kiện**, vốn mang tính bền vững và bất biến.

Ví dụ, nếu một người dùng cố gắng đăng ký một tên người dùng cụ thể, hoặc đặt trước một chỗ ngồi trên máy bay hoặc trong rạp hát, thì ứng dụng cần kiểm tra xem tên người dùng hoặc chỗ ngồi đó đã bị người khác lấy chưa. (Chúng ta đã thảo luận ví dụ này trước đây trong mục "Đồng thuận Chịu lỗi" ở trang 364.) Khi kiểm tra đó thành công, ứng dụng có thể tạo ra một sự kiện để chỉ ra rằng một tên người dùng cụ thể đã được đăng ký bởi một ID người dùng cụ thể, hoặc một chỗ ngồi cụ thể đã được đặt trước cho một khách hàng cụ thể.

Tại thời điểm sự kiện được tạo ra, nó trở thành một *sự thật* (*fact*). Ngay cả khi khách hàng sau đó quyết định thay đổi hoặc hủy đặt chỗ, sự thật vẫn đúng rằng trước đây họ từng giữ một đặt chỗ cho chỗ ngồi cụ thể đó, và việc thay đổi hay hủy bỏ là một sự kiện riêng biệt được thêm vào sau.

Một consumer của luồng sự kiện không được phép từ chối một sự kiện: vào thời điểm consumer nhìn thấy sự kiện, nó đã là một phần bất biến của nhật ký, và có thể đã được nhìn thấy bởi các consumer khác. Do đó, mọi xác thực đối với một lệnh cần phải diễn ra đồng bộ, trước khi nó trở thành một sự kiện — ví dụ, bằng cách sử dụng một giao dịch tuần tự hóa (*serializable transaction*) để xác thực lệnh và xuất bản sự kiện một cách nguyên tử. Hoặc, yêu cầu đặt chỗ của người dùng có thể được tách thành hai sự kiện: đầu tiên là một đặt chỗ tạm thời, và sau đó là một sự kiện xác nhận riêng biệt sau khi đặt chỗ đã được xác thực (như đã thảo luận trong mục "Triển khai lưu trữ tuyến tính hóa bằng cách sử dụng phát quảng bá thứ tự toàn phần" ở trang 350). Việc tách này cho phép quá trình xác thực diễn ra trong một tiến trình bất đồng bộ.

### Trạng thái, Luồng và Tính Bất biến (State, Streams, and Immutability)

Trong Chương 10, chúng ta đã thấy rằng xử lý theo lô hưởng lợi từ tính bất biến của các tệp đầu vào, nhờ vậy bạn có thể chạy các tác vụ xử lý thử nghiệm trên các tệp đầu vào hiện có mà không sợ làm hỏng chúng. Nguyên lý bất biến này cũng chính là thứ làm cho event sourcing và change data capture trở nên mạnh mẽ đến vậy.

Chúng ta thường nghĩ về cơ sở dữ liệu như nơi lưu trữ *trạng thái hiện tại* của ứng dụng — cách biểu diễn này được tối ưu hóa cho việc đọc, và thường là cách thuận tiện nhất để phục vụ các truy vấn. Bản chất của trạng thái là nó thay đổi, vì vậy cơ sở dữ liệu hỗ trợ cập nhật và xóa dữ liệu cũng như chèn thêm. Điều này khớp với tính bất biến như thế nào?

Bất cứ khi nào bạn có trạng thái thay đổi, trạng thái đó là kết quả của các sự kiện đã làm biến đổi nó theo thời gian. Ví dụ, danh sách các chỗ ngồi hiện còn trống là kết quả của các đặt chỗ bạn đã xử lý, số dư tài khoản hiện tại là kết quả của các khoản ghi có và ghi nợ trên tài khoản, và biểu đồ thời gian phản hồi cho máy chủ web của bạn là một phép tổng hợp từ thời gian phản hồi riêng lẻ của tất cả các yêu cầu web đã xảy ra. Bất kể trạng thái thay đổi ra sao, luôn luôn có một chuỗi các sự kiện đã gây ra những thay đổi đó. Ngay cả khi mọi thứ được làm rồi lại hoàn tác, sự thật vẫn còn nguyên đó rằng những sự kiện ấy đã xảy ra.

Ý tưởng then chốt là trạng thái có thể thay đổi (*mutable state*) và một nhật ký chỉ nối thêm gồm các sự kiện bất biến (*append-only log of immutable events*) không hề mâu thuẫn với nhau: chúng là hai mặt của cùng một đồng xu. Nhật ký của tất cả các thay đổi, tức *changelog*, đại diện cho sự tiến hóa của trạng thái theo thời gian. Nếu bạn có thiên hướng toán học, bạn có thể nói rằng trạng thái ứng dụng là thứ bạn nhận được khi lấy tích phân một luồng sự kiện theo thời gian, và một luồng thay đổi là thứ bạn nhận được khi lấy đạo hàm trạng thái theo thời gian, như minh họa trong Hình 11-6 [49, 50, 51]. Phép tương tự này có những giới hạn (ví dụ, đạo hàm bậc hai của trạng thái dường như không có ý nghĩa), nhưng đó là một điểm khởi đầu hữu ích để tư duy về dữ liệu.

![Hình 11-6](images/fig_11_6.png)

> *[Hình 11-6]* Mối quan hệ giữa trạng thái ứng dụng hiện tại và một luồng sự kiện:
> $\text{stream}(t) = \frac{d\,\text{state}(t)}{dt}$ và $\text{state}(\text{now}) = \int_{0}^{\text{now}} \text{stream}(t)\,dt$

Nếu bạn lưu trữ changelog một cách bền vững, điều đó đơn giản có tác dụng làm cho trạng thái có thể tái tạo được. Nếu bạn coi nhật ký các sự kiện là hệ thống gốc (*system of record*) của mình, và bất kỳ trạng thái có thể thay đổi nào chỉ là thứ được suy diễn từ nó, việc suy luận về luồng dữ liệu đi qua một hệ thống sẽ trở nên dễ dàng hơn nhiều. Như Pat Helland đã diễn đạt [52]:

> *Nhật ký giao dịch ghi lại tất cả các thay đổi được thực hiện đối với cơ sở dữ liệu. Các thao tác nối thêm tốc độ cao là cách duy nhất để thay đổi nhật ký. Từ góc nhìn này, nội dung của cơ sở dữ liệu lưu giữ một bản nhớ đệm (caching) của các giá trị bản ghi mới nhất trong nhật ký. Chân lý là nhật ký. Cơ sở dữ liệu là một bộ nhớ đệm cho một tập con của nhật ký. Tập con được nhớ đệm đó tình cờ là giá trị mới nhất của mỗi bản ghi và giá trị chỉ mục từ nhật ký.*

Nén nhật ký, như đã thảo luận trong mục "Nén nhật ký" ở trang 456, là một cách bắc cầu cho sự khác biệt giữa nhật ký và trạng thái cơ sở dữ liệu: nó chỉ giữ lại phiên bản mới nhất của mỗi bản ghi, và loại bỏ các phiên bản đã bị ghi đè.

#### Ưu điểm của các sự kiện bất biến

Tính bất biến trong cơ sở dữ liệu là một ý tưởng lâu đời. Ví dụ, các kế toán viên đã sử dụng tính bất biến suốt nhiều thế kỷ trong sổ sách kế toán tài chính. Khi một giao dịch xảy ra, nó được ghi vào một *sổ cái chỉ nối thêm (append-only ledger)*, về bản chất là một nhật ký các sự kiện mô tả tiền bạc, hàng hóa hoặc dịch vụ đã được trao đổi. Các tài khoản, chẳng hạn như lãi và lỗ hay bảng cân đối kế toán, được suy diễn từ các giao dịch trong sổ cái bằng cách cộng dồn chúng lại [53].

Nếu có sai sót xảy ra, kế toán viên không tẩy xóa hay sửa đổi giao dịch sai trong sổ cái — thay vào đó, họ thêm một giao dịch khác bù trừ cho sai sót đó, ví dụ hoàn trả lại một khoản phí bị tính sai. Giao dịch sai vẫn nằm lại trong sổ cái mãi mãi, vì nó có thể quan trọng cho các lý do kiểm toán. Nếu các số liệu sai, được suy diễn từ sổ cái sai, đã được công bố rồi, thì các số liệu cho kỳ kế toán tiếp theo sẽ bao gồm một khoản điều chỉnh. Quy trình này là hoàn toàn bình thường trong kế toán [54].

Mặc dù khả năng kiểm toán như vậy đặc biệt quan trọng trong các hệ thống tài chính, nó cũng có lợi cho nhiều hệ thống khác không chịu sự quản lý nghiêm ngặt như vậy. Như đã thảo luận trong mục "Triết lý về đầu ra của tiến trình theo lô" ở trang 413, nếu bạn vô tình triển khai đoạn mã bị lỗi ghi dữ liệu xấu vào cơ sở dữ liệu, việc khôi phục sẽ khó khăn hơn nhiều nếu đoạn mã đó có thể ghi đè phá hủy dữ liệu. Với một nhật ký chỉ nối thêm gồm các sự kiện bất biến, việc chẩn đoán chuyện gì đã xảy ra và khôi phục từ sự cố trở nên dễ dàng hơn nhiều.

Các sự kiện bất biến cũng nắm bắt được nhiều thông tin hơn so với chỉ trạng thái hiện tại. Ví dụ, trên một trang web mua sắm, một khách hàng có thể thêm một mặt hàng vào giỏ hàng rồi lại xóa nó đi. Mặc dù sự kiện thứ hai triệt tiêu sự kiện thứ nhất đứng từ góc độ hoàn tất đơn hàng, nhưng đối với mục đích phân tích dữ liệu, việc biết rằng khách hàng từng cân nhắc một mặt hàng cụ thể nhưng sau đó lại quyết định không mua có thể rất hữu ích. Có thể họ sẽ chọn mua nó trong tương lai, hoặc có thể họ đã tìm thấy một sản phẩm thay thế. Thông tin này được ghi lại trong nhật ký sự kiện, nhưng sẽ bị mất trong một cơ sở dữ liệu vốn xóa luôn các mục khi chúng bị gỡ khỏi giỏ hàng [42].

#### Suy diễn nhiều góc nhìn từ cùng một nhật ký sự kiện

Hơn thế nữa, bằng cách tách biệt trạng thái có thể thay đổi khỏi nhật ký sự kiện bất biến, bạn có thể suy diễn ra nhiều biểu diễn hướng tới việc đọc (*read-oriented representations*) khác nhau từ cùng một nhật ký sự kiện. Cách này hoạt động giống hệt như việc có nhiều consumer cho một luồng (Hình 11-5): ví dụ, cơ sở dữ liệu phân tích **Druid** nạp dữ liệu trực tiếp từ Kafka bằng cách tiếp cận này [55], **Pistachio** là một kho khóa-giá trị phân tán sử dụng Kafka làm nhật ký cam kết (*commit log*) [56], và các bộ xuất (*sinks*) của **Kafka Connect** có thể xuất dữ liệu từ Kafka sang nhiều cơ sở dữ liệu và chỉ mục khác nhau [41]. Sẽ rất hợp lý nếu nhiều hệ thống lưu trữ và đánh chỉ mục khác, chẳng hạn như các máy chủ tìm kiếm, cũng lấy đầu vào từ một nhật ký phân tán theo cách tương tự (xem mục "Giữ các Hệ thống Đồng bộ" ở trang 452).

Việc có một bước chuyển dịch tường minh từ nhật ký sự kiện sang cơ sở dữ liệu giúp ứng dụng của bạn dễ dàng tiến hóa hơn theo thời gian: nếu bạn muốn giới thiệu một tính năng mới trình bày dữ liệu hiện có theo một cách mới nào đó, bạn có thể sử dụng nhật ký sự kiện để xây dựng một góc nhìn tối ưu hóa cho việc đọc (*read-optimized view*) tách biệt cho tính năng mới, và chạy nó song song với các hệ thống hiện có mà không cần phải sửa đổi chúng. Việc chạy song song hệ thống cũ và mới thường dễ hơn nhiều so với việc thực hiện một đợt di trú lược đồ (*schema migration*) phức tạp trong một hệ thống đang chạy. Một khi hệ thống cũ không còn cần thiết nữa, bạn chỉ việc tắt nó đi và thu hồi tài nguyên của nó [47, 57].

Việc lưu trữ dữ liệu thường khá đơn giản nếu bạn không phải lo lắng về cách nó sẽ được truy vấn và truy cập; phần lớn sự phức tạp của thiết kế lược đồ, đánh chỉ mục và công cụ lưu trữ bắt nguồn từ việc muốn hỗ trợ một số mẫu truy vấn và truy cập nhất định (xem Chương 3). Vì lý do đó, bạn có được sự linh hoạt rất lớn bằng cách tách biệt hình thức dữ liệu được ghi khỏi hình thức dữ liệu được đọc, và cho phép nhiều góc nhìn đọc khác nhau. Ý tưởng này đôi khi được gọi là **phân tách trách nhiệm lệnh và truy vấn (command query responsibility segregation - CQRS)** [42, 58, 59].

Cách tiếp cận truyền thống đối với thiết kế cơ sở dữ liệu và lược đồ dựa trên ngụy biện rằng dữ liệu phải được ghi ở cùng một hình thức như khi nó được truy vấn. Các cuộc tranh luận về chuẩn hóa (*normalization*) và phi chuẩn hóa (*denormalization*) (xem mục "Quan hệ Nhiều-Một và Nhiều-Nhiều" ở trang 33) phần lớn trở nên không còn liên quan nếu bạn có thể chuyển dịch dữ liệu từ một nhật ký sự kiện tối ưu hóa cho việc ghi sang trạng thái ứng dụng tối ưu hóa cho việc đọc: hoàn toàn hợp lý khi phi chuẩn hóa dữ liệu trong các góc nhìn tối ưu hóa cho việc đọc, vì quy trình chuyển dịch mang lại cho bạn một cơ chế để giữ nó nhất quán với nhật ký sự kiện.

Trong mục "Mô tả Tải" ở trang 11, chúng ta đã thảo luận về dòng thời gian trang chủ (*home timelines*) của Twitter, một bộ nhớ đệm chứa các tweet được viết gần đây bởi những người mà một người dùng cụ thể đang theo dõi (giống như một hộp thư). Đây là một ví dụ khác về trạng thái tối ưu hóa cho việc đọc: dòng thời gian trang chủ được phi chuẩn hóa ở mức độ cao, vì các tweet của bạn bị nhân bản vào tất cả dòng thời gian của những người theo dõi bạn. Tuy nhiên, dịch vụ phân tán (*fan-out service*) giữ cho trạng thái bị nhân bản này đồng bộ với các tweet mới và các mối quan hệ theo dõi mới, giúp việc nhân bản vẫn nằm trong tầm kiểm soát.

#### Kiểm soát xử lý đồng thời (Concurrency control)

Nhược điểm lớn nhất của event sourcing và CDC là các consumer của nhật ký sự kiện thường hoạt động bất đồng bộ, nên có khả năng một người dùng thực hiện ghi vào nhật ký, sau đó đọc từ một góc nhìn được suy diễn từ nhật ký và thấy rằng thao tác ghi của họ chưa được phản ánh trong góc nhìn đọc. Chúng ta đã thảo luận vấn đề này và các giải pháp tiềm năng trước đây trong mục "Đọc dữ liệu do chính mình ghi" ở trang 162.

Một giải pháp sẽ là thực hiện cập nhật góc nhìn đọc đồng bộ với việc nối thêm sự kiện vào nhật ký. Điều này đòi hỏi một giao dịch để gộp các thao tác ghi thành một đơn vị nguyên tử, vì vậy hoặc bạn cần giữ nhật ký sự kiện và góc nhìn đọc trong cùng một hệ thống lưu trữ, hoặc bạn cần một giao dịch phân tán giữa các hệ thống khác nhau. Hoặc là bạn có thể sử dụng cách tiếp cận đã thảo luận trong mục "Triển khai lưu trữ tuyến tính hóa bằng cách sử dụng phát quảng bá thứ tự toàn phần" ở trang 350.

Mặt khác, việc suy diễn trạng thái hiện tại từ nhật ký sự kiện cũng đơn giản hóa một số khía cạnh của kiểm soát xử lý đồng thời. Phần lớn nhu cầu về các giao dịch đa đối tượng (*multi-object transactions*) (xem mục "Thao tác Đơn đối tượng và Đa đối tượng" ở trang 228) bắt nguồn từ việc một hành động đơn lẻ của người dùng đòi hỏi dữ liệu phải được thay đổi ở nhiều nơi khác nhau. Với event sourcing, bạn có thể thiết kế một sự kiện sao cho nó là một mô tả độc lập về một hành động của người dùng. Hành động của người dùng khi đó chỉ đòi hỏi một thao tác ghi duy nhất ở một nơi — cụ thể là nối thêm các sự kiện vào nhật ký — vốn rất dễ để làm cho nó mang tính nguyên tử.

Nếu nhật ký sự kiện và trạng thái ứng dụng được phân vùng theo cùng một cách (ví dụ: xử lý một sự kiện cho một khách hàng ở phân vùng 3 chỉ đòi hỏi cập nhật phân vùng 3 của trạng thái ứng dụng), thì một consumer đọc nhật ký đơn luồng đơn giản không cần đến bất kỳ cơ chế kiểm soát xử lý đồng thời nào cho các thao tác ghi — theo cấu trúc thiết kế, nó chỉ xử lý từng sự kiện một tại một thời điểm (xem thêm mục "Thực thi Tuần tự Thực sự" ở trang 252). Nhật ký loại bỏ tính bất định của xử lý đồng thời bằng cách định nghĩa một thứ tự tuần tự của các sự kiện trong một phân vùng [24]. Nếu một sự kiện chạm tới nhiều phân vùng trạng thái, cần thêm một chút công sức, điều mà chúng ta sẽ thảo luận trong Chương 12.

#### Giới hạn của tính bất biến (Limitations of immutability)

Nhiều hệ thống không sử dụng mô hình event-sourced nhưng vẫn dựa vào tính bất biến: nhiều cơ sở dữ liệu bên trong sử dụng cấu trúc dữ liệu bất biến hoặc dữ liệu đa phiên bản (*multi-version data*) để hỗ trợ các bản chụp nhanh tại một thời điểm (xem mục "Chỉ mục và cô lập bản chụp nhanh" ở trang 241). Các hệ thống quản lý phiên bản như Git, Mercurial và Fossil cũng dựa vào dữ liệu bất biến để bảo toàn lịch sử phiên bản của các tệp.

Việc giữ một lịch sử bất biến về mọi thay đổi mãi mãi khả thi đến mức độ nào? Câu trả lời phụ thuộc vào mức độ biến động (*churn*) trong tập dữ liệu. Một số tải công việc chủ yếu chỉ thêm dữ liệu và hiếm khi cập nhật hoặc xóa; chúng rất dễ để làm cho bất biến. Các tải công việc khác có tỷ lệ cập nhật và xóa cao trên một tập dữ liệu tương đối nhỏ; trong những trường hợp này, lịch sử bất biến có thể phình to đến mức không thể chấp nhận được, sự phân mảnh (*fragmentation*) có thể trở thành vấn đề, và hiệu năng của quá trình nén và thu gom rác trở nên sống còn đối với sự ổn định vận hành [60, 61].

Bên cạnh các lý do hiệu năng, cũng có thể có những hoàn cảnh mà bạn cần dữ liệu phải bị xóa vì lý do hành chính, bất chấp mọi tính bất biến. Ví dụ, các quy định về quyền riêng tư có thể yêu cầu xóa thông tin cá nhân của người dùng sau khi họ đóng tài khoản, luật bảo vệ dữ liệu có thể yêu cầu gỡ bỏ thông tin sai lệch, hoặc một vụ rò rỉ vô tình thông tin nhạy cảm cần phải được khoanh vùng xử lý. Trong những hoàn cảnh này, chỉ nối thêm một sự kiện khác vào nhật ký để chỉ ra rằng dữ liệu trước đó nên được coi là đã xóa là chưa đủ — bạn thực sự muốn viết lại lịch sử và giả vờ như dữ liệu đó chưa từng được ghi ngay từ đầu. Ví dụ, Datomic gọi tính năng này là *excision* (cắt bỏ) [62], và hệ thống quản lý phiên bản Fossil có khái niệm tương tự gọi là *shunning* (tẩy chay) [63].

Việc xóa dữ liệu thực sự khó một cách đáng ngạc nhiên [64], vì các bản sao có thể tồn tại ở nhiều nơi: ví dụ, các công cụ lưu trữ, hệ thống tệp và ổ SSD thường ghi vào một vị trí mới thay vì ghi đè tại chỗ [52], và các bản sao lưu (*backups*) thường được cố tình làm cho bất biến để ngăn chặn việc xóa hoặc làm hỏng do tai nạn. Việc xóa dữ liệu giống như "làm cho việc truy xuất dữ liệu trở nên khó khăn hơn" hơn là thực sự "làm cho việc truy xuất dữ liệu trở nên bất khả thi". Tuy nhiên, đôi khi bạn vẫn phải cố gắng làm điều đó, như chúng ta sẽ thấy trong mục "Pháp luật và tự điều chỉnh" ở trang 542.

## Xử lý Luồng (Processing Streams)

Từ đầu chương đến giờ, chúng ta đã nói về nơi các luồng bắt nguồn (sự kiện hoạt động người dùng, cảm biến, và các thao tác ghi vào cơ sở dữ liệu), và chúng ta đã nói về cách các luồng được vận chuyển (qua nhắn tin trực tiếp, qua Message Broker, và trong các nhật ký sự kiện). Phần còn lại là thảo luận xem bạn có thể làm gì với luồng một khi đã có nó — cụ thể là, bạn có thể *xử lý* nó. Nhìn chung, có ba lựa chọn:

1. Bạn có thể lấy dữ liệu trong các sự kiện và ghi nó vào cơ sở dữ liệu, cache, chỉ mục tìm kiếm, hoặc hệ thống lưu trữ tương tự, từ đó các client khác có thể truy vấn nó. Như minh họa trong Hình 11-5, đây là một cách tốt để giữ một cơ sở dữ liệu đồng bộ với các thay đổi diễn ra ở những phần khác của hệ thống — đặc biệt nếu stream consumer là client duy nhất ghi vào cơ sở dữ liệu đó. Việc ghi vào một hệ thống lưu trữ chính là hình thức tương đương trong xử lý luồng của những gì chúng ta đã thảo luận trong mục "Đầu ra của các quy trình xử lý theo lô" ở trang 411.
2. Bạn có thể đẩy các sự kiện tới người dùng theo một cách nào đó, ví dụ bằng cách gửi cảnh báo qua email hoặc thông báo đẩy (*push notifications*), hoặc bằng cách truyền phát các sự kiện tới một bảng điều khiển thời gian thực (*real-time dashboard*) nơi chúng được trực quan hóa. Trong trường hợp này, con người là consumer cuối cùng của luồng.
3. Bạn có thể xử lý một hoặc nhiều luồng đầu vào để tạo ra một hoặc nhiều luồng đầu ra. Các luồng có thể đi qua một đường ống (*pipeline*) gồm nhiều giai đoạn xử lý như vậy trước khi cuối cùng đi tới một đầu ra (lựa chọn 1 hoặc 2).

Trong phần còn lại của chương này, chúng ta sẽ thảo luận về lựa chọn 3: xử lý các luồng để tạo ra các luồng khác, mang tính phái sinh. Một đoạn mã xử lý luồng như vậy được gọi là một **toán tử (operator)** hoặc một **tác vụ (job)**. Nó có quan hệ mật thiết với các tiến trình Unix và các tác vụ MapReduce mà chúng ta đã thảo luận trong Chương 10, và mô hình luồng dữ liệu cũng tương tự: một bộ xử lý luồng tiêu thụ các luồng đầu vào theo kiểu chỉ đọc và ghi đầu ra của nó vào một vị trí khác theo kiểu chỉ nối thêm.

Các mẫu cho việc phân vùng và song song hóa trong các bộ xử lý luồng cũng rất giống với trong MapReduce và các công cụ luồng dữ liệu chúng ta đã thấy ở Chương 10, nên chúng ta sẽ không lặp lại các chủ đề đó ở đây. Các thao tác ánh xạ cơ bản như biến đổi (*transforming*) và lọc (*filtering*) bản ghi cũng hoạt động giống hệt nhau.

Điểm khác biệt cốt yếu duy nhất so với các tác vụ theo lô là một luồng không bao giờ kết thúc. Sự khác biệt này kéo theo nhiều hệ quả: như đã thảo luận ở đầu chương này, việc sắp xếp không có ý nghĩa với một tập dữ liệu vô hạn, và do đó các phép kết nối sắp xếp-trộn (*sort-merge joins*) (xem mục "Kết nối và Gom nhóm phía Reduce" ở trang 403) không thể được sử dụng. Các cơ chế chịu lỗi (*fault tolerance*) cũng phải thay đổi: với một tác vụ theo lô mới chạy được vài phút, một tác vụ con bị lỗi có thể đơn giản được khởi động lại từ đầu, nhưng với một tác vụ luồng đã chạy suốt nhiều năm, việc khởi động lại từ đầu sau khi sập có thể không phải là một lựa chọn khả thi.

### Các ứng dụng của Xử lý Luồng (Uses of Stream Processing)

Xử lý luồng từ lâu đã được sử dụng cho mục đích giám sát (*monitoring*), nơi một tổ chức muốn được cảnh báo nếu có những điều nhất định xảy ra. Ví dụ:

- Hệ thống phát hiện gian lận cần xác định xem thói quen sử dụng thẻ tín dụng có thay đổi bất thường hay không, và khóa thẻ nếu có khả năng nó đã bị đánh cắp.
- Hệ thống giao dịch tài chính cần kiểm tra biến động giá trên thị trường tài chính và thực hiện giao dịch theo các quy tắc đã định.
- Hệ thống sản xuất cần giám sát trạng thái của máy móc trong nhà máy, và nhanh chóng xác định vấn đề nếu có sự cố hỏng hóc.
- Hệ thống quân sự và tình báo cần theo dõi hoạt động của một đối thủ tiềm tàng, và phát báo động nếu có dấu hiệu tấn công.

Những loại ứng dụng này đòi hỏi khả năng khớp mẫu (*pattern matching*) và tìm tương quan khá tinh vi. Tuy nhiên, các ứng dụng khác của xử lý luồng cũng đã xuất hiện theo thời gian. Trong phần này, chúng ta sẽ so sánh và đối chiếu ngắn gọn một số ứng dụng đó.

#### Xử lý sự kiện phức hợp (Complex event processing - CEP)

**Xử lý sự kiện phức hợp (CEP)** là một cách tiếp cận được phát triển vào những năm 1990 để phân tích các luồng sự kiện, đặc biệt hướng tới loại ứng dụng đòi hỏi tìm kiếm các mẫu sự kiện (*event patterns*) nhất định [65, 66]. Tương tự như cách một biểu thức chính quy (*regular expression*) cho phép bạn tìm kiếm các mẫu ký tự nhất định trong một chuỗi, CEP cho phép bạn chỉ định các quy tắc để tìm kiếm các mẫu sự kiện nhất định trong một luồng.

Các hệ thống CEP thường sử dụng một ngôn ngữ truy vấn khai báo cấp cao như SQL, hoặc giao diện người dùng đồ họa, để mô tả các mẫu sự kiện cần được phát hiện. Các truy vấn này được gửi tới một công cụ xử lý tiêu thụ các luồng đầu vào và bên trong nó duy trì một máy trạng thái thực hiện việc khớp mẫu được yêu cầu. Khi tìm thấy một kết quả khớp, công cụ sẽ phát ra một *sự kiện phức hợp (complex event)* (do đó có tên gọi này) với thông tin chi tiết về mẫu sự kiện đã được phát hiện [67].

Trong các hệ thống này, mối quan hệ giữa truy vấn và dữ liệu bị đảo ngược so với cơ sở dữ liệu thông thường. Thông thường, một cơ sở dữ liệu lưu trữ dữ liệu bền vững và coi truy vấn là nhất thời: khi một truy vấn đến, cơ sở dữ liệu tìm kiếm dữ liệu khớp với truy vấn, rồi quên đi truy vấn đó khi đã xong. Các công cụ CEP đảo ngược vai trò này: các truy vấn được lưu trữ dài hạn, còn các sự kiện từ luồng đầu vào liên tục chảy qua chúng để tìm kiếm một truy vấn khớp với mẫu sự kiện [68].

Các bản triển khai của CEP bao gồm Esper [69], IBM InfoSphere Streams [70], Apama, TIBCO StreamBase và SQLstream. Các bộ xử lý luồng phân tán như Samza cũng đang bổ sung hỗ trợ SQL cho các truy vấn khai báo trên luồng [71].

#### Phân tích luồng (Stream analytics)

Một lĩnh vực khác mà xử lý luồng được sử dụng là **phân tích trên luồng (analytics on streams)**. Ranh giới giữa CEP và phân tích luồng khá mờ nhạt, nhưng theo quy tắc chung, phân tích có xu hướng ít quan tâm đến việc tìm kiếm các chuỗi sự kiện cụ thể mà hướng nhiều hơn tới các phép tổng hợp (*aggregations*) và chỉ số thống kê trên một số lượng lớn sự kiện — ví dụ:

- Đo tần suất của một loại sự kiện nào đó (nó xảy ra thường xuyên như thế nào trong mỗi khoảng thời gian)
- Tính trung bình trượt (*rolling average*) của một giá trị trong một khoảng thời gian
- So sánh các số liệu thống kê hiện tại với các khoảng thời gian trước đó (ví dụ: để phát hiện xu hướng hoặc cảnh báo về các chỉ số cao hoặc thấp bất thường so với cùng thời điểm tuần trước)

Những số liệu thống kê như vậy thường được tính toán trên các khoảng thời gian cố định — ví dụ, bạn có thể muốn biết số lượng truy vấn trung bình mỗi giây tới một dịch vụ trong 5 phút vừa qua, và thời gian phản hồi ở phân vị thứ 99 (*99th percentile*) trong khoảng thời gian đó. Việc lấy trung bình trong vài phút giúp làm mượt các dao động không liên quan từ giây này sang giây khác, trong khi vẫn mang lại cho bạn bức tranh kịp thời về bất kỳ thay đổi nào trong mẫu lưu lượng truy cập. Khoảng thời gian mà bạn tổng hợp dữ liệu được gọi là một **cửa sổ (window)**, và chúng ta sẽ tìm hiểu chi tiết hơn về phân chia cửa sổ (*windowing*) trong mục "Suy luận về Thời gian" ở trang 468.

Các hệ thống phân tích luồng đôi khi sử dụng các **thuật toán xác suất (probabilistic algorithms)**, chẳng hạn như *bộ lọc Bloom (Bloom filters)* (mà chúng ta đã gặp trong mục "Tối ưu hóa hiệu năng" ở trang 79) để kiểm tra tư cách thành viên tập hợp, *HyperLogLog* [72] để ước lượng lực lượng tập hợp (*cardinality estimation*), và các thuật toán ước lượng phân vị khác nhau (xem mục "Phân vị trong Thực tế" ở trang 16). Các thuật toán xác suất tạo ra kết quả gần đúng, nhưng có ưu điểm là đòi hỏi ít bộ nhớ hơn đáng kể trong bộ xử lý luồng so với các thuật toán chính xác. Việc sử dụng các thuật toán xấp xỉ này đôi khi khiến mọi người tin rằng các hệ thống xử lý luồng luôn bị mất mát dữ liệu và không chính xác, nhưng điều đó là sai: không có gì vốn dĩ mang tính xấp xỉ ở xử lý luồng cả, và các thuật toán xác suất chỉ đơn thuần là một sự tối ưu hóa [73].

Nhiều framework xử lý luồng phân tán mã nguồn mở được thiết kế hướng tới phân tích: ví dụ, Apache Storm, Spark Streaming, Flink, Concord, Samza và Kafka Streams [74]. Các dịch vụ được lưu trữ sẵn bao gồm Google Cloud Dataflow và Azure Stream Analytics.

#### Duy trì góc nhìn vật chất hóa (Maintaining materialized views)

Chúng ta đã thấy trong mục "Cơ sở dữ liệu và Luồng" (trang 451) rằng một luồng các thay đổi đối với cơ sở dữ liệu có thể được sử dụng để giữ cho các hệ thống dữ liệu phái sinh, như cache, chỉ mục tìm kiếm và kho dữ liệu, luôn cập nhật với cơ sở dữ liệu nguồn. Chúng ta có thể coi những ví dụ này là các trường hợp cụ thể của việc duy trì **góc nhìn vật chất hóa (materialized views)** (xem mục "Tổng hợp: Khối Dữ liệu và Góc nhìn Vật chất hóa" ở trang 101): suy diễn một góc nhìn thay thế đối với một tập dữ liệu nào đó để bạn có thể truy vấn nó một cách hiệu quả, và cập nhật góc nhìn đó bất cứ khi nào dữ liệu gốc thay đổi [50]. Tương tự, trong event sourcing, trạng thái ứng dụng được duy trì bằng cách áp dụng một nhật ký sự kiện; ở đây trạng thái ứng dụng cũng là một dạng góc nhìn vật chất hóa.

Không giống như các kịch bản phân tích luồng, thông thường chỉ xem xét các sự kiện trong một cửa sổ thời gian nào đó là không đủ: việc xây dựng góc nhìn vật chất hóa có khả năng đòi hỏi *tất cả* các sự kiện trong một khoảng thời gian tùy ý, ngoại trừ bất kỳ sự kiện lỗi thời nào có thể bị loại bỏ bởi quá trình nén nhật ký (xem mục "Nén nhật ký" ở trang 456). Về bản chất, bạn cần một cửa sổ kéo dài ngược về tận lúc bắt đầu thời gian. Về nguyên tắc, bất kỳ bộ xử lý luồng nào cũng có thể được dùng để duy trì góc nhìn vật chất hóa, mặc dù nhu cầu lưu giữ sự kiện mãi mãi đi ngược lại giả định của một số framework hướng phân tích vốn chủ yếu hoạt động trên các cửa sổ có thời lượng giới hạn. Samza và Kafka Streams hỗ trợ kiểu sử dụng này, xây dựng dựa trên tính năng hỗ trợ nén nhật ký của Kafka [75].

#### Tìm kiếm trên luồng (Search on streams)

Bên cạnh CEP, vốn cho phép tìm kiếm các mẫu bao gồm nhiều sự kiện, đôi khi cũng có nhu cầu tìm kiếm từng sự kiện riêng lẻ dựa trên các tiêu chí phức tạp, chẳng hạn như các truy vấn tìm kiếm toàn văn (*full-text search queries*).

Ví dụ, các dịch vụ giám sát truyền thông đăng ký nhận các nguồn cấp bài báo và chương trình phát sóng từ các hãng thông tấn, và tìm kiếm bất kỳ tin tức nào đề cập đến các công ty, sản phẩm hoặc chủ đề quan tâm. Việc này được thực hiện bằng cách xây dựng trước một truy vấn tìm kiếm, sau đó liên tục khớp luồng tin tức với truy vấn này. Các tính năng tương tự tồn tại trên một số trang web: ví dụ, người dùng các trang bất động sản có thể yêu cầu được thông báo khi có một bất động sản mới khớp với tiêu chí tìm kiếm của họ xuất hiện trên thị trường. Tính năng *percolator* của Elasticsearch [76] là một lựa chọn để triển khai kiểu tìm kiếm luồng này.

Các công cụ tìm kiếm thông thường trước tiên đánh chỉ mục các tài liệu và sau đó chạy các truy vấn trên chỉ mục. Ngược lại, việc tìm kiếm trên một luồng đảo ngược quy trình xử lý: các truy vấn được lưu trữ, và các tài liệu chạy ngang qua các truy vấn, giống như trong CEP. Trong trường hợp đơn giản nhất, bạn có thể kiểm tra mọi tài liệu với mọi truy vấn, mặc dù cách này có thể trở nên chậm nếu bạn có một số lượng lớn truy vấn. Để tối ưu hóa quy trình, có thể đánh chỉ mục các truy vấn cũng như các tài liệu, và nhờ đó thu hẹp tập hợp các truy vấn có khả năng khớp [77].

#### Truyền thông điệp và RPC (Message passing and RPC)

Trong mục "Luồng dữ liệu truyền thông điệp" ở trang 136, chúng ta đã thảo luận về các hệ thống truyền thông điệp như một giải pháp thay thế cho RPC — tức là như một cơ chế để các dịch vụ giao tiếp, ví dụ như được sử dụng trong *mô hình tác nhân (actor model)*. Mặc dù các hệ thống này cũng dựa trên thông điệp và sự kiện, chúng ta thường không coi chúng là các bộ xử lý luồng:

- Các framework actor chủ yếu là một cơ chế để quản lý xử lý đồng thời và thực thi phân tán của các mô-đun giao tiếp với nhau, trong khi xử lý luồng chủ yếu là một kỹ thuật quản lý dữ liệu.
- Giao tiếp giữa các actor thường mang tính nhất thời và một-một, trong khi nhật ký sự kiện mang tính bền vững và đa người đăng ký (*multi-subscriber*).
- Các actor có thể giao tiếp theo những cách tùy ý (bao gồm các mẫu yêu cầu/phản hồi có chu trình), nhưng các bộ xử lý luồng thường được thiết lập trong các đường ống không chu trình (*acyclic pipelines*), nơi mọi luồng là đầu ra của một tác vụ cụ thể nào đó, và được suy diễn từ một tập hợp các luồng đầu vào được định nghĩa rõ ràng.

Nói như vậy, vẫn có một số vùng giao thoa giữa các hệ thống kiểu RPC và xử lý luồng. Ví dụ, Apache Storm có một tính năng gọi là *distributed RPC*, cho phép các truy vấn người dùng được phân bổ ra một tập hợp các nút cũng đang xử lý các luồng sự kiện; các truy vấn này sau đó được xen kẽ với các sự kiện từ các luồng đầu vào, và kết quả có thể được tổng hợp và gửi lại cho người dùng [78]. (Xem thêm mục "Xử lý dữ liệu đa phân vùng" ở trang 514.) Cũng có thể xử lý luồng bằng các framework actor. Tuy nhiên, nhiều framework như vậy không đảm bảo việc phân phối thông điệp trong trường hợp gặp sự cố, nên quá trình xử lý không có khả năng chịu lỗi trừ khi bạn triển khai thêm logic thử lại.

### Suy luận về Thời gian (Reasoning About Time)

Các bộ xử lý luồng thường cần làm việc với thời gian, đặc biệt khi được dùng cho mục đích phân tích, vốn thường xuyên sử dụng các cửa sổ thời gian như "trung bình trong năm phút vừa qua". Thoạt nghe có vẻ ý nghĩa của "năm phút vừa qua" hẳn phải rõ ràng và không mơ hồ, nhưng đáng tiếc là khái niệm này lại lắt léo một cách đáng ngạc nhiên.

Trong một tiến trình theo lô, các tác vụ xử lý nhanh chóng nghiền ngẫm một bộ sưu tập lớn các sự kiện lịch sử. Nếu cần thực hiện một dạng phân tách theo thời gian nào đó, tiến trình theo lô cần nhìn vào dấu thời gian (*timestamp*) được nhúng trong mỗi sự kiện. Chẳng có ích gì khi nhìn vào đồng hồ hệ thống của máy đang chạy tiến trình theo lô, bởi vì thời điểm tiến trình chạy không liên quan gì đến thời điểm các sự kiện thực sự xảy ra. Một tiến trình theo lô có thể đọc lượng sự kiện lịch sử của cả một năm chỉ trong vài phút; trong hầu hết các trường hợp, dòng thời gian đáng quan tâm là một năm lịch sử đó, chứ không phải vài phút xử lý. Hơn nữa, việc sử dụng dấu thời gian trong các sự kiện cho phép quá trình xử lý mang tính tất định: chạy lại cùng một tiến trình trên cùng một đầu vào sẽ cho ra cùng một kết quả (xem mục "Khả năng chịu lỗi" ở trang 422).

Mặt khác, nhiều framework xử lý luồng sử dụng đồng hồ hệ thống cục bộ trên máy xử lý (**thời gian xử lý - processing time**) để xác định việc phân chia cửa sổ [79]. Cách tiếp cận này có ưu điểm là đơn giản, và nó hợp lý nếu độ trễ giữa lúc tạo sự kiện và lúc xử lý sự kiện ngắn đến mức không đáng kể. Tuy nhiên, nó sụp đổ nếu có bất kỳ độ trễ xử lý đáng kể nào — tức là nếu việc xử lý có thể diễn ra muộn hơn đáng kể so với thời điểm sự kiện thực sự xảy ra.

#### Thời gian sự kiện so với Thời gian xử lý (Event time versus processing time)

Có nhiều lý do khiến việc xử lý có thể bị trễ: xếp hàng chờ, lỗi mạng (xem mục "Mạng không đáng tin cậy" ở trang 277), vấn đề hiệu năng dẫn đến tranh chấp trong Message Broker hoặc bộ xử lý, việc khởi động lại stream consumer, hoặc việc xử lý lại các sự kiện cũ (xem mục "Phát lại các thông điệp cũ" ở trang 451) trong khi khôi phục từ một sự cố hoặc sau khi sửa một lỗi trong mã nguồn.

Hơn nữa, độ trễ thông điệp cũng có thể dẫn đến thứ tự thông điệp khó lường. Ví dụ, giả sử một người dùng đầu tiên thực hiện một yêu cầu web (được xử lý bởi máy chủ web A), và sau đó thực hiện một yêu cầu thứ hai (được xử lý bởi máy chủ B). A và B phát ra các sự kiện mô tả những yêu cầu chúng đã xử lý, nhưng sự kiện của B lại đến Message Broker trước sự kiện của A. Bây giờ các bộ xử lý luồng sẽ thấy sự kiện của B trước rồi mới thấy sự kiện của A, mặc dù chúng thực tế đã xảy ra theo thứ tự ngược lại.

Nếu một phép ví von có thể giúp ích, hãy nghĩ đến loạt phim *Star Wars*: Tập IV được phát hành năm 1977, Tập V năm 1980 và Tập VI năm 1983, tiếp theo là các Tập I, II và III lần lượt vào các năm 1999, 2002 và 2005, và Tập VII vào năm 2015 [80].[^2] Nếu bạn xem các bộ phim theo thứ tự chúng ra rạp, thứ tự mà bạn xử lý các bộ phim không nhất quán với thứ tự cốt truyện của chúng. (Số thứ tự tập phim giống như *dấu thời gian sự kiện*, còn ngày bạn đi xem phim là *thời gian xử lý*.) Là con người, chúng ta có thể đối phó với những sự đứt quãng như vậy, nhưng các thuật toán xử lý luồng cần được viết riêng để xử lý những vấn đề về thời gian và thứ tự như thế.

Việc nhầm lẫn giữa **thời gian sự kiện (event time)** và **thời gian xử lý (processing time)** dẫn đến dữ liệu sai lệch. Ví dụ, giả sử bạn có một bộ xử lý luồng đo tốc độ yêu cầu (đếm số lượng yêu cầu mỗi giây). Nếu bạn triển khai lại (*redeploy*) bộ xử lý luồng, nó có thể bị tắt trong một phút và xử lý lượng sự kiện tồn đọng khi khởi động lại. Nếu bạn đo tốc độ dựa trên thời gian xử lý, trông sẽ như thể có một đợt tăng đột biến bất thường số lượng yêu cầu trong lúc xử lý lượng tồn đọng, trong khi thực tế tốc độ yêu cầu thực sự vẫn ổn định (Hình 11-7).

![Hình 11-7](images/fig_11_7.png)

> *[Hình 11-7]* Phân chia cửa sổ theo thời gian xử lý tạo ra các sai lệch giả tạo do sự biến thiên của tốc độ xử lý (khi bộ xử lý luồng khởi động lại, tốc độ đo theo thời gian xử lý tăng vọt dù tốc độ yêu cầu thực tế từ máy chủ web không đổi).

[^2]: Cảm ơn Kostas Kloudas từ cộng đồng Flink đã nghĩ ra phép ví von này.

#### Biết khi nào bạn đã sẵn sàng (Knowing when you're ready)

Một vấn đề hóc búa khi định nghĩa các cửa sổ theo thời gian sự kiện là bạn không bao giờ có thể chắc chắn khi nào mình đã nhận được *tất cả* các sự kiện cho một cửa sổ cụ thể, hay vẫn còn một số sự kiện nữa đang trên đường tới.

Ví dụ, giả sử bạn đang nhóm các sự kiện vào các cửa sổ một phút để có thể đếm số lượng yêu cầu mỗi phút. Bạn đã đếm được một số sự kiện có dấu thời gian rơi vào phút thứ 37 của giờ, và thời gian đã trôi qua; bây giờ hầu hết các sự kiện đến rơi vào phút thứ 38 và 39 của giờ. Khi nào bạn tuyên bố rằng mình đã hoàn thành cửa sổ cho phút thứ 37, và xuất ra giá trị bộ đếm của nó?

Bạn có thể đặt hết thời gian chờ (*time out*) và tuyên bố một cửa sổ đã sẵn sàng sau khi không thấy sự kiện mới nào trong một khoảng thời gian, nhưng vẫn có thể xảy ra trường hợp một số sự kiện bị đệm trên một máy khác ở đâu đó, bị trễ do gián đoạn mạng. Bạn cần có khả năng xử lý những **sự kiện đi lạc (straggler events)** đến sau khi cửa sổ đã được tuyên bố hoàn thành. Nhìn chung, bạn có hai lựa chọn [1]:

1. Bỏ qua các sự kiện đi lạc, vì chúng có lẽ chỉ chiếm một tỷ lệ nhỏ trong điều kiện bình thường. Bạn có thể theo dõi số lượng sự kiện bị loại bỏ như một chỉ số đo lường, và phát cảnh báo nếu bắt đầu làm rơi một lượng dữ liệu đáng kể.
2. Xuất bản một bản **hiệu chỉnh (correction)**, tức một giá trị cập nhật cho cửa sổ đã bao gồm các sự kiện đi lạc. Bạn cũng có thể cần thu hồi (*retract*) đầu ra trước đó.

Trong một số trường hợp, có thể sử dụng một thông điệp đặc biệt để báo hiệu: *"Từ giờ trở đi sẽ không còn thông điệp nào có dấu thời gian sớm hơn $t$ nữa"*, điều này có thể được các consumer dùng để kích hoạt đóng cửa sổ [81]. Tuy nhiên, nếu nhiều producer trên các máy khác nhau đang tạo ra sự kiện, mỗi producer có ngưỡng dấu thời gian tối thiểu riêng, các consumer cần theo dõi từng producer một cách riêng lẻ. Việc thêm và xóa các producer trở nên lắt léo hơn trong trường hợp này.

#### Rốt cuộc thì bạn đang dùng đồng hồ của ai? (Whose clock are you using, anyway?)

Việc gán dấu thời gian cho các sự kiện thậm chí còn khó khăn hơn khi các sự kiện có thể bị đệm tại nhiều điểm trong hệ thống. Ví dụ, hãy xem xét một ứng dụng di động báo cáo các sự kiện về chỉ số sử dụng tới một máy chủ. Ứng dụng có thể được sử dụng khi thiết bị đang ngoại tuyến, trong trường hợp đó nó sẽ đệm các sự kiện cục bộ trên thiết bị và gửi chúng tới máy chủ khi có kết nối internet trở lại (có thể là hàng giờ hoặc thậm chí hàng ngày sau đó). Đối với bất kỳ consumer nào của luồng này, các sự kiện đó sẽ xuất hiện như những sự kiện đi lạc bị trễ cực kỳ lâu.

Trong ngữ cảnh này, dấu thời gian trên các sự kiện thực sự nên là thời điểm tương tác của người dùng xảy ra, theo đồng hồ cục bộ của thiết bị di động. Tuy nhiên, đồng hồ trên thiết bị do người dùng kiểm soát thường không đáng tin cậy, vì nó có thể vô tình hoặc cố ý bị chỉnh sai giờ (xem mục "Đồng bộ và Độ chính xác của Đồng hồ" ở trang 289). Thời điểm sự kiện được máy chủ tiếp nhận (theo đồng hồ của máy chủ) có khả năng chính xác hơn, vì máy chủ nằm dưới sự kiểm soát của bạn, nhưng lại ít ý nghĩa hơn về mặt mô tả tương tác của người dùng.

Để điều chỉnh cho các đồng hồ thiết bị bị sai, một cách tiếp cận là ghi lại ba dấu thời gian [82]:

- Thời điểm sự kiện xảy ra, theo đồng hồ thiết bị
- Thời điểm sự kiện được gửi tới máy chủ, theo đồng hồ thiết bị
- Thời điểm sự kiện được máy chủ tiếp nhận, theo đồng hồ máy chủ

Bằng cách lấy dấu thời gian thứ ba trừ đi dấu thời gian thứ hai, bạn có thể ước lượng độ lệch (*offset*) giữa đồng hồ thiết bị và đồng hồ máy chủ (giả sử độ trễ mạng là không đáng kể so với độ chính xác dấu thời gian yêu cầu). Sau đó bạn có thể áp dụng độ lệch đó vào dấu thời gian sự kiện, và nhờ vậy ước lượng được thời gian thực sự mà sự kiện đã xảy ra (giả sử độ lệch đồng hồ thiết bị không thay đổi trong khoảng thời gian giữa lúc sự kiện xảy ra và lúc nó được gửi tới máy chủ).

Vấn đề này không phải là duy nhất của xử lý luồng — xử lý theo lô cũng chịu đựng chính xác những vấn đề tương tự về suy luận thời gian. Nó chỉ dễ nhận thấy hơn trong ngữ cảnh xử lý luồng, nơi chúng ta ý thức rõ hơn về sự trôi chảy của thời gian.

#### Các loại cửa sổ (Types of windows)

Một khi bạn đã biết cách xác định dấu thời gian của một sự kiện, bước tiếp theo là quyết định cách định nghĩa các cửa sổ trên các khoảng thời gian. Cửa sổ sau đó có thể được dùng cho các phép tổng hợp, ví dụ để đếm sự kiện, hoặc để tính trung bình các giá trị bên trong cửa sổ. Có một số loại cửa sổ được sử dụng phổ biến [79, 83]:

- **Cửa sổ lật (Tumbling window):** Một cửa sổ lật có độ dài cố định, và mọi sự kiện thuộc về *chính xác một* cửa sổ. Ví dụ, nếu bạn có một cửa sổ lật 1 phút, tất cả các sự kiện có dấu thời gian từ 10:03:00 đến 10:03:59 được nhóm vào một cửa sổ, các sự kiện từ 10:04:00 đến 10:04:59 vào cửa sổ tiếp theo, v.v. Bạn có thể triển khai cửa sổ lật 1 phút bằng cách lấy mỗi dấu thời gian sự kiện và làm tròn xuống phút gần nhất để xác định cửa sổ mà nó thuộc về.
- **Cửa sổ nhảy (Hopping window):** Một cửa sổ nhảy cũng có độ dài cố định, nhưng cho phép các cửa sổ *chồng lấn nhau* nhằm cung cấp một mức độ làm mượt (*smoothing*). Ví dụ, một cửa sổ 5 phút với bước nhảy (*hop size*) 1 phút sẽ chứa các sự kiện từ 10:03:00 đến 10:07:59, sau đó cửa sổ tiếp theo sẽ bao phủ các sự kiện từ 10:04:00 đến 10:08:59, v.v. Bạn có thể triển khai cửa sổ nhảy này bằng cách trước tiên tính toán các cửa sổ lật 1 phút, rồi sau đó tổng hợp trên nhiều cửa sổ liền kề nhau.
- **Cửa sổ trượt (Sliding window):** Một cửa sổ trượt chứa tất cả các sự kiện xảy ra *trong một khoảng thời gian cách nhau nhất định*. Ví dụ, một cửa sổ trượt 5 phút sẽ bao phủ các sự kiện lúc 10:03:39 và 10:08:12, vì chúng cách nhau ít hơn 5 phút (lưu ý rằng các cửa sổ lật và nhảy 5 phút sẽ không xếp hai sự kiện này vào cùng một cửa sổ, vì chúng sử dụng các ranh giới cố định). Một cửa sổ trượt có thể được triển khai bằng cách giữ một bộ đệm các sự kiện được sắp xếp theo thời gian và loại bỏ các sự kiện cũ khi chúng hết hạn khỏi cửa sổ.
- **Cửa sổ phiên (Session window):** Không giống như các loại cửa sổ khác, một cửa sổ phiên không có thời lượng cố định. Thay vào đó, nó được định nghĩa bằng cách nhóm tất cả các sự kiện cho cùng một người dùng xảy ra gần nhau về mặt thời gian, và cửa sổ kết thúc khi người dùng không hoạt động trong một khoảng thời gian nào đó (ví dụ, nếu không có sự kiện nào trong 30 phút). Phân chia phiên (*sessionization*) là một yêu cầu phổ biến đối với phân tích trang web (xem mục "GROUP BY" ở trang 406).

### Kết nối Luồng (Stream Joins)

Trong Chương 10, chúng ta đã thảo luận cách các tác vụ theo lô có thể kết nối (*join*) các tập dữ liệu theo khóa, và cách các phép kết nối đó tạo thành một phần quan trọng của các đường ống dữ liệu. Vì xử lý luồng tổng quát hóa các đường ống dữ liệu sang xử lý tăng dần trên các tập dữ liệu vô hạn, cũng có nhu cầu tương tự đối với các phép kết nối trên luồng. Tuy nhiên, việc các sự kiện mới có thể xuất hiện bất cứ lúc nào trên một luồng khiến các phép kết nối trên luồng trở nên thách thức hơn so với trong các tác vụ theo lô.

Để hiểu rõ hơn tình huống này, hãy phân biệt ba loại kết nối khác nhau: *kết nối luồng-luồng (stream-stream joins)*, *kết nối luồng-bảng (stream-table joins)*, và *kết nối bảng-bảng (table-table joins)* [84]. Trong các phần sau, chúng ta sẽ minh họa từng loại bằng ví dụ.

#### Kết nối luồng-luồng (Kết nối cửa sổ / Window join)

Giả sử bạn có một tính năng tìm kiếm trên trang web của mình, và bạn muốn phát hiện các xu hướng gần đây về các URL được tìm kiếm. Mỗi khi ai đó gõ một truy vấn tìm kiếm, bạn ghi nhật ký một sự kiện chứa truy vấn và các kết quả được trả về. Mỗi khi ai đó nhấp vào một trong các kết quả tìm kiếm, bạn ghi nhật ký một sự kiện khác ghi nhận lượt nhấp đó. Để tính toán tỷ lệ nhấp (*click-through rate*) cho mỗi URL trong các kết quả tìm kiếm, bạn cần đưa các sự kiện cho hành động tìm kiếm và hành động nhấp chuột lại với nhau, vốn được kết nối bằng việc có cùng ID phiên (*session ID*). Các phân tích tương tự cũng cần thiết trong các hệ thống quảng cáo [85].

Lượt nhấp có thể không bao giờ đến nếu người dùng từ bỏ tìm kiếm của họ, và ngay cả khi nó đến, khoảng thời gian giữa lượt tìm kiếm và lượt nhấp có thể biến động rất lớn: trong nhiều trường hợp có thể chỉ vài giây, nhưng nó có thể kéo dài hàng ngày hoặc hàng tuần (nếu người dùng chạy một tìm kiếm, quên mất tab trình duyệt đó, rồi quay lại tab và nhấp vào một kết quả vào lúc nào đó sau này). Do độ trễ mạng biến thiên, sự kiện nhấp chuột thậm chí có thể đến trước sự kiện tìm kiếm. Bạn có thể chọn một cửa sổ phù hợp cho phép kết nối — ví dụ, bạn có thể chọn kết nối một lượt nhấp với một lượt tìm kiếm nếu chúng xảy ra cách nhau tối đa một giờ.

Lưu ý rằng việc nhúng thông tin chi tiết của lượt tìm kiếm vào ngay trong sự kiện nhấp chuột không tương đương với việc kết nối hai sự kiện: làm như vậy sẽ chỉ cho bạn biết về những trường hợp người dùng *có* nhấp vào kết quả tìm kiếm, chứ không cho biết về những lượt tìm kiếm mà người dùng *không* nhấp vào bất kỳ kết quả nào. Để đo lường chất lượng tìm kiếm, bạn cần tỷ lệ nhấp chính xác, điều mà bạn cần có cả sự kiện tìm kiếm lẫn sự kiện nhấp chuột.

Để triển khai loại kết nối này, một bộ xử lý luồng cần **duy trì trạng thái**: ví dụ, tất cả các sự kiện đã xảy ra trong một giờ qua, được đánh chỉ mục theo ID phiên. Bất cứ khi nào một sự kiện tìm kiếm hoặc sự kiện nhấp chuột xảy ra, nó được thêm vào chỉ mục tương ứng, và bộ xử lý luồng cũng kiểm tra chỉ mục kia để xem có một sự kiện khác cho cùng ID phiên đã đến trước đó chưa. Nếu có một sự kiện khớp, bạn phát ra một sự kiện cho biết kết quả tìm kiếm nào đã được nhấp. Nếu sự kiện tìm kiếm hết hạn mà bạn không thấy sự kiện nhấp chuột nào khớp, bạn phát ra một sự kiện cho biết những kết quả tìm kiếm nào đã không được nhấp.

#### Kết nối luồng-bảng (Làm giàu luồng / Stream enrichment)

Trong mục "Ví dụ: phân tích sự kiện hoạt động người dùng" ở trang 404 (Hình 10-2), chúng ta đã thấy một ví dụ về tác vụ theo lô kết nối hai tập dữ liệu: một tập hợp các sự kiện hoạt động người dùng và một cơ sở dữ liệu hồ sơ người dùng. Thật tự nhiên khi coi các sự kiện hoạt động người dùng là một luồng, và thực hiện cùng phép kết nối đó một cách liên tục trong một bộ xử lý luồng: đầu vào là một luồng các sự kiện hoạt động chứa ID người dùng, và đầu ra là một luồng các sự kiện hoạt động trong đó ID người dùng đã được bổ sung thêm thông tin hồ sơ về người dùng đó. Quá trình này đôi khi được gọi là **làm giàu (enriching)** các sự kiện hoạt động bằng thông tin từ cơ sở dữ liệu.

Để thực hiện phép kết nối này, tiến trình luồng cần xem xét từng sự kiện hoạt động một, tra cứu ID người dùng của sự kiện trong cơ sở dữ liệu, và thêm thông tin hồ sơ vào sự kiện hoạt động. Việc tra cứu cơ sở dữ liệu có thể được triển khai bằng cách truy vấn một cơ sở dữ liệu từ xa; tuy nhiên, như đã thảo luận trong mục "Ví dụ: phân tích sự kiện hoạt động người dùng" ở trang 404, các truy vấn từ xa như vậy có khả năng bị chậm và có nguy cơ làm quá tải cơ sở dữ liệu [75].

Một cách tiếp cận khác là nạp một bản sao của cơ sở dữ liệu vào trong bộ xử lý luồng để nó có thể được truy vấn cục bộ mà không cần chuyến khứ hồi mạng (*network round-trip*). Kỹ thuật này rất giống với các phép kết nối băm (*hash joins*) mà chúng ta đã thảo luận trong mục "Kết nối phía Map" ở trang 408: bản sao cục bộ của cơ sở dữ liệu có thể là một bảng băm trong bộ nhớ (*in-memory hash table*) nếu nó đủ nhỏ, hoặc một chỉ mục trên đĩa cục bộ.

Sự khác biệt so với các tác vụ theo lô là một tác vụ theo lô sử dụng một bản chụp nhanh tại một thời điểm của cơ sở dữ liệu làm đầu vào, trong khi một bộ xử lý luồng chạy dài hạn, và nội dung của cơ sở dữ liệu có khả năng thay đổi theo thời gian, nên bản sao cục bộ của cơ sở dữ liệu trong bộ xử lý luồng cần được giữ luôn cập nhật. Vấn đề này có thể được giải quyết bằng thu thập dữ liệu thay đổi (CDC): bộ xử lý luồng có thể đăng ký theo dõi nhật ký thay đổi của cơ sở dữ liệu hồ sơ người dùng bên cạnh luồng các sự kiện hoạt động. Khi một hồ sơ được tạo hoặc sửa đổi, bộ xử lý luồng cập nhật bản sao cục bộ của nó. Như vậy, chúng ta thu được một phép kết nối giữa hai luồng: các sự kiện hoạt động và các cập nhật hồ sơ.

Một phép kết nối luồng-bảng thực chất rất giống với một phép kết nối luồng-luồng; điểm khác biệt lớn nhất là đối với luồng nhật ký thay đổi của bảng, phép kết nối sử dụng một cửa sổ kéo dài ngược về "lúc bắt đầu thời gian" (một cửa sổ vô hạn về mặt khái niệm), với các phiên bản mới hơn của bản ghi ghi đè lên các phiên bản cũ hơn. Đối với đầu vào luồng, phép kết nối có thể không cần duy trì cửa sổ nào cả.

#### Kết nối bảng-bảng (Duy trì góc nhìn vật chất hóa / Materialized view maintenance)

Hãy xem xét ví dụ dòng thời gian Twitter mà chúng ta đã thảo luận trong mục "Mô tả Tải" ở trang 11. Chúng ta đã nói rằng khi một người dùng muốn xem dòng thời gian trang chủ của họ, việc duyệt qua tất cả những người mà người dùng đang theo dõi, tìm các tweet gần đây của họ và gộp chúng lại là quá tốn kém. Thay vào đó, chúng ta muốn có một bộ nhớ đệm dòng thời gian (*timeline cache*): một dạng "hộp thư đến" cho mỗi người dùng mà các tweet được ghi vào ngay khi chúng được gửi, nhờ đó việc đọc dòng thời gian chỉ là một lần tra cứu duy nhất. Việc vật chất hóa và duy trì bộ nhớ đệm này đòi hỏi quá trình xử lý sự kiện sau:

- Khi người dùng $u$ gửi một tweet mới, nó được thêm vào dòng thời gian của mọi người dùng đang theo dõi $u$.
- Khi một người dùng xóa một tweet, nó bị gỡ khỏi dòng thời gian của tất cả người dùng.
- Khi người dùng $u_1$ bắt đầu theo dõi người dùng $u_2$, các tweet gần đây của $u_2$ được thêm vào dòng thời gian của $u_1$.
- Khi người dùng $u_1$ hủy theo dõi người dùng $u_2$, các tweet của $u_2$ bị gỡ khỏi dòng thời gian của $u_1$.

Để triển khai việc bảo trì bộ nhớ đệm này trong một bộ xử lý luồng, bạn cần các luồng sự kiện cho tweet (gửi và xóa) và cho các mối quan hệ theo dõi (theo dõi và hủy theo dõi). Tiến trình luồng cần duy trì một cơ sở dữ liệu chứa tập hợp những người theo dõi cho mỗi người dùng để biết những dòng thời gian nào cần được cập nhật khi có một tweet mới đến [86].

Một cách nhìn khác về tiến trình luồng này là nó duy trì một góc nhìn vật chất hóa cho một truy vấn kết nối hai bảng (`tweets` và `follows`), đại khái giống như sau:

> `SELECT follows.follower_id AS timeline_id,`
> `    array_agg(tweets.* ORDER BY tweets.timestamp DESC)`
> `FROM tweets`
> `JOIN follows ON follows.followee_id = tweets.sender_id`
> `GROUP BY follows.follower_id`

Phép kết nối các luồng tương ứng trực tiếp với phép kết nối các bảng trong truy vấn đó. Các dòng thời gian về mặt hiệu quả là một bộ nhớ đệm cho kết quả của truy vấn này, được cập nhật mỗi khi các bảng gốc thay đổi.[^3]

[^3]: Nếu bạn coi một luồng là đạo hàm của một bảng, như trong Hình 11-6, và coi một phép kết nối là tích của hai bảng $u \cdot v$, một điều thú vị xảy ra: luồng các thay đổi đối với phép kết nối được vật chất hóa tuân theo quy tắc đạo hàm của tích $(u \cdot v)' = u'v + uv'$. Diễn đạt bằng lời: bất kỳ thay đổi nào của tweet được kết nối với những người theo dõi hiện tại, và bất kỳ thay đổi nào của người theo dõi được kết nối với các tweet hiện tại [49, 50].

#### Sự phụ thuộc thời gian của các phép kết nối (Time-dependence of joins)

Ba loại kết nối được mô tả ở đây (luồng-luồng, luồng-bảng và bảng-bảng) có rất nhiều điểm chung: tất cả chúng đều đòi hỏi bộ xử lý luồng phải duy trì một trạng thái nào đó (sự kiện tìm kiếm và nhấp chuột, hồ sơ người dùng, hoặc danh sách người theo dõi) dựa trên một đầu vào kết nối, và truy vấn trạng thái đó khi có thông điệp từ đầu vào kết nối kia.

Thứ tự của các sự kiện duy trì trạng thái rất quan trọng (nó tạo ra sự khác biệt nếu bạn theo dõi trước rồi mới hủy theo dõi, hay ngược lại). Trong một nhật ký phân vùng, thứ tự của các sự kiện bên trong một phân vùng đơn lẻ được bảo toàn, nhưng thường không có đảm bảo về thứ tự giữa các luồng hoặc các phân vùng khác nhau. Điều này đặt ra một câu hỏi: nếu các sự kiện trên các luồng khác nhau xảy ra vào khoảng thời gian tương tự nhau, chúng được xử lý theo thứ tự nào?

Trong ví dụ kết nối luồng-bảng, nếu một người dùng cập nhật hồ sơ của họ, những sự kiện hoạt động nào được kết nối với hồ sơ cũ (được xử lý trước khi cập nhật hồ sơ), và những sự kiện nào được kết nối với hồ sơ mới (được xử lý sau khi cập nhật hồ sơ)? Nói cách khác: nếu trạng thái thay đổi theo thời gian, và bạn kết nối với một trạng thái nào đó, bạn sử dụng điểm thời gian nào cho phép kết nối [45]?

Sự phụ thuộc thời gian như vậy có thể xảy ra ở nhiều nơi. Ví dụ, nếu bạn bán hàng, bạn cần áp dụng đúng mức thuế suất cho hóa đơn, vốn phụ thuộc vào quốc gia hoặc tiểu bang, loại sản phẩm và ngày bán hàng (vì thuế suất thay đổi theo thời gian). Khi kết nối dữ liệu bán hàng với một bảng thuế suất, bạn có thể muốn kết nối với mức thuế suất *tại thời điểm bán hàng*, vốn có thể khác với mức thuế suất hiện tại nếu bạn đang xử lý lại dữ liệu lịch sử.

Nếu thứ tự của các sự kiện giữa các luồng là không xác định, phép kết nối trở nên **bất định (nondeterministic)** [87], nghĩa là bạn không thể chạy lại cùng một tác vụ trên cùng một đầu vào mà chắc chắn nhận được cùng một kết quả: các sự kiện trên các luồng đầu vào có thể bị xen kẽ theo một cách khác khi bạn chạy lại tác vụ.

Trong các kho dữ liệu, vấn đề này được gọi là **chiều thay đổi chậm (slowly changing dimension - SCD)**, và nó thường được giải quyết bằng cách sử dụng một định danh duy nhất cho một phiên bản cụ thể của bản ghi được kết nối: ví dụ, mỗi lần thuế suất thay đổi, nó được cấp một định danh mới, và hóa đơn bao gồm định danh cho mức thuế suất tại thời điểm bán hàng [88, 89]. Thay đổi này làm cho phép kết nối trở nên tất định, nhưng kéo theo hệ quả là việc nén nhật ký không còn khả thi nữa, vì tất cả các phiên bản của các bản ghi trong bảng đều cần phải được giữ lại.

### Khả năng Chịu lỗi (Fault Tolerance)

Trong phần cuối của chương này, hãy xem xét cách các bộ xử lý luồng có thể chịu lỗi. Chúng ta đã thấy trong Chương 10 rằng các framework xử lý theo lô có thể chịu lỗi khá dễ dàng: nếu một tác vụ con trong một tác vụ MapReduce bị lỗi, nó có thể đơn giản được khởi động lại trên một máy khác, và đầu ra của tác vụ con bị lỗi đó bị hủy bỏ. Việc thử lại trong suốt (*transparent retry*) này khả thi vì các tệp đầu vào là bất biến, mỗi tác vụ con ghi đầu ra của nó vào một tệp riêng biệt trên HDFS, và đầu ra chỉ được hiển thị khi tác vụ con hoàn thành thành công.

Cụ thể, cách tiếp cận chịu lỗi theo lô đảm bảo rằng đầu ra của tác vụ theo lô giống hệt như thể không có gì sai sót xảy ra, ngay cả khi thực tế một số tác vụ con đã bị lỗi. Trông có vẻ như mọi bản ghi đầu vào đã được xử lý *chính xác một lần (exactly once)* — không có bản ghi nào bị bỏ qua, và không có bản ghi nào bị xử lý hai lần. Mặc dù việc khởi động lại các tác vụ con đồng nghĩa với việc các bản ghi trên thực tế có thể bị xử lý nhiều lần, hiệu ứng nhìn thấy được ở đầu ra vẫn giống như thể chúng chỉ được xử lý một lần. Nguyên lý này được gọi là **ngữ nghĩa chính xác một lần (exactly-once semantics)**, mặc dù *hiệu quả như một lần (effectively-once)* sẽ là một thuật ngữ mô tả chính xác hơn [90].

Vấn đề chịu lỗi tương tự cũng nảy sinh trong xử lý luồng, nhưng nó ít trực tiếp hơn để xử lý: việc đợi cho đến khi một tác vụ kết thúc mới hiển thị đầu ra không phải là một lựa chọn, bởi vì một luồng là vô hạn và do đó bạn không bao giờ có thể xử lý xong nó.

#### Xử lý vi lô và điểm kiểm tra (Microbatching and checkpointing)

Một giải pháp là chia nhỏ luồng thành các khối nhỏ, và xử lý mỗi khối như một tiến trình theo lô thu nhỏ. Cách tiếp cận này được gọi là **xử lý vi lô (microbatching)**, và nó được sử dụng trong Spark Streaming [91]. Kích thước lô thường vào khoảng một giây, vốn là kết quả của một sự đánh đổi hiệu năng: các lô nhỏ hơn phát sinh chi phí lập lịch và điều phối lớn hơn, trong khi các lô lớn hơn đồng nghĩa với độ trễ lâu hơn trước khi kết quả của bộ xử lý luồng trở nên hiển thị. Microbatching cũng ngầm định cung cấp một cửa sổ lật bằng với kích thước lô (được chia cửa sổ theo thời gian xử lý, chứ không phải dấu thời gian sự kiện); bất kỳ tác vụ nào đòi hỏi cửa sổ lớn hơn cần phải chủ động chuyển tiếp trạng thái từ vi lô này sang vi lô tiếp theo.

Một cách tiếp cận biến thể, được sử dụng trong Apache Flink, là định kỳ tạo các **điểm kiểm tra (checkpoints)** cuốn chiếu của trạng thái và ghi chúng vào bộ nhớ bền vững [92, 93]. Nếu một toán tử luồng bị sập, nó có thể khởi động lại từ điểm kiểm tra gần nhất của mình và loại bỏ bất kỳ đầu ra nào được tạo ra giữa điểm kiểm tra cuối cùng và thời điểm bị sập. Các điểm kiểm tra được kích hoạt bởi các rào cản (*barriers*) trong luồng thông điệp, tương tự như ranh giới giữa các vi lô, nhưng không ép buộc một kích thước cửa sổ cụ thể nào.

Trong phạm vi ranh giới của framework xử lý luồng, các cách tiếp cận microbatching và checkpointing cung cấp chính xác cùng một ngữ nghĩa chính xác một lần như xử lý theo lô. Tuy nhiên, ngay khi đầu ra rời khỏi bộ xử lý luồng (ví dụ: bằng cách ghi vào cơ sở dữ liệu, gửi thông điệp tới một Message Broker bên ngoài, hoặc gửi email), framework không còn khả năng loại bỏ đầu ra của một lô bị lỗi nữa. Trong trường hợp này, việc khởi động lại một tác vụ bị lỗi làm cho tác dụng phụ bên ngoài xảy ra hai lần, và chỉ riêng microbatching hoặc checkpointing là không đủ để ngăn chặn vấn đề này.

#### Xem xét lại cam kết nguyên tử (Atomic commit revisited)

Để tạo ra diện mạo của việc xử lý chính xác một lần khi có lỗi xảy ra, chúng ta cần đảm bảo rằng mọi đầu ra và tác dụng phụ của việc xử lý một sự kiện chỉ có hiệu lực *khi và chỉ khi* quá trình xử lý thành công. Những hiệu ứng đó bao gồm bất kỳ thông điệp nào được gửi tới các toán tử hạ nguồn (*downstream operators*) hoặc các hệ thống nhắn tin bên ngoài (kể cả email hay thông báo đẩy), bất kỳ thao tác ghi cơ sở dữ liệu nào, bất kỳ thay đổi nào đối với trạng thái toán tử, và bất kỳ xác nhận nào đối với thông điệp đầu vào (bao gồm việc dịch chuyển offset của consumer tiến lên trong một Message Broker dựa trên nhật ký). Những thứ đó hoặc là phải cùng xảy ra một cách nguyên tử, hoặc là không thứ nào được xảy ra, nhưng chúng không được phép mất đồng bộ với nhau.

Nếu cách tiếp cận này nghe quen thuộc, đó là vì chúng ta đã thảo luận nó trong mục "Xử lý thông điệp chính xác một lần" ở trang 360 trong ngữ cảnh các giao dịch phân tán và cam kết hai pha. Trong Chương 9, chúng ta đã thảo luận các vấn đề trong các bản triển khai truyền thống của giao dịch phân tán, chẳng hạn như XA. Tuy nhiên, trong các môi trường hạn chế hơn, có thể triển khai một tiện ích cam kết nguyên tử như vậy một cách hiệu quả. Cách tiếp cận này được sử dụng trong Google Cloud Dataflow [81, 92] và VoltDB [94], và có những kế hoạch bổ sung các tính năng tương tự vào Apache Kafka [95, 96]. Không giống như XA, các bản triển khai này không cố gắng cung cấp giao dịch xuyên suốt các công nghệ không đồng nhất, mà thay vào đó giữ chúng ở mức nội bộ bằng cách quản lý cả thay đổi trạng thái lẫn việc nhắn tin bên trong framework xử lý luồng. Chi phí phụ trội của giao thức giao dịch có thể được phân bổ (*amortized*) bằng cách xử lý nhiều thông điệp đầu vào trong một giao dịch duy nhất.

#### Tính lũy đẳng (Idempotence)

Mục tiêu của chúng ta là loại bỏ đầu ra dang dở của bất kỳ tác vụ bị lỗi nào để chúng có thể được thử lại một cách an toàn mà không có hiệu lực hai lần. Giao dịch phân tán là một cách đạt được mục tiêu đó, nhưng một cách khác là dựa vào **tính lũy đẳng (idempotence)** [97].

Một thao tác có tính lũy đẳng là thao tác mà bạn có thể thực hiện nhiều lần, và nó có cùng hiệu ứng như thể bạn chỉ thực hiện nó một lần. Ví dụ, việc đặt một khóa trong kho khóa-giá trị thành một giá trị cố định nào đó mang tính lũy đẳng (ghi lại giá trị đó đơn giản chỉ ghi đè bằng một giá trị giống hệt), trong khi việc tăng một bộ đếm không mang tính lũy đẳng (thực hiện tăng thêm lần nữa đồng nghĩa giá trị bị tăng hai lần).

Ngay cả khi một thao tác không mang tính lũy đẳng một cách tự nhiên, nó thường có thể được làm cho có tính lũy đẳng với một chút siêu dữ liệu (*metadata*) bổ sung. Ví dụ, khi tiêu thụ thông điệp từ Kafka, mọi thông điệp đều có một offset bền vững, tăng đơn điệu. Khi ghi một giá trị vào cơ sở dữ liệu bên ngoài, bạn có thể đính kèm offset của thông điệp đã kích hoạt lần ghi cuối cùng cùng với giá trị đó. Nhờ vậy, bạn có thể biết liệu một bản cập nhật đã được áp dụng hay chưa, và tránh thực hiện lại cùng một bản cập nhật đó. Cơ chế xử lý trạng thái trong Trident của Storm dựa trên một ý tưởng tương tự [78].

Việc dựa vào tính lũy đẳng hàm ý một số giả định: việc khởi động lại một tác vụ bị lỗi phải phát lại đúng các thông điệp theo đúng thứ tự (một Message Broker dựa trên nhật ký làm được điều này), quá trình xử lý phải mang tính tất định, và không có nút nào khác được phép cập nhật đồng thời cùng một giá trị [98, 99]. Khi chuyển đổi dự phòng (*failing over*) từ một nút xử lý này sang nút khác, cơ chế rào chắn (*fencing*) có thể là cần thiết (xem mục "Leader và Khóa" ở trang 301) để ngăn chặn sự can thiệp từ một nút bị cho là đã chết nhưng thực tế vẫn còn sống. Bất chấp tất cả những lưu ý đó, các thao tác lũy đẳng có thể là một cách hiệu quả để đạt được ngữ nghĩa chính xác một lần với chi phí phụ trội rất nhỏ.

#### Xây dựng lại trạng thái sau sự cố (Rebuilding state after a failure)

Bất kỳ tiến trình luồng nào đòi hỏi trạng thái — ví dụ, mọi phép tổng hợp theo cửa sổ (như bộ đếm, trung bình và biểu đồ tần suất) và mọi bảng cũng như chỉ mục được dùng cho phép kết nối — phải đảm bảo rằng trạng thái này có thể được khôi phục sau một sự cố.

Một lựa chọn là giữ trạng thái trong một kho dữ liệu từ xa và nhân bản nó, mặc dù việc phải truy vấn một cơ sở dữ liệu từ xa cho từng thông điệp riêng lẻ có thể bị chậm, như đã thảo luận trong mục "Kết nối luồng-bảng (Làm giàu luồng)" ở trang 473. Một giải pháp thay thế là giữ trạng thái cục bộ bên trong bộ xử lý luồng, và nhân bản nó định kỳ. Sau đó, khi bộ xử lý luồng đang khôi phục từ một sự cố, tác vụ mới có thể đọc trạng thái đã được nhân bản và tiếp tục xử lý mà không mất dữ liệu.

Ví dụ, Flink định kỳ chụp các bản chụp nhanh trạng thái toán tử và ghi chúng vào bộ nhớ bền vững như HDFS [92, 93]; Samza và Kafka Streams nhân bản các thay đổi trạng thái bằng cách gửi chúng tới một topic Kafka chuyên dụng có tính năng nén nhật ký, tương tự như CDC [84, 100]. VoltDB nhân bản trạng thái bằng cách xử lý dự phòng từng thông điệp đầu vào trên nhiều nút (xem mục "Thực thi Tuần tự Thực sự" ở trang 252).

Trong một số trường hợp, thậm chí có thể không cần thiết phải nhân bản trạng thái, vì nó có thể được xây dựng lại từ các luồng đầu vào. Ví dụ, nếu trạng thái bao gồm các phép tổng hợp trên một cửa sổ khá ngắn, việc đơn giản phát lại các sự kiện đầu vào tương ứng với cửa sổ đó có thể đủ nhanh. Nếu trạng thái là một bản sao cục bộ của một cơ sở dữ liệu, được duy trì bởi CDC, cơ sở dữ liệu đó cũng có thể được xây dựng lại từ luồng thay đổi đã được nén nhật ký (xem mục "Nén nhật ký" ở trang 456).

Tuy nhiên, tất cả những sự đánh đổi này phụ thuộc vào đặc tính hiệu năng của hạ tầng bên dưới: trong một số hệ thống, độ trễ mạng có thể thấp hơn độ trễ truy cập đĩa, và băng thông mạng có thể tương đương với băng thông đĩa. Không có sự đánh đổi nào là lý tưởng phổ quát cho mọi tình huống, và ưu nhược điểm của trạng thái cục bộ so với trạng thái từ xa cũng có thể dịch chuyển khi công nghệ lưu trữ và mạng tiến hóa.

## Tóm tắt (Summary)

Trong chương này, chúng ta đã thảo luận về các luồng sự kiện, mục đích mà chúng phục vụ, và cách xử lý chúng. Ở một số khía cạnh, xử lý luồng rất giống với xử lý theo lô mà chúng ta đã thảo luận ở Chương 10, nhưng được thực hiện liên tục trên các luồng vô hạn (không bao giờ kết thúc) thay vì trên một đầu vào có kích thước cố định. Từ góc nhìn này, Message Broker và nhật ký sự kiện đóng vai trò tương đương trong xử lý luồng của một hệ thống tệp.

Chúng ta đã dành thời gian so sánh hai loại Message Broker:

- **Message Broker kiểu AMQP/JMS:** Broker gán từng thông điệp riêng lẻ cho các consumer, và consumer xác nhận từng thông điệp riêng lẻ khi chúng đã được xử lý thành công. Thông điệp bị xóa khỏi broker một khi đã được xác nhận. Cách tiếp cận này phù hợp như một dạng RPC bất đồng bộ (xem thêm mục "Luồng dữ liệu truyền thông điệp" ở trang 136), ví dụ trong một hàng đợi tác vụ, nơi thứ tự chính xác của việc xử lý thông điệp không quan trọng và nơi không có nhu cầu quay lại đọc lại các thông điệp cũ sau khi chúng đã được xử lý.
- **Message Broker dựa trên nhật ký (Log-based message broker):** Broker gán tất cả các thông điệp trong một phân vùng cho cùng một nút consumer, và luôn phân phối thông điệp theo cùng một thứ tự. Tính song song đạt được thông qua phân vùng, và consumer theo dõi tiến độ của mình bằng cách lưu điểm kiểm tra offset của thông điệp cuối cùng mà nó đã xử lý. Broker lưu giữ thông điệp trên đĩa, nên có thể nhảy ngược lại và đọc lại các thông điệp cũ nếu cần. Cách tiếp cận dựa trên nhật ký có nhiều điểm tương đồng với nhật ký nhân bản trong cơ sở dữ liệu (xem Chương 5) và các công cụ lưu trữ cấu trúc nhật ký (xem Chương 3). Chúng ta đã thấy rằng cách tiếp cận này đặc biệt phù hợp cho các hệ thống xử lý luồng tiêu thụ các luồng đầu vào và tạo ra trạng thái phái sinh hoặc các luồng đầu ra phái sinh.

Về nguồn gốc của các luồng, chúng ta đã thảo luận một số khả năng: các sự kiện hoạt động người dùng, các cảm biến cung cấp chỉ số định kỳ, và các nguồn cấp dữ liệu (ví dụ: dữ liệu thị trường trong tài chính) được biểu diễn một cách tự nhiên dưới dạng luồng. Chúng ta đã thấy rằng việc coi các thao tác ghi vào cơ sở dữ liệu như một luồng cũng có thể rất hữu ích: chúng ta có thể thu thập *changelog* — tức là lịch sử mọi thay đổi được thực hiện đối với cơ sở dữ liệu — một cách ngầm định thông qua thu thập dữ liệu thay đổi (CDC) hoặc một cách tường minh thông qua tìm nguồn sự kiện (event sourcing). Nén nhật ký cho phép luồng lưu giữ một bản sao đầy đủ nội dung của cơ sở dữ liệu.

Việc biểu diễn cơ sở dữ liệu dưới dạng các luồng mở ra những cơ hội mạnh mẽ để tích hợp các hệ thống. Bạn có thể giữ cho các hệ thống dữ liệu phái sinh như chỉ mục tìm kiếm, cache và hệ thống phân tích liên tục được cập nhật bằng cách tiêu thụ nhật ký thay đổi và áp dụng chúng vào hệ thống phái sinh. Bạn thậm chí có thể xây dựng các góc nhìn mới mẻ đối với dữ liệu hiện có bằng cách bắt đầu từ con số không và tiêu thụ nhật ký thay đổi từ lúc ban đầu cho đến tận hiện tại. Các tiện ích để duy trì trạng thái dưới dạng luồng và phát lại thông điệp cũng là nền tảng cho các kỹ thuật cho phép kết nối luồng và khả năng chịu lỗi trong nhiều framework xử lý luồng khác nhau.

Chúng ta đã thảo luận một số mục đích của xử lý luồng, bao gồm tìm kiếm các mẫu sự kiện (xử lý sự kiện phức hợp - CEP), tính toán các phép tổng hợp theo cửa sổ (phân tích luồng), và giữ cho các hệ thống dữ liệu phái sinh luôn cập nhật (góc nhìn vật chất hóa). Sau đó, chúng ta đã thảo luận những khó khăn trong việc suy luận về thời gian trong một bộ xử lý luồng, bao gồm sự phân biệt giữa thời gian xử lý và dấu thời gian sự kiện, và vấn đề xử lý các sự kiện đi lạc đến sau khi bạn tưởng rằng cửa sổ của mình đã hoàn thành.

Chúng ta đã phân biệt ba loại phép kết nối có thể xuất hiện trong các tiến trình luồng:

- **Kết nối luồng-luồng (Stream-stream joins):** Cả hai luồng đầu vào đều bao gồm các sự kiện hoạt động, và toán tử kết nối tìm kiếm các sự kiện liên quan xảy ra trong một cửa sổ thời gian nào đó. Ví dụ, nó có thể khớp hai hành động được thực hiện bởi cùng một người dùng trong vòng 30 phút cách nhau. Hai đầu vào kết nối thực chất có thể là cùng một luồng (một phép *tự kết nối - self-join*) nếu bạn muốn tìm các sự kiện liên quan bên trong chính một luồng đó.
- **Kết nối luồng-bảng (Stream-table joins):** Một luồng đầu vào bao gồm các sự kiện hoạt động, trong khi luồng kia là nhật ký thay đổi của một cơ sở dữ liệu. Nhật ký thay đổi giữ cho một bản sao cục bộ của cơ sở dữ liệu luôn cập nhật. Với mỗi sự kiện hoạt động, toán tử kết nối truy vấn cơ sở dữ liệu và xuất ra một sự kiện hoạt động đã được làm giàu.
- **Kết nối bảng-bảng (Table-table joins):** Cả hai luồng đầu vào đều là nhật ký thay đổi của cơ sở dữ liệu. Trong trường hợp này, mọi thay đổi ở một bên được kết nối với trạng thái mới nhất của bên kia. Kết quả là một luồng các thay đổi đối với góc nhìn vật chất hóa của phép kết nối giữa hai bảng.

Cuối cùng, chúng ta đã thảo luận các kỹ thuật để đạt được khả năng chịu lỗi và ngữ nghĩa chính xác một lần trong một bộ xử lý luồng. Cũng như với xử lý theo lô, chúng ta cần loại bỏ đầu ra dang dở của bất kỳ tác vụ bị lỗi nào. Tuy nhiên, vì một tiến trình luồng chạy dài hạn và tạo ra đầu ra liên tục, chúng ta không thể đơn giản hủy bỏ toàn bộ đầu ra. Thay vào đó, một cơ chế khôi phục mịn hơn có thể được sử dụng, dựa trên microbatching, checkpointing, giao dịch, hoặc các thao tác ghi có tính lũy đẳng.

## Tài liệu tham khảo (References)

[1] Tyler Akidau, Robert Bradshaw, Craig Chambers, et al.: “The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing,” *Proceedings of the VLDB Endowment*, volume 8, number 12, pages 1792-1803, August 2015. doi:10.14778/2824032.2824076

[2] Harold Abelson, Gerald Jay Sussman, and Julie Sussman: *Structure and Interpretation of Computer Programs*, 2nd edition. MIT Press, 1996. ISBN: 978-0-262-51087-5, available online at mitpress.mit.edu

[3] Patrick Th. Eugster, Pascal A. Felber, Rachid Guerraoui, and Anne-Marie Kermarrec: “The Many Faces of Publish/Subscribe,” *ACM Computing Surveys*, volume 35, number 2, pages 114-131, June 2003. doi:10.1145/857076.857078

[4] Joseph M. Hellerstein and Michael Stonebraker: *Readings in Database Systems*, 4th edition. MIT Press, 2005. ISBN: 978-0-262-69314-1, available online at redbook.cs.berkeley.edu

[5] Don Carney, Ugur Cetintemel, Mitch Cherniack, et al.: “Monitoring Streams - A New Class of Data Management Applications,” at *28th International Conference on Very Large Data Bases (VLDB)*, August 2002.

[6] Matthew Sackman: “Pushing Back,” lshift.net, May 5, 2016.

[7] Vicent Marti: “Brubeck, a statsd-Compatible Metrics Aggregator,” githubengineering.com, June 15, 2015.

[8] Seth Lowenberger: “MoldUDP64 Protocol Specification V 1.00,” nasdaqtrader.com, July 2009.

[9] Pieter Hintjens: *ZeroMQ - The Guide*. O’Reilly Media, 2013. ISBN: 978-1-449-33404-8

[10] Ian Malpass: “Measure Anything, Measure Everything,” codeascraft.com, February 15, 2011.

[11] Dieter Plaetinck: “25 Graphite, Grafana and statsd Gotchas,” blog.raintank.io, March 3, 2016.

[12] Jeff Lindsay: “Web Hooks to Revolutionize the Web,” progrium.com, May 3, 2007.

[13] Jim N. Gray: “Queues Are Databases,” Microsoft Research Technical Report MSR-TR-95-56, December 1995.

[14] Mark Hapner, Rich Burridge, Rahul Sharma, et al.: “JSR-343 Java Message Service (JMS) 2.0 Specification,” jms-spec.java.net, March 2013.

[15] Sanjay Aiyagari, Matthew Arrott, Mark Atwell, et al.: “AMQP: Advanced Message Queuing Protocol Specification,” Version 0-9-1, November 2008.

[16] “Google Cloud Pub/Sub: A Google-Scale Messaging Service,” cloud.google.com, 2016.

[17] “Apache Kafka 0.9 Documentation,” kafka.apache.org, November 2015.

[18] Jay Kreps, Neha Narkhede, and Jun Rao: “Kafka: A Distributed Messaging System for Log Processing,” at *6th International Workshop on Networking Meets Databases (NetDB)*, June 2011.

[19] “Amazon Kinesis Streams Developer Guide,” docs.aws.amazon.com, April 2016.

[20] Leigh Stewart and Sijie Guo: “Building DistributedLog: Twitter’s High-Performance Replicated Log Service,” blog.twitter.com, September 16, 2015.

[21] “DistributedLog Documentation,” Twitter, Inc., distributedlog.io, May 2016.

[22] Jay Kreps: “Benchmarking Apache Kafka: 2 Million Writes Per Second (On Three Cheap Machines),” engineering.linkedin.com, April 27, 2014.

[23] Kartik Paramasivam: “How We’re Improving and Advancing Kafka at LinkedIn,” engineering.linkedin.com, September 2, 2015.

[24] Jay Kreps: “The Log: What Every Software Engineer Should Know About Real-Time Data’s Unifying Abstraction,” engineering.linkedin.com, December 16, 2013.

[25] Shirshanka Das, Chavdar Botev, Kapil Surlaker, et al.: “All Aboard the Databus!,” at *3rd ACM Symposium on Cloud Computing (SoCC)*, October 2012.

[26] Yogeshwer Sharma, Philippe Ajoux, Petchean Ang, et al.: “Wormhole: Reliable Pub-Sub to Support Geo-Replicated Internet Services,” at *12th USENIX Symposium on Networked Systems Design and Implementation (NSDI)*, May 2015.

[27] P. P. S. Narayan: “Sherpa Update,” developer.yahoo.com, June 8, .

[28] Martin Kleppmann: “Bottled Water: Real-Time Integration of PostgreSQL and Kafka,” martin.kleppmann.com, April 23, 2015.

[29] Ben Osheroff: “Introducing Maxwell, a mysql-to-kafka Binlog Processor,” developer.zendesk.com, August 20, 2015.

[30] Randall Hauch: “Debezium 0.2.1 Released,” debezium.io, June 10, 2016.

[31] Prem Santosh Udaya Shankar: “Streaming MySQL Tables in Real-Time to Kafka,” engineeringblog.yelp.com, August 1, 2016.

[32] “Mongoriver,” Stripe, Inc., github.com, September 2014.

[33] Dan Harvey: “Change Data Capture with Mongo + Kafka,” at *Hadoop Users Group UK*, August 2015.

[34] “Oracle GoldenGate 12c: Real-Time Access to Real-Time Information,” Oracle White Paper, March 2015.

[35] “Oracle GoldenGate Fundamentals: How Oracle GoldenGate Works,” Oracle Corporation, youtube.com, November 2012.

[36] Slava Akhmechet: “Advancing the Realtime Web,” rethinkdb.com, January 27, 2015.

[37] “Firebase Realtime Database Documentation,” Google, Inc., firebase.google.com, May 2016.

[38] “Apache CouchDB 1.6 Documentation,” docs.couchdb.org, 2014.

[39] Matt DeBergalis: “Meteor 0.7.0: Scalable Database Queries Using MongoDB Oplog Instead of Poll-and-Diff,” info.meteor.com, December 17, 2013.

[40] “Chapter 15. Importing and Exporting Live Data,” *VoltDB 6.4 User Manual*, docs.voltdb.com, June 2016.

[41] Neha Narkhede: “Announcing Kafka Connect: Building Large-Scale Low-Latency Data Pipelines,” confluent.io, February 18, 2016.

[42] Greg Young: “CQRS and Event Sourcing,” at *Code on the Beach*, August 2014.

[43] Martin Fowler: “Event Sourcing,” martinfowler.com, December 12, 2005.

[44] Vaughn Vernon: *Implementing Domain-Driven Design*. Addison-Wesley Professional, 2013. ISBN: 978-0-321-83457-7

[45] H. V. Jagadish, Inderpal Singh Mumick, and Abraham Silberschatz: “View Maintenance Issues for the Chronicle Data Model,” at *14th ACM SIGACT-SIGMOD-SIGART Symposium on Principles of Database Systems (PODS)*, May 1995. doi:10.1145/212433.220201

[46] “Event Store 3.5.0 Documentation,” Event Store LLP, docs.geteventstore.com, February 2016.

[47] Martin Kleppmann: *Making Sense of Stream Processing*. Report, O’Reilly Media, May 2016.

[48] Sander Mak: “Event-Sourced Architectures with Akka,” at *JavaOne*, September 2014.

[49] Julian Hyde: personal communication, June 2016.

[50] Ashish Gupta and Inderpal Singh Mumick: *Materialized Views: Techniques, Implementations, and Applications*. MIT Press, 1999. ISBN: 978-0-262-57122-7

[51] Timothy Griffin and Leonid Libkin: “Incremental Maintenance of Views with Duplicates,” at *ACM International Conference on Management of Data (SIGMOD)*, May 1995. doi:10.1145/223784.223849

[52] Pat Helland: “Immutability Changes Everything,” at *7th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2015.

[53] Martin Kleppmann: “Accounting for Computer Scientists,” martin.kleppmann.com, March 7, 2011.

[54] Pat Helland: “Accountants Don’t Use Erasers,” blogs.msdn.com, June 14, 2007.

[55] Fangjin Yang: “Dogfooding with Druid, Samza, and Kafka: Metametrics at Metamarkets,” metamarkets.com, June 3, 2015.

[56] Gavin Li, Jiangiu Lv, and Hang Qi: “Pistachio: Co-Locate the Data and Compute for Fastest Cloud Compute,” yahoohadoop.tumblr.com, April 13, 2015.

[57] Kartik Paramasivam: “Stream Processing Hard Problems - Part 1: Killing Lambda,” engineering.linkedin.com, June 27, 2016.

[58] Martin Fowler: “CQRS,” martinfowler.com, July 14, 2011.

[59] Greg Young: “CQRS Documents,” cqrs.files.wordpress.com, November 2010.

[60] Baron Schwartz: “Immutability, MVCC, and Garbage Collection,” xaprb.com, December 28, 2013.

[61] Daniel Eloff, Slava Akhmechet, Jay Kreps, et al: “Re: Turning the Database Inside-out with Apache Samza,” Hacker News discussion, news.ycombinator.com, March 4, 2015.

[62] “Datomic Development Resources: Excision,” Cognitect, Inc., docs.datomic.com.

[63] “Fossil Documentation: Deleting Content from Fossil,” fossil-scm.org, 2016.

[64] Jay Kreps: “The irony of distributed systems is that data loss is really easy but deleting data is surprisingly hard,” twitter.com, March 30, 2015.

[65] David C. Luckham: “What’s the Difference Between ESP and CEP?,” complexevents.com, August 1, 2006.

[66] Srinath Perera: “How Is Stream Processing and Complex Event Processing (CEP) Different?,” quora.com, December 3, 2015.

[67] Arvind Arasu, Shivnath Babu, and Jennifer Widom: “The CQL Continuous Query Language: Semantic Foundations and Query Execution,” *The VLDB Journal*, volume 15, number 2, pages 121-142, June 2006. doi:10.1007/s00778-004-0147-z

[68] Julian Hyde: “Data in Flight: How Streaming SQL Technology Can Help Solve the Web 2.0 Data Crunch,” *ACM Queue*, volume 7, number 11, December 2009. doi:10.1145/1661785.1667562

[69] “Esper Reference, Version 5.4.0,” EsperTech, Inc., espertech.com, April 2016.

[70] Zubair Nabi, Eric Bouillet, Andrew Bainbridge, and Chris Thomas: “Of Streams and Storms,” IBM technical report, developer.ibm.com, April 2014.

[71] Milinda Pathirage, Julian Hyde, Yi Pan, and Beth Plale: “SamzaSQL: Scalable Fast Data Management with Streaming SQL,” at *IEEE International Workshop on High-Performance Big Data Computing (HPBDC)*, May 2016. doi:10.1109/IPDPSW.2016.141

[72] Philippe Flajolet, Eric Fusy, Olivier Gandouet, and Frédéric Meunier: “HyperLogLog: The Analysis of a Near-Optimal Cardinality Estimation Algorithm,” at *Conference on Analysis of Algorithms (AofA)*, June 2007.

[73] Jay Kreps: “Questioning the Lambda Architecture,” oreilly.com, July 2, 2014.

[74] Ian Hellström: “An Overview of Apache Streaming Technologies,” databaseline.wordpress.com, March 12, 2016.

[75] Jay Kreps: “Why Local State Is a Fundamental Primitive in Stream Processing,” oreilly.com, July 31, 2014.

[76] Shay Banon: “Percolator,” elastic.co, February 8, 2011.

[77] Alan Woodward and Martin Kleppmann: “Real-Time Full-Text Search with Luwak and Samza,” martin.kleppmann.com, April 13, 2015.

[78] “Apache Storm 1.0.1 Documentation,” storm.apache.org, May 2016.

[79] Tyler Akidau: “The World Beyond Batch: Streaming 102,” oreilly.com, January 20, 2016.

[80] Stephan Ewen: “Streaming Analytics with Apache Flink,” at *Kafka Summit*, April 2016.

[81] Tyler Akidau, Alex Balikov, Kaya Bekiroglu, et al.: “MillWheel: Fault-Tolerant Stream Processing at Internet Scale,” at *39th International Conference on Very Large Data Bases (VLDB)*, August 2013.

[82] Alex Dean: “Improving Snowplow’s Understanding of Time,” snowplowanalytics.com, September 15, 2015.

[83] “Windowing (Azure Stream Analytics),” Microsoft Azure Reference, msdn.microsoft.com, April 2016.

[84] “State Management,” *Apache Samza 0.10 Documentation*, samza.apache.org, December 2015.

[85] Rajagopal Ananthanarayanan, Venkatesh Basker, Sumit Das, et al.: “Photon: Fault-Tolerant and Scalable Joining of Continuous Data Streams,” at *ACM International Conference on Management of Data (SIGMOD)*, June 2013. doi:10.1145/2463676.2465272

[86] Martin Kleppmann: “Samza Newsfeed Demo,” github.com, September 2014.

[87] Ben Kirwin: “Doing the Impossible: Exactly-Once Messaging Patterns in Kafka,” ben.kirw.in, November 28, 2014.

[88] Pat Helland: “Data on the Outside Versus Data on the Inside,” at *2nd Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2005.

[89] Ralph Kimball and Margy Ross: *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling*, 3rd edition. John Wiley & Sons, 2013. ISBN: 978-1-118-53080-1

[90] Viktor Klang: “I’m coining the phrase ‘effectively-once’ for message processing with at-least-once + idempotent operations,” twitter.com, October 20, 2016.

[91] Matei Zaharia, Tathagata Das, Haoyuan Li, et al.: “Discretized Streams: An Efficient and Fault-Tolerant Model for Stream Processing on Large Clusters,” at *4th USENIX Conference in Hot Topics in Cloud Computing (HotCloud)*, June 2012.

[92] Kostas Tzoumas, Stephan Ewen, and Robert Metzger: “High-Throughput, Low-Latency, and Exactly-Once Stream Processing with Apache Flink,” data-artisans.com, August 5, 2015.

[93] Paris Carbone, Gyula Fora, Stephan Ewen, et al.: “Lightweight Asynchronous Snapshots for Distributed Dataflows,” arXiv:1506.08603 [cs.DC], June 29, 2015.

[94] Ryan Betts and John Hugg: *Fast Data: Smart and at Scale*. Report, O’Reilly Media, October 2015.

[95] Flavio Junqueira: “Making Sense of Exactly-Once Semantics,” at *Strata+Hadoop World London*, June 2016.

[96] Jason Gustafson, Flavio Junqueira, Apurva Mehta, Sriram Subramanian, and Guozhang Wang: “KIP-98 - Exactly Once Delivery and Transactional Messaging,” cwiki.apache.org, November 2016.

[97] Pat Helland: “Idempotence Is Not a Medical Condition,” *Communications of the ACM*, volume 55, number 5, page 56, May 2012. doi:10.1145/2160718.2160734

[98] Jay Kreps: “Re: Trying to Achieve Deterministic Behavior on Recovery/Rewind,” email to samza-dev mailing list, September 9, 2014.

[99] E. N. (Mootaz) Elnozahy, Lorenzo Alvisi, Yi-Min Wang, and David B. Johnson: “A Survey of Rollback-Recovery Protocols in Message-Passing Systems,” *ACM Computing Surveys*, volume 34, number 3, pages 375-408, September 2002. doi:10.1145/568522.568525

[100] Adam Warski: “Kafka Streams - How Does It Fit the Stream Processing Landscape?,” softwaremill.com, June 1, 2016.
