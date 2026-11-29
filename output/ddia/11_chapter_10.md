# PHẦN III: Dữ liệu dẫn xuất (Derived Data)

Trong Phần I và Phần II của cuốn sách này, chúng ta đã xây dựng từ gốc toàn bộ những yếu tố cân nhắc cốt lõi tạo nên một cơ sở dữ liệu phân tán, từ cách bố trí dữ liệu trên đĩa cho đến các giới hạn của tính nhất quán phân tán khi xảy ra sự cố. Tuy nhiên, cuộc thảo luận đó giả định rằng chỉ có duy nhất một cơ sở dữ liệu trong ứng dụng. Trên thực tế, các hệ thống dữ liệu thường phức tạp hơn nhiều. Trong một ứng dụng lớn, bạn thường cần truy cập và xử lý dữ liệu theo nhiều cách khác nhau, và không có một cơ sở dữ liệu đơn lẻ nào có thể đáp ứng đồng thời tất cả các nhu cầu đó. Do đó, các ứng dụng thường sử dụng kết hợp nhiều kho lưu trữ dữ liệu (datastores), chỉ mục, bộ nhớ đệm (cache), hệ thống phân tích, v.v. khác nhau, đồng thời triển khai các cơ chế để di chuyển dữ liệu từ kho lưu trữ này sang kho lưu trữ khác.

Trong phần cuối cùng của cuốn sách này, chúng ta sẽ xem xét các vấn đề xung quanh việc tích hợp nhiều hệ thống dữ liệu khác nhau — có khả năng mang các mô hình dữ liệu khác nhau và được tối ưu hóa cho các mẫu truy cập (access patterns) khác nhau — thành một kiến trúc ứng dụng mạch lạc. Khía cạnh xây dựng hệ thống này thường bị các nhà cung cấp bỏ qua khi họ tuyên bố rằng sản phẩm của mình có thể đáp ứng mọi nhu cầu của bạn. Trên thực tế, việc tích hợp các hệ thống rời rạc là một trong những việc quan trọng nhất cần làm trong một ứng dụng có quy mô đáng kể.

## Hệ thống ghi nhận gốc và Dữ liệu dẫn xuất

Ở mức độ tổng quát, các hệ thống lưu trữ và xử lý dữ liệu có thể được phân thành hai nhóm lớn:

- **Hệ thống ghi nhận gốc (Systems of record):** Một hệ thống ghi nhận gốc, còn được gọi là *nguồn chân lý (source of truth)*, nắm giữ phiên bản chính thức và có thẩm quyền nhất của dữ liệu. Khi có dữ liệu mới đi vào, chẳng hạn như dữ liệu do người dùng nhập, nó sẽ được ghi vào đây trước tiên. Mỗi sự kiện hoặc dữ kiện (fact) được biểu diễn chính xác một lần (cách biểu diễn này thường được chuẩn hóa — normalized). Nếu có bất kỳ sự sai lệch nào giữa một hệ thống khác và hệ thống ghi nhận gốc, thì giá trị trong hệ thống ghi nhận gốc (theo định nghĩa) là giá trị đúng.
- **Hệ thống dữ liệu dẫn xuất (Derived data systems):** Dữ liệu trong một hệ thống dẫn xuất là kết quả của việc lấy một số dữ liệu hiện có từ một hệ thống khác và biến đổi hoặc xử lý chúng theo một cách nào đó. Nếu bạn làm mất dữ liệu dẫn xuất, bạn có thể tái tạo lại nó từ nguồn gốc ban đầu. Một ví dụ kinh điển là bộ nhớ đệm (cache): dữ liệu có thể được phục vụ từ bộ nhớ đệm nếu có sẵn, nhưng nếu bộ nhớ đệm không chứa thứ bạn cần, bạn có thể quay về lấy từ cơ sở dữ liệu nền tảng. Các giá trị phi chuẩn hóa (denormalized values), chỉ mục (indexes), và khung nhìn được hiện thực hóa (materialized views) cũng thuộc nhóm này. Trong các hệ thống gợi ý (recommendation systems), dữ liệu tóm tắt mang tính dự đoán thường được dẫn xuất từ nhật ký sử dụng (usage logs).

Về mặt kỹ thuật, dữ liệu dẫn xuất là dư thừa, theo nghĩa là nó sao chép lại thông tin đã tồn tại. Tuy nhiên, nó thường đóng vai trò thiết yếu để đạt được hiệu năng tốt cho các truy vấn đọc. Nó thường được phi chuẩn hóa. Bạn có thể dẫn xuất ra nhiều tập dữ liệu khác nhau từ một nguồn duy nhất, cho phép bạn nhìn nhận dữ liệu từ nhiều "góc độ" khác nhau.

Không phải tất cả các hệ thống đều phân định rạch ròi giữa hệ thống ghi nhận gốc và dữ liệu dẫn xuất trong kiến trúc của chúng, nhưng đây là một sự phân biệt rất hữu ích, bởi vì nó làm rõ luồng dữ liệu (dataflow) xuyên suốt hệ thống của bạn: nó chỉ ra tường minh phần nào của hệ thống có đầu vào nào, đầu ra nào, và chúng phụ thuộc lẫn nhau ra sao.

Hầu hết các cơ sở dữ liệu, bộ máy lưu trữ và ngôn ngữ truy vấn về bản chất không tự mặc định là hệ thống ghi nhận gốc hay hệ thống dẫn xuất. Một cơ sở dữ liệu chỉ là một công cụ: cách bạn sử dụng nó là tùy thuộc vào bạn. Sự phân biệt giữa hệ thống ghi nhận gốc và hệ thống dữ liệu dẫn xuất không phụ thuộc vào công cụ, mà phụ thuộc vào cách bạn sử dụng nó trong ứng dụng của mình. Bằng cách làm rõ dữ liệu nào được dẫn xuất từ dữ liệu nào, bạn có thể mang lại sự sáng tỏ cho một kiến trúc hệ thống vốn dễ gây rối rắm. Điểm này sẽ là chủ đề xuyên suốt phần này của cuốn sách.

## Tổng quan các chương

Chúng ta sẽ bắt đầu ở Chương 10 bằng việc xem xét các hệ thống luồng dữ liệu hướng lô (batch-oriented dataflow systems) như MapReduce, và thấy cách chúng cung cấp cho chúng ta những công cụ và nguyên lý tốt để xây dựng các hệ thống dữ liệu quy mô lớn. Trong Chương 11, chúng ta sẽ lấy những ý tưởng đó và áp dụng chúng vào các luồng dữ liệu (data streams), cho phép chúng ta làm những việc tương tự với độ trễ (latency) thấp hơn. Chương 12 khép lại cuốn sách bằng việc khám phá các ý tưởng về cách chúng ta có thể sử dụng những công cụ này để xây dựng các ứng dụng đáng tin cậy, có khả năng mở rộng và dễ bảo trì trong tương lai.

---

# CHƯƠNG 10: Xử lý theo lô (Batch Processing)

> *Một hệ thống không thể thành công nếu nó bị chi phối quá mạnh bởi một cá nhân duy nhất. Một khi thiết kế ban đầu đã hoàn thiện và khá vững chắc, bài kiểm tra thực sự mới bắt đầu khi những người với nhiều góc nhìn khác nhau thực hiện các thử nghiệm của riêng họ.*
> — Donald Knuth

Trong hai phần đầu của cuốn sách này, chúng ta đã nói rất nhiều về các yêu cầu (requests) và truy vấn (queries), cùng với các phản hồi hoặc kết quả tương ứng. Phong cách xử lý dữ liệu này được mặc định trong nhiều hệ thống dữ liệu hiện đại: bạn yêu cầu một thứ gì đó, hoặc gửi một chỉ thị, và một lát sau hệ thống (hy vọng là) sẽ trả về cho bạn một câu trả lời. Các cơ sở dữ liệu, bộ nhớ đệm (cache), chỉ mục tìm kiếm, máy chủ web và nhiều hệ thống khác hoạt động theo cách này.

Trong những *hệ thống trực tuyến (online systems)* như vậy, dù là trình duyệt web yêu cầu một trang hay một dịch vụ gọi API từ xa, chúng ta thường giả định rằng yêu cầu được kích hoạt bởi một người dùng thực, và người dùng đang chờ đợi phản hồi. Họ không nên phải chờ quá lâu, vì vậy chúng ta dành rất nhiều sự quan tâm cho thời gian phản hồi của các hệ thống này (xem phần "Mô tả hiệu năng" ở trang 13). Web, cùng với số lượng ngày càng tăng của các API dựa trên HTTP/REST, đã khiến phong cách tương tác yêu cầu/phản hồi trở nên phổ biến đến mức người ta dễ coi nó là điều hiển nhiên. Nhưng chúng ta nên nhớ rằng đó không phải là cách duy nhất để xây dựng hệ thống, và các cách tiếp cận khác cũng có những ưu điểm riêng. Hãy cùng phân biệt ba loại hệ thống khác nhau:

- **Dịch vụ (hệ thống trực tuyến — online systems):** Một dịch vụ chờ đợi yêu cầu hoặc chỉ thị từ máy khách gửi đến. Khi nhận được, dịch vụ cố gắng xử lý nó nhanh nhất có thể và gửi phản hồi trở lại. Thời gian phản hồi thường là thước đo hiệu năng chính của một dịch vụ, và tính sẵn sàng (availability) thường rất quan trọng (nếu máy khách không thể kết nối tới dịch vụ, người dùng có thể sẽ nhận được thông báo lỗi).
- **Hệ thống xử lý theo lô (hệ thống ngoại tuyến — offline systems):** Một hệ thống xử lý theo lô (batch processing system) nhận vào một lượng lớn dữ liệu đầu vào, chạy một tác vụ (job) để xử lý nó, và tạo ra một số dữ liệu đầu ra. Các tác vụ thường mất một khoảng thời gian (từ vài phút đến vài ngày), nên thông thường không có người dùng nào ngồi chờ tác vụ hoàn tất. Thay vào đó, các tác vụ theo lô thường được lên lịch chạy định kỳ (ví dụ: mỗi ngày một lần). Thước đo hiệu năng chính của một tác vụ theo lô thường là thông lượng (throughput) — thời gian cần thiết để nghiền ngẫm qua một tập dữ liệu đầu vào có kích thước nhất định. Chúng ta sẽ thảo luận về xử lý theo lô trong chương này.
- **Hệ thống xử lý luồng (hệ thống gần thời gian thực — near-real-time systems):** Xử lý luồng (stream processing) nằm ở khoảng giữa xử lý trực tuyến và xử lý ngoại tuyến/theo lô (nên đôi khi nó còn được gọi là xử lý gần thời gian thực hoặc *nearline processing*). Giống như hệ thống xử lý theo lô, bộ xử lý luồng tiêu thụ đầu vào và tạo ra đầu ra (thay vì phản hồi các yêu cầu). Tuy nhiên, một tác vụ luồng hoạt động trên các sự kiện ngay sau khi chúng xảy ra, trong khi một tác vụ theo lô hoạt động trên một tập dữ liệu đầu vào cố định. Sự khác biệt này cho phép các hệ thống xử lý luồng có độ trễ thấp hơn so với các hệ thống theo lô tương đương. Vì xử lý luồng được xây dựng dựa trên nền tảng xử lý theo lô, chúng ta sẽ thảo luận về nó ở Chương 11.

Như chúng ta sẽ thấy trong chương này, xử lý theo lô là một khối xây dựng quan trọng trong hành trình kiến tạo các ứng dụng đáng tin cậy, có khả năng mở rộng (scalability) và dễ bảo trì. Ví dụ, MapReduce — một thuật toán xử lý theo lô được công bố vào năm 2004 [1] — từng được ca ngợi (có lẽ hơi thái quá) là "thuật toán giúp Google mở rộng quy mô khổng lồ đến vậy" [2]. Sau đó, nó đã được triển khai trong nhiều hệ thống dữ liệu mã nguồn mở khác nhau, bao gồm Hadoop, CouchDB và MongoDB. MapReduce là một mô hình lập trình ở mức khá thấp so với các hệ thống xử lý song song được phát triển cho các kho dữ liệu (data warehouses) từ nhiều năm trước đó [3, 4], nhưng nó là một bước tiến lớn về quy mô xử lý có thể đạt được trên phần cứng phổ thông (commodity hardware). Mặc dù tầm quan trọng của MapReduce hiện nay đang suy giảm [5], việc hiểu nó vẫn rất đáng giá, bởi vì nó cung cấp một bức tranh rõ nét về lý do tại sao và bằng cách nào xử lý theo lô lại hữu ích.

Thực tế, xử lý theo lô là một hình thức điện toán rất lâu đời. Rất lâu trước khi máy tính kỹ thuật số có thể lập trình được phát minh, các máy lập bảng thẻ đục lỗ (punch card tabulating machines) — chẳng hạn như máy Hollerith được sử dụng trong Cuộc điều tra dân số Hoa Kỳ năm 1890 [6] — đã triển khai một dạng xử lý theo lô bán cơ khí để tính toán các thống kê tổng hợp từ lượng dữ liệu đầu vào lớn. Và MapReduce mang một nét tương đồng kỳ lạ với các máy phân loại thẻ cơ điện của IBM từng được sử dụng rộng rãi để xử lý dữ liệu kinh doanh trong những năm 1940 và 1950 [7]. Như thường lệ, lịch sử có xu hướng lặp lại chính nó.

Trong chương này, chúng ta sẽ tìm hiểu về MapReduce cùng một số thuật toán và framework xử lý theo lô khác, đồng thời khám phá cách chúng được sử dụng trong các hệ thống dữ liệu hiện đại. Nhưng trước tiên, để bắt đầu, chúng ta sẽ xem xét việc xử lý dữ liệu bằng các công cụ Unix tiêu chuẩn. Ngay cả khi bạn đã quen thuộc với chúng, việc nhắc lại về triết lý Unix vẫn rất đáng giá, bởi vì các ý tưởng và bài học từ Unix được kế thừa trực tiếp sang các hệ thống dữ liệu phân tán quy mô lớn và không đồng nhất.

## Xử lý theo lô với các công cụ Unix

Hãy bắt đầu bằng một ví dụ đơn giản. Giả sử bạn có một máy chủ web ghi thêm một dòng vào tệp nhật ký (log file) mỗi lần nó phục vụ một yêu cầu. Ví dụ, khi sử dụng định dạng nhật ký truy cập mặc định của nginx, một dòng trong tệp nhật ký có thể trông như thế này:

> `216.58.210.78 - - [27/Feb/2015:17:55:11 +0000] "GET /css/typography.css HTTP/1.1" 200 3377 "http://martin.kleppmann.com/" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/40.0.2214.115 Safari/537.36"`

(Thực tế đó là một dòng duy nhất; ở đây chỉ ngắt xuống nhiều dòng để dễ đọc.) Có rất nhiều thông tin trong dòng đó. Để diễn giải nó, bạn cần xem định nghĩa của định dạng nhật ký như sau:

> `$remote_addr - $remote_user [$time_local] "$request" $status $body_bytes_sent "$http_referer" "$http_user_agent"`

Như vậy, một dòng nhật ký này cho biết vào ngày 27 tháng 2 năm 2015, lúc 17:55:11 UTC, máy chủ đã nhận được một yêu cầu cho tệp `/css/typography.css` từ địa chỉ IP máy khách `216.58.210.78`. Người dùng chưa xác thực, nên `$remote_user` được đặt là dấu gạch ngang (`-`). Trạng thái phản hồi là `200` (tức là yêu cầu thành công), và phản hồi có kích thước `3,377` byte. Trình duyệt web là Chrome 40, và nó đã tải tệp đó vì tệp được tham chiếu trong trang tại URL `http://martin.kleppmann.com/`.

### Phân tích nhật ký đơn giản

Có nhiều công cụ có thể lấy các tệp nhật ký này và xuất ra các báo cáo đẹp mắt về lưu lượng truy cập trang web của bạn, nhưng để thực hành, hãy tự xây dựng công cụ của riêng chúng ta bằng các công cụ Unix cơ bản. Ví dụ, giả sử bạn muốn tìm năm trang phổ biến nhất trên trang web của mình. Bạn có thể làm điều này trong Unix shell như sau: [i]

> `cat /var/log/nginx/access.log |` (1)
> `awk '{print $7}' |` (2)
> `sort |` (3)
> `uniq -c |` (4)
> `sort -r -n |` (5)
> `head -n 5` (6)

1. Đọc tệp nhật ký.
2. Tách mỗi dòng thành các trường theo khoảng trắng, và chỉ xuất ra trường thứ bảy từ mỗi dòng — tình cờ đây chính là URL được yêu cầu. Trong dòng ví dụ của chúng ta, URL yêu cầu này là `/css/typography.css`.
3. Sắp xếp danh sách các URL được yêu cầu theo thứ tự bảng chữ cái. Nếu một URL nào đó được yêu cầu $n$ lần, thì sau khi sắp xếp, tệp sẽ chứa cùng URL đó lặp lại $n$ lần liên tiếp.
4. Lệnh `uniq` lọc bỏ các dòng lặp lại trong đầu vào của nó bằng cách kiểm tra xem hai dòng liền kề có giống nhau hay không. Tùy chọn `-c` bảo nó xuất kèm thêm một bộ đếm: với mỗi URL phân biệt, nó báo cáo số lần URL đó xuất hiện trong đầu vào.
5. Lệnh `sort` thứ hai sắp xếp theo con số (`-n`) ở đầu mỗi dòng, tức là số lần URL được yêu cầu. Sau đó nó trả về kết quả theo thứ tự đảo ngược (`-r`), tức là con số lớn nhất đứng đầu.
6. Cuối cùng, `head` chỉ xuất ra năm dòng đầu tiên (`-n 5`) của đầu vào, và loại bỏ phần còn lại.

Đầu ra của chuỗi lệnh đó trông sẽ giống như thế này:

> `4189 /favicon.ico`
> `3631 /2013/05/24/improving-security-of-ssh-private-keys.html`
> `2124 /2012/12/05/schema-evolution-in-avro-protocol-buffers-thrift.html`
> `1369 /`
> `915 /css/typography.css`

Mặc dù dòng lệnh trên có vẻ hơi khó hiểu nếu bạn chưa quen với các công cụ Unix, nó lại cực kỳ mạnh mẽ. Nó sẽ xử lý hàng gigabyte tệp nhật ký chỉ trong vài giây, và bạn có thể dễ dàng điều chỉnh việc phân tích cho phù hợp với nhu cầu của mình. Ví dụ, nếu bạn muốn loại bỏ các tệp CSS khỏi báo cáo, hãy đổi tham số của `awk` thành `'$7 !~ /\.css$/ {print $7}'`. Nếu bạn muốn đếm các địa chỉ IP máy khách hàng đầu thay vì các trang hàng đầu, hãy đổi tham số của `awk` thành `'{print $1}'`. Cứ thế tiếp tục. Chúng ta không có đủ không gian trong cuốn sách này để khám phá chi tiết các công cụ Unix, nhưng chúng rất đáng để tìm hiểu. Đáng ngạc nhiên là rất nhiều phân tích dữ liệu có thể được thực hiện chỉ trong vài phút bằng cách kết hợp `awk`, `sed`, `grep`, `sort`, `uniq` và `xargs`, và chúng đạt hiệu năng tốt đến kinh ngạc [8].

---
> [i] Một số người rất thích chỉ ra rằng `cat` là không cần thiết ở đây, vì tệp đầu vào có thể được truyền trực tiếp làm đối số cho `awk`. Tuy nhiên, luồng ống tuyến tính (linear pipeline) sẽ rõ ràng hơn khi được viết theo cách này.

#### Chuỗi lệnh so với chương trình tự viết

Thay vì dùng chuỗi lệnh Unix, bạn có thể viết một chương trình đơn giản để làm điều tương tự. Ví dụ, trong Ruby, nó có thể trông giống như sau:

> `counts = Hash.new(0)` (1)
> `File.open('/var/log/nginx/access.log') do |file|`
> `  file.each do |line|`
> `    url = line.split[6]` (2)
> `    counts[url] += 1` (3)
> `  end`
> `end`
> `top5 = counts.map{|url, count| [count, url] }.sort.reverse[0...5]` (4)
> `top5.each{|count, url| puts "#{count} #{url}" }` (5)

1. `counts` là một bảng băm (hash table) giữ bộ đếm cho số lần chúng ta gặp mỗi URL. Giá trị mặc định của bộ đếm là 0.
2. Từ mỗi dòng của nhật ký, ta lấy URL là trường thứ bảy phân tách bởi khoảng trắng (chỉ số mảng ở đây là `6` vì mảng trong Ruby đánh số từ 0).
3. Tăng bộ đếm cho URL ở dòng nhật ký hiện tại.
4. Sắp xếp nội dung bảng băm theo giá trị bộ đếm (giảm dần), và lấy năm mục đứng đầu.
5. In ra năm mục đứng đầu đó.

Chương trình này không súc tích bằng chuỗi ống dẫn (pipe) Unix, nhưng khá dễ đọc, và việc bạn thích cách nào hơn phần nào phụ thuộc vào gu thẩm mỹ. Tuy nhiên, bên cạnh những khác biệt bề nổi về cú pháp giữa hai cách, có một sự khác biệt lớn trong luồng thực thi, điều sẽ bộc lộ rõ nếu bạn chạy phân tích này trên một tệp lớn.

#### Sắp xếp so với tổng hợp trong bộ nhớ

Đoạn mã Ruby giữ một bảng băm trong bộ nhớ (in-memory) chứa các URL, trong đó mỗi URL được ánh xạ tới số lần nó xuất hiện. Ví dụ đường ống (pipeline) Unix không có bảng băm như vậy, mà thay vào đó dựa vào việc sắp xếp một danh sách các URL trong đó nhiều lần xuất hiện của cùng một URL đơn giản được lặp lại.

Cách tiếp cận nào tốt hơn? Điều đó phụ thuộc vào số lượng URL khác nhau mà bạn có. Đối với hầu hết các trang web quy mô nhỏ đến vừa, bạn có thể chứa vừa toàn bộ các URL phân biệt cùng bộ đếm cho mỗi URL trong (giả sử) 1 GB bộ nhớ. Trong ví dụ này, tập làm việc (working set) của tác vụ — lượng bộ nhớ mà tác vụ cần truy cập ngẫu nhiên — chỉ phụ thuộc vào số lượng URL phân biệt: nếu có một triệu dòng nhật ký cho cùng một URL duy nhất, không gian cần thiết trong bảng băm vẫn chỉ là một URL cộng với kích thước của bộ đếm. Nếu tập làm việc này đủ nhỏ, bảng băm trong bộ nhớ hoạt động rất tốt — ngay cả trên một chiếc máy tính xách tay.

Mặt khác, nếu tập làm việc của tác vụ lớn hơn bộ nhớ khả dụng, cách tiếp cận sắp xếp có lợi thế là nó có thể tận dụng đĩa cứng một cách hiệu quả. Đây chính là nguyên lý tương tự như chúng ta đã thảo luận trong phần "SSTables và LSM-Trees" ở trang 76: các khối dữ liệu có thể được sắp xếp trong bộ nhớ và ghi ra đĩa dưới dạng các tệp phân đoạn (segment files), sau đó nhiều phân đoạn đã sắp xếp có thể được trộn (merge) thành một tệp đã sắp xếp lớn hơn. Thuật toán sắp xếp trộn (mergesort) có các mẫu truy cập tuần tự hoạt động rất tốt trên đĩa. (Hãy nhớ rằng việc tối ưu hóa cho I/O tuần tự là một chủ đề lặp đi lặp lại trong Chương 3. Cùng một mẫu thiết kế đó lại xuất hiện ở đây.)

Tiện ích `sort` trong GNU Coreutils (Linux) tự động xử lý các tập dữ liệu lớn hơn bộ nhớ bằng cách tràn ra đĩa (spilling to disk), và tự động song song hóa việc sắp xếp trên nhiều lõi CPU [9]. Điều này có nghĩa là chuỗi lệnh Unix đơn giản mà chúng ta thấy trước đó dễ dàng mở rộng quy mô lên các tập dữ liệu lớn mà không bị hết bộ nhớ. Điểm nghẽn (bottleneck) có khả năng sẽ nằm ở tốc độ đọc tệp đầu vào từ đĩa.

### Triết lý Unix

Không phải ngẫu nhiên mà chúng ta có thể phân tích một tệp nhật ký khá dễ dàng bằng chuỗi lệnh như trong ví dụ trước: thực chất đây là một trong những ý tưởng thiết kế cốt lõi của Unix, và đến tận ngày nay nó vẫn còn nguyên giá trị đến kinh ngạc. Hãy cùng tìm hiểu sâu hơn một chút để chúng ta có thể vay mượn một số ý tưởng từ Unix [10].

Doug McIlroy, người phát minh ra ống dẫn (pipe) trong Unix, lần đầu tiên mô tả chúng như thế này vào năm 1964 [11]:

> "Chúng ta nên có một cách nào đó để kết nối các chương trình giống như [một] vòi tưới vườn — vặn thêm một đoạn khác vào khi cần xử lý dữ liệu theo một cách khác. Đây cũng là cách của I/O."

Phép ẩn dụ về đường ống nước đã gắn liền từ đó, và ý tưởng kết nối các chương trình bằng ống dẫn đã trở thành một phần của thứ ngày nay được gọi là *triết lý Unix* — một tập hợp các nguyên lý thiết kế trở nên phổ biến trong cộng đồng các nhà phát triển và người dùng Unix. Triết lý này được mô tả vào năm 1978 như sau [12, 13]:

1. Hãy làm cho mỗi chương trình làm tốt một việc duy nhất. Để làm một công việc mới, hãy xây dựng mới từ đầu thay vì làm phức tạp các chương trình cũ bằng cách thêm các "tính năng" mới.
2. Hãy kỳ vọng đầu ra của mọi chương trình sẽ trở thành đầu vào cho một chương trình khác, có thể chưa được biết đến. Đừng làm lộn xộn đầu ra bằng những thông tin thừa thãi. Tránh các định dạng đầu vào dạng cột cứng nhắc hoặc dạng nhị phân. Đừng khăng khăng đòi đầu vào tương tác.
3. Thiết kế và xây dựng phần mềm, kể cả hệ điều hành, để có thể thử nghiệm sớm, lý tưởng là trong vòng vài tuần. Đừng ngần ngại vứt bỏ những phần cồng kềnh và xây dựng lại chúng.
4. Hãy ưu tiên sử dụng công cụ hơn là nhân công thiếu kỹ năng để giảm nhẹ công việc lập trình, ngay cả khi bạn phải đi đường vòng để xây dựng công cụ và xác định trước rằng sẽ vứt bỏ một số công cụ sau khi dùng xong.

Cách tiếp cận này — tự động hóa, tạo mẫu nhanh (rapid prototyping), lặp tăng tiến (incremental iteration), thân thiện với thử nghiệm, và chia nhỏ các dự án lớn thành những phần dễ quản lý — nghe giống một cách đáng kinh ngạc với các phong trào Agile và DevOps ngày nay. Thật ngạc nhiên khi rất ít thứ thay đổi sau bốn thập kỷ.

Công cụ `sort` là một ví dụ tuyệt vời về một chương trình làm tốt một việc duy nhất. Có thể nói nó là một bản cài đặt sắp xếp tốt hơn những gì hầu hết các ngôn ngữ lập trình có trong thư viện chuẩn của chúng (vốn không tự động tràn ra đĩa và không sử dụng đa luồng, ngay cả khi điều đó có lợi). Thế nhưng, `sort` hầu như không có ích gì nếu đứng một mình. Nó chỉ trở nên mạnh mẽ khi kết hợp với các công cụ Unix khác, chẳng hạn như `uniq`.

Một shell của Unix như `bash` cho phép chúng ta dễ dàng lắp ghép các chương trình nhỏ này thành những tác vụ xử lý dữ liệu mạnh mẽ đến bất ngờ. Mặc dù nhiều chương trình trong số này được viết bởi các nhóm người khác nhau, chúng vẫn có thể được nối lại với nhau một cách linh hoạt. Unix làm gì để tạo ra khả năng lắp ghép (composability) này?

#### Một giao diện đồng nhất

Nếu bạn kỳ vọng đầu ra của một chương trình trở thành đầu vào của một chương trình khác, điều đó có nghĩa là các chương trình đó phải sử dụng cùng một định dạng dữ liệu — nói cách khác, là một giao diện tương thích. Nếu bạn muốn có thể nối đầu ra của bất kỳ chương trình nào vào đầu vào của bất kỳ chương trình nào, điều đó có nghĩa là tất cả các chương trình phải sử dụng cùng một giao diện đầu vào/đầu ra.

Trong Unix, giao diện đó là một tệp (hay chính xác hơn là một *bộ mô tả tệp — file descriptor*). Một tệp chỉ là một chuỗi các byte có thứ tự. Vì đó là một giao diện đơn giản đến vậy, nhiều thứ rất khác nhau có thể được biểu diễn bằng cùng một giao diện: một tệp thực sự trên hệ thống tệp, một kênh giao tiếp tới một tiến trình khác (Unix socket, `stdin`, `stdout`), một trình điều khiển thiết bị (chẳng hạn `/dev/audio` hay `/dev/lp0`), một socket biểu diễn kết nối TCP, v.v. Người ta dễ coi điều này là hiển nhiên, nhưng thực sự rất đáng nể khi những thứ khác biệt đến thế lại có thể chia sẻ một giao diện đồng nhất, nhờ đó chúng có thể dễ dàng cắm nối vào nhau. [ii]

Theo quy ước, nhiều (nhưng không phải tất cả) chương trình Unix coi chuỗi byte này là văn bản ASCII. Ví dụ phân tích nhật ký của chúng ta đã tận dụng thực tế này: `awk`, `sort`, `uniq` và `head` đều coi tệp đầu vào của chúng là một danh sách các bản ghi được phân tách bởi ký tự `\n` (xuống dòng, ASCII `0x0A`). Việc chọn `\n` là tùy ý — có lẽ ký tự phân tách bản ghi ASCII `0x1E` sẽ là lựa chọn tốt hơn, vì nó được sinh ra cho mục đích này [14] — nhưng dù sao đi nữa, việc tất cả các chương trình này chuẩn hóa sử dụng cùng một ký tự phân tách bản ghi đã cho phép chúng tương tác được với nhau.

Việc phân tích cú pháp (parsing) từng bản ghi (tức là một dòng đầu vào) lại mơ hồ hơn. Các công cụ Unix thường tách một dòng thành các trường bằng khoảng trắng hoặc ký tự tab, nhưng CSV (phân tách bằng dấu phẩy), phân tách bằng dấu gạch đứng (`|`) và các cách mã hóa khác cũng được dùng. Ngay cả một công cụ khá đơn giản như `xargs` cũng có tới nửa tá tùy chọn dòng lệnh để chỉ định cách phân tích đầu vào của nó. Giao diện đồng nhất bằng văn bản ASCII phần lớn hoạt động tốt, nhưng nó không hẳn là hoàn mỹ: ví dụ phân tích nhật ký của chúng ta đã dùng `{print $7}` để trích xuất URL, điều này không dễ đọc chút nào. Trong một thế giới lý tưởng, nó có thể đã là `{print $request_url}` hay thứ gì đó đại loại thế. Chúng ta sẽ quay lại ý tưởng này sau.

Mặc dù chưa hoàn hảo, nhưng thậm chí nhiều thập kỷ sau, giao diện đồng nhất của Unix vẫn là một điều đáng kinh ngạc. Không có nhiều phần mềm tương tác và lắp ghép mượt mà được như các công cụ Unix: bạn không thể dễ dàng đẩy nội dung hộp thư đến và lịch sử mua sắm trực tuyến của mình qua một công cụ phân tích tự viết vào một bảng tính rồi đăng kết quả lên mạng xã hội hay wiki. Ngày nay, việc các chương trình phối hợp với nhau trơn tru như công cụ Unix là ngoại lệ, chứ không phải quy luật. Ngay cả các cơ sở dữ liệu có cùng mô hình dữ liệu cũng thường không giúp bạn dễ dàng lấy dữ liệu ra từ cái này để đưa vào cái kia. Sự thiếu hụt khả năng tích hợp này dẫn đến sự phân mảnh dữ liệu (Balkanization of data).

---
> [ii] Một ví dụ khác về giao diện đồng nhất là URL và HTTP, nền tảng của web. Một URL định danh một thứ (tài nguyên) cụ thể trên một trang web, và bạn có thể liên kết tới bất kỳ URL nào từ bất kỳ trang web nào khác. Một người dùng với trình duyệt web do đó có thể nhảy mượt mà giữa các trang web bằng cách đi theo các liên kết, mặc dù các máy chủ có thể được vận hành bởi những tổ chức hoàn toàn không liên quan gì đến nhau. Nguyên lý này ngày nay có vẻ hiển nhiên, nhưng nó là một phát kiến then chốt làm nên thành công của web như hiện tại. Các hệ thống trước đó không đồng nhất như vậy: ví dụ, trong kỷ nguyên của các hệ thống bảng tin điện tử (BBS), mỗi hệ thống có số điện thoại và cấu hình tốc độ baud riêng. Một tham chiếu từ BBS này sang BBS khác sẽ phải ở dạng một số điện thoại và cài đặt modem; người dùng sẽ phải cúp máy, quay số tới BBS kia, rồi tự tìm thủ công thông tin mình đang tìm kiếm. Không thể nào liên kết trực tiếp tới một mẩu nội dung nào đó bên trong một BBS khác.

#### Tách biệt logic và đấu nối

Một đặc trưng khác của các công cụ Unix là việc chúng sử dụng đầu vào chuẩn (`stdin`) và đầu ra chuẩn (`stdout`). Nếu bạn chạy một chương trình mà không chỉ định gì thêm, `stdin` sẽ đến từ bàn phím và `stdout` sẽ đi ra màn hình. Tuy nhiên, bạn cũng có thể lấy đầu vào từ một tệp và/hoặc chuyển hướng đầu ra vào một tệp. Ống dẫn (pipe) cho phép bạn gắn `stdout` của một tiến trình vào `stdin` của một tiến trình khác (với một bộ đệm nhỏ trong bộ nhớ, và không cần ghi toàn bộ luồng dữ liệu trung gian ra đĩa).

Một chương trình vẫn có thể đọc và ghi tệp trực tiếp nếu cần, nhưng cách tiếp cận của Unix phát huy tác dụng tốt nhất khi một chương trình không bận tâm tới các đường dẫn tệp cụ thể mà chỉ đơn giản sử dụng `stdin` và `stdout`. Điều này cho phép người dùng shell đấu nối đầu vào và đầu ra theo bất kỳ cách nào họ muốn; chương trình không biết và không quan tâm đầu vào đến từ đâu và đầu ra sẽ đi về đâu. (Có thể nói đây là một dạng ghép nối lỏng — loose coupling, gắn kết muộn — late binding [15], hoặc đảo ngược điều khiển — inversion of control [16].) Việc tách biệt phần đấu nối đầu vào/đầu ra khỏi logic của chương trình giúp dễ dàng lắp ghép các công cụ nhỏ thành các hệ thống lớn hơn.

Bạn thậm chí có thể tự viết chương trình của riêng mình và kết hợp chúng với các công cụ do hệ điều hành cung cấp. Chương trình của bạn chỉ cần đọc đầu vào từ `stdin` và ghi đầu ra ra `stdout`, là nó đã có thể tham gia vào các đường ống xử lý dữ liệu. Trong ví dụ phân tích nhật ký, bạn có thể viết một công cụ dịch chuỗi `user-agent` thành tên định danh trình duyệt hợp lý hơn, hoặc một công cụ dịch địa chỉ IP thành mã quốc gia, rồi đơn giản cắm nó vào đường ống. Chương trình `sort` không quan tâm nó đang giao tiếp với một phần khác của hệ điều hành hay với một chương trình do bạn viết.

Tuy nhiên, có những giới hạn đối với những gì bạn có thể làm với `stdin` và `stdout`. Các chương trình cần nhiều đầu vào hoặc nhiều đầu ra vẫn làm được nhưng khá rắc rối. Bạn không thể nối trực tiếp đầu ra của một chương trình vào một kết nối mạng [17, 18]. [iii] Nếu một chương trình trực tiếp mở tệp để đọc và ghi, hoặc khởi chạy một chương trình khác làm tiến trình con, hoặc mở một kết nối mạng, thì phần I/O đó đã bị tự đấu nối bởi chính chương trình. Nó vẫn có thể cấu hình được (ví dụ thông qua các tùy chọn dòng lệnh), nhưng sự linh hoạt trong việc đấu nối đầu vào và đầu ra ngay trong shell sẽ bị giảm đi.

---
> [iii] Ngoại trừ việc dùng một công cụ riêng biệt, chẳng hạn như `netcat` hoặc `curl`. Unix ban đầu cố gắng biểu diễn mọi thứ dưới dạng tệp, nhưng BSD sockets API đã đi chệch khỏi quy ước đó [17]. Các hệ điều hành nghiên cứu như Plan 9 và Inferno nhất quán hơn trong việc sử dụng tệp: chúng biểu diễn một kết nối TCP như một tệp trong `/net/tcp` [18].

#### Tính minh bạch và khả năng thử nghiệm

Một phần lý do khiến các công cụ Unix thành công đến vậy là chúng giúp bạn rất dễ nhìn thấy chuyện gì đang diễn ra:

- Các tệp đầu vào cho lệnh Unix thường được coi là bất biến (immutable). Điều này có nghĩa là bạn có thể chạy lại các lệnh bao nhiêu lần tùy thích, thử nghiệm nhiều tùy chọn dòng lệnh khác nhau mà không làm hỏng các tệp đầu vào.
- Bạn có thể ngắt đường ống ở bất kỳ điểm nào, đẩy đầu ra vào `less` và xem nó có đúng định dạng kỳ vọng hay không. Khả năng kiểm tra trực quan này rất tuyệt vời cho việc gỡ lỗi (debugging).
- Bạn có thể ghi đầu ra của một giai đoạn trong đường ống vào một tệp và dùng tệp đó làm đầu vào cho giai đoạn tiếp theo. Điều này cho phép bạn khởi chạy lại giai đoạn sau mà không cần chạy lại toàn bộ đường ống từ đầu.

Do đó, mặc dù các công cụ Unix là những công cụ khá thô mộc và đơn giản so với trình tối ưu hóa truy vấn (query optimizer) của một cơ sở dữ liệu quan hệ, chúng vẫn cực kỳ hữu ích, đặc biệt là cho việc thử nghiệm. Tuy nhiên, hạn chế lớn nhất của các công cụ Unix là chúng chỉ chạy trên một máy đơn lẻ — và đó chính là lúc các công cụ như Hadoop bước vào cuộc chơi.

## MapReduce và Hệ thống tệp phân tán

MapReduce phần nào giống như các công cụ Unix, nhưng được phân tán trên hàng nghìn máy tính tiềm năng. Giống như công cụ Unix, nó là một công cụ khá thô mộc, dùng sức mạnh thuần túy (brute-force), nhưng lại hiệu quả đến bất ngờ.

Một tác vụ (job) MapReduce đơn lẻ có thể so sánh với một tiến trình Unix đơn lẻ: nó nhận một hoặc nhiều đầu vào và tạo ra một hoặc nhiều đầu ra. Giống như hầu hết các công cụ Unix, việc chạy một tác vụ MapReduce thông thường không làm thay đổi đầu vào và không gây ra bất kỳ tác dụng phụ (side effects) nào ngoài việc tạo ra đầu ra. Các tệp đầu ra được ghi một lần, theo cách tuần tự (không chỉnh sửa bất kỳ phần nào đã tồn tại của tệp sau khi nó được ghi).

Trong khi các công cụ Unix sử dụng `stdin` và `stdout` làm đầu vào và đầu ra, các tác vụ MapReduce đọc và ghi tệp trên một *hệ thống tệp phân tán (distributed filesystem)*. Trong bản cài đặt MapReduce của Hadoop, hệ thống tệp đó được gọi là *HDFS (Hadoop Distributed File System)*, một bản tái triển khai mã nguồn mở của *Google File System (GFS)* [19]. Ngoài HDFS còn có nhiều hệ thống tệp phân tán khác tồn tại, chẳng hạn như GlusterFS và Quantcast File System (QFS) [20]. Các dịch vụ lưu trữ đối tượng (object storage services) như Amazon S3, Azure Blob Storage và OpenStack Swift [21] cũng tương tự ở nhiều khía cạnh. [iv] Trong chương này, chúng ta sẽ chủ yếu dùng HDFS làm ví dụ xuyên suốt, nhưng các nguyên lý đều áp dụng cho bất kỳ hệ thống tệp phân tán nào.

HDFS dựa trên nguyên lý không chia sẻ (shared-nothing principle — xem phần giới thiệu Phần II), trái ngược với cách tiếp cận dùng chung đĩa (shared-disk) của các kiến trúc Network Attached Storage (NAS) và Storage Area Network (SAN). Lưu trữ dùng chung đĩa được triển khai bởi một thiết bị lưu trữ tập trung, thường sử dụng phần cứng chuyên dụng và hạ tầng mạng đặc biệt như Fibre Channel. Ngược lại, cách tiếp cận không chia sẻ không đòi hỏi phần cứng đặc biệt nào, chỉ cần các máy tính được kết nối bằng một mạng trung tâm dữ liệu thông thường.

HDFS bao gồm một tiến trình nền (daemon process) chạy trên mỗi máy, mở ra một dịch vụ mạng cho phép các nút mạng (nodes) khác truy cập các tệp được lưu trên máy đó (giả sử rằng mỗi máy đa dụng trong trung tâm dữ liệu đều có gắn một số ổ đĩa). Một máy chủ trung tâm gọi là *NameNode* theo dõi xem các khối tệp (file blocks) nào đang được lưu trên máy nào. Như vậy, về mặt khái niệm, HDFS tạo ra một hệ thống tệp khổng lồ duy nhất có thể sử dụng dung lượng trên ổ đĩa của tất cả các máy đang chạy tiến trình nền đó.

Để chịu được lỗi máy và lỗi ổ đĩa, các khối tệp được nhân bản dữ liệu (replication) trên nhiều máy. Việc nhân bản có thể đơn giản là lưu nhiều bản sao của cùng dữ liệu trên nhiều máy như trong Chương 5, hoặc sử dụng một cơ chế mã hóa xóa (erasure coding) như mã Reed-Solomon, cho phép khôi phục dữ liệu bị mất với chi phí lưu trữ phụ trội (storage overhead) thấp hơn so với nhân bản toàn phần [20, 22]. Các kỹ thuật này tương tự như RAID, vốn cung cấp tính dự phòng trên nhiều ổ đĩa gắn vào cùng một máy; điểm khác biệt là trong hệ thống tệp phân tán, việc truy cập tệp và nhân bản được thực hiện qua một mạng trung tâm dữ liệu thông thường mà không cần phần cứng chuyên dụng.

HDFS đã mở rộng quy mô rất tốt: tại thời điểm viết sách, những hệ thống HDFS lớn nhất chạy trên hàng chục nghìn máy, với tổng dung lượng lưu trữ lên tới hàng trăm petabyte [23]. Quy mô lớn như vậy trở nên khả thi là bởi vì chi phí lưu trữ và truy cập dữ liệu trên HDFS, sử dụng phần cứng phổ thông và phần mềm mã nguồn mở, thấp hơn nhiều so với dung lượng tương đương trên một thiết bị lưu trữ chuyên dụng [24].

---
> [iv] Một điểm khác biệt là với HDFS, các tác vụ tính toán có thể được lên lịch để chạy ngay trên máy đang lưu trữ bản sao của một tệp cụ thể, trong khi các kho lưu trữ đối tượng thường tách biệt phần lưu trữ và phần tính toán. Việc đọc từ đĩa cục bộ mang lại lợi thế về hiệu năng nếu băng thông (bandwidth) mạng là điểm nghẽn. Tuy nhiên lưu ý rằng nếu mã hóa xóa (erasure coding) được sử dụng, lợi thế cục bộ (locality) này sẽ mất đi, bởi vì dữ liệu từ nhiều máy phải được kết hợp lại để tái tạo tệp ban đầu [20].

### Thực thi tác vụ MapReduce

MapReduce là một framework lập trình cho phép bạn viết mã để xử lý các tập dữ liệu lớn trong một hệ thống tệp phân tán như HDFS. Cách dễ nhất để hiểu nó là liên hệ lại với ví dụ phân tích nhật ký máy chủ web trong phần "Phân tích nhật ký đơn giản" ở trang 391. Mẫu hình xử lý dữ liệu trong MapReduce rất giống với ví dụ này:

1. Đọc một tập các tệp đầu vào, và tách nó thành các bản ghi. Trong ví dụ nhật ký máy chủ web, mỗi bản ghi là một dòng trong nhật ký (tức là `\n` là ký tự phân tách bản ghi).
2. Gọi hàm *mapper* để trích xuất một khóa (key) và một giá trị (value) từ mỗi bản ghi đầu vào. Trong ví dụ trên, hàm mapper là `awk '{print $7}'`: nó trích xuất URL (`$7`) làm khóa, và để trống giá trị.
3. Sắp xếp tất cả các cặp khóa-giá trị (key-value pairs) theo khóa. Trong ví dụ nhật ký, việc này được thực hiện bởi lệnh `sort` đầu tiên.
4. Gọi hàm *reducer* để lặp qua các cặp khóa-giá trị đã sắp xếp. Nếu có nhiều lần xuất hiện của cùng một khóa, việc sắp xếp đã đưa chúng nằm liền kề nhau trong danh sách, nên rất dễ dàng kết hợp các giá trị đó lại mà không cần giữ nhiều trạng thái trong bộ nhớ. Trong ví dụ trên, reducer được cài đặt bởi lệnh `uniq -c`, vốn đếm số lượng bản ghi liền kề có cùng khóa.

Bốn bước đó có thể được thực hiện bởi một tác vụ MapReduce duy nhất. Bước 2 (map) và Bước 4 (reduce) là nơi bạn viết mã xử lý dữ liệu tùy chỉnh của mình. Bước 1 (tách tệp thành các bản ghi) được xử lý bởi trình phân tích định dạng đầu vào (input format parser). Bước 3, bước sắp xếp, được thực hiện ngầm định trong MapReduce — bạn không cần phải viết nó, bởi vì đầu ra từ mapper luôn được sắp xếp trước khi đưa cho reducer.

Để tạo một tác vụ MapReduce, bạn cần cài đặt hai hàm gọi lại (callback functions), là *mapper* và *reducer*, hoạt động như sau (xem thêm "Truy vấn MapReduce" ở trang 46):

- **Mapper:** Mapper được gọi một lần cho mỗi bản ghi đầu vào, và nhiệm vụ của nó là trích xuất khóa và giá trị từ bản ghi đầu vào đó. Với mỗi đầu vào, nó có thể sinh ra bất kỳ số lượng cặp khóa-giá trị nào (kể cả không sinh ra cặp nào). Nó không lưu giữ bất kỳ trạng thái nào từ bản ghi đầu vào này sang bản ghi đầu vào khác, nên mỗi bản ghi được xử lý độc lập.
- **Reducer:** Framework MapReduce lấy các cặp khóa-giá trị do các mapper tạo ra, thu thập tất cả các giá trị thuộc về cùng một khóa, và gọi reducer với một trình lặp (iterator) duyệt qua tập hợp các giá trị đó. Reducer có thể tạo ra các bản ghi đầu ra (chẳng hạn như số lần xuất hiện của cùng một URL).

Trong ví dụ nhật ký máy chủ web, chúng ta có một lệnh `sort` thứ hai ở bước 5, để xếp hạng các URL theo số lượng yêu cầu. Trong MapReduce, nếu bạn cần một giai đoạn sắp xếp thứ hai, bạn có thể cài đặt nó bằng cách viết một tác vụ MapReduce thứ hai và dùng đầu ra của tác vụ đầu tiên làm đầu vào cho tác vụ thứ hai. Nhìn theo cách này, vai trò của mapper là chuẩn bị dữ liệu bằng cách đưa nó vào một dạng phù hợp cho việc sắp xếp, và vai trò của reducer là xử lý dữ liệu đã được sắp xếp đó.

#### Thực thi phân tán của MapReduce

Điểm khác biệt chính so với đường ống các lệnh Unix là MapReduce có thể thực thi tính toán theo kiểu xử lý song song (parallelization) trên nhiều máy, mà bạn không cần phải viết mã để xử lý tường minh việc song song hóa đó. Mapper và reducer chỉ thao tác trên từng bản ghi một; chúng không cần biết đầu vào của mình đến từ đâu hay đầu ra sẽ đi về đâu, vì vậy framework có thể xử lý mọi sự phức tạp của việc di chuyển dữ liệu giữa các máy.

Có thể sử dụng các công cụ Unix tiêu chuẩn làm mapper và reducer trong một phép tính phân tán [25], nhưng phổ biến hơn là chúng được cài đặt dưới dạng các hàm trong một ngôn ngữ lập trình thông thường. Trong Hadoop MapReduce, mapper và reducer mỗi thứ là một lớp Java cài đặt một giao diện (interface) cụ thể. Trong MongoDB và CouchDB, mapper và reducer là các hàm JavaScript (xem "Truy vấn MapReduce" ở trang 46).

Hình 10-1 minh họa luồng dữ liệu trong một tác vụ Hadoop MapReduce. Sự song song hóa của nó dựa trên việc phân vùng (partitioning — xem Chương 6): đầu vào của một tác vụ thường là một thư mục trong HDFS, và mỗi tệp hoặc khối tệp bên trong thư mục đầu vào được coi là một phân vùng riêng biệt có thể được xử lý bởi một tác vụ map (map task) riêng biệt (được đánh dấu là `m1`, `m2`, và `m3` trong Hình 10-1). Mỗi tệp đầu vào thường có kích thước hàng trăm megabyte.

Bộ lập lịch MapReduce (không hiển thị trong sơ đồ) cố gắng chạy mỗi mapper trên một trong những máy đang lưu trữ bản sao của tệp đầu vào đó, miễn là máy đó còn đủ tài nguyên RAM và CPU rảnh để chạy tác vụ map [26]. Nguyên lý này được gọi là *đưa tính toán đến gần dữ liệu (putting the computation near the data)* [27]: nó giúp tiết kiệm việc sao chép tệp đầu vào qua mạng, giảm tải mạng và tăng tính cục bộ (locality).

![Hình 10-1](images/fig_10_1.png)

> **Hình 10-1.** Một tác vụ MapReduce với ba mapper (`m1`, `m2`, `m3` đọc từ thư mục đầu vào HDFS) và ba reducer (`r1`, `r2`, `r3` ghi ra thư mục đầu ra HDFS).

Trong hầu hết các trường hợp, mã ứng dụng cần chạy trong tác vụ map chưa có sẵn trên máy được giao nhiệm vụ chạy nó, nên framework MapReduce trước tiên sao chép mã đó (ví dụ: các tệp JAR trong trường hợp chương trình Java) tới các máy phù hợp. Sau đó, nó khởi chạy tác vụ map và bắt đầu đọc tệp đầu vào, truyền từng bản ghi một vào hàm gọi lại mapper. Đầu ra của mapper bao gồm các cặp khóa-giá trị.

Phía reduce của phép tính cũng được phân vùng. Trong khi số lượng tác vụ map được quyết định bởi số lượng khối tệp đầu vào, thì số lượng tác vụ reduce được cấu hình bởi tác giả của tác vụ (nó có thể khác với số lượng tác vụ map). Để đảm bảo rằng mọi cặp khóa-giá trị có cùng khóa đều đi về cùng một reducer, framework sử dụng một hàm băm của khóa để xác định tác vụ reduce nào sẽ nhận một cặp khóa-giá trị cụ thể (xem "Phân vùng theo hàm băm của khóa" ở trang 203).

Các cặp khóa-giá trị phải được sắp xếp, nhưng tập dữ liệu có khả năng quá lớn để sắp xếp bằng thuật toán sắp xếp thông thường trên một máy đơn lẻ. Thay vào đó, việc sắp xếp được thực hiện theo từng giai đoạn. Trước tiên, mỗi tác vụ map phân vùng đầu ra của nó theo reducer, dựa trên hàm băm của khóa. Mỗi phân vùng này được ghi vào một tệp đã sắp xếp trên đĩa cục bộ của mapper, sử dụng một kỹ thuật tương tự như những gì chúng ta đã thảo luận trong phần "SSTables và LSM-Trees" ở trang 76.

Mỗi khi một mapper hoàn tất việc đọc tệp đầu vào và ghi các tệp đầu ra đã sắp xếp của nó, bộ lập lịch MapReduce sẽ thông báo cho các reducer biết rằng chúng có thể bắt đầu lấy các tệp đầu ra từ mapper đó. Các reducer kết nối tới từng mapper và tải xuống các tệp chứa các cặp khóa-giá trị đã sắp xếp cho phân vùng của mình. Quá trình phân vùng theo reducer, sắp xếp và sao chép các phân vùng dữ liệu từ các mapper sang các reducer được gọi là *xáo trộn (shuffle)* [26] (một thuật ngữ gây hiểu nhầm — không giống như việc xào một bộ bài, không có tính ngẫu nhiên nào trong MapReduce cả).

Tác vụ reduce lấy các tệp từ các mapper và trộn (merge) chúng lại với nhau, bảo toàn thứ tự sắp xếp. Do đó, nếu các mapper khác nhau tạo ra các bản ghi có cùng khóa, chúng sẽ nằm liền kề nhau trong đầu vào đã được trộn của reducer.

Reducer được gọi với một khóa và một trình lặp quét tăng tiến qua tất cả các bản ghi có cùng khóa đó (trong một số trường hợp có thể không vừa hết trong bộ nhớ). Reducer có thể dùng logic tùy ý để xử lý các bản ghi này, và có thể sinh ra bất kỳ số lượng bản ghi đầu ra nào. Các bản ghi đầu ra này được ghi vào một tệp trên hệ thống tệp phân tán (thường một bản sao nằm trên đĩa cục bộ của máy chạy reducer, cùng các bản sao nhân bản khác trên các máy khác).

#### Luồng công việc MapReduce

Phạm vi các bài toán bạn có thể giải quyết chỉ với một tác vụ MapReduce đơn lẻ khá hạn chế. Quay lại ví dụ phân tích nhật ký, một tác vụ MapReduce đơn lẻ có thể xác định được số lượt xem trang trên mỗi URL, nhưng không thể tìm ra các URL phổ biến nhất, vì điều đó đòi hỏi một vòng sắp xếp thứ hai. Do đó, rất phổ biến việc các tác vụ MapReduce được nối chuỗi với nhau thành các *luồng công việc (workflows)*, sao cho đầu ra của một tác vụ trở thành đầu vào của tác vụ tiếp theo.

Framework Hadoop MapReduce không có bất kỳ sự hỗ trợ đặc biệt nào cho luồng công việc, nên việc nối chuỗi này được thực hiện ngầm định thông qua tên thư mục: tác vụ đầu tiên phải được cấu hình để ghi đầu ra vào một thư mục chỉ định trong HDFS, và tác vụ thứ hai phải được cấu hình để đọc chính tên thư mục đó làm đầu vào của mình. Từ góc nhìn của framework MapReduce, chúng là hai tác vụ độc lập.

Do đó, các tác vụ MapReduce nối chuỗi ít giống với đường ống các lệnh Unix (vốn truyền đầu ra của tiến trình này làm đầu vào của tiến trình khác một cách trực tiếp, chỉ dùng một bộ đệm nhỏ trong bộ nhớ) mà giống hơn với một chuỗi các lệnh trong đó đầu ra của mỗi lệnh được ghi ra một tệp tạm thời, và lệnh tiếp theo đọc từ tệp tạm thời đó. Thiết kế này có những ưu điểm và nhược điểm mà chúng ta sẽ thảo luận trong phần "Hiện thực hóa trạng thái trung gian" ở trang 419.

Đầu ra của một tác vụ theo lô chỉ được coi là hợp lệ khi tác vụ đã hoàn tất thành công (MapReduce loại bỏ đầu ra dở dang của một tác vụ bị lỗi). Vì vậy, một tác vụ trong luồng công việc chỉ có thể bắt đầu khi các tác vụ trước đó — tức là các tác vụ tạo ra các thư mục đầu vào của nó — đã hoàn tất thành công. Để xử lý các phụ thuộc giữa các lần thực thi tác vụ này, nhiều bộ lập lịch luồng công việc (workflow schedulers) cho Hadoop đã được phát triển, bao gồm Oozie, Azkaban, Luigi, Airflow và Pinball [28]. Các bộ lập lịch này cũng có những tính năng quản lý hữu ích khi bảo trì một tập hợp lớn các tác vụ theo lô.

Các luồng công việc gồm 50 đến 100 tác vụ MapReduce rất phổ biến khi xây dựng các hệ thống gợi ý [29], và trong một tổ chức lớn, nhiều nhóm khác nhau có thể đang chạy các tác vụ khác nhau đọc đầu ra của nhau. Sự hỗ trợ của công cụ là rất quan trọng để quản lý những luồng dữ liệu phức tạp như vậy. Nhiều công cụ ở mức cao hơn cho Hadoop, chẳng hạn như Pig [30], Hive [31], Cascading [32], Crunch [33] và FlumeJava [34], cũng thiết lập các luồng công việc gồm nhiều giai đoạn MapReduce được tự động đấu nối với nhau một cách phù hợp.

### Phép nối phía Reduce (Reduce-Side Joins) và Gom nhóm (Grouping)

Chúng ta đã thảo luận về phép nối (joins) ở Chương 2 trong ngữ cảnh của các mô hình dữ liệu và ngôn ngữ truy vấn, nhưng vẫn chưa đi sâu vào cách các phép nối thực sự được cài đặt. Đã đến lúc chúng ta nối lại mạch truyện đó.

Trong nhiều tập dữ liệu, việc một bản ghi có mối liên kết với một bản ghi khác rất phổ biến: khóa ngoại (foreign key) trong mô hình quan hệ, tham chiếu tài liệu (document reference) trong mô hình tài liệu, hoặc cạnh (edge) trong mô hình đồ thị. Một phép nối là cần thiết bất cứ khi nào bạn có đoạn mã cần truy cập các bản ghi ở cả hai phía của mối liên kết đó (cả bản ghi giữ tham chiếu lẫn bản ghi được tham chiếu). Như đã thảo luận ở Chương 2, việc phi chuẩn hóa (denormalization) có thể làm giảm nhu cầu về phép nối nhưng nhìn chung không thể loại bỏ hoàn toàn. [v]

Trong một cơ sở dữ liệu, nếu bạn thực thi một truy vấn chỉ liên quan đến một số lượng nhỏ bản ghi, cơ sở dữ liệu thường sẽ sử dụng một chỉ mục (index) để nhanh chóng định vị các bản ghi quan tâm (xem Chương 3). Nếu truy vấn liên quan đến các phép nối, nó có thể đòi hỏi nhiều lần tra cứu chỉ mục. Tuy nhiên, MapReduce không có khái niệm về chỉ mục — ít nhất là không theo nghĩa thông thường.

Khi một tác vụ MapReduce được cung cấp một tập các tệp làm đầu vào, nó đọc toàn bộ nội dung của tất cả các tệp đó; một cơ sở dữ liệu sẽ gọi thao tác này là *quét toàn bộ bảng (full table scan)*. Nếu bạn chỉ muốn đọc một số lượng nhỏ bản ghi, việc quét toàn bộ bảng là đắt đỏ một cách thái quá so với tra cứu chỉ mục. Tuy nhiên, trong các truy vấn phân tích (xem "Xử lý giao dịch hay Phân tích?" ở trang 90), việc muốn tính toán các giá trị tổng hợp trên một số lượng lớn bản ghi là rất phổ biến. Trong trường hợp này, việc quét toàn bộ đầu vào có thể là một việc làm khá hợp lý, đặc biệt nếu bạn có thể song song hóa quá trình xử lý trên nhiều máy.

Khi chúng ta nói về phép nối trong ngữ cảnh xử lý theo lô, ý chúng ta là giải quyết toàn bộ các lần xuất hiện của một mối liên kết nào đó trong một tập dữ liệu. Ví dụ, chúng ta giả định rằng một tác vụ đang xử lý dữ liệu cho tất cả người dùng cùng một lúc, chứ không chỉ đơn thuần tra cứu dữ liệu cho một người dùng cụ thể (việc đó sẽ được thực hiện hiệu quả hơn nhiều bằng chỉ mục).

---
> [v] Các phép nối mà chúng ta nói đến trong cuốn sách này nhìn chung là *phép nối bằng (equi-joins)*, loại phép nối phổ biến nhất, trong đó một bản ghi được liên kết với các bản ghi khác có giá trị giống hệt nhau ở một trường cụ thể (chẳng hạn như một ID). Một số cơ sở dữ liệu hỗ trợ các loại phép nối tổng quát hơn, ví dụ sử dụng toán tử nhỏ hơn thay vì toán tử bằng, nhưng chúng ta không có đủ không gian để trình bày ở đây.

#### Ví dụ: phân tích sự kiện hoạt động của người dùng

Một ví dụ điển hình về phép nối trong một tác vụ theo lô được minh họa trong Hình 10-2. Bên trái là nhật ký các sự kiện mô tả những gì người dùng đã đăng nhập thực hiện trên một trang web (được gọi là *sự kiện hoạt động — activity events* hay *dữ liệu chuỗi nhấp chuột — clickstream data*), và bên phải là cơ sở dữ liệu người dùng. Bạn có thể coi ví dụ này như một phần của *lược đồ hình sao (star schema)* (xem "Hình sao và Bông tuyết: Lược đồ cho Phân tích" ở trang 93): nhật ký sự kiện là bảng sự kiện (fact table), và cơ sở dữ liệu người dùng là một trong các bảng chiều (dimensions).

**Sự kiện hoạt động của người dùng (User activity events):**
- `user 105 clicked button ... to load URL ...`
- `user 296 viewed the profile of user 134`
- `user 251 logged out from browser session ...`
- `user 184 loaded page with URL ...`
- `user 101 posted a response to message ...`
- `user 156 clicked the help button on page ...`
- `user 301 clicked a link in email ...`
- `user 123 searched for the keyword ...`

**Cơ sở dữ liệu người dùng (User database):**

| `user_id` | `email` | `date_of_birth` |
| :--- | :--- | :--- |
| 100 | `atilla@example.com` | 1991-02-15 |
| 101 | `beth@foo.com` | 1952-06-29 |
| 102 | `chunzhi@test.net` | 1967-09-08 |
| 103 | `devaraj@example.net` | 1947-12-18 |
| 104 | `evelyn@example.com` | 1989-01-30 |
| 105 | `flavio@foo.com` | 1971-05-05 |

![Hình 10-2](images/fig_10_2.png)

> **Hình 10-2.** Một phép nối giữa nhật ký sự kiện hoạt động của người dùng và cơ sở dữ liệu hồ sơ người dùng.

Một tác vụ phân tích có thể cần đối chiếu hoạt động của người dùng với thông tin hồ sơ người dùng: ví dụ, nếu hồ sơ chứa tuổi hoặc ngày sinh của người dùng, hệ thống có thể xác định những trang nào phổ biến nhất với các nhóm tuổi nào. Tuy nhiên, các sự kiện hoạt động chỉ chứa ID người dùng, chứ không chứa đầy đủ thông tin hồ sơ người dùng. Việc nhúng thông tin hồ sơ đó vào trong từng sự kiện hoạt động đơn lẻ rất có thể sẽ quá lãng phí. Do đó, các sự kiện hoạt động cần được nối (join) với cơ sở dữ liệu hồ sơ người dùng.

Cách cài đặt đơn giản nhất cho phép nối này là duyệt qua từng sự kiện hoạt động một và truy vấn cơ sở dữ liệu người dùng (trên một máy chủ từ xa) cho mỗi ID người dùng mà nó gặp. Cách này khả thi, nhưng rất có thể sẽ gặp phải hiệu năng cực kỳ tồi tệ: thông lượng xử lý sẽ bị giới hạn bởi thời gian khứ hồi (round-trip time) tới máy chủ cơ sở dữ liệu, hiệu quả của một bộ nhớ đệm cục bộ sẽ phụ thuộc rất nhiều vào sự phân bố của dữ liệu, và việc chạy một số lượng lớn truy vấn song song có thể dễ dàng làm quá tải cơ sở dữ liệu [35].

Để đạt được thông lượng tốt trong một tiến trình theo lô, phép tính phải (càng nhiều càng tốt) cục bộ trên một máy. Việc thực hiện các yêu cầu truy cập ngẫu nhiên qua mạng cho mỗi bản ghi bạn muốn xử lý là quá chậm. Hơn nữa, việc truy vấn một cơ sở dữ liệu từ xa đồng nghĩa với việc tác vụ theo lô trở nên *không tất định (nondeterministic)*, bởi vì dữ liệu trong cơ sở dữ liệu từ xa có thể thay đổi.

Do đó, một cách tiếp cận tốt hơn là lấy một bản sao của cơ sở dữ liệu người dùng (ví dụ: được trích xuất từ bản sao lưu cơ sở dữ liệu bằng quy trình ETL — xem "Kho dữ liệu" ở trang 91) và đặt nó vào cùng hệ thống tệp phân tán với nhật ký các sự kiện hoạt động của người dùng. Khi đó, bạn sẽ có cơ sở dữ liệu người dùng trong một tập tệp trên HDFS và các bản ghi hoạt động người dùng trong một tập tệp khác trên HDFS, và có thể dùng MapReduce để gom tất cả các bản ghi liên quan về cùng một chỗ rồi xử lý chúng một cách hiệu quả.

#### Phép nối sắp xếp-trộn (Sort-merge joins)

Hãy nhớ lại rằng mục đích của mapper là trích xuất một khóa và một giá trị từ mỗi bản ghi đầu vào. Trong trường hợp Hình 10-2, khóa này sẽ là ID người dùng: một tập các mapper sẽ duyệt qua các sự kiện hoạt động (trích xuất ID người dùng làm khóa và sự kiện hoạt động làm giá trị), trong khi một tập các mapper khác sẽ duyệt qua cơ sở dữ liệu người dùng (trích xuất ID người dùng làm khóa và ngày sinh của người dùng làm giá trị). Quá trình này được minh họa trong Hình 10-3.

![Hình 10-3](images/fig_10_3.png)

> **Hình 10-3.** Phép nối sắp xếp-trộn phía reduce (reduce-side sort-merge join) theo ID người dùng: các mapper hoạt động người dùng và cơ sở dữ liệu người dùng xuất ra các cặp khóa-giá trị có khóa là `user_id` (ví dụ `104 -> url: /x`, `104 -> url: /z`, `104 -> dob: 1989`), sau đó được phân vùng về các reducer (chẳng hạn phân vùng 1 cho ID chẵn, phân vùng 2 cho ID lẻ) và sắp xếp để tạo ra kết quả nối `{url: /x, dob: 1989}`, `{url: /z, dob: 1989}`.

Nếu các tập dữ liệu đầu vào được phân vùng thành nhiều tệp, mỗi tệp có thể được xử lý song song bởi nhiều mapper. Khi framework MapReduce phân vùng đầu ra của mapper theo khóa và sau đó sắp xếp các cặp khóa-giá trị, hiệu quả đạt được là tất cả các sự kiện hoạt động và bản ghi người dùng có cùng ID người dùng sẽ nằm liền kề nhau trong đầu vào của reducer. Tác vụ MapReduce thậm chí có thể sắp xếp các bản ghi sao cho reducer luôn nhìn thấy bản ghi từ cơ sở dữ liệu người dùng trước tiên, theo sau là các sự kiện hoạt động theo thứ tự dấu thời gian (timestamp) — kỹ thuật này được gọi là *sắp xếp thứ cấp (secondary sort)* [26].

Reducer sau đó có thể thực hiện logic nối thực tế một cách dễ dàng: hàm reducer được gọi một lần cho mỗi ID người dùng, và nhờ có sắp xếp thứ cấp, giá trị đầu tiên được kỳ vọng là bản ghi ngày sinh từ cơ sở dữ liệu người dùng. Reducer lưu ngày sinh đó vào một biến cục bộ rồi lặp qua các sự kiện hoạt động có cùng ID người dùng, xuất ra các cặp gồm `viewed-url` (URL đã xem) và `viewer-age-in-years` (tuổi người xem theo năm). Các tác vụ MapReduce tiếp theo sau đó có thể tính toán phân bố độ tuổi người xem cho từng URL, và gom cụm theo nhóm tuổi.

Vì reducer xử lý toàn bộ các bản ghi cho một ID người dùng cụ thể trong một lượt duy nhất, nó chỉ cần giữ một bản ghi người dùng trong bộ nhớ tại bất kỳ thời điểm nào, và không bao giờ cần thực hiện bất kỳ yêu cầu nào qua mạng. Thuật toán này được gọi là *phép nối sắp xếp-trộn (sort-merge join)*, vì đầu ra của mapper được sắp xếp theo khóa, và các reducer sau đó trộn các danh sách bản ghi đã sắp xếp từ cả hai phía của phép nối lại với nhau.

#### Đưa dữ liệu liên quan về cùng một chỗ

Trong phép nối sắp xếp-trộn, các mapper và quá trình sắp xếp đảm bảo rằng toàn bộ dữ liệu cần thiết để thực hiện thao tác nối cho một ID người dùng cụ thể được đưa về cùng một chỗ: một lần gọi duy nhất tới reducer. Sau khi đã xếp sẵn toàn bộ dữ liệu cần thiết từ trước, reducer có thể là một đoạn mã đơn luồng khá đơn giản, có khả năng nghiền ngẫm qua các bản ghi với thông lượng cao và chi phí bộ nhớ phụ trội thấp.

Một cách để nhìn nhận kiến trúc này là các mapper "gửi thông điệp" tới các reducer. Khi một mapper phát ra một cặp khóa-giá trị, khóa đóng vai trò như địa chỉ đích mà giá trị cần được giao tới. Mặc dù khóa chỉ là một chuỗi ký tự tùy ý (không phải một địa chỉ mạng thực sự như địa chỉ IP và số cổng), nó hành xử giống như một địa chỉ: mọi cặp khóa-giá trị có cùng khóa sẽ được giao đến cùng một đích (một lần gọi tới reducer).

Việc sử dụng mô hình lập trình MapReduce đã tách biệt khía cạnh giao tiếp mạng vật lý của phép tính (đưa dữ liệu đến đúng máy) khỏi logic ứng dụng (xử lý dữ liệu khi bạn đã có nó). Sự tách biệt này trái ngược với cách sử dụng cơ sở dữ liệu thông thường, nơi một yêu cầu lấy dữ liệu từ cơ sở dữ liệu thường nằm sâu bên trong một đoạn mã ứng dụng [36]. Vì MapReduce xử lý toàn bộ giao tiếp mạng, nó cũng che chắn cho mã ứng dụng khỏi việc phải lo lắng về các lỗi cục bộ (partial failures), chẳng hạn như sự cố sập của một nút mạng khác: MapReduce tự động thử lại các tác vụ bị lỗi một cách minh bạch mà không ảnh hưởng đến logic ứng dụng.

#### GROUP BY

Bên cạnh phép nối, một ứng dụng phổ biến khác của mẫu hình "đưa dữ liệu liên quan về cùng một chỗ" là gom nhóm các bản ghi theo một khóa nào đó (như mệnh đề `GROUP BY` trong SQL). Tất cả các bản ghi có cùng khóa tạo thành một nhóm, và bước tiếp theo thường là thực hiện một dạng tổng hợp nào đó trong mỗi nhóm — ví dụ:

- Đếm số lượng bản ghi trong mỗi nhóm (như trong ví dụ đếm lượt xem trang của chúng ta, vốn được biểu diễn bằng hàm tổng hợp `COUNT(*)` trong SQL)
- Cộng dồn các giá trị trong một trường cụ thể (`SUM(fieldname)` trong SQL)
- Chọn ra $k$ bản ghi đứng đầu theo một hàm xếp hạng nào đó

Cách đơn giản nhất để cài đặt một thao tác gom nhóm như vậy với MapReduce là thiết lập các mapper sao cho các cặp khóa-giá trị chúng tạo ra sử dụng khóa gom nhóm mong muốn. Quá trình phân vùng và sắp xếp sau đó sẽ đưa tất cả các bản ghi có cùng khóa về cùng một reducer. Như vậy, việc gom nhóm và phép nối trông khá giống nhau khi được cài đặt trên nền tảng MapReduce.

Một ứng dụng phổ biến khác của việc gom nhóm là đối chiếu tất cả các sự kiện hoạt động cho một phiên làm việc (session) cụ thể của người dùng, nhằm tìm ra chuỗi hành động mà người dùng đã thực hiện — một quy trình được gọi là *phiên hóa (sessionization)* [37]. Ví dụ, phân tích như vậy có thể được dùng để tìm hiểu xem những người dùng được hiển thị phiên bản mới của trang web có khả năng mua hàng cao hơn những người dùng được hiển thị phiên bản cũ hay không (kiểm thử A/B — A/B testing), hoặc để tính toán xem một hoạt động tiếp thị nào đó có đáng giá hay không.

Nếu bạn có nhiều máy chủ web xử lý yêu cầu của người dùng, các sự kiện hoạt động cho một người dùng cụ thể rất có thể bị phân tán trên các tệp nhật ký của nhiều máy chủ khác nhau. Bạn có thể cài đặt phiên hóa bằng cách sử dụng cookie phiên, ID người dùng hoặc một định danh tương tự làm khóa gom nhóm và đưa tất cả các sự kiện hoạt động của một người dùng cụ thể về cùng một chỗ, đồng thời phân phối sự kiện của các người dùng khác nhau qua các phân vùng khác nhau.

#### Xử lý độ lệch tải (Handling skew)

Mẫu hình "đưa tất cả các bản ghi có cùng khóa về cùng một chỗ" sẽ sụp đổ nếu có một lượng dữ liệu rất lớn liên quan đến một khóa duy nhất. Ví dụ, trong một mạng xã hội, hầu hết người dùng có thể kết nối với vài trăm người, nhưng một số ít người nổi tiếng có thể có hàng triệu người theo dõi. Những bản ghi cơ sở dữ liệu hoạt động tích cực một cách bất cân xứng như vậy được gọi là *đối tượng chốt (linchpin objects)* [38] hay *khóa nóng (hot keys)*. Việc thu thập toàn bộ hoạt động liên quan đến một người nổi tiếng (ví dụ: các phản hồi cho một bài đăng của họ) vào một reducer duy nhất có thể dẫn đến *độ lệch tải (skew)* nghiêm trọng (còn gọi là *điểm nóng — hot spots*) — tức là một reducer phải xử lý số lượng bản ghi nhiều hơn đáng kể so với các reducer khác (xem "Khối lượng công việc bị lệch và Giảm tải điểm nóng" ở trang 205).

Vì một tác vụ MapReduce chỉ hoàn tất khi tất cả các mapper và reducer của nó đã hoàn tất, mọi tác vụ tiếp theo phải chờ cho đến khi reducer chậm nhất hoàn thành trước khi chúng có thể bắt đầu.

Nếu đầu vào của phép nối có các khóa nóng, có một vài thuật toán bạn có thể dùng để bù đắp. Ví dụ, phương pháp *nối bị lệch (skewed join)* trong Pig trước tiên chạy một tác vụ lấy mẫu (sampling job) để xác định khóa nào là khóa nóng [39]. Khi thực hiện phép nối thực sự, các mapper gửi bất kỳ bản ghi nào liên quan đến khóa nóng tới một trong số nhiều reducer được chọn ngẫu nhiên (trái ngược với MapReduce thông thường, vốn chọn reducer một cách tất định dựa trên hàm băm của khóa). Đối với đầu vào còn lại của phép nối, các bản ghi liên quan đến khóa nóng cần được nhân bản tới tất cả các reducer đang xử lý khóa đó [40]. Kỹ thuật này dàn trải công việc xử lý khóa nóng qua nhiều reducer, cho phép song song hóa tốt hơn, với cái giá là phải nhân bản đầu vào nối còn lại tới nhiều reducer. Phương pháp *sharded join* trong Crunch cũng tương tự, nhưng đòi hỏi các khóa nóng phải được chỉ định tường minh thay vì dùng tác vụ lấy mẫu. Kỹ thuật này cũng rất giống với một kỹ thuật chúng ta đã thảo luận trong phần "Khối lượng công việc bị lệch và Giảm tải điểm nóng" ở trang 205, sử dụng sự ngẫu nhiên hóa để giảm bớt điểm nóng trong một cơ sở dữ liệu được phân vùng.

Tối ưu hóa skewed join của Hive đi theo một hướng khác. Nó đòi hỏi các khóa nóng phải được chỉ định tường minh trong siêu dữ liệu (metadata) của bảng, và lưu trữ các bản ghi liên quan đến các khóa đó trong các tệp riêng biệt tách khỏi phần còn lại. Khi thực hiện phép nối trên bảng đó, nó sử dụng một phép nối phía map (map-side join — xem phần tiếp theo) cho các khóa nóng.

Khi gom nhóm các bản ghi theo một khóa nóng và tổng hợp chúng, bạn có thể thực hiện việc gom nhóm theo hai giai đoạn. Giai đoạn MapReduce đầu tiên gửi các bản ghi tới một reducer ngẫu nhiên, sao cho mỗi reducer thực hiện việc gom nhóm trên một tập con các bản ghi cho khóa nóng đó và xuất ra một giá trị tổng hợp gọn nhẹ hơn cho mỗi khóa. Tác vụ MapReduce thứ hai sau đó kết hợp các giá trị từ tất cả các reducer của giai đoạn đầu thành một giá trị duy nhất cho mỗi khóa.

### Phép nối phía Map (Map-Side Joins)

Các thuật toán nối được mô tả trong phần trước thực hiện logic nối thực tế ở các reducer, và do đó được gọi là *phép nối phía reduce (reduce-side joins)*. Các mapper đảm nhận vai trò chuẩn bị dữ liệu đầu vào: trích xuất khóa và giá trị từ mỗi bản ghi đầu vào, gán các cặp khóa-giá trị vào một phân vùng reducer, và sắp xếp theo khóa.

Cách tiếp cận phía reduce có ưu điểm là bạn không cần đưa ra bất kỳ giả định nào về dữ liệu đầu vào: bất kể tính chất và cấu trúc của nó ra sao, các mapper đều có thể chuẩn bị dữ liệu sẵn sàng cho việc nối. Tuy nhiên, nhược điểm là tất cả việc sắp xếp, sao chép sang các reducer và trộn đầu vào của reducer đó có thể khá tốn kém. Tùy thuộc vào bộ đệm bộ nhớ khả dụng, dữ liệu có thể bị ghi ra đĩa nhiều lần khi đi qua các giai đoạn của MapReduce [37].

Mặt khác, nếu bạn có thể đưa ra một số giả định nhất định về dữ liệu đầu vào, bạn có thể làm cho các phép nối nhanh hơn bằng cách sử dụng cái gọi là *phép nối phía map (map-side join)*. Cách tiếp cận này sử dụng một tác vụ MapReduce rút gọn, trong đó không có reducer và không có sắp xếp. Thay vào đó, mỗi mapper đơn giản chỉ đọc một khối tệp đầu vào từ hệ thống tệp phân tán và ghi một tệp đầu ra vào hệ thống tệp — thế là xong.

#### Phép nối băm quảng bá (Broadcast hash joins)

Cách đơn giản nhất để thực hiện một phép nối phía map áp dụng cho trường hợp một tập dữ liệu lớn được nối với một tập dữ liệu nhỏ. Cụ thể, tập dữ liệu nhỏ cần phải đủ nhỏ để có thể tải toàn bộ vào bộ nhớ trong mỗi mapper.

Ví dụ, hãy tưởng tượng trong trường hợp Hình 10-2 rằng cơ sở dữ liệu người dùng đủ nhỏ để nằm vừa trong bộ nhớ. Trong trường hợp này, khi một mapper khởi động, trước tiên nó có thể đọc cơ sở dữ liệu người dùng từ hệ thống tệp phân tán vào một bảng băm trong bộ nhớ. Sau khi hoàn tất, mapper có thể quét qua các sự kiện hoạt động của người dùng và đơn giản tra cứu ID người dùng cho từng sự kiện trong bảng băm đó. [vi]

Vẫn có thể có nhiều tác vụ map: mỗi tác vụ cho một khối tệp của đầu vào lớn trong phép nối (trong ví dụ Hình 10-2, các sự kiện hoạt động là đầu vào lớn). Mỗi mapper này tải toàn bộ đầu vào nhỏ vào bộ nhớ.

Thuật toán đơn giản nhưng hiệu quả này được gọi là *phép nối băm quảng bá (broadcast hash join)*: từ *broadcast* (quảng bá) phản ánh thực tế rằng mỗi mapper cho một phân vùng của đầu vào lớn đều đọc toàn bộ đầu vào nhỏ (vì vậy đầu vào nhỏ thực chất được "quảng bá" tới tất cả các phân vùng của đầu vào lớn), và từ *hash* (băm) phản ánh việc nó sử dụng một bảng băm. Phương pháp nối này được hỗ trợ bởi Pig (dưới tên "replicated join"), Hive ("MapJoin"), Cascading và Crunch. Nó cũng được dùng trong các bộ máy truy vấn kho dữ liệu như Impala [41].

Thay vì tải đầu vào nối nhỏ vào một bảng băm trong bộ nhớ, một phương án thay thế là lưu trữ đầu vào nối nhỏ trong một chỉ mục chỉ đọc (read-only index) trên đĩa cục bộ [42]. Các phần thường xuyên sử dụng của chỉ mục này sẽ nằm lại trong bộ nhớ đệm trang (page cache) của hệ điều hành, do đó cách tiếp cận này có thể cung cấp các lượt tra cứu truy cập ngẫu nhiên gần như nhanh ngang bảng băm trong bộ nhớ, nhưng lại không thực sự đòi hỏi tập dữ liệu phải vừa vặn trong bộ nhớ.

---
> [vi] Ví dụ này giả định rằng có chính xác một mục cho mỗi khóa trong bảng băm, điều này có lẽ đúng với cơ sở dữ liệu người dùng (một ID người dùng định danh duy nhất một người dùng). Nói chung, bảng băm có thể cần chứa nhiều mục có cùng khóa, và toán tử nối sẽ xuất ra tất cả các cặp khớp nhau cho một khóa.

#### Phép nối băm phân vùng (Partitioned hash joins)

Nếu các đầu vào của phép nối phía map được phân vùng theo cùng một cách, thì cách tiếp cận phép nối băm có thể được áp dụng độc lập cho từng phân vùng. Trong trường hợp Hình 10-2, bạn có thể sắp xếp sao cho các sự kiện hoạt động và cơ sở dữ liệu người dùng mỗi bên đều được phân vùng dựa trên chữ số thập phân cuối cùng của ID người dùng (vậy có 10 phân vùng ở mỗi bên). Ví dụ, mapper 3 trước tiên tải tất cả người dùng có ID kết thúc bằng 3 vào một bảng băm, và sau đó quét qua tất cả các sự kiện hoạt động cho mỗi người dùng có ID kết thúc bằng 3.

Nếu việc phân vùng được thực hiện đúng, bạn có thể chắc chắn rằng tất cả các bản ghi bạn muốn nối đều nằm trong cùng một phân vùng có đánh số giống nhau, và do đó mỗi mapper chỉ cần đọc một phân vùng từ mỗi tập dữ liệu đầu vào là đủ. Điều này có lợi thế là mỗi mapper có thể tải một lượng dữ liệu nhỏ hơn vào bảng băm của nó.

Cách tiếp cận này chỉ hoạt động nếu cả hai đầu vào của phép nối có cùng số lượng phân vùng, với các bản ghi được gán vào các phân vùng dựa trên cùng một khóa và cùng một hàm băm. Nếu các đầu vào được tạo ra bởi các tác vụ MapReduce trước đó vốn đã thực hiện việc gom nhóm này, thì đây có thể là một giả định hợp lý. Phép nối băm phân vùng được gọi là *bucketed map joins* trong Hive [37].

#### Phép nối trộn phía map (Map-side merge joins)

Một biến thể khác của phép nối phía map áp dụng nếu các tập dữ liệu đầu vào không chỉ được phân vùng theo cùng một cách, mà còn được *sắp xếp* dựa trên cùng một khóa. Trong trường hợp này, không quan trọng liệu các đầu vào có đủ nhỏ để vừa trong bộ nhớ hay không, bởi vì một mapper có thể thực hiện chính thao tác trộn mà bình thường vẫn do reducer làm: đọc tăng tiến cả hai tệp đầu vào, theo thứ tự khóa tăng dần, và khớp các bản ghi có cùng khóa.

Nếu một phép nối trộn phía map là khả thi, điều đó có lẽ có nghĩa là các tác vụ MapReduce trước đó đã đưa các tập dữ liệu đầu vào về dạng đã phân vùng và đã sắp xếp này ngay từ đầu. Về nguyên tắc, phép nối này lẽ ra đã có thể được thực hiện trong giai đoạn reduce của tác vụ trước đó. Tuy nhiên, vẫn có thể thích hợp để thực hiện phép nối trộn trong một tác vụ chỉ có map (map-only job) riêng biệt, chẳng hạn nếu các tập dữ liệu đã phân vùng và đã sắp xếp đó cũng cần thiết cho các mục đích khác ngoài phép nối cụ thể này.

#### Luồng công việc MapReduce với các phép nối phía map

Khi đầu ra của một phép nối MapReduce được tiêu thụ bởi các tác vụ hạ nguồn (downstream jobs), việc lựa chọn phép nối phía map hay phía reduce ảnh hưởng đến cấu trúc của đầu ra. Đầu ra của một phép nối phía reduce được phân vùng và sắp xếp theo khóa nối, trong khi đầu ra của một phép nối phía map được phân vùng và sắp xếp theo cùng cách với đầu vào lớn (vì một tác vụ map được khởi chạy cho mỗi khối tệp của đầu vào lớn của phép nối, bất kể phép nối phân vùng hay quảng bá được sử dụng).

Như đã thảo luận, các phép nối phía map cũng đặt ra nhiều giả định hơn về kích thước, thứ tự sắp xếp và sự phân vùng của các tập dữ liệu đầu vào. Việc biết về bố cục vật lý của các tập dữ liệu trong hệ thống tệp phân tán trở nên quan trọng khi tối ưu hóa các chiến lược nối: chỉ biết định dạng mã hóa và tên thư mục nơi dữ liệu được lưu là chưa đủ; bạn còn phải biết số lượng phân vùng và các khóa mà dữ liệu được phân vùng và sắp xếp theo đó. Trong hệ sinh thái Hadoop, loại siêu dữ liệu về phân vùng của các tập dữ liệu này thường được duy trì trong HCatalog và Hive metastore [37].

### Đầu ra của các luồng công việc theo lô

Chúng ta đã nói rất nhiều về các thuật toán khác nhau để triển khai các luồng công việc gồm các tác vụ MapReduce, nhưng chúng ta đã bỏ qua một câu hỏi quan trọng: kết quả của tất cả quá trình xử lý đó là gì, một khi nó đã hoàn thành? Tại sao ngay từ đầu chúng ta lại chạy tất cả các tác vụ này?

Trong trường hợp các truy vấn cơ sở dữ liệu, chúng ta đã phân biệt mục đích xử lý giao dịch (OLTP) với mục đích phân tích (xem "Xử lý giao dịch hay Phân tích?" ở trang 90). Chúng ta thấy rằng các truy vấn OLTP thường tra cứu một số lượng nhỏ bản ghi theo khóa, sử dụng chỉ mục, nhằm trình bày chúng cho người dùng (ví dụ: trên một trang web). Mặt khác, các truy vấn phân tích thường quét qua một số lượng lớn bản ghi, thực hiện gom nhóm và tổng hợp, và đầu ra thường có dạng một báo cáo: một biểu đồ cho thấy sự thay đổi của một chỉ số theo thời gian, hoặc top 10 mục theo một thứ hạng nào đó, hoặc sự phân rã một đại lượng thành các danh mục con. Người tiêu thụ báo cáo như vậy thường là một nhà phân tích hoặc một nhà quản lý cần đưa ra các quyết định kinh doanh.

Vậy xử lý theo lô nằm ở đâu? Nó không phải xử lý giao dịch, cũng không hẳn là phân tích. Nó gần với phân tích hơn, ở chỗ một tiến trình theo lô thường quét qua các phần lớn của một tập dữ liệu đầu vào. Tuy nhiên, một luồng công việc gồm các tác vụ MapReduce không giống với một truy vấn SQL dùng cho mục đích phân tích (xem "So sánh Hadoop với Cơ sở dữ liệu phân tán" ở trang 414). Đầu ra của một tiến trình theo lô thường không phải là một báo cáo, mà là một dạng cấu trúc khác.

#### Xây dựng chỉ mục tìm kiếm

Ứng dụng MapReduce nguyên thủy của Google là để xây dựng chỉ mục cho công cụ tìm kiếm của mình, vốn được triển khai như một luồng công việc gồm 5 đến 10 tác vụ MapReduce [1]. Mặc dù sau này Google đã chuyển khỏi việc sử dụng MapReduce cho mục đích này [43], việc nhìn MapReduce qua lăng kính xây dựng chỉ mục tìm kiếm vẫn giúp ta hiểu rõ hơn về nó. (Ngay cả ngày nay, Hadoop MapReduce vẫn là một cách tốt để xây dựng chỉ mục cho Lucene/Solr [44].)

Chúng ta đã thấy sơ qua trong phần "Tìm kiếm toàn văn và chỉ mục mờ" ở trang 88 cách hoạt động của một chỉ mục tìm kiếm toàn văn (full-text search index) như Lucene: nó là một tệp (*từ điển thuật ngữ — term dictionary*) trong đó bạn có thể tra cứu hiệu quả một từ khóa cụ thể và tìm thấy danh sách tất cả các ID tài liệu chứa từ khóa đó (*danh sách đăng tải — postings list*). Đây là một góc nhìn rất đơn giản hóa về chỉ mục tìm kiếm — trên thực tế nó đòi hỏi nhiều dữ liệu bổ sung khác nhau, nhằm xếp hạng kết quả tìm kiếm theo mức độ liên quan, sửa lỗi chính tả, giải quyết từ đồng nghĩa, v.v. — nhưng nguyên lý cơ bản vẫn giữ nguyên.

Nếu bạn cần thực hiện tìm kiếm toàn văn trên một tập tài liệu cố định, thì một tiến trình theo lô là một cách rất hiệu quả để xây dựng các chỉ mục: các mapper phân vùng tập tài liệu khi cần, mỗi reducer xây dựng chỉ mục cho phân vùng của nó, và các tệp chỉ mục được ghi ra hệ thống tệp phân tán. Việc xây dựng các *chỉ mục phân vùng theo tài liệu (document-partitioned indexes)* như vậy (xem "Phân vùng và Chỉ mục thứ cấp" ở trang 206) song song hóa rất tốt.

Vì việc truy vấn một chỉ mục tìm kiếm theo từ khóa là một thao tác chỉ đọc, các tệp chỉ mục này là bất biến một khi chúng đã được tạo ra. Nếu tập tài liệu được lập chỉ mục thay đổi, một lựa chọn là định kỳ chạy lại toàn bộ luồng công việc lập chỉ mục cho toàn bộ tập tài liệu, và thay thế toàn bộ các tệp chỉ mục trước đó bằng các tệp chỉ mục mới khi nó hoàn tất. Cách tiếp cận này có thể tốn kém về mặt tính toán nếu chỉ có một số lượng nhỏ tài liệu thay đổi, nhưng nó có ưu điểm là quy trình lập chỉ mục rất dễ suy luận: tài liệu đi vào, chỉ mục đi ra.

Ngoài ra, có thể xây dựng chỉ mục theo cách tăng tiến (incrementally). Như đã thảo luận ở Chương 3, nếu bạn muốn thêm, xóa hoặc cập nhật tài liệu trong một chỉ mục, Lucene ghi ra các tệp phân đoạn mới và thực hiện trộn, nén (compact) các tệp phân đoạn một cách bất đồng bộ ở chế độ nền. Chúng ta sẽ xem xét thêm về xử lý tăng tiến như vậy ở Chương 11.

#### Kho khóa-giá trị làm đầu ra của tiến trình theo lô

Chỉ mục tìm kiếm chỉ là một ví dụ về các đầu ra khả dĩ của một luồng công việc xử lý theo lô. Một ứng dụng phổ biến khác cho xử lý theo lô là xây dựng các hệ thống học máy (machine learning) như bộ phân loại (ví dụ: bộ lọc thư rác, phát hiện bất thường, nhận dạng hình ảnh) và hệ thống gợi ý (ví dụ: những người bạn có thể biết, sản phẩm bạn có thể quan tâm, hoặc tìm kiếm liên quan [29]).

Đầu ra của các tác vụ theo lô đó thường là một dạng cơ sở dữ liệu nào đó: ví dụ, một cơ sở dữ liệu có thể được truy vấn theo ID người dùng để lấy danh sách bạn bè gợi ý cho người dùng đó, hoặc một cơ sở dữ liệu có thể được truy vấn theo ID sản phẩm để lấy danh sách các sản phẩm liên quan [45]. Các cơ sở dữ liệu này cần được truy vấn từ ứng dụng web xử lý yêu cầu người dùng, vốn thường tách biệt với hạ tầng Hadoop. Vậy làm thế nào để đầu ra từ tiến trình theo lô quay trở lại một cơ sở dữ liệu nơi ứng dụng web có thể truy vấn nó?

Lựa chọn hiển nhiên nhất có lẽ là sử dụng thư viện máy khách (client library) cho cơ sở dữ liệu yêu thích của bạn trực tiếp bên trong một mapper hoặc reducer, và ghi từ tác vụ theo lô trực tiếp tới máy chủ cơ sở dữ liệu, từng bản ghi một. Cách này sẽ hoạt động (giả sử quy tắc tường lửa — firewall — của bạn cho phép truy cập trực tiếp từ môi trường Hadoop tới các cơ sở dữ liệu sản xuất), nhưng đó là một ý tưởng tồi vì nhiều lý do:

- Như đã thảo luận trước đó trong ngữ cảnh phép nối, việc thực hiện một yêu cầu mạng cho từng bản ghi đơn lẻ chậm hơn hàng bậc độ lớn so với thông lượng bình thường của một tác vụ theo lô. Ngay cả khi thư viện máy khách hỗ trợ ghi theo lô (batching), hiệu năng nhiều khả năng vẫn kém.
- Các tác vụ MapReduce thường chạy nhiều tác vụ con song song. Nếu tất cả các mapper hoặc reducer đồng thời ghi vào cùng một cơ sở dữ liệu đầu ra, với tốc độ kỳ vọng của một tiến trình theo lô, cơ sở dữ liệu đó có thể dễ dàng bị quá tải, và hiệu năng của nó đối với các truy vấn khác có khả năng bị ảnh hưởng nặng nề. Điều này đến lượt nó có thể gây ra các sự cố vận hành ở những phần khác của hệ thống [35].
- Thông thường, MapReduce cung cấp một đảm bảo "tất cả hoặc không có gì" (all-or-nothing) sạch sẽ cho đầu ra của tác vụ: nếu một tác vụ thành công, kết quả là đầu ra của việc chạy mọi tác vụ con chính xác một lần, ngay cả khi một số tác vụ con gặp lỗi và phải thử lại dọc đường; nếu toàn bộ tác vụ thất bại, không có đầu ra nào được tạo ra. Tuy nhiên, việc ghi vào một hệ thống bên ngoài từ bên trong một tác vụ lại tạo ra các tác dụng phụ có thể nhìn thấy từ bên ngoài mà không thể che giấu theo cách này. Do đó, bạn phải lo lắng về việc kết quả từ các tác vụ mới hoàn thành một phần bị lộ ra cho các hệ thống khác, cùng với sự phức tạp của các lần thử lại tác vụ (task attempts) và thực thi suy đoán (speculative execution) trong Hadoop.

Một giải pháp tốt hơn nhiều là xây dựng một cơ sở dữ liệu hoàn toàn mới bên trong tác vụ theo lô và ghi nó thành các tệp vào thư mục đầu ra của tác vụ trong hệ thống tệp phân tán, giống như các chỉ mục tìm kiếm ở phần trước. Các tệp dữ liệu đó sau đó là bất biến một khi đã được ghi, và có thể được nạp hàng loạt (bulk load) vào các máy chủ chuyên xử lý truy vấn chỉ đọc. Nhiều kho khóa-giá trị hỗ trợ việc xây dựng tệp cơ sở dữ liệu trong các tác vụ MapReduce, bao gồm Voldemort [46], Terrapin [47], ElephantDB [48] và nạp hàng loạt HBase (HBase bulk loading) [49].

Việc xây dựng các tệp cơ sở dữ liệu này là một ứng dụng rất hợp với MapReduce: dùng mapper để trích xuất khóa rồi sắp xếp theo khóa đó đã hoàn thành phần lớn công việc cần thiết để xây dựng một chỉ mục. Vì hầu hết các kho khóa-giá trị này là chỉ đọc (các tệp chỉ có thể được ghi một lần bởi tác vụ theo lô và sau đó là bất biến), cấu trúc dữ liệu của chúng khá đơn giản. Ví dụ, chúng không cần đến WAL (nhật ký ghi trước — xem "Làm cho B-trees đáng tin cậy" ở trang 82).

Khi nạp dữ liệu vào Voldemort, máy chủ vẫn tiếp tục phục vụ các yêu cầu tới các tệp dữ liệu cũ trong khi các tệp dữ liệu mới được sao chép từ hệ thống tệp phân tán về đĩa cục bộ của máy chủ. Một khi việc sao chép hoàn tất, máy chủ chuyển đổi một cách nguyên tử (atomically) sang truy vấn các tệp mới. Nếu có bất kỳ sự cố nào xảy ra trong quá trình này, nó có thể dễ dàng chuyển ngược lại các tệp cũ, vì chúng vẫn còn ở đó và bất biến [46].

#### Triết lý về đầu ra của tiến trình theo lô

Triết lý Unix mà chúng ta đã thảo luận ở đầu chương này ("Triết lý Unix" ở trang 394) khuyến khích việc thử nghiệm bằng cách làm cho luồng dữ liệu trở nên rất tường minh: một chương trình đọc đầu vào và ghi đầu ra. Trong quá trình đó, đầu vào được giữ nguyên không đổi, bất kỳ đầu ra trước đó nào đều được thay thế hoàn toàn bằng đầu ra mới, và không có tác dụng phụ nào khác. Điều này có nghĩa là bạn có thể chạy lại một lệnh bao nhiêu lần tùy thích, tinh chỉnh hoặc gỡ lỗi nó mà không làm rối tung trạng thái của hệ thống.

Việc xử lý đầu ra từ các tác vụ MapReduce cũng tuân theo triết lý tương tự. Bằng cách coi đầu vào là bất biến và tránh các tác dụng phụ (như ghi vào cơ sở dữ liệu bên ngoài), các tác vụ theo lô không chỉ đạt được hiệu năng tốt mà còn trở nên dễ bảo trì hơn nhiều:

- Nếu bạn đưa một lỗi (bug) vào trong mã và đầu ra bị sai hoặc hỏng, bạn chỉ cần quay lui (roll back) về phiên bản mã trước đó và chạy lại tác vụ, đầu ra sẽ đúng trở lại. Hoặc thậm chí đơn giản hơn, bạn có thể giữ đầu ra cũ trong một thư mục khác và chỉ cần trỏ ngược lại nó. Các cơ sở dữ liệu có giao dịch đọc-ghi không có đặc tính này: nếu bạn triển khai mã bị lỗi ghi dữ liệu xấu vào cơ sở dữ liệu, thì việc quay lui mã sẽ không làm được gì để sửa dữ liệu đã hỏng trong cơ sở dữ liệu. (Ý tưởng về khả năng phục hồi sau mã bị lỗi được gọi là *khả năng chịu lỗi con người — human fault tolerance* [50].)
- Hệ quả của việc dễ dàng quay lui này là quá trình phát triển tính năng có thể tiến triển nhanh hơn so với trong một môi trường nơi sai lầm có thể đồng nghĩa với thiệt hại không thể đảo ngược. Nguyên lý giảm thiểu tính không thể đảo ngược này rất có lợi cho phát triển phần mềm Agile [51].
- Nếu một tác vụ map hoặc reduce thất bại, framework MapReduce tự động lên lịch lại và chạy lại nó trên cùng đầu vào đó. Nếu lỗi là do một bug trong mã, nó sẽ tiếp tục sập và cuối cùng làm tác vụ thất bại sau vài lần thử; nhưng nếu lỗi là do một sự cố nhất thời, lỗi đó sẽ được dung thứ. Việc tự động thử lại này chỉ an toàn vì các đầu vào là bất biến và đầu ra từ các tác vụ con thất bại bị framework MapReduce loại bỏ.
- Cùng một tập tệp có thể được dùng làm đầu vào cho nhiều tác vụ khác nhau, bao gồm các tác vụ giám sát tính toán các chỉ số và đánh giá xem đầu ra của một tác vụ có các đặc tính như kỳ vọng hay không (ví dụ: bằng cách so sánh nó với đầu ra từ lần chạy trước và đo lường sự sai lệch).
- Giống như công cụ Unix, các tác vụ MapReduce tách biệt logic khỏi phần đấu nối (cấu hình thư mục đầu vào và đầu ra), mang lại sự tách biệt mối quan tâm (separation of concerns) và cho phép tái sử dụng mã tiềm năng: một nhóm có thể tập trung cài đặt một tác vụ làm tốt một việc duy nhất, trong khi các nhóm khác có thể quyết định chạy tác vụ đó ở đâu và khi nào.

Ở những khía cạnh này, các nguyên lý thiết kế từng hoạt động tốt cho Unix dường như cũng đang hoạt động tốt cho Hadoop — nhưng Unix và Hadoop cũng khác nhau ở một số điểm. Ví dụ, vì hầu hết các công cụ Unix giả định tệp văn bản không định kiểu (untyped text files), chúng phải thực hiện rất nhiều việc phân tích cú pháp đầu vào (ví dụ phân tích nhật ký ở đầu chương đã phải dùng `{print $7}` để trích xuất URL). Trên Hadoop, một số phép chuyển đổi cú pháp ít giá trị đó được loại bỏ bằng cách sử dụng các định dạng tệp có cấu trúc hơn: Avro (xem "Avro" ở trang 122) và Parquet (xem "Lưu trữ hướng cột" ở trang 95) thường được sử dụng, vì chúng cung cấp khả năng mã hóa dựa trên lược đồ (schema-based encoding) hiệu quả và cho phép tiến hóa lược đồ theo thời gian (xem Chương 4).

### So sánh Hadoop với Cơ sở dữ liệu phân tán

Như chúng ta đã thấy, Hadoop phần nào giống một phiên bản phân tán của Unix, trong đó HDFS là hệ thống tệp và MapReduce là một bản cài đặt khá kỳ quặc của một tiến trình Unix (vốn luôn chạy tiện ích `sort` giữa pha map và pha reduce). Chúng ta đã thấy cách bạn có thể cài đặt các thao tác nối và gom nhóm khác nhau trên nền tảng các nguyên thủy (primitives) này.

Khi bài báo MapReduce [1] được công bố, nó — ở một khía cạnh nào đó — chẳng có gì mới cả. Tất cả các thuật toán xử lý và phép nối song song mà chúng ta đã thảo luận trong vài phần vừa qua đều đã được cài đặt trong các hệ thống gọi là *cơ sở dữ liệu xử lý song song ồ ạt (massively parallel processing — MPP)* từ hơn một thập kỷ trước đó [3, 40]. Ví dụ, máy cơ sở dữ liệu Gamma, Teradata và Tandem NonStop SQL là những người tiên phong trong lĩnh vực này [52]. Điểm khác biệt lớn nhất là các cơ sở dữ liệu MPP tập trung vào việc thực thi song song các truy vấn SQL phân tích trên một cụm máy, trong khi sự kết hợp giữa MapReduce và hệ thống tệp phân tán [19] cung cấp một thứ giống với một hệ điều hành đa dụng có thể chạy các chương trình tùy ý hơn nhiều.

#### Sự đa dạng về lưu trữ

Cơ sở dữ liệu yêu cầu bạn phải cấu trúc dữ liệu theo một mô hình cụ thể (ví dụ: quan hệ hoặc tài liệu), trong khi các tệp trong một hệ thống tệp phân tán chỉ là các chuỗi byte, có thể được ghi bằng bất kỳ mô hình dữ liệu và cách mã hóa nào. Chúng có thể là tập hợp các bản ghi cơ sở dữ liệu, nhưng cũng hoàn toàn có thể là văn bản, hình ảnh, video, số đo cảm biến, ma trận thưa (sparse matrices), vectơ đặc trưng (feature vectors), trình tự bộ gen, hoặc bất kỳ loại dữ liệu nào khác.

Nói một cách thẳng thắn, Hadoop đã mở ra khả năng *đổ dữ liệu bừa bãi (indiscriminately dumping data)* vào HDFS, và chỉ sau đó mới tính đến chuyện xử lý nó tiếp ra sao [53]. Ngược lại, các cơ sở dữ liệu MPP thường đòi hỏi việc mô hình hóa cẩn thận dữ liệu và các mẫu truy vấn ngay từ đầu trước khi nhập dữ liệu vào định dạng lưu trữ độc quyền của cơ sở dữ liệu.

Từ góc nhìn của người theo chủ nghĩa thuần túy, việc mô hình hóa và nhập dữ liệu cẩn thận này có vẻ đáng mong muốn, vì nó đồng nghĩa với việc người dùng cơ sở dữ liệu có dữ liệu chất lượng tốt hơn để làm việc. Tuy nhiên, trên thực tế, có vẻ như việc đơn giản là giúp dữ liệu sẵn sàng một cách nhanh chóng — ngay cả khi nó ở một định dạng thô, kỳ quặc, khó dùng — thường có giá trị hơn so với việc cố gắng chốt một mô hình dữ liệu lý tưởng ngay từ đầu [54].

Ý tưởng này tương tự như một kho dữ liệu (xem "Kho dữ liệu" ở trang 91): chỉ riêng việc gom dữ liệu từ các bộ phận khác nhau của một tổ chức lớn về cùng một chỗ đã rất có giá trị, vì nó cho phép thực hiện các phép nối xuyên suốt các tập dữ liệu vốn trước đây rời rạc. Việc thiết kế lược đồ cẩn thận mà một cơ sở dữ liệu MPP đòi hỏi sẽ làm chậm quá trình thu thập dữ liệu tập trung đó; việc thu thập dữ liệu ở dạng thô và lo chuyện thiết kế lược đồ sau cho phép đẩy nhanh tốc độ thu thập dữ liệu (một khái niệm đôi khi được gọi là *"hồ dữ liệu" (data lake)* hoặc *"trung tâm dữ liệu doanh nghiệp" (enterprise data hub)* [55]).

Việc đổ dữ liệu không phân biệt kiểu này chuyển gánh nặng diễn giải dữ liệu sang phía khác: thay vì ép buộc bên sản xuất tập dữ liệu phải đưa nó vào một định dạng chuẩn hóa, việc diễn giải dữ liệu trở thành vấn đề của bên tiêu thụ (cách tiếp cận *lược đồ khi đọc — schema-on-read* [56]; xem "Tính linh hoạt lược đồ trong mô hình tài liệu" ở trang 39). Đây có thể là một lợi thế nếu bên sản xuất và các bên tiêu thụ là những nhóm khác nhau với những ưu tiên khác nhau. Thậm chí có thể không tồn tại một mô hình dữ liệu lý tưởng duy nhất, mà đúng hơn là những góc nhìn khác nhau lên dữ liệu phù hợp cho các mục đích khác nhau. Việc đơn giản đổ dữ liệu ở dạng thô cho phép thực hiện nhiều phép biến đổi như vậy. Cách tiếp cận này được đặt biệt danh là *nguyên lý sushi*: "dữ liệu sống/thô thì ngon hơn" [57].

Do đó, Hadoop thường được dùng để triển khai các quy trình ETL (xem "Kho dữ liệu" ở trang 91): dữ liệu từ các hệ thống xử lý giao dịch được đổ vào hệ thống tệp phân tán ở một dạng thô nào đó, và sau đó các tác vụ MapReduce được viết để làm sạch dữ liệu đó, biến đổi nó sang dạng quan hệ, và nhập nó vào một kho dữ liệu MPP cho mục đích phân tích. Việc mô hình hóa dữ liệu vẫn diễn ra, nhưng nó nằm ở một bước riêng biệt, được tách rời khỏi việc thu thập dữ liệu. Sự tách rời này khả thi là nhờ một hệ thống tệp phân tán hỗ trợ dữ liệu được mã hóa ở bất kỳ định dạng nào.

#### Sự đa dạng về mô hình xử lý

Các cơ sở dữ liệu MPP là những phần mềm nguyên khối (monolithic), tích hợp chặt chẽ, tự đảm nhiệm từ bố cục lưu trữ trên đĩa, lập kế hoạch truy vấn, lập lịch, cho đến thực thi. Vì các thành phần này đều có thể được tinh chỉnh và tối ưu hóa cho nhu cầu cụ thể của cơ sở dữ liệu, hệ thống nhìn chung có thể đạt hiệu năng rất tốt trên các loại truy vấn mà nó được thiết kế để phục vụ. Hơn nữa, ngôn ngữ truy vấn SQL cho phép viết các truy vấn giàu tính biểu đạt và ngữ nghĩa thanh lịch mà không cần phải viết mã, giúp các công cụ đồ họa được các nhà phân tích kinh doanh sử dụng (như Tableau) dễ dàng tiếp cận.

Mặt khác, không phải mọi loại xử lý đều có thể biểu diễn một cách hợp lý dưới dạng truy vấn SQL. Ví dụ, nếu bạn đang xây dựng các hệ thống học máy và hệ thống gợi ý, hoặc chỉ mục tìm kiếm toàn văn với các mô hình xếp hạng mức độ liên quan, hoặc đang thực hiện phân tích hình ảnh, rất có thể bạn cần một mô hình xử lý dữ liệu tổng quát hơn. Những loại xử lý này thường rất đặc thù cho từng ứng dụng cụ thể (ví dụ: kỹ thuật tạo đặc trưng — feature engineering — cho học máy, mô hình ngôn ngữ tự nhiên cho dịch máy, hàm ước lượng rủi ro để dự đoán gian lận), vì vậy chúng tất yếu đòi hỏi phải viết mã, chứ không chỉ viết truy vấn.

MapReduce đã trao cho các kỹ sư khả năng dễ dàng chạy mã của riêng họ trên các tập dữ liệu lớn. Nếu bạn có HDFS và MapReduce, bạn có thể xây dựng một bộ máy thực thi truy vấn SQL lên trên nó, và thực tế đó chính là những gì dự án Hive đã làm [31]. Tuy nhiên, bạn cũng có thể viết nhiều dạng tiến trình theo lô khác vốn không dễ biểu diễn thành truy vấn SQL.

Sau đó, người ta nhận thấy MapReduce quá gò bó và đạt hiệu năng quá kém đối với một số loại xử lý, nên nhiều mô hình xử lý khác đã được phát triển trên nền tảng Hadoop (chúng ta sẽ thấy một số trong số chúng ở phần "Vượt ra ngoài MapReduce" ở trang 419). Chỉ có hai mô hình xử lý là SQL và MapReduce là chưa đủ: cần phải có nhiều mô hình khác nhau hơn nữa! Và nhờ tính mở của nền tảng Hadoop, việc triển khai cả một loạt các cách tiếp cận trở nên khả thi, điều mà lẽ ra không thể thực hiện được trong khuôn khổ chật hẹp của một cơ sở dữ liệu MPP nguyên khối [58].

Điều cốt yếu là các mô hình xử lý đa dạng đó đều có thể chạy trên một cụm máy dùng chung duy nhất, cùng truy cập vào các tệp giống nhau trên hệ thống tệp phân tán. Trong cách tiếp cận của Hadoop, không cần phải nhập dữ liệu vào nhiều hệ thống chuyên biệt khác nhau cho các loại xử lý khác nhau: hệ thống đủ linh hoạt để hỗ trợ một tập hợp khối lượng công việc đa dạng ngay trong cùng một cụm. Việc không phải di chuyển dữ liệu lòng vòng giúp việc khai thác giá trị từ dữ liệu dễ dàng hơn rất nhiều, và việc thử nghiệm các mô hình xử lý mới cũng dễ dàng hơn nhiều. Hệ sinh thái Hadoop bao gồm cả các cơ sở dữ liệu OLTP truy cập ngẫu nhiên như HBase (xem "SSTables và LSM-Trees" ở trang 76) lẫn các cơ sở dữ liệu phân tích kiểu MPP như Impala [41]. Cả HBase và Impala đều không dùng MapReduce, nhưng cả hai đều dùng HDFS để lưu trữ. Chúng là những cách tiếp cận rất khác nhau để truy cập và xử lý dữ liệu, nhưng vẫn có thể cùng tồn tại và được tích hợp trong cùng một hệ thống.

#### Thiết kế cho các sự cố thường xuyên

Khi so sánh MapReduce với các cơ sở dữ liệu MPP, nổi bật lên hai điểm khác biệt nữa trong cách tiếp cận thiết kế: cách xử lý lỗi (faults) và việc sử dụng bộ nhớ cùng đĩa cứng. Các tiến trình theo lô ít nhạy cảm với lỗi hơn so với hệ thống trực tuyến, vì chúng không ảnh hưởng ngay lập tức đến người dùng nếu gặp sự cố và luôn có thể được chạy lại.

Nếu một nút mạng bị sập trong khi một truy vấn đang thực thi, hầu hết các cơ sở dữ liệu MPP sẽ hủy toàn bộ truy vấn, và hoặc để người dùng gửi lại truy vấn hoặc tự động chạy lại nó [3]. Vì các truy vấn thông thường chỉ chạy trong vài giây hoặc tối đa vài phút, cách xử lý lỗi này là chấp nhận được, do chi phí thử lại không quá lớn. Các cơ sở dữ liệu MPP cũng thích giữ càng nhiều dữ liệu trong bộ nhớ càng tốt (ví dụ: dùng hash joins) để tránh chi phí đọc từ đĩa.

Mặt khác, MapReduce có thể chịu được lỗi của một tác vụ map hoặc reduce mà không làm ảnh hưởng đến toàn bộ tác vụ lớn bằng cách thử lại công việc ở mức độ chi tiết của từng tác vụ con đơn lẻ. Nó cũng rất sốt sắng ghi dữ liệu ra đĩa, một phần để tăng khả năng chịu lỗi (fault tolerance), và một phần dựa trên giả định rằng tập dữ liệu đằng nào cũng sẽ quá lớn để nằm vừa trong bộ nhớ.

Cách tiếp cận của MapReduce phù hợp hơn cho các tác vụ lớn hơn: những tác vụ xử lý lượng dữ liệu nhiều đến mức và chạy lâu đến mức chúng có khả năng gặp ít nhất một lỗi tác vụ con dọc đường. Trong trường hợp đó, việc chạy lại toàn bộ tác vụ lớn chỉ vì một tác vụ con bị lỗi sẽ rất lãng phí. Ngay cả khi việc khôi phục ở mức độ chi tiết của từng tác vụ con làm phát sinh chi phí phụ trội khiến quá trình xử lý khi không có lỗi bị chậm đi, nó vẫn có thể là một sự đánh đổi hợp lý nếu tỷ lệ lỗi tác vụ con đủ cao.

Nhưng những giả định này thực tế đến đâu? Trong hầu hết các cụm máy, sự cố phần cứng máy móc có xảy ra, nhưng không quá thường xuyên — có lẽ đủ hiếm để hầu hết các tác vụ sẽ không gặp phải sự cố máy móc nào. Liệu có thực sự đáng để gánh chịu các chi phí phụ trội đáng kể chỉ vì mục đích chịu lỗi hay không?

Để hiểu lý do đằng sau việc MapReduce sử dụng tiết kiệm bộ nhớ và khôi phục ở cấp độ tác vụ con, sẽ rất hữu ích khi nhìn vào môi trường mà MapReduce ban đầu được thiết kế cho. Google có các trung tâm dữ liệu đa dụng, trong đó các dịch vụ sản xuất trực tuyến (online production services) và các tác vụ theo lô ngoại tuyến (offline batch jobs) chạy trên cùng một dàn máy. Mỗi tác vụ con có một mức phân bổ tài nguyên (số lõi CPU, RAM, dung lượng đĩa, v.v.) được thực thi bằng container. Mỗi tác vụ con cũng có một mức độ ưu tiên (priority), và nếu một tác vụ có độ ưu tiên cao hơn cần thêm tài nguyên, các tác vụ có độ ưu tiên thấp hơn trên cùng máy có thể bị chấm dứt cưỡng bức (*preempted*) để giải phóng tài nguyên. Độ ưu tiên cũng quyết định giá cả của tài nguyên tính toán: các nhóm phải trả tiền cho tài nguyên họ sử dụng, và các tiến trình ưu tiên cao hơn thì tốn kém hơn [59].

Kiến trúc này cho phép các tài nguyên tính toán phi sản xuất (độ ưu tiên thấp) được *cam kết vượt mức (overcommitted)*, bởi vì hệ thống biết rằng nó có thể thu hồi tài nguyên nếu cần thiết. Việc cam kết vượt mức tài nguyên đến lượt nó cho phép tận dụng máy móc tốt hơn và đạt hiệu suất cao hơn so với các hệ thống tách biệt tác vụ sản xuất và phi sản xuất.

Tuy nhiên, vì các tác vụ MapReduce chạy ở độ ưu tiên thấp, chúng có nguy cơ bị thu hồi tài nguyên (preempted) bất cứ lúc nào do một tiến trình ưu tiên cao hơn cần tài nguyên của chúng. Các tác vụ theo lô thực chất "nhặt những mẩu thừa dưới gầm bàn", sử dụng bất kỳ tài nguyên tính toán nào còn sót lại sau khi các tiến trình ưu tiên cao đã lấy phần chúng cần. Tại Google, một tác vụ con MapReduce chạy trong một giờ có khoảng 5% nguy cơ bị chấm dứt để nhường chỗ cho một tiến trình ưu tiên cao hơn. Tỷ lệ này cao hơn hơn một bậc độ lớn so với tỷ lệ lỗi do sự cố phần cứng, khởi động lại máy hoặc các lý do khác [59]. Với tỷ lệ bị thu hồi như vậy, nếu một tác vụ có 100 tác vụ con mà mỗi tác vụ con chạy trong 10 phút, sẽ có hơn 50% nguy cơ ít nhất một tác vụ con bị chấm dứt trước khi hoàn thành.

Và đây chính là lý do MapReduce được thiết kế để chịu được việc các tác vụ con bị chấm dứt đột ngột thường xuyên: không phải vì phần cứng đặc biệt kém tin cậy, mà là vì quyền tự do chấm dứt tùy ý các tiến trình cho phép tận dụng tài nguyên tốt hơn trong một cụm máy tính.

Trong số các bộ lập lịch cụm (cluster schedulers) mã nguồn mở, cơ chế thu hồi (preemption) ít được sử dụng rộng rãi hơn. `CapacityScheduler` của YARN hỗ trợ preemption để cân bằng phân bổ tài nguyên giữa các hàng đợi khác nhau [58], nhưng preemption theo độ ưu tiên tổng quát chưa được hỗ trợ trong YARN, Mesos hay Kubernetes tại thời điểm viết sách [60]. Trong một môi trường nơi các tác vụ con không bị chấm dứt thường xuyên như vậy, các quyết định thiết kế của MapReduce trở nên kém hợp lý hơn. Trong phần tiếp theo, chúng ta sẽ xem xét một số giải pháp thay thế cho MapReduce với những quyết định thiết kế khác biệt.

## Vượt ra ngoài MapReduce

Mặc dù MapReduce đã trở nên rất phổ biến và nhận được rất nhiều sự thổi phồng vào cuối những năm 2000, nó chỉ là một trong số nhiều mô hình lập trình khả dĩ cho các hệ thống phân tán. Tùy thuộc vào khối lượng dữ liệu, cấu trúc dữ liệu và loại hình xử lý được thực hiện trên đó, các công cụ khác có thể phù hợp hơn để biểu diễn một phép tính.

Tuy nhiên, chúng ta vẫn dành nhiều thời gian trong chương này để thảo luận về MapReduce bởi vì nó là một công cụ học tập hữu ích, do nó là một lớp trừu tượng khá rõ ràng và đơn giản trên nền một hệ thống tệp phân tán. Tức là đơn giản theo nghĩa có thể hiểu được nó đang làm gì, chứ không phải theo nghĩa dễ sử dụng. Hoàn toàn ngược lại: việc cài đặt một tác vụ xử lý phức tạp bằng các API thô của MapReduce thực tế khá khó khăn và tốn công sức — chẳng hạn, bạn sẽ phải tự cài đặt mọi thuật toán nối từ đầu [37].

Để đối phó với sự khó khăn khi sử dụng MapReduce trực tiếp, nhiều mô hình lập trình bậc cao hơn (Pig, Hive, Cascading, Crunch) đã được tạo ra như các lớp trừu tượng nằm trên MapReduce. Nếu bạn hiểu cách MapReduce hoạt động, chúng khá dễ học, và các cấu trúc bậc cao hơn của chúng giúp nhiều tác vụ xử lý theo lô thông dụng trở nên dễ cài đặt hơn đáng kể.

Tuy nhiên, cũng có những vấn đề nằm ở chính mô hình thực thi của MapReduce, vốn không thể khắc phục bằng cách thêm một tầng trừu tượng khác và bộc lộ ra thành hiệu năng kém đối với một số loại xử lý nhất định. Một mặt, MapReduce rất bền bỉ: bạn có thể dùng nó để xử lý lượng dữ liệu lớn gần như tùy ý trên một hệ thống đa người thuê (multi-tenant) kém tin cậy với các lần chấm dứt tác vụ con thường xuyên, và nó vẫn sẽ hoàn thành công việc (dù chậm). Mặt khác, các công cụ khác đôi khi nhanh hơn hàng bậc độ lớn đối với một số loại xử lý. Trong phần còn lại của chương này, chúng ta sẽ xem xét một số giải pháp thay thế đó cho xử lý theo lô. Ở Chương 11, chúng ta sẽ chuyển sang xử lý luồng, vốn có thể được coi là một cách khác để tăng tốc xử lý theo lô.

### Hiện thực hóa trạng thái trung gian (Materialization of Intermediate State)

Như đã thảo luận trước đó, mọi tác vụ MapReduce đều độc lập với mọi tác vụ khác. Điểm tiếp xúc chính của một tác vụ với thế giới bên ngoài là các thư mục đầu vào và đầu ra của nó trên hệ thống tệp phân tán. Nếu bạn muốn đầu ra của một tác vụ trở thành đầu vào của một tác vụ thứ hai, bạn cần cấu hình thư mục đầu vào của tác vụ thứ hai trùng với thư mục đầu ra của tác vụ thứ nhất, và một bộ lập lịch luồng công việc bên ngoài chỉ được phép khởi chạy tác vụ thứ hai khi tác vụ thứ nhất đã hoàn tất.

Thiết lập này là hợp lý nếu đầu ra từ tác vụ thứ nhất là một tập dữ liệu mà bạn muốn công bố rộng rãi trong tổ chức của mình. Trong trường hợp đó, bạn cần có khả năng tham chiếu tới nó theo tên và tái sử dụng nó làm đầu vào cho nhiều tác vụ khác nhau (bao gồm cả các tác vụ do các nhóm khác phát triển). Việc công bố dữ liệu tại một vị trí được biết đến rộng rãi trong hệ thống tệp phân tán cho phép ghép nối lỏng sao cho các tác vụ không cần biết ai đang tạo ra đầu vào của chúng hay ai đang tiêu thụ đầu ra của chúng (xem "Tách biệt logic và đấu nối" ở trang 396).

Tuy nhiên, trong nhiều trường hợp, bạn biết rằng đầu ra của một tác vụ chỉ bao giờ được dùng làm đầu vào cho duy nhất một tác vụ khác, vốn được bảo trì bởi cùng một nhóm. Trong trường hợp này, các tệp trên hệ thống tệp phân tán đơn thuần là *trạng thái trung gian (intermediate state)*: một phương tiện để truyền dữ liệu từ tác vụ này sang tác vụ tiếp theo. Trong các luồng công việc phức tạp dùng để xây dựng hệ thống gợi ý gồm 50 hoặc 100 tác vụ MapReduce [29], có rất nhiều trạng thái trung gian như vậy. Quá trình ghi xuất trạng thái trung gian này ra tệp được gọi là *hiện thực hóa (materialization)*. (Chúng ta đã bắt gặp thuật ngữ này trước đây trong ngữ cảnh khung nhìn được hiện thực hóa, ở phần "Tổng hợp: Khối dữ liệu và Khung nhìn được hiện thực hóa" ở trang 101. Nó có nghĩa là tính toán háo hức kết quả của một thao tác nào đó và ghi nó ra, thay vì tính toán theo yêu cầu khi được hỏi.)

Ngược lại, ví dụ phân tích nhật ký ở đầu chương đã sử dụng ống dẫn (pipe) Unix để kết nối đầu ra của một lệnh với đầu vào của một lệnh khác. Ống dẫn không hiện thực hóa hoàn toàn trạng thái trung gian, mà thay vào đó truyền luồng đầu ra sang đầu vào một cách tăng tiến, chỉ sử dụng một bộ đệm nhỏ trong bộ nhớ. Cách tiếp cận hiện thực hóa toàn bộ trạng thái trung gian của MapReduce có những nhược điểm so với ống dẫn Unix:

- Một tác vụ MapReduce chỉ có thể bắt đầu khi toàn bộ các tác vụ con trong các tác vụ trước đó (những tác vụ tạo ra đầu vào của nó) đã hoàn tất, trong khi các tiến trình được nối bằng ống dẫn Unix được khởi chạy cùng một lúc, với đầu ra được tiêu thụ ngay khi nó được tạo ra. Độ lệch tải hoặc tải trọng thay đổi trên các máy khác nhau đồng nghĩa với việc một tác vụ thường có một vài tác vụ con chạy chậm (straggler tasks) mất nhiều thời gian để hoàn thành hơn các tác vụ con khác. Việc phải chờ đợi cho đến khi toàn bộ các tác vụ con của tác vụ trước hoàn tất làm chậm quá trình thực thi của cả luồng công việc nói chung.
- Các mapper thường bị dư thừa: chúng chỉ đọc lại chính tệp vừa được ghi bởi một reducer, và chuẩn bị nó cho giai đoạn phân vùng và sắp xếp tiếp theo. Trong nhiều trường hợp, mã của mapper lẽ ra có thể là một phần của reducer trước đó: nếu đầu ra của reducer được phân vùng và sắp xếp theo cùng cách như đầu ra của mapper, thì các reducer có thể được nối chuỗi trực tiếp với nhau, mà không cần xen kẽ các giai đoạn mapper.
- Việc lưu trữ trạng thái trung gian trong một hệ thống tệp phân tán đồng nghĩa với việc các tệp đó được nhân bản qua nhiều nút mạng, điều thường là quá mức cần thiết (overkill) đối với dữ liệu tạm thời như vậy.

#### Bộ máy luồng dữ liệu (Dataflow engines)

Để khắc phục những vấn đề này của MapReduce, một số bộ máy thực thi mới cho các phép tính theo lô phân tán đã được phát triển, nổi tiếng nhất trong số đó là Spark [61, 62], Tez [63, 64] và Flink [65, 66]. Có nhiều điểm khác biệt trong cách chúng được thiết kế, nhưng chúng có một điểm chung: chúng xử lý toàn bộ luồng công việc như một tác vụ duy nhất, thay vì chia nhỏ nó thành các tác vụ con độc lập. Vì chúng mô hình hóa tường minh luồng dữ liệu đi qua nhiều giai đoạn xử lý, các hệ thống này được gọi là *bộ máy luồng dữ liệu (dataflow engines)*.

Giống như MapReduce, chúng hoạt động bằng cách gọi lặp đi lặp lại một hàm do người dùng định nghĩa để xử lý từng bản ghi một trên một luồng (thread) duy nhất. Chúng song song hóa công việc bằng cách phân vùng đầu vào, và sao chép đầu ra của một hàm qua mạng để trở thành đầu vào cho một hàm khác.

Không giống như trong MapReduce, các hàm này không cần phải đóng vai trò cứng nhắc là map và reduce xen kẽ nhau, mà thay vào đó có thể được lắp ghép theo những cách linh hoạt hơn. Chúng ta gọi các hàm này là *toán tử (operators)*, và bộ máy luồng dữ liệu cung cấp nhiều tùy chọn khác nhau để kết nối đầu ra của một toán tử với đầu vào của toán tử khác:

- Một tùy chọn là phân vùng lại (repartition) và sắp xếp các bản ghi theo khóa, giống như trong giai đoạn xáo trộn (shuffle) của MapReduce (xem "Thực thi phân tán của MapReduce" ở trang 400). Tính năng này cho phép thực hiện các phép nối sắp xếp-trộn và gom nhóm theo cách tương tự như trong MapReduce.
- Một khả năng khác là lấy nhiều đầu vào và phân vùng chúng theo cùng một cách, nhưng bỏ qua bước sắp xếp. Điều này tiết kiệm công sức cho các phép nối băm phân vùng, nơi việc phân vùng các bản ghi là quan trọng nhưng thứ tự không quan trọng vì việc xây dựng bảng băm đằng nào cũng làm ngẫu nhiên hóa thứ tự.
- Đối với các phép nối băm quảng bá, cùng một đầu ra từ một toán tử có thể được gửi tới tất cả các phân vùng của toán tử nối.

Phong cách bộ máy xử lý này dựa trên các hệ thống nghiên cứu như Dryad [67] và Nephele [68], và nó mang lại nhiều lợi thế so với mô hình MapReduce:

- Công việc tốn kém như sắp xếp chỉ cần thực hiện ở những nơi thực sự cần thiết, thay vì luôn luôn diễn ra mặc định giữa mọi giai đoạn map và reduce.
- Không có các tác vụ map dư thừa, vì công việc do một mapper thực hiện thường có thể được gộp vào toán tử reduce đứng trước đó (do một mapper không làm thay đổi sự phân vùng của một tập dữ liệu).
- Vì tất cả các phép nối và phụ thuộc dữ liệu trong một luồng công việc đều được khai báo tường minh, bộ lập lịch có cái nhìn tổng quan về dữ liệu nào được yêu cầu ở đâu, nên nó có thể thực hiện các tối ưu hóa về tính cục bộ (locality optimizations). Ví dụ, nó có thể cố gắng đặt tác vụ tiêu thụ dữ liệu trên cùng một máy với tác vụ tạo ra dữ liệu đó, sao cho dữ liệu có thể được trao đổi qua một bộ đệm bộ nhớ dùng chung thay vì phải sao chép qua mạng.
- Thông thường, trạng thái trung gian giữa các toán tử chỉ cần được giữ trong bộ nhớ hoặc ghi ra đĩa cục bộ, đòi hỏi ít I/O hơn so với việc ghi ra HDFS (nơi dữ liệu phải được nhân bản tới nhiều máy và ghi ra đĩa trên mỗi bản sao). MapReduce đã sử dụng tối ưu hóa này cho đầu ra của mapper, nhưng các bộ máy luồng dữ liệu tổng quát hóa ý tưởng này cho toàn bộ trạng thái trung gian.
- Các toán tử có thể bắt đầu thực thi ngay khi đầu vào của chúng sẵn sàng; không cần phải chờ đợi toàn bộ giai đoạn trước đó kết thúc rồi giai đoạn tiếp theo mới bắt đầu.
- Các tiến trình Máy ảo Java (JVM) hiện có có thể được tái sử dụng để chạy các toán tử mới, giảm thiểu chi phí khởi động so với MapReduce (vốn khởi chạy một JVM mới cho mỗi tác vụ con).

Bạn có thể sử dụng các bộ máy luồng dữ liệu để cài đặt các phép tính giống như luồng công việc MapReduce, và chúng thường thực thi nhanh hơn đáng kể nhờ các tối ưu hóa được mô tả ở đây. Vì các toán tử là sự tổng quát hóa của map và reduce, cùng một mã xử lý có thể chạy trên bất kỳ bộ máy thực thi nào: các luồng công việc được cài đặt bằng Pig, Hive hoặc Cascading có thể được chuyển từ MapReduce sang Tez hoặc Spark chỉ bằng một thay đổi cấu hình đơn giản, mà không cần sửa mã [64].

Tez là một thư viện khá mỏng dựa vào dịch vụ shuffle của YARN để thực hiện việc sao chép dữ liệu thực tế giữa các nút mạng [58], trong khi Spark và Flink là những framework lớn bao gồm tầng giao tiếp mạng, bộ lập lịch và các API hướng người dùng của riêng chúng. Chúng ta sẽ thảo luận về các API mức cao đó ngay sau đây.

#### Khả năng chịu lỗi (Fault tolerance)

Một ưu điểm của việc hiện thực hóa hoàn toàn trạng thái trung gian ra hệ thống tệp phân tán là nó có tính bền vững (durable), giúp khả năng chịu lỗi trong MapReduce khá dễ dàng: nếu một tác vụ con thất bại, nó chỉ việc được khởi chạy lại trên một máy khác và đọc lại chính đầu vào đó từ hệ thống tệp.

Spark, Flink và Tez tránh ghi trạng thái trung gian ra HDFS, vì vậy chúng đi theo một hướng tiếp cận khác để chịu lỗi: nếu một máy bị lỗi và trạng thái trung gian trên máy đó bị mất, nó sẽ được *tính toán lại (recomputed)* từ dữ liệu khác vẫn còn khả dụng (một giai đoạn trung gian trước đó nếu có thể, hoặc nếu không thì từ dữ liệu đầu vào gốc, vốn thường nằm trên HDFS).

Để cho phép việc tính toán lại này, framework phải theo dõi cách một mẩu dữ liệu cụ thể đã được tính toán như thế nào — nó đã dùng những phân vùng đầu vào nào, và những toán tử nào đã được áp dụng lên nó. Spark sử dụng lớp trừu tượng *tập dữ liệu phân tán có khả năng phục hồi (resilient distributed dataset — RDD)* để theo dõi phả hệ (ancestry) của dữ liệu [61], trong khi Flink tạo điểm kiểm tra (checkpoint) cho trạng thái toán tử, cho phép nó tiếp tục chạy một toán tử đã gặp sự cố trong quá trình thực thi [66].

Khi tính toán lại dữ liệu, điều quan trọng là phải biết phép tính đó có *tất định (deterministic)* hay không: tức là, với cùng một dữ liệu đầu vào, các toán tử có luôn tạo ra cùng một đầu ra hay không? Câu hỏi này quan trọng nếu một phần dữ liệu bị mất đã được gửi tới các toán tử hạ nguồn (downstream operators). Nếu toán tử được khởi chạy lại và dữ liệu được tính toán lại không giống với dữ liệu bị mất ban đầu, các toán tử hạ nguồn sẽ rất khó giải quyết các mâu thuẫn giữa dữ liệu cũ và dữ liệu mới. Giải pháp trong trường hợp các toán tử không tất định (nondeterministic) thường là tắt luôn cả các toán tử hạ nguồn, và chạy lại chúng trên dữ liệu mới.

Để tránh những lỗi dây chuyền (cascading faults) như vậy, tốt hơn hết là làm cho các toán tử có tính tất định. Tuy nhiên lưu ý rằng hành vi không tất định rất dễ vô tình len lỏi vào: ví dụ, nhiều ngôn ngữ lập trình không đảm bảo bất kỳ thứ tự cụ thể nào khi lặp qua các phần tử của một bảng băm, nhiều thuật toán xác suất và thống kê dựa tường minh vào việc sử dụng số ngẫu nhiên, và bất kỳ việc sử dụng đồng hồ hệ thống hoặc nguồn dữ liệu bên ngoài nào đều không tất định. Những nguyên nhân gây ra tính không tất định như vậy cần được loại bỏ để khôi phục sự cố một cách đáng tin cậy, ví dụ bằng cách sinh số giả ngẫu nhiên với một hạt giống (seed) cố định.

Việc khôi phục sự cố bằng cách tính toán lại dữ liệu không phải lúc nào cũng là câu trả lời đúng: nếu dữ liệu trung gian nhỏ hơn nhiều so với dữ liệu nguồn, hoặc nếu phép tính rất nặng về CPU, có lẽ sẽ rẻ hơn nếu hiện thực hóa dữ liệu trung gian ra tệp thay vì tính toán lại nó.

#### Thảo luận về hiện thực hóa

Quay lại phép ẩn dụ Unix, chúng ta đã thấy rằng MapReduce giống như việc ghi đầu ra của mỗi lệnh ra một tệp tạm thời, trong khi các bộ máy luồng dữ liệu trông giống ống dẫn (pipe) Unix hơn nhiều. Đặc biệt, Flink được xây dựng xung quanh ý tưởng *thực thi theo đường ống (pipelined execution)*: tức là truyền tăng tiến đầu ra của một toán tử sang các toán tử khác, và không chờ đợi đầu vào phải hoàn chỉnh rồi mới bắt đầu xử lý nó.

Một thao tác sắp xếp tất yếu cần phải tiêu thụ toàn bộ đầu vào của nó trước khi có thể tạo ra bất kỳ đầu ra nào, bởi vì rất có thể bản ghi đầu vào cuối cùng lại là bản ghi có khóa nhỏ nhất và do đó cần phải là bản ghi đầu ra đầu tiên. Bất kỳ toán tử nào đòi hỏi sắp xếp do đó sẽ cần tích lũy trạng thái, ít nhất là tạm thời. Nhưng nhiều phần khác của một luồng công việc có thể được thực thi theo kiểu đường ống.

Khi tác vụ hoàn tất, đầu ra của nó cần đi đến một nơi nào đó bền vững để người dùng có thể tìm thấy và sử dụng nó — nhiều khả năng nhất là nó lại được ghi ra hệ thống tệp phân tán. Do đó, khi sử dụng một bộ máy luồng dữ liệu, các tập dữ liệu được hiện thực hóa trên HDFS vẫn thường là đầu vào và đầu ra cuối cùng của một tác vụ. Giống như với MapReduce, các đầu vào là bất biến và đầu ra được thay thế hoàn toàn. Cải tiến so với MapReduce là bạn tự tiết kiệm cho mình việc phải ghi toàn bộ trạng thái trung gian ra hệ thống tệp nữa.

### Đồ thị và Xử lý lặp (Graphs and Iterative Processing)

Trong phần "Mô hình dữ liệu dạng đồ thị" ở trang 49, chúng ta đã thảo luận về việc sử dụng đồ thị để mô hình hóa dữ liệu, và sử dụng các ngôn ngữ truy vấn đồ thị để duyệt qua các cạnh và đỉnh trong một đồ thị. Cuộc thảo luận ở Chương 2 tập trung vào việc sử dụng kiểu OLTP: thực thi nhanh các truy vấn để tìm một số lượng nhỏ các đỉnh khớp với những tiêu chí nhất định.

Cũng rất thú vị khi xem xét đồ thị trong ngữ cảnh xử lý theo lô, nơi mục tiêu là thực hiện một dạng xử lý hoặc phân tích ngoại tuyến nào đó trên toàn bộ đồ thị. Nhu cầu này thường phát sinh trong các ứng dụng học máy như bộ máy gợi ý, hoặc trong các hệ thống xếp hạng. Ví dụ, một trong những thuật toán phân tích đồ thị nổi tiếng nhất là PageRank [69], vốn cố gắng ước lượng mức độ phổ biến của một trang web dựa trên những trang web nào khác liên kết tới nó. Nó được sử dụng như một phần của công thức quyết định thứ tự mà các công cụ tìm kiếm web trình bày kết quả của chúng.

Các bộ máy luồng dữ liệu như Spark, Flink và Tez (xem "Hiện thực hóa trạng thái trung gian" ở trang 419) thường sắp xếp các toán tử trong một tác vụ thành một *đồ thị có hướng không chu trình (directed acyclic graph — DAG)*. Điều này không giống với *xử lý đồ thị (graph processing)*: trong các bộ máy luồng dữ liệu, luồng dữ liệu từ toán tử này sang toán tử khác được cấu trúc như một đồ thị, trong khi bản thân dữ liệu thường bao gồm các bộ dữ liệu kiểu quan hệ (relational-style tuples). Trong xử lý đồ thị, *bản thân dữ liệu* mang hình dạng của một đồ thị. Lại thêm một sự nhầm lẫn tên gọi đáng tiếc nữa!

Nhiều thuật toán đồ thị được biểu diễn bằng cách duyệt từng cạnh một, nối một đỉnh với một đỉnh kề nhằm lan truyền một số thông tin, và lặp lại cho đến khi thỏa mãn một điều kiện nào đó — ví dụ, cho đến khi không còn cạnh nào để đi theo nữa, hoặc cho đến khi một chỉ số nào đó hội tụ. Chúng ta đã thấy một ví dụ ở Hình 2-6, tạo ra danh sách tất cả các địa điểm ở Bắc Mỹ có trong cơ sở dữ liệu bằng cách lặp đi lặp lại việc đi theo các cạnh chỉ ra địa điểm nào nằm bên trong địa điểm nào khác (loại thuật toán này được gọi là *bao đóng bắc cầu — transitive closure*).

Có thể lưu trữ một đồ thị trong hệ thống tệp phân tán (trong các tệp chứa danh sách các đỉnh và các cạnh), nhưng ý tưởng "lặp lại cho đến khi xong" này không thể biểu diễn bằng MapReduce thuần túy, vì nó chỉ thực hiện một lượt duyệt duy nhất qua dữ liệu. Loại thuật toán này do đó thường được cài đặt theo phong cách lặp (iterative style):

1. Một bộ lập lịch bên ngoài chạy một tiến trình theo lô để tính toán một bước của thuật toán.
2. Khi tiến trình theo lô hoàn tất, bộ lập lịch kiểm tra xem nó đã xong chưa (dựa trên điều kiện hoàn thành — ví dụ: không còn cạnh nào để đi theo, hoặc sự thay đổi so với lần lặp trước nằm dưới một ngưỡng nào đó).
3. Nếu chưa xong, bộ lập lịch quay lại bước 1 và chạy một vòng nữa của tiến trình theo lô.

Cách tiếp cận này hoạt động được, nhưng việc cài đặt nó với MapReduce thường rất kém hiệu quả, bởi vì MapReduce không tính đến bản chất lặp của thuật toán: nó sẽ luôn đọc toàn bộ tập dữ liệu đầu vào và tạo ra một tập dữ liệu đầu ra hoàn toàn mới, ngay cả khi chỉ có một phần nhỏ của đồ thị thay đổi so với lần lặp trước.

#### Mô hình xử lý Pregel

Như một sự tối ưu hóa cho việc xử lý theo lô trên đồ thị, mô hình tính toán *song song đồng bộ theo khối (bulk synchronous parallel — BSP)* [70] đã trở nên phổ biến. Trong số nhiều hệ thống khác, nó được cài đặt bởi Apache Giraph [37], API GraphX của Spark, và API Gelly của Flink [71]. Nó còn được gọi là *mô hình Pregel*, vì bài báo Pregel của Google đã phổ biến hóa cách tiếp cận này để xử lý đồ thị [72].

Hãy nhớ lại rằng trong MapReduce, các mapper về mặt khái niệm "gửi một thông điệp" tới một lần gọi cụ thể của reducer bởi vì framework thu thập lại tất cả các đầu ra mapper có cùng khóa. Một ý tưởng tương tự nằm đằng sau Pregel: một đỉnh có thể "gửi một thông điệp" tới một đỉnh khác, và thông thường các thông điệp đó được gửi dọc theo các cạnh trong một đồ thị.

Trong mỗi lần lặp, một hàm được gọi cho mỗi đỉnh, truyền cho nó tất cả các thông điệp đã được gửi tới nó — rất giống với một lần gọi tới reducer. Điểm khác biệt so với MapReduce là trong mô hình Pregel, một đỉnh ghi nhớ trạng thái của nó trong bộ nhớ từ lần lặp này sang lần lặp tiếp theo, nên hàm chỉ cần xử lý các thông điệp mới đến. Nếu không có thông điệp nào được gửi ở một phần nào đó của đồ thị, không cần phải làm công việc gì ở đó cả. Nó hơi giống với mô hình actor (xem "Các framework actor phân tán" ở trang 138), nếu bạn coi mỗi đỉnh là một actor, ngoại trừ việc trạng thái của đỉnh và các thông điệp giữa các đỉnh có khả năng chịu lỗi và bền vững, và việc giao tiếp diễn ra theo các vòng cố định: tại mỗi lần lặp, framework chuyển giao toàn bộ các thông điệp đã được gửi trong lần lặp trước. Các actor thông thường không có sự đảm bảo về thời gian như vậy.

#### Khả năng chịu lỗi

Thực tế rằng các đỉnh chỉ có thể giao tiếp bằng truyền thông điệp (chứ không phải bằng cách truy vấn trực tiếp lẫn nhau) giúp cải thiện hiệu năng của các tác vụ Pregel, vì các thông điệp có thể được gom lô (batched) và ít phải chờ đợi giao tiếp hơn. Sự chờ đợi duy nhất là giữa các lần lặp: vì mô hình Pregel đảm bảo rằng mọi thông điệp được gửi trong một lần lặp đều được chuyển giao ở lần lặp tiếp theo, lần lặp trước phải hoàn tất hoàn toàn, và mọi thông điệp của nó phải được sao chép qua mạng, trước khi lần lặp tiếp theo có thể bắt đầu.

Mặc dù mạng nền tảng có thể làm rơi, nhân bản hoặc làm trễ tùy ý các thông điệp (xem "Mạng không đáng tin cậy" ở trang 277), các bản cài đặt Pregel đảm bảo rằng thông điệp được xử lý chính xác một lần tại đỉnh đích của chúng trong lần lặp tiếp theo. Giống như MapReduce, framework tự động khôi phục sau sự cố một cách minh bạch nhằm đơn giản hóa mô hình lập trình cho các thuật toán trên nền Pregel.

Khả năng chịu lỗi này đạt được bằng cách định kỳ tạo điểm kiểm tra (checkpointing) cho trạng thái của tất cả các đỉnh ở cuối một lần lặp — tức là ghi toàn bộ trạng thái của chúng ra bộ nhớ lưu trữ bền vững. Nếu một nút mạng gặp sự cố và trạng thái trong bộ nhớ của nó bị mất, giải pháp đơn giản nhất là quay lui toàn bộ phép tính đồ thị về điểm kiểm tra gần nhất và khởi động lại phép tính. Nếu thuật toán là tất định và các thông điệp được ghi nhật ký, cũng có thể khôi phục có chọn lọc chỉ riêng phân vùng bị mất (giống như chúng ta đã thảo luận trước đó cho các bộ máy luồng dữ liệu) [72].

#### Thực thi song song

Một đỉnh không cần biết nó đang thực thi trên máy vật lý nào; khi nó gửi thông điệp tới các đỉnh khác, nó chỉ đơn giản gửi tới một ID đỉnh. Việc phân vùng đồ thị là trách nhiệm của framework — tức là quyết định đỉnh nào chạy trên máy nào, và cách định tuyến (routing) thông điệp qua mạng để chúng đến đúng nơi.

Vì mô hình lập trình chỉ xử lý từng đỉnh một (đôi khi gọi là *"tư duy như một đỉnh" — thinking like a vertex*), framework có thể phân vùng đồ thị theo những cách tùy ý. Lý tưởng nhất là nó sẽ được phân vùng sao cho các đỉnh được đặt chung (colocated) trên cùng một máy nếu chúng cần giao tiếp nhiều với nhau. Tuy nhiên, việc tìm ra một cách phân vùng tối ưu như vậy rất khó — trên thực tế, đồ thị thường chỉ đơn giản được phân vùng theo một ID đỉnh được gán tùy ý, không có nỗ lực nào để gom các đỉnh liên quan lại với nhau.

Kết quả là, các thuật toán đồ thị thường có rất nhiều chi phí phụ trội cho giao tiếp liên máy (cross-machine communication overhead), và trạng thái trung gian (các thông điệp gửi giữa các nút) thường lớn hơn cả bản thân đồ thị gốc. Chi phí phụ trội của việc gửi thông điệp qua mạng có thể làm chậm đáng kể các thuật toán đồ thị phân tán. Vì lý do này, nếu đồ thị của bạn có thể nằm vừa trong bộ nhớ trên một máy tính đơn lẻ, rất có khả năng một thuật toán chạy trên một máy duy nhất (thậm chí đơn luồng) sẽ vượt trội hơn một tiến trình theo lô phân tán [73, 74]. Ngay cả khi đồ thị lớn hơn bộ nhớ, nhưng nằm vừa trên các ổ đĩa của một máy tính đơn lẻ, việc xử lý trên một máy bằng một framework như GraphChi là một lựa chọn khả thi [75]. Nếu đồ thị quá lớn để vừa trên một máy đơn lẻ, một cách tiếp cận phân tán như Pregel là không thể tránh khỏi; việc song song hóa hiệu quả các thuật toán đồ thị là một lĩnh vực vẫn đang tiếp tục được nghiên cứu [76].

### Các API và Ngôn ngữ mức cao

Qua nhiều năm kể từ khi MapReduce lần đầu trở nên phổ biến, các bộ máy thực thi cho xử lý theo lô phân tán đã trưởng thành. Đến nay, hạ tầng đã trở nên đủ vững chắc để lưu trữ và xử lý nhiều petabyte dữ liệu trên các cụm hơn 10.000 máy. Khi bài toán vận hành vật lý các tiến trình theo lô ở quy mô đó đã được coi là ít nhiều được giải quyết, sự chú ý đã chuyển sang các khía cạnh khác: cải thiện mô hình lập trình, cải thiện hiệu suất xử lý, và mở rộng tập hợp các bài toán mà những công nghệ này có thể giải quyết.

Như đã thảo luận trước đó, các ngôn ngữ và API mức cao hơn như Hive, Pig, Cascading và Crunch trở nên phổ biến vì việc lập trình các tác vụ MapReduce bằng tay khá tốn công sức. Khi Tez xuất hiện, các ngôn ngữ mức cao này có thêm lợi ích là có thể chuyển sang bộ máy thực thi luồng dữ liệu mới mà không cần viết lại mã tác vụ. Spark và Flink cũng bao gồm các API luồng dữ liệu mức cao của riêng chúng, thường lấy cảm hứng từ FlumeJava [34].

Các API luồng dữ liệu này nhìn chung sử dụng các khối xây dựng kiểu quan hệ để biểu diễn một phép tính: nối (join) các tập dữ liệu theo giá trị của một trường nào đó; gom nhóm (group) các bộ dữ liệu theo khóa; lọc (filter) theo một điều kiện; và tổng hợp (aggregate) các bộ dữ liệu bằng cách đếm, tính tổng hoặc các hàm khác. Bên trong, các thao tác này được cài đặt bằng nhiều thuật toán nối và gom nhóm khác nhau mà chúng ta đã thảo luận ở phần đầu chương này.

Bên cạnh lợi thế hiển nhiên là đòi hỏi ít mã nguồn hơn, các giao diện mức cao này còn cho phép sử dụng tương tác, trong đó bạn viết mã phân tích tăng tiến trong một shell và chạy nó thường xuyên để quan sát xem nó đang làm gì. Phong cách phát triển này rất hữu ích khi khám phá một tập dữ liệu và thử nghiệm các hướng tiếp cận để xử lý nó. Nó cũng gợi nhớ đến triết lý Unix mà chúng ta đã thảo luận ở phần "Triết lý Unix" ở trang 394. Hơn nữa, các giao diện mức cao này không chỉ giúp con người sử dụng hệ thống làm việc năng suất hơn, mà còn cải thiện hiệu suất thực thi tác vụ ở cấp độ máy móc.

#### Xu hướng hướng tới các ngôn ngữ truy vấn khai báo

Một ưu điểm của việc chỉ định các phép nối dưới dạng toán tử quan hệ, so với việc viết chi tiết mã thực hiện phép nối, là framework có thể phân tích các đặc tính của các đầu vào phép nối và tự động quyết định thuật toán nối nào trong số các thuật toán đã nêu sẽ phù hợp nhất cho tác vụ hiện tại. Hive, Spark và Flink có các trình tối ưu hóa truy vấn dựa trên chi phí (cost-based query optimizers) có thể làm việc này, và thậm chí thay đổi thứ tự các phép nối để lượng trạng thái trung gian được giảm thiểu [66, 77, 78, 79].

Việc lựa chọn thuật toán nối có thể tạo ra sự khác biệt lớn đối với hiệu năng của một tác vụ theo lô, và thật tuyệt khi không phải hiểu và ghi nhớ tất cả các thuật toán nối khác nhau mà chúng ta đã thảo luận trong chương này. Điều này khả thi nếu các phép nối được chỉ định theo cách *khai báo (declarative)*: ứng dụng chỉ đơn giản nêu ra những phép nối nào là cần thiết, và trình tối ưu hóa truy vấn sẽ quyết định cách thực thi chúng tốt nhất. Chúng ta đã từng bắt gặp ý tưởng này ở phần "Ngôn ngữ truy vấn cho dữ liệu" ở trang 42.

Tuy nhiên, ở những khía cạnh khác, MapReduce và các hệ thống luồng dữ liệu kế thừa nó rất khác với mô hình truy vấn khai báo hoàn toàn của SQL. MapReduce được xây dựng xoay quanh ý tưởng về các hàm gọi lại (function callbacks): với mỗi bản ghi hoặc nhóm bản ghi, một hàm do người dùng định nghĩa (mapper hoặc reducer) được gọi, và hàm đó được tự do gọi mã tùy ý để quyết định xuất ra cái gì. Cách tiếp cận này có ưu điểm là bạn có thể tận dụng một hệ sinh thái lớn các thư viện có sẵn để làm những việc như phân tích cú pháp, phân tích ngôn ngữ tự nhiên, phân tích hình ảnh, và chạy các thuật toán số học hoặc thống kê.

Sự tự do dễ dàng chạy mã tùy ý chính là thứ từ lâu đã phân biệt các hệ thống xử lý theo lô kế thừa MapReduce với các cơ sở dữ liệu MPP (xem "So sánh Hadoop với Cơ sở dữ liệu phân tán" ở trang 414); mặc dù các cơ sở dữ liệu có phương tiện để viết các hàm do người dùng định nghĩa (UDFs), chúng thường cồng kềnh khi sử dụng và không tích hợp tốt với các trình quản lý gói và hệ thống quản lý phụ thuộc được dùng rộng rãi trong hầu hết các ngôn ngữ lập trình (như Maven cho Java, npm cho JavaScript, và Rubygems cho Ruby).

Tuy nhiên, các bộ máy luồng dữ liệu nhận thấy rằng cũng có những lợi thế khi tích hợp thêm các tính năng mang tính khai báo ở các khía cạnh khác ngoài phép nối. Ví dụ, nếu một hàm gọi lại chỉ chứa một điều kiện lọc đơn giản, hoặc nó chỉ chọn ra một số trường từ một bản ghi, thì sẽ có chi phí CPU phụ trội đáng kể khi phải gọi hàm đó trên từng bản ghi một. Nếu các thao tác lọc và ánh xạ đơn giản như vậy được biểu diễn theo cách khai báo, trình tối ưu hóa truy vấn có thể tận dụng bố cục lưu trữ hướng cột (xem "Lưu trữ hướng cột" ở trang 95) và chỉ đọc các cột cần thiết từ đĩa.

Hive, Spark DataFrames và Impala cũng sử dụng *thực thi véc-tơ hóa (vectorized execution)* (xem "Băng thông bộ nhớ và xử lý véc-tơ hóa" ở trang 99): lặp qua dữ liệu trong một vòng lặp bên trong khít khao, thân thiện với bộ nhớ đệm CPU (CPU caches), và tránh các lời gọi hàm. Spark sinh mã bytecode JVM [79] và Impala sử dụng LLVM để sinh mã máy bản địa (native code) cho các vòng lặp bên trong này [41].

Bằng cách tích hợp các khía cạnh khai báo vào các API mức cao của mình, và sở hữu các trình tối ưu hóa truy vấn có thể tận dụng chúng trong quá trình thực thi, các framework xử lý theo lô bắt đầu trông giống các cơ sở dữ liệu MPP hơn (và có thể đạt hiệu năng tương đương). Đồng thời, bằng việc giữ lại khả năng mở rộng cho phép chạy mã tùy ý và đọc dữ liệu ở định dạng tùy ý, chúng vẫn bảo toàn được lợi thế linh hoạt của mình.

#### Chuyên biệt hóa cho các lĩnh vực khác nhau

Mặc dù khả năng mở rộng cho phép chạy mã tùy ý là hữu ích, cũng có nhiều trường hợp phổ biến nơi các mẫu xử lý tiêu chuẩn liên tục lặp lại, do đó rất đáng để có các bản cài đặt tái sử dụng được cho các khối xây dựng thông dụng.

Theo truyền thống, các cơ sở dữ liệu MPP đã phục vụ nhu cầu của các nhà phân tích thông minh kinh doanh (business intelligence) và báo cáo doanh nghiệp, nhưng đó chỉ là một trong nhiều lĩnh vực mà xử lý theo lô được sử dụng. Một lĩnh vực khác ngày càng quan trọng là các thuật toán thống kê và số học, vốn cần thiết cho các ứng dụng học máy như phân loại và hệ thống gợi ý. Các bản cài đặt có thể tái sử dụng đang xuất hiện: ví dụ, Mahout cài đặt nhiều thuật toán cho học máy trên nền MapReduce, Spark và Flink, trong khi MADlib cài đặt chức năng tương tự bên trong một cơ sở dữ liệu MPP quan hệ (Apache HAWQ) [54].

Các thuật toán không gian như *k-láng giềng gần nhất (k-nearest neighbors)* [80] cũng rất hữu ích, dùng để tìm kiếm các mục nằm gần một mục cho trước trong một không gian đa chiều nào đó — một dạng tìm kiếm tương đồng (similarity search). Tìm kiếm xấp xỉ cũng quan trọng đối với các thuật toán phân tích bộ gen, vốn cần tìm các chuỗi tương tự nhưng không giống hệt nhau [81].

Các bộ máy xử lý theo lô đang được sử dụng để thực thi phân tán các thuật toán từ một dải lĩnh vực ngày càng rộng lớn. Khi các hệ thống xử lý theo lô có thêm chức năng tích hợp sẵn và các toán tử khai báo mức cao, còn các cơ sở dữ liệu MPP trở nên dễ lập trình và linh hoạt hơn, cả hai đang bắt đầu trông giống nhau hơn: suy cho cùng, tất cả chúng đều chỉ là những hệ thống để lưu trữ và xử lý dữ liệu.

## Tóm tắt

Trong chương này, chúng ta đã khám phá chủ đề xử lý theo lô. Chúng ta bắt đầu bằng việc xem xét các công cụ Unix như `awk`, `grep` và `sort`, và thấy cách triết lý thiết kế của các công cụ đó được kế thừa vào MapReduce cùng các bộ máy luồng dữ liệu mới hơn. Một số nguyên lý thiết kế đó là đầu vào bất biến, đầu ra được dự định sẽ trở thành đầu vào cho một chương trình khác (có thể chưa được biết đến), và các bài toán phức tạp được giải quyết bằng cách lắp ghép các công cụ nhỏ "làm tốt một việc duy nhất".

Trong thế giới Unix, giao diện đồng nhất cho phép một chương trình được lắp ghép với chương trình khác là tệp và ống dẫn; trong MapReduce, giao diện đó là một hệ thống tệp phân tán. Chúng ta đã thấy rằng các bộ máy luồng dữ liệu bổ sung thêm các cơ chế truyền tải dữ liệu giống ống dẫn của riêng chúng để tránh phải hiện thực hóa trạng thái trung gian ra hệ thống tệp phân tán, nhưng đầu vào ban đầu và đầu ra cuối cùng của một tác vụ vẫn thường là HDFS.

Hai bài toán chính mà các framework xử lý theo lô phân tán cần giải quyết là:

- **Phân vùng (Partitioning):** Trong MapReduce, các mapper được phân vùng theo các khối tệp đầu vào. Đầu ra của các mapper được phân vùng lại, sắp xếp và trộn thành một số lượng phân vùng reducer có thể cấu hình. Mục đích của quá trình này là đưa toàn bộ dữ liệu liên quan — ví dụ, mọi bản ghi có cùng khóa — về cùng một chỗ. Các bộ máy luồng dữ liệu hậu MapReduce cố gắng tránh việc sắp xếp trừ khi thực sự cần thiết, nhưng nhìn chung chúng áp dụng một cách tiếp cận tương đồng đối với việc phân vùng.
- **Khả năng chịu lỗi (Fault tolerance):** MapReduce thường xuyên ghi ra đĩa, điều này giúp dễ dàng khôi phục từ một tác vụ con bị lỗi đơn lẻ mà không cần khởi động lại toàn bộ tác vụ lớn, nhưng làm chậm quá trình thực thi trong trường hợp không có lỗi. Các bộ máy luồng dữ liệu ít hiện thực hóa trạng thái trung gian hơn và giữ nhiều dữ liệu trong bộ nhớ hơn, điều đó có nghĩa là chúng cần tính toán lại nhiều dữ liệu hơn nếu một nút mạng gặp sự cố. Các toán tử tất định giúp giảm lượng dữ liệu cần phải tính toán lại.

Chúng ta đã thảo luận về một số thuật toán nối cho MapReduce, hầu hết trong số đó cũng được sử dụng nội bộ trong các cơ sở dữ liệu MPP và các bộ máy luồng dữ liệu. Chúng cũng mang lại một minh họa rõ nét về cách các thuật toán phân vùng hoạt động:

- **Phép nối sắp xếp-trộn (Sort-merge joins):** Mỗi đầu vào được nối đi qua một mapper để trích xuất khóa nối. Bằng cách phân vùng, sắp xếp và trộn, mọi bản ghi có cùng khóa cuối cùng đều đi đến cùng một lần gọi của reducer. Hàm này sau đó có thể xuất ra các bản ghi đã được nối.
- **Phép nối băm quảng bá (Broadcast hash joins):** Một trong hai đầu vào của phép nối đủ nhỏ, nên nó không bị phân vùng và có thể được tải toàn bộ vào một bảng băm. Nhờ vậy, bạn có thể khởi chạy một mapper cho mỗi phân vùng của đầu vào nối lớn, tải bảng băm cho đầu vào nhỏ vào mỗi mapper, và sau đó quét qua đầu vào lớn từng bản ghi một, truy vấn bảng băm cho mỗi bản ghi.
- **Phép nối băm phân vùng (Partitioned hash joins):** Nếu hai đầu vào của phép nối được phân vùng theo cùng một cách (sử dụng cùng khóa, cùng hàm băm và cùng số lượng phân vùng), thì cách tiếp cận bảng băm có thể được sử dụng độc lập cho từng phân vùng.

Các bộ máy xử lý theo lô phân tán có một mô hình lập trình bị giới hạn có chủ đích: các hàm gọi lại (như mapper và reducer) được giả định là phi trạng thái (stateless) và không có tác dụng phụ nào có thể nhìn thấy từ bên ngoài ngoài đầu ra được chỉ định của chúng. Giới hạn này cho phép framework che giấu một số bài toán khó của hệ thống phân tán đằng sau lớp trừu tượng của nó: khi đối mặt với sự cố sập máy và vấn đề mạng, các tác vụ con có thể được thử lại một cách an toàn, và đầu ra từ bất kỳ tác vụ con thất bại nào đều bị loại bỏ. Nếu nhiều tác vụ con cho một phân vùng cùng thành công, chỉ một trong số chúng thực sự làm cho đầu ra của nó trở nên hiển thị.

Nhờ có framework, mã của bạn trong một tác vụ xử lý theo lô không cần phải lo lắng về việc cài đặt các cơ chế chịu lỗi: framework có thể đảm bảo rằng đầu ra cuối cùng của một tác vụ giống hệt như khi không có lỗi nào xảy ra, mặc dù trên thực tế nhiều tác vụ con có lẽ đã phải thử lại. Những ngữ nghĩa đáng tin cậy này mạnh hơn nhiều so với những gì bạn thường có trong các dịch vụ trực tuyến xử lý yêu cầu người dùng và ghi vào cơ sở dữ liệu như một tác dụng phụ của việc xử lý yêu cầu.

Đặc điểm phân biệt của một tác vụ xử lý theo lô là nó đọc một số dữ liệu đầu vào và tạo ra một số dữ liệu đầu ra, mà không làm thay đổi đầu vào — nói cách khác, đầu ra được dẫn xuất từ đầu vào. Điều cốt yếu là dữ liệu đầu vào bị *giới hạn (bounded)*: nó có kích thước cố định, đã biết trước (ví dụ, nó bao gồm một tập hợp các tệp nhật ký tại một thời điểm nào đó, hoặc một ảnh chụp nhanh nội dung của một cơ sở dữ liệu). Vì bị giới hạn, một tác vụ biết khi nào nó đã đọc xong toàn bộ đầu vào, và do đó một tác vụ cuối cùng sẽ hoàn tất khi làm xong việc.

Ở chương tiếp theo, chúng ta sẽ chuyển sang xử lý luồng (stream processing), trong đó đầu vào là *không giới hạn (unbounded)* — tức là bạn vẫn có một tác vụ, nhưng đầu vào của nó là những dòng dữ liệu không bao giờ kết thúc. Trong trường hợp này, một tác vụ không bao giờ hoàn tất, bởi vì tại bất kỳ thời điểm nào vẫn có thể có thêm công việc đi vào. Chúng ta sẽ thấy rằng xử lý luồng và xử lý theo lô giống nhau ở một số khía cạnh, nhưng giả định về các luồng không giới hạn cũng làm thay đổi rất nhiều cách chúng ta xây dựng hệ thống.

## Tài liệu tham khảo

[1] Jeffrey Dean and Sanjay Ghemawat: “MapReduce: Simplified Data Processing on Large Clusters,” at *6th USENIX Symposium on Operating System Design and Implementation (OSDI)*, December 2004.

[2] Joel Spolsky: “The Perils of JavaSchools,” *joelonsoftware.com*, December 25, 2005.

[3] Shivnath Babu and Herodotos Herodotou: “Massively Parallel Databases and MapReduce Systems,” *Foundations and Trends in Databases*, volume 5, number 1, pages 1–104, November 2013. doi:10.1561/1900000036

[4] David J. DeWitt and Michael Stonebraker: “MapReduce: A Major Step Backwards,” originally published at *databasecolumn.vertica.com*, January 17, 2008.

[5] Henry Robinson: “The Elephant Was a Trojan Horse: On the Death of MapReduce at Google,” *the-paper-trail.org*, June 25, 2014.

[6] “The Hollerith Machine,” United States Census Bureau, *census.gov*.

[7] “IBM 82, 83, and 84 Sorters Reference Manual,” Edition A24-1034-1, International Business Machines Corporation, July 1962.

[8] Adam Drake: “Command-Line Tools Can Be 235x Faster than Your Hadoop Cluster,” *aadrake.com*, January 25, 2014.

[9] “GNU Coreutils 8.23 Documentation,” Free Software Foundation, Inc., 2014.

[10] Martin Kleppmann: “Kafka, Samza, and the Unix Philosophy of Distributed Data,” *martin.kleppmann.com*, August 5, 2015.

[11] Doug McIlroy: Internal Bell Labs memo, October 1964. Cited in: Dennis M. Ritchie: “Advice from Doug McIlroy,” *cm.bell-labs.com*.

[12] M. D. McIlroy, E. N. Pinson, and B. A. Tague: “UNIX Time-Sharing System: Foreword,” *The Bell System Technical Journal*, volume 57, number 6, pages 1899–1904, July 1978.

[13] Eric S. Raymond: *The Art of UNIX Programming*. Addison-Wesley, 2003. ISBN: 978-0-13-142901-7

[14] Ronald Duncan: “Text File Formats — ASCII Delimited Text - Not CSV or TAB Delimited Text,” *ronaldduncan.wordpress.com*, October 31, 2009.

[15] Alan Kay: “Is ‘Software Engineering’ an Oxymoron,” *tinlizzie.org*.

[16] Martin Fowler: “InversionOfControl,” *martinfowler.com*, June 26, 2005.

[17] Daniel J. Bernstein: “Two File Descriptors for Sockets,” *cr.yp.to*.

[18] Rob Pike and Dennis M. Ritchie: “The Styx Architecture for Distributed Systems,” *Bell Labs Technical Journal*, volume 4, number 2, pages 146–152, April 1999.

[19] Sanjay Ghemawat, Howard Gobioff, and Shun-Tak Leung: “The Google File System,” at *19th ACM Symposium on Operating Systems Principles (SOSP)*, October 2003. doi:10.1145/945445.945450

[20] Michael Ovsiannikov, Silvius Rus, Damian Reeves, et al.: “The Quantcast File System,” *Proceedings of the VLDB Endowment*, volume 6, number 11, pages 1092–1101, August 2013. doi:10.14778/2536222.2536234

[21] “OpenStack Swift 2.6.1 Developer Documentation,” OpenStack Foundation, *docs.openstack.org*, March 2016.

[22] Zhe Zhang, Andrew Wang, Kai Zheng, et al.: “Introduction to HDFS Erasure Coding in Apache Hadoop,” *blog.cloudera.com*, September 23, 2015.

[23] Peter Cnudde: “Hadoop Turns 10,” *yahoohadoop.tumblr.com*, February 5, 2016.

[24] Eric Baldeschwieler: “Thinking About the HDFS vs. Other Storage Technologies,” *hortonworks.com*, July 25, 2012.

[25] Brendan Gregg: “Manta: Unix Meets Map Reduce,” *dtrace.org*, June 25, 2013.

[26] Tom White: *Hadoop: The Definitive Guide*, 4th edition. O’Reilly Media, 2015. ISBN: 978-1-491-90163-2

[27] Jim N. Gray: “Distributed Computing Economics,” Microsoft Research Tech Report MSR-TR-2003-24, March 2003.

[28] Marton Trencséni: “Luigi vs Airflow vs Pinball,” *bytepawn.com*, February 6, 2016.

[29] Roshan Sumbaly, Jay Kreps, and Sam Shah: “The ‘Big Data’ Ecosystem at LinkedIn,” at *ACM International Conference on Management of Data (SIGMOD)*, July 2013. doi:10.1145/2463676.2463707

[30] Alan F. Gates, Olga Natkovich, Shubham Chopra, et al.: “Building a High-Level Dataflow System on Top of Map-Reduce: The Pig Experience,” at *35th International Conference on Very Large Data Bases (VLDB)*, August 2009.

[31] Ashish Thusoo, Joydeep Sen Sarma, Namit Jain, et al.: “Hive - A Petabyte Scale Data Warehouse Using Hadoop,” at *26th IEEE International Conference on Data Engineering (ICDE)*, March 2010. doi:10.1109/ICDE.2010.5447738

[32] “Cascading 3.0 User Guide,” Concurrent, Inc., *docs.cascading.org*, January 2016.

[33] “Apache Crunch User Guide,” Apache Software Foundation, *crunch.apache.org*.

[34] Craig Chambers, Ashish Raniwala, Frances Perry, et al.: “FlumeJava: Easy, Efficient Data-Parallel Pipelines,” at *31st ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)*, June 2010. doi:10.1145/1806596.1806638

[35] Jay Kreps: “Why Local State is a Fundamental Primitive in Stream Processing,” *oreilly.com*, July 31, 2014.

[36] Martin Kleppmann: “Rethinking Caching in Web Apps,” *martin.kleppmann.com*, October 1, 2012.

[37] Mark Grover, Ted Malaska, Jonathan Seidman, and Gwen Shapira: *Hadoop Application Architectures*. O’Reilly Media, 2015. ISBN: 978-1-491-90004-8

[38] Philippe Ajoux, Nathan Bronson, Sanjeev Kumar, et al.: “Challenges to Adopting Stronger Consistency at Scale,” at *15th USENIX Workshop on Hot Topics in Operating Systems (HotOS)*, May 2015.

[39] Sriranjan Manjunath: “Skewed Join,” *wiki.apache.org*, 2009.

[40] David J. DeWitt, Jeffrey F. Naughton, Donovan A. Schneider, and S. Seshadri: “Practical Skew Handling in Parallel Joins,” at *18th International Conference on Very Large Data Bases (VLDB)*, August 1992.

[41] Marcel Kornacker, Alexander Behm, Victor Bittorf, et al.: “Impala: A Modern, Open-Source SQL Engine for Hadoop,” at *7th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2015.

[42] Matthieu Monsch: “Open-Sourcing PalDB, a Lightweight Companion for Storing Side Data,” *engineering.linkedin.com*, October 26, 2015.

[43] Daniel Peng and Frank Dabek: “Large-Scale Incremental Processing Using Distributed Transactions and Notifications,” at *9th USENIX conference on Operating Systems Design and Implementation (OSDI)*, October 2010.

[44] “Cloudera Search User Guide,” Cloudera, Inc., September 2015.

[45] Lili Wu, Sam Shah, Sean Choi, et al.: “The Browsemaps: Collaborative Filtering at LinkedIn,” at *6th Workshop on Recommender Systems and the Social Web (RSWeb)*, October 2014.

[46] Roshan Sumbaly, Jay Kreps, Lei Gao, et al.: “Serving Large-Scale Batch Computed Data with Project Voldemort,” at *10th USENIX Conference on File and Storage Technologies (FAST)*, February 2012.

[47] Varun Sharma: “Open-Sourcing Terrapin: A Serving System for Batch Generated Data,” *engineering.pinterest.com*, September 14, 2015.

[48] Nathan Marz: “ElephantDB,” *slideshare.net*, May 30, 2011.

[49] Jean-Daniel (JD) Cryans: “How-to: Use HBase Bulk Loading, and Why,” *blog.cloudera.com*, September 27, 2013.

[50] Nathan Marz: “How to Beat the CAP Theorem,” *nathanmarz.com*, October 13, 2011.

[51] Molly Bartlett Dishman and Martin Fowler: “Agile Architecture,” at *O’Reilly Software Architecture Conference*, March 2015.

[52] David J. DeWitt and Jim N. Gray: “Parallel Database Systems: The Future of High Performance Database Systems,” *Communications of the ACM*, volume 35, number 6, pages 85–98, June 1992. doi:10.1145/129888.129894

[53] Jay Kreps: “But the multi-tenancy thing is actually really really hard,” tweetstorm, *twitter.com*, October 31, 2014.

[54] Jeffrey Cohen, Brian Dolan, Mark Dunlap, et al.: “MAD Skills: New Analysis Practices for Big Data,” *Proceedings of the VLDB Endowment*, volume 2, number 2, pages 1481–1492, August 2009. doi:10.14778/1687553.1687576

[55] Ignacio Terrizzano, Peter Schwarz, Mary Roth, and John E. Colino: “Data Wrangling: The Challenging Journey from the Wild to the Lake,” at *7th Biennial Conference on Innovative Data Systems Research (CIDR)*, January 2015.

[56] Paige Roberts: “To Schema on Read or to Schema on Write, That Is the Hadoop Data Lake Question,” *adaptivesystemsinc.com*, July 2, 2015.

[57] Bobby Johnson and Joseph Adler: “The Sushi Principle: Raw Data Is Better,” at *Strata+Hadoop World*, February 2015.

[58] Vinod Kumar Vavilapalli, Arun C. Murthy, Chris Douglas, et al.: “Apache Hadoop YARN: Yet Another Resource Negotiator,” at *4th ACM Symposium on Cloud Computing (SoCC)*, October 2013. doi:10.1145/2523616.2523633

[59] Abhishek Verma, Luis Pedrosa, Madhukar Korupolu, et al.: “Large-Scale Cluster Management at Google with Borg,” at *10th European Conference on Computer Systems (EuroSys)*, April 2015. doi:10.1145/2741948.2741964

[60] Malte Schwarzkopf: “The Evolution of Cluster Scheduler Architectures,” *firmament.io*, March 9, 2016.

[61] Matei Zaharia, Mosharaf Chowdhury, Tathagata Das, et al.: “Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing,” at *9th USENIX Symposium on Networked Systems Design and Implementation (NSDI)*, April 2012.

[62] Holden Karau, Andy Konwinski, Patrick Wendell, and Matei Zaharia: *Learning Spark*. O’Reilly Media, 2015. ISBN: 978-1-449-35904-1

[63] Bikas Saha and Hitesh Shah: “Apache Tez: Accelerating Hadoop Query Processing,” at *Hadoop Summit*, June 2014.

[64] Bikas Saha, Hitesh Shah, Siddharth Seth, et al.: “Apache Tez: A Unifying Framework for Modeling and Building Data Processing Applications,” at *ACM International Conference on Management of Data (SIGMOD)*, June 2015. doi:10.1145/2723372.2742790

[65] Kostas Tzoumas: “Apache Flink: API, Runtime, and Project Roadmap,” *slideshare.net*, January 14, 2015.

[66] Alexander Alexandrov, Rico Bergmann, Stephan Ewen, et al.: “The Stratosphere Platform for Big Data Analytics,” *The VLDB Journal*, volume 23, number 6, pages 939–964, May 2014. doi:10.1007/s00778-014-0357-y

[67] Michael Isard, Mihai Budiu, Yuan Yu, et al.: “Dryad: Distributed Data-Parallel Programs from Sequential Building Blocks,” at *European Conference on Computer Systems (EuroSys)*, March 2007. doi:10.1145/1272996.1273005

[68] Daniel Warneke and Odej Kao: “Nephele: Efficient Parallel Data Processing in the Cloud,” at *2nd Workshop on Many-Task Computing on Grids and Supercomputers (MTAGS)*, November 2009. doi:10.1145/1646468.1646476

[69] Lawrence Page, Sergey Brin, Rajeev Motwani, and Terry Winograd: “The PageRank Citation Ranking: Bringing Order to the Web,” Stanford InfoLab Technical Report 422, 1999.

[70] Leslie G. Valiant: “A Bridging Model for Parallel Computation,” *Communications of the ACM*, volume 33, number 8, pages 103–111, August 1990. doi:10.1145/79173.79181

[71] Stephan Ewen, Kostas Tzoumas, Moritz Kaufmann, and Volker Markl: “Spinning Fast Iterative Data Flows,” *Proceedings of the VLDB Endowment*, volume 5, number 11, pages 1268–1279, July 2012. doi:10.14778/2350229.2350245

[72] Grzegorz Malewicz, Matthew H. Austern, Aart J. C. Bik, et al.: “Pregel: A System for Large-Scale Graph Processing,” at *ACM International Conference on Management of Data (SIGMOD)*, June 2010. doi:10.1145/1807167.1807184

[73] Frank McSherry, Michael Isard, and Derek G. Murray: “Scalability! But at What COST?,” at *15th USENIX Workshop on Hot Topics in Operating Systems (HotOS)*, May 2015.

[74] Ionel Gog, Malte Schwarzkopf, Natacha Crooks, et al.: “Musketeer: All for One, One for All in Data Processing Systems,” at *10th European Conference on Computer Systems (EuroSys)*, April 2015. doi:10.1145/2741948.2741968

[75] Aapo Kyrola, Guy Blelloch, and Carlos Guestrin: “GraphChi: Large-Scale Graph Computation on Just a PC,” at *10th USENIX Symposium on Operating Systems Design and Implementation (OSDI)*, October 2012.

[76] Andrew Lenharth, Donald Nguyen, and Keshav Pingali: “Parallel Graph Analytics,” *Communications of the ACM*, volume 59, number 5, pages 78–87, May 2016. doi:10.1145/2901919

[77] Fabian Hüske: “Peeking into Apache Flink’s Engine Room,” *flink.apache.org*, March 13, 2015.

[78] Mostafa Mokhtar: “Hive 0.14 Cost Based Optimizer (CBO) Technical Overview,” *hortonworks.com*, March 2, 2015.

[79] Michael Armbrust, Reynold S. Xin, Cheng Lian, et al.: “Spark SQL: Relational Data Processing in Spark,” at *ACM International Conference on Management of Data (SIGMOD)*, June 2015. doi:10.1145/2723372.2742797

[80] Daniel Blazevski: “Planting Quadtrees for Apache Flink,” *insightdataengineering.com*, March 25, 2016.

[81] Tom White: “Genome Analysis Toolkit: Now Using Apache Spark for Data Processing,” *blog.cloudera.com*, April 6, 2016.
