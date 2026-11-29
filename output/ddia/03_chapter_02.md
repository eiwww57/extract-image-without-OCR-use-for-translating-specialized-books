# Chương 2: Mô hình Dữ liệu và Ngôn ngữ Truy vấn

> *"Giới hạn của ngôn ngữ chính là giới hạn của thế giới đối với tôi."*
> — Ludwig Wittgenstein, *Tractatus Logico-Philosophicus* (1922)

Mô hình dữ liệu (data model) có lẽ là phần quan trọng nhất trong việc phát triển phần mềm, bởi vì chúng có tầm ảnh hưởng sâu rộng: không chỉ lên cách phần mềm được viết ra, mà còn lên cách chúng ta tư duy về bài toán mình đang giải quyết.

Hầu hết các ứng dụng được xây dựng bằng cách xếp chồng một mô hình dữ liệu này lên trên một mô hình dữ liệu khác. Đối với mỗi tầng, câu hỏi cốt lõi là: nó được biểu diễn như thế nào theo tầng thấp hơn kế tiếp? Ví dụ:

1. Là một lập trình viên ứng dụng, bạn nhìn vào thế giới thực (nơi có con người, tổ chức, hàng hóa, hành động, dòng tiền, cảm biến, v.v.) và mô hình hóa nó dưới dạng các đối tượng (objects) hoặc cấu trúc dữ liệu (data structures), cùng các API thao tác trên những cấu trúc dữ liệu đó. Các cấu trúc này thường mang tính đặc thù cho ứng dụng của bạn.
2. Khi muốn lưu trữ những cấu trúc dữ liệu đó, bạn biểu diễn chúng dưới dạng một mô hình dữ liệu đa dụng (general-purpose data model), chẳng hạn như tài liệu JSON hoặc XML, các bảng trong cơ sở dữ liệu quan hệ, hoặc mô hình đồ thị.
3. Các kỹ sư xây dựng phần mềm cơ sở dữ liệu của bạn đã quyết định cách biểu diễn dữ liệu JSON/XML/quan hệ/đồ thị đó dưới dạng các byte trong bộ nhớ, trên đĩa hoặc qua mạng. Cách biểu diễn này cho phép dữ liệu được truy vấn, tìm kiếm, thao tác và xử lý theo nhiều cách khác nhau.
4. Ở các tầng thấp hơn nữa, các kỹ sư phần cứng đã tìm ra cách biểu diễn các byte dưới dạng dòng điện, xung ánh sáng, từ trường và nhiều thứ khác.

Trong một ứng dụng phức tạp có thể có nhiều tầng trung gian hơn, chẳng hạn như các API được xây dựng chồng lên các API khác, nhưng ý tưởng cơ bản vẫn giống nhau: mỗi tầng che giấu sự phức tạp của các tầng bên dưới nó bằng cách cung cấp một mô hình dữ liệu rõ ràng. Những lớp trừu tượng hóa (abstractions) này cho phép các nhóm người khác nhau — ví dụ như các kỹ sư tại nhà cung cấp cơ sở dữ liệu và các lập trình viên ứng dụng sử dụng cơ sở dữ liệu đó — làm việc cùng nhau một cách hiệu quả.

Có rất nhiều loại mô hình dữ liệu khác nhau, và mỗi mô hình dữ liệu đều hàm chứa những giả định về cách nó sẽ được sử dụng. Một số cách sử dụng thì dễ dàng và một số thì không được hỗ trợ; một số thao tác thì nhanh và một số lại hoạt động kém hiệu quả; một số phép biến đổi dữ liệu mang lại cảm giác tự nhiên và một số thì gượng gạo.

Có thể mất rất nhiều công sức để làm chủ chỉ một mô hình dữ liệu (hãy nghĩ xem có bao nhiêu cuốn sách viết về mô hình hóa dữ liệu quan hệ). Việc xây dựng phần mềm vốn đã đủ khó ngay cả khi chỉ làm việc với một mô hình dữ liệu mà không phải bận tâm đến cơ chế hoạt động bên trong của nó. Nhưng vì mô hình dữ liệu có ảnh hưởng sâu sắc đến những gì phần mềm phía trên nó có thể và không thể làm, điều quan trọng là phải chọn một mô hình phù hợp với ứng dụng.

Trong chương này, chúng ta sẽ xem xét một loạt các mô hình dữ liệu đa dụng để lưu trữ và truy vấn dữ liệu (điểm 2 trong danh sách trên). Cụ thể, chúng ta sẽ so sánh mô hình quan hệ (relational model), mô hình tài liệu (document model) và một vài mô hình dữ liệu dựa trên đồ thị (graph-based data model). Chúng ta cũng sẽ tìm hiểu các ngôn ngữ truy vấn (query language) khác nhau và so sánh các trường hợp sử dụng của chúng. Trong Chương 3, chúng ta sẽ thảo luận về cách các bộ máy lưu trữ (storage engines) hoạt động; tức là cách các mô hình dữ liệu này thực sự được hiện thực hóa (điểm 3 trong danh sách).

## Mô hình Quan hệ đối đầu Mô hình Tài liệu

Mô hình dữ liệu nổi tiếng nhất hiện nay có lẽ là mô hình của SQL, dựa trên mô hình quan hệ do Edgar Codd đề xuất vào năm 1970 [1]: dữ liệu được tổ chức thành các *quan hệ* (*relations*, được gọi là *bảng* — *tables* trong SQL), trong đó mỗi quan hệ là một tập hợp không có thứ tự các *bộ* (*tuples*, tức các *hàng* — *rows* trong SQL).

Mô hình quan hệ ban đầu là một đề xuất lý thuyết, và nhiều người vào thời điểm đó nghi ngờ liệu nó có thể được triển khai hiệu quả hay không. Tuy nhiên, đến giữa những năm 1980, các hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) và SQL đã trở thành công cụ được lựa chọn cho hầu hết những ai cần lưu trữ và truy vấn dữ liệu có cấu trúc đều đặn. Sự thống trị của cơ sở dữ liệu quan hệ đã kéo dài khoảng 25–30 năm — một quãng thời gian dài đằng đẵng trong lịch sử máy tính.

Nguồn gốc của cơ sở dữ liệu quan hệ nằm ở việc xử lý dữ liệu kinh doanh, vốn được thực hiện trên các máy tính lớn (mainframe) vào những năm 1960 và 1970. Các trường hợp sử dụng trông có vẻ bình thường dưới góc nhìn ngày nay: thường là xử lý giao dịch (nhập giao dịch bán hàng hoặc ngân hàng, đặt vé máy bay, quản lý tồn kho trong nhà kho) và xử lý theo lô (lập hóa đơn khách hàng, tính lương, báo cáo). Các cơ sở dữ liệu khác thời đó buộc lập trình viên ứng dụng phải suy nghĩ rất nhiều về cách biểu diễn dữ liệu bên trong cơ sở dữ liệu. Mục tiêu của mô hình quan hệ là che giấu chi tiết triển khai đó đằng sau một giao diện sạch sẽ hơn.

Qua nhiều năm, đã có nhiều cách tiếp cận cạnh tranh trong việc lưu trữ và truy vấn dữ liệu. Vào những năm 1970 và đầu những năm 1980, mô hình mạng (network model) và mô hình phân cấp (hierarchical model) là những lựa chọn thay thế chính, nhưng mô hình quan hệ đã vươn lên thống trị chúng. Cơ sở dữ liệu hướng đối tượng (object databases) xuất hiện rồi lại biến mất vào cuối những năm 1980 và đầu những năm 1990. Cơ sở dữ liệu XML xuất hiện vào đầu những năm 2000, nhưng chỉ được đón nhận ở một thị trường ngách. Mỗi đối thủ cạnh tranh với mô hình quan hệ đều tạo ra rất nhiều sự thổi phồng vào thời điểm của mình, nhưng không cái nào trụ vững được [2].

Khi máy tính trở nên mạnh mẽ hơn rất nhiều và được kết nối mạng với nhau, chúng bắt đầu được sử dụng cho những mục đích ngày càng đa dạng. Và đáng kinh ngạc thay, cơ sở dữ liệu quan hệ tỏ ra có khả năng tổng quát hóa rất tốt, vượt ra ngoài phạm vi ban đầu là xử lý dữ liệu kinh doanh, để phục vụ cho vô số trường hợp sử dụng khác nhau. Phần lớn những gì bạn thấy trên web ngày nay vẫn được vận hành bởi cơ sở dữ liệu quan hệ, từ xuất bản trực tuyến, diễn đàn thảo luận, mạng xã hội, thương mại điện tử, trò chơi, cho đến các ứng dụng năng suất dạng phần mềm như một dịch vụ (SaaS) và nhiều thứ khác nữa.

### Sự ra đời của NoSQL

Giờ đây, trong thập niên 2010, NoSQL là nỗ lực mới nhất nhằm lật đổ sự thống trị của mô hình quan hệ. Cái tên "NoSQL" thực ra khá đáng tiếc, vì nó không thực sự chỉ bất kỳ công nghệ cụ thể nào — ban đầu nó chỉ được dự định là một hashtag Twitter bắt tai cho một buổi gặp mặt về các cơ sở dữ liệu phi quan hệ, phân tán và mã nguồn mở vào năm 2009 [3]. Tuy vậy, thuật ngữ này đã chạm đúng tâm lý và nhanh chóng lan rộng trong cộng đồng startup web và xa hơn nữa. Một loạt hệ thống cơ sở dữ liệu thú vị hiện nay được gắn với hashtag `#NoSQL`, và nó đã được diễn giải lại thành *Not Only SQL* (Không chỉ có SQL) [4].

Có một số động lực thúc đẩy việc áp dụng cơ sở dữ liệu NoSQL, bao gồm:

- Nhu cầu về khả năng mở rộng (scalability) lớn hơn những gì cơ sở dữ liệu quan hệ có thể dễ dàng đạt được, bao gồm các tập dữ liệu rất lớn hoặc thông lượng (throughput) ghi rất cao.
- Sự ưa chuộng rộng rãi đối với phần mềm tự do và mã nguồn mở thay vì các sản phẩm cơ sở dữ liệu thương mại.
- Các thao tác truy vấn chuyên biệt không được mô hình quan hệ hỗ trợ tốt.
- Sự thất vọng với tính gò bó của các lược đồ (schema) quan hệ, và mong muốn có một mô hình dữ liệu năng động và giàu tính biểu đạt hơn [5].

Các ứng dụng khác nhau có những yêu cầu khác nhau, và lựa chọn công nghệ tốt nhất cho một trường hợp sử dụng này có thể rất khác so với lựa chọn tốt nhất cho một trường hợp sử dụng khác. Do đó, có khả năng là trong tương lai gần, cơ sở dữ liệu quan hệ sẽ tiếp tục được sử dụng song song với nhiều loại kho lưu trữ dữ liệu phi quan hệ khác nhau — một ý tưởng đôi khi được gọi là *lưu trữ đa ngôn ngữ* (*polyglot persistence*) [3].

### Sự bất tương thích giữa Đối tượng và Quan hệ

Hầu hết việc phát triển ứng dụng ngày nay được thực hiện bằng các ngôn ngữ lập trình hướng đối tượng, điều này dẫn đến một lời chỉ trích phổ biến đối với mô hình dữ liệu SQL: nếu dữ liệu được lưu trữ trong các bảng quan hệ, thì cần phải có một lớp biên dịch (translation layer) gượng gạo giữa các đối tượng trong mã ứng dụng và mô hình cơ sở dữ liệu gồm các bảng, hàng và cột. Sự đứt gãy giữa hai mô hình này đôi khi được gọi là *sự bất tương thích trở kháng* (*impedance mismatch*).[^1] Các framework ánh xạ quan hệ-đối tượng (Object-Relational Mapping — ORM) như ActiveRecord và Hibernate làm giảm lượng mã rập khuôn (boilerplate code) cần thiết cho lớp biên dịch này, nhưng chúng không thể che giấu hoàn toàn sự khác biệt giữa hai mô hình.

[^1]: Một thuật ngữ mượn từ kỹ thuật điện tử. Mỗi mạch điện đều có một trở kháng (impedance — sức cản đối với dòng điện xoay chiều) nhất định ở đầu vào và đầu ra. Khi bạn nối đầu ra của mạch này vào đầu vào của mạch khác, việc truyền tải công suất qua kết nối đạt mức tối đa nếu trở kháng đầu ra và đầu vào của hai mạch khớp nhau. Sự bất tương thích trở kháng có thể dẫn đến phản xạ tín hiệu và các rắc rối khác.

Ví dụ, Hình 2-1 minh họa cách một bản sơ yếu lý lịch (một hồ sơ LinkedIn) có thể được biểu diễn trong một lược đồ quan hệ. Toàn bộ hồ sơ có thể được định danh bằng một mã định danh duy nhất, `user_id`. Các trường như `first_name` và `last_name` xuất hiện đúng một lần cho mỗi người dùng, vì vậy chúng có thể được mô hình hóa thành các cột trong bảng `users`. Tuy nhiên, hầu hết mọi người từng có nhiều hơn một công việc trong sự nghiệp (`positions`), có số lượng giai đoạn học vấn (`education`) khác nhau và có số lượng thông tin liên hệ (`contact_info`) bất kỳ. Có một mối quan hệ một-nhiều (one-to-many) từ người dùng đến các mục này, và nó có thể được biểu diễn theo nhiều cách:

- Trong mô hình SQL truyền thống (trước SQL:1999), cách biểu diễn được chuẩn hóa phổ biến nhất là đặt `positions`, `education` và `contact_info` vào các bảng riêng biệt, với một khóa ngoại (foreign key) tham chiếu đến bảng `users`, như trong Hình 2-1.
- Các phiên bản sau của chuẩn SQL đã bổ sung hỗ trợ cho các kiểu dữ liệu có cấu trúc và dữ liệu XML; điều này cho phép dữ liệu đa giá trị được lưu trữ trong một hàng duy nhất, kèm theo hỗ trợ truy vấn và đánh chỉ mục (indexing) bên trong các tài liệu đó. Những tính năng này được hỗ trợ ở các mức độ khác nhau bởi Oracle, IBM DB2, MS SQL Server và PostgreSQL [6, 7]. Kiểu dữ liệu JSON cũng được hỗ trợ bởi một số cơ sở dữ liệu, bao gồm IBM DB2, MySQL và PostgreSQL [8].
- Tùy chọn thứ ba là mã hóa công việc, học vấn và thông tin liên hệ thành một tài liệu JSON hoặc XML, lưu trữ nó trong một cột văn bản của cơ sở dữ liệu và để ứng dụng tự diễn giải cấu trúc và nội dung của nó. Với cách thiết lập này, bạn thường không thể sử dụng cơ sở dữ liệu để truy vấn các giá trị bên trong cột đã mã hóa đó.

![Hình 2-1](images/fig_2_1.png)

*(Hình 2-1: Biểu diễn một hồ sơ LinkedIn bằng lược đồ quan hệ — gồm bảng `users`, `industries`, `regions`, `positions`, `education`, `contact_info`. Ảnh của Bill Gates từ Wikimedia Commons, Ricardo Stuckert, Agência Brasil.)*

Đối với một cấu trúc dữ liệu như sơ yếu lý lịch, vốn phần lớn là một tài liệu tự chứa (self-contained document), cách biểu diễn bằng JSON có thể khá phù hợp: xem Ví dụ 2-1. JSON có sức hấp dẫn là đơn giản hơn nhiều so với XML. Các cơ sở dữ liệu hướng tài liệu (document-oriented databases) như MongoDB [9], RethinkDB [10], CouchDB [11] và Espresso [12] hỗ trợ mô hình dữ liệu này.

**Ví dụ 2-1. Biểu diễn một hồ sơ LinkedIn dưới dạng tài liệu JSON**

> `{`
> `  "user_id": 251,`
> `  "first_name": "Bill",`
> `  "last_name": "Gates",`
> `  "summary": "Co-chair of the Bill & Melinda Gates... Active blogger.",`
> `  "region_id": "us:91",`
> `  "industry_id": 131,`
> `  "photo_url": "/p/7/000/253/05b/308dd6e.jpg",`
> `  "positions": [`
> `    {"job_title": "Co-chair", "organization": "Bill & Melinda Gates Foundation"},`
> `    {"job_title": "Co-founder, Chairman", "organization": "Microsoft"}`
> `  ],`
> `  "education": [`
> `    {"school_name": "Harvard University", "start": 1973, "end": 1975},`
> `    {"school_name": "Lakeside School, Seattle", "start": null, "end": null}`
> `  ],`
> `  "contact_info": {`
> `    "blog": "http://thegatesnotes.com",`
> `    "twitter": "http://twitter.com/BillGates"`
> `  }`
> `}`

Một số lập trình viên cảm thấy mô hình JSON làm giảm sự bất tương thích trở kháng giữa mã ứng dụng và tầng lưu trữ. Tuy nhiên, như chúng ta sẽ thấy ở Chương 4, cũng có những vấn đề với JSON khi dùng làm định dạng mã hóa dữ liệu. Việc thiếu lược đồ thường được nêu ra như một lợi thế; chúng ta sẽ thảo luận điều này trong mục "Tính linh hoạt của lược đồ trong mô hình tài liệu".

Cách biểu diễn JSON có tính cục bộ (locality) tốt hơn so với lược đồ đa bảng trong Hình 2-1. Nếu bạn muốn lấy một hồ sơ trong ví dụ quan hệ, bạn cần thực hiện nhiều truy vấn (truy vấn từng bảng theo `user_id`) hoặc thực hiện một phép nối đa chiều (multiway join) lộn xộn giữa bảng `users` và các bảng phụ thuộc của nó. Trong cách biểu diễn JSON, tất cả thông tin liên quan đều nằm ở một chỗ, và chỉ một truy vấn là đủ.

Các mối quan hệ một-nhiều từ hồ sơ người dùng đến các vị trí công việc, lịch sử học vấn và thông tin liên hệ ngụ ý một cấu trúc cây trong dữ liệu, và cách biểu diễn JSON làm cho cấu trúc cây này trở nên tường minh (xem Hình 2-2).

![Hình 2-2](images/fig_2_2.png)

*(Hình 2-2: Các mối quan hệ một-nhiều tạo thành một cấu trúc cây.)*

### Mối quan hệ Nhiều-Một và Nhiều-Nhiều

Trong Ví dụ 2-1 ở phần trước, `region_id` và `industry_id` được đưa ra dưới dạng các ID, chứ không phải các chuỗi văn bản thuần túy `"Greater Seattle Area"` và `"Philanthropy"`. Tại sao lại như vậy?

Nếu giao diện người dùng có các trường nhập văn bản tự do để nhập khu vực và ngành nghề, thì việc lưu trữ chúng dưới dạng chuỗi văn bản thuần túy là hợp lý. Nhưng có những lợi thế khi có danh sách chuẩn hóa cho các khu vực địa lý và ngành nghề, đồng thời cho phép người dùng chọn từ danh sách thả xuống hoặc trình tự động hoàn thành:

- Phong cách và chính tả nhất quán trên tất cả các hồ sơ
- Tránh sự nhập nhằng (ví dụ: nếu có nhiều thành phố trùng tên)
- Dễ dàng cập nhật — tên chỉ được lưu ở một nơi duy nhất, nên dễ dàng cập nhật đồng loạt nếu có lúc cần thay đổi (ví dụ: đổi tên thành phố do sự kiện chính trị)
- Hỗ trợ bản địa hóa (localization) — khi trang web được dịch sang ngôn ngữ khác, các danh sách chuẩn hóa có thể được bản địa hóa, nhờ đó khu vực và ngành nghề có thể hiển thị theo ngôn ngữ của người xem
- Tìm kiếm tốt hơn — ví dụ: tìm kiếm các nhà từ thiện ở bang Washington có thể khớp với hồ sơ này, vì danh sách khu vực có thể mã hóa thông tin rằng Seattle nằm ở Washington (điều không thể thấy rõ từ chuỗi `"Greater Seattle Area"`)

Việc bạn lưu một ID hay một chuỗi văn bản là bài toán về sự trùng lặp dữ liệu. Khi bạn dùng một ID, thông tin có ý nghĩa đối với con người (chẳng hạn như từ *Philanthropy*) chỉ được lưu ở một nơi duy nhất, và mọi thứ tham chiếu tới nó đều dùng một ID (thứ chỉ có ý nghĩa bên trong cơ sở dữ liệu). Khi bạn lưu trực tiếp văn bản, bạn đang nhân bản thông tin có ý nghĩa với con người đó trong mọi bản ghi sử dụng nó.

Lợi thế của việc dùng ID là vì nó không có ý nghĩa đối với con người, nên nó không bao giờ cần phải thay đổi: ID có thể giữ nguyên ngay cả khi thông tin mà nó định danh thay đổi. Bất cứ thứ gì có ý nghĩa với con người đều có thể cần thay đổi vào lúc nào đó trong tương lai — và nếu thông tin đó bị trùng lặp, tất cả các bản sao dư thừa đều phải được cập nhật. Điều đó gây ra chi phí phụ trội khi ghi (write overhead), và tiềm ẩn rủi ro mất nhất quán (nơi một số bản sao của thông tin được cập nhật nhưng số khác thì không). Loại bỏ sự trùng lặp như vậy là ý tưởng cốt lõi đằng sau việc *chuẩn hóa* (*normalization*) trong cơ sở dữ liệu.[^2]

[^2]: Tài liệu về mô hình quan hệ phân biệt nhiều dạng chuẩn (normal form) khác nhau, nhưng sự phân biệt đó ít có giá trị thực tiễn. Theo nguyên tắc chung, nếu bạn đang nhân bản những giá trị vốn có thể lưu trữ ở chỉ một nơi duy nhất, thì lược đồ đó chưa được chuẩn hóa.

Các quản trị viên cơ sở dữ liệu và lập trình viên rất thích tranh luận về chuẩn hóa và phi chuẩn hóa (denormalization), nhưng chúng ta sẽ tạm gác phán xét lại ở đây. Trong Phần III của cuốn sách này, chúng ta sẽ quay lại chủ đề này và khám phá các cách tiếp cận có hệ thống để xử lý bộ nhớ đệm (Cache), phi chuẩn hóa và dữ liệu dẫn xuất (derived data).

Không may là việc chuẩn hóa dữ liệu này đòi hỏi các mối quan hệ *nhiều-một* (*many-to-one*) (nhiều người sống ở một khu vực cụ thể, nhiều người làm việc trong một ngành nghề cụ thể), điều không khớp một cách tự nhiên với mô hình tài liệu. Trong cơ sở dữ liệu quan hệ, việc tham chiếu đến các hàng ở bảng khác bằng ID là chuyện bình thường, bởi vì các phép nối (join) rất dễ dàng. Trong cơ sở dữ liệu tài liệu, phép nối không cần thiết cho cấu trúc cây một-nhiều, và khả năng hỗ trợ phép nối thường yếu.[^3]

[^3]: Tại thời điểm viết sách, phép nối được hỗ trợ trong RethinkDB, không được hỗ trợ trong MongoDB, và chỉ được hỗ trợ trong các view khai báo trước ở CouchDB.

Nếu bản thân cơ sở dữ liệu không hỗ trợ phép nối, bạn phải mô phỏng phép nối trong mã ứng dụng bằng cách thực hiện nhiều truy vấn tới cơ sở dữ liệu. (Trong trường hợp này, danh sách khu vực và ngành nghề có lẽ đủ nhỏ và ít thay đổi để ứng dụng có thể giữ luôn chúng trong bộ nhớ. Nhưng dù vậy, công việc thực hiện phép nối đã bị đẩy từ cơ sở dữ liệu sang mã ứng dụng.)

Hơn nữa, ngay cả khi phiên bản ban đầu của một ứng dụng khớp tốt với mô hình tài liệu không cần phép nối, dữ liệu có xu hướng trở nên liên kết chặt chẽ hơn khi các tính năng mới được bổ sung vào ứng dụng. Ví dụ, hãy xem xét một số thay đổi chúng ta có thể thực hiện đối với ví dụ sơ yếu lý lịch:

*Tổ chức và trường học dưới dạng thực thể (entities)*
: Trong phần mô tả trước đó, `organization` (công ty nơi người dùng từng làm việc) và `school_name` (nơi họ theo học) chỉ là các chuỗi ký tự. Có lẽ chúng nên là các tham chiếu đến thực thể thì hơn? Khi đó mỗi tổ chức, trường học hoặc đại học có thể có trang web riêng (với logo, bảng tin, v.v.); mỗi sơ yếu lý lịch có thể liên kết đến các tổ chức và trường học mà nó nhắc tới, đồng thời hiển thị logo và các thông tin khác của chúng (xem Hình 2-3 để thấy một ví dụ từ LinkedIn).

*Lời giới thiệu (Recommendations)*
: Giả sử bạn muốn thêm một tính năng mới: một người dùng có thể viết lời giới thiệu cho người dùng khác. Lời giới thiệu được hiển thị trên sơ yếu lý lịch của người được giới thiệu, cùng với tên và ảnh của người viết lời giới thiệu. Nếu người viết lời giới thiệu cập nhật ảnh đại diện, mọi lời giới thiệu họ từng viết cần phản ánh bức ảnh mới. Do đó, lời giới thiệu nên có một tham chiếu tới hồ sơ của tác giả.

![Hình 2-3](images/fig_2_3.png)

*(Hình 2-3: Tên công ty không chỉ là một chuỗi ký tự, mà là một liên kết tới thực thể công ty. Ảnh chụp màn hình từ linkedin.com.)*

![Hình 2-4](images/fig_2_4.png)

Hình 2-4 minh họa cách các tính năng mới này đòi hỏi các mối quan hệ *nhiều-nhiều* (*many-to-many*). Dữ liệu bên trong mỗi hình chữ nhật nét đứt có thể được gom vào một tài liệu, nhưng các tham chiếu đến tổ chức, trường học và những người dùng khác cần được biểu diễn dưới dạng tham chiếu, và đòi hỏi phép nối khi truy vấn.

*(Hình 2-4: Mở rộng sơ yếu lý lịch với các mối quan hệ nhiều-nhiều.)*

### Liệu Cơ sở dữ liệu Tài liệu có đang Lặp lại Lịch sử?

Trong khi các mối quan hệ nhiều-nhiều và phép nối được sử dụng thường xuyên trong cơ sở dữ liệu quan hệ, cơ sở dữ liệu tài liệu và NoSQL đã khơi lại cuộc tranh luận về cách tốt nhất để biểu diễn các mối quan hệ như vậy trong một cơ sở dữ liệu. Cuộc tranh luận này còn lâu đời hơn NoSQL rất nhiều — thực tế, nó bắt nguồn từ những hệ thống cơ sở dữ liệu máy tính đầu tiên.

Cơ sở dữ liệu phổ biến nhất cho việc xử lý dữ liệu kinh doanh vào những năm 1970 là Information Management System (IMS) của IBM, ban đầu được phát triển để quản lý tồn kho trong chương trình không gian Apollo và lần đầu phát hành thương mại vào năm 1968 [13]. Hệ thống này vẫn được sử dụng và bảo trì cho đến ngày nay, chạy trên hệ điều hành OS/390 của các máy tính lớn IBM [14].

Thiết kế của IMS sử dụng một mô hình dữ liệu khá đơn giản gọi là *mô hình phân cấp* (*hierarchical model*), vốn có một số điểm tương đồng đáng kinh ngạc với mô hình JSON được sử dụng bởi các cơ sở dữ liệu tài liệu [2]. Nó biểu diễn toàn bộ dữ liệu dưới dạng một cây gồm các bản ghi lồng trong các bản ghi khác, rất giống với cấu trúc JSON ở Hình 2-2.

Giống như cơ sở dữ liệu tài liệu, IMS hoạt động tốt với các mối quan hệ một-nhiều, nhưng nó khiến các mối quan hệ nhiều-nhiều trở nên khó khăn, và nó không hỗ trợ phép nối. Các lập trình viên phải quyết định xem nên nhân bản (phi chuẩn hóa) dữ liệu hay tự giải quyết thủ công các tham chiếu từ bản ghi này sang bản ghi khác. Những vấn đề của thập niên 1960 và 1970 này rất giống với những vấn đề mà các lập trình viên đang gặp phải với cơ sở dữ liệu tài liệu ngày nay [15].

Nhiều giải pháp đã được đề xuất để khắc phục các hạn chế của mô hình phân cấp. Hai giải pháp nổi bật nhất là *mô hình quan hệ* (thứ đã trở thành SQL và thống trị thế giới) và *mô hình mạng* (*network model*, ban đầu có lượng người theo đuổi lớn nhưng cuối cùng lại rơi vào quên lãng). "Cuộc đại tranh luận" giữa hai phe này kéo dài suốt phần lớn thập niên 1970 [2]. Vì vấn đề mà hai mô hình đó giải quyết vẫn còn nguyên tính thời sự ngày nay, thật đáng giá để nhìn lại ngắn gọn cuộc tranh luận này dưới góc nhìn hiện đại.

#### Mô hình mạng

Mô hình mạng được chuẩn hóa bởi một ủy ban gọi là Conference on Data Systems Languages (CODASYL) và được nhiều nhà cung cấp cơ sở dữ liệu khác nhau triển khai; nó còn được biết đến với tên gọi *mô hình CODASYL* [16].

Mô hình CODASYL là một sự tổng quát hóa của mô hình phân cấp. Trong cấu trúc cây của mô hình phân cấp, mỗi bản ghi có đúng một bản ghi cha; trong mô hình mạng, một bản ghi có thể có nhiều bản ghi cha. Ví dụ, có thể có một bản ghi duy nhất cho khu vực `"Greater Seattle Area"`, và mọi người dùng sống trong khu vực đó đều có thể liên kết tới nó. Điều này cho phép mô hình hóa các mối quan hệ nhiều-một và nhiều-nhiều.

Các liên kết giữa các bản ghi trong mô hình mạng không phải là khóa ngoại, mà giống như các con trỏ trong ngôn ngữ lập trình hơn (trong khi vẫn được lưu trên đĩa). Cách duy nhất để truy cập một bản ghi là đi theo một con đường từ bản ghi gốc dọc theo các chuỗi liên kết này. Cách này được gọi là *đường dẫn truy cập* (*access path*).

Trong trường hợp đơn giản nhất, một đường dẫn truy cập có thể giống như việc duyệt một danh sách liên kết: bắt đầu từ đầu danh sách, và xem xét từng bản ghi một cho đến khi tìm thấy bản ghi bạn muốn. Nhưng trong một thế giới của các mối quan hệ nhiều-nhiều, nhiều đường dẫn khác nhau có thể dẫn đến cùng một bản ghi, và lập trình viên làm việc với mô hình mạng phải tự ghi nhớ các đường dẫn truy cập khác nhau này trong đầu.

Một truy vấn trong CODASYL được thực hiện bằng cách di chuyển một con trỏ (cursor) qua cơ sở dữ liệu thông qua việc lặp qua các danh sách bản ghi và đi theo các đường dẫn truy cập. Nếu một bản ghi có nhiều bản ghi cha (tức nhiều con trỏ đi vào từ các bản ghi khác), mã ứng dụng phải theo dõi tất cả các mối quan hệ khác nhau đó. Ngay cả các thành viên ủy ban CODASYL cũng thừa nhận rằng việc này giống như đang điều hướng trong một không gian dữ liệu n-chiều [17].

Mặc dù việc chọn đường dẫn truy cập thủ công có thể tận dụng tối đa năng lực phần cứng rất hạn chế vào những năm 1970 (chẳng hạn như ổ băng từ, vốn có thời gian tìm kiếm cực kỳ chậm), vấn đề là chúng khiến mã nguồn truy vấn và cập nhật cơ sở dữ liệu trở nên phức tạp và cứng nhắc. Với cả mô hình phân cấp lẫn mô hình mạng, nếu bạn không có một đường dẫn tới dữ liệu mình muốn, bạn sẽ rơi vào tình thế khó khăn. Bạn có thể thay đổi các đường dẫn truy cập, nhưng sau đó bạn phải rà soát hàng loạt mã truy vấn cơ sở dữ liệu viết tay và viết lại để xử lý các đường dẫn truy cập mới. Việc thay đổi mô hình dữ liệu của ứng dụng trở nên vô cùng khó khăn.

#### Mô hình quan hệ

Ngược lại, những gì mô hình quan hệ làm là bày tất cả dữ liệu ra một cách công khai: một quan hệ (bảng) đơn giản chỉ là một tập hợp các bộ (hàng), và chỉ có vậy. Không có cấu trúc lồng ghép mê cung, không có đường dẫn truy cập phức tạp nào phải lần theo nếu bạn muốn xem dữ liệu. Bạn có thể đọc bất kỳ hoặc tất cả các hàng trong một bảng, chọn ra những hàng khớp với một điều kiện tùy ý. Bạn có thể đọc một hàng cụ thể bằng cách chỉ định một số cột làm khóa và đối chiếu theo chúng. Bạn có thể chèn một hàng mới vào bất kỳ bảng nào mà không phải lo lắng về các mối quan hệ khóa ngoại đi tới và đi từ các bảng khác.[^4]

[^4]: Ràng buộc khóa ngoại cho phép bạn giới hạn các sửa đổi, nhưng những ràng buộc như vậy không phải là điều bắt buộc của mô hình quan hệ. Ngay cả khi có ràng buộc, các phép nối trên khóa ngoại được thực hiện vào *thời điểm truy vấn* (*query time*), trong khi ở CODASYL, phép nối thực chất được thực hiện vào *thời điểm chèn* (*insert time*).

Trong một cơ sở dữ liệu quan hệ, *bộ tối ưu hóa truy vấn* (*query optimizer*) tự động quyết định phần nào của truy vấn được thực thi theo thứ tự nào, và sử dụng chỉ mục nào. Những lựa chọn đó thực chất chính là "đường dẫn truy cập", nhưng điểm khác biệt lớn là chúng được thực hiện tự động bởi bộ tối ưu hóa truy vấn chứ không phải bởi lập trình viên ứng dụng, nên chúng ta hiếm khi cần phải nghĩ về chúng.

Nếu bạn muốn truy vấn dữ liệu theo những cách mới, bạn chỉ cần khai báo một chỉ mục mới, và các truy vấn sẽ tự động sử dụng bất kỳ chỉ mục nào phù hợp nhất. Bạn không cần phải thay đổi các câu truy vấn của mình để tận dụng một chỉ mục mới. (Xem thêm "Ngôn ngữ Truy vấn cho Dữ liệu".) Nhờ vậy, mô hình quan hệ giúp việc thêm các tính năng mới vào ứng dụng trở nên dễ dàng hơn nhiều.

Các bộ tối ưu hóa truy vấn cho cơ sở dữ liệu quan hệ là những cỗ máy phức tạp, và chúng đã tiêu tốn nhiều năm nỗ lực nghiên cứu và phát triển [18]. Nhưng một nhận thức sâu sắc của mô hình quan hệ là: bạn chỉ cần xây dựng một bộ tối ưu hóa truy vấn một lần, và sau đó mọi ứng dụng sử dụng cơ sở dữ liệu đều có thể hưởng lợi từ nó. Nếu bạn không có bộ tối ưu hóa truy vấn, việc viết tay các đường dẫn truy cập cho một truy vấn cụ thể sẽ dễ hơn là viết một bộ tối ưu hóa đa dụng — nhưng giải pháp đa dụng sẽ chiến thắng về lâu dài.

#### So sánh với cơ sở dữ liệu tài liệu

Cơ sở dữ liệu tài liệu đã quay trở lại với mô hình phân cấp ở một khía cạnh: lưu trữ các bản ghi lồng nhau (các mối quan hệ một-nhiều, như `positions`, `education` và `contact_info` trong Hình 2-1) ngay bên trong bản ghi cha của chúng thay vì ở một bảng riêng biệt.

Tuy nhiên, khi nói đến việc biểu diễn các mối quan hệ nhiều-một và nhiều-nhiều, cơ sở dữ liệu quan hệ và tài liệu không khác nhau về bản chất: trong cả hai trường hợp, mục liên quan được tham chiếu bằng một mã định danh duy nhất, gọi là *khóa ngoại* (*foreign key*) trong mô hình quan hệ và *tham chiếu tài liệu* (*document reference*) trong mô hình tài liệu [9]. Mã định danh đó được phân giải tại thời điểm đọc bằng cách sử dụng phép nối hoặc các truy vấn tiếp theo. Cho đến nay, các cơ sở dữ liệu tài liệu vẫn chưa đi theo vết xe đổ của CODASYL.

### Cơ sở dữ liệu Quan hệ đối đầu Tài liệu ngày nay

Có nhiều điểm khác biệt cần cân nhắc khi so sánh cơ sở dữ liệu quan hệ với cơ sở dữ liệu tài liệu, bao gồm các đặc tính về khả năng chịu lỗi (fault tolerance — xem Chương 5) và cách xử lý đồng thời (concurrency — xem Chương 7). Trong chương này, chúng ta sẽ chỉ tập trung vào những khác biệt trong mô hình dữ liệu.

Những lập luận chính ủng hộ mô hình dữ liệu tài liệu là tính linh hoạt của lược đồ, hiệu năng tốt hơn nhờ tính cục bộ, và việc đối với một số ứng dụng, nó gần gũi hơn với các cấu trúc dữ liệu được sử dụng bởi ứng dụng. Mô hình quan hệ đáp trả bằng cách cung cấp hỗ trợ tốt hơn cho các phép nối, cũng như các mối quan hệ nhiều-một và nhiều-nhiều.

#### Mô hình dữ liệu nào dẫn đến mã ứng dụng đơn giản hơn?

Nếu dữ liệu trong ứng dụng của bạn có cấu trúc giống tài liệu (tức là một cây các mối quan hệ một-nhiều, nơi thường toàn bộ cây được tải lên cùng một lúc), thì có lẽ nên sử dụng mô hình tài liệu. Kỹ thuật quan hệ gọi là *chia nhỏ* (*shredding*) — tách một cấu trúc giống tài liệu thành nhiều bảng (như `positions`, `education` và `contact_info` trong Hình 2-1) — có thể dẫn đến các lược đồ cồng kềnh và mã ứng dụng phức tạp không cần thiết.

Mô hình tài liệu cũng có những hạn chế: ví dụ, bạn không thể tham chiếu trực tiếp tới một mục lồng bên trong một tài liệu, mà thay vào đó bạn phải nói một câu đại loại như "mục thứ hai trong danh sách `positions` của người dùng `251`" (rất giống với một đường dẫn truy cập trong mô hình phân cấp). Tuy nhiên, miễn là các tài liệu không lồng nhau quá sâu, điều đó thường không phải là vấn đề.

Việc hỗ trợ kém cho phép nối trong các cơ sở dữ liệu tài liệu có thể là vấn đề hoặc không, tùy thuộc vào ứng dụng. Ví dụ, các mối quan hệ nhiều-nhiều có thể chẳng bao giờ cần thiết trong một ứng dụng phân tích sử dụng cơ sở dữ liệu tài liệu để ghi lại sự kiện nào đã xảy ra vào thời điểm nào [19].

Tuy nhiên, nếu ứng dụng của bạn thực sự sử dụng các mối quan hệ nhiều-nhiều, mô hình tài liệu trở nên kém hấp dẫn hơn. Có thể giảm nhu cầu dùng phép nối bằng cách phi chuẩn hóa, nhưng khi đó mã ứng dụng cần làm thêm việc để giữ cho dữ liệu phi chuẩn hóa được nhất quán. Phép nối có thể được mô phỏng trong mã ứng dụng bằng cách gửi nhiều yêu cầu tới cơ sở dữ liệu, nhưng điều đó cũng đẩy sự phức tạp vào ứng dụng và thường chậm hơn một phép nối được thực hiện bởi mã chuyên dụng bên trong cơ sở dữ liệu. Trong những trường hợp như vậy, việc sử dụng mô hình tài liệu có thể dẫn đến mã ứng dụng phức tạp hơn đáng kể và hiệu năng kém hơn [15].

Không thể nói chung chung rằng mô hình dữ liệu nào dẫn đến mã ứng dụng đơn giản hơn; điều đó phụ thuộc vào loại mối quan hệ tồn tại giữa các mục dữ liệu. Đối với dữ liệu có tính liên kết cao, mô hình tài liệu trở nên gượng gạo, mô hình quan hệ ở mức chấp nhận được, và các mô hình đồ thị (xem mục "Mô hình Dữ liệu dạng Đồ thị") là tự nhiên nhất.


#### Tính linh hoạt của lược đồ trong mô hình tài liệu

Hầu hết các cơ sở dữ liệu tài liệu, cũng như phần hỗ trợ JSON trong cơ sở dữ liệu quan hệ, không áp đặt bất kỳ lược đồ nào lên dữ liệu trong các tài liệu. Hỗ trợ XML trong cơ sở dữ liệu quan hệ thường đi kèm với tùy chọn kiểm tra hợp lệ lược đồ (schema validation). Không có lược đồ nghĩa là có thể thêm các khóa (key) và giá trị (value) tùy ý vào một tài liệu, và khi đọc, phía client không có sự đảm bảo nào về việc tài liệu có thể chứa những trường nào.

Cơ sở dữ liệu tài liệu đôi khi được gọi là *không lược đồ* (*schemaless*), nhưng cách gọi đó dễ gây hiểu lầm, vì mã nguồn đọc dữ liệu thường giả định một loại cấu trúc nào đó — tức là có một lược đồ ngầm định, chỉ là nó không bị cơ sở dữ liệu cưỡng chế mà thôi [20]. Một thuật ngữ chính xác hơn là *lược đồ khi đọc* (*schema-on-read* — cấu trúc của dữ liệu mang tính ngầm định, và chỉ được diễn giải khi dữ liệu được đọc), đối lập với *lược đồ khi ghi* (*schema-on-write* — cách tiếp cận truyền thống của cơ sở dữ liệu quan hệ, nơi lược đồ mang tính tường minh và cơ sở dữ liệu đảm bảo mọi dữ liệu được ghi vào đều tuân thủ nó) [21].

Lược đồ khi đọc tương tự như kiểm tra kiểu động (dynamic/runtime type checking) trong các ngôn ngữ lập trình, trong khi lược đồ khi ghi tương tự như kiểm tra kiểu tĩnh (static/compile-time type checking). Cũng giống như những người ủng hộ kiểm tra kiểu tĩnh và kiểm tra kiểu động luôn tranh luận gay gắt về ưu nhược điểm của từng bên [22], việc cưỡng chế lược đồ trong cơ sở dữ liệu là một chủ đề gây nhiều tranh cãi, và nhìn chung không có câu trả lời nào là hoàn toàn đúng hay sai.

Sự khác biệt giữa hai cách tiếp cận đặc biệt dễ nhận thấy trong những tình huống mà ứng dụng muốn thay đổi định dạng dữ liệu của mình. Ví dụ, giả sử hiện tại bạn đang lưu tên đầy đủ của mỗi người dùng trong một trường duy nhất, và thay vào đó bạn muốn lưu riêng tên (`first_name`) và họ (`last_name`) [23]. Trong một cơ sở dữ liệu tài liệu, bạn chỉ việc bắt đầu ghi các tài liệu mới với các trường mới và viết mã trong ứng dụng để xử lý trường hợp khi các tài liệu cũ được đọc lên. Ví dụ:

> `if (user && user.name && !user.first_name) {`
> `  // Các tài liệu được ghi trước ngày 8 tháng 12 năm 2013 không có first_name`
> `  user.first_name = user.name.split(" ")[0];`
> `}`

Mặt khác, trong một lược đồ cơ sở dữ liệu "kiểu tĩnh", bạn thường sẽ thực hiện một quá trình di chuyển dữ liệu (migration) kiểu như sau:

> `ALTER TABLE users ADD COLUMN first_name text;`
> `UPDATE users SET first_name = split_part(name, ' ', 1); -- PostgreSQL`
> `UPDATE users SET first_name = substring_index(name, ' ', 1); -- MySQL`

Việc thay đổi lược đồ mang tiếng là chậm và đòi hỏi thời gian ngừng hoạt động (downtime). Tiếng xấu này không hoàn toàn xác đáng: hầu hết các hệ quản trị cơ sở dữ liệu quan hệ thực thi câu lệnh `ALTER TABLE` chỉ trong vài mili-giây. MySQL là một ngoại lệ đáng chú ý — nó sao chép toàn bộ bảng khi chạy `ALTER TABLE`, điều có thể đồng nghĩa với hàng phút hoặc thậm chí hàng giờ ngừng hoạt động khi sửa đổi một bảng lớn — mặc dù có nhiều công cụ khác nhau để khắc phục hạn chế này [24, 25, 26].

Việc chạy câu lệnh `UPDATE` trên một bảng lớn có khả năng sẽ chậm trên bất kỳ cơ sở dữ liệu nào, vì mọi hàng đều cần phải được ghi lại. Nếu điều đó không thể chấp nhận được, ứng dụng có thể để `first_name` ở giá trị mặc định là `NULL` và điền nó vào lúc đọc, giống như cách làm với cơ sở dữ liệu tài liệu.

Cách tiếp cận lược đồ khi đọc có lợi thế nếu các mục trong tập hợp (collection) không có cùng một cấu trúc vì một lý do nào đó (tức là dữ liệu không đồng nhất — heterogeneous) — chẳng hạn vì:

- Có rất nhiều loại đối tượng khác nhau, và việc đặt từng loại đối tượng vào một bảng riêng là không thực tế.
- Cấu trúc của dữ liệu được quyết định bởi các hệ thống bên ngoài mà bạn không kiểm soát được và có thể thay đổi bất cứ lúc nào.

Trong những tình huống như thế này, một lược đồ có thể gây hại nhiều hơn là có lợi, và các tài liệu không lược đồ có thể là một mô hình dữ liệu tự nhiên hơn nhiều. Nhưng trong trường hợp tất cả các bản ghi được kỳ vọng có cùng một cấu trúc, lược đồ là một cơ chế hữu ích để làm tài liệu và cưỡng chế cấu trúc đó. Chúng ta sẽ thảo luận chi tiết hơn về lược đồ và sự tiến hóa của lược đồ (schema evolution) trong Chương 4.

#### Tính cục bộ của dữ liệu cho các truy vấn

Một tài liệu thường được lưu trữ dưới dạng một chuỗi liên tục duy nhất, được mã hóa thành JSON, XML hoặc một biến thể nhị phân của chúng (chẳng hạn như BSON của MongoDB). Nếu ứng dụng của bạn thường xuyên cần truy cập toàn bộ tài liệu (ví dụ: để kết xuất nó lên một trang web), sẽ có lợi thế về hiệu năng nhờ *tính cục bộ lưu trữ* (*storage locality*) này. Nếu dữ liệu bị chia tách qua nhiều bảng, như trong Hình 2-1, cần phải thực hiện nhiều lượt tra cứu chỉ mục để truy xuất tất cả, điều này có thể đòi hỏi nhiều lần tìm kiếm trên đĩa (disk seeks) hơn và tốn nhiều thời gian hơn.

Lợi thế về tính cục bộ chỉ áp dụng nếu bạn cần phần lớn nội dung của tài liệu cùng một lúc. Cơ sở dữ liệu thường cần nạp toàn bộ tài liệu, ngay cả khi bạn chỉ truy cập một phần nhỏ của nó, điều này có thể gây lãng phí đối với các tài liệu lớn. Khi cập nhật một tài liệu, toàn bộ tài liệu thường phải được ghi lại — chỉ những sửa đổi không làm thay đổi kích thước mã hóa của tài liệu mới có thể dễ dàng thực hiện tại chỗ (in place) [19]. Vì những lý do này, người ta thường khuyến nghị bạn nên giữ cho tài liệu khá nhỏ và tránh các thao tác ghi làm tăng kích thước tài liệu [9]. Những hạn chế về hiệu năng này làm thu hẹp đáng kể tập hợp các tình huống mà cơ sở dữ liệu tài liệu phát huy tác dụng.

Cũng cần chỉ ra rằng ý tưởng gom dữ liệu liên quan lại với nhau để có tính cục bộ không chỉ giới hạn ở mô hình tài liệu. Ví dụ, cơ sở dữ liệu Spanner của Google cung cấp các đặc tính cục bộ tương tự trong một mô hình dữ liệu quan hệ, bằng cách cho phép lược đồ khai báo rằng các hàng của một bảng nên được xen kẽ (interleaved / lồng ghép) bên trong một bảng cha [27]. Oracle cũng cho phép điều tương tự, sử dụng tính năng gọi là *multi-table index cluster tables* [28]. Khái niệm *họ cột* (*column-family*) trong mô hình dữ liệu Bigtable (được sử dụng trong Cassandra và HBase) cũng có mục đích tương tự là quản lý tính cục bộ [29]. Chúng ta cũng sẽ tìm hiểu thêm về tính cục bộ trong Chương 3.

#### Sự hội tụ của cơ sở dữ liệu tài liệu và quan hệ

Hầu hết các hệ quản trị cơ sở dữ liệu quan hệ (ngoại trừ MySQL) đã hỗ trợ XML từ giữa những năm 2000. Điều này bao gồm các hàm để thực hiện sửa đổi cục bộ trên tài liệu XML cũng như khả năng đánh chỉ mục và truy vấn bên trong tài liệu XML, cho phép các ứng dụng sử dụng các mô hình dữ liệu rất giống với những gì họ làm khi dùng cơ sở dữ liệu tài liệu.

PostgreSQL từ phiên bản 9.3 [8], MySQL từ phiên bản 5.7, và IBM DB2 từ phiên bản 10.5 [30] cũng có mức độ hỗ trợ tương tự cho tài liệu JSON. Xét đến sự phổ biến của JSON đối với các web API, nhiều khả năng các cơ sở dữ liệu quan hệ khác cũng sẽ tiếp bước và bổ sung hỗ trợ JSON.

Về phía cơ sở dữ liệu tài liệu, RethinkDB hỗ trợ các phép nối giống như quan hệ trong ngôn ngữ truy vấn của mình, và một số driver của MongoDB tự động phân giải các tham chiếu cơ sở dữ liệu (thực chất là thực hiện một phép nối ở phía client, mặc dù cách này có thể chậm hơn phép nối thực hiện trong cơ sở dữ liệu vì nó đòi hỏi thêm các lượt khứ hồi mạng và ít được tối ưu hóa hơn).

Có vẻ như cơ sở dữ liệu quan hệ và tài liệu đang trở nên giống nhau hơn theo thời gian, và đó là một điều tốt: hai mô hình dữ liệu này bổ sung cho nhau.[^5] Nếu một cơ sở dữ liệu có thể xử lý dữ liệu dạng tài liệu và đồng thời thực hiện các truy vấn quan hệ trên đó, các ứng dụng có thể sử dụng sự kết hợp các tính năng phù hợp nhất với nhu cầu của mình. Một sự lai ghép giữa mô hình quan hệ và mô hình tài liệu là một hướng đi tốt cho các cơ sở dữ liệu trong tương lai.

[^5]: Mô tả ban đầu của Codd về mô hình quan hệ [1] thực ra đã cho phép một thứ khá giống với tài liệu JSON bên trong một lược đồ quan hệ. Ông gọi đó là *các miền không đơn giản* (*nonsimple domains*). Ý tưởng là một giá trị trong một hàng không nhất thiết chỉ là một kiểu dữ liệu nguyên thủy như số hay chuỗi, mà còn có thể là một quan hệ (bảng) lồng nhau — vì vậy bạn có thể có một cấu trúc cây lồng nhau tùy ý làm giá trị, rất giống với hỗ trợ JSON hay XML được thêm vào SQL hơn 30 năm sau.

## Ngôn ngữ Truy vấn cho Dữ liệu

Khi mô hình quan hệ được giới thiệu, nó đi kèm với một cách truy vấn dữ liệu mới: SQL là một *ngôn ngữ truy vấn khai báo* (*declarative query language*), trong khi IMS và CODASYL truy vấn cơ sở dữ liệu bằng mã *mệnh lệnh* (*imperative*). Điều đó có nghĩa là gì?

Nhiều ngôn ngữ lập trình thông dụng mang tính mệnh lệnh. Ví dụ, nếu bạn có một danh sách các loài động vật, bạn có thể viết một đoạn mã như sau để chỉ trả về các loài cá mập trong danh sách:

> `function getSharks() {`
> `  var sharks = [];`
> `  for (var i = 0; i < animals.length; i++) {`
> `    if (animals[i].family === "Sharks") {`
> `      sharks.push(animals[i]);`
> `    }`
> `  }`
> `  return sharks;`
> `}`

Trong đại số quan hệ (relational algebra), thay vào đó bạn sẽ viết:

$$\text{sharks} = \sigma_{\text{family} = \text{"Sharks"}}(\text{animals})$$

trong đó $\sigma$ (chữ cái Hy Lạp sigma) là toán tử chọn (selection operator), chỉ trả về những loài động vật thỏa mãn điều kiện `family = "Sharks"`.

Khi SQL được định nghĩa, nó bám sát cấu trúc của đại số quan hệ:

> `SELECT * FROM animals WHERE family = 'Sharks';`

Một ngôn ngữ mệnh lệnh ra lệnh cho máy tính thực hiện các thao tác nhất định theo một thứ tự nhất định. Bạn có thể hình dung việc bước qua từng dòng mã, đánh giá các điều kiện, cập nhật các biến và quyết định xem có lặp lại vòng lặp thêm một lần nữa hay không.

Trong một ngôn ngữ truy vấn khai báo, như SQL hay đại số quan hệ, bạn chỉ định *mẫu* (*pattern*) của dữ liệu bạn muốn — kết quả phải đáp ứng những điều kiện nào, và bạn muốn dữ liệu được biến đổi ra sao (ví dụ: sắp xếp, gom nhóm và tổng hợp) — chứ không chỉ định *cách thức* để đạt được mục tiêu đó. Bộ tối ưu hóa truy vấn của hệ thống cơ sở dữ liệu sẽ tự quyết định sử dụng chỉ mục nào, phương pháp nối nào, và thực thi các phần khác nhau của truy vấn theo thứ tự nào.

Một ngôn ngữ truy vấn khai báo rất hấp dẫn vì nó thường ngắn gọn hơn và dễ làm việc hơn so với một API mệnh lệnh. Nhưng quan trọng hơn, nó cũng che giấu các chi tiết triển khai của bộ máy cơ sở dữ liệu, điều này giúp hệ thống cơ sở dữ liệu có thể đưa vào các cải tiến hiệu năng mà không đòi hỏi bất kỳ thay đổi nào đối với các câu truy vấn.

Ví dụ, trong đoạn mã mệnh lệnh ở đầu phần này, danh sách động vật xuất hiện theo một thứ tự cụ thể. Nếu cơ sở dữ liệu muốn thu hồi dung lượng đĩa chưa sử dụng ở chế độ nền, nó có thể cần di chuyển các bản ghi xung quanh, làm thay đổi thứ tự xuất hiện của các loài động vật. Cơ sở dữ liệu có thể làm điều đó một cách an toàn mà không làm hỏng các truy vấn không? Ví dụ SQL không đảm bảo bất kỳ thứ tự cụ thể nào, và do đó nó không bận tâm nếu thứ tự thay đổi. Nhưng nếu truy vấn được viết dưới dạng mã mệnh lệnh, cơ sở dữ liệu không bao giờ có thể chắc chắn liệu đoạn mã đó có đang phụ thuộc vào thứ tự hay không. Việc SQL bị giới hạn hơn về mặt chức năng lại mang đến cho cơ sở dữ liệu nhiều không gian hơn để tự động tối ưu hóa.

Cuối cùng, các ngôn ngữ khai báo thường phù hợp để thực thi song song. Ngày nay, các CPU đang trở nên nhanh hơn bằng cách bổ sung thêm nhiều nhân (cores), chứ không phải bằng cách chạy ở xung nhịp cao hơn đáng kể như trước đây [31]. Mã mệnh lệnh rất khó để song song hóa trên nhiều nhân và nhiều máy, bởi vì nó chỉ định các chỉ thị phải được thực hiện theo một thứ tự cụ thể. Các ngôn ngữ khai báo có cơ hội chạy nhanh hơn khi thực thi song song cao hơn bởi vì chúng chỉ chỉ định mẫu của kết quả, chứ không phải thuật toán dùng để xác định kết quả. Cơ sở dữ liệu có quyền tự do sử dụng một triển khai song song của ngôn ngữ truy vấn, nếu phù hợp [32].

### Truy vấn Khai báo trên Web

Lợi thế của các ngôn ngữ truy vấn khai báo không chỉ giới hạn ở cơ sở dữ liệu. Để minh họa cho điểm này, hãy so sánh cách tiếp cận khai báo và mệnh lệnh trong một môi trường hoàn toàn khác: trình duyệt web.

Giả sử bạn có một trang web về các loài động vật ở đại dương. Người dùng hiện đang xem trang về cá mập, vì vậy bạn đánh dấu mục điều hướng "Sharks" là đang được chọn, như sau:

- Sharks *(Mục đang được chọn được đánh dấu bằng lớp CSS `"selected"`)*
  - Great White Shark
  - Tiger Shark
  - Hammerhead Shark
- Whales
  - Blue Whale
  - Humpback Whale
  - Fin Whale

Trong đó, `Sharks` là tiêu đề của trang hiện đang được chọn. Bây giờ giả sử bạn muốn tiêu đề của trang đang được chọn có nền màu xanh dương, để nó được làm nổi bật về mặt thị giác. Việc này rất dễ dàng khi dùng CSS:

> `li.selected > p { background-color: blue; }`

Ở đây bộ chọn CSS `li.selected > p` khai báo mẫu của các phần tử mà chúng ta muốn áp dụng kiểu màu xanh dương: cụ thể là tất cả các phần tử `p` có phần tử cha trực tiếp là một phần tử `li` với lớp CSS là `selected`. Phần tử `Sharks` trong ví dụ khớp với mẫu này, nhưng `Whales` không khớp vì phần tử `li` cha của nó thiếu `class="selected"`.

Nếu bạn dùng XSL thay cho CSS, bạn cũng có thể làm điều tương tự với biểu thức XPath `li[@class='selected']/p`, vốn tương đương với bộ chọn CSS `li.selected > p` trong ví dụ trước.

Điểm chung của CSS và XSL là cả hai đều là ngôn ngữ khai báo để chỉ định kiểu dáng của một tài liệu. Hãy tưởng tượng cuộc sống sẽ ra sao nếu bạn phải sử dụng cách tiếp cận mệnh lệnh. Trong JavaScript, sử dụng API Document Object Model (DOM) cốt lõi, kết quả có thể trông như thế này:

> `var liElements = document.getElementsByTagName("li");`
> `for (var i = 0; i < liElements.length; i++) {`
> `  if (liElements[i].className === "selected") {`
> `    var children = liElements[i].childNodes;`
> `    for (var j = 0; j < children.length; j++) {`
> `      var child = children[j];`
> `      if (child.nodeType === Node.ELEMENT_NODE && child.tagName === "P") {`
> `        child.setAttribute("style", "background-color: blue");`
> `      }`
> `    }`
> `  }`
> `}`

Đoạn JavaScript này thiết lập một cách mệnh lệnh cho phần tử `Sharks` có nền màu xanh dương, nhưng đoạn mã thật tệ. Không chỉ dài hơn và khó hiểu hơn nhiều so với các đoạn mã tương đương bằng CSS và XSL, nó còn có một số vấn đề nghiêm trọng:

- Nếu lớp `selected` bị xóa bỏ (ví dụ: vì người dùng nhấp sang một trang khác), màu xanh dương sẽ không bị xóa đi, ngay cả khi đoạn mã được chạy lại — và do đó mục này sẽ vẫn bị tô sáng cho đến khi toàn bộ trang được tải lại. Với CSS, trình duyệt tự động phát hiện khi quy tắc `li.selected > p` không còn áp dụng nữa và xóa nền màu xanh dương ngay khi lớp `selected` bị gỡ bỏ.
- Nếu bạn muốn tận dụng một API mới, chẳng hạn như `document.getElementsByClassName("selected")` hoặc thậm chí `document.evaluate()` — thứ có thể cải thiện hiệu năng — bạn phải viết lại mã. Ngược lại, các nhà sản xuất trình duyệt có thể cải thiện hiệu năng của CSS và XPath mà không làm phá vỡ tính tương thích.

Trong trình duyệt web, việc sử dụng tạo kiểu CSS khai báo tốt hơn nhiều so với thao tác kiểu một cách mệnh lệnh trong JavaScript. Tương tự, trong cơ sở dữ liệu, các ngôn ngữ truy vấn khai báo như SQL tỏ ra tốt hơn nhiều so với các API truy vấn mệnh lệnh.[^6]

[^6]: IMS và CODASYL đều sử dụng API truy vấn mệnh lệnh. Các ứng dụng thường dùng mã COBOL để lặp qua các bản ghi trong cơ sở dữ liệu, từng bản ghi một [2, 16].

### Truy vấn MapReduce

MapReduce là một mô hình lập trình để xử lý lượng lớn dữ liệu theo lô trên nhiều máy tính, được Google phổ biến [33]. Một dạng giới hạn của MapReduce được một số kho dữ liệu NoSQL hỗ trợ, bao gồm MongoDB và CouchDB, như một cơ chế để thực hiện các truy vấn chỉ đọc trên nhiều tài liệu.

MapReduce nói chung sẽ được mô tả chi tiết hơn trong Chương 10. Hiện tại, chúng ta sẽ chỉ thảo luận ngắn gọn về cách MongoDB sử dụng mô hình này.

MapReduce không hẳn là một ngôn ngữ truy vấn khai báo, cũng không hẳn là một API truy vấn mệnh lệnh hoàn toàn, mà nằm đâu đó ở giữa: logic của truy vấn được diễn đạt bằng các đoạn mã, và khung xử lý (processing framework) sẽ gọi đi gọi lại các đoạn mã đó. Nó dựa trên các hàm `map` (còn gọi là `collect`) và `reduce` (còn gọi là `fold` hoặc `inject`) vốn tồn tại trong nhiều ngôn ngữ lập trình hàm.

Để lấy một ví dụ, hãy tưởng tượng bạn là một nhà sinh vật học biển, và bạn thêm một bản ghi quan sát vào cơ sở dữ liệu mỗi khi bạn nhìn thấy động vật ở đại dương. Bây giờ bạn muốn tạo một báo cáo cho biết bạn đã bắt gặp bao nhiêu con cá mập mỗi tháng. Trong PostgreSQL, bạn có thể diễn đạt truy vấn đó như sau:

> `SELECT date_trunc('month', observation_timestamp) AS observation_month,`  *(1)*
> `       sum(num_animals) AS total_animals`
> `FROM observations`
> `WHERE family = 'Sharks'`
> `GROUP BY observation_month;`

*(1)* Hàm `date_trunc('month', timestamp)` xác định tháng dương lịch chứa `timestamp`, và trả về một dấu thời gian khác đại diện cho thời điểm bắt đầu của tháng đó. Nói cách khác, nó làm tròn xuống một dấu thời gian về tháng gần nhất.

Truy vấn này trước tiên lọc các quan sát để chỉ hiển thị các loài thuộc họ `Sharks`, sau đó gom nhóm các quan sát theo tháng dương lịch mà chúng diễn ra, và cuối cùng cộng tổng số lượng động vật được nhìn thấy trong tất cả các quan sát của tháng đó.

Điều tương tự có thể được diễn đạt bằng tính năng MapReduce của MongoDB như sau:

> `db.observations.mapReduce(`
> `  function map() {`                                                         *(2)*
> `    var year  = this.observationTimestamp.getFullYear();`
> `    var month = this.observationTimestamp.getMonth() + 1;`
> `    emit(year + "-" + month, this.numAnimals);`                             *(3)*
> `  },`
> `  function reduce(key, values) {`                                           *(4)*
> `    return Array.sum(values);`                                              *(5)*
> `  },`
> `  {`
> `    query: { family: "Sharks" },`                                            *(1)*
> `    out: "monthlySharkReport"`                                              *(6)*
> `  }`
> `);`

- *(1)* Bộ lọc để chỉ xem xét các loài cá mập có thể được chỉ định một cách khai báo (đây là một phần mở rộng riêng của MongoDB đối với MapReduce).
- *(2)* Hàm JavaScript `map` được gọi một lần cho mỗi tài liệu khớp với `query`, với `this` được gán bằng đối tượng tài liệu đó.
- *(3)* Hàm `map` phát ra (`emit`) một khóa (một chuỗi gồm năm và tháng, chẳng hạn như `"2013-12"` hoặc `"2014-1"`) và một giá trị (số lượng động vật trong quan sát đó).
- *(4)* Các cặp khóa-giá trị do `map` phát ra được gom nhóm theo khóa. Đối với tất cả các cặp khóa-giá trị có cùng khóa (tức cùng tháng và năm), hàm `reduce` được gọi một lần.
- *(5)* Hàm `reduce` cộng tổng số lượng động vật từ tất cả các quan sát trong một tháng cụ thể.
- *(6)* Kết quả đầu ra cuối cùng được ghi vào tập hợp `monthlySharkReport`.

Ví dụ, giả sử tập hợp `observations` chứa hai tài liệu sau:

> `{`
> `  observationTimestamp: Date.parse("Mon, 25 Dec 1995 12:34:56 GMT"),`
> `  family: "Sharks",`
> `  species: "Carcharodon carcharias",`
> `  numAnimals: 3`
> `}`
> `{`
> `  observationTimestamp: Date.parse("Tue, 12 Dec 1995 16:17:18 GMT"),`
> `  family: "Sharks",`
> `  species: "Carcharias taurus",`
> `  numAnimals: 4`
> `}`

Hàm `map` sẽ được gọi một lần cho mỗi tài liệu, cho kết quả là `emit("1995-12", 3)` và `emit("1995-12", 4)`. Sau đó, hàm `reduce` sẽ được gọi với `reduce("1995-12", [3, 4])`, trả về `7`.

Các hàm `map` và `reduce` bị giới hạn phần nào trong những gì chúng được phép làm. Chúng phải là các *hàm thuần túy* (*pure functions*), nghĩa là chúng chỉ sử dụng dữ liệu được truyền vào dưới dạng đầu vào, không thể thực hiện thêm các truy vấn cơ sở dữ liệu, và không được có bất kỳ tác dụng phụ (side effect) nào. Những hạn chế này cho phép cơ sở dữ liệu chạy các hàm này ở bất cứ đâu, theo bất kỳ thứ tự nào, và chạy lại chúng khi gặp lỗi. Tuy nhiên, chúng vẫn rất mạnh mẽ: chúng có thể phân tích cú pháp chuỗi (parse strings), gọi các hàm thư viện, thực hiện tính toán và nhiều thứ khác.

MapReduce là một mô hình lập trình ở tầng khá thấp cho việc thực thi phân tán trên một cụm máy tính (cluster). Các ngôn ngữ truy vấn bậc cao hơn như SQL có thể được triển khai dưới dạng một chuỗi các thao tác MapReduce (xem Chương 10), nhưng cũng có nhiều bản triển khai phân tán của SQL không sử dụng MapReduce. Lưu ý rằng không có gì trong SQL ràng buộc nó phải chạy trên một máy duy nhất, và MapReduce cũng không độc quyền về thực thi truy vấn phân tán.

Khả năng sử dụng mã JavaScript ở giữa một câu truy vấn là một tính năng tuyệt vời cho các truy vấn nâng cao, nhưng nó không chỉ giới hạn ở MapReduce — một số cơ sở dữ liệu SQL cũng có thể được mở rộng bằng các hàm JavaScript [34].

Một vấn đề về tính dễ sử dụng của MapReduce là bạn phải viết hai hàm JavaScript phối hợp cẩn thận với nhau, việc này thường khó hơn việc viết một truy vấn đơn lẻ. Hơn nữa, một ngôn ngữ truy vấn khai báo mang lại nhiều cơ hội hơn cho bộ tối ưu hóa truy vấn cải thiện hiệu năng của truy vấn. Vì những lý do này, MongoDB 2.2 đã bổ sung hỗ trợ cho một ngôn ngữ truy vấn khai báo gọi là *aggregation pipeline* [9]. Trong ngôn ngữ này, cùng một truy vấn đếm cá mập đó trông như thế này:

> `db.observations.aggregate([`
> `  { $match: { family: "Sharks" } },`
> `  { $group: {`
> `    _id: {`
> `      year: { $year: "$observationTimestamp" },`
> `      month: { $month: "$observationTimestamp" }`
> `    },`
> `    totalAnimals: { $sum: "$numAnimals" }`
> `  } }`
> `]);`

Ngôn ngữ aggregation pipeline có sức biểu đạt tương đương với một tập con của SQL, nhưng nó sử dụng cú pháp dựa trên JSON thay vì cú pháp kiểu câu tiếng Anh của SQL; sự khác biệt có lẽ chỉ là vấn đề sở thích. Bài học rút ra ở đây là một hệ thống NoSQL có thể vô tình tự phát minh lại SQL, dù dưới một lớp vỏ ngụy trang khác.

## Mô hình Dữ liệu dạng Đồ thị

Trước đó chúng ta đã thấy rằng các mối quan hệ nhiều-nhiều là một đặc điểm phân biệt quan trọng giữa các mô hình dữ liệu khác nhau. Nếu ứng dụng của bạn chủ yếu có các mối quan hệ một-nhiều (dữ liệu cấu trúc cây) hoặc không có mối quan hệ nào giữa các bản ghi, mô hình tài liệu là phù hợp.

Nhưng điều gì xảy ra nếu các mối quan hệ nhiều-nhiều rất phổ biến trong dữ liệu của bạn? Mô hình quan hệ có thể xử lý các trường hợp đơn giản của mối quan hệ nhiều-nhiều, nhưng khi các kết nối trong dữ liệu của bạn trở nên phức tạp hơn, việc bắt đầu mô hình hóa dữ liệu dưới dạng một *đồ thị* (*graph*) trở nên tự nhiên hơn.

Một đồ thị gồm hai loại đối tượng: *đỉnh* (*vertices*, còn gọi là *nút* — *nodes* hoặc *thực thể* — *entities*) và *cạnh* (*edges*, còn gọi là *mối quan hệ* — *relationships* hoặc *cung* — *arcs*). Nhiều loại dữ liệu có thể được mô hình hóa thành đồ thị. Các ví dụ điển hình bao gồm:

*Đồ thị xã hội (Social graphs)*
: Các đỉnh là con người, và các cạnh biểu thị những người nào quen biết nhau.

*Đồ thị web (The web graph)*
: Các đỉnh là các trang web, và các cạnh biểu thị các liên kết HTML tới các trang khác.

*Mạng lưới đường bộ hoặc đường sắt (Road or rail networks)*
: Các đỉnh là các nút giao thông, và các cạnh biểu diễn các tuyến đường bộ hoặc đường sắt nối giữa chúng.

Các thuật toán nổi tiếng có thể hoạt động trên những đồ thị này: ví dụ, hệ thống dẫn đường ô tô tìm kiếm đường đi ngắn nhất giữa hai điểm trong một mạng lưới đường bộ, và PageRank có thể được sử dụng trên đồ thị web để xác định mức độ phổ biến của một trang web và qua đó xác định thứ hạng của nó trong kết quả tìm kiếm.

Trong các ví dụ vừa nêu, tất cả các đỉnh trong một đồ thị đều đại diện cho cùng một loại đối tượng (lần lượt là con người, trang web hoặc nút giao thông). Tuy nhiên, đồ thị không bị giới hạn ở những dữ liệu đồng nhất như vậy: một công dụng mạnh mẽ không kém của đồ thị là cung cấp một cách nhất quán để lưu trữ những loại đối tượng hoàn toàn khác nhau trong một kho dữ liệu duy nhất. Ví dụ, Facebook duy trì một đồ thị duy nhất với nhiều loại đỉnh và cạnh khác nhau: các đỉnh đại diện cho con người, địa điểm, sự kiện, lượt check-in và bình luận của người dùng; các cạnh biểu thị những người nào là bạn của nhau, lượt check-in nào diễn ra ở địa điểm nào, ai bình luận vào bài viết nào, ai tham dự sự kiện nào, v.v. [35].

Trong phần này, chúng ta sẽ sử dụng ví dụ minh họa ở Hình 2-5. Nó có thể được lấy từ một mạng xã hội hoặc cơ sở dữ liệu gia phả: nó cho thấy hai người, Lucy đến từ Idaho và Alain đến từ Beaune, Pháp. Họ đã kết hôn và đang sống ở London.

![Hình 2-5](images/fig_2_5.png)

*(Hình 2-5: Ví dụ về dữ liệu có cấu trúc đồ thị — các hộp đại diện cho đỉnh, các mũi tên đại diện cho cạnh.)*

Có một số cách khác nhau, nhưng có liên quan với nhau, để cấu trúc hóa và truy vấn dữ liệu trong đồ thị. Trong phần này, chúng ta sẽ thảo luận về mô hình *đồ thị thuộc tính* (*property graph model*, được triển khai bởi Neo4j, Titan và InfiniteGraph) và mô hình *kho lưu trữ bộ ba* (*triple-store model*, được triển khai bởi Datomic, AllegroGraph và các hệ thống khác). Chúng ta sẽ xem xét ba ngôn ngữ truy vấn khai báo cho đồ thị: Cypher, SPARQL và Datalog. Bên cạnh đó, còn có các ngôn ngữ truy vấn đồ thị mệnh lệnh như Gremlin [36] và các framework xử lý đồ thị như Pregel (xem Chương 10).

### Đồ thị Thuộc tính

Trong mô hình đồ thị thuộc tính, mỗi đỉnh bao gồm:

- Một mã định danh duy nhất
- Một tập hợp các cạnh đi ra (outgoing edges)
- Một tập hợp các cạnh đi vào (incoming edges)
- Một tập hợp các thuộc tính (các cặp khóa-giá trị)

Mỗi cạnh bao gồm:

- Một mã định danh duy nhất
- Đỉnh nơi cạnh bắt đầu (*đỉnh đuôi* — *tail vertex*)
- Đỉnh nơi cạnh kết thúc (*đỉnh đầu* — *head vertex*)
- Một nhãn (label) để mô tả loại mối quan hệ giữa hai đỉnh
- Một tập hợp các thuộc tính (các cặp khóa-giá trị)

Bạn có thể hình dung một kho lưu trữ đồ thị bao gồm hai bảng quan hệ, một cho các đỉnh và một cho các cạnh, như minh họa trong Ví dụ 2-2 (lược đồ này sử dụng kiểu dữ liệu `json` của PostgreSQL để lưu trữ các thuộc tính của mỗi đỉnh hoặc cạnh). Đỉnh đầu và đỉnh đuôi được lưu trữ cho mỗi cạnh; nếu bạn muốn lấy tập hợp các cạnh đi vào hoặc đi ra của một đỉnh, bạn có thể truy vấn bảng `edges` lần lượt theo `head_vertex` hoặc `tail_vertex`.

**Ví dụ 2-2. Biểu diễn một đồ thị thuộc tính bằng lược đồ quan hệ**

> `CREATE TABLE vertices (`
> `  vertex_id  integer PRIMARY KEY,`
> `  properties json`
> `);`
>
> `CREATE TABLE edges (`
> `  edge_id     integer PRIMARY KEY,`
> `  tail_vertex integer REFERENCES vertices (vertex_id),`
> `  head_vertex integer REFERENCES vertices (vertex_id),`
> `  label       text,`
> `  properties  json`
> `);`
>
> `CREATE INDEX edges_tails ON edges (tail_vertex);`
> `CREATE INDEX edges_heads ON edges (head_vertex);`

Một số khía cạnh quan trọng của mô hình này là:

1. Bất kỳ đỉnh nào cũng có thể có một cạnh nối nó với bất kỳ đỉnh nào khác. Không có lược đồ nào hạn chế những loại sự vật nào có thể hoặc không thể được liên kết với nhau.
2. Cho trước bất kỳ đỉnh nào, bạn có thể tìm thấy hiệu quả cả các cạnh đi vào lẫn các cạnh đi ra của nó, và nhờ đó *duyệt đồ thị* (*traverse the graph*) — tức là đi theo một con đường qua một chuỗi các đỉnh — theo cả chiều xuôi và chiều ngược. (Đó là lý do Ví dụ 2-2 có chỉ mục trên cả hai cột `tail_vertex` và `head_vertex`.)
3. Bằng cách sử dụng các nhãn khác nhau cho các loại mối quan hệ khác nhau, bạn có thể lưu trữ nhiều loại thông tin khác nhau trong một đồ thị duy nhất, mà vẫn duy trì được một mô hình dữ liệu sạch sẽ.

Những tính năng đó mang lại cho đồ thị sự linh hoạt tuyệt vời trong việc mô hình hóa dữ liệu, như minh họa ở Hình 2-5. Hình vẽ cho thấy một vài điều vốn rất khó diễn đạt trong một lược đồ quan hệ truyền thống, chẳng hạn như các cấu trúc vùng miền khác nhau ở các quốc gia khác nhau (Pháp có *départements* và *régions*, trong khi Mỹ có *counties* và *states*), những nét kỳ quặc của lịch sử như một quốc gia nằm trong một quốc gia khác (tạm bỏ qua những phức tạp về quốc gia có chủ quyền và dân tộc), và độ chi tiết (granularity) khác nhau của dữ liệu (nơi ở hiện tại của Lucy được chỉ định là một thành phố, trong khi nơi sinh của cô chỉ được chỉ định ở cấp bang).

Bạn có thể hình dung việc mở rộng đồ thị để đưa thêm nhiều sự kiện khác về Lucy và Alain, hoặc những người khác. Chẳng hạn, bạn có thể dùng nó để chỉ ra bất kỳ dị ứng thực phẩm nào mà họ mắc phải (bằng cách đưa vào một đỉnh cho mỗi chất gây dị ứng, và một cạnh giữa một người với một chất gây dị ứng để biểu thị tình trạng dị ứng), đồng thời liên kết các chất gây dị ứng đó với một tập hợp các đỉnh cho biết món ăn nào chứa chất nào. Sau đó bạn có thể viết một truy vấn để tìm ra món gì an toàn cho mỗi người ăn. Đồ thị rất tốt cho *khả năng tiến hóa* (*evolvability*): khi bạn thêm tính năng vào ứng dụng, một đồ thị có thể dễ dàng được mở rộng để thích ứng với những thay đổi trong cấu trúc dữ liệu của ứng dụng.

### Ngôn ngữ Truy vấn Cypher

Cypher là một ngôn ngữ truy vấn khai báo dành cho đồ thị thuộc tính, được tạo ra cho cơ sở dữ liệu đồ thị Neo4j [37]. (Nó được đặt tên theo một nhân vật trong bộ phim *The Matrix* và không liên quan gì đến mật mã — *ciphers* trong mật mã học [38].)

Ví dụ 2-3 cho thấy truy vấn Cypher để chèn phần bên trái của Hình 2-5 vào một cơ sở dữ liệu đồ thị. Phần còn lại của đồ thị có thể được thêm tương tự và được lược bỏ cho dễ đọc. Mỗi đỉnh được gán một tên ký hiệu như `USA` hoặc `Idaho`, và các phần khác của truy vấn có thể dùng những tên đó để tạo các cạnh giữa các đỉnh, sử dụng ký hiệu mũi tên: `(Idaho) -[:WITHIN]-> (USA)` tạo một cạnh có nhãn `WITHIN`, với `Idaho` là nút đuôi và `USA` là nút đầu.

**Ví dụ 2-3. Một tập con dữ liệu trong Hình 2-5, được biểu diễn dưới dạng truy vấn Cypher**

> `CREATE`
> `  (NAmerica:Location {name:'North America', type:'continent'}),`
> `  (USA:Location      {name:'United States', type:'country'  }),`
> `  (Idaho:Location    {name:'Idaho',         type:'state'    }),`
> `  (Lucy:Person       {name:'Lucy' }),`
> `  (Idaho) -[:WITHIN]-> (USA) -[:WITHIN]-> (NAmerica),`
> `  (Lucy) -[:BORN_IN]-> (Idaho)`

Khi tất cả các đỉnh và cạnh của Hình 2-5 đã được thêm vào cơ sở dữ liệu, chúng ta có thể bắt đầu đặt những câu hỏi thú vị: ví dụ, tìm tên của tất cả những người đã di cư từ Hoa Kỳ sang châu Âu. Nói chính xác hơn, ở đây chúng ta muốn tìm tất cả các đỉnh có cạnh `BORN_IN` nối tới một địa điểm nằm trong nước Mỹ, đồng thời có cạnh `LIVES_IN` nối tới một địa điểm nằm trong châu Âu, và trả về thuộc tính `name` của từng đỉnh đó.

Ví dụ 2-4 cho thấy cách diễn đạt truy vấn đó bằng Cypher. Ký hiệu mũi tên tương tự được sử dụng trong mệnh đề `MATCH` để tìm các mẫu trong đồ thị: `(person) -[:BORN_IN]-> ()` khớp với bất kỳ hai đỉnh nào có liên hệ bởi một cạnh mang nhãn `BORN_IN`. Đỉnh đuôi của cạnh đó được gán vào biến `person`, còn đỉnh đầu được để không tên.

**Ví dụ 2-4. Truy vấn Cypher tìm những người đã di cư từ Mỹ sang châu Âu**

> `MATCH`
> `  (person) -[:BORN_IN]->  () -[:WITHIN*0..]-> (us:Location {name:'United States'}),`
> `  (person) -[:LIVES_IN]-> () -[:WITHIN*0..]-> (eu:Location {name:'Europe'})`
> `RETURN person.name`

Truy vấn này có thể được đọc như sau: Tìm bất kỳ đỉnh nào (gọi là `person`) thỏa mãn cả hai điều kiện sau:

1. `person` có một cạnh `BORN_IN` đi ra tới một đỉnh nào đó. Từ đỉnh đó, bạn có thể đi theo một chuỗi các cạnh `WITHIN` đi ra cho đến khi cuối cùng chạm tới một đỉnh thuộc loại `Location`, có thuộc tính `name` bằng `"United States"`.
2. Đỉnh `person` đó cũng có một cạnh `LIVES_IN` đi ra. Đi theo cạnh đó, rồi đi theo một chuỗi các cạnh `WITHIN` đi ra, cuối cùng bạn chạm tới một đỉnh thuộc loại `Location`, có thuộc tính `name` bằng `"Europe"`.

Đối với mỗi đỉnh `person` như vậy, hãy trả về thuộc tính `name`.

Có nhiều cách khả dĩ để thực thi truy vấn này. Mô tả vừa nêu gợi ý rằng bạn bắt đầu bằng việc quét tất cả mọi người trong cơ sở dữ liệu, kiểm tra nơi sinh và nơi cư trú của từng người, và chỉ trả về những người đáp ứng tiêu chí.

Nhưng một cách tương đương, bạn có thể bắt đầu từ hai đỉnh `Location` và đi ngược lại. Nếu có chỉ mục trên thuộc tính `name`, bạn có thể nhanh chóng tìm thấy hai đỉnh đại diện cho Mỹ và châu Âu. Sau đó bạn có thể tiếp tục tìm tất cả các địa điểm (bang, vùng, thành phố, v.v.) lần lượt nằm trong Mỹ và châu Âu bằng cách lần theo tất cả các cạnh `WITHIN` đi vào. Cuối cùng, bạn có thể tìm những người có thể thấy qua một cạnh `BORN_IN` hoặc `LIVES_IN` đi vào tại một trong các đỉnh địa điểm đó.

Như thường lệ đối với một ngôn ngữ truy vấn khai báo, bạn không cần phải chỉ định những chi tiết thực thi như vậy khi viết truy vấn: bộ tối ưu hóa truy vấn tự động chọn chiến lược được dự đoán là hiệu quả nhất, để bạn có thể tập trung viết phần còn lại của ứng dụng.

### Truy vấn Đồ thị trong SQL

Ví dụ 2-2 gợi ý rằng dữ liệu đồ thị có thể được biểu diễn trong một cơ sở dữ liệu quan hệ. Nhưng nếu chúng ta đặt dữ liệu đồ thị vào một cấu trúc quan hệ, liệu chúng ta có thể truy vấn nó bằng SQL không?

Câu trả lời là có, nhưng gặp một số khó khăn. Trong một cơ sở dữ liệu quan hệ, bạn thường biết trước mình cần những phép nối nào trong truy vấn. Trong một truy vấn đồ thị, bạn có thể cần duyệt qua một số lượng cạnh thay đổi trước khi tìm thấy đỉnh mình đang tìm kiếm — tức là số lượng phép nối không được cố định trước.

Trong ví dụ của chúng ta, điều đó xảy ra ở quy tắc `() -[:WITHIN*0..]-> ()` trong truy vấn Cypher. Cạnh `LIVES_IN` của một người có thể trỏ tới bất kỳ loại địa điểm nào: một con phố, một thành phố, một quận, một vùng, một bang, v.v. Một thành phố có thể nằm `WITHIN` một vùng, một vùng nằm `WITHIN` một bang, một bang nằm `WITHIN` một quốc gia, v.v. Cạnh `LIVES_IN` có thể trỏ trực tiếp tới đỉnh địa điểm bạn đang tìm, hoặc nó có thể cách nhiều tầng trong hệ thống phân cấp địa điểm.

Trong Cypher, `:WITHIN*0..` diễn đạt sự thật đó rất súc tích: nó có nghĩa là "đi theo một cạnh `WITHIN`, không hoặc nhiều lần." Nó giống như toán tử `*` trong biểu thức chính quy (regular expression).

Kể từ SQL:1999, ý tưởng về các đường dẫn duyệt có độ dài thay đổi trong một truy vấn có thể được diễn đạt bằng thứ gọi là *biểu thức bảng chung đệ quy* (*recursive common table expressions* — cú pháp `WITH RECURSIVE`). Ví dụ 2-5 cho thấy cùng một truy vấn — tìm tên những người đã di cư từ Mỹ sang châu Âu — được diễn đạt bằng SQL sử dụng kỹ thuật này (được hỗ trợ trong PostgreSQL, IBM DB2, Oracle và SQL Server). Tuy nhiên, cú pháp rất rườm rà so với Cypher.

**Ví dụ 2-5. Cùng truy vấn như Ví dụ 2-4, diễn đạt bằng SQL sử dụng biểu thức bảng chung đệ quy**

> `WITH RECURSIVE`
> `  -- in_usa là tập các vertex ID của mọi địa điểm nằm trong Hoa Kỳ`
> `  in_usa(vertex_id) AS (`
> `      SELECT vertex_id FROM vertices WHERE properties->>'name' = 'United States'` *(1)*
> `    UNION`
> `      SELECT edges.tail_vertex FROM edges`                                   *(2)*
> `        JOIN in_usa ON edges.head_vertex = in_usa.vertex_id`
> `        WHERE edges.label = 'within'`
> `  ),`
>
> `  -- in_europe là tập các vertex ID của mọi địa điểm nằm trong châu Âu`
> `  in_europe(vertex_id) AS (`
> `      SELECT vertex_id FROM vertices WHERE properties->>'name' = 'Europe'`      *(3)*
> `    UNION`
> `      SELECT edges.tail_vertex FROM edges`
> `        JOIN in_europe ON edges.head_vertex = in_europe.vertex_id`
> `        WHERE edges.label = 'within'`
> `  ),`
>
> `  -- born_in_usa là tập các vertex ID của mọi người sinh ra ở Mỹ`
> `  born_in_usa(vertex_id) AS (`                                                 *(4)*
> `    SELECT edges.tail_vertex FROM edges`
> `      JOIN in_usa ON edges.head_vertex = in_usa.vertex_id`
> `      WHERE edges.label = 'born_in'`
> `  ),`
>
> `  -- lives_in_europe là tập các vertex ID của mọi người sống ở châu Âu`
> `  lives_in_europe(vertex_id) AS (`                                             *(5)*
> `    SELECT edges.tail_vertex FROM edges`
> `      JOIN in_europe ON edges.head_vertex = in_europe.vertex_id`
> `      WHERE edges.label = 'lives_in'`
> `  )`
>
> `SELECT vertices.properties->>'name'`
> `FROM vertices`
> `-- nối để tìm những người vừa sinh ra ở Mỹ *và* đang sống ở châu Âu`
> `JOIN born_in_usa ON vertices.vertex_id = born_in_usa.vertex_id`               *(6)*
> `JOIN lives_in_europe ON vertices.vertex_id = lives_in_europe.vertex_id;`

- *(1)* Trước tiên tìm đỉnh có thuộc tính `name` mang giá trị `"United States"`, và đưa nó làm phần tử đầu tiên của tập hợp các đỉnh `in_usa`.
- *(2)* Lần theo tất cả các cạnh `within` đi vào từ các đỉnh trong tập `in_usa`, và thêm chúng vào chính tập hợp đó, cho đến khi tất cả các cạnh `within` đi vào đã được duyệt qua.
- *(3)* Làm tương tự bắt đầu với đỉnh có thuộc tính `name` mang giá trị `"Europe"`, và xây dựng tập hợp các đỉnh `in_europe`.
- *(4)* Với mỗi đỉnh trong tập `in_usa`, lần theo các cạnh `born_in` đi vào để tìm những người sinh ra tại một nơi nào đó trong Hoa Kỳ.
- *(5)* Tương tự, với mỗi đỉnh trong tập `in_europe`, lần theo các cạnh `lives_in` đi vào để tìm những người đang sống tại châu Âu.
- *(6)* Cuối cùng, lấy giao của tập hợp những người sinh ra ở Mỹ với tập hợp những người đang sống ở châu Âu bằng cách nối chúng lại.

Nếu cùng một truy vấn có thể được viết trong 4 dòng ở ngôn ngữ truy vấn này nhưng lại đòi hỏi tới 29 dòng ở ngôn ngữ khác, điều đó cho thấy các mô hình dữ liệu khác nhau được thiết kế để đáp ứng những trường hợp sử dụng khác nhau. Điều quan trọng là phải chọn một mô hình dữ liệu phù hợp với ứng dụng của bạn.

### Kho lưu trữ Bộ ba và SPARQL

Mô hình *kho lưu trữ bộ ba* (*triple-store model*) phần lớn tương đương với mô hình đồ thị thuộc tính, chỉ dùng những từ ngữ khác để mô tả cùng các ý tưởng. Tuy vậy, nó vẫn rất đáng thảo luận, vì có nhiều công cụ và ngôn ngữ khác nhau dành cho kho lưu trữ bộ ba có thể là những bổ sung giá trị cho hộp công cụ xây dựng ứng dụng của bạn.

Trong một kho lưu trữ bộ ba, mọi thông tin được lưu trữ dưới dạng các phát biểu ba phần rất đơn giản: (*chủ thể*, *vị từ*, *đối tượng*) — (*subject*, *predicate*, *object*). Ví dụ, trong bộ ba `(Jim, likes, bananas)`, `Jim` là chủ thể, `likes` là vị từ (động từ), và `bananas` là đối tượng.

Chủ thể của một bộ ba tương đương với một đỉnh trong đồ thị. Đối tượng là một trong hai thứ sau:

1. Một giá trị thuộc kiểu dữ liệu nguyên thủy, chẳng hạn như chuỗi hoặc số. Trong trường hợp đó, vị từ và đối tượng của bộ ba tương đương với khóa và giá trị của một thuộc tính trên đỉnh chủ thể. Ví dụ, `(lucy, age, 33)` giống như một đỉnh `Lucy` với các thuộc tính `{"age": 33}`.
2. Một đỉnh khác trong đồ thị. Trong trường hợp đó, vị từ là một cạnh trong đồ thị, chủ thể là đỉnh đuôi, và đối tượng là đỉnh đầu. Ví dụ, trong `(lucy, marriedTo, alain)`, chủ thể và đối tượng `lucy` và `alain` đều là các đỉnh, và vị từ `marriedTo` là nhãn của cạnh nối chúng.

Ví dụ 2-6 trình bày cùng dữ liệu như trong Ví dụ 2-3, được viết dưới dạng các bộ ba trong một định dạng gọi là *Turtle*, một tập con của Notation3 (N3) [39].

**Ví dụ 2-6. Một tập con dữ liệu trong Hình 2-5, biểu diễn dưới dạng các bộ ba Turtle**

> `@prefix : <urn:example:> .`
> `_:lucy     a       :Person .`
> `_:lucy     :name   "Lucy" .`
> `_:lucy     :bornIn _:idaho .`
> `_:idaho    a       :Location .`
> `_:idaho    :name   "Idaho" .`
> `_:idaho    :type   "state" .`
> `_:idaho    :within _:usa .`
> `_:usa      a       :Location .`
> `_:usa      :name   "United States" .`
> `_:usa      :type   "country" .`
> `_:usa      :within _:namerica .`
> `_:namerica a       :Location .`
> `_:namerica :name   "North America" .`
> `_:namerica :type   "continent" .`

Trong ví dụ này, các đỉnh của đồ thị được viết dưới dạng `_:someName`. Tên gọi này không có ý nghĩa gì bên ngoài tệp này; nó tồn tại chỉ vì nếu không có nó, chúng ta sẽ không biết những bộ ba nào đang tham chiếu đến cùng một đỉnh. Khi vị từ đại diện cho một cạnh, đối tượng là một đỉnh, như trong `_:idaho :within _:usa`. Khi vị từ là một thuộc tính, đối tượng là một chuỗi ký tự (string literal), như trong `_:usa :name "United States"`.

Việc lặp đi lặp lại cùng một chủ thể hết lần này đến lần khác khá rườm rà, nhưng may mắn là bạn có thể dùng dấu chấm phẩy để nói nhiều điều về cùng một chủ thể. Điều này làm cho định dạng Turtle trở nên khá gọn gàng và dễ đọc: xem Ví dụ 2-7.

**Ví dụ 2-7. Một cách viết ngắn gọn hơn cho dữ liệu ở Ví dụ 2-6**

> `@prefix : <urn:example:> .`
> `_:lucy     a :Person;   :name "Lucy";          :bornIn _:idaho .`
> `_:idaho    a :Location; :name "Idaho";         :type "state";   :within _:usa .`
> `_:usa      a :Location; :name "United States"; :type "country"; :within _:namerica .`
> `_:namerica a :Location; :name "North America"; :type "continent" .`

#### Web ngữ nghĩa (The semantic web)

Nếu bạn đọc thêm về kho lưu trữ bộ ba, bạn có thể bị cuốn vào một vòng xoáy các bài viết nói về *web ngữ nghĩa* (*semantic web*). Mô hình dữ liệu kho lưu trữ bộ ba hoàn toàn độc lập với web ngữ nghĩa — ví dụ, Datomic [40] là một kho lưu trữ bộ ba không hề tuyên bố có liên quan gì đến nó.[^7] Nhưng vì hai thứ này gắn bó chặt chẽ trong tâm trí nhiều người, chúng ta nên thảo luận ngắn gọn về chúng.

[^7]: Về mặt kỹ thuật, Datomic sử dụng bộ 5 (5-tuples) chứ không phải bộ ba; hai trường bổ sung là siêu dữ liệu (metadata) để quản lý phiên bản (versioning).

Web ngữ nghĩa về cơ bản là một ý tưởng đơn giản và hợp lý: các trang web vốn đã xuất bản thông tin dưới dạng văn bản và hình ảnh cho con người đọc, vậy tại sao chúng không xuất bản luôn thông tin dưới dạng dữ liệu máy có thể đọc được cho máy tính xử lý? Resource Description Framework (RDF) [41] được dự định làm cơ chế cho các trang web khác nhau xuất bản dữ liệu theo một định dạng nhất quán, cho phép dữ liệu từ các trang web khác nhau được tự động kết hợp thành một mạng lưới dữ liệu — một dạng "cơ sở dữ liệu về mọi thứ" trên quy mô toàn internet.

Đáng tiếc là web ngữ nghĩa đã bị thổi phồng quá mức vào đầu những năm 2000 nhưng cho đến nay vẫn chưa cho thấy dấu hiệu trở thành hiện thực trong thực tế, điều này khiến nhiều người trở nên hoài nghi về nó. Nó cũng phải chịu đựng hàng tá từ viết tắt gây hoa mắt, các đề xuất tiêu chuẩn quá phức tạp và sự ngạo mạn.

Tuy nhiên, nếu bạn nhìn xa hơn những thất bại đó, cũng có rất nhiều thành quả tốt đẹp xuất phát từ dự án web ngữ nghĩa. Các bộ ba có thể là một mô hình dữ liệu nội bộ tốt cho các ứng dụng, ngay cả khi bạn không có hứng thú xuất bản dữ liệu RDF lên web ngữ nghĩa.

#### Mô hình dữ liệu RDF

Ngôn ngữ Turtle mà chúng ta sử dụng trong Ví dụ 2-7 là một định dạng thân thiện với con người cho dữ liệu RDF. Đôi khi RDF cũng được viết theo định dạng XML, vốn làm điều tương tự nhưng dài dòng hơn nhiều — xem Ví dụ 2-8. Turtle/N3 được ưa chuộng hơn vì dễ nhìn hơn nhiều, và các công cụ như Apache Jena [42] có thể tự động chuyển đổi qua lại giữa các định dạng RDF khác nhau nếu cần.

**Ví dụ 2-8. Dữ liệu của Ví dụ 2-7, được biểu diễn bằng cú pháp RDF/XML**

*(Trong định dạng RDF/XML, mỗi thực thể `Location` như Idaho, United States, North America được bọc trong các thẻ `<Location rdf:nodeID="...">` với các thẻ con `<name>`, `<type>`, `<within rdf:nodeID="..."/>`, và thực thể `Person` Lucy được bọc trong `<Person rdf:nodeID="lucy">` với `<name>Lucy</name>` và `<bornIn rdf:nodeID="idaho"/>`.)*

RDF có một vài nét kỳ quặc do thực tế nó được thiết kế để trao đổi dữ liệu trên quy mô toàn internet. Chủ thể, vị từ và đối tượng của một bộ ba thường là các URI. Ví dụ, một vị từ có thể là một URI như `<http://my-company.com/namespace#within>` hoặc `<http://my-company.com/namespace#lives_in>`, chứ không chỉ là `WITHIN` hay `LIVES_IN`. Lý do đằng sau thiết kế này là bạn có thể kết hợp dữ liệu của mình với dữ liệu của người khác, và nếu họ gán một ý nghĩa khác cho từ `within` hoặc `lives_in`, bạn sẽ không bị xung đột bởi vì vị từ của họ thực chất là `<http://other.org/foo#within>` và `<http://other.org/foo#lives_in>`.

URL `<http://my-company.com/namespace>` không nhất thiết phải phân giải ra bất cứ thứ gì — dưới góc nhìn của RDF, nó đơn giản chỉ là một không gian tên (namespace). Để tránh nhầm lẫn tiềm ẩn với các URL `http://`, các ví dụ trong phần này sử dụng các URI không phân giải được như `urn:example:within`. May mắn là bạn chỉ cần chỉ định tiền tố này một lần ở đầu tệp, rồi sau đó quên nó đi.

#### Ngôn ngữ truy vấn SPARQL

SPARQL là một ngôn ngữ truy vấn cho các kho lưu trữ bộ ba sử dụng mô hình dữ liệu RDF [43]. (Nó là từ viết tắt của *SPARQL Protocol and RDF Query Language*, phát âm là "sparkle".) Nó ra đời trước Cypher, và vì khả năng khớp mẫu (pattern matching) của Cypher được vay mượn từ SPARQL, nên chúng trông khá giống nhau [37].

Cùng truy vấn như trước — tìm những người đã chuyển từ Mỹ sang châu Âu — thậm chí còn súc tích hơn trong SPARQL so với trong Cypher (xem Ví dụ 2-9).

**Ví dụ 2-9. Cùng truy vấn như Ví dụ 2-4, diễn đạt bằng SPARQL**

> `PREFIX : <urn:example:>`
> `SELECT ?personName WHERE {`
> `  ?person :name ?personName.`
> `  ?person :bornIn / :within* / :name "United States".`
> `  ?person :livesIn / :within* / :name "Europe".`
> `}`

Cấu trúc rất giống nhau. Hai biểu thức sau là tương đương (các biến bắt đầu bằng dấu chấm hỏi trong SPARQL):

> `(person) -[:BORN_IN]-> () -[:WITHIN*0..]-> (location)   # Cypher`
> `?person :bornIn / :within* ?location.                   # SPARQL`

Vì RDF không phân biệt giữa thuộc tính và cạnh mà chỉ dùng vị từ cho cả hai, bạn có thể dùng cùng một cú pháp để khớp các thuộc tính. Trong biểu thức sau, biến `usa` được gán cho bất kỳ đỉnh nào có thuộc tính `name` mang giá trị chuỗi `"United States"`:

> `(usa {name:'United States'})   # Cypher`
> `?usa :name "United States".     # SPARQL`

SPARQL là một ngôn ngữ truy vấn rất hay — ngay cả khi web ngữ nghĩa không bao giờ thành hiện thực, nó vẫn có thể là một công cụ mạnh mẽ để các ứng dụng sử dụng ở tầng nội bộ.

### Cơ sở dữ liệu Đồ thị so với Mô hình Mạng

Trong mục "Liệu Cơ sở dữ liệu Tài liệu có đang Lặp lại Lịch sử?", chúng ta đã thảo luận về cách CODASYL và mô hình quan hệ cạnh tranh để giải quyết vấn đề các mối quan hệ nhiều-nhiều trong IMS. Thoạt nhìn, mô hình mạng của CODASYL trông khá giống với mô hình đồ thị. Liệu cơ sở dữ liệu đồ thị có phải là sự tái xuất của CODASYL dưới một lớp vỏ ngụy trang không?

Không. Chúng khác nhau ở một số điểm quan trọng:

- Trong CODASYL, một cơ sở dữ liệu có một lược đồ quy định loại bản ghi nào có thể được lồng bên trong loại bản ghi nào khác. Trong cơ sở dữ liệu đồ thị, không có hạn chế như vậy: bất kỳ đỉnh nào cũng có thể có cạnh nối tới bất kỳ đỉnh nào khác. Điều này mang lại sự linh hoạt lớn hơn nhiều để ứng dụng thích ứng với các yêu cầu thay đổi.
- Trong CODASYL, cách duy nhất để tiếp cận một bản ghi cụ thể là duyệt qua một trong các đường dẫn truy cập tới nó. Trong cơ sở dữ liệu đồ thị, bạn có thể tham chiếu trực tiếp tới bất kỳ đỉnh nào bằng ID duy nhất của nó, hoặc có thể dùng chỉ mục để tìm các đỉnh có một giá trị cụ thể.
- Trong CODASYL, các nút con của một bản ghi tạo thành một tập hợp có thứ tự, vì vậy cơ sở dữ liệu phải duy trì thứ tự đó (điều gây ra hệ quả đối với bố cục lưu trữ) và các ứng dụng khi chèn bản ghi mới vào cơ sở dữ liệu phải bận tâm đến vị trí của các bản ghi mới trong các tập hợp này. Trong cơ sở dữ liệu đồ thị, các đỉnh và cạnh không có thứ tự (bạn chỉ có thể sắp xếp kết quả khi thực hiện truy vấn).
- Trong CODASYL, mọi truy vấn đều mang tính mệnh lệnh, khó viết và dễ bị hỏng khi lược đồ thay đổi. Trong cơ sở dữ liệu đồ thị, bạn có thể viết phép duyệt đồ thị bằng mã mệnh lệnh nếu muốn, nhưng hầu hết các cơ sở dữ liệu đồ thị cũng hỗ trợ các ngôn ngữ truy vấn khai báo bậc cao như Cypher hoặc SPARQL.

### Nền tảng: Datalog

Datalog là một ngôn ngữ lâu đời hơn nhiều so với SPARQL hay Cypher, từng được giới học thuật nghiên cứu sâu rộng vào những năm 1980 [44, 45, 46]. Nó ít được biết đến hơn trong giới kỹ sư phần mềm, nhưng vẫn rất quan trọng vì nó cung cấp nền tảng mà các ngôn ngữ truy vấn sau này xây dựng dựa trên đó. Trong thực tế, Datalog được sử dụng trong một vài hệ thống dữ liệu: ví dụ, nó là ngôn ngữ truy vấn của Datomic [40], và Cascalog [47] là một bản triển khai Datalog để truy vấn các tập dữ liệu lớn trong Hadoop.[^8]

[^8]: Datomic và Cascalog sử dụng cú pháp S-expression của Clojure cho Datalog. Trong các ví dụ sau đây chúng ta sử dụng cú pháp Prolog, vốn dễ đọc hơn một chút, nhưng điều này không tạo ra sự khác biệt nào về mặt chức năng.

Mô hình dữ liệu của Datalog tương tự như mô hình kho lưu trữ bộ ba, được tổng quát hóa thêm một chút. Thay vì viết một bộ ba dưới dạng `(subject, predicate, object)`, chúng ta viết nó dưới dạng `predicate(subject, object)`. Ví dụ 2-10 cho thấy cách viết dữ liệu từ ví dụ của chúng ta trong Datalog.

**Ví dụ 2-10. Một tập con dữ liệu trong Hình 2-5, biểu diễn dưới dạng các sự kiện (facts) Datalog**

> `name(namerica, 'North America').`
> `type(namerica, continent).`
> `name(usa, 'United States').`
> `type(usa, country).`
> `within(usa, namerica).`
> `name(idaho, 'Idaho').`
> `type(idaho, state).`
> `within(idaho, usa).`
> `name(lucy, 'Lucy').`
> `born_in(lucy, idaho).`

Bây giờ chúng ta đã định nghĩa xong dữ liệu, chúng ta có thể viết cùng một câu truy vấn như trước, như minh họa trong Ví dụ 2-11. Nó trông hơi khác so với câu tương đương trong Cypher hoặc SPARQL, nhưng đừng để điều đó làm bạn nản lòng. Datalog là một tập con của Prolog, ngôn ngữ mà có lẽ bạn đã từng gặp trước đây nếu từng học khoa học máy tính.

**Ví dụ 2-11. Cùng truy vấn như Ví dụ 2-4, diễn đạt bằng Datalog**

> `within_recursive(Location, Name) :- name(Location, Name).`       `/* Quy tắc 1 */`
> `within_recursive(Location, Name) :- within(Location, Via),`        `/* Quy tắc 2 */`
> `                                    within_recursive(Via, Name).`
>
> `migrated(Name, BornIn, LivingIn) :- name(Person, Name),`           `/* Quy tắc 3 */`
> `                                    born_in(Person, BornLoc),`
> `                                    within_recursive(BornLoc, BornIn),`
> `                                    lives_in(Person, LivingLoc),`
> `                                    within_recursive(LivingLoc, LivingIn).`
>
> `?- migrated(Who, 'United States', 'Europe').`                      `/* Who = 'Lucy'. */`

Cypher và SPARQL đi thẳng vào vấn đề ngay với `SELECT`, nhưng Datalog tiến từng bước nhỏ một. Chúng ta định nghĩa các *quy tắc* (*rules*) để cho cơ sở dữ liệu biết về các vị từ mới: ở đây, chúng ta định nghĩa hai vị từ mới là `within_recursive` và `migrated`. Những vị từ này không phải là các bộ ba được lưu sẵn trong cơ sở dữ liệu, mà thay vào đó chúng được dẫn xuất từ dữ liệu hoặc từ các quy tắc khác. Các quy tắc có thể tham chiếu đến các quy tắc khác, giống như các hàm có thể gọi các hàm khác hoặc gọi đệ quy chính nó. Bằng cách đó, các truy vấn phức tạp có thể được xây dựng lên từ từng mảnh nhỏ một.

Trong các quy tắc, những từ bắt đầu bằng chữ cái viết hoa là biến, và các vị từ được khớp giống như trong Cypher và SPARQL. Ví dụ, `name(Location, Name)` khớp với bộ ba `name(namerica, 'North America')` với các giá trị gán biến là `Location = namerica` và `Name = 'North America'`.

Một quy tắc được áp dụng nếu hệ thống có thể tìm thấy kết quả khớp cho tất cả các vị từ ở vế phải của toán tử `:-`. Khi quy tắc được áp dụng, kết quả giống như thể vế trái của `:-` được thêm vào cơ sở dữ liệu (với các biến được thay thế bằng các giá trị mà chúng đã khớp).

Một cách khả dĩ để áp dụng các quy tắc là như sau:

1. `name(namerica, 'North America')` tồn tại trong cơ sở dữ liệu, nên quy tắc 1 được áp dụng. Nó tạo ra `within_recursive(namerica, 'North America')`.
2. `within(usa, namerica)` tồn tại trong cơ sở dữ liệu và bước trước đã tạo ra `within_recursive(namerica, 'North America')`, nên quy tắc 2 được áp dụng. Nó tạo ra `within_recursive(usa, 'North America')`.
3. `within(idaho, usa)` tồn tại trong cơ sở dữ liệu và bước trước đã tạo ra `within_recursive(usa, 'North America')`, nên quy tắc 2 được áp dụng. Nó tạo ra `within_recursive(idaho, 'North America')`.

Bằng cách áp dụng lặp đi lặp lại quy tắc 1 và 2, vị từ `within_recursive` có thể cho chúng ta biết tất cả các địa điểm ở Bắc Mỹ (hoặc bất kỳ tên địa điểm nào khác) có trong cơ sở dữ liệu. Quá trình này được minh họa trong Hình 2-6.

![Hình 2-6](images/fig_2_6.png)

*(Hình 2-6: Xác định rằng Idaho nằm ở Bắc Mỹ, sử dụng các quy tắc Datalog từ Ví dụ 2-11.)*

Bây giờ quy tắc 3 có thể tìm những người sinh ra tại một địa điểm `BornIn` nào đó và đang sống tại một địa điểm `LivingIn` nào đó. Bằng cách truy vấn với `BornIn = 'United States'` và `LivingIn = 'Europe'`, và để người đó là biến `Who`, chúng ta yêu cầu hệ thống Datalog tìm ra những giá trị nào có thể xuất hiện cho biến `Who`. Như vậy, cuối cùng chúng ta nhận được cùng một câu trả lời như trong các truy vấn Cypher và SPARQL trước đó.

Cách tiếp cận của Datalog đòi hỏi một lối tư duy khác so với các ngôn ngữ truy vấn khác được thảo luận trong chương này, nhưng đó là một cách tiếp cận rất mạnh mẽ, bởi vì các quy tắc có thể được kết hợp và tái sử dụng trong nhiều truy vấn khác nhau. Nó kém tiện lợi hơn cho các truy vấn đơn giản dùng một lần, nhưng lại có thể xoay xở tốt hơn nếu dữ liệu của bạn phức tạp.

## Tóm tắt

Mô hình dữ liệu là một chủ đề rộng lớn, và trong chương này chúng ta đã điểm qua nhanh một loạt các mô hình dữ liệu khác nhau. Chúng ta không có đủ không gian để đi sâu vào tất cả chi tiết của từng mô hình, nhưng hy vọng phần tổng quan này đã đủ để khơi gợi sự tò mò của bạn nhằm tìm hiểu thêm về mô hình phù hợp nhất với các yêu cầu của ứng dụng mình.

Về mặt lịch sử, dữ liệu ban đầu được biểu diễn dưới dạng một cái cây lớn (mô hình phân cấp), nhưng mô hình đó không tốt cho việc biểu diễn các mối quan hệ nhiều-nhiều, vì vậy mô hình quan hệ đã được phát minh để giải quyết vấn đề đó. Gần đây hơn, các lập trình viên nhận thấy một số ứng dụng cũng không phù hợp với mô hình quan hệ. Các kho dữ liệu "NoSQL" phi quan hệ mới đã phân nhánh theo hai hướng chính:

1. *Cơ sở dữ liệu tài liệu* nhắm tới các trường hợp sử dụng mà dữ liệu nằm trong các tài liệu tự chứa và mối quan hệ giữa tài liệu này với tài liệu khác rất hiếm.
2. *Cơ sở dữ liệu đồ thị* đi theo hướng ngược lại, nhắm tới các trường hợp sử dụng mà mọi thứ đều có khả năng liên quan đến mọi thứ khác.

Cả ba mô hình (tài liệu, quan hệ và đồ thị) đều được sử dụng rộng rãi ngày nay, và mỗi mô hình đều xuất sắc trong lĩnh vực của riêng nó. Một mô hình có thể được mô phỏng bằng một mô hình khác — ví dụ, dữ liệu đồ thị có thể được biểu diễn trong cơ sở dữ liệu quan hệ — nhưng kết quả thường gượng gạo. Đó là lý do tại sao chúng ta có các hệ thống khác nhau cho các mục đích khác nhau, chứ không có một giải pháp duy nhất phù hợp cho mọi trường hợp.

Một điểm chung của cơ sở dữ liệu tài liệu và cơ sở dữ liệu đồ thị là chúng thường không cưỡng chế một lược đồ cho dữ liệu được lưu trữ, điều này giúp các ứng dụng dễ dàng thích ứng hơn với những thay đổi về yêu cầu. Tuy nhiên, ứng dụng của bạn rất có thể vẫn giả định rằng dữ liệu có một cấu trúc nhất định; vấn đề chỉ là lược đồ đó tường minh (được cưỡng chế khi ghi) hay ngầm định (được xử lý khi đọc).

Mỗi mô hình dữ liệu đi kèm với ngôn ngữ truy vấn hoặc framework riêng, và chúng ta đã thảo luận một số ví dụ: SQL, MapReduce, aggregation pipeline của MongoDB, Cypher, SPARQL và Datalog. Chúng ta cũng đã đề cập đến CSS và XSL/XPath, vốn không phải là ngôn ngữ truy vấn cơ sở dữ liệu nhưng có những điểm tương đồng thú vị.

Mặc dù chúng ta đã bao quát một phạm vi khá rộng, vẫn còn nhiều mô hình dữ liệu chưa được nhắc tới. Chỉ xin nêu một vài ví dụ ngắn gọn:

- Các nhà nghiên cứu làm việc với dữ liệu bộ gen thường cần thực hiện tìm kiếm tương đồng trình tự (sequence-similarity searches), nghĩa là lấy một chuỗi rất dài (đại diện cho một phân tử ADN) và đối chiếu nó với một cơ sở dữ liệu lớn gồm các chuỗi tương tự nhưng không giống hệt. Không cơ sở dữ liệu nào được mô tả ở đây có thể xử lý loại hình sử dụng này, đó là lý do các nhà nghiên cứu đã viết các phần mềm cơ sở dữ liệu bộ gen chuyên dụng như GenBank [48].
- Các nhà vật lý hạt đã thực hiện phân tích dữ liệu quy mô lớn theo kiểu Dữ liệu lớn (Big Data) trong nhiều thập kỷ, và các dự án như Máy gia tốc hạt lớn (LHC) hiện làm việc với hàng trăm petabyte dữ liệu! Ở quy mô như vậy, cần có các giải pháp tùy biến để ngăn chi phí phần cứng vượt khỏi tầm kiểm soát [49].
- Tìm kiếm toàn văn (full-text search) có thể xem là một loại mô hình dữ liệu thường được sử dụng song song với cơ sở dữ liệu. Truy xuất thông tin (information retrieval) là một chuyên ngành lớn mà chúng ta sẽ không đi sâu chi tiết trong cuốn sách này, nhưng chúng ta sẽ đề cập đến chỉ mục tìm kiếm (search indexes) trong Chương 3 và Phần II.

Chúng ta phải tạm dừng tại đây. Trong chương tiếp theo, chúng ta sẽ thảo luận về một số sự đánh đổi (trade-offs) diễn ra khi hiện thực hóa các mô hình dữ liệu được mô tả trong chương này.

## Tài liệu tham khảo

- [1] Edgar F. Codd: “A Relational Model of Data for Large Shared Data Banks,” *Communications of the ACM*, volume 13, number 6, pages 377-387, June 1970. doi: 10.1145/362384.362685
- [2] Michael Stonebraker and Joseph M. Hellerstein: “What Goes Around Comes Around,” in *Readings in Database Systems*, 4th edition, MIT Press, pages 2-41, 2005. ISBN: 978-0-262-69314-1
- [3] Pramod J. Sadalage and Martin Fowler: *NoSQL Distilled*. Addison-Wesley, August 2012. ISBN: 978-0-321-82662-6
- [4] Eric Evans: “NoSQL: What’s in a Name?,” blog.sym-link.com, October 30, 2009.
- [5] James Phillips: “Surprises in Our NoSQL Adoption Survey,” blog.couchbase.com, February 8, 2012.
- [6] Michael Wagner: *SQL/XML:2006 - Evaluierung der Standardkonformitat ausgewahlter Datenbanksysteme*. Diplomica Verlag, Hamburg, 2010. ISBN: 978-3-836-64609-3
- [7] “XML Data in SQL Server,” SQL Server 2012 documentation, technet.microsoft.com, 2013.
- [8] “PostgreSQL 9.3.1 Documentation,” The PostgreSQL Global Development Group, 2013.
- [9] “The MongoDB 2.4 Manual,” MongoDB, Inc., 2013.
- [10] “RethinkDB 1.11 Documentation,” rethinkdb.com, 2013.
- [11] “Apache CouchDB 1.6 Documentation,” docs.couchdb.org, 2014.
- [12] Lin Qiao, Kapil Surlaker, Shirshanka Das, et al.: “On Brewing Fresh Espresso: LinkedIn’s Distributed Data Serving Platform,” at *ACM International Conference on Management of Data (SIGMOD)*, June 2013.
- [13] Rick Long, Mark Harrington, Robert Hain, and Geoff Nicholls: *IMS Primer*. IBM Redbook SG24-5352-00, IBM International Technical Support Organization, January 2000.
- [14] Stephen D. Bartlett: “IBM’s IMS—Myths, Realities, and Opportunities,” The Clipper Group Navigator, TCG2013015LI, July 2013.
- [15] Sarah Mei: “Why You Should Never Use MongoDB,” sarahmei.com, November 11, 2013.
- [16] J. S. Knowles and D. M. R. Bell: “The CODASYL Model,” in *Databases—Role and Structure: An Advanced Course*, edited by P. M. Stocker, P. M. D. Gray, and M. P. Atkinson, pages 19-56, Cambridge University Press, 1984. ISBN: 978-0-521-25430-4
- [17] Charles W. Bachman: “The Programmer as Navigator,” *Communications of the ACM*, volume 16, number 11, pages 653-658, November 1973. doi: 10.1145/355611.362534
- [18] Joseph M. Hellerstein, Michael Stonebraker, and James Hamilton: “Architecture of a Database System,” *Foundations and Trends in Databases*, volume 1, number 2, pages 141-259, November 2007. doi:10.1561/1900000002
- [19] Sandeep Parikh and Kelly Stirman: “Schema Design for Time Series Data in MongoDB,” blog.mongodb.org, October 30, 2013.
- [20] Martin Fowler: “Schemaless Data Structures,” martinfowler.com, January 7, 2013.
- [21] Amr Awadallah: “Schema-on-Read vs. Schema-on-Write,” at *Berkeley EECS RAD Lab Retreat*, Santa Cruz, CA, May 2009.
- [22] Martin Odersky: “The Trouble with Types,” at *Strange Loop*, September 2013.
- [23] Conrad Irwin: “MongoDB—Confessions of a PostgreSQL Lover,” at *HTML5DevConf*, October 2013.
- [24] “Percona Toolkit Documentation: pt-online-schema-change,” Percona Ireland Ltd., 2013.
- [25] Rany Keddo, Tobias Bielohlawek, and Tobias Schmidt: “Large Hadron Migrator,” SoundCloud, 2013.
- [26] Shlomi Noach: “gh-ost: GitHub’s Online Schema Migration Tool for MySQL,” githubengineering.com, August 1, 2016.
- [27] James C. Corbett, Jeffrey Dean, Michael Epstein, et al.: “Spanner: Google’s Globally-Distributed Database,” at *10th USENIX Symposium on Operating System Design and Implementation (OSDI)*, October 2012.
- [28] Donald K. Burleson: “Reduce I/O with Oracle Cluster Tables,” dba-oracle.com.
- [29] Fay Chang, Jeffrey Dean, Sanjay Ghemawat, et al.: “Bigtable: A Distributed Storage System for Structured Data,” at *7th USENIX Symposium on Operating System Design and Implementation (OSDI)*, November 2006.
- [30] Bobbie J. Cochrane and Kathy A. McKnight: “DB2 JSON Capabilities, Part 1: Introduction to DB2 JSON,” IBM developerWorks, June 20, 2013.
- [31] Herb Sutter: “The Free Lunch Is Over: A Fundamental Turn Toward Concurrency in Software,” *Dr. Dobb’s Journal*, volume 30, number 3, pages 202-210, March 2005.
- [32] Joseph M. Hellerstein: “The Declarative Imperative: Experiences and Conjectures in Distributed Logic,” Electrical Engineering and Computer Sciences, University of California at Berkeley, Tech report UCB/EECS-2010-90, June 2010.
- [33] Jeffrey Dean and Sanjay Ghemawat: “MapReduce: Simplified Data Processing on Large Clusters,” at *6th USENIX Symposium on Operating System Design and Implementation (OSDI)*, December 2004.
- [34] Craig Kerstiens: “JavaScript in Your Postgres,” blog.heroku.com, June 5, 2013.
- [35] Nathan Bronson, Zach Amsden, George Cabrera, et al.: “TAO: Facebook’s Distributed Data Store for the Social Graph,” at *USENIX Annual Technical Conference (USENIX ATC)*, June 2013.
- [36] “Apache TinkerPop3.2.3 Documentation,” tinkerpop.apache.org, October 2016.
- [37] “The Neo4j Manual v2.0.0,” Neo Technology, 2013.
- [38] Emil Eifrem: Twitter correspondence, January 3, 2014.
- [39] David Beckett and Tim Berners-Lee: “Turtle - Terse RDF Triple Language,” W3C Team Submission, March 28, 2011.
- [40] “Datomic Development Resources,” Metadata Partners, LLC, 2013.
- [41] W3C RDF Working Group: “Resource Description Framework (RDF),” w3.org, 10 February 2004.
- [42] “Apache Jena,” Apache Software Foundation.
- [43] Steve Harris, Andy Seaborne, and Eric Prud’hommeaux: “SPARQL 1.1 Query Language,” W3C Recommendation, March 2013.
- [44] Todd J. Green, Shan Shan Huang, Boon Thau Loo, and Wenchao Zhou: “Datalog and Recursive Query Processing,” *Foundations and Trends in Databases*, volume 5, number 2, pages 105-195, November 2013. doi:10.1561/1900000017
- [45] Stefano Ceri, Georg Gottlob, and Letizia Tanca: “What You Always Wanted to Know About Datalog (And Never Dared to Ask),” *IEEE Transactions on Knowledge and Data Engineering*, volume 1, number 1, pages 146-166, March 1989. doi: 10.1109/69.43410
- [46] Serge Abiteboul, Richard Hull, and Victor Vianu: *Foundations of Databases*. Addison-Wesley, 1995. ISBN: 978-0-201-53771-0, available online at webdam.inria.fr/Alice
- [47] Nathan Marz: “Cascalog,” cascalog.org.
- [48] Dennis A. Benson, Ilene Karsch-Mizrachi, David J. Lipman, et al.: “GenBank,” *Nucleic Acids Research*, volume 36, Database issue, pages D25-D30, December 2007. doi:10.1093/nar/gkm929
- [49] Fons Rademakers: “ROOT for Big Data Analysis,” at *Workshop on the Future of Big Data Management*, London, UK, June 2013.
