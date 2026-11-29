# Chương 4: Mã hóa và Tiến hóa

> *"Mọi thứ đều thay đổi và không có gì đứng yên."*
> — Heraclitus xứ Ephesus, được Plato trích dẫn trong *Cratylus* (năm 360 TCN)

Các ứng dụng chắc chắn sẽ thay đổi theo thời gian. Các tính năng mới được thêm vào hoặc chỉnh sửa khi có sản phẩm mới ra mắt, khi chúng ta hiểu rõ hơn về yêu cầu của người dùng, hoặc khi bối cảnh kinh doanh thay đổi. Ở Chương 1, chúng ta đã giới thiệu ý tưởng về *khả năng tiến hóa (evolvability)*: chúng ta nên hướng tới việc xây dựng các hệ thống giúp việc thích ứng với sự thay đổi trở nên dễ dàng (xem mục "Evolvability: Making Change Easy" ở trang 21).

Trong hầu hết các trường hợp, một thay đổi đối với tính năng của ứng dụng cũng đòi hỏi sự thay đổi đối với dữ liệu mà ứng dụng đó lưu trữ: có thể cần thu thập một trường dữ liệu hoặc loại bản ghi mới, hoặc dữ liệu hiện có cần được trình bày theo một cách mới. Các mô hình dữ liệu mà chúng ta đã thảo luận ở Chương 2 có những cách khác nhau để đối phó với sự thay đổi như vậy. Cơ sở dữ liệu quan hệ nhìn chung giả định rằng toàn bộ dữ liệu trong cơ sở dữ liệu đều tuân theo một *lược đồ (schema)* duy nhất: mặc dù lược đồ đó có thể được thay đổi (thông qua quá trình di trú lược đồ - *schema migrations*, tức các câu lệnh `ALTER`), nhưng tại bất kỳ thời điểm nào cũng chỉ có chính xác một lược đồ có hiệu lực. Ngược lại, các cơ sở dữ liệu *schema-on-read* ("không lược đồ" - *schemaless*) không ép buộc một lược đồ cố định, vì vậy cơ sở dữ liệu có thể chứa lẫn lộn các định dạng dữ liệu cũ hơn và mới hơn được ghi vào những thời điểm khác nhau (xem mục "Schema flexibility in the document model" ở trang 39).

Khi định dạng dữ liệu hoặc lược đồ thay đổi, một thay đổi tương ứng trong mã nguồn ứng dụng thường cũng cần diễn ra (ví dụ: bạn thêm một trường mới vào bản ghi, và mã ứng dụng bắt đầu đọc và ghi trường đó). Tuy nhiên, trong một ứng dụng lớn, các thay đổi về mã nguồn thường không thể diễn ra tức thì:

- Đối với các ứng dụng phía máy chủ (server-side), bạn có thể muốn thực hiện *nâng cấp cuốn chiếu (rolling upgrade)* — còn gọi là triển khai theo giai đoạn (*staged rollout*) — tức là triển khai phiên bản mới lên một vài nút mạng (node) tại một thời điểm, kiểm tra xem phiên bản mới có chạy trơn tru không, rồi mới triển khai dần sang tất cả các node còn lại. Cách này cho phép triển khai phiên bản mới mà không gây gián đoạn dịch vụ (downtime), từ đó khuyến khích phát hành thường xuyên hơn và nâng cao khả năng tiến hóa.
- Đối với các ứng dụng phía máy khách (client-side), bạn phụ thuộc vào người dùng, những người có thể sẽ không cài đặt bản cập nhật ngay trong một khoảng thời gian.

Điều này có nghĩa là các phiên bản mã cũ và mới, cũng như các định dạng dữ liệu cũ và mới, có khả năng cùng tồn tại trong hệ thống tại một thời điểm. Để hệ thống tiếp tục vận hành trơn tru, chúng ta cần duy trì tính tương thích theo cả hai chiều:

- **Tương thích ngược (Backward compatibility):** Mã mới hơn có thể đọc được dữ liệu được ghi bởi mã cũ hơn.
- **Tương thích xuôi (Forward compatibility):** Mã cũ hơn có thể đọc được dữ liệu được ghi bởi mã mới hơn.

Tương thích ngược thường không khó để đạt được: với tư cách là tác giả của mã mới hơn, bạn biết định dạng dữ liệu do mã cũ ghi ra, nên bạn có thể xử lý nó một cách tường minh (nếu cần, chỉ đơn giản là giữ lại đoạn mã cũ để đọc dữ liệu cũ). Tương thích xuôi có thể phức tạp hơn, vì nó đòi hỏi mã cũ phải biết cách bỏ qua những phần bổ sung do phiên bản mã mới hơn tạo ra.

Trong chương này, chúng ta sẽ xem xét một số định dạng dùng để mã hóa dữ liệu, bao gồm JSON, XML, Protocol Buffers, Thrift và Avro. Cụ thể, chúng ta sẽ tìm hiểu cách chúng xử lý các thay đổi lược đồ và cách chúng hỗ trợ các hệ thống nơi dữ liệu và mã cũ và mới cần cùng tồn tại. Sau đó, chúng ta sẽ thảo luận về cách các định dạng này được sử dụng cho việc lưu trữ dữ liệu và giao tiếp: trong các dịch vụ web, Representational State Transfer (REST) và lời gọi thủ tục từ xa (RPC), cũng như các hệ thống truyền thông điệp bất đồng bộ như actor và hàng đợi thông điệp (message queues).

## Các định dạng mã hóa dữ liệu

Các chương trình máy tính thường làm việc với dữ liệu ở (ít nhất) hai dạng biểu diễn khác nhau:

1. Trong bộ nhớ (in memory), dữ liệu được lưu giữ trong các đối tượng (objects), struct, danh sách (lists), mảng (arrays), bảng băm (hash tables), cây (trees), v.v. Các cấu trúc dữ liệu này được tối ưu hóa để CPU truy cập và thao tác hiệu quả (thường sử dụng con trỏ).
2. Khi bạn muốn ghi dữ liệu ra tệp hoặc gửi qua mạng, bạn phải mã hóa nó thành một chuỗi byte tự chứa (ví dụ: một tài liệu JSON). Vì con trỏ sẽ không có ý nghĩa gì đối với bất kỳ tiến trình (process) nào khác, dạng biểu diễn chuỗi byte này trông khá khác biệt so với các cấu trúc dữ liệu thường dùng trong bộ nhớ.[^i]

Do đó, chúng ta cần một hình thức chuyển đổi qua lại giữa hai dạng biểu diễn này. Quá trình chuyển đổi từ dạng biểu diễn trong bộ nhớ sang chuỗi byte được gọi là *mã hóa (encoding)* — còn được biết đến là *tuần tự hóa (serialization)* hoặc *marshalling* — và quá trình ngược lại được gọi là *giải mã (decoding)* — hay *phân tích cú pháp (parsing)*, *giải tuần tự hóa (deserialization)*, *unmarshalling*.[^ii]

> **Xung đột thuật ngữ**
>
> Thật không may, thuật ngữ *serialization* cũng được dùng trong ngữ cảnh của giao dịch (transactions, xem Chương 7) với một ý nghĩa hoàn toàn khác. Để tránh làm quá tải ý nghĩa của từ này, chúng tôi sẽ thống nhất dùng từ *mã hóa (encoding)* trong cuốn sách này, dù *serialization* có lẽ là thuật ngữ phổ biến hơn.

Vì đây là một bài toán rất phổ biến, có vô số thư viện và định dạng mã hóa khác nhau để lựa chọn. Hãy cùng điểm qua một lượt.

### Các định dạng đặc thù theo ngôn ngữ

Nhiều ngôn ngữ lập trình đi kèm với hỗ trợ tích hợp sẵn để mã hóa các đối tượng trong bộ nhớ thành chuỗi byte. Ví dụ: Java có `java.io.Serializable` [1], Ruby có `Marshal` [2], Python có `pickle` [3], v.v. Nhiều thư viện bên thứ ba cũng tồn tại, chẳng hạn như Kryo cho Java [4].

Những thư viện mã hóa này rất tiện lợi vì chúng cho phép lưu và khôi phục các đối tượng trong bộ nhớ với lượng mã viết thêm tối thiểu. Tuy nhiên, chúng cũng tồn tại một số vấn đề sâu sắc:

- Cách mã hóa thường gắn chặt với một ngôn ngữ lập trình cụ thể, khiến việc đọc dữ liệu từ một ngôn ngữ khác trở nên rất khó khăn. Nếu bạn lưu trữ hoặc truyền tải dữ liệu bằng định dạng mã hóa như vậy, bạn đang tự trói buộc mình vào ngôn ngữ lập trình hiện tại trong một thời gian rất dài, và tự đóng cửa khả năng tích hợp hệ thống của mình với các tổ chức khác (những nơi có thể dùng ngôn ngữ khác).
- Để khôi phục dữ liệu vào đúng các kiểu đối tượng ban đầu, quá trình giải mã cần có khả năng khởi tạo các lớp (class) tùy ý. Đây thường xuyên là nguồn cơn của các lỗ hổng bảo mật [5]: nếu kẻ tấn công có thể khiến ứng dụng của bạn giải mã một chuỗi byte tùy ý, họ có thể khởi tạo các lớp tùy ý, từ đó thường cho phép họ làm những việc khủng khiếp như thực thi mã tùy ý từ xa [6, 7].
- Việc đánh phiên bản (versioning) dữ liệu thường chỉ là thứ nghĩ đến sau cùng trong các thư viện này: vì chúng được thiết kế để mã hóa dữ liệu nhanh và dễ dàng, chúng thường bỏ qua các bài toán rắc rối về tương thích xuôi và tương thích ngược.
- Hiệu năng (thời gian CPU tiêu tốn để mã hóa hoặc giải mã, và kích thước của cấu trúc sau khi mã hóa) cũng thường bị xem nhẹ. Chẳng hạn, cơ chế serialization tích hợp sẵn của Java nổi tiếng vì hiệu năng kém và kích thước mã hóa phình to [8].

Vì những lý do này, việc sử dụng cơ chế mã hóa tích hợp sẵn của ngôn ngữ lập trình cho bất kỳ mục đích nào ngoài việc lưu trữ tạm thời ngắn hạn nhìn chung là một ý tưởng tồi.

### JSON, XML và các biến thể nhị phân

Chuyển sang các định dạng mã hóa chuẩn hóa có thể được ghi và đọc bởi nhiều ngôn ngữ lập trình, JSON và XML là những ứng cử viên hiển nhiên nhất. Chúng được biết đến rộng rãi, hỗ trợ rộng rãi, và cũng bị ghét bỏ rộng rãi không kém. XML thường bị chỉ trích là quá dài dòng và phức tạp một cách không cần thiết [9]. Sự phổ biến của JSON chủ yếu đến từ việc nó được hỗ trợ sẵn trong các trình duyệt web (nhờ là một tập con của JavaScript) và sự đơn giản tương đối so với XML. CSV là một định dạng độc lập ngôn ngữ phổ biến khác, dù ít mạnh mẽ hơn.

JSON, XML và CSV là các định dạng văn bản (textual formats), và do đó ở mức độ nào đó con người có thể đọc được (dù cú pháp của chúng là chủ đề tranh cãi bất tận). Bên cạnh các vấn đề bề nổi về cú pháp, chúng còn có một số vấn đề tinh vi hơn:

- Có rất nhiều sự mơ hồ xung quanh việc mã hóa số. Trong XML và CSV, bạn không thể phân biệt giữa một con số và một chuỗi tình cờ chỉ gồm các chữ số (trừ khi tham chiếu đến một lược đồ bên ngoài). JSON phân biệt được chuỗi và số, nhưng không phân biệt được số nguyên (integers) và số thực dấu phẩy động (floating-point numbers), và cũng không chỉ định độ chính xác. Đây là một vấn đề khi làm việc với các số lớn; ví dụ, các số nguyên lớn hơn $2^{53}$ không thể được biểu diễn chính xác trong một số thực dấu phẩy động độ chính xác kép chuẩn IEEE 754, vì vậy những con số như vậy sẽ bị sai lệch khi được phân tích cú pháp trong một ngôn ngữ dùng số dấu phẩy động (như JavaScript). Một ví dụ về các số lớn hơn $2^{53}$ xuất hiện trên Twitter, vốn sử dụng số 64-bit để định danh mỗi tweet. Chuỗi JSON trả về từ API của Twitter bao gồm ID của tweet tới hai lần: một lần dưới dạng số JSON và một lần dưới dạng chuỗi thập phân, để lách qua việc các con số này không được phân tích đúng bởi các ứng dụng JavaScript [10].
- JSON và XML hỗ trợ tốt các chuỗi ký tự Unicode (tức văn bản con người đọc được), nhưng chúng không hỗ trợ chuỗi nhị phân (binary strings — chuỗi các byte không có mã hóa ký tự). Chuỗi nhị phân là một tính năng hữu ích, nên mọi người lách giới hạn này bằng cách mã hóa dữ liệu nhị phân thành văn bản bằng Base64. Sau đó lược đồ được dùng để chỉ ra rằng giá trị này cần được hiểu là dữ liệu mã hóa Base64. Cách này chạy được, nhưng hơi chắp vá và làm tăng kích thước dữ liệu lên 33%.
- Có hỗ trợ lược đồ tùy chọn cho cả XML [11] và JSON [12]. Các ngôn ngữ lược đồ này khá mạnh mẽ, và do đó khá phức tạp để học và triển khai. Việc sử dụng lược đồ XML khá phổ biến, nhưng nhiều công cụ dựa trên JSON lại chẳng buồn dùng lược đồ. Vì việc diễn giải đúng dữ liệu (như số và chuỗi nhị phân) phụ thuộc vào thông tin trong lược đồ, các ứng dụng không dùng lược đồ XML/JSON có thể phải viết cứng (hardcode) logic mã hóa/giải mã tương ứng vào mã nguồn.
- CSV không có bất kỳ lược đồ nào, vì vậy ứng dụng phải tự định nghĩa ý nghĩa của từng hàng và cột. Nếu một thay đổi của ứng dụng thêm vào một hàng hoặc cột mới, bạn phải tự xử lý thay đổi đó bằng tay. CSV cũng là một định dạng khá mập mờ (chuyện gì xảy ra nếu một giá trị chứa dấu phẩy hoặc ký tự xuống dòng?). Mặc dù các quy tắc thoát ký tự (escaping rules) của nó đã được đặc tả chính thức [13], không phải bộ phân tích cú pháp (parser) nào cũng triển khai chúng đúng chuẩn.

Bất chấp những khiếm khuyết này, JSON, XML và CSV vẫn đủ tốt cho nhiều mục đích. Nhiều khả năng chúng sẽ tiếp tục phổ biến, đặc biệt với vai trò là định dạng trao đổi dữ liệu (tức dùng để gửi dữ liệu từ tổ chức này sang tổ chức khác). Trong những tình huống này, miễn là các bên đồng thuận được với nhau về định dạng, thì việc định dạng đó có đẹp hay hiệu quả hay không thường không quá quan trọng. Sự khó khăn trong việc khiến các tổ chức khác nhau đi đến thống nhất về bất cứ điều gì thường lấn át hầu hết các mối bận tâm khác.

#### Mã hóa nhị phân

Đối với dữ liệu chỉ sử dụng nội bộ trong tổ chức của bạn, áp lực phải dùng một định dạng mẫu số chung thấp nhất sẽ ít hơn. Ví dụ, bạn có thể chọn một định dạng gọn nhẹ hơn hoặc phân tích cú pháp nhanh hơn. Với một tập dữ liệu nhỏ, lợi ích đạt được là không đáng kể, nhưng một khi dữ liệu của bạn lên tới hàng terabyte, lựa chọn định dạng dữ liệu có thể tạo ra tác động rất lớn.

JSON ít dài dòng hơn XML, nhưng cả hai vẫn tốn rất nhiều dung lượng so với các định dạng nhị phân. Nhận xét này đã dẫn đến sự ra đời của hàng loạt định dạng mã hóa nhị phân cho JSON (như MessagePack, BSON, BJSON, UBJSON, BISON và Smile) và cho XML (chẳng hạn WBXML và Fast Infoset). Những định dạng này đã được áp dụng trong nhiều thị trường ngách khác nhau, nhưng không định dạng nào đạt được độ phổ biến rộng rãi như phiên bản văn bản của JSON và XML.

Một số định dạng này mở rộng tập hợp các kiểu dữ liệu (ví dụ: phân biệt số nguyên và số thực dấu phẩy động, hoặc bổ sung hỗ trợ chuỗi nhị phân), nhưng ngoài ra chúng giữ nguyên mô hình dữ liệu của JSON/XML. Đặc biệt, vì không quy định một lược đồ trước, chúng cần phải đưa toàn bộ tên trường (field names) của đối tượng vào bên trong dữ liệu đã mã hóa. Nghĩa là, trong một bản mã hóa nhị phân của tài liệu JSON ở Ví dụ 4-1, chúng vẫn sẽ phải nhúng các chuỗi `userName`, `favoriteNumber` và `interests` vào đâu đó trong dữ liệu.

*Ví dụ 4-1. Bản ghi mẫu mà chúng ta sẽ mã hóa bằng nhiều định dạng nhị phân khác nhau trong chương này*

> `{`
> `    "userName": "Martin",`
> `    "favoriteNumber": 1337,`
> `    "interests": ["daydreaming", "hacking"]`
> `}`

Hãy xem xét một ví dụ về MessagePack, một định dạng mã hóa nhị phân cho JSON. Hình 4-1 cho thấy chuỗi byte mà bạn thu được nếu mã hóa tài liệu JSON trong Ví dụ 4-1 bằng MessagePack [14]. Vài byte đầu tiên có ý nghĩa như sau:

1. Byte đầu tiên, `0x83`, chỉ ra rằng phần theo sau là một đối tượng (4 bit cao = `0x80`) với ba trường (4 bit thấp = `0x03`). (Trong trường hợp bạn thắc mắc chuyện gì xảy ra nếu một đối tượng có hơn 15 trường khiến số lượng trường không vừa trong 4 bit: khi đó nó sẽ nhận một mã chỉ báo kiểu khác, và số lượng trường sẽ được mã hóa trong hai hoặc bốn byte.)
2. Byte thứ hai, `0xa8`, chỉ ra rằng phần theo sau là một chuỗi (4 bit cao = `0xa0`) có độ dài tám byte (4 bit thấp = `0x08`).
3. Tám byte tiếp theo là tên trường `userName` dưới dạng mã ASCII. Vì độ dài đã được chỉ định trước đó, không cần bất kỳ ký tự đánh dấu nào để báo hiệu nơi chuỗi kết thúc (hay bất kỳ quy tắc thoát ký tự nào).
4. Bảy byte tiếp theo mã hóa giá trị chuỗi gồm sáu ký tự `Martin` với tiền tố `0xa6`, và cứ thế tiếp tục.

Bản mã hóa nhị phân này dài 66 byte, chỉ ít hơn một chút so với 81 byte của bản mã hóa JSON dạng văn bản (đã loại bỏ khoảng trắng). Tất cả các bản mã hóa nhị phân của JSON đều tương tự như vậy về mặt này. Không rõ liệu mức giảm dung lượng nhỏ nhoi như vậy (và có lẽ là một chút tăng tốc khi phân tích cú pháp) có đáng để đánh đổi lấy việc mất đi khả năng con người đọc trực tiếp được hay không. Trong các phần tiếp theo, chúng ta sẽ thấy cách làm tốt hơn nhiều, và mã hóa cùng bản ghi này chỉ trong 32 byte.

> **MessagePack**
>
> **Chuỗi byte (66 byte):**
> `83 a8 75 73 65 72 4e 61 6d 65 a6 4d 61 72 74 69 6e ae 66 61 76 6f 72 69 74 65 4e 75 6d 62 65 72 cd 05 39 a9 69 6e 74 65 72 65 73 74 73 92 ab 64 61 79 64 72 65 61 6d 69 6e 67 a7 68 61 63 6b 69 6e 67`
>
> **Phân rã chi tiết:**
> - `83`: đối tượng (3 mục)
> - `a8` + `75 73 65 72 4e 61 6d 65`: chuỗi (độ dài 8) `"userName"`
> - `a6` + `4d 61 72 74 69 6e`: chuỗi (độ dài 6) `"Martin"`
> - `ae` + `66 61 76 6f 72 69 74 65 4e 75 6d 62 65 72`: chuỗi (độ dài 14) `"favoriteNumber"`
> - `cd 05 39`: `uint16` giá trị `1337`
> - `a9` + `69 6e 74 65 72 65 73 74 73`: chuỗi (độ dài 9) `"interests"`
> - `92`: mảng (2 phần tử)
> - `ab` + `64 61 79 64 72 65 61 6d 69 6e 67`: chuỗi (độ dài 11) `"daydreaming"`
> - `a7` + `68 61 63 6b 69 6e 67`: chuỗi (độ dài 7) `"hacking"`
>
![Hình 4-1](images/fig_4_1.png)

> *Hình 4-1. Bản ghi mẫu (Ví dụ 4-1) được mã hóa bằng MessagePack.*

### Thrift và Protocol Buffers

Apache Thrift [15] và Protocol Buffers (protobuf) [16] là các thư viện mã hóa nhị phân dựa trên cùng một nguyên lý. Protocol Buffers ban đầu được phát triển tại Google, Thrift ban đầu được phát triển tại Facebook, và cả hai đều được mở mã nguồn vào năm 2007–2008 [17].

Cả Thrift và Protocol Buffers đều yêu cầu một lược đồ cho bất kỳ dữ liệu nào được mã hóa. Để mã hóa dữ liệu trong Ví dụ 4-1 bằng Thrift, bạn sẽ mô tả lược đồ trong ngôn ngữ định nghĩa giao diện (IDL - *interface definition language*) của Thrift như sau:

> `struct Person {`
> `    1: required string userName,`
> `    2: optional i64 favoriteNumber,`
> `    3: optional list<string> interests`
> `}`

Định nghĩa lược đồ tương đương cho Protocol Buffers trông rất giống:

> `message Person {`
> `    required string user_name = 1;`
> `    optional int64 favorite_number = 2;`
> `    repeated string interests = 3;`
> `}`

Cả Thrift và Protocol Buffers đều đi kèm với một công cụ sinh mã nguồn (code generation tool), nhận vào một định nghĩa lược đồ như trên và tạo ra các lớp (classes) triển khai lược đồ đó trong nhiều ngôn ngữ lập trình khác nhau [18]. Mã ứng dụng của bạn có thể gọi đoạn mã được sinh ra này để mã hóa hoặc giải mã các bản ghi theo lược đồ.

Dữ liệu được mã hóa bằng lược đồ này trông như thế nào? Hơi khó hiểu một chút là Thrift có tới hai định dạng mã hóa nhị phân khác nhau,[^iii] lần lượt được gọi là `BinaryProtocol` và `CompactProtocol`. Hãy xem `BinaryProtocol` trước. Việc mã hóa Ví dụ 4-1 theo định dạng đó tốn 59 byte, như minh họa ở Hình 4-2 [19].

> **Thrift BinaryProtocol**
>
> **Chuỗi byte (59 byte):**
> `0b 00 01 00 00 00 06 4d 61 72 74 69 6e 0a 00 02 00 00 00 00 00 00 05 39 0f 00 03 0b 00 00 00 02 00 00 00 0b 64 61 79 64 72 65 61 6d 69 6e 67 00 00 00 07 68 61 63 6b 69 6e 67 00`
>
> **Phân rã chi tiết:**
> - `0b`: kiểu 11 (`string`), `00 01`: thẻ trường (field tag) = `1`, `00 00 00 06`: độ dài `6`, `4d 61 72 74 69 6e`: `"Martin"`
> - `0a`: kiểu 10 (`i64`), `00 02`: thẻ trường = `2`, `00 00 00 00 00 00 05 39`: `1337`
> - `0f`: kiểu 15 (`list`), `00 03`: thẻ trường = `3`, `0b`: kiểu phần tử 11 (`string`), `00 00 00 02`: `2` phần tử trong danh sách
>   - `00 00 00 0b`: độ dài `11`, `64 61 79 64 72 65 61 6d 69 6e 67`: `"daydreaming"`
>   - `00 00 00 07`: độ dài `7`, `68 61 63 6b 69 6e 67`: `"hacking"`
> - `00`: kết thúc `struct`
>
![Hình 4-2](images/fig_4_2.png)

> *Hình 4-2. Bản ghi mẫu được mã hóa bằng BinaryProtocol của Thrift.*

Tương tự như Hình 4-1, mỗi trường đều có một chú thích kiểu dữ liệu (để chỉ ra nó là chuỗi, số nguyên, danh sách, v.v.) và ở những nơi cần thiết là chỉ báo độ dài (độ dài của chuỗi, số phần tử trong danh sách). Các chuỗi xuất hiện trong dữ liệu (`"Martin"`, `"daydreaming"`, `"hacking"`) cũng được mã hóa dưới dạng ASCII (hoặc đúng hơn là UTF-8), giống như trước.

Điểm khác biệt lớn so với Hình 4-1 là không hề có tên trường (`userName`, `favoriteNumber`, `interests`). Thay vào đó, dữ liệu mã hóa chứa các *thẻ trường (field tags)*, là các con số (`1`, `2` và `3`). Đó chính là các con số xuất hiện trong định nghĩa lược đồ. Thẻ trường giống như bí danh cho các trường — chúng là cách viết gọn nhẹ để chỉ ra ta đang nói đến trường nào mà không cần phải đánh vần đầy đủ tên trường.

Định dạng mã hóa `CompactProtocol` của Thrift tương đương về mặt ngữ nghĩa với `BinaryProtocol`, nhưng như bạn có thể thấy ở Hình 4-3, nó nén cùng lượng thông tin đó vào chỉ 34 byte. Nó làm được điều này bằng cách đóng gói kiểu trường và số thẻ vào cùng một byte, và bằng cách sử dụng số nguyên độ dài khả biến (variable-length integers). Thay vì dùng trọn 8 byte cho con số `1337`, nó được mã hóa trong 2 byte, với bit cao nhất của mỗi byte dùng để báo hiệu xem còn byte nào nữa theo sau hay không. Điều này có nghĩa là các số từ -64 đến 63 được mã hóa trong 1 byte, các số từ -8192 đến 8191 được mã hóa trong 2 byte, v.v. Các số lớn hơn sẽ dùng nhiều byte hơn.

> **Thrift CompactProtocol**
>
> **Chuỗi byte (34 byte):**
> `18 06 4d 61 72 74 69 6e 16 f2 14 19 28 0b 64 61 79 64 72 65 61 6d 69 6e 67 07 68 61 63 6b 69 6e 67 00`
>
> **Phân rã chi tiết:**
> - `18` (`0001 1000`): thẻ trường = `1`, kiểu `8` (`string`); `06`: độ dài `6`; `4d 61 72 74 69 6e`: `"Martin"`
> - `16` (`0001 0110`): thẻ trường `+= 1`, kiểu `6` (`i64`); `f2 14` (`11110010 00010100` -> bỏ bit tiếp tục + dấu: `1337`)
> - `19` (`0001 1001`): thẻ trường `+= 1`, kiểu `9` (`list`); `28`: `2` phần tử, kiểu phần tử `8` (`string`)
>   - `0b`: độ dài `11`, `64 61 79 64 72 65 61 6d 69 6e 67`: `"daydreaming"`
>   - `07`: độ dài `7`, `68 61 63 6b 69 6e 67`: `"hacking"`
> - `00`: kết thúc `struct`
>
![Hình 4-3](images/fig_4_3.png)

> *Hình 4-3. Bản ghi mẫu được mã hóa bằng CompactProtocol của Thrift.*

Cuối cùng, Protocol Buffers (vốn chỉ có một định dạng mã hóa nhị phân duy nhất) mã hóa cùng dữ liệu đó như minh họa ở Hình 4-4. Nó thực hiện việc đóng gói bit hơi khác một chút, nhưng nhìn chung rất giống với `CompactProtocol` của Thrift. Protocol Buffers gói gọn cùng bản ghi đó trong 33 byte.

> **Protocol Buffers**
>
> **Chuỗi byte (33 byte):**
> `0a 06 4d 61 72 74 69 6e 10 b9 0a 1a 0b 64 61 79 64 72 65 61 6d 69 6e 67 1a 07 68 61 63 6b 69 6e 67`
>
> **Phân rã chi tiết:**
> - `0a` (`00001 010`): thẻ trường = `1`, kiểu `2` (`string`); `06`: độ dài `6`; `4d 61 72 74 69 6e`: `"Martin"`
> - `10` (`00010 000`): thẻ trường = `2`, kiểu `0` (`varint`); `b9 0a` (`10111001 00001010` -> `1337`)
> - `1a` (`00011 010`): thẻ trường = `3`, kiểu `2` (`string`); `0b`: độ dài `11`; `64 61 79 64 72 65 61 6d 69 6e 67`: `"daydreaming"`
> - `1a` (`00011 010`): thẻ trường = `3`, kiểu `2` (`string`); `07`: độ dài `7`; `68 61 63 6b 69 6e 67`: `"hacking"`
>
![Hình 4-4](images/fig_4_4.png)

> *Hình 4-4. Bản ghi mẫu được mã hóa bằng Protocol Buffers.*

Một chi tiết cần lưu ý: trong các lược đồ nêu trên, mỗi trường đều được đánh dấu là `required` hoặc `optional`, nhưng điều này hoàn toàn không tạo ra sự khác biệt nào đối với cách trường đó được mã hóa (không có gì trong dữ liệu nhị phân cho biết một trường có phải là `required` hay không). Sự khác biệt đơn thuần là `required` bật một bước kiểm tra lúc chạy (runtime check) sẽ báo lỗi nếu trường đó chưa được gán giá trị, điều này có thể hữu ích để bắt lỗi lập trình.

#### Thẻ trường và tiến hóa lược đồ

Trước đó chúng ta đã nói rằng các lược đồ chắc chắn cần phải thay đổi theo thời gian. Chúng ta gọi đây là *tiến hóa lược đồ (schema evolution)*. Thrift và Protocol Buffers xử lý các thay đổi lược đồ như thế nào trong khi vẫn giữ được khả năng tương thích ngược và tương thích xuôi?

Như bạn có thể thấy từ các ví dụ, một bản ghi đã mã hóa đơn giản là sự ghép nối liên tiếp của các trường đã mã hóa của nó. Mỗi trường được định danh bởi số thẻ của nó (các số `1`, `2`, `3` trong lược đồ mẫu) và được chú thích kèm một kiểu dữ liệu (ví dụ: chuỗi hoặc số nguyên). Nếu một giá trị trường không được thiết lập, nó đơn giản được bỏ qua khỏi bản ghi đã mã hóa.

Từ đây, bạn có thể thấy rằng các thẻ trường đóng vai trò sống còn đối với ý nghĩa của dữ liệu đã mã hóa. Bạn có thể thay đổi *tên* của một trường trong lược đồ, vì dữ liệu đã mã hóa không bao giờ tham chiếu đến tên trường, nhưng bạn *không thể* thay đổi thẻ của một trường, vì làm vậy sẽ khiến toàn bộ dữ liệu đã mã hóa trước đó trở nên vô hiệu.

Bạn có thể thêm các trường mới vào lược đồ, miễn là bạn cấp cho mỗi trường một số thẻ mới. Nếu mã cũ (vốn không biết về các số thẻ mới bạn vừa thêm) cố gắng đọc dữ liệu được ghi bởi mã mới — bao gồm một trường mới với số thẻ mà nó không nhận ra — nó đơn giản có thể bỏ qua trường đó. Chú thích kiểu dữ liệu cho phép bộ phân tích cú pháp xác định cần phải nhảy qua bao nhiêu byte. Điều này duy trì **tính tương thích xuôi**: mã cũ có thể đọc các bản ghi được ghi bởi mã mới.

Còn **tính tương thích ngược** thì sao? Miễn là mỗi trường có một số thẻ duy nhất, mã mới luôn có thể đọc được dữ liệu cũ, bởi vì các số thẻ vẫn giữ nguyên ý nghĩa cũ. Chi tiết duy nhất cần lưu ý là nếu bạn thêm một trường mới, bạn không thể đặt nó là `required`. Nếu bạn thêm một trường và đặt là `required`, bước kiểm tra đó sẽ thất bại khi mã mới đọc dữ liệu được ghi bởi mã cũ, vì mã cũ chưa hề ghi trường mới mà bạn vừa thêm. Do đó, để duy trì tương thích ngược, mọi trường bạn thêm vào sau lần triển khai lược đồ ban đầu đều phải là `optional` hoặc có một giá trị mặc định.

Việc xóa một trường cũng giống như thêm một trường, với các mối lo ngại về tương thích ngược và tương thích xuôi đảo ngược lại. Điều đó có nghĩa là bạn chỉ có thể xóa một trường đang là `optional` (không bao giờ được xóa một trường `required`), và bạn không bao giờ được dùng lại cùng một số thẻ đó nữa (vì bạn có thể vẫn còn dữ liệu được ghi ở đâu đó có chứa số thẻ cũ, và trường đó phải bị mã mới bỏ qua).

#### Kiểu dữ liệu và tiến hóa lược đồ

Còn việc thay đổi kiểu dữ liệu của một trường thì sao? Điều đó có thể thực hiện được — hãy kiểm tra tài liệu hướng dẫn để biết chi tiết — nhưng có rủi ro là giá trị sẽ bị mất độ chính xác hoặc bị cắt xén (truncated). Ví dụ: giả sử bạn đổi một số nguyên 32-bit thành số nguyên 64-bit. Mã mới có thể dễ dàng đọc dữ liệu được ghi bởi mã cũ, vì bộ phân tích cú pháp có thể điền các bit còn thiếu bằng số 0. Tuy nhiên, nếu mã cũ đọc dữ liệu được ghi bởi mã mới, mã cũ vẫn đang dùng biến 32-bit để chứa giá trị. Nếu giá trị 64-bit được giải mã không vừa trong 32 bit, nó sẽ bị cắt xén.

Một chi tiết thú vị của Protocol Buffers là nó không có kiểu dữ liệu `list` hay `array`, mà thay vào đó có từ khóa đánh dấu `repeated` cho các trường (là lựa chọn thứ ba bên cạnh `required` và `optional`). Như bạn có thể thấy ở Hình 4-4, cách mã hóa của một trường `repeated` đúng như tên gọi của nó: cùng một thẻ trường đơn giản là xuất hiện nhiều lần trong bản ghi. Điều này mang lại một hệ quả hay ho là bạn có thể đổi một trường `optional` (đơn trị) thành một trường `repeated` (đa trị). Mã mới khi đọc dữ liệu cũ sẽ thấy một danh sách có 0 hoặc 1 phần tử (tùy thuộc vào việc trường đó có hiện diện hay không); mã cũ khi đọc dữ liệu mới sẽ chỉ thấy phần tử cuối cùng của danh sách.

Thrift có một kiểu dữ liệu `list` riêng biệt, được tham số hóa với kiểu dữ liệu của các phần tử trong danh sách. Điều này không cho phép tiến hóa từ đơn trị sang đa trị như Protocol Buffers, nhưng có ưu điểm là hỗ trợ các danh sách lồng nhau (nested lists).

[^i]: Ngoại trừ một số trường hợp đặc biệt, chẳng hạn như một số tệp ánh xạ bộ nhớ (memory-mapped files) nhất định hoặc khi thao tác trực tiếp trên dữ liệu đã nén (như mô tả trong mục "Column Compression" ở trang 97).
[^ii]: Lưu ý rằng mã hóa (encoding) không liên quan gì đến mã hóa bảo mật (encryption). Chúng ta không bàn về encryption trong cuốn sách này.
[^iii]: Thực ra nó có tới ba — `BinaryProtocol`, `CompactProtocol` và `DenseProtocol` — mặc dù `DenseProtocol` chỉ được hỗ trợ bởi bản triển khai C++, nên không được tính là đa ngôn ngữ [18]. Ngoài ra, nó còn có hai định dạng mã hóa dựa trên JSON khác nữa [19]. Thật thú vị làm sao!

### Avro

Apache Avro [20] là một định dạng mã hóa nhị phân khác có sự khác biệt thú vị so với Protocol Buffers và Thrift. Nó được khởi xướng vào năm 2009 như một dự án con của Hadoop, do Thrift không phù hợp với các trường hợp sử dụng của Hadoop [21].

Avro cũng sử dụng một lược đồ để đặc tả cấu trúc dữ liệu được mã hóa. Nó có hai ngôn ngữ lược đồ: một (Avro IDL) hướng tới việc con người chỉnh sửa, và một (dựa trên JSON) dễ dàng hơn cho máy móc đọc.

Lược đồ mẫu của chúng ta, khi viết bằng Avro IDL, có thể trông như sau:

> `record Person {`
> `    string userName;`
> `    union { null, long } favoriteNumber = null;`
> `    array<string> interests;`
> `}`

Biểu diễn JSON tương đương của lược đồ đó như sau:

> `{`
> `    "type": "record",`
> `    "name": "Person",`
> `    "fields": [`
> `        {"name": "userName", "type": "string"},`
> `        {"name": "favoriteNumber", "type": ["null", "long"], "default": null},`
> `        {"name": "interests", "type": {"type": "array", "items": "string"}}`
> `    ]`
> `}`

Trước hết, hãy chú ý rằng không có bất kỳ số thẻ nào trong lược đồ. Nếu chúng ta mã hóa bản ghi mẫu (Ví dụ 4-1) bằng lược đồ này, bản mã hóa nhị phân Avro chỉ dài 32 byte — gọn nhẹ nhất trong tất cả các định dạng mã hóa chúng ta đã thấy. Chi tiết phân rã chuỗi byte đã mã hóa được trình bày ở Hình 4-5.

Nếu quan sát chuỗi byte đó, bạn sẽ thấy không có gì để nhận diện các trường hay kiểu dữ liệu của chúng. Bản mã hóa đơn giản chỉ bao gồm các giá trị được ghép nối liên tiếp nhau. Một chuỗi chỉ là tiền tố độ dài theo sau bởi các byte UTF-8, nhưng không có gì trong dữ liệu đã mã hóa cho bạn biết đó là một chuỗi. Nó hoàn toàn có thể là một số nguyên, hoặc một thứ gì khác hẳn. Một số nguyên được mã hóa bằng mã hóa độ dài khả biến (giống như `CompactProtocol` của Thrift).

> **Avro**
>
> **Chuỗi byte (32 byte):**
> `0c 4d 61 72 74 69 6e 02 f2 14 04 16 64 61 79 64 72 65 61 6d 69 6e 67 0e 68 61 63 6b 69 6e 67 00`
>
> **Phân rã chi tiết:**
> - `0c` (`0000110 0`): độ dài `6` + dấu; `4d 61 72 74 69 6e`: `"Martin"`
> - `02`: nhánh union `1` (`long`, khác `null`); `f2 14`: `1337` (biến thể zigzag varint)
> - `04`: `2` phần tử mảng theo sau
>   - `16`: độ dài `11`; `64 61 79 64 72 65 61 6d 69 6e 67`: `"daydreaming"`
>   - `0e`: độ dài `7`; `68 61 63 6b 69 6e 67`: `"hacking"`
> - `00`: kết thúc mảng
>
![Hình 4-5](images/fig_4_5.png)

> *Hình 4-5. Bản ghi mẫu được mã hóa bằng Avro.*

Để phân tích cú pháp dữ liệu nhị phân, bạn đi qua từng trường theo đúng thứ tự chúng xuất hiện trong lược đồ và dùng lược đồ để biết kiểu dữ liệu của từng trường. Điều này có nghĩa là dữ liệu nhị phân chỉ có thể được giải mã chính xác nếu mã đọc dữ liệu sử dụng *chính xác cùng một lược đồ* với mã đã ghi dữ liệu. Bất kỳ sự sai lệch nào về lược đồ giữa bên đọc và bên ghi sẽ dẫn đến dữ liệu bị giải mã sai.

Vậy Avro hỗ trợ tiến hóa lược đồ bằng cách nào?

#### Lược đồ của bên ghi và lược đồ của bên đọc

Với Avro, khi một ứng dụng muốn mã hóa dữ liệu (để ghi ra tệp hoặc cơ sở dữ liệu, gửi qua mạng, v.v.), nó mã hóa dữ liệu bằng bất kỳ phiên bản lược đồ nào mà nó biết — ví dụ, lược đồ đó có thể được biên dịch sẵn vào trong ứng dụng. Đây được gọi là *lược đồ của bên ghi (writer’s schema)*.

Khi một ứng dụng muốn giải mã dữ liệu (đọc từ tệp hoặc cơ sở dữ liệu, nhận từ mạng, v.v.), nó kỳ vọng dữ liệu tuân theo một lược đồ nào đó, được gọi là *lược đồ của bên đọc (reader’s schema)*. Đó là lược đồ mà mã ứng dụng đang dựa vào — mã nguồn có thể đã được sinh ra từ lược đồ đó trong quá trình build ứng dụng.

Ý tưởng then chốt của Avro là lược đồ của bên ghi và lược đồ của bên đọc *không cần phải giống hệt nhau* — chúng chỉ cần tương thích với nhau. Khi dữ liệu được giải mã (đọc), thư viện Avro sẽ giải quyết sự khác biệt bằng cách đặt lược đồ của bên ghi và lược đồ của bên đọc cạnh nhau và dịch dữ liệu từ lược đồ của bên ghi sang lược đồ của bên đọc. Đặc tả Avro [20] định nghĩa chính xác cách quá trình phân giải này hoạt động, và nó được minh họa trong Hình 4-6.

Ví dụ, sẽ không có vấn đề gì nếu lược đồ của bên ghi và lược đồ của bên đọc có thứ tự các trường khác nhau, vì việc phân giải lược đồ khớp các trường theo *tên trường (field name)*. Nếu mã đọc dữ liệu gặp một trường có trong lược đồ của bên ghi nhưng không có trong lược đồ của bên đọc, trường đó sẽ bị bỏ qua. Nếu mã đọc dữ liệu kỳ vọng một trường nào đó, nhưng lược đồ của bên ghi không chứa trường có tên đó, nó sẽ được điền bằng giá trị mặc định được khai báo trong lược đồ của bên đọc.

> **Lược đồ của bên ghi cho bản ghi `Person` -> Lược đồ của bên đọc cho bản ghi `Person`**
> - `string userName` -> (bị bỏ qua vì không có trong lược đồ bên đọc)
> - `union { null, long } favoriteNumber` -> khớp tên trường (hoặc không có trong ví dụ: `userID` dùng giá trị mặc định, `string photoURL` dùng giá trị mặc định)
> - `array<string> interests` -> khớp với `array<string> interests`
>
> *(Minh họa đối chiếu: Bên ghi có `userName`, `favoriteNumber`, `interests`; Bên đọc có `userID`, `photoURL`, `interests`. Các trường khớp tên được ánh xạ sang nhau; trường chỉ có ở bên ghi bị bỏ qua; trường chỉ có ở bên đọc được điền giá trị mặc định.)*
>
![Hình 4-6](images/fig_4_6.png)

> *Hình 4-6. Một trình đọc Avro phân giải sự khác biệt giữa lược đồ của bên ghi và lược đồ của bên đọc.*

#### Quy tắc tiến hóa lược đồ

Với Avro, tương thích xuôi có nghĩa là bạn có thể dùng phiên bản lược đồ mới làm bên ghi và phiên bản lược đồ cũ làm bên đọc. Ngược lại, tương thích ngược có nghĩa là bạn có thể dùng phiên bản lược đồ mới làm bên đọc và phiên bản lược đồ cũ làm bên ghi.

Để duy trì tính tương thích, bạn chỉ được thêm hoặc xóa một trường có giá trị mặc định. (Trường `favoriteNumber` trong lược đồ Avro của chúng ta có giá trị mặc định là `null`.) Ví dụ, giả sử bạn thêm một trường có giá trị mặc định, nên trường mới này tồn tại trong lược đồ mới nhưng không có trong lược đồ cũ. Khi một bên đọc dùng lược đồ mới đọc bản ghi được ghi bằng lược đồ cũ, giá trị mặc định sẽ được điền vào cho trường bị thiếu.

Nếu bạn thêm một trường *không* có giá trị mặc định, các bên đọc mới sẽ không thể đọc dữ liệu được ghi bởi các bên ghi cũ, làm phá vỡ tính tương thích ngược. Nếu bạn xóa một trường *không* có giá trị mặc định, các bên đọc cũ sẽ không thể đọc dữ liệu được ghi bởi các bên ghi mới, làm phá vỡ tính tương thích xuôi.

Trong một số ngôn ngữ lập trình, `null` là giá trị mặc định hợp lệ cho mọi biến, nhưng trong Avro thì không phải vậy: nếu bạn muốn cho phép một trường nhận giá trị `null`, bạn phải dùng kiểu hợp (*union type*). Ví dụ, `union { null, long, string } field;` chỉ ra rằng `field` có thể là một số, hoặc một chuỗi, hoặc `null`. Bạn chỉ có thể dùng `null` làm giá trị mặc định nếu nó là một trong các nhánh của union.[^iv] Điều này hơi dài dòng hơn so với việc mặc định mọi thứ đều có thể null, nhưng nó giúp ngăn ngừa lỗi bằng cách tường minh về những gì có thể và không thể nhận `null` [22]. Hệ quả là Avro không có các từ khóa đánh dấu `optional` và `required` theo cách của Protocol Buffers và Thrift (thay vào đó nó dùng kiểu union và giá trị mặc định).

Việc thay đổi kiểu dữ liệu của một trường là khả thi, miễn là Avro có thể chuyển đổi kiểu đó. Việc thay đổi tên của một trường cũng khả thi nhưng hơi phức tạp một chút: lược đồ của bên đọc có thể chứa *bí danh (aliases)* cho tên trường, nhờ vậy nó có thể khớp tên trường trong lược đồ bên ghi cũ với các bí danh. Điều này có nghĩa là đổi tên trường có tính tương thích ngược nhưng *không* tương thích xuôi. Tương tự, thêm một nhánh vào kiểu union cũng tương thích ngược nhưng không tương thích xuôi.

#### Nhưng lược đồ của bên ghi là gì?

Có một câu hỏi quan trọng mà từ nãy đến giờ chúng ta đã lướt qua: làm thế nào bên đọc biết được lược đồ của bên ghi đã được dùng để mã hóa một mẩu dữ liệu cụ thể? Chúng ta không thể chỉ đính kèm toàn bộ lược đồ vào mọi bản ghi, vì bản thân lược đồ có thể lớn hơn nhiều so với dữ liệu đã mã hóa, khiến mọi công sức tiết kiệm dung lượng từ mã hóa nhị phân trở thành vô nghĩa.

Câu trả lời phụ thuộc vào ngữ cảnh mà Avro đang được sử dụng. Sau đây là một vài ví dụ:

- **Tệp lớn chứa nhiều bản ghi:** Một cách dùng phổ biến của Avro — đặc biệt trong ngữ cảnh Hadoop — là lưu trữ một tệp lớn chứa hàng triệu bản ghi, tất cả đều được mã hóa bằng cùng một lược đồ. (Chúng ta sẽ thảo luận tình huống này ở Chương 10.) Trong trường hợp này, bên ghi tệp đó chỉ cần đính kèm lược đồ của bên ghi *một lần* ở đầu tệp. Avro quy định một định dạng tệp (*object container files*) để làm việc này.
- **Cơ sở dữ liệu với các bản ghi được ghi riêng lẻ:** Trong cơ sở dữ liệu, các bản ghi khác nhau có thể được ghi tại những thời điểm khác nhau bằng các lược đồ bên ghi khác nhau — bạn không thể giả định rằng tất cả các bản ghi đều có cùng lược đồ. Giải pháp đơn giản nhất là đưa một số phiên bản (version number) vào đầu mỗi bản ghi đã mã hóa, và lưu giữ một danh sách các phiên bản lược đồ trong cơ sở dữ liệu của bạn. Bên đọc có thể lấy một bản ghi, trích xuất số phiên bản, rồi truy xuất lược đồ bên ghi tương ứng với số phiên bản đó từ cơ sở dữ liệu. Dùng lược đồ bên ghi đó, nó có thể giải mã phần còn lại của bản ghi. (Chẳng hạn, Espresso [23] hoạt động theo cách này.)
- **Gửi bản ghi qua kết nối mạng:** Khi hai tiến trình giao tiếp qua một kết nối mạng hai chiều, chúng có thể thương lượng phiên bản lược đồ lúc thiết lập kết nối và sau đó dùng lược đồ đó trong suốt vòng đời của kết nối. Giao thức Avro RPC (xem mục "Luồng dữ liệu qua các dịch vụ: REST và RPC" ở trang 131) hoạt động theo cách này.

Một cơ sở dữ liệu lưu các phiên bản lược đồ dù sao cũng là một thứ rất hữu ích, vì nó đóng vai trò như tài liệu kỹ thuật và cho bạn cơ hội kiểm tra tính tương thích lược đồ [24]. Để làm số phiên bản, bạn có thể dùng một số nguyên tăng dần đơn giản, hoặc dùng mã băm (hash) của lược đồ.

#### Lược đồ được sinh động

Một ưu điểm trong cách tiếp cận của Avro so với Protocol Buffers và Thrift là lược đồ không chứa bất kỳ số thẻ nào. Nhưng tại sao điều này lại quan trọng? Có vấn đề gì với việc giữ vài con số trong lược đồ?

Sự khác biệt nằm ở chỗ Avro thân thiện hơn với các *lược đồ được sinh động (dynamically generated schemas)*. Ví dụ, giả sử bạn có một cơ sở dữ liệu quan hệ mà bạn muốn kết xuất (dump) nội dung ra tệp, và bạn muốn dùng một định dạng nhị phân để tránh những vấn đề đã nêu của các định dạng văn bản (JSON, CSV, SQL). Nếu dùng Avro, bạn có thể khá dễ dàng sinh ra một lược đồ Avro (ở dạng biểu diễn JSON như ta đã thấy trước đó) từ lược đồ quan hệ và mã hóa nội dung cơ sở dữ liệu bằng lược đồ đó, kết xuất tất cả vào một tệp object container của Avro [25]. Bạn sinh ra một lược đồ bản ghi cho mỗi bảng cơ sở dữ liệu, và mỗi cột trở thành một trường trong bản ghi đó. Tên cột trong cơ sở dữ liệu ánh xạ tới tên trường trong Avro.

Giờ đây, nếu lược đồ cơ sở dữ liệu thay đổi (ví dụ, một bảng được thêm một cột và xóa một cột), bạn chỉ cần sinh ra một lược đồ Avro mới từ lược đồ cơ sở dữ liệu đã cập nhật và xuất dữ liệu theo lược đồ Avro mới đó. Tiến trình xuất dữ liệu không cần phải bận tâm đến sự thay đổi lược đồ — nó chỉ cần thực hiện chuyển đổi lược đồ mỗi lần chạy. Bất kỳ ai đọc các tệp dữ liệu mới sẽ thấy các trường của bản ghi đã thay đổi, nhưng vì các trường được định danh bằng tên, lược đồ bên ghi mới cập nhật vẫn có thể được đối chiếu khớp với lược đồ bên đọc cũ.

Ngược lại, nếu bạn dùng Thrift hoặc Protocol Buffers cho mục đích này, các thẻ trường nhiều khả năng phải được gán thủ công: mỗi lần lược đồ cơ sở dữ liệu thay đổi, quản trị viên sẽ phải cập nhật bằng tay bảng ánh xạ từ tên cột cơ sở dữ liệu sang thẻ trường. (Có thể tự động hóa việc này, nhưng trình sinh lược đồ sẽ phải hết sức cẩn thận để không gán lại các thẻ trường đã từng được sử dụng trước đó.) Loại lược đồ sinh động này đơn giản không phải là mục tiêu thiết kế của Thrift hay Protocol Buffers, trong khi nó lại là mục tiêu của Avro.

#### Sinh mã nguồn và các ngôn ngữ định kiểu động

Thrift và Protocol Buffers dựa vào việc sinh mã nguồn (code generation): sau khi lược đồ được định nghĩa, bạn có thể sinh ra mã nguồn triển khai lược đồ đó bằng ngôn ngữ lập trình bạn chọn. Điều này hữu ích trong các ngôn ngữ định kiểu tĩnh (statically typed) như Java, C++ hoặc C#, vì nó cho phép sử dụng các cấu trúc hiệu quả trong bộ nhớ cho dữ liệu đã giải mã, đồng thời cho phép kiểm tra kiểu và tự động hoàn thành (autocompletion) trong IDE khi viết chương trình truy cập các cấu trúc dữ liệu đó.

Trong các ngôn ngữ lập trình định kiểu động (dynamically typed) như JavaScript, Ruby hay Python, việc sinh mã nguồn không mang lại nhiều ý nghĩa vì không có trình kiểm tra kiểu lúc biên dịch (compile-time) để thỏa mãn. Việc sinh mã nguồn thường bị né tránh trong các ngôn ngữ này, bởi lẽ chúng vốn tránh một bước biên dịch tường minh. Hơn nữa, trong trường hợp lược đồ được sinh động (như lược đồ Avro sinh ra từ một bảng cơ sở dữ liệu), sinh mã nguồn là một trở ngại không cần thiết để chạm tới dữ liệu.

Avro cung cấp tính năng sinh mã nguồn tùy chọn cho các ngôn ngữ định kiểu tĩnh, nhưng cũng có thể được sử dụng ngon lành mà không cần bất kỳ bước sinh mã nào. Nếu bạn có một tệp object container (có nhúng sẵn lược đồ của bên ghi), bạn chỉ cần mở nó bằng thư viện Avro và xem dữ liệu hệt như cách bạn xem một tệp JSON. Tệp này tự mô tả chính nó vì đã bao gồm đầy đủ siêu dữ liệu (metadata) cần thiết.

Đặc tính này đặc biệt hữu ích khi kết hợp với các ngôn ngữ xử lý dữ liệu định kiểu động như Apache Pig [26]. Trong Pig, bạn chỉ việc mở vài tệp Avro, bắt đầu phân tích chúng và ghi các tập dữ liệu dẫn xuất ra tệp đầu ra ở định dạng Avro mà thậm chí không cần phải nghĩ đến lược đồ.

### Giá trị của lược đồ

Như chúng ta đã thấy, Protocol Buffers, Thrift và Avro đều sử dụng một lược đồ để mô tả định dạng mã hóa nhị phân. Ngôn ngữ lược đồ của chúng đơn giản hơn nhiều so với XML Schema hay JSON Schema, vốn hỗ trợ các quy tắc kiểm tra hợp lệ chi tiết hơn nhiều (ví dụ: "giá trị chuỗi của trường này phải khớp với biểu thức chính quy này" hoặc "giá trị số nguyên của trường này phải nằm trong khoảng từ 0 đến 100"). Vì Protocol Buffers, Thrift và Avro dễ triển khai và dễ sử dụng hơn, chúng đã phát triển để hỗ trợ một dải khá rộng các ngôn ngữ lập trình.

Những ý tưởng làm nền tảng cho các định dạng mã hóa này hoàn toàn không mới. Chẳng hạn, chúng có rất nhiều điểm chung với ASN.1, một ngôn ngữ định nghĩa lược đồ được chuẩn hóa lần đầu vào năm 1984 [27]. Nó từng được dùng để định nghĩa nhiều giao thức mạng khác nhau, và bản mã hóa nhị phân của nó (DER) vẫn đang được dùng để mã hóa các chứng chỉ SSL (X.509), chẳng hạn [28]. ASN.1 hỗ trợ tiến hóa lược đồ bằng cách dùng các số thẻ, tương tự như Protocol Buffers và Thrift [29]. Tuy nhiên, nó cũng rất phức tạp và tài liệu kém, nên ASN.1 có lẽ không phải lựa chọn tốt cho các ứng dụng mới.

Nhiều hệ thống dữ liệu cũng triển khai một dạng mã hóa nhị phân độc quyền nào đó cho dữ liệu của riêng chúng. Ví dụ, hầu hết các cơ sở dữ liệu quan hệ đều có một giao thức mạng riêng để bạn gửi truy vấn tới cơ sở dữ liệu và nhận lại phản hồi. Các giao thức đó thường đặc thù cho từng cơ sở dữ liệu cụ thể, và nhà cung cấp cơ sở dữ liệu cung cấp một trình điều khiển (driver — chẳng hạn dùng API ODBC hoặc JDBC) để giải mã phản hồi từ giao thức mạng của cơ sở dữ liệu thành các cấu trúc dữ liệu trong bộ nhớ.

Như vậy, chúng ta có thể thấy rằng mặc dù các định dạng dữ liệu văn bản như JSON, XML và CSV rất phổ biến, các định dạng mã hóa nhị phân dựa trên lược đồ cũng là một lựa chọn rất khả thi. Chúng có một số đặc tính tuyệt vời:

- Chúng có thể gọn nhẹ hơn nhiều so với các biến thể "JSON nhị phân" khác nhau, vì chúng có thể lược bỏ tên trường khỏi dữ liệu đã mã hóa.
- Lược đồ là một dạng tài liệu kỹ thuật có giá trị, và vì lược đồ là bắt buộc cho việc giải mã, bạn có thể chắc chắn rằng nó luôn được cập nhật (trong khi tài liệu được duy trì thủ công rất dễ bị lệch khỏi thực tế).
- Việc lưu giữ một cơ sở dữ liệu các lược đồ cho phép bạn kiểm tra tính tương thích xuôi và tương thích ngược của các thay đổi lược đồ trước khi bất cứ thứ gì được triển khai.
- Đối với người dùng các ngôn ngữ định kiểu tĩnh, khả năng sinh mã nguồn từ lược đồ rất hữu ích, vì nó cho phép kiểm tra kiểu tại thời điểm biên dịch.

Tóm lại, tiến hóa lược đồ mang lại sự linh hoạt tương tự như các cơ sở dữ liệu JSON không lược đồ / schema-on-read (xem mục "Schema flexibility in the document model" ở trang 39), đồng thời cung cấp những đảm bảo tốt hơn về dữ liệu và hệ thống công cụ tốt hơn.

## Các phương thức luồng dữ liệu

Ở đầu chương này, chúng ta đã nói rằng bất cứ khi nào bạn muốn gửi dữ liệu sang một tiến trình khác mà không dùng chung bộ nhớ — ví dụ, bất cứ khi nào bạn muốn gửi dữ liệu qua mạng hoặc ghi ra tệp — bạn cần mã hóa nó thành một chuỗi byte. Sau đó chúng ta đã thảo luận nhiều định dạng mã hóa khác nhau để làm việc này.

Chúng ta đã nói về tính tương thích xuôi và tương thích ngược, những yếu tố quan trọng cho khả năng tiến hóa (giúp việc thay đổi trở nên dễ dàng bằng cách cho phép bạn nâng cấp độc lập các phần khác nhau của hệ thống, mà không phải thay đổi mọi thứ cùng một lúc). Tính tương thích là mối quan hệ giữa một tiến trình mã hóa dữ liệu và một tiến trình khác giải mã nó.

Đó là một ý niệm khá trừu tượng — có rất nhiều cách dữ liệu có thể chảy từ tiến trình này sang tiến trình khác. Ai mã hóa dữ liệu, và ai giải mã nó? Trong phần còn lại của chương này, chúng ta sẽ khám phá một số phương thức phổ biến nhất về cách dữ liệu luân chuyển giữa các tiến trình:

- Qua cơ sở dữ liệu (xem mục "Luồng dữ liệu qua cơ sở dữ liệu" ở trang 129)
- Qua các lời gọi dịch vụ (xem mục "Luồng dữ liệu qua các dịch vụ: REST và RPC" ở trang 131)
- Qua truyền thông điệp bất đồng bộ (xem mục "Luồng dữ liệu truyền thông điệp" ở trang 136)

### Luồng dữ liệu qua cơ sở dữ liệu

Trong một cơ sở dữ liệu, tiến trình ghi vào cơ sở dữ liệu sẽ mã hóa dữ liệu, và tiến trình đọc từ cơ sở dữ liệu sẽ giải mã nó. Có thể chỉ có một tiến trình duy nhất truy cập cơ sở dữ liệu, trong trường hợp đó bên đọc đơn giản là một phiên bản sau này của chính tiến trình ấy — trong trường hợp đó, bạn có thể coi việc lưu thứ gì đó vào cơ sở dữ liệu như việc gửi một thông điệp cho *chính bạn trong tương lai*. Tính tương thích ngược rõ ràng là cần thiết ở đây; nếu không, chính bạn trong tương lai sẽ không thể giải mã những gì bạn đã ghi trước đó.

Nhìn chung, việc nhiều tiến trình khác nhau cùng truy cập vào một cơ sở dữ liệu tại một thời điểm là điều rất phổ biến. Các tiến trình đó có thể là nhiều ứng dụng hoặc dịch vụ khác nhau, hoặc đơn giản chỉ là nhiều thực thể (instance) của cùng một dịch vụ (chạy song song để tăng *khả năng mở rộng (scalability)* hoặc *khả năng chịu lỗi (fault tolerance)*). Dù theo cách nào, trong một môi trường nơi ứng dụng đang thay đổi, rất có thể một số tiến trình truy cập cơ sở dữ liệu đang chạy mã mới hơn và một số đang chạy mã cũ hơn — chẳng hạn vì một phiên bản mới đang được triển khai theo kiểu nâng cấp cuốn chiếu, nên một số instance đã được cập nhật trong khi số khác thì chưa.

Điều này có nghĩa là một giá trị trong cơ sở dữ liệu có thể được ghi bởi một phiên bản mã mới hơn, và ngay sau đó được đọc bởi một phiên bản mã cũ hơn vẫn đang chạy. Vì thế, tính tương thích xuôi cũng thường được yêu cầu đối với cơ sở dữ liệu.

Tuy nhiên, có một vướng mắc phát sinh thêm. Giả sử bạn thêm một trường vào lược đồ bản ghi, và mã mới hơn ghi giá trị cho trường mới đó vào cơ sở dữ liệu. Sau đó, một phiên bản mã cũ hơn (vốn chưa biết gì về trường mới) đọc bản ghi đó, cập nhật nó, rồi ghi ngược trở lại. Trong tình huống này, hành vi mong muốn thường là mã cũ phải giữ nguyên vẹn trường mới đó, dù nó không thể diễn giải được trường ấy.

Các định dạng mã hóa đã thảo luận trước đó đều hỗ trợ việc bảo toàn các trường không nhận diện được (unknown fields) như vậy, nhưng đôi khi bạn cần cẩn trọng ở tầng ứng dụng, như minh họa ở Hình 4-7. Chẳng hạn, nếu bạn giải mã một giá trị cơ sở dữ liệu thành các đối tượng mô hình (model objects) trong ứng dụng, rồi sau đó mã hóa lại các đối tượng mô hình đó, trường không nhận diện được có thể bị đánh mất trong quá trình chuyển đổi ấy. Giải quyết việc này không phải bài toán khó; bạn chỉ cần ý thức được về nó.

> **Mã nguồn ứng dụng cũ:**
> `public class Person {`
> `    private String userName;`
> `    private Long favoriteNumber;`
> `    private List<String> interests;`
> `    // getters and setters...`
> `}`
>
> **Luồng xử lý:**
> 1. Dữ liệu được ghi bởi phiên bản mã mới (bao gồm trường `photoURL` mới):
>    `{"userName": "Martin", "favoriteNumber": 1337, "interests": ["hacking"], "photoURL": "http://..."}`
> 2. Phiên bản mã cũ (không biết về trường `photoURL`) đọc và giải mã thành đối tượng mô hình: `Person person = db.read(...);`
> 3. Cập nhật, mã hóa lại và ghi ngược vào CSDL: `person.setFavoriteNumber(42); db.write(person.toJSON());`
> 4. Kết quả ghi đè: `{"userName": "Martin", "favoriteNumber": 42, "interests": ["hacking"]}` — **Giá trị của trường `photoURL` bị mất!**
>
![Hình 4-7](images/fig_4_7.png)

> *Hình 4-7. Khi một phiên bản cũ hơn của ứng dụng cập nhật dữ liệu đã được ghi trước đó bởi phiên bản mới hơn, dữ liệu có thể bị mất nếu bạn không cẩn thận.*

#### Các giá trị khác nhau được ghi tại những thời điểm khác nhau

Một cơ sở dữ liệu nhìn chung cho phép cập nhật bất kỳ giá trị nào vào bất kỳ lúc nào. Điều này có nghĩa là bên trong một cơ sở dữ liệu duy nhất, bạn có thể có một số giá trị được ghi cách đây năm mili-giây, và một số giá trị được ghi cách đây năm năm.

Khi bạn triển khai một phiên bản mới của ứng dụng (ít nhất là với ứng dụng phía máy chủ), bạn có thể thay thế hoàn toàn phiên bản cũ bằng phiên bản mới chỉ trong vài phút. Điều tương tự không đúng với nội dung cơ sở dữ liệu: dữ liệu năm năm tuổi vẫn sẽ nằm ở đó, ở định dạng mã hóa ban đầu, trừ khi bạn đã chủ động ghi lại nó kể từ lúc đó. Nhận xét này đôi khi được đúc kết thành câu: *dữ liệu sống lâu hơn mã nguồn (data outlives code)*.

Việc ghi lại (di trú - *migrating*) dữ liệu sang một lược đồ mới hoàn toàn khả thi, nhưng đó là một việc tốn kém trên tập dữ liệu lớn, nên hầu hết các cơ sở dữ liệu đều tránh làm nếu có thể. Đa số cơ sở dữ liệu quan hệ cho phép các thay đổi lược đồ đơn giản, chẳng hạn như thêm một cột mới với giá trị mặc định là `null`, mà không cần ghi lại dữ liệu hiện có.[^v] Khi một hàng cũ được đọc, cơ sở dữ liệu tự điền `null` cho bất kỳ cột nào bị thiếu trong dữ liệu đã mã hóa trên đĩa. Cơ sở dữ liệu tài liệu Espresso của LinkedIn sử dụng Avro để lưu trữ, cho phép nó tận dụng các quy tắc tiến hóa lược đồ của Avro [23].

Tiến hóa lược đồ nhờ đó cho phép toàn bộ cơ sở dữ liệu trông như thể được mã hóa bằng một lược đồ duy nhất, mặc dù tầng lưu trữ bên dưới có thể chứa các bản ghi được mã hóa bằng nhiều phiên bản lược đồ lịch sử khác nhau.

#### Lưu trữ dài hạn

Có thể thỉnh thoảng bạn chụp bản sao nhanh (snapshot) cơ sở dữ liệu của mình, chẳng hạn cho mục đích sao lưu (backup) hoặc để nạp vào kho dữ liệu (data warehouse — xem mục "Data Warehousing" ở trang 91). Trong trường hợp này, bản kết xuất dữ liệu thường sẽ được mã hóa bằng lược đồ mới nhất, ngay cả khi bản mã hóa gốc trong cơ sở dữ liệu nguồn chứa hỗn hợp các phiên bản lược đồ từ nhiều thời kỳ khác nhau. Vì dù sao bạn cũng đang sao chép dữ liệu, bạn tiện thể mã hóa bản sao dữ liệu đó một cách nhất quán luôn.

Vì bản kết xuất dữ liệu được ghi một lần và từ đó trở đi là bất biến (immutable), các định dạng như tệp object container của Avro là một lựa chọn rất phù hợp. Đây cũng là cơ hội tốt để mã hóa dữ liệu theo một định dạng hướng cột (column-oriented) thân thiện với phân tích như Parquet (xem mục "Column Compression" ở trang 97). Ở Chương 10, chúng ta sẽ nói nhiều hơn về việc sử dụng dữ liệu trong lưu trữ dài hạn.

### Luồng dữ liệu qua các dịch vụ: REST và RPC

Khi bạn có các tiến trình cần giao tiếp qua mạng, có một vài cách khác nhau để sắp xếp việc giao tiếp đó. Cách sắp xếp phổ biến nhất là có hai vai trò: *máy khách (clients)* và *máy chủ (servers)*. Các máy chủ phơi bày một API qua mạng, và các máy khách có thể kết nối tới máy chủ để gửi yêu cầu tới API đó. API được máy chủ phơi bày được gọi là một *dịch vụ (service)*.

Web hoạt động theo cách này: các máy khách (trình duyệt web) gửi yêu cầu tới máy chủ web, thực hiện yêu cầu `GET` để tải HTML, CSS, JavaScript, hình ảnh, v.v., và thực hiện yêu cầu `POST` để gửi dữ liệu lên máy chủ. API bao gồm một tập hợp chuẩn hóa các giao thức và định dạng dữ liệu (HTTP, URL, SSL/TLS, HTML, v.v.). Vì trình duyệt web, máy chủ web và tác giả trang web hầu hết đều đồng thuận về các tiêu chuẩn này, bạn có thể dùng bất kỳ trình duyệt web nào để truy cập bất kỳ trang web nào (ít nhất là trên lý thuyết!).

Trình duyệt web không phải là loại máy khách duy nhất. Ví dụ, một ứng dụng gốc (native app) chạy trên thiết bị di động hoặc máy tính để bàn cũng có thể gửi yêu cầu mạng tới máy chủ, và một ứng dụng JavaScript phía máy khách chạy bên trong trình duyệt web có thể dùng `XMLHttpRequest` để trở thành một HTTP client (kỹ thuật này được gọi là Ajax [30]). Trong trường hợp này, phản hồi của máy chủ thường không phải là HTML để hiển thị cho con người, mà là dữ liệu ở định dạng mã hóa thuận tiện cho mã ứng dụng phía máy khách xử lý tiếp (như JSON). Mặc dù HTTP có thể được dùng làm giao thức truyền tải, API triển khai bên trên nó mang tính đặc thù của ứng dụng, và máy khách cùng máy chủ cần thống nhất với nhau về chi tiết của API đó.

Hơn nữa, bản thân một máy chủ có thể đóng vai trò là máy khách đối với một dịch vụ khác (ví dụ: một máy chủ ứng dụng web điển hình đóng vai trò máy khách đối với một cơ sở dữ liệu). Cách tiếp cận này thường được dùng để phân rã một ứng dụng lớn thành các dịch vụ nhỏ hơn theo từng mảng chức năng, sao cho dịch vụ này gửi yêu cầu tới dịch vụ kia khi cần một chức năng hoặc dữ liệu nào đó từ dịch vụ đó. Cách xây dựng ứng dụng này theo truyền thống được gọi là *kiến trúc hướng dịch vụ (service-oriented architecture - SOA)*, gần đây được tinh chỉnh và đặt lại tên thương hiệu là *kiến trúc vi dịch vụ (Microservices)* [31, 32].

Ở một số khía cạnh, các dịch vụ tương tự như cơ sở dữ liệu: chúng thường cho phép máy khách gửi và truy vấn dữ liệu. Tuy nhiên, trong khi cơ sở dữ liệu cho phép các truy vấn tùy ý bằng những ngôn ngữ truy vấn mà chúng ta đã thảo luận ở Chương 2, các dịch vụ chỉ phơi bày một API đặc thù cho ứng dụng, vốn chỉ cho phép các đầu vào và đầu ra được xác định trước bởi logic nghiệp vụ (mã ứng dụng) của dịch vụ đó [33]. Sự hạn chế này mang lại một mức độ đóng gói (encapsulation): các dịch vụ có thể áp đặt các giới hạn chi tiết lên những gì máy khách được phép và không được phép làm.

Một mục tiêu thiết kế then chốt của kiến trúc hướng dịch vụ / Microservices là giúp ứng dụng dễ thay đổi và bảo trì hơn bằng cách làm cho các dịch vụ có thể *triển khai và tiến hóa độc lập*. Ví dụ, mỗi dịch vụ nên thuộc sở hữu của một nhóm (team), và nhóm đó phải có khả năng phát hành các phiên bản mới của dịch vụ thường xuyên mà không cần phải phối hợp với các nhóm khác. Nói cách khác, chúng ta nên kỳ vọng các phiên bản cũ và mới của máy chủ và máy khách sẽ cùng chạy tại một thời điểm, và do đó định dạng mã hóa dữ liệu mà máy chủ và máy khách sử dụng phải tương thích qua các phiên bản của API dịch vụ — chính xác là điều chúng ta đang bàn trong chương này.

#### Dịch vụ web

Khi HTTP được dùng làm giao thức nền để giao tiếp với dịch vụ, nó được gọi là *dịch vụ web (web service)*. Đây có lẽ là một tên gọi hơi dễ gây hiểu nhầm, vì dịch vụ web không chỉ được dùng trên web, mà còn trong nhiều ngữ cảnh khác nhau. Ví dụ:

1. Một ứng dụng máy khách chạy trên thiết bị người dùng (ví dụ: native app trên thiết bị di động, hoặc ứng dụng web JavaScript dùng Ajax) gửi yêu cầu tới một dịch vụ qua HTTP. Các yêu cầu này thường đi qua mạng internet công cộng.
2. Một dịch vụ gửi yêu cầu tới một dịch vụ khác thuộc sở hữu của cùng tổ chức, thường nằm trong cùng trung tâm dữ liệu (datacenter), như một phần của kiến trúc hướng dịch vụ / Microservices. (Phần mềm hỗ trợ loại trường hợp sử dụng này đôi khi được gọi là *middleware*.)
3. Một dịch vụ gửi yêu cầu tới một dịch vụ thuộc sở hữu của một tổ chức khác, thường qua internet. Cách này được dùng để trao đổi dữ liệu giữa các hệ thống backend của các tổ chức khác nhau. Nhóm này bao gồm các API công khai do các dịch vụ trực tuyến cung cấp, như hệ thống xử lý thẻ tín dụng, hoặc OAuth để chia sẻ quyền truy cập dữ liệu người dùng.

Có hai cách tiếp cận phổ biến đối với dịch vụ web: REST và SOAP. Chúng gần như đối lập hoàn toàn về mặt triết lý, và thường là chủ đề tranh luận nảy lửa giữa những người ủng hộ từng phe.[^vi]

*REST* không phải là một giao thức, mà là một triết lý thiết kế được xây dựng dựa trên các nguyên lý của HTTP [34, 35]. Nó nhấn mạnh các định dạng dữ liệu đơn giản, sử dụng URL để định danh tài nguyên và tận dụng các tính năng của HTTP cho việc kiểm soát bộ nhớ đệm (cache control), xác thực (authentication) và thương lượng kiểu nội dung (content type negotiation). REST ngày càng trở nên phổ biến hơn so với SOAP, ít nhất là trong bối cảnh tích hợp dịch vụ liên tổ chức [36], và thường gắn liền với Microservices [31]. Một API được thiết kế theo các nguyên lý của REST được gọi là *RESTful*.

Ngược lại, *SOAP* là một giao thức dựa trên XML để thực hiện các yêu cầu API qua mạng.[^vii] Mặc dù thường được sử dụng nhất qua HTTP, nó hướng tới việc độc lập với HTTP và tránh dùng hầu hết các tính năng của HTTP. Thay vào đó, nó đi kèm với một loạt tiêu chuẩn liên quan đồ sộ và phức tạp (hệ thống framework dịch vụ web, gọi là `WS-*`) nhằm bổ sung nhiều tính năng khác nhau [37].

API của một dịch vụ web SOAP được mô tả bằng một ngôn ngữ dựa trên XML gọi là Web Services Description Language, hay WSDL. WSDL cho phép sinh mã nguồn để máy khách có thể truy cập một dịch vụ từ xa bằng các lớp và lời gọi phương thức cục bộ (chúng sẽ được framework mã hóa thành thông điệp XML rồi giải mã lại). Điều này hữu ích trong các ngôn ngữ lập trình định kiểu tĩnh, nhưng kém hữu ích hơn trong các ngôn ngữ định kiểu động (xem mục "Sinh mã nguồn và các ngôn ngữ định kiểu động" ở trang 127). Vì WSDL không được thiết kế để con người dễ đọc, và các thông điệp SOAP thường quá phức tạp để tự dựng bằng tay, người dùng SOAP phụ thuộc nặng nề vào sự hỗ trợ của công cụ, sinh mã nguồn và IDE [38]. Đối với người dùng các ngôn ngữ lập trình không được các nhà cung cấp SOAP hỗ trợ, việc tích hợp với các dịch vụ SOAP rất khó khăn. Mặc dù SOAP và các phần mở rộng của nó bề ngoài có vẻ được chuẩn hóa, khả năng tương tác giữa bản triển khai của các nhà cung cấp khác nhau thường gây ra trục trặc [39]. Vì tất cả những lý do này, mặc dù SOAP vẫn được dùng ở nhiều doanh nghiệp lớn, nó đã thất sủng ở hầu hết các công ty nhỏ hơn.

Các API RESTful có xu hướng ưa chuộng những cách tiếp cận đơn giản hơn, thường ít đòi hỏi sinh mã nguồn và công cụ tự động hóa hơn. Một định dạng định nghĩa như OpenAPI, còn được biết đến với tên Swagger [40], có thể được dùng để mô tả các API RESTful và tạo tài liệu kỹ thuật.

[^iv]: Chính xác hơn, giá trị mặc định phải có kiểu của nhánh đầu tiên trong union, mặc dù đây là một giới hạn riêng của Avro chứ không phải đặc điểm chung của kiểu union.
[^v]: Ngoại trừ MySQL, vốn thường viết lại toàn bộ bảng dù điều đó không thực sự cần thiết, như đã đề cập ở mục "Schema flexibility in the document model" ở trang 39.
[^vi]: Ngay cả trong nội bộ từng phe cũng có đầy rẫy tranh cãi. Ví dụ, HATEOAS (hypermedia as the engine of application state) thường xuyên châm ngòi cho các cuộc thảo luận [35].
[^vii]: Mặc dù có tên viết tắt gần giống nhau, SOAP không phải là điều kiện bắt buộc của SOA. SOAP là một công nghệ cụ thể, trong khi SOA là một cách tiếp cận chung để xây dựng hệ thống.

#### Những vấn đề của lời gọi thủ tục từ xa (RPC)

Các dịch vụ web chỉ là hóa thân mới nhất trong một hàng dài các công nghệ dùng để thực hiện yêu cầu API qua mạng, nhiều công nghệ trong số đó từng nhận được rất nhiều sự thổi phồng nhưng lại mang những vấn đề nghiêm trọng. Enterprise JavaBeans (EJB) và Remote Method Invocation (RMI) của Java bị giới hạn trong Java. Distributed Component Object Model (DCOM) bị giới hạn trong các nền tảng của Microsoft. Common Object Request Broker Architecture (CORBA) thì quá phức tạp một cách thái quá, và không cung cấp tính tương thích ngược hay tương thích xuôi [41].

Tất cả những công nghệ này đều dựa trên ý tưởng về *lời gọi thủ tục từ xa (remote procedure call - RPC)*, vốn đã tồn tại từ thập niên 1970 [42]. Mô hình RPC cố gắng làm cho một yêu cầu tới một dịch vụ mạng từ xa trông giống hệt như việc gọi một hàm hoặc phương thức trong ngôn ngữ lập trình của bạn, ngay trong cùng một tiến trình (sự trừu tượng hóa này được gọi là *tính trong suốt vị trí - location transparency*). Mặc dù thoạt đầu RPC có vẻ tiện lợi, cách tiếp cận này tồn tại khiếm khuyết về mặt nền tảng [43, 44]. Một yêu cầu mạng khác rất xa so với một lời gọi hàm cục bộ:

- Một lời gọi hàm cục bộ có tính dự đoán được và hoặc thành công hoặc thất bại, chỉ phụ thuộc vào các tham số nằm trong tầm kiểm soát của bạn. Một yêu cầu mạng là không thể dự đoán: yêu cầu hoặc phản hồi có thể bị mất do sự cố mạng, hoặc máy ở xa có thể chạy chậm hay không khả dụng, và những vấn đề như vậy hoàn toàn nằm ngoài tầm kiểm soát của bạn. Sự cố mạng rất phổ biến, nên bạn phải lường trước chúng, chẳng hạn bằng cách thử lại (retry) một yêu cầu bị lỗi.
- Một lời gọi hàm cục bộ hoặc trả về kết quả, hoặc ném ra ngoại lệ (exception), hoặc không bao giờ quay lại (vì rơi vào vòng lặp vô tận hoặc tiến trình bị sập). Một yêu cầu mạng có thêm một kết cục khả dĩ khác: nó có thể trả về mà không có kết quả, do hết thời gian chờ (*timeout*). Trong trường hợp đó, bạn đơn giản là không biết chuyện gì đã xảy ra: nếu không nhận được phản hồi từ dịch vụ ở xa, bạn không có cách nào biết được liệu yêu cầu có đến được đích hay không. (Chúng ta sẽ thảo luận sâu hơn về vấn đề này ở Chương 8.)
- Nếu bạn thử lại một yêu cầu mạng bị lỗi, hoàn toàn có thể xảy ra trường hợp các yêu cầu thực chất đều đã đến đích, và chỉ có các phản hồi bị thất lạc trên đường về. Khi đó, việc thử lại sẽ khiến hành động bị thực hiện nhiều lần, trừ khi bạn xây dựng cơ chế khử trùng lặp — tức *tính lũy đẳng (Idempotency)* — vào trong giao thức. Lời gọi hàm cục bộ không gặp vấn đề này. (Chúng ta sẽ thảo luận chi tiết hơn về Idempotency ở Chương 11.)
- Mỗi lần bạn gọi một hàm cục bộ, nó thường mất khoảng thời gian thực thi tương đương nhau. Một yêu cầu mạng chậm hơn rất nhiều so với lời gọi hàm, và *độ trễ (Latency)* của nó cũng biến thiên cực kỳ thất thường: lúc thuận lợi nó có thể hoàn thành trong chưa đầy một mili-giây, nhưng khi mạng bị tắc nghẽn hoặc dịch vụ ở xa quá tải, nó có thể mất nhiều giây để làm đúng cùng một việc.
- Khi bạn gọi một hàm cục bộ, bạn có thể truyền cho nó các tham chiếu (con trỏ) tới đối tượng trong bộ nhớ cục bộ một cách hiệu quả. Khi bạn thực hiện một yêu cầu mạng, toàn bộ các tham số đó phải được mã hóa thành một chuỗi byte để có thể gửi qua mạng. Điều đó ổn nếu tham số là các kiểu nguyên thủy như số hay chuỗi, nhưng nhanh chóng trở nên rắc rối với các đối tượng lớn hơn.
- Máy khách và dịch vụ có thể được triển khai bằng các ngôn ngữ lập trình khác nhau, vì vậy framework RPC phải dịch các kiểu dữ liệu từ ngôn ngữ này sang ngôn ngữ khác. Chuyện này có thể trở nên rất xấu xí, vì không phải ngôn ngữ nào cũng có cùng các kiểu dữ liệu — hãy nhớ lại vấn đề của JavaScript với các số lớn hơn $2^{53}$ chẳng hạn (xem mục "JSON, XML và các biến thể nhị phân" ở trang 114). Vấn đề này không tồn tại trong một tiến trình đơn lẻ viết bằng một ngôn ngữ duy nhất.

Tất cả những yếu tố này có nghĩa là chẳng có ích gì khi cố gắng làm cho một dịch vụ từ xa trông quá giống một đối tượng cục bộ trong ngôn ngữ lập trình của bạn, bởi vì về bản chất đó là một thứ hoàn toàn khác. Một phần sức hấp dẫn của REST nằm ở chỗ nó không cố che giấu sự thật rằng nó là một giao thức mạng (mặc dù điều này dường như không ngăn được người ta xây dựng các thư viện RPC lên trên REST).

#### Các hướng đi hiện tại cho RPC

Bất chấp tất cả những vấn đề này, RPC vẫn chưa biến mất. Nhiều framework RPC đã được xây dựng trên tất cả các định dạng mã hóa được đề cập trong chương này: chẳng hạn, Thrift và Avro đều đi kèm sẵn hỗ trợ RPC, gRPC là một bản triển khai RPC sử dụng Protocol Buffers, Finagle cũng dùng Thrift, và Rest.li dùng JSON qua HTTP.

Thế hệ framework RPC mới này tường minh hơn về việc một yêu cầu từ xa khác với một lời gọi hàm cục bộ. Ví dụ, Finagle và Rest.li sử dụng *futures* (*promises*) để đóng gói các hành động bất đồng bộ có thể thất bại. Futures cũng đơn giản hóa các tình huống mà bạn cần gửi yêu cầu tới nhiều dịch vụ song song rồi kết hợp kết quả của chúng lại [45]. gRPC hỗ trợ *streams*, nơi một lời gọi không chỉ gồm một yêu cầu và một phản hồi, mà là một chuỗi các yêu cầu và phản hồi theo thời gian [46].

Một số framework này còn cung cấp tính năng *khám phá dịch vụ (service discovery)* — tức cho phép máy khách tìm ra địa chỉ IP và số cổng (port) nơi nó có thể tìm thấy một dịch vụ cụ thể. Chúng ta sẽ quay lại chủ đề này trong mục "Request Routing" ở trang 214.

Các giao thức RPC tùy biến với định dạng mã hóa nhị phân có thể đạt được hiệu năng tốt hơn so với một thứ chung chung như JSON qua REST. Tuy nhiên, một API RESTful lại có những ưu điểm đáng kể khác: nó rất tốt cho việc thử nghiệm và gỡ lỗi (bạn có thể đơn giản gửi yêu cầu tới nó bằng trình duyệt web hoặc công cụ dòng lệnh `curl`, không cần sinh mã nguồn hay cài đặt phần mềm gì), nó được hỗ trợ bởi mọi ngôn ngữ lập trình và nền tảng phổ thông, và có một hệ sinh thái công cụ khổng lồ sẵn có (máy chủ, bộ nhớ đệm, Load Balancer, proxy, tường lửa, công cụ giám sát, công cụ gỡ lỗi, công cụ kiểm thử, v.v.).

Vì những lý do này, REST dường như là phong cách thống trị đối với các API công khai. Trọng tâm chính của các framework RPC nằm ở các yêu cầu giữa những dịch vụ thuộc sở hữu của cùng một tổ chức, thường là trong cùng một trung tâm dữ liệu.

#### Mã hóa dữ liệu và tiến hóa cho RPC

Để đảm bảo khả năng tiến hóa, điều quan trọng là các máy khách và máy chủ RPC có thể được thay đổi và triển khai độc lập với nhau. So với dữ liệu chảy qua cơ sở dữ liệu (như đã mô tả ở phần trước), chúng ta có thể đưa ra một giả định giúp đơn giản hóa trong trường hợp luồng dữ liệu qua các dịch vụ: hoàn toàn hợp lý khi giả định rằng tất cả các máy chủ sẽ được cập nhật trước, rồi mới đến tất cả các máy khách sau. Vì vậy, bạn chỉ cần *tương thích ngược* trên các yêu cầu (requests), và *tương thích xuôi* trên các phản hồi (responses).

Các đặc tính tương thích ngược và tương thích xuôi của một cơ chế RPC được kế thừa từ định dạng mã hóa mà nó sử dụng:

- Thrift, gRPC (Protocol Buffers) và Avro RPC có thể được tiến hóa theo đúng các quy tắc tương thích của từng định dạng mã hóa tương ứng.
- Trong SOAP, yêu cầu và phản hồi được đặc tả bằng lược đồ XML. Chúng có thể được tiến hóa, nhưng có một số cạm bẫy tinh vi [47].
- Các API RESTful phổ biến nhất sử dụng JSON (không có lược đồ được đặc tả chính thức) cho phản hồi, và JSON hoặc tham số yêu cầu mã hóa URI/form cho yêu cầu. Việc thêm các tham số yêu cầu tùy chọn và thêm các trường mới vào đối tượng phản hồi thường được xem là các thay đổi duy trì tính tương thích.

Tính tương thích của dịch vụ trở nên khó khăn hơn bởi thực tế là RPC thường được dùng cho giao tiếp xuyên ranh giới tổ chức, nên nhà cung cấp một dịch vụ thường không kiểm soát được các máy khách của mình và không thể ép họ nâng cấp. Do đó, tính tương thích cần phải được duy trì trong thời gian rất dài, thậm chí có thể là vô thời hạn. Nếu buộc phải thực hiện một thay đổi phá vỡ tính tương thích, nhà cung cấp dịch vụ thường phải duy trì song song nhiều phiên bản của API dịch vụ.

Không có sự thống nhất chung về cách thức đánh phiên bản API (tức cách để máy khách chỉ ra nó muốn dùng phiên bản API nào [48]). Đối với API RESTful, các cách tiếp cận phổ biến là đặt số phiên bản vào trong URL hoặc vào trong header `Accept` của HTTP. Đối với các dịch vụ dùng khóa API (API keys) để định danh một máy khách cụ thể, một lựa chọn khác là lưu phiên bản API mà máy khách yêu cầu ở trên máy chủ và cho phép cập nhật lựa chọn phiên bản này thông qua một giao diện quản trị riêng [49].

### Luồng dữ liệu truyền thông điệp

Chúng ta đã xem xét các cách thức khác nhau mà dữ liệu đã mã hóa chảy từ tiến trình này sang tiến trình khác. Cho đến nay, chúng ta đã thảo luận về REST và RPC (nơi một tiến trình gửi yêu cầu qua mạng tới tiến trình khác và kỳ vọng nhận phản hồi nhanh nhất có thể), và cơ sở dữ liệu (nơi một tiến trình ghi dữ liệu đã mã hóa, và một tiến trình khác đọc lại nó vào một lúc nào đó trong tương lai).

Trong phần cuối cùng này, chúng ta sẽ điểm qua ngắn gọn các hệ thống *truyền thông điệp bất đồng bộ (asynchronous message-passing)*, vốn nằm ở khoảng giữa RPC và cơ sở dữ liệu. Chúng giống RPC ở chỗ yêu cầu của máy khách (thường được gọi là một *thông điệp - message*) được chuyển tới tiến trình khác với độ trễ thấp. Chúng giống cơ sở dữ liệu ở chỗ thông điệp không được gửi qua một kết nối mạng trực tiếp, mà đi qua một bên trung gian gọi là *trình môi giới thông điệp (Message Broker)* — còn gọi là *hàng đợi thông điệp (Message Queue)* hoặc *middleware hướng thông điệp (message-oriented middleware)* — nơi lưu trữ tạm thời thông điệp đó.

Việc sử dụng Message Broker có một số ưu điểm so với RPC trực tiếp:

- Nó có thể đóng vai trò một bộ đệm (buffer) nếu bên nhận không khả dụng hoặc bị quá tải, nhờ đó cải thiện độ tin cậy của hệ thống.
- Nó có thể tự động gửi lại thông điệp cho một tiến trình vừa bị sập, nhờ đó ngăn ngừa việc mất thông điệp.
- Nó giúp bên gửi không cần phải biết địa chỉ IP và số cổng của bên nhận (điều này đặc biệt hữu ích trong môi trường triển khai đám mây nơi các máy ảo thường xuyên được bật lên và tắt đi).
- Nó cho phép một thông điệp được gửi tới nhiều bên nhận cùng lúc.
- Nó tách rời (decouple) về mặt logic giữa bên gửi và bên nhận (bên gửi chỉ việc phát hành thông điệp và không quan tâm ai là người tiêu thụ chúng).

Tuy nhiên, một điểm khác biệt so với RPC là giao tiếp truyền thông điệp thường diễn ra *một chiều*: bên gửi thường không kỳ vọng nhận được hồi đáp cho các thông điệp của mình. Một tiến trình vẫn có thể gửi phản hồi, nhưng việc này thường được thực hiện trên một kênh riêng biệt. Mô hình giao tiếp này mang tính *bất đồng bộ*: bên gửi không chờ thông điệp được giao xong, mà đơn giản gửi đi rồi quên nó luôn.

#### Trình môi giới thông điệp

Trong quá khứ, bức tranh về Message Broker bị thống trị bởi các phần mềm doanh nghiệp thương mại từ các công ty như TIBCO, IBM WebSphere và webMethods. Gần đây hơn, các bản triển khai mã nguồn mở như RabbitMQ, ActiveMQ, HornetQ, NATS và Apache Kafka đã trở nên phổ biến. Chúng ta sẽ so sánh chi tiết hơn về chúng ở Chương 11.

Ngữ nghĩa chuyển phát chi tiết khác nhau tùy theo bản triển khai và cấu hình, nhưng nhìn chung, Message Broker được sử dụng như sau: một tiến trình gửi một thông điệp tới một *hàng đợi (queue)* hoặc *chủ đề (topic)* có tên, và trình môi giới đảm bảo rằng thông điệp được giao tới một hoặc nhiều *bên tiêu thụ (consumers)* hoặc *bên đăng ký (subscribers)* của hàng đợi hoặc chủ đề đó. Có thể có nhiều bên sản xuất (producers) và nhiều bên tiêu thụ (consumers) trên cùng một topic.

Một topic chỉ cung cấp luồng dữ liệu một chiều. Tuy nhiên, bản thân một consumer có thể phát hành thông điệp tới một topic khác (nhờ vậy bạn có thể xâu chuỗi chúng lại với nhau, như ta sẽ thấy ở Chương 11), hoặc tới một hàng đợi phản hồi (reply queue) được tiêu thụ bởi bên gửi của thông điệp ban đầu (cho phép luồng dữ liệu yêu cầu/phản hồi tương tự như RPC).

Các Message Broker thường không ép buộc một mô hình dữ liệu cụ thể nào — một thông điệp chỉ là một chuỗi byte kèm theo một ít siêu dữ liệu, nên bạn có thể dùng bất kỳ định dạng mã hóa nào. Nếu định dạng mã hóa có tính tương thích ngược và tương thích xuôi, bạn sẽ có sự linh hoạt tối đa để thay đổi các bên phát hành (publishers) và bên tiêu thụ (consumers) một cách độc lập và triển khai chúng theo bất kỳ thứ tự nào.

Nếu một consumer phát hành lại thông điệp sang một topic khác, bạn có thể cần cẩn thận để bảo toàn các trường không nhận diện được, nhằm tránh vấn đề đã mô tả trước đó trong ngữ cảnh cơ sở dữ liệu (Hình 4-7).

#### Các framework actor phân tán

*Mô hình actor (actor model)* là một mô hình lập trình cho *xử lý đồng thời (concurrency)* trong một tiến trình đơn lẻ. Thay vì làm việc trực tiếp với các luồng (*Threads* — và những vấn đề đi kèm như *Race Condition*, khóa và *Deadlock*), logic được đóng gói vào bên trong các *actor*. Mỗi actor thường đại diện cho một máy khách hoặc một thực thể, nó có thể có một số trạng thái cục bộ (không chia sẻ với bất kỳ actor nào khác), và nó giao tiếp với các actor khác bằng cách gửi và nhận các thông điệp bất đồng bộ. Việc chuyển phát thông điệp không được đảm bảo: trong một số kịch bản lỗi nhất định, thông điệp sẽ bị mất. Vì mỗi actor chỉ xử lý một thông điệp tại một thời điểm, nó không cần lo lắng về Threads, và mỗi actor có thể được framework lập lịch độc lập.

Trong các *framework actor phân tán (distributed actor frameworks)*, mô hình lập trình này được dùng để mở rộng một ứng dụng ra nhiều node. Cùng một cơ chế truyền thông điệp được sử dụng, bất kể bên gửi và bên nhận nằm trên cùng một node hay trên các node khác nhau. Nếu chúng nằm trên các node khác nhau, thông điệp được mã hóa một cách trong suốt thành một chuỗi byte, gửi qua mạng và giải mã ở đầu bên kia.

Tính trong suốt vị trí hoạt động tốt hơn trong mô hình actor so với trong RPC, bởi vì mô hình actor vốn dĩ đã giả định rằng thông điệp có thể bị mất, ngay cả trong cùng một tiến trình. Mặc dù độ trễ qua mạng nhiều khả năng cao hơn so với trong cùng một tiến trình, sự lệch pha về mặt nền tảng giữa giao tiếp cục bộ và giao tiếp từ xa khi dùng mô hình actor ít nghiêm trọng hơn.

Một framework actor phân tán về cơ bản tích hợp một Message Broker và mô hình lập trình actor vào trong một framework duy nhất. Tuy nhiên, nếu bạn muốn thực hiện nâng cấp cuốn chiếu cho ứng dụng dựa trên actor của mình, bạn vẫn phải lo lắng về tính tương thích xuôi và tương thích ngược, vì thông điệp có thể được gửi từ một node chạy phiên bản mới tới một node chạy phiên bản cũ, và ngược lại.

Ba framework actor phân tán phổ biến xử lý việc mã hóa thông điệp như sau:

- **Akka** mặc định sử dụng cơ chế serialization tích hợp sẵn của Java, vốn không cung cấp tương thích xuôi hay tương thích ngược. Tuy nhiên, bạn có thể thay thế nó bằng một thứ như Protocol Buffers, và nhờ đó có được khả năng thực hiện nâng cấp cuốn chiếu [50].
- **Orleans** mặc định sử dụng một định dạng mã hóa dữ liệu tùy biến không hỗ trợ triển khai nâng cấp cuốn chiếu; để triển khai phiên bản mới của ứng dụng, bạn cần dựng lên một cụm (cluster) mới, chuyển lưu lượng truy cập từ cụm cũ sang cụm mới, rồi tắt cụm cũ đi [51, 52]. Giống như với Akka, bạn có thể dùng các plugin serialization tùy chỉnh.
- Trong **Erlang OTP**, việc thay đổi lược đồ bản ghi khó đến bất ngờ (mặc dù hệ thống này có rất nhiều tính năng được thiết kế cho tính sẵn sàng cao); nâng cấp cuốn chiếu có thể thực hiện được nhưng cần phải lên kế hoạch rất cẩn thận [53]. Một kiểu dữ liệu `maps` thử nghiệm mới (cấu trúc giống JSON, được giới thiệu trong Erlang R17 năm 2014) có thể giúp việc này dễ dàng hơn trong tương lai [54].

## Tổng kết

Trong chương này, chúng ta đã xem xét nhiều cách khác nhau để biến các cấu trúc dữ liệu thành các byte trên mạng hoặc các byte trên đĩa. Chúng ta đã thấy chi tiết của các định dạng mã hóa này không chỉ ảnh hưởng đến hiệu quả của chúng, mà quan trọng hơn còn ảnh hưởng đến kiến trúc ứng dụng và các lựa chọn triển khai của bạn.

Cụ thể, nhiều dịch vụ cần hỗ trợ nâng cấp cuốn chiếu, nơi một phiên bản mới của dịch vụ được triển khai dần dần lên một vài node tại một thời điểm, thay vì triển khai lên tất cả các node cùng lúc. Nâng cấp cuốn chiếu cho phép phát hành các phiên bản mới của dịch vụ mà không gây gián đoạn (từ đó khuyến khích các bản phát hành nhỏ thường xuyên thay vì các bản phát hành lớn hiếm hoi) và giúp việc triển khai ít rủi ro hơn (cho phép phát hiện và khôi phục lại — rollback — các bản phát hành lỗi trước khi chúng ảnh hưởng đến lượng lớn người dùng). Những đặc tính này cực kỳ có lợi cho *khả năng tiến hóa*, tức sự dễ dàng trong việc thực hiện thay đổi đối với một ứng dụng.

Trong quá trình nâng cấp cuốn chiếu, hoặc vì nhiều lý do khác, chúng ta phải giả định rằng các node khác nhau đang chạy các phiên bản mã nguồn khác nhau của ứng dụng. Do đó, điều quan trọng là mọi dữ liệu luân chuyển khắp hệ thống phải được mã hóa theo cách cung cấp *tương thích ngược* (mã mới đọc được dữ liệu cũ) và *tương thích xuôi* (mã cũ đọc được dữ liệu mới).

Chúng ta đã thảo luận về một số định dạng mã hóa dữ liệu và các đặc tính tương thích của chúng:

- Các định dạng mã hóa đặc thù theo ngôn ngữ lập trình bị giới hạn trong một ngôn ngữ lập trình duy nhất và thường không cung cấp được tương thích xuôi và tương thích ngược.
- Các định dạng văn bản như JSON, XML và CSV rất phổ biến, và tính tương thích của chúng phụ thuộc vào cách bạn sử dụng chúng. Chúng có các ngôn ngữ lược đồ tùy chọn, đôi khi hữu ích và đôi khi lại là trở ngại. Các định dạng này khá mơ hồ về kiểu dữ liệu, nên bạn phải cẩn thận với những thứ như số và chuỗi nhị phân.
- Các định dạng nhị phân hướng lược đồ như Thrift, Protocol Buffers và Avro cho phép mã hóa gọn nhẹ, hiệu quả với ngữ nghĩa tương thích xuôi và tương thích ngược được định nghĩa rõ ràng. Các lược đồ có thể hữu ích cho việc làm tài liệu và sinh mã nguồn trong các ngôn ngữ định kiểu tĩnh. Tuy nhiên, chúng có nhược điểm là dữ liệu cần phải được giải mã trước khi con người có thể đọc được.

Chúng ta cũng đã thảo luận về một số phương thức luồng dữ liệu, minh họa các kịch bản khác nhau nơi việc mã hóa dữ liệu đóng vai trò quan trọng:

- **Cơ sở dữ liệu**, nơi tiến trình ghi vào cơ sở dữ liệu mã hóa dữ liệu và tiến trình đọc từ cơ sở dữ liệu giải mã nó.
- **RPC và REST API**, nơi máy khách mã hóa yêu cầu, máy chủ giải mã yêu cầu và mã hóa phản hồi, và cuối cùng máy khách giải mã phản hồi.
- **Truyền thông điệp bất đồng bộ** (sử dụng Message Broker hoặc actor), nơi các node giao tiếp bằng cách gửi cho nhau các thông điệp được mã hóa bởi bên gửi và giải mã bởi bên nhận.

Chúng ta có thể kết luận rằng chỉ cần cẩn trọng một chút, tính tương thích ngược/xuôi và nâng cấp cuốn chiếu hoàn toàn nằm trong tầm tay. Chúc cho quá trình tiến hóa ứng dụng của bạn diễn ra nhanh chóng và các đợt triển khai của bạn diễn ra thường xuyên.

## Tài liệu tham khảo

[1] “Java Object Serialization Specification,” docs.oracle.com, 2010.

[2] “Ruby 2.2.0 API Documentation,” ruby-doc.org, tháng 12 năm 2014.

[3] “The Python 3.4.3 Standard Library Reference Manual,” docs.python.org, tháng 2 năm 2015.

[4] “EsotericSoftware/kryo,” github.com, tháng 10 năm 2014.

[5] “CWE-502: Deserialization of Untrusted Data,” Common Weakness Enumeration, cwe.mitre.org, ngày 30 tháng 7 năm 2014.

[6] Steve Breen: “What Do WebLogic, WebSphere, JBoss, Jenkins, OpenNMS, and Your Application Have in Common? This Vulnerability,” foxglovesecurity.com, ngày 6 tháng 11 năm 2015.

[7] Patrick McKenzie: “What the Rails Security Issue Means for Your Startup,” kalzumeus.com, ngày 31 tháng 1 năm 2013.

[8] Eishay Smith: “jvm-serializers wiki,” github.com, tháng 11 năm 2014.

[9] “XML Is a Poor Copy of S-Expressions,” c2.com wiki.

[10] Matt Harris: “Snowflake: An Update and Some Very Important Information,” email gửi tới danh sách thư Twitter Development Talk, ngày 19 tháng 10 năm 2010.

[11] Shudi (Sandy) Gao, C. M. Sperberg-McQueen, và Henry S. Thompson: “XML Schema 1.1,” W3C Recommendation, tháng 5 năm 2001.

[12] Francis Galiegue, Kris Zyp, và Gary Court: “JSON Schema,” IETF Internet-Draft, tháng 2 năm 2013.

[13] Yakov Shafranovich: “RFC 4180: Common Format and MIME Type for Comma-Separated Values (CSV) Files,” tháng 10 năm 2005.

[14] “MessagePack Specification,” msgpack.org.

[15] Mark Slee, Aditya Agarwal, và Marc Kwiatkowski: “Thrift: Scalable Cross-Language Services Implementation,” báo cáo kỹ thuật của Facebook, tháng 4 năm 2007.

[16] “Protocol Buffers Developer Guide,” Google, Inc., developers.google.com.

[17] Igor Anishchenko: “Thrift vs Protocol Buffers vs Avro - Biased Comparison,” slideshare.net, ngày 17 tháng 9 năm 2012.

[18] “A Matrix of the Features Each Individual Language Library Supports,” wiki.apache.org.

[19] Martin Kleppmann: “Schema Evolution in Avro, Protocol Buffers and Thrift,” martin.kleppmann.com, ngày 5 tháng 12 năm 2012.

[20] “Apache Avro 1.7.7 Documentation,” avro.apache.org, tháng 7 năm 2014.

[21] Doug Cutting, Chad Walters, Jim Kellerman, et al.: “[PROPOSAL] New Subproject: Avro,” chuỗi email trên danh sách thư hadoop-general, mail-archives.apache.org, tháng 4 năm 2009.

[22] Tony Hoare: “Null References: The Billion Dollar Mistake,” tại QCon London, tháng 3 năm 2009.

[23] Aditya Auradkar và Tom Quiggle: “Introducing Espresso—LinkedIn’s Hot New Distributed Document Store,” engineering.linkedin.com, ngày 21 tháng 1 năm 2015.

[24] Jay Kreps: “Putting Apache Kafka to Use: A Practical Guide to Building a Stream Data Platform (Part 2),” blog.confluent.io, ngày 25 tháng 2 năm 2015.

[25] Gwen Shapira: “The Problem of Managing Schemas,” radar.oreilly.com, ngày 4 tháng 11 năm 2014.

[26] “Apache Pig 0.14.0 Documentation,” pig.apache.org, tháng 11 năm 2014.

[27] John Larmouth: *ASN.1 Complete*. Morgan Kaufmann, 1999. ISBN: 978-0-122-33435-1

[28] Russell Housley, Warwick Ford, Tim Polk, và David Solo: “RFC 2459: Internet X.509 Public Key Infrastructure: Certificate and CRL Profile,” IETF Network Working Group, Standards Track, tháng 1 năm 1999.

[29] Lev Walkin: “Question: Extensibility and Dropping Fields,” lionet.info, ngày 21 tháng 9 năm 2010.

[30] Jesse James Garrett: “Ajax: A New Approach to Web Applications,” adaptivepath.com, ngày 18 tháng 2 năm 2005.

[31] Sam Newman: *Building Microservices*. O’Reilly Media, 2015. ISBN: 978-1-491-95035-7

[32] Chris Richardson: “Microservices: Decomposing Applications for Deployability and Scalability,” infoq.com, ngày 25 tháng 5 năm 2014.

[33] Pat Helland: “Data on the Outside Versus Data on the Inside,” tại Hội nghị Hai năm một lần lần thứ 2 về Nghiên cứu Hệ thống Dữ liệu Tiên tiến (CIDR), tháng 1 năm 2005.

[34] Roy Thomas Fielding: “Architectural Styles and the Design of Network-Based Software Architectures,” Luận án Tiến sĩ, Đại học California, Irvine, 2000.

[35] Roy Thomas Fielding: “REST APIs Must Be Hypertext-Driven,” roy.gbiv.com, ngày 20 tháng 10 năm 2008.

[36] “REST in Peace, SOAP,” royal.pingdom.com, ngày 15 tháng 10 năm 2010.

[37] “Web Services Standards as of Q1 2007,” innoq.com, tháng 2 năm 2007.

[38] Pete Lacey: “The S Stands for Simple,” harmful.cat-v.org, ngày 15 tháng 11 năm 2006.

[39] Stefan Tilkov: “Interview: Pete Lacey Criticizes Web Services,” infoq.com, ngày 12 tháng 12 năm 2006.

[40] “OpenAPI Specification (fka Swagger RESTful API Documentation Specification) Version 2.0,” swagger.io, ngày 8 tháng 9 năm 2014.

[41] Michi Henning: “The Rise and Fall of CORBA,” *ACM Queue*, tập 4, số 5, trang 28–34, tháng 6 năm 2006. doi:10.1145/1142031.1142044

[42] Andrew D. Birrell và Bruce Jay Nelson: “Implementing Remote Procedure Calls,” *ACM Transactions on Computer Systems (TOCS)*, tập 2, số 1, trang 39–59, tháng 2 năm 1984. doi:10.1145/2080.357392

[43] Jim Waldo, Geoff Wyant, Ann Wollrath, và Sam Kendall: “A Note on Distributed Computing,” Sun Microsystems Laboratories, Inc., Báo cáo kỹ thuật TR-94-29, tháng 11 năm 1994.

[44] Steve Vinoski: “Convenience over Correctness,” *IEEE Internet Computing*, tập 12, số 4, trang 89–92, tháng 7 năm 2008. doi:10.1109/MIC.2008.75

[45] Marius Eriksen: “Your Server as a Function,” tại Hội thảo lần thứ 7 về Ngôn ngữ Lập trình và Hệ điều hành (PLOS), tháng 11 năm 2013. doi:10.1145/2525528.2525538

[46] “grpc-common Documentation,” Google, Inc., github.com, tháng 2 năm 2015.

[47] Aditya Narayan và Irina Singh: “Designing and Versioning Compatible Web Services,” ibm.com, ngày 28 tháng 3 năm 2007.

[48] Troy Hunt: “Your API Versioning Is Wrong, Which Is Why I Decided to Do It 3 Different Wrong Ways,” troyhunt.com, ngày 10 tháng 2 năm 2014.

[49] “API Upgrades,” Stripe, Inc., tháng 4 năm 2015.

[50] Jonas Bonér: “Upgrade in an Akka Cluster,” email gửi tới danh sách thư akka-user, grokbase.com, ngày 28 tháng 8 năm 2013.

[51] Philip A. Bernstein, Sergey Bykov, Alan Geller, et al.: “Orleans: Distributed Virtual Actors for Programmability and Scalability,” Báo cáo kỹ thuật của Microsoft Research MSR-TR-2014-41, tháng 3 năm 2014.

[52] “Microsoft Project Orleans Documentation,” Microsoft Research, dotnet.github.io, 2015.

[53] David Mercer, Sean Hinde, Yinso Chen, và Richard A O’Keefe: “beginner: Updating Data Structures,” chuỗi email trên danh sách thư erlang-questions, erlang.com, ngày 29 tháng 10 năm 2007.

[54] Fred Hebert: “Postscript: Maps,” learnyousomeerlang.com, ngày 9 tháng 4 năm 2014.
