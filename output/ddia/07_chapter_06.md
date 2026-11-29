# Chương 6: Phân vùng dữ liệu (Partitioning)

> *"Rõ ràng là chúng ta phải thoát khỏi lối tư duy tuần tự và không được giới hạn các máy tính. Chúng ta phải đưa ra các định nghĩa, thiết lập mức độ ưu tiên và mô tả dữ liệu. Chúng ta phải nêu rõ các mối quan hệ, chứ không phải các thủ tục."*
> — Grace Murray Hopper, *Management and the Computer of the Future* (1962)

Trong Chương 5, chúng ta đã thảo luận về nhân bản dữ liệu (Replication) — tức là việc lưu trữ nhiều bản sao của cùng một dữ liệu trên các nút (node) khác nhau. Đối với những tập dữ liệu rất lớn, hoặc những hệ thống có thông lượng (Throughput) truy vấn rất cao, chỉ nhân bản dữ liệu thôi là chưa đủ: chúng ta cần chia nhỏ dữ liệu thành các phân vùng (partition), một kỹ thuật còn được gọi là phân mảnh cơ sở dữ liệu (Sharding).[^1]

> **Sự nhầm lẫn về thuật ngữ**
>
> Thứ mà chúng ta gọi là *phân vùng (partition)* ở đây được gọi là *shard* trong MongoDB, Elasticsearch và SolrCloud; là *region* trong HBase; là *tablet* trong Bigtable; là *vnode* trong Cassandra và Riak; và là *vBucket* trong Couchbase. Tuy nhiên, *partitioning* (phân vùng) là thuật ngữ phổ biến và lâu đời nhất, nên chúng ta sẽ thống nhất dùng thuật ngữ này.

Thông thường, các phân vùng được định nghĩa sao cho mỗi mẩu dữ liệu (mỗi bản ghi, hàng hoặc tài liệu) chỉ thuộc về **duy nhất một** phân vùng. Có nhiều cách khác nhau để đạt được điều này, và chúng ta sẽ thảo luận sâu trong chương này. Về bản chất, mỗi phân vùng giống như một cơ sở dữ liệu nhỏ độc lập, mặc dù cơ sở dữ liệu tổng thể có thể hỗ trợ các thao tác chạm đến nhiều phân vùng cùng một lúc.

Lý do chính khiến chúng ta muốn phân vùng dữ liệu là khả năng mở rộng (Scalability). Các phân vùng khác nhau có thể được đặt trên các nút khác nhau trong một cụm không dùng chung tài nguyên (shared-nothing cluster — xem phần giới thiệu của Phần II để biết định nghĩa về *shared nothing*). Nhờ đó, một tập dữ liệu lớn có thể được phân tán trên nhiều ổ đĩa, và tải truy vấn có thể được phân tán trên nhiều bộ xử lý. Đối với các truy vấn chỉ thao tác trên một phân vùng duy nhất, mỗi nút có thể độc lập thực thi các truy vấn cho phân vùng của riêng mình, do đó Throughput truy vấn có thể được mở rộng bằng cách thêm nhiều nút hơn. Các truy vấn lớn và phức tạp về mặt lý thuyết cũng có thể được thực thi song song (parallelize) trên nhiều nút, mặc dù việc này trở nên khó khăn hơn đáng kể.

Các cơ sở dữ liệu phân vùng được tiên phong phát triển vào thập niên 1980 bởi các sản phẩm như Teradata và Tandem NonStop SQL [1], và gần đây được tái khám phá bởi các cơ sở dữ liệu NoSQL cùng các kho dữ liệu (data warehouse) dựa trên Hadoop. Một số hệ thống được thiết kế cho khối lượng công việc giao dịch (transactional workloads), số khác dành cho phân tích (analytics — xem mục "Xử lý giao dịch hay Phân tích?" ở trang 90): sự khác biệt này ảnh hưởng đến cách tinh chỉnh hệ thống, nhưng những nguyên lý nền tảng của việc phân vùng thì áp dụng cho cả hai loại tải công việc.

Trong chương này, trước tiên chúng ta sẽ xem xét các cách tiếp cận khác nhau để phân vùng các tập dữ liệu lớn và quan sát cách việc đánh chỉ mục (indexing) dữ liệu tương tác với phân vùng. Sau đó, chúng ta sẽ nói về tái cân bằng (rebalancing), một bước cần thiết nếu bạn muốn thêm hoặc bớt nút trong cụm của mình. Cuối cùng, chúng ta sẽ có cái nhìn tổng quan về cách các cơ sở dữ liệu định tuyến (route) yêu cầu đến đúng phân vùng và thực thi truy vấn.

[^1]: Phân vùng, như được thảo luận trong chương này, là một cách cố tình chia nhỏ một cơ sở dữ liệu lớn thành các cơ sở dữ liệu nhỏ hơn. Nó không liên quan gì đến *phân vùng mạng (network partition / netsplit)*, một loại sự cố trong mạng giữa các nút. Chúng ta sẽ thảo luận về các sự cố như vậy trong Chương 8.

## Phân vùng và Nhân bản dữ liệu

Phân vùng thường được kết hợp với nhân bản dữ liệu để các bản sao của mỗi phân vùng được lưu trữ trên nhiều nút. Điều này có nghĩa là mặc dù mỗi bản ghi chỉ thuộc về duy nhất một phân vùng, nó vẫn có thể được lưu trữ trên nhiều nút khác nhau nhằm đảm bảo khả năng chịu lỗi (Fault Tolerance).

Một nút có thể lưu trữ nhiều hơn một phân vùng. Nếu mô hình nhân bản chính - phụ (leader–follower) được sử dụng, sự kết hợp giữa phân vùng và nhân bản có thể trông giống như Hình 6-1. Mỗi *leader* của một phân vùng được gán cho một nút, và các *follower* của nó được gán cho các nút khác. Mỗi nút có thể là leader cho một số phân vùng và là follower cho các phân vùng khác.

Mọi điều chúng ta đã thảo luận ở Chương 5 về nhân bản cơ sở dữ liệu đều áp dụng tương tự cho việc nhân bản các phân vùng. Việc lựa chọn lược đồ phân vùng hầu như độc lập với việc lựa chọn lược đồ nhân bản, vì vậy để đơn giản, chúng ta sẽ tạm bỏ qua phần nhân bản trong chương này.

> **Sơ đồ minh họa (Hình 6-1):**
> - **Node 1:** Partition 1 (Leader), Partition 2 (Follower), Partition 3 (Follower)
> - **Node 2:** Partition 2 (Leader), Partition 3 (Follower), Partition 4 (Follower)
> - **Node 3:** Partition 1 (Follower), Partition 3 (Leader), Partition 4 (Follower)
> - **Node 4:** Partition 1 (Follower), Partition 2 (Follower), Partition 4 (Leader)
> - Khi ghi vào Partition 4, dữ liệu được ghi vào Leader trên Node 4, sau đó các luồng nhân bản (replication streams) theo từng phân vùng sẽ đồng bộ sang các Follower trên Node 2 và Node 3.
>
![Hình 6-1](images/fig_6_1.png)

> **Hình 6-1.** Kết hợp nhân bản dữ liệu và phân vùng: mỗi nút đóng vai trò leader cho một số phân vùng và follower cho các phân vùng khác.

## Phân vùng dữ liệu Khóa-Giá trị (Key-Value)

Giả sử bạn có một lượng dữ liệu lớn và muốn phân vùng nó. Làm thế nào để quyết định bản ghi nào sẽ lưu trữ trên nút nào?

Mục tiêu của chúng ta khi phân vùng là phân tán đều dữ liệu và tải truy vấn trên các nút. Nếu mọi nút đều gánh một phần công bằng, thì — về mặt lý thuyết — 10 nút sẽ có thể xử lý lượng dữ liệu gấp 10 lần và Throughput đọc/ghi gấp 10 lần so với một nút đơn lẻ (tạm bỏ qua nhân bản).

Nếu việc phân vùng không đồng đều, khiến một số phân vùng chứa nhiều dữ liệu hoặc phải nhận nhiều truy vấn hơn các phân vùng khác, chúng ta gọi đó là tình trạng *lệch tải (skewed)*. Sự hiện diện của lệch tải (skew) làm giảm đáng kể hiệu quả của việc phân vùng. Trong trường hợp cực đoan, toàn bộ tải có thể đổ dồn vào một phân vùng duy nhất, khiến 9 trên 10 nút ngồi nhàn rỗi và nút thắt cổ chai của bạn chính là nút bận rộn duy nhất đó. Một phân vùng có tải cao bất thường được gọi là *điểm nóng (hot spot)*.

Cách tiếp cận đơn giản nhất để tránh các hot spot là gán các bản ghi cho các nút một cách ngẫu nhiên. Cách đó sẽ phân tán dữ liệu khá đều trên các nút, nhưng nó có một nhược điểm lớn: khi bạn cố gắng đọc một mục cụ thể, bạn không có cách nào biết được nó đang nằm trên nút nào, vì vậy bạn phải truy vấn tất cả các nút song song.

Chúng ta có thể làm tốt hơn thế. Hãy tạm giả sử rằng bạn có một mô hình dữ liệu khóa-giá trị (key-value) đơn giản, trong đó bạn luôn truy cập một bản ghi thông qua khóa chính (primary key) của nó. Ví dụ, trong một bộ bách khoa toàn thư bằng giấy kiểu cũ, bạn tra cứu một mục từ theo tiêu đề của nó; vì tất cả các mục được sắp xếp theo thứ tự bảng chữ cái của tiêu đề, bạn có thể nhanh chóng tìm thấy mục mình cần.

### Phân vùng theo Dải khóa (Key Range Partitioning)

Một cách phân vùng là gán một dải khóa liên tục (từ một giá trị nhỏ nhất đến một giá trị lớn nhất) cho mỗi phân vùng, giống như các tập của một bộ bách khoa toàn thư bằng giấy (Hình 6-2). Nếu biết ranh giới giữa các dải, bạn có thể dễ dàng xác định phân vùng nào chứa một khóa cho trước. Nếu bạn cũng biết phân vùng nào được gán cho nút nào, bạn có thể gửi yêu cầu trực tiếp đến nút thích hợp (hoặc, trong trường hợp bộ bách khoa toàn thư, lấy đúng cuốn sách trên kệ).

> **Minh họa dải khóa của các tập bách khoa toàn thư (Hình 6-2):**
> 1. `A-ak — Bayes` | 2. `Bayeu — Ceanothus` | 3. `Ceara — Deluc` | 4. `Delusion — Frenssen` | 5. `Freon — Holderlin` | 6. `Holderness — Krasnoje` | 7. `Krasnokamsk — Menadra` | 8. `Menage — Ottawa` | 9. `Otter — Rethimnon` | 10. `Reti — Solovets` | 11. `Solovyov — Truck` | 12. `Trudeau — Zywiec`
>
![Hình 6-2](images/fig_6_2.png)

> **Hình 6-2.** Một bộ bách khoa toàn thư bản in được phân vùng theo dải khóa.

Các dải khóa không nhất thiết phải có khoảng cách đều nhau, bởi vì dữ liệu của bạn có thể không được phân bố đều. Ví dụ, trong Hình 6-2, tập 1 chứa các từ bắt đầu bằng A và B, nhưng tập 12 chứa các từ bắt đầu bằng T, U, V, X, Y và Z. Nếu chỉ chia đơn thuần mỗi tập hai chữ cái trong bảng chữ cái thì một số tập sẽ dày hơn nhiều so với các tập khác. Để phân tán dữ liệu đồng đều, ranh giới các phân vùng cần thích ứng với dữ liệu. Các ranh giới phân vùng có thể được quản trị viên chọn thủ công, hoặc cơ sở dữ liệu có thể tự động lựa chọn (chúng ta sẽ thảo luận chi tiết hơn về việc chọn ranh giới phân vùng trong mục "Tái cân bằng phân vùng"). Chiến lược phân vùng này được sử dụng bởi Bigtable, phiên bản mã nguồn mở tương đương của nó là HBase [2, 3], RethinkDB, và MongoDB trước phiên bản 2.4 [4].

Bên trong mỗi phân vùng, chúng ta có thể giữ các khóa theo thứ tự đã sắp xếp (xem mục "SSTables và LSM-Trees" ở trang 76). Điều này mang lại lợi thế là các thao tác quét theo dải (range scan) rất dễ dàng, và bạn có thể coi khóa như một chỉ mục ghép (concatenated index) để lấy nhiều bản ghi liên quan trong cùng một truy vấn (xem mục "Chỉ mục nhiều cột" ở trang 87). Ví dụ, hãy xét một ứng dụng lưu trữ dữ liệu từ một mạng lưới cảm biến, trong đó khóa là dấu thời gian (timestamp) của phép đo (`năm-tháng-ngày-giờ-phút-giây`). Quét theo dải rất hữu ích trong trường hợp này, vì chúng cho phép bạn dễ dàng lấy, chẳng hạn, tất cả các chỉ số đo được trong một tháng cụ thể.

Tuy nhiên, nhược điểm của phân vùng theo dải khóa là một số mẫu truy cập (access pattern) nhất định có thể dẫn đến hot spot. Nếu khóa là một timestamp, thì các phân vùng sẽ tương ứng với các khoảng thời gian — ví dụ, mỗi ngày một phân vùng. Thật không may, vì chúng ta ghi dữ liệu từ các cảm biến vào cơ sở dữ liệu ngay khi phép đo xảy ra, tất cả các lượt ghi đều đổ dồn vào cùng một phân vùng (phân vùng của ngày hôm nay), khiến phân vùng đó bị quá tải lượt ghi trong khi các phân vùng khác ngồi nhàn rỗi [5].

Để tránh vấn đề này trong cơ sở dữ liệu cảm biến, bạn cần sử dụng một thứ khác ngoài timestamp làm thành phần đầu tiên của khóa. Ví dụ, bạn có thể thêm tên cảm biến làm tiền tố trước mỗi timestamp để việc phân vùng diễn ra trước tiên theo tên cảm biến và sau đó mới theo thời gian. Giả sử bạn có nhiều cảm biến hoạt động cùng lúc, tải ghi sẽ được phân tán đều hơn trên các phân vùng. Lúc này, khi muốn lấy giá trị của nhiều cảm biến trong một khoảng thời gian, bạn cần thực hiện một truy vấn dải riêng biệt cho mỗi tên cảm biến.

### Phân vùng theo Hàm băm của khóa (Hash Partitioning)

Vì nguy cơ lệch tải và hot spot này, nhiều hệ thống lưu trữ dữ liệu phân tán sử dụng một hàm băm (hash function) để xác định phân vùng cho một khóa cho trước.

Một hàm băm tốt sẽ biến dữ liệu bị lệch thành phân bố đồng đều. Giả sử bạn có một hàm băm 32-bit nhận đầu vào là một chuỗi. Bất cứ khi nào bạn đưa cho nó một chuỗi mới, nó sẽ trả về một con số có vẻ ngẫu nhiên nằm giữa $0$ và $2^{32} - 1$. Ngay cả khi các chuỗi đầu vào rất giống nhau, giá trị băm của chúng vẫn được phân bố đều trên dải số đó.

Đối với mục đích phân vùng, hàm băm không cần phải mạnh về mặt mật mã học: ví dụ, Cassandra và MongoDB sử dụng MD5, còn Voldemort sử dụng hàm Fowler–Noll–Vo. Nhiều ngôn ngữ lập trình có sẵn các hàm băm đơn giản (vì chúng được dùng cho bảng băm - hash table), nhưng chúng có thể không phù hợp cho việc phân vùng: ví dụ, trong `Object.hashCode()` của Java và `Object#hash` của Ruby, cùng một khóa có thể cho ra giá trị băm khác nhau trên các tiến trình (process) khác nhau [6].

Một khi đã có hàm băm phù hợp cho các khóa, bạn có thể gán cho mỗi phân vùng một dải giá trị băm (thay vì một dải khóa), và mọi khóa có giá trị băm rơi vào dải của phân vùng nào sẽ được lưu trữ trong phân vùng đó. Điều này được minh họa trong Hình 6-3.

> **Minh họa ánh xạ khóa qua hàm băm (Hình 6-3):**
> - `"2014-04-19 17:08:10"` $\rightarrow$ `7,372` (p0)
> - `"2014-04-19 17:08:11"` $\rightarrow$ `18,805` (p2)
> - `"2014-04-19 17:08:12"` $\rightarrow$ `50,537` (p6)
> - `"2014-04-19 17:08:13"` $\rightarrow$ `31,579` (p3)
> - `"2014-04-19 17:08:14"` $\rightarrow$ `62,253` (p7)
> - `"2014-04-19 17:08:15"` $\rightarrow$ `24,510` (p2)
> - Dải giá trị băm (ở đây là 2 byte đầu của mã băm MD5) từ `0` đến `65,535` được chia đều cho các phân vùng `p0`, `p1`, `p2`, `p3`, `p4`, `p5`, `p6`, `p7` (với các mốc `0`, `16,383`, `32,767`, `49,151`, `65,535`).
>
![Hình 6-3](images/fig_6_3.png)

> **Hình 6-3.** Phân vùng theo hàm băm của khóa.

Kỹ thuật này rất hiệu quả trong việc phân phối các khóa một cách công bằng giữa các phân vùng. Ranh giới của các phân vùng có thể được chia đều nhau, hoặc có thể được chọn một cách giả ngẫu nhiên (trong trường hợp đó kỹ thuật này đôi khi được gọi là *băm nhất quán — consistent hashing*).

> **Băm nhất quán (Consistent Hashing)**
>
> Băm nhất quán, như được định nghĩa bởi Karger và cộng sự [7], là một cách phân phối tải đồng đều trên một hệ thống bộ nhớ đệm (Cache) quy mô toàn Internet như một Mạng phân phối nội dung (CDN). Nó sử dụng các ranh giới phân vùng được chọn ngẫu nhiên để tránh nhu cầu về bộ điều khiển trung tâm hoặc sự đồng thuận phân tán (distributed consensus).
>
> Lưu ý rằng chữ *nhất quán (consistent)* ở đây không liên quan gì đến *tính nhất quán của bản sao (replica consistency)* (xem Chương 5) hay *tính nhất quán ACID* (xem Chương 7), mà mô tả một cách tiếp cận cụ thể cho việc tái cân bằng. Như chúng ta sẽ thấy trong mục "Tái cân bằng phân vùng", cách tiếp cận cụ thể này thực tế không hoạt động tốt lắm đối với các cơ sở dữ liệu [8], nên nó hiếm khi được dùng trong thực tế (tài liệu của một số cơ sở dữ liệu vẫn nhắc đến băm nhất quán, nhưng điều đó thường không chính xác). Vì điều này rất dễ gây nhầm lẫn, tốt nhất là nên tránh thuật ngữ *băm nhất quán* và chỉ gọi là *phân vùng theo hàm băm (hash partitioning)*.

Tuy nhiên, thật không may, khi sử dụng hàm băm của khóa để phân vùng, chúng ta đánh mất một thuộc tính tuyệt vời của phân vùng theo dải khóa: khả năng thực hiện các truy vấn dải (range query) hiệu quả. Các khóa vốn nằm liền kề nhau giờ đây bị phân tán khắp tất cả các phân vùng, nên thứ tự sắp xếp của chúng bị mất. Trong MongoDB, nếu bạn bật chế độ Sharding dựa trên hàm băm, bất kỳ truy vấn dải nào cũng phải được gửi đến tất cả các phân vùng [4]. Truy vấn dải trên khóa chính không được hỗ trợ bởi Riak [9], Couchbase [10], hay Voldemort.

Cassandra đạt được một sự dung hòa giữa hai chiến lược phân vùng này [11, 12, 13]. Một bảng trong Cassandra có thể được khai báo với một *khóa chính kết hợp (compound primary key)* bao gồm nhiều cột. Chỉ có phần đầu tiên của khóa đó được băm để xác định phân vùng, nhưng các cột còn lại được dùng như một chỉ mục ghép để sắp xếp dữ liệu trong các SSTable của Cassandra. Do đó, một truy vấn không thể tìm kiếm một dải giá trị trong cột đầu tiên của khóa kết hợp, nhưng nếu nó chỉ định một giá trị cố định cho cột đầu tiên, nó có thể thực hiện quét theo dải một cách hiệu quả trên các cột còn lại của khóa.

Cách tiếp cận chỉ mục ghép này cho phép tạo ra một mô hình dữ liệu thanh lịch cho các mối quan hệ một-nhiều (one-to-many). Ví dụ, trên một trang mạng xã hội, một người dùng có thể đăng nhiều bài cập nhật. Nếu khóa chính cho các bài cập nhật được chọn là `(user_id, update_timestamp)`, thì bạn có thể truy xuất hiệu quả tất cả các bài cập nhật do một người dùng cụ thể thực hiện trong một khoảng thời gian nào đó, được sắp xếp theo timestamp. Những người dùng khác nhau có thể được lưu trữ trên các phân vùng khác nhau, nhưng đối với từng người dùng, các bài cập nhật được lưu theo thứ tự timestamp trên một phân vùng duy nhất.

### Tải công việc bị lệch và Giảm tải cho các Điểm nóng (Hot Spots)

Như đã thảo luận, việc băm một khóa để xác định phân vùng có thể giúp giảm bớt các hot spot. Tuy nhiên, nó không thể loại bỏ hoàn toàn chúng: trong trường hợp cực đoan khi tất cả các lượt đọc và ghi đều nhắm vào cùng một khóa, mọi yêu cầu cuối cùng vẫn bị định tuyến đến cùng một phân vùng.

Loại tải công việc này có lẽ không phổ biến, nhưng không phải là chưa từng nghe thấy: ví dụ, trên một trang mạng xã hội, một người nổi tiếng có hàng triệu người theo dõi có thể gây ra một cơn bão hoạt động khi họ làm điều gì đó [14]. Sự kiện này có thể dẫn đến một lượng lớn lượt ghi vào cùng một khóa (trong đó khóa có thể là ID người dùng của người nổi tiếng đó, hoặc ID của hành động mà mọi người đang bình luận vào). Việc băm khóa không giúp ích gì, vì giá trị băm của hai ID giống hệt nhau thì vẫn giống nhau.

Ngày nay, hầu hết các hệ thống dữ liệu chưa thể tự động bù đắp cho một tải công việc bị lệch nghiêm trọng như vậy, nên trách nhiệm giảm độ lệch thuộc về phía ứng dụng. Ví dụ, nếu một khóa được biết là rất "nóng", một kỹ thuật đơn giản là thêm một số ngẫu nhiên vào đầu hoặc cuối khóa đó. Chỉ cần một số thập phân ngẫu nhiên gồm hai chữ số cũng sẽ chia đều các lượt ghi vào khóa đó sang 100 khóa khác nhau, cho phép các khóa đó được phân tán đến các phân vùng khác nhau.

Tuy nhiên, sau khi đã chia nhỏ lượt ghi sang các khóa khác nhau, bất kỳ lượt đọc nào giờ đây cũng phải làm thêm việc, vì chúng phải đọc dữ liệu từ tất cả 100 khóa và kết hợp lại. Kỹ thuật này cũng đòi hỏi việc theo dõi bổ sung: nó chỉ có ý nghĩa khi gắn số ngẫu nhiên cho một số lượng nhỏ các khóa nóng; đối với đại đa số các khóa có Throughput ghi thấp thì việc này sẽ gây ra chi phí phụ trội (overhead) không cần thiết. Do đó, bạn cũng cần một cách nào đó để theo dõi xem những khóa nào đang bị chia nhỏ.

Có lẽ trong tương lai, các hệ thống dữ liệu sẽ có thể tự động phát hiện và bù đắp cho các tải công việc bị lệch; nhưng hiện tại, bạn cần tự cân nhắc các đánh đổi cho ứng dụng của riêng mình.

## Phân vùng và Chỉ mục thứ cấp (Secondary Indexes)

Các lược đồ phân vùng mà chúng ta đã thảo luận cho đến nay đều dựa trên mô hình dữ liệu khóa-giá trị. Nếu các bản ghi chỉ bao giờ được truy cập thông qua khóa chính của chúng, chúng ta có thể xác định phân vùng từ khóa đó và dùng nó để định tuyến các yêu cầu đọc và ghi đến phân vùng chịu trách nhiệm cho khóa đó.

Tình huống trở nên phức tạp hơn nếu có sự tham gia của *chỉ mục thứ cấp (secondary index)* (xem thêm mục "Các cấu trúc chỉ mục khác" ở trang 85). Một chỉ mục thứ cấp thường không định danh duy nhất một bản ghi mà là một cách để tìm kiếm sự xuất hiện của một giá trị cụ thể: tìm tất cả hành động của người dùng 123, tìm tất cả bài viết chứa từ *hogwash*, tìm tất cả ô tô có màu đỏ, v.v. Chỉ mục thứ cấp là công cụ thiết yếu của các cơ sở dữ liệu quan hệ, và chúng cũng phổ biến trong các cơ sở dữ liệu tài liệu (document database). Nhiều kho lưu trữ khóa-giá trị (như HBase và Voldemort) đã tránh dùng chỉ mục thứ cấp vì độ phức tạp khi triển khai tăng thêm, nhưng một số hệ thống (như Riak) đã bắt đầu bổ sung chúng vì chúng rất hữu ích cho việc mô hình hóa dữ liệu. Và cuối cùng, chỉ mục thứ cấp chính là lý do tồn tại của các máy chủ tìm kiếm như Solr và Elasticsearch.

Vấn đề với các chỉ mục thứ cấp là chúng không ánh xạ gọn gàng vào các phân vùng. Có hai cách tiếp cận chính để phân vùng một cơ sở dữ liệu có chỉ mục thứ cấp: *phân vùng theo tài liệu (document-based partitioning)* và *phân vùng theo từ khóa (term-based partitioning)*.

### Phân vùng chỉ mục thứ cấp theo Tài liệu (Document-Based Partitioning)

Ví dụ, hãy tưởng tượng bạn đang vận hành một trang web bán ô tô cũ (minh họa trong Hình 6-4). Mỗi tin đăng có một ID duy nhất — gọi là *document ID* — và bạn phân vùng cơ sở dữ liệu theo document ID đó (ví dụ: ID từ 0 đến 499 ở phân vùng 0, ID từ 500 đến 999 ở phân vùng 1, v.v.). Bạn muốn cho phép người dùng tìm kiếm ô tô, cho phép họ lọc theo màu sắc (`color`) và hãng xe (`make`), vì vậy bạn cần một chỉ mục thứ cấp trên `color` và `make` (trong cơ sở dữ liệu tài liệu đây sẽ là các trường; trong cơ sở dữ liệu quan hệ đây sẽ là các cột). Nếu bạn đã khai báo chỉ mục, cơ sở dữ liệu có thể tự động thực hiện việc đánh chỉ mục.[^2] Ví dụ, bất cứ khi nào một chiếc xe màu đỏ được thêm vào cơ sở dữ liệu, phân vùng cơ sở dữ liệu sẽ tự động thêm nó vào danh sách document ID cho mục chỉ mục `color:red`.

[^2]: Nếu cơ sở dữ liệu của bạn chỉ hỗ trợ mô hình khóa-giá trị, bạn có thể nảy ra ý định tự triển khai chỉ mục thứ cấp bằng cách tạo một ánh xạ từ giá trị sang document ID trong mã nguồn ứng dụng. Nếu đi theo hướng này, bạn cần hết sức cẩn thận để đảm bảo các chỉ mục của mình luôn nhất quán với dữ liệu gốc. Tranh chấp điều kiện (Race Condition) và các lỗi ghi ngắt quãng (nơi một số thay đổi được lưu nhưng số khác thì không) có thể rất dễ làm dữ liệu bị mất đồng bộ — xem mục "Sự cần thiết của giao dịch đa đối tượng" ở trang 231.

> **Minh họa phân vùng chỉ mục thứ cấp theo tài liệu (Hình 6-4):**
> - **Partition 0:**
>   - *Chỉ mục khóa chính:* `191 -> {color: "red", make: "Honda", location: "Palo Alto"}`, `214 -> {color: "black", make: "Dodge", location: "San Jose"}`, `306 -> {color: "red", make: "Ford", location: "Sunnyvale"}`
>   - *Chỉ mục thứ cấp (phân vùng theo tài liệu):* `color:black -> [214]`, `color:red -> [191, 306]`, `color:yellow -> []`, `make:Dodge -> [214]`, `make:Ford -> [306]`, `make:Honda -> [191]`
> - **Partition 1:**
>   - *Chỉ mục khóa chính:* `515 -> {color: "silver", make: "Ford", location: "Milpitas"}`, `768 -> {color: "red", make: "Volvo", location: "Cupertino"}`, `893 -> {color: "silver", make: "Audi", location: "Santa Clara"}`
>   - *Chỉ mục thứ cấp (phân vùng theo tài liệu):* `color:black -> []`, `color:red -> [768]`, `color:silver -> [515, 893]`, `make:Audi -> [893]`, `make:Ford -> [515]`, `make:Volvo -> [768]`
> - Khi người dùng truy vấn *"Tôi đang tìm một chiếc xe màu đỏ"*, yêu cầu đọc theo kiểu *phân tán/thu thập (scatter/gather)* phải gửi đến cả Partition 0 và Partition 1.
>
![Hình 6-4](images/fig_6_4.png)

> **Hình 6-4.** Phân vùng chỉ mục thứ cấp theo tài liệu.

![Image 2](image_0228_00.jpeg)

Trong cách tiếp cận đánh chỉ mục này, mỗi phân vùng hoàn toàn tách biệt: mỗi phân vùng duy trì các chỉ mục thứ cấp của riêng mình, chỉ bao phủ các tài liệu nằm trong phân vùng đó. Nó không quan tâm dữ liệu nào được lưu trữ ở các phân vùng khác. Bất cứ khi nào bạn cần ghi vào cơ sở dữ liệu — để thêm, xóa hoặc cập nhật một tài liệu — bạn chỉ cần làm việc với phân vùng chứa document ID mà bạn đang ghi. Vì lý do đó, chỉ mục phân vùng theo tài liệu còn được gọi là *chỉ mục cục bộ (local index)* (trái ngược với *chỉ mục toàn cục — global index*, được mô tả trong phần tiếp theo).

Tuy nhiên, việc đọc từ một chỉ mục phân vùng theo tài liệu đòi hỏi sự cẩn trọng: trừ khi bạn đã làm điều gì đó đặc biệt với các document ID, không có lý do gì để tất cả những chiếc xe có cùng một màu sắc hoặc cùng một hãng xe lại nằm trên cùng một phân vùng. Trong Hình 6-4, xe màu đỏ xuất hiện ở cả phân vùng 0 và phân vùng 1. Do đó, nếu muốn tìm kiếm xe màu đỏ, bạn cần gửi truy vấn đến tất cả các phân vùng và kết hợp tất cả kết quả nhận được.

Cách tiếp cận truy vấn một cơ sở dữ liệu phân vùng như vậy đôi khi được gọi là *phân tán/thu thập (scatter/gather)*, và nó có thể khiến các truy vấn đọc trên chỉ mục thứ cấp trở nên khá tốn kém. Ngay cả khi bạn truy vấn các phân vùng song song, scatter/gather vẫn dễ bị *khuếch đại độ trễ đuôi (tail latency amplification)* (xem mục "Phân vị trong thực tế" ở trang 16). Tuy nhiên, nó vẫn được sử dụng rộng rãi: MongoDB, Riak [15], Cassandra [16], Elasticsearch [17], SolrCloud [18] và VoltDB [19] đều sử dụng chỉ mục thứ cấp phân vùng theo tài liệu. Hầu hết các nhà cung cấp cơ sở dữ liệu đều khuyến nghị bạn cấu trúc lược đồ phân vùng sao cho các truy vấn chỉ mục thứ cấp có thể được phục vụ từ một phân vùng duy nhất, nhưng điều đó không phải lúc nào cũng khả thi, đặc biệt là khi bạn sử dụng nhiều chỉ mục thứ cấp trong cùng một truy vấn (chẳng hạn như lọc ô tô theo cả màu sắc và hãng xe cùng một lúc).

### Phân vùng chỉ mục thứ cấp theo Từ khóa (Term-Based Partitioning)

Thay vì mỗi phân vùng có chỉ mục thứ cấp riêng (một local index), chúng ta có thể xây dựng một *chỉ mục toàn cục (global index)* bao phủ dữ liệu trên tất cả các phân vùng. Tuy nhiên, chúng ta không thể chỉ lưu trữ chỉ mục đó trên một nút duy nhất, vì nó rất có thể sẽ trở thành nút thắt cổ chai và làm mất đi mục đích của việc phân vùng. Một global index cũng phải được phân vùng, nhưng nó có thể được phân vùng khác với chỉ mục khóa chính.

![Image 3](image_0229_00.jpeg)

> **Minh họa phân vùng chỉ mục thứ cấp theo từ khóa (Hình 6-5):**
> - **Partition 0:** Lưu chỉ mục khóa chính cho các ID `191`, `214`, `306` và phần chỉ mục thứ cấp (phân vùng theo từ khóa) chứa `color:black -> [214]`, `color:red -> [191, 306, 768]`, `make:Audi -> [893]`, `make:Dodge -> [214]`, `make:Ford -> [306, 515]`.
> - **Partition 1:** Lưu chỉ mục khóa chính cho các ID `515`, `768`, `893` và phần chỉ mục thứ cấp chứa `color:silver -> [515, 893]`, `color:yellow -> []`, `make:Honda -> [191]`, `make:Volvo -> [768]`.
> - Khi người dùng truy vấn *"Tôi đang tìm một chiếc xe màu đỏ"*, yêu cầu chỉ cần truy vấn trực tiếp đến Partition 0 (nơi lưu mục `color:red`).
>
![Hình 6-5](images/fig_6_5.png)

> **Hình 6-5.** Phân vùng chỉ mục thứ cấp theo từ khóa.

Hình 6-5 minh họa cách thức hoạt động của mô hình này: những chiếc xe màu đỏ từ tất cả các phân vùng đều xuất hiện dưới mục `color:red` trong chỉ mục, nhưng chỉ mục được phân vùng sao cho các màu bắt đầu bằng chữ cái từ `a` đến `r` nằm ở phân vùng 0 và các màu bắt đầu bằng `s` đến `z` nằm ở phân vùng 1. Chỉ mục trên hãng xe cũng được phân vùng tương tự (với ranh giới phân vùng nằm giữa `f` và `h`).

Chúng ta gọi loại chỉ mục này là *phân vùng theo từ khóa (term-partitioned)*, bởi vì từ khóa (*term*) mà chúng ta đang tìm kiếm sẽ quyết định phân vùng của chỉ mục. Ở đây, một từ khóa có thể là `color:red`, chẳng hạn. Tên gọi *term* bắt nguồn từ các chỉ mục toàn văn (full-text index — một loại chỉ mục thứ cấp đặc biệt), trong đó các từ khóa là tất cả những từ xuất hiện trong một tài liệu. Như trước đây, chúng ta có thể phân vùng chỉ mục theo chính từ khóa đó, hoặc sử dụng hàm băm của từ khóa. Phân vùng theo chính từ khóa có thể hữu ích cho các phép quét theo dải (ví dụ, trên một thuộc tính số, như giá chào bán của chiếc xe), trong khi phân vùng dựa trên hàm băm của từ khóa giúp phân bố tải đồng đều hơn.

Ưu điểm của chỉ mục toàn cục (phân vùng theo từ khóa) so với chỉ mục phân vùng theo tài liệu là nó có thể giúp các lượt đọc hiệu quả hơn: thay vì phải thực hiện scatter/gather trên tất cả các phân vùng, máy khách (client) chỉ cần gửi yêu cầu đến phân vùng chứa từ khóa mà nó muốn.

Tuy nhiên, nhược điểm của chỉ mục toàn cục là các lượt ghi chậm hơn và phức tạp hơn, bởi vì một lượt ghi vào một tài liệu đơn lẻ giờ đây có thể ảnh hưởng đến nhiều phân vùng của chỉ mục (mỗi từ khóa trong tài liệu có thể nằm trên một phân vùng khác nhau, ở một nút khác nhau). Trong một thế giới lý tưởng, chỉ mục sẽ luôn được cập nhật tức thì, và mọi tài liệu được ghi vào cơ sở dữ liệu sẽ ngay lập tức được phản ánh trong chỉ mục. Thế nhưng, trong một chỉ mục phân vùng theo từ khóa, điều đó sẽ đòi hỏi một giao dịch phân tán (distributed transaction) trên tất cả các phân vùng bị ảnh hưởng bởi lượt ghi, điều mà không phải tất cả các cơ sở dữ liệu đều hỗ trợ (xem Chương 7 và Chương 9).

Trong thực tế, việc cập nhật các chỉ mục thứ cấp toàn cục thường diễn ra *bất đồng bộ (asynchronous)* (tức là nếu bạn đọc chỉ mục ngay sau một lượt ghi, thay đổi bạn vừa thực hiện có thể chưa được phản ánh trong chỉ mục). Ví dụ, Amazon DynamoDB tuyên bố rằng các chỉ mục thứ cấp toàn cục của họ được cập nhật trong vòng một phần nhỏ của giây trong điều kiện bình thường, nhưng có thể gặp độ trễ lan truyền lâu hơn khi xảy ra sự cố trong hạ tầng [20]. Các ứng dụng khác của chỉ mục toàn cục phân vùng theo từ khóa bao gồm tính năng tìm kiếm của Riak [21] và kho dữ liệu Oracle, vốn cho phép bạn lựa chọn giữa đánh chỉ mục cục bộ và toàn cục [22]. Chúng ta sẽ quay lại chủ đề triển khai chỉ mục thứ cấp phân vùng theo từ khóa trong Chương 12.

## Tái cân bằng phân vùng (Rebalancing Partitions)

Theo thời gian, mọi thứ trong một cơ sở dữ liệu đều thay đổi:

- Throughput truy vấn tăng lên, nên bạn muốn thêm CPU để xử lý tải.
- Kích thước tập dữ liệu tăng lên, nên bạn muốn thêm ổ đĩa và RAM để lưu trữ.
- Một máy gặp sự cố, và các máy khác cần tiếp quản trách nhiệm của máy bị hỏng.

Tất cả những thay đổi này đều đòi hỏi dữ liệu và yêu cầu phải được di chuyển từ nút này sang nút khác. Quá trình di chuyển tải từ nút này sang nút khác trong cụm được gọi là *tái cân bằng (rebalancing)*.

Bất kể lược đồ phân vùng nào được sử dụng, quá trình tái cân bằng thường được kỳ vọng đáp ứng một số yêu cầu tối thiểu sau:

- Sau khi tái cân bằng, tải (lưu trữ dữ liệu, yêu cầu đọc và ghi) phải được chia sẻ công bằng giữa các nút trong cụm.
- Trong khi quá trình tái cân bằng đang diễn ra, cơ sở dữ liệu vẫn phải tiếp tục chấp nhận các yêu cầu đọc và ghi.
- Không di chuyển nhiều dữ liệu hơn mức cần thiết giữa các nút, nhằm giúp quá trình tái cân bằng diễn ra nhanh chóng và giảm thiểu tải cho mạng cũng như I/O ổ đĩa.

### Các chiến lược tái cân bằng

Có một vài cách khác nhau để gán các phân vùng cho các nút [23]. Hãy lần lượt thảo luận ngắn gọn từng cách.

#### Cách không nên làm: hash mod N

Khi phân vùng theo hàm băm của một khóa, chúng ta đã nói ở trên (Hình 6-3) rằng tốt nhất là chia các giá trị băm có thể có thành các dải và gán mỗi dải cho một phân vùng (ví dụ: gán khóa cho phân vùng 0 nếu $0 \le \text{hash}(key) < b_0$, cho phân vùng 1 nếu $b_0 \le \text{hash}(key) < b_1$, v.v.).

Có lẽ bạn từng tự hỏi tại sao chúng ta không dùng luôn phép chia lấy dư `mod` (toán tử `%` trong nhiều ngôn ngữ lập trình). Ví dụ, `hash(key) mod 10` sẽ trả về một số từ 0 đến 9 (nếu viết giá trị băm dưới dạng số thập phân, thì kết quả `mod 10` chính là chữ số cuối cùng). Nếu chúng ta có 10 nút, được đánh số từ 0 đến 9, đó có vẻ là một cách dễ dàng để gán mỗi khóa cho một nút.

Vấn đề với cách tiếp cận `mod N` là nếu số lượng nút $N$ thay đổi, hầu hết các khóa sẽ phải di chuyển từ nút này sang nút khác. Ví dụ, giả sử `hash(key) = 123456`. Nếu ban đầu bạn có 10 nút, khóa đó nằm ở nút 6 (vì `123456 mod 10 = 6`). Khi bạn mở rộng lên 11 nút, khóa cần chuyển sang nút 3 (`123456 mod 11 = 3`), và khi bạn mở rộng lên 12 nút, nó lại cần chuyển sang nút 0 (`123456 mod 12 = 0`). Việc di chuyển thường xuyên như vậy khiến quá trình tái cân bằng trở nên cực kỳ tốn kém. Chúng ta cần một cách tiếp cận không di chuyển dữ liệu nhiều hơn mức cần thiết.

#### Số lượng phân vùng cố định

May mắn thay, có một giải pháp khá đơn giản: *tạo ra nhiều phân vùng hơn hẳn số lượng nút*, và gán nhiều phân vùng cho mỗi nút. Ví dụ, một cơ sở dữ liệu chạy trên cụm 10 nút có thể được chia thành 1.000 phân vùng ngay từ đầu sao cho mỗi nút được gán khoảng 100 phân vùng.

Lúc này, nếu một nút mới được thêm vào cụm, nút mới có thể *lấy bớt* một vài phân vùng từ mỗi nút hiện có cho đến khi các phân vùng được phân bố công bằng trở lại. Quá trình này được minh họa trong Hình 6-6. Nếu một nút bị gỡ bỏ khỏi cụm, điều tương tự diễn ra theo chiều ngược lại.

Chỉ toàn bộ phân vùng mới được di chuyển giữa các nút. Số lượng phân vùng không thay đổi, và việc ánh xạ các khóa vào phân vùng cũng không thay đổi. Thứ duy nhất thay đổi là việc gán các phân vùng cho các nút. Sự thay đổi gán ghép này không diễn ra tức thời — việc truyền một lượng lớn dữ liệu qua mạng cần có thời gian — do đó việc gán ghép phân vùng cũ vẫn được sử dụng cho mọi lượt đọc và ghi xảy ra trong lúc quá trình truyền dữ liệu đang tiến hành.

> **Minh họa tái cân bằng với nhiều phân vùng trên mỗi nút (Hình 6-6):**
> - **Trước khi tái cân bằng (4 nút trong cụm):** Node 0, Node 1, Node 2, Node 3 mỗi nút giữ 5 phân vùng (tổng cộng 20 phân vùng).
> - **Sau khi tái cân bằng (5 nút trong cụm):** Mỗi nút (Node 0, Node 1, Node 2, Node 3) chuyển 1 phân vùng của mình sang nút mới Node 4. Kết quả là cả 5 nút đều giữ đúng 4 phân vùng; đa số các phân vùng vẫn ở nguyên trên nút cũ, chỉ một số ít phân vùng được di chuyển sang nút mới.
>
![Hình 6-6](images/fig_6_6.png)

> **Hình 6-6.** Thêm một nút mới vào cụm cơ sở dữ liệu với nhiều phân vùng trên mỗi nút.

Về nguyên tắc, bạn thậm chí có thể tính đến sự chênh lệch phần cứng trong cụm của mình: bằng cách gán nhiều phân vùng hơn cho các nút có cấu hình mạnh hơn, bạn có thể buộc các nút đó gánh một phần tải lớn hơn.

Cách tiếp cận tái cân bằng này được sử dụng trong Riak [15], Elasticsearch [24], Couchbase [10] và Voldemort [25]. Trong cấu hình này, số lượng phân vùng thường được cố định khi cơ sở dữ liệu mới được thiết lập và không thay đổi sau đó. Mặc dù về mặt lý thuyết vẫn có thể tách và gộp phân vùng (xem phần tiếp theo), một số lượng phân vùng cố định đơn giản hơn về mặt vận hành, và vì thế nhiều cơ sở dữ liệu phân vùng cố định chọn không triển khai tính năng tách phân vùng.

Do đó, số lượng phân vùng được cấu hình ngay từ đầu chính là số lượng nút tối đa bạn có thể có, nên bạn cần chọn con số đủ lớn để đáp ứng sự tăng trưởng trong tương lai. Tuy nhiên, mỗi phân vùng cũng có chi phí quản lý phụ trội, nên việc chọn một con số quá cao lại phản tác dụng.

Việc chọn đúng số lượng phân vùng rất khó nếu tổng kích thước tập dữ liệu biến động mạnh (ví dụ, ban đầu nhỏ nhưng có thể phình to hơn nhiều theo thời gian). Vì mỗi phân vùng chứa một tỷ lệ cố định của tổng dữ liệu, kích thước của mỗi phân vùng tăng tỷ lệ thuận với tổng lượng dữ liệu trong cụm. Nếu các phân vùng quá lớn, việc tái cân bằng và phục hồi sau sự cố nút sẽ trở nên tốn kém. Nhưng nếu các phân vùng quá nhỏ, chúng lại gây ra quá nhiều chi phí phụ trội. Hiệu năng tốt nhất đạt được khi kích thước các phân vùng ở mức "vừa vặn", không quá lớn cũng không quá nhỏ — điều rất khó đạt được nếu số lượng phân vùng là cố định trong khi kích thước tập dữ liệu thay đổi.

#### Phân vùng động (Dynamic Partitioning)

Đối với các cơ sở dữ liệu sử dụng phân vùng theo dải khóa (xem mục "Phân vùng theo Dải khóa"), một số lượng phân vùng cố định với ranh giới cố định sẽ rất bất tiện: nếu bạn chọn sai ranh giới, bạn có thể rơi vào tình trạng toàn bộ dữ liệu nằm dồn vào một phân vùng và tất cả các phân vùng khác đều trống rỗng. Việc cấu hình lại ranh giới phân vùng theo cách thủ công sẽ rất tẻ nhạt.

Vì lý do đó, các cơ sở dữ liệu phân vùng theo dải khóa như HBase và RethinkDB tạo phân vùng một cách *động (dynamically)*. Khi một phân vùng phát triển vượt quá một kích thước được cấu hình sẵn (trên HBase, mặc định là 10 GB), nó được tách thành hai phân vùng sao cho khoảng một nửa dữ liệu nằm ở mỗi bên của điểm tách [26]. Ngược lại, nếu nhiều dữ liệu bị xóa và một phân vùng co lại dưới một ngưỡng nào đó, nó có thể được gộp lại với một phân vùng liền kề. Quá trình này tương tự như những gì diễn ra ở tầng trên cùng của một cây B-tree (xem mục "B-Trees" ở trang 79).

Mỗi phân vùng được gán cho một nút, và mỗi nút có thể xử lý nhiều phân vùng, giống như trường hợp số lượng phân vùng cố định. Sau khi một phân vùng lớn được tách ra, một trong hai nửa của nó có thể được chuyển sang nút khác để cân bằng tải. Trong trường hợp của HBase, việc chuyển các tệp phân vùng diễn ra thông qua HDFS, hệ thống tệp phân tán bên dưới [3].

Ưu điểm của phân vùng động là số lượng phân vùng tự thích ứng với tổng dung lượng dữ liệu. Nếu chỉ có một lượng nhỏ dữ liệu, một số lượng nhỏ phân vùng là đủ, nên chi phí phụ trội thấp; nếu có một lượng dữ liệu khổng lồ, kích thước của từng phân vùng riêng lẻ được giới hạn ở một mức tối đa có thể cấu hình được [23].

Tuy nhiên, có một lưu ý là một cơ sở dữ liệu trống ban đầu chỉ bắt đầu với *một phân vùng duy nhất*, vì không có thông tin tiên nghiệm nào về việc nên đặt ranh giới phân vùng ở đâu. Trong lúc tập dữ liệu còn nhỏ — cho đến khi chạm đến điểm mà phân vùng đầu tiên được tách ra — tất cả các lượt ghi đều phải do một nút duy nhất xử lý trong khi các nút khác ngồi nhàn rỗi. Để giảm thiểu vấn đề này, HBase và MongoDB cho phép cấu hình sẵn một tập hợp các phân vùng ban đầu trên một cơ sở dữ liệu trống (gọi là *tách trước — pre-splitting*). Trong trường hợp phân vùng theo dải khóa, việc pre-splitting đòi hỏi bạn phải biết trước phân bố khóa sẽ trông như thế nào [4, 26].

Phân vùng động không chỉ phù hợp với dữ liệu phân vùng theo dải khóa, mà còn có thể áp dụng tốt như nhau cho dữ liệu phân vùng theo hàm băm. Kể từ phiên bản 2.4, MongoDB hỗ trợ cả phân vùng theo dải khóa và phân vùng theo hàm băm, và nó tách phân vùng một cách động trong cả hai trường hợp.

#### Phân vùng tỷ lệ thuận với số nút

Với phân vùng động, số lượng phân vùng tỷ lệ thuận với kích thước tập dữ liệu, vì quá trình tách và gộp giữ cho kích thước của mỗi phân vùng nằm giữa một mức tối thiểu và tối đa cố định. Mặt khác, với số lượng phân vùng cố định, kích thước của mỗi phân vùng tỷ lệ thuận với kích thước tập dữ liệu. Trong cả hai trường hợp này, số lượng phân vùng độc lập với số lượng nút.

Một lựa chọn thứ ba, được sử dụng bởi Cassandra và Ketama, là làm cho số lượng phân vùng *tỷ lệ thuận với số lượng nút* — nói cách khác, có một số lượng phân vùng cố định trên mỗi nút [23, 27, 28]. Trong trường hợp này, kích thước của mỗi phân vùng tăng tỷ lệ thuận với kích thước tập dữ liệu khi số lượng nút giữ nguyên, nhưng khi bạn tăng số lượng nút, các phân vùng lại trở nên nhỏ hơn. Vì dung lượng dữ liệu lớn hơn thường đòi hỏi số lượng nút lớn hơn để lưu trữ, cách tiếp cận này cũng giữ cho kích thước của mỗi phân vùng khá ổn định.

Khi một nút mới gia nhập cụm, nó chọn ngẫu nhiên một số lượng cố định các phân vùng hiện có để tách, rồi chiếm quyền sở hữu một nửa của mỗi phân vùng đã tách đó trong khi để nửa còn lại ở nguyên vị trí cũ. Việc chọn ngẫu nhiên có thể tạo ra các phép tách không đồng đều, nhưng khi tính trung bình trên một số lượng lớn phân vùng (trong Cassandra, mặc định là 256 phân vùng trên mỗi nút), nút mới cuối cùng vẫn nhận được một phần tải công bằng từ các nút hiện có. Cassandra 3.0 đã giới thiệu một thuật toán tái cân bằng thay thế giúp tránh các phép tách không đồng đều [29].

Việc chọn ranh giới phân vùng ngẫu nhiên đòi hỏi phải sử dụng phân vùng dựa trên hàm băm (để các ranh giới có thể được chọn từ dải số do hàm băm tạo ra). Thực tế, cách tiếp cận này tương ứng gần nhất với định nghĩa ban đầu về *băm nhất quán* [7] (xem mục "Băm nhất quán"). Các hàm băm mới hơn có thể đạt được hiệu quả tương tự với chi phí metadata thấp hơn [8].

### Vận hành: Tái cân bằng tự động hay thủ công

Có một câu hỏi quan trọng liên quan đến việc tái cân bằng mà chúng ta đã lướt qua: việc tái cân bằng nên diễn ra tự động hay thủ công?

Có một dải chuyển tiếp giữa *tái cân bằng hoàn toàn tự động* (hệ thống tự động quyết định khi nào cần di chuyển phân vùng từ nút này sang nút khác mà không cần bất kỳ sự can thiệp nào của quản trị viên) và *hoàn toàn thủ công* (việc gán phân vùng cho các nút được cấu hình tường minh bởi quản trị viên, và chỉ thay đổi khi quản trị viên cấu hình lại một cách tường minh). Ví dụ, Couchbase, Riak và Voldemort tự động đề xuất một phương án gán phân vùng, nhưng yêu cầu quản trị viên phải xác nhận (commit) trước khi nó có hiệu lực.

Tái cân bằng hoàn toàn tự động có thể tiện lợi vì tốn ít công sức vận hành hơn cho việc bảo trì thông thường. Tuy nhiên, nó có thể khó lường trước. Tái cân bằng là một thao tác tốn kém, vì nó đòi hỏi định tuyến lại các yêu cầu và di chuyển một lượng lớn dữ liệu từ nút này sang nút khác. Nếu không được thực hiện cẩn thận, quá trình này có thể làm quá tải mạng hoặc các nút và gây hại đến hiệu năng của các yêu cầu khác trong lúc việc tái cân bằng đang diễn ra.

Sự tự động hóa như vậy có thể trở nên nguy hiểm khi kết hợp với cơ chế phát hiện lỗi tự động. Ví dụ, giả sử một nút bị quá tải và tạm thời phản hồi chậm với các yêu cầu. Các nút khác kết luận rằng nút bị quá tải đó đã chết, và tự động tái cân bằng cụm để chuyển tải ra khỏi nó. Việc này tạo thêm tải cho chính nút đang quá tải, các nút khác và hệ thống mạng — làm tình hình tồi tệ hơn và có khả năng gây ra *lỗi dây chuyền (cascading failure)*.

Vì lý do đó, việc có sự tham gia của con người trong vòng lặp tái cân bằng có thể là một điều tốt. Nó chậm hơn so với quy trình hoàn toàn tự động, nhưng có thể giúp ngăn ngừa những bất ngờ trong vận hành.

## Định tuyến yêu cầu (Request Routing)

Đến đây, chúng ta đã phân vùng tập dữ liệu của mình trên nhiều nút chạy trên nhiều máy. Nhưng vẫn còn một câu hỏi bỏ ngỏ: khi một máy khách muốn gửi một yêu cầu, làm thế nào nó biết phải kết nối đến nút nào? Khi các phân vùng được tái cân bằng, việc gán phân vùng cho các nút thay đổi. Cần có thành phần nắm bắt những thay đổi đó để trả lời câu hỏi: nếu tôi muốn đọc hoặc ghi khóa `"foo"`, tôi cần kết nối đến địa chỉ IP và số cổng (port) nào?

Đây là một trường hợp của bài toán tổng quát hơn gọi là *khám phá dịch vụ (service discovery)*, vốn không chỉ giới hạn ở riêng cơ sở dữ liệu. Bất kỳ phần mềm nào có thể truy cập qua mạng đều gặp bài toán này, đặc biệt nếu nó hướng tới tính sẵn sàng cao (chạy ở cấu hình dự phòng trên nhiều máy). Nhiều công ty đã tự viết công cụ khám phá dịch vụ nội bộ, và nhiều công cụ trong số đó đã được phát hành dưới dạng mã nguồn mở [30].

Ở mức độ tổng quát, có một vài cách tiếp cận khác nhau cho bài toán này (minh họa trong Hình 6-7):

1. Cho phép máy khách kết nối đến *bất kỳ nút nào* (ví dụ: thông qua một Bộ cân bằng tải — Load Balancer xoay vòng round-robin). Nếu nút đó tình cờ sở hữu phân vùng mà yêu cầu nhắm tới, nó có thể xử lý yêu cầu trực tiếp; nếu không, nó chuyển tiếp yêu cầu đến nút thích hợp, nhận phản hồi và chuyển lại cho máy khách.
2. Gửi tất cả yêu cầu từ máy khách đến một *tầng định tuyến (routing tier)* trước, tầng này sẽ xác định nút nào nên xử lý mỗi yêu cầu và chuyển tiếp tương ứng. Tầng định tuyến này bản thân nó không xử lý bất kỳ yêu cầu dữ liệu nào; nó chỉ đóng vai trò như một Load Balancer có nhận thức về phân vùng (partition-aware load balancer).
3. Yêu cầu máy khách phải *nhận thức được việc phân vùng* và cách gán các phân vùng cho các nút. Trong trường hợp này, một máy khách có thể kết nối trực tiếp đến nút thích hợp mà không cần bất kỳ trung gian nào.

Trong cả ba trường hợp, vấn đề cốt lõi là: thành phần đưa ra quyết định định tuyến (có thể là một trong các nút, tầng định tuyến, hoặc chính máy khách) làm thế nào để biết được các thay đổi trong việc gán phân vùng cho các nút?

> **Minh họa ba cách định tuyến yêu cầu (Hình 6-7):**
> 1. Máy khách chọn ngẫu nhiên `node 0` để gọi `get "foo"` $\rightarrow$ `node 0` chuyển tiếp sang `node 2` (vì `"foo"` nằm trên `node 2`).
> 2. Máy khách gửi `get "foo"` đến tầng định tuyến (routing tier) $\rightarrow$ tầng định tuyến chuyển đến `node 2`.
> 3. Máy khách kết nối trực tiếp đến `node 2` để gọi `get "foo"`.
> *(Trong cả 3 mô hình, thành phần định tuyến đều nắm giữ tri thức về việc phân vùng nào được gán cho nút nào.)*
>
![Hình 6-7](images/fig_6_7.png)

> **Hình 6-7.** Ba cách khác nhau để định tuyến một yêu cầu đến đúng nút.

Đây là một bài toán đầy thách thức, bởi vì điều quan trọng là tất cả các bên tham gia phải đồng thuận — nếu không, các yêu cầu sẽ bị gửi đến nhầm nút và không được xử lý chính xác. Có những giao thức để đạt được sự đồng thuận trong một hệ thống phân tán, nhưng chúng rất khó để triển khai chính xác (xem Chương 9).

Nhiều hệ thống dữ liệu phân tán dựa vào một dịch vụ điều phối riêng biệt như ZooKeeper để theo dõi metadata của cụm này, như minh họa trong Hình 6-8. Mỗi nút tự đăng ký mình vào ZooKeeper, và ZooKeeper duy trì ánh xạ có thẩm quyền cao nhất từ các phân vùng sang các nút. Các thành phần khác, chẳng hạn như tầng định tuyến hoặc máy khách có nhận thức về phân vùng, có thể đăng ký theo dõi (subscribe) thông tin này trong ZooKeeper. Bất cứ khi nào một phân vùng thay đổi quyền sở hữu, hoặc một nút được thêm vào hay gỡ bỏ, ZooKeeper sẽ thông báo cho tầng định tuyến để nó cập nhật thông tin định tuyến của mình.

> **Minh họa dùng ZooKeeper theo dõi phân vùng (Hình 6-8):**
> - **ZooKeeper** lưu bảng ánh xạ toàn cụm, ví dụ: `A-ak — Bayes` (`partition 0` $\rightarrow$ `node 0`, `10.20.30.100`), `Bayeu — Ceanothus` (`partition 1` $\rightarrow$ `node 1`, `10.20.30.101`), `Ceara — Deluc` (`partition 2` $\rightarrow$ `node 2`, `10.20.30.102`), ..., đến `Trudeau — Zywiec` (`partition 11` $\rightarrow$ `node 2`, `10.20.30.102`).
> - Các nút (`node 0`, `node 1`, `node 2`) đăng ký với ZooKeeper; tầng định tuyến nhận cập nhật từ ZooKeeper để định tuyến yêu cầu `get "Danube"` của máy khách đến đúng nút.
>
![Hình 6-8](images/fig_6_8.png)

> **Hình 6-8.** Sử dụng ZooKeeper để theo dõi việc gán phân vùng cho các nút.

Ví dụ, hệ thống Espresso của LinkedIn sử dụng Helix [31] để quản lý cụm (bản thân Helix lại dựa trên ZooKeeper), triển khai một tầng định tuyến như Hình 6-8. HBase, SolrCloud và Kafka cũng sử dụng ZooKeeper để theo dõi việc gán phân vùng. MongoDB có kiến trúc tương tự, nhưng nó dựa vào trình triển khai máy chủ cấu hình (config server) riêng của mình và các daemon `mongos` làm tầng định tuyến.

Cassandra và Riak chọn một cách tiếp cận khác: chúng sử dụng một *giao thức lan truyền (gossip protocol)* giữa các nút để phổ biến bất kỳ thay đổi nào về trạng thái cụm. Yêu cầu có thể được gửi đến bất kỳ nút nào, và nút đó sẽ chuyển tiếp chúng đến nút thích hợp cho phân vùng được yêu cầu (cách tiếp cận 1 trong Hình 6-7). Mô hình này đặt nhiều sự phức tạp hơn vào các nút cơ sở dữ liệu nhưng tránh được sự phụ thuộc vào một dịch vụ điều phối bên ngoài như ZooKeeper.

Couchbase không tự động tái cân bằng, điều này giúp đơn giản hóa thiết kế. Thông thường nó được cấu hình với một tầng định tuyến gọi là `moxi`, thành phần này học về các thay đổi định tuyến từ các nút trong cụm [32].

Khi sử dụng tầng định tuyến hoặc khi gửi yêu cầu đến một nút ngẫu nhiên, máy khách vẫn cần tìm địa chỉ IP để kết nối. Những địa chỉ này không thay đổi nhanh như việc gán phân vùng cho các nút, nên việc sử dụng Hệ thống phân giải tên miền (DNS) cho mục đích này thường là đủ.

## Thực thi truy vấn song song (Parallel Query Execution)

Cho đến nay, chúng ta mới tập trung vào các truy vấn rất đơn giản chỉ đọc hoặc ghi một khóa duy nhất (cộng thêm các truy vấn scatter/gather trong trường hợp chỉ mục thứ cấp phân vùng theo tài liệu). Đây là mức độ truy cập được hỗ trợ bởi hầu hết các hệ thống lưu trữ dữ liệu phân tán NoSQL.

Tuy nhiên, các sản phẩm cơ sở dữ liệu quan hệ *xử lý song song hàng loạt (massively parallel processing — MPP)*, thường được sử dụng cho mục đích phân tích, tinh vi hơn nhiều về các loại truy vấn mà chúng hỗ trợ. Một truy vấn kho dữ liệu điển hình chứa nhiều thao tác kết nối bảng (`join`), lọc (`filtering`), gom nhóm (`grouping`) và tổng hợp (`aggregation`). Bộ tối ưu hóa truy vấn MPP sẽ chia nhỏ truy vấn phức tạp này thành một số giai đoạn thực thi và phân vùng, nhiều trong số đó có thể được thực thi song song trên các nút khác nhau của cụm cơ sở dữ liệu. Các truy vấn liên quan đến việc quét qua những phần lớn của tập dữ liệu đặc biệt được hưởng lợi từ việc thực thi song song như vậy.

Việc thực thi song song nhanh chóng các truy vấn kho dữ liệu là một chủ đề chuyên sâu, và do tầm quan trọng thương mại của lĩnh vực phân tích dữ liệu, nó nhận được rất nhiều sự quan tâm từ giới doanh nghiệp. Chúng ta sẽ thảo luận một số kỹ thuật thực thi truy vấn song song trong Chương 10. Để có cái nhìn tổng quan chi tiết hơn về các kỹ thuật được sử dụng trong cơ sở dữ liệu song song, vui lòng xem các tài liệu tham khảo [1, 33].

## Tổng kết

Trong chương này, chúng ta đã khám phá các cách khác nhau để phân vùng một tập dữ liệu lớn thành các tập con nhỏ hơn. Việc phân vùng là cần thiết khi bạn có quá nhiều dữ liệu đến mức việc lưu trữ và xử lý trên một máy đơn lẻ không còn khả thi nữa.

Mục tiêu của việc phân vùng là phân tán đều dữ liệu và tải truy vấn trên nhiều máy, tránh các *điểm nóng* (những nút có tải cao bất thường). Điều này đòi hỏi phải chọn một lược đồ phân vùng phù hợp với dữ liệu của bạn, và tái cân bằng các phân vùng khi các nút được thêm vào hoặc gỡ bỏ khỏi cụm.

Chúng ta đã thảo luận về hai cách tiếp cận chính để phân vùng:

- *Phân vùng theo dải khóa*, trong đó các khóa được sắp xếp, và một phân vùng sở hữu tất cả các khóa từ một giá trị nhỏ nhất đến một giá trị lớn nhất nào đó. Việc sắp xếp mang lại lợi thế là có thể thực hiện các truy vấn dải hiệu quả, nhưng tiềm ẩn nguy cơ tạo ra điểm nóng nếu ứng dụng thường xuyên truy cập các khóa nằm gần nhau theo thứ tự sắp xếp. Trong cách tiếp cận này, các phân vùng thường được tái cân bằng một cách động bằng cách tách dải thành hai dải con khi một phân vùng trở nên quá lớn.
- *Phân vùng theo hàm băm*, trong đó một hàm băm được áp dụng cho mỗi khóa, và một phân vùng sở hữu một dải giá trị băm. Phương pháp này phá hủy thứ tự của các khóa, khiến các truy vấn dải trở nên kém hiệu quả, nhưng có thể phân phối tải đồng đều hơn. Khi phân vùng theo hàm băm, thông thường người ta tạo trước một số lượng phân vùng cố định, gán nhiều phân vùng cho mỗi nút, và di chuyển toàn bộ phân vùng từ nút này sang nút khác khi thêm hoặc bớt nút. Phân vùng động cũng có thể được sử dụng.

Các cách tiếp cận lai cũng khả thi, ví dụ với một khóa kết hợp: sử dụng một phần của khóa để xác định phân vùng và một phần khác cho thứ tự sắp xếp.

Chúng ta cũng đã thảo luận về sự tương tác giữa phân vùng và chỉ mục thứ cấp. Một chỉ mục thứ cấp cũng cần được phân vùng, và có hai phương pháp:

- *Chỉ mục phân vùng theo tài liệu (chỉ mục cục bộ)*, trong đó các chỉ mục thứ cấp được lưu trữ trong cùng phân vùng với khóa chính và giá trị. Điều này có nghĩa là chỉ một phân vùng duy nhất cần được cập nhật khi ghi, nhưng một lượt đọc chỉ mục thứ cấp đòi hỏi phải thực hiện scatter/gather trên tất cả các phân vùng.
- *Chỉ mục phân vùng theo từ khóa (chỉ mục toàn cục)*, trong đó các chỉ mục thứ cấp được phân vùng riêng biệt, sử dụng chính các giá trị được đánh chỉ mục. Một mục trong chỉ mục thứ cấp có thể bao gồm các bản ghi từ tất cả các phân vùng của khóa chính. Khi một tài liệu được ghi, nhiều phân vùng của chỉ mục thứ cấp cần được cập nhật; tuy nhiên, một lượt đọc có thể được phục vụ từ một phân vùng duy nhất.

Cuối cùng, chúng ta đã thảo luận các kỹ thuật định tuyến truy vấn đến đúng phân vùng, trải dài từ cân bằng tải đơn giản có nhận thức về phân vùng cho đến các công cụ thực thi truy vấn song song tinh vi.

Theo thiết kế, mỗi phân vùng hoạt động gần như độc lập — đó là điều cho phép một cơ sở dữ liệu phân vùng mở rộng quy mô ra nhiều máy. Tuy nhiên, các thao tác cần ghi vào nhiều phân vùng có thể khó suy luận: ví dụ, điều gì xảy ra nếu lượt ghi vào một phân vùng thành công, nhưng ở phân vùng khác lại thất bại? Chúng ta sẽ giải quyết câu hỏi đó trong các chương tiếp theo.

## Tài liệu tham khảo

[1] David J. DeWitt và Jim N. Gray: “Parallel Database Systems: The Future of High Performance Database Systems,” *Communications of the ACM*, tập 35, số 6, trang 85–98, tháng 6/1992. doi:10.1145/129888.129894

[2] Lars George: “HBase vs. BigTable Comparison,” *larsgeorge.com*, tháng 11/2009.

[3] “The Apache HBase Reference Guide,” Apache Software Foundation, *hbase.apache.org*, 2014.

[4] MongoDB, Inc.: “New Hash-Based Sharding Feature in MongoDB 2.4,” *blog.mongodb.org*, 10/04/2013.

[5] Ikai Lan: “App Engine Datastore Tip: Monotonically Increasing Values Are Bad,” *ikaisays.com*, 25/01/2011.

[6] Martin Kleppmann: “Java’s hashCode Is Not Safe for Distributed Systems,” *martin.kleppmann.com*, 18/06/2012.

[7] David Karger, Eric Lehman, Tom Leighton, và cộng sự: “Consistent Hashing and Random Trees: Distributed Caching Protocols for Relieving Hot Spots on the World Wide Web,” tại *29th Annual ACM Symposium on Theory of Computing (STOC)*, trang 654–663, 1997. doi:10.1145/258533.258660

[8] John Lamping và Eric Veach: “A Fast, Minimal Memory, Consistent Hash Algorithm,” *arxiv.org*, tháng 6/2014.

[9] Eric Redmond: “A Little Riak Book,” Phiên bản 1.4.0, Basho Technologies, tháng 9/2013.

[10] “Couchbase 2.5 Administrator Guide,” Couchbase, Inc., 2014.

[11] Avinash Lakshman và Prashant Malik: “Cassandra — A Decentralized Structured Storage System,” tại *3rd ACM SIGOPS International Workshop on Large Scale Distributed Systems and Middleware (LADIS)*, tháng 10/2009.

[12] Jonathan Ellis: “Facebook’s Cassandra Paper, Annotated and Compared to Apache Cassandra 2.0,” *datastax.com*, 12/09/2013.

[13] “Introduction to Cassandra Query Language,” DataStax, Inc., 2014.

[14] Samuel Axon: “3% of Twitter’s Servers Dedicated to Justin Bieber,” *mashable.com*, 07/09/2010.

[15] “Riak 1.4.8 Docs,” Basho Technologies, Inc., 2014.

[16] Richard Low: “The Sweet Spot for Cassandra Secondary Indexing,” *wentnet.com*, 21/10/2013.

[17] Zachary Tong: “Customizing Your Document Routing,” *elasticsearch.org*, 03/06/2013.

[18] “Apache Solr Reference Guide,” Apache Software Foundation, 2014.

[19] Andrew Pavlo: “H-Store Frequently Asked Questions,” *hstore.cs.brown.edu*, tháng 10/2013.

[20] “Amazon DynamoDB Developer Guide,” Amazon Web Services, Inc., 2014.

[21] Rusty Klophaus: “Difference Between 2I and Search,” email gửi danh sách thư riak-users, *lists.basho.com*, 25/10/2011.

[22] Donald K. Burleson: “Object Partitioning in Oracle,” *dba-oracle.com*, 08/11/2000.

[23] Eric Evans: “Rethinking Topology in Cassandra,” tại *ApacheCon Europe*, tháng 11/2012.

[24] Rafał Kuć: “Reroute API Explained,” *elasticsearchserverbook.com*, 30/09/2013.

[25] “Project Voldemort Documentation,” *project-voldemort.com*.

[26] Enis Soztutar: “Apache HBase Region Splitting and Merging,” *hortonworks.com*, 01/02/2013.

[27] Brandon Williams: “Virtual Nodes in Cassandra 1.2,” *datastax.com*, 04/12/2012.

[28] Richard Jones: “libketama: Consistent Hashing Library for Memcached Clients,” *metabrew.com*, 10/04/2007.

[29] Branimir Lambov: “New Token Allocation Algorithm in Cassandra 3.0,” *datastax.com*, 28/01/2016.

[30] Jason Wilder: “Open-Source Service Discovery,” *jasonwilder.com*, tháng 2/2014.

[31] Kishore Gopalakrishna, Shi Lu, Zhen Zhang, và cộng sự: “Untangling Cluster Management with Helix,” tại *ACM Symposium on Cloud Computing (SoCC)*, tháng 10/2012. doi:10.1145/2391229.2391248

[32] “Moxi 1.8 Manual,” Couchbase, Inc., 2014.

[33] Shivnath Babu và Herodotos Herodotou: “Massively Parallel Databases and MapReduce Systems,” *Foundations and Trends in Databases*, tập 5, số 1, trang 1–104, tháng 11/2013. doi:10.1561/1900000036
