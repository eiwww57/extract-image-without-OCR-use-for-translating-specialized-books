# Chương 9: Tính nhất quán và Đồng thuận

> "Thà sống mà sai còn hơn đúng mà chết?"
> — Jay Kreps, *A Few Notes on Kafka and Jepsen* (2013)

Như đã thảo luận ở Chương 8, có rất nhiều thứ có thể gặp trục trặc trong các hệ thống phân tán. Cách đơn giản nhất để xử lý những lỗi như vậy là mặc kệ toàn bộ dịch vụ bị sập và hiển thị thông báo lỗi cho người dùng. Nếu giải pháp đó không thể chấp nhận được, chúng ta cần tìm cách chịu lỗi — tức là giữ cho dịch vụ hoạt động chính xác ngay cả khi một số thành phần bên trong gặp sự cố.

Trong chương này, chúng ta sẽ bàn về một số ví dụ về thuật toán và giao thức để xây dựng các hệ thống phân tán có khả năng chịu lỗi (fault tolerance). Chúng ta sẽ giả định rằng mọi vấn đề từ Chương 8 đều có thể xảy ra: các gói tin (packet) có thể bị mất, bị đảo thứ tự, bị trùng lặp hoặc bị trễ tùy ý trên mạng; đồng hồ chỉ mang tính xấp xỉ ở mức tốt nhất; và các nút mạng (node) có thể bị tạm dừng (ví dụ: do quá trình thu gom rác - garbage collection) hoặc sập bất cứ lúc nào.

Cách tốt nhất để xây dựng các hệ thống có khả năng chịu lỗi là tìm ra một số lớp trừu tượng đa năng với các đảm bảo hữu ích, triển khai chúng một lần, rồi để các ứng dụng dựa vào những đảm bảo đó. Đây cũng chính là cách tiếp cận mà chúng ta đã sử dụng với giao dịch (transaction) trong Chương 7: bằng cách sử dụng giao dịch, ứng dụng có thể giả vờ như không có sự cố sập hệ thống (tính nguyên tử - atomicity), không có ai khác đang truy cập đồng thời vào cơ sở dữ liệu (tính cô lập - isolation), và các thiết bị lưu trữ hoàn toàn đáng tin cậy (tính bền vững - durability). Mặc dù các sự cố sập, tranh chấp điều kiện (race condition) và hỏng hóc ổ đĩa vẫn xảy ra, lớp trừu tượng giao dịch sẽ che giấu những vấn đề đó để ứng dụng không cần phải bận tâm đến chúng.

Bây giờ chúng ta sẽ tiếp tục đi theo hướng tương tự và tìm kiếm các lớp trừu tượng cho phép ứng dụng bỏ qua một số vấn đề của hệ thống phân tán. Chẳng hạn, một trong những lớp trừu tượng quan trọng nhất đối với hệ thống phân tán là **đồng thuận (consensus)**: tức là làm sao để tất cả các nút cùng nhất trí về một điều gì đó. Như chúng ta sẽ thấy trong chương này, việc đạt được đồng thuận một cách đáng tin cậy bất chấp các lỗi mạng và sự cố tiến trình là một bài toán khó đến bất ngờ.

Một khi bạn đã có một bản triển khai đồng thuận, các ứng dụng có thể sử dụng nó cho nhiều mục đích khác nhau. Ví dụ, giả sử bạn có một cơ sở dữ liệu sử dụng cơ chế nhân bản dữ liệu (replication) đơn leader (single-leader replication). Nếu leader chết và bạn cần chuyển đổi dự phòng (failover) sang một nút khác, các nút cơ sở dữ liệu còn lại có thể sử dụng đồng thuận để bầu ra một leader mới. Như đã thảo luận trong mục "Xử lý sự cố mất nút" (Handling Node Outages) ở trang 156, điều quan trọng là chỉ có duy nhất một leader và tất cả các nút đều phải nhất trí xem ai là leader. Nếu có hai nút cùng tin rằng mình là leader, tình huống đó được gọi là *chia rẽ nhận thức (split brain)* và nó thường dẫn đến mất dữ liệu. Các bản triển khai đồng thuận chuẩn xác sẽ giúp tránh được những vấn đề như vậy.

Phần sau của chương này, trong mục "Giao dịch phân tán và Đồng thuận" (trang 352), chúng ta sẽ xem xét các thuật toán giải quyết bài toán đồng thuận và những vấn đề liên quan. Nhưng trước tiên, chúng ta cần khám phá phạm vi các đảm bảo và lớp trừu tượng có thể được cung cấp trong một hệ thống phân tán. Chúng ta cần hiểu rõ giới hạn của những gì có thể và không thể làm được: trong một số tình huống, hệ thống có thể chịu lỗi và tiếp tục hoạt động; trong những tình huống khác, điều đó là bất khả thi. Giới hạn của những gì khả thi và bất khả thi đã được nghiên cứu chuyên sâu, cả trong các chứng minh lý thuyết lẫn trong các bản triển khai thực tế. Chúng ta sẽ có một cái nhìn tổng quan về những giới hạn nền tảng đó trong chương này.

Các nhà nghiên cứu trong lĩnh vực hệ thống phân tán đã nghiên cứu những chủ đề này suốt nhiều thập kỷ, nên lượng tài liệu là vô cùng đồ sộ — chúng ta chỉ có thể chạm tới bề nổi. Trong cuốn sách này, chúng ta không có đủ không gian để đi sâu vào chi tiết các mô hình hình thức và chứng minh toán học, vì vậy chúng ta sẽ bám sát các trực giác phi hình thức. Danh sách tài liệu tham khảo sẽ cung cấp rất nhiều kiến thức chuyên sâu bổ sung nếu bạn quan tâm.

## Các đảm bảo về tính nhất quán (Consistency Guarantees)

Trong mục "Các vấn đề với độ trễ nhân bản" (Problems with Replication Lag) ở trang 161, chúng ta đã xem xét một số vấn đề về thời gian xảy ra trong một cơ sở dữ liệu được nhân bản. Nếu bạn nhìn vào hai nút cơ sở dữ liệu tại cùng một thời điểm, bạn rất có thể sẽ thấy dữ liệu khác nhau trên hai nút đó, bởi vì các yêu cầu ghi (write request) đến các nút khác nhau vào những thời điểm khác nhau. Những sự bất nhất quán này xảy ra bất kể cơ sở dữ liệu sử dụng phương pháp nhân bản nào (đơn leader, đa leader hay không có leader).

Hầu hết các cơ sở dữ liệu được nhân bản đều cung cấp ít nhất là **tính nhất quán cuối cùng (eventual consistency)**, nghĩa là nếu bạn ngừng ghi vào cơ sở dữ liệu và chờ một khoảng thời gian không xác định, thì cuối cùng mọi yêu cầu đọc (read request) sẽ trả về cùng một giá trị [1]. Nói cách khác, sự bất nhất quán chỉ là tạm thời và nó sẽ tự giải quyết theo thời gian (giả sử rằng mọi lỗi trên mạng cũng được sửa chữa sau đó). Một tên gọi chính xác hơn cho tính nhất quán cuối cùng có thể là *sự hội tụ (convergence)*, vì chúng ta kỳ vọng tất cả các bản sao (replica) cuối cùng sẽ hội tụ về cùng một giá trị [2].

Tuy nhiên, đây là một đảm bảo rất yếu — nó không nói gì về việc *khi nào* các bản sao sẽ hội tụ. Trước thời điểm hội tụ, các thao tác đọc có thể trả về bất cứ thứ gì hoặc không trả về gì cả [1]. Ví dụ, nếu bạn ghi một giá trị rồi đọc lại ngay lập tức, không có gì đảm bảo rằng bạn sẽ thấy giá trị mình vừa ghi, vì yêu cầu đọc có thể được định tuyến đến một bản sao khác (xem mục "Đọc dữ liệu do chính mình ghi" - Reading Your Own Writes ở trang 162).

Tính nhất quán cuối cùng gây khó khăn cho các nhà phát triển ứng dụng vì nó quá khác biệt so với hành vi của các biến trong một chương trình đơn luồng thông thường. Nếu bạn gán một giá trị cho một biến rồi đọc nó ngay sau đó, bạn không đời nào kỳ vọng đọc lại được giá trị cũ, hoặc thao tác đọc bị thất bại. Thoạt nhìn, một cơ sở dữ liệu trông giống như một biến mà bạn có thể đọc và ghi, nhưng thực tế nó có ngữ nghĩa phức tạp hơn nhiều [3]. Khi làm việc với một cơ sở dữ liệu chỉ cung cấp các đảm bảo yếu, bạn cần luôn ý thức được những hạn chế của nó và không vô tình giả định quá nhiều. Các lỗi thường rất tinh vi và khó phát hiện bằng kiểm thử, bởi vì ứng dụng có thể hoạt động tốt trong phần lớn thời gian. Các trường hợp biên của tính nhất quán cuối cùng chỉ bộc lộ rõ khi có lỗi trong hệ thống (ví dụ: gián đoạn mạng) hoặc khi mức độ xử lý đồng thời (concurrency) cao.

Trong chương này, chúng ta sẽ khám phá các **mô hình nhất quán (consistency model)** mạnh hơn mà các hệ thống dữ liệu có thể lựa chọn cung cấp. Chúng không miễn phí: các hệ thống có đảm bảo mạnh hơn có thể có hiệu năng kém hơn hoặc khả năng chịu lỗi thấp hơn so với các hệ thống có đảm bảo yếu hơn. Tuy nhiên, các đảm bảo mạnh hơn lại rất hấp dẫn vì chúng dễ sử dụng đúng cách hơn. Một khi bạn đã thấy một vài mô hình nhất quán khác nhau, bạn sẽ ở vị thế tốt hơn để quyết định xem mô hình nào phù hợp nhất với nhu cầu của mình.

Có một số điểm tương đồng giữa các mô hình nhất quán phân tán và hệ thống phân cấp các mức độ cô lập giao dịch (transaction isolation levels) mà chúng ta đã thảo luận trước đây [4, 5] (xem mục "Các mức độ cô lập yếu" - Weak Isolation Levels ở trang 233). Nhưng dù có một số phần giao thoa, chúng phần lớn là hai mối quan tâm độc lập: cô lập giao dịch chủ yếu nhằm tránh các Race Condition do các giao dịch thực thi đồng thời gây ra, trong khi tính nhất quán phân tán chủ yếu nói về việc điều phối trạng thái của các bản sao khi đối mặt với độ trễ và sự cố.

Chương này bao quát một phạm vi rộng các chủ đề, nhưng như chúng ta sẽ thấy, các lĩnh vực này thực chất liên kết chặt chẽ với nhau:

- Chúng ta sẽ bắt đầu bằng việc xem xét một trong những mô hình nhất quán mạnh nhất được sử dụng phổ biến, đó là **tính tuyến tính hóa (linearizability)**, và phân tích ưu nhược điểm của nó.
- Sau đó, chúng ta sẽ xem xét vấn đề sắp xếp thứ tự các sự kiện trong một hệ thống phân tán (mục "Các đảm bảo về thứ tự" ở trang 339), đặc biệt là xung quanh quan hệ nhân quả (causality) và thứ tự toàn phần (total ordering).
- Trong phần thứ ba (mục "Giao dịch phân tán và Đồng thuận" ở trang 352), chúng ta sẽ khám phá cách cam kết nguyên tử (atomically commit) một giao dịch phân tán, điều này cuối cùng sẽ dẫn chúng ta tới các giải pháp cho bài toán đồng thuận.

## Tính tuyến tính hóa (Linearizability)

Trong một cơ sở dữ liệu nhất quán cuối cùng, nếu bạn hỏi hai bản sao khác nhau cùng một câu hỏi vào cùng một thời điểm, bạn có thể nhận được hai câu trả lời khác nhau. Điều đó thật dễ gây nhầm lẫn. Chẳng phải sẽ đơn giản hơn nhiều nếu cơ sở dữ liệu có thể tạo ra ảo giác rằng *chỉ có duy nhất một bản sao* (tức là chỉ có một bản copy duy nhất của dữ liệu) sao? Khi đó, mọi client đều có cùng một góc nhìn về dữ liệu, và bạn sẽ không phải lo lắng về độ trễ nhân bản (replication lag).

Đây chính là ý tưởng đằng sau **tính tuyến tính hóa (linearizability)** [6] (còn được gọi là *tính nhất quán nguyên tử (atomic consistency)* [7], *tính nhất quán mạnh (strong consistency)*, *tính nhất quán tức thời (immediate consistency)*, hoặc *tính nhất quán bên ngoài (external consistency)* [8]). Định nghĩa chính xác của tính tuyến tính hóa khá tinh tế, và chúng ta sẽ khám phá nó trong phần còn lại của mục này. Nhưng ý tưởng cơ bản là làm cho một hệ thống trông như thể chỉ có một bản sao duy nhất của dữ liệu và mọi thao tác trên đó đều mang tính nguyên tử (atomic). Với đảm bảo này, dù thực tế có thể có nhiều bản sao, ứng dụng vẫn không cần phải bận tâm về chúng.

Trong một hệ thống tuyến tính hóa, ngay khi một client hoàn tất thành công một thao tác ghi, tất cả các client đọc từ cơ sở dữ liệu đều phải thấy được giá trị vừa ghi đó. Duy trì ảo giác về một bản sao duy nhất của dữ liệu đồng nghĩa với việc đảm bảo rằng giá trị đọc được là giá trị mới nhất, cập nhật nhất, chứ không đến từ một bộ nhớ đệm (cache) hay bản sao đã cũ. Nói cách khác, tính tuyến tính hóa là một **đảm bảo về tính cập nhật (recency guarantee)**. Để làm rõ ý tưởng này, hãy xem một ví dụ về một hệ thống *không* tuyến tính hóa.

> `insert into final_scores (player1, score, player2, score2) values('Germany', 1, 'Argentina', 0)`
>
> - Trọng tài -> Leader: `insert...` -> Follower 1, Follower 2
> - Alice -> Leader: `select * from final_scores` -> "Này, Đức vừa vô địch World Cup rồi!"
> - Bob -> Follower 2: `select * from final_scores` -> "Thật hả? Trang web vẫn báo hai đội đang đá mà."
>
![Hình 9-1](images/fig_9_1.png)

> **Hình 9-1.** Hệ thống này không có tính tuyến tính hóa, khiến các cổ động viên bóng đá bị bối rối.

Hình 9-1 minh họa một ví dụ về trang web thể thao không có tính tuyến tính hóa [9]. Alice và Bob đang ngồi trong cùng một căn phòng, cả hai cùng kiểm tra điện thoại để xem kết quả trận chung kết FIFA World Cup 2014. Ngay sau khi tỷ số chung cuộc được công bố, Alice tải lại trang, thấy tên đội vô địch được công bố, và hào hứng kể cho Bob nghe. Bob bán tín bán nghi nhấn tải lại trên điện thoại của mình, nhưng yêu cầu của anh lại đi tới một bản sao cơ sở dữ liệu bị trễ, nên điện thoại của anh vẫn hiển thị trận đấu đang diễn ra.

Nếu Alice và Bob nhấn tải lại vào cùng một thời điểm, sẽ ít gây ngạc nhiên hơn nếu họ nhận được hai kết quả truy vấn khác nhau, bởi vì họ không biết chính xác thời điểm nào yêu cầu của mỗi người được máy chủ xử lý. Tuy nhiên, Bob biết chắc chắn rằng anh đã nhấn nút tải lại (khởi tạo truy vấn của mình) *sau khi* nghe Alice reo lên tỷ số chung cuộc, và do đó anh kỳ vọng kết quả truy vấn của mình ít nhất phải mới bằng kết quả của Alice. Việc truy vấn của anh trả về một kết quả cũ là một sự vi phạm tính tuyến tính hóa.

### Điều gì tạo nên một hệ thống tuyến tính hóa?

Ý tưởng cơ bản đằng sau tính tuyến tính hóa rất đơn giản: làm cho hệ thống trông như thể chỉ có một bản sao duy nhất của dữ liệu. Tuy nhiên, để chốt lại chính xác điều đó có nghĩa là gì thực sự đòi hỏi sự cẩn trọng. Để hiểu rõ hơn về tính tuyến tính hóa, hãy xem xét thêm một số ví dụ.

Hình 9-2 cho thấy ba client đang đọc và ghi đồng thời cùng một khóa `x` trong một cơ sở dữ liệu tuyến tính hóa. Trong tài liệu về hệ thống phân tán, `x` được gọi là một **thanh ghi (register)** — trên thực tế, nó có thể là một khóa trong kho lưu trữ khóa-giá trị (key-value store), một hàng trong cơ sở dữ liệu quan hệ, hoặc một tài liệu (document) trong cơ sở dữ liệu tài liệu.

> - `Client A`: `| read(x) => 0 |` ---------- `| read(x) => 0 hoặc 1 |` ---------- `| read(x) => 1 |`
> - `Client B`: ------------- `| read(x) => 0 hoặc 1 |` ---------- `| read(x) => 0 hoặc 1 |`
> - `Client C`: -------- `| write(x, 1) => ok |` ----------------
>
![Hình 9-2](images/fig_9_2.png)

> **Hình 9-2.** Nếu một yêu cầu đọc diễn ra đồng thời với một yêu cầu ghi, nó có thể trả về giá trị cũ hoặc giá trị mới.

Để đơn giản, Hình 9-2 chỉ hiển thị các yêu cầu từ góc nhìn của client, không hiển thị các chi tiết bên trong cơ sở dữ liệu. Mỗi thanh ngang là một yêu cầu do client thực hiện, trong đó điểm đầu của thanh là thời điểm yêu cầu được gửi đi, và điểm cuối của thanh là thời điểm client nhận được phản hồi. Do độ trễ mạng biến thiên, một client không biết chính xác khi nào cơ sở dữ liệu đã xử lý yêu cầu của mình — nó chỉ biết rằng việc đó chắc chắn đã xảy ra vào một thời điểm nào đó nằm giữa lúc client gửi yêu cầu và lúc nhận được phản hồi.[^1]

[^1]: Một chi tiết tinh tế của sơ đồ này là nó giả định sự tồn tại của một đồng hồ toàn cục (global clock), được biểu diễn bởi trục nằm ngang. Mặc dù các hệ thống thực tế thường không có đồng hồ chính xác (xem mục "Đồng hồ không đáng tin cậy" - Unreliable Clocks ở trang 287), giả định này vẫn ổn: nhằm mục đích phân tích một thuật toán phân tán, chúng ta có thể giả vờ rằng một đồng hồ toàn cục chính xác có tồn tại, miễn là bản thân thuật toán không truy cập vào nó [47]. Thay vào đó, thuật toán chỉ có thể thấy một giá trị xấp xỉ méo mó của thời gian thực, được tạo ra bởi bộ dao động thạch anh và NTP.

Trong ví dụ này, thanh ghi có hai loại thao tác:

- `read(x) => v` nghĩa là client yêu cầu đọc giá trị của thanh ghi `x`, và cơ sở dữ liệu trả về giá trị `v`.
- `write(x, v) => r` nghĩa là client yêu cầu đặt thanh ghi `x` thành giá trị `v`, và cơ sở dữ liệu trả về phản hồi `r` (có thể là `ok` hoặc `error`).

Trong Hình 9-2, giá trị ban đầu của `x` là `0`, và client C thực hiện một yêu cầu ghi để đặt nó thành `1`. Trong khi việc này đang diễn ra, client A và B liên tục thăm dò (poll) cơ sở dữ liệu để đọc giá trị mới nhất. Những phản hồi khả dĩ nào mà A và B có thể nhận được cho các yêu cầu đọc của họ?

- Thao tác đọc đầu tiên của client A hoàn tất *trước khi* thao tác ghi bắt đầu, vì vậy nó chắc chắn phải trả về giá trị cũ `0`.
- Thao tác đọc cuối cùng của client A bắt đầu *sau khi* thao tác ghi đã hoàn tất, vì vậy nó chắc chắn phải trả về giá trị mới `1` nếu cơ sở dữ liệu có tính tuyến tính hóa: chúng ta biết rằng thao tác ghi chắc chắn đã được xử lý vào một thời điểm nào đó giữa lúc bắt đầu và kết thúc của thao tác ghi, và thao tác đọc chắc chắn đã được xử lý vào một thời điểm nào đó giữa lúc bắt đầu và kết thúc của thao tác đọc. Nếu thao tác đọc bắt đầu sau khi thao tác ghi kết thúc, thì thao tác đọc chắc chắn phải được xử lý sau thao tác ghi, và do đó nó phải thấy giá trị mới đã được ghi.
- Bất kỳ thao tác đọc nào có thời gian chồng lấn với thao tác ghi đều có thể trả về `0` hoặc `1`, bởi vì chúng ta không biết liệu thao tác ghi đã có hiệu lực tại thời điểm thao tác đọc được xử lý hay chưa. Các thao tác này diễn ra *đồng thời (concurrent)* với thao tác ghi.[^2]

[^2]: Một thanh ghi mà trong đó các thao tác đọc có thể trả về giá trị cũ hoặc giá trị mới nếu chúng diễn ra đồng thời với một thao tác ghi được gọi là *thanh ghi thông thường (regular register)* [7, 25].

Tuy nhiên, chừng đó vẫn chưa đủ để mô tả đầy đủ tính tuyến tính hóa: nếu các thao tác đọc diễn ra đồng thời với một thao tác ghi có thể trả về giá trị cũ hoặc giá trị mới, thì các bên đọc có thể thấy một giá trị nhảy qua nhảy lại giữa giá trị cũ và giá trị mới nhiều lần trong khi một thao tác ghi đang diễn ra. Đó không phải là điều chúng ta kỳ vọng ở một hệ thống mô phỏng "một bản sao duy nhất của dữ liệu".

Để làm cho hệ thống trở nên tuyến tính hóa, chúng ta cần thêm một ràng buộc nữa, được minh họa trong Hình 9-3.

> - `Client A`: `| read(x) => 0 |` ---------- `| read(x) => 1 |` ---------- `| read(x) => 1 |`
> - `Client B`: ------------- `| read(x) => 0 |` ---(phụ thuộc thời gian từ read của A)--> `| read(x) => 1 |`
> - `Client C`: -------- `| write(x, 1) => ok |` ----------------
>
![Hình 9-3](images/fig_9_3.png)

> **Hình 9-3.** Sau khi bất kỳ một thao tác đọc nào đã trả về giá trị mới, mọi thao tác đọc tiếp theo (trên cùng một client hoặc các client khác) cũng phải trả về giá trị mới.

Trong một hệ thống tuyến tính hóa, chúng ta hình dung rằng phải có một thời điểm nào đó (nằm giữa lúc bắt đầu và kết thúc của thao tác ghi) mà tại đó giá trị của `x` chuyển đổi một cách nguyên tử từ `0` sang `1`. Do đó, nếu một thao tác đọc của một client trả về giá trị mới `1`, mọi thao tác đọc tiếp theo sau đó cũng phải trả về giá trị mới, ngay cả khi thao tác ghi vẫn chưa hoàn tất. Sự phụ thuộc về thời gian này được minh họa bằng một mũi tên trong Hình 9-3. Client A là người đầu tiên đọc được giá trị mới `1`. Ngay sau khi thao tác đọc của A trả về kết quả, B bắt đầu một thao tác đọc mới. Vì thao tác đọc của B diễn ra hoàn toàn sau thao tác đọc của A, nó cũng phải trả về `1`, mặc dù thao tác ghi của C vẫn đang tiếp diễn. (Tình huống này giống hệt như với Alice và Bob trong Hình 9-1: sau khi Alice đã đọc được giá trị mới, Bob cũng kỳ vọng đọc được giá trị mới.)

Chúng ta có thể tinh chỉnh thêm biểu đồ thời gian này để hình dung mỗi thao tác có hiệu lực một cách nguyên tử tại một điểm thời gian cụ thể. Một ví dụ phức tạp hơn được trình bày trong Hình 9-4 [10]. Trong Hình 9-4, chúng ta thêm một loại thao tác thứ ba bên cạnh đọc và ghi:

- `cas(x, v_old, v_new) => r` nghĩa là client yêu cầu một thao tác *so sánh-và-đặt (compare-and-set)* nguyên tử (xem mục "Compare-and-set" ở trang 245). Nếu giá trị hiện tại của thanh ghi `x` bằng `v_old`, nó sẽ được đặt một cách nguyên tử thành `v_new`. Nếu `x != v_old` thì thao tác phải giữ nguyên thanh ghi không đổi và trả về lỗi. `r` là phản hồi của cơ sở dữ liệu (`ok` hoặc `error`).

Mỗi thao tác trong Hình 9-4 được đánh dấu bằng một vạch thẳng đứng (bên trong thanh của mỗi thao tác) tại thời điểm mà chúng ta cho rằng thao tác đó đã được thực thi. Các điểm đánh dấu đó được nối lại với nhau theo một thứ tự tuần tự, và kết quả phải là một chuỗi các thao tác đọc và ghi hợp lệ đối với một thanh ghi (mỗi thao tác đọc phải trả về giá trị được thiết lập bởi thao tác ghi gần nhất). Yêu cầu của tính tuyến tính hóa là các đường nối các điểm đánh dấu thao tác luôn phải đi *tiến về phía trước theo thời gian* (từ trái sang phải), không bao giờ đi lùi lại. Yêu cầu này đảm bảo tính cập nhật mà chúng ta đã thảo luận trước đó: một khi một giá trị mới đã được ghi hoặc được đọc, tất cả các thao tác đọc tiếp theo đều thấy giá trị đã được ghi đó, cho đến khi nó bị ghi đè lần nữa.

> - `Client A`: `| write(x, 1) => ok |` -------------------- `| read(x) => 4 |`
> - `Client B`: `| read(x) => 1 |` --- `| cas(x, 1, 2) => ok |` --- `[ read(x) => 2 ]` (không tuyến tính hóa)
> - `Client C`: -------- `| read(x) => 1 |` --- `| read(x) => 2 |` --- `| cas(x, 2, 4) => ok |`
> - `Client D`: `| write(x, 0) => ok |` -------------- `| cas(x, 0, 3) => error |`
> - Trạng thái Database: `x=0` -> `x=1` -> `read` -> `read` -> `x=2` -> `read` -> `x=4` -> `read` -> `read`
>
![Hình 9-4](images/fig_9_4.png)

> **Hình 9-4.** Trực quan hóa các thời điểm mà tại đó các thao tác đọc và ghi dường như đã có hiệu lực. Thao tác đọc cuối cùng của B không có tính tuyến tính hóa.

Có một số chi tiết thú vị cần lưu ý trong Hình 9-4:

- Đầu tiên client B gửi yêu cầu đọc `x`, sau đó client D gửi yêu cầu đặt `x` thành `0`, rồi client A gửi yêu cầu đặt `x` thành `1`. Tuy nhiên, giá trị trả về cho thao tác đọc của B lại là `1` (giá trị do A ghi). Điều này hoàn toàn bình thường: nó có nghĩa là cơ sở dữ liệu đã xử lý thao tác ghi của D trước, rồi đến thao tác ghi của A, và cuối cùng là thao tác đọc của B. Mặc dù đây không phải là thứ tự mà các yêu cầu được gửi đi, nhưng nó là một thứ tự chấp nhận được, vì ba yêu cầu này diễn ra đồng thời. Có thể yêu cầu đọc của B đã bị trễ nhẹ trên mạng, nên nó chỉ đến cơ sở dữ liệu sau hai thao tác ghi kia.
- Thao tác đọc của client B trả về `1` *trước khi* client A nhận được phản hồi từ cơ sở dữ liệu báo rằng việc ghi giá trị `1` đã thành công. Điều này cũng bình thường: nó không có nghĩa là giá trị được đọc trước khi được ghi, mà chỉ có nghĩa là phản hồi `ok` từ cơ sở dữ liệu gửi về cho client A đã bị trễ nhẹ trên mạng.
- Mô hình này không giả định bất kỳ sự cô lập giao dịch nào: một client khác có thể thay đổi giá trị bất cứ lúc nào. Ví dụ, C ban đầu đọc được `1` và sau đó đọc được `2`, vì giá trị đã bị B thay đổi giữa hai lần đọc. Một thao tác `cas` nguyên tử có thể được sử dụng để kiểm tra xem giá trị có bị thay đổi đồng thời bởi một client khác hay không: các yêu cầu `cas` của B và C thành công, nhưng yêu cầu `cas` của D thất bại (tới lúc cơ sở dữ liệu xử lý nó, giá trị của `x` không còn là `0` nữa).
- Thao tác đọc cuối cùng của client B (trong thanh tô đậm) *không* có tính tuyến tính hóa. Thao tác này diễn ra đồng thời với thao tác ghi `cas` của C, vốn cập nhật `x` từ `2` lên `4`. Nếu không có các yêu cầu khác, việc thao tác đọc của B trả về `2` sẽ là bình thường. Tuy nhiên, client A đã đọc được giá trị mới `4` trước khi thao tác đọc của B bắt đầu, nên B không được phép đọc một giá trị cũ hơn A. Một lần nữa, đây chính là tình huống của Alice và Bob trong Hình 9-1.

Đó là trực giác đằng sau tính tuyến tính hóa; định nghĩa hình thức [6] mô tả nó một cách chính xác hơn. Có thể kiểm tra xem hành vi của một hệ thống có tuyến tính hóa hay không (mặc dù tốn kém về mặt tính toán) bằng cách ghi lại thời điểm của tất cả các yêu cầu và phản hồi, rồi kiểm tra xem liệu chúng có thể được sắp xếp thành một thứ tự tuần tự hợp lệ hay không [11].

### Tính tuyến tính hóa (Linearizability) so với Tính tuần tự hóa (Serializability)

Tính tuyến tính hóa rất dễ bị nhầm lẫn với **tính tuần tự hóa (serializability)** (xem mục "Tính tuần tự hóa" - Serializability ở trang 251), vì cả hai từ dường như đều có nghĩa đại loại là "có thể sắp xếp theo một thứ tự tuần tự". Tuy nhiên, chúng là hai đảm bảo khá khác nhau, và điều quan trọng là phải phân biệt rõ giữa chúng:

- **Tính tuần tự hóa (Serializability):** Tính tuần tự hóa là một thuộc tính cô lập của các giao dịch, trong đó mỗi giao dịch có thể đọc và ghi nhiều đối tượng (hàng, tài liệu, bản ghi) — xem mục "Các thao tác đơn đối tượng và đa đối tượng" (Single-Object and Multi-Object Operations) ở trang 228. Nó đảm bảo rằng các giao dịch hoạt động giống như thể chúng đã được thực thi theo *một thứ tự nối tiếp nào đó* (mỗi giao dịch chạy đến khi hoàn tất trước khi giao dịch tiếp theo bắt đầu). Thứ tự nối tiếp đó có thể khác với thứ tự thực tế mà các giao dịch đã chạy [12].
- **Tính tuyến tính hóa (Linearizability):** Tính tuyến tính hóa là một đảm bảo về tính cập nhật trên các thao tác đọc và ghi của một thanh ghi (một đối tượng đơn lẻ). Nó không gộp các thao tác lại với nhau thành giao dịch, nên nó không ngăn chặn được các vấn đề như *lệch ghi (write skew)* (xem mục "Lệch ghi và Bóng ma" - Write Skew and Phantoms ở trang 246), trừ khi bạn áp dụng các biện pháp bổ sung như hiện thực hóa xung đột (materializing conflicts, xem trang 251).

Một cơ sở dữ liệu có thể cung cấp cả tính tuần tự hóa và tính tuyến tính hóa, và sự kết hợp này được gọi là **tính tuần tự hóa nghiêm ngặt (strict serializability)** hoặc **tính tuần tự hóa một bản sao mạnh (strong one-copy serializability / strong-1SR)** [4, 13]. Các bản triển khai tính tuần tự hóa dựa trên khóa hai pha (two-phase locking - 2PL, xem trang 257) hoặc thực thi nối tiếp thực sự (actual serial execution, xem trang 252) thường có tính tuyến tính hóa.

Tuy nhiên, cô lập ảnh chụp nhanh tuần tự hóa (serializable snapshot isolation - SSI, xem trang 261) lại *không* có tính tuyến tính hóa: theo thiết kế, nó thực hiện các thao tác đọc từ một ảnh chụp nhanh nhất quán (consistent snapshot), để tránh tranh chấp khóa giữa bên đọc và bên ghi. Toàn bộ mục đích của một ảnh chụp nhanh nhất quán là nó không bao gồm các thao tác ghi mới hơn ảnh chụp nhanh đó, và do vậy các thao tác đọc từ ảnh chụp nhanh không có tính tuyến tính hóa.

### Sự phụ thuộc vào tính tuyến tính hóa

Trong những hoàn cảnh nào thì tính tuyến tính hóa trở nên hữu ích? Việc xem tỷ số chung kết của một trận đấu thể thao có lẽ là một ví dụ hơi tầm phào: một kết quả bị chậm vài giây khó có thể gây ra thiệt hại thực sự nào trong tình huống này. Tuy nhiên, có một vài lĩnh vực mà tính tuyến tính hóa là yêu cầu quan trọng để làm cho hệ thống hoạt động chính xác.

#### Khóa (Locking) và bầu chọn leader

Một hệ thống sử dụng cơ chế nhân bản đơn leader cần đảm bảo rằng thực sự chỉ có một leader, chứ không phải nhiều leader (split brain). Một cách để bầu chọn leader là sử dụng khóa (lock): mỗi nút khi khởi động đều cố gắng giành lấy khóa, và nút nào thành công sẽ trở thành leader [14]. Bất kể khóa này được triển khai như thế nào, nó *bắt buộc phải* có tính tuyến tính hóa: tất cả các nút phải nhất trí nút nào đang sở hữu khóa; nếu không thì khóa đó vô dụng.

Các dịch vụ điều phối như Apache ZooKeeper [15] và etcd [16] thường được dùng để triển khai khóa phân tán và bầu chọn leader. Chúng sử dụng các thuật toán đồng thuận để triển khai các thao tác tuyến tính hóa theo cách có khả năng chịu lỗi (chúng ta sẽ thảo luận về các thuật toán như vậy ở phần sau của chương này, trong mục "Đồng thuận chịu lỗi" ở trang 364). Vẫn còn nhiều chi tiết tinh tế để triển khai khóa và bầu chọn leader một cách chính xác (chẳng hạn như vấn đề hàng rào bảo vệ - fencing trong mục "Leader và Khóa" ở trang 301), và các thư viện như Apache Curator [17] hỗ trợ bằng cách cung cấp các công thức cấp cao hơn trên nền ZooKeeper. Tuy nhiên, một dịch vụ lưu trữ tuyến tính hóa vẫn là nền tảng cơ bản cho các tác vụ điều phối này.

Khóa phân tán cũng được sử dụng ở mức độ chi tiết hơn nhiều trong một số cơ sở dữ liệu phân tán, chẳng hạn như Oracle Real Application Clusters (RAC) [18]. RAC sử dụng một khóa cho mỗi trang đĩa (disk page), với nhiều nút cùng chia sẻ quyền truy cập vào cùng một hệ thống lưu trữ đĩa. Vì các khóa tuyến tính hóa này nằm trên đường găng (critical path) của quá trình thực thi giao dịch, các bản triển khai RAC thường có một mạng kết nối cụm chuyên dụng để giao tiếp giữa các nút cơ sở dữ liệu.

#### Các ràng buộc và đảm bảo tính duy nhất (Uniqueness guarantees)

Các ràng buộc tính duy nhất rất phổ biến trong cơ sở dữ liệu: ví dụ, một tên người dùng (username) hoặc địa chỉ email phải định danh duy nhất cho một người dùng, và trong một dịch vụ lưu trữ tệp thì không thể có hai tệp có cùng đường dẫn và tên tệp. Nếu bạn muốn thực thi ràng buộc này ngay khi dữ liệu được ghi (sao cho nếu hai người cùng lúc cố gắng tạo một người dùng hoặc một tệp có cùng tên, một trong hai người sẽ nhận được lỗi), bạn cần tính tuyến tính hóa.[^3]

[^3]: Nói một cách chặt chẽ, ZooKeeper và etcd cung cấp các thao tác ghi tuyến tính hóa, nhưng các thao tác đọc có thể bị cũ, vì theo mặc định chúng có thể được phục vụ bởi bất kỳ bản sao nào. Bạn có thể tùy chọn yêu cầu một thao tác đọc tuyến tính hóa: etcd gọi đây là *đọc theo đa số (quorum read)* [16], còn trong ZooKeeper bạn cần gọi `sync()` trước khi đọc [15]; xem mục "Triển khai lưu trữ tuyến tính hóa bằng phát sóng thứ tự toàn phần" ở trang 350.

Tình huống này thực chất tương tự như một cái khóa: khi một người dùng đăng ký dịch vụ của bạn, bạn có thể coi như họ đang giành lấy một "khóa" trên tên người dùng mà họ đã chọn. Thao tác này cũng rất giống với một thao tác compare-and-set nguyên tử, đặt tên người dùng thành ID của người dùng đã chiếm giữ nó, với điều kiện tên người dùng đó chưa bị ai lấy trước đó.

Những vấn đề tương tự cũng nảy sinh nếu bạn muốn đảm bảo rằng số dư tài khoản ngân hàng không bao giờ bị âm, hoặc bạn không bán nhiều mặt hàng hơn số lượng đang có trong kho, hoặc hai người không cùng lúc đặt chung một chỗ ngồi trên chuyến bay hay trong rạp hát. Tất cả những ràng buộc này đều đòi hỏi phải có một giá trị cập nhật duy nhất (số dư tài khoản, mức tồn kho, tình trạng chỗ ngồi) mà tất cả các nút đều nhất trí.

Trong các ứng dụng thực tế, đôi khi có thể chấp nhận xử lý các ràng buộc này một cách lỏng lẻo (ví dụ, nếu một chuyến bay bị đặt vượt chỗ, bạn có thể chuyển khách hàng sang chuyến bay khác và bồi thường cho sự bất tiện đó). Trong những trường hợp như vậy, có thể không cần đến tính tuyến tính hóa, và chúng ta sẽ thảo luận về các ràng buộc được diễn giải lỏng lẻo như vậy trong mục "Tính kịp thời và Tính toàn vẹn" (Timeliness and Integrity) ở trang 524. Tuy nhiên, một ràng buộc tính duy nhất cứng nhắc, chẳng hạn như loại bạn thường thấy trong cơ sở dữ liệu quan hệ, đòi hỏi phải có tính tuyến tính hóa. Các loại ràng buộc khác, chẳng hạn như khóa ngoại (foreign key) hoặc ràng buộc thuộc tính, có thể được triển khai mà không cần tính tuyến tính hóa [19].

#### Phụ thuộc thời gian chéo kênh (Cross-channel timing dependencies)

Hãy chú ý một chi tiết trong Hình 9-1: nếu Alice không reo lên tỷ số, Bob đã không hề biết rằng kết quả truy vấn của mình bị cũ. Anh ấy sẽ chỉ tải lại trang một lần nữa vài giây sau đó và cuối cùng cũng thấy được tỷ số chung cuộc. Việc vi phạm tính tuyến tính hóa chỉ bị phát hiện ra bởi vì có thêm một kênh giao tiếp nữa trong hệ thống (giọng nói của Alice truyền tới tai của Bob).

Những tình huống tương tự có thể nảy sinh trong các hệ thống máy tính. Chẳng hạn, giả sử bạn có một trang web nơi người dùng có thể tải ảnh lên, và một tiến trình chạy nền sẽ thay đổi kích thước ảnh xuống độ phân giải thấp hơn để tải xuống nhanh hơn (ảnh thu nhỏ - thumbnail). Kiến trúc và luồng dữ liệu của hệ thống này được minh họa trong Hình 9-5.

> `Web server` --(1. upload image)--> người dùng / --(2. store full-size image)--> `File storage`
> `Web server` --(3. send message)--> `Message queue` --(4. deliver message)--> `Image resizer`
> `Image resizer` --(5. fetch full-size image)--> `File storage`
> `Image resizer` --(6. store resized image)--> `File storage`
>
![Hình 9-5](images/fig_9_5.png)

> **Hình 9-5.** Máy chủ web và trình thay đổi kích thước ảnh giao tiếp với nhau thông qua cả kho lưu trữ tệp và hàng đợi thông điệp, mở ra nguy cơ xảy ra Race Condition.

Trình thay đổi kích thước ảnh (image resizer) cần được chỉ thị rõ ràng để thực hiện công việc thay đổi kích thước, và chỉ thị này được gửi từ máy chủ web tới trình thay đổi kích thước thông qua một hàng đợi thông điệp (message queue, xem Chương 11). Máy chủ web không đưa toàn bộ bức ảnh vào hàng đợi, vì hầu hết các trình môi giới thông điệp (message broker) được thiết kế cho các thông điệp nhỏ, trong khi một bức ảnh có thể nặng tới vài megabyte. Thay vào đó, bức ảnh trước tiên được ghi vào một dịch vụ lưu trữ tệp, và một khi quá trình ghi hoàn tất, chỉ thị gửi tới trình thay đổi kích thước mới được đưa vào hàng đợi.

Nếu dịch vụ lưu trữ tệp có tính tuyến tính hóa, thì hệ thống này sẽ hoạt động ổn thỏa. Nếu nó *không* có tính tuyến tính hóa, sẽ có rủi ro xảy ra Race Condition: Message Queue (bước 3 và 4 trong Hình 9-5) có thể nhanh hơn quá trình nhân bản nội bộ bên trong dịch vụ lưu trữ. Trong trường hợp này, khi trình thay đổi kích thước lấy bức ảnh (bước 5), nó có thể thấy một phiên bản cũ của bức ảnh, hoặc không thấy gì cả. Nếu nó xử lý một phiên bản cũ của bức ảnh, ảnh kích thước đầy đủ và ảnh đã thay đổi kích thước trong kho lưu trữ tệp sẽ trở nên bất nhất quán vĩnh viễn.

Vấn đề này phát sinh bởi vì có hai kênh giao tiếp khác nhau giữa máy chủ web và trình thay đổi kích thước: kho lưu trữ tệp và Message Queue. Nếu không có đảm bảo về tính cập nhật của tính tuyến tính hóa, các Race Condition giữa hai kênh này hoàn toàn có thể xảy ra. Tình huống này tương tự như Hình 9-1, nơi cũng có một Race Condition giữa hai kênh giao tiếp: quá trình nhân bản cơ sở dữ liệu và kênh âm thanh ngoài đời thực giữa miệng của Alice và tai của Bob.

Tính tuyến tính hóa không phải là cách duy nhất để tránh Race Condition này, nhưng nó là cách dễ hiểu nhất. Nếu bạn kiểm soát được kênh giao tiếp bổ sung (như trong trường hợp của Message Queue, nhưng không phải trong trường hợp của Alice và Bob), bạn có thể sử dụng các cách tiếp cận thay thế tương tự như những gì chúng ta đã thảo luận trong mục "Đọc dữ liệu do chính mình ghi" ở trang 162, với cái giá là tăng thêm độ phức tạp.

### Triển khai các hệ thống tuyến tính hóa

Bây giờ chúng ta đã xem xét một vài ví dụ mà tính tuyến tính hóa tỏ ra hữu ích, hãy cùng nghĩ xem làm thế nào chúng ta có thể triển khai một hệ thống cung cấp ngữ nghĩa tuyến tính hóa.

Vì tính tuyến tính hóa về cơ bản có nghĩa là "hành xử như thể chỉ có một bản sao duy nhất của dữ liệu và mọi thao tác trên nó đều là nguyên tử", câu trả lời đơn giản nhất sẽ là thực sự chỉ sử dụng một bản sao duy nhất của dữ liệu. Tuy nhiên, cách tiếp cận đó sẽ không thể chịu lỗi: nếu nút giữ bản sao duy nhất đó bị sập, dữ liệu sẽ bị mất, hoặc ít nhất là không thể truy cập được cho đến khi nút đó được khởi động lại.

Cách tiếp cận phổ biến nhất để làm cho một hệ thống có khả năng chịu lỗi là sử dụng nhân bản dữ liệu (replication). Hãy cùng xem lại các phương pháp nhân bản từ Chương 5 và so sánh xem liệu chúng có thể được làm cho tuyến tính hóa hay không:

- **Nhân bản đơn leader (có khả năng tuyến tính hóa):** Trong một hệ thống sử dụng nhân bản đơn leader (xem mục "Leaders and Followers" ở trang 152), leader giữ bản sao chính của dữ liệu dùng cho các thao tác ghi, và các follower duy trì các bản sao dự phòng của dữ liệu trên các nút khác. Nếu bạn thực hiện các thao tác đọc từ leader, hoặc từ các follower được cập nhật đồng bộ, chúng có khả năng đạt được tính tuyến tính hóa.[^4] Tuy nhiên, không phải mọi cơ sở dữ liệu đơn leader đều thực sự tuyến tính hóa, hoặc do thiết kế (ví dụ: vì nó sử dụng cô lập ảnh chụp nhanh - snapshot isolation) hoặc do các lỗi xử lý đồng thời [10].
  Việc sử dụng leader để đọc dựa trên giả định rằng bạn biết chắc chắn *ai* là leader. Như đã thảo luận trong mục "Sự thật được định nghĩa bởi đa số" (The Truth Is Defined by the Majority) ở trang 300, hoàn toàn có khả năng một nút tự nghĩ mình là leader, trong khi thực tế không phải vậy — và nếu vị leader hoang tưởng đó tiếp tục phục vụ yêu cầu, nó rất dễ vi phạm tính tuyến tính hóa [20]. Với nhân bản bất đồng bộ, việc chuyển đổi dự phòng thậm chí có thể làm mất các thao tác ghi đã được cam kết (xem mục "Xử lý sự cố mất nút" ở trang 156), điều này vi phạm cả tính bền vững lẫn tính tuyến tính hóa.
- **Thuật toán đồng thuận (tuyến tính hóa):** Một số thuật toán đồng thuận, mà chúng ta sẽ thảo luận ở phần sau của chương này, có nét tương đồng với nhân bản đơn leader. Tuy nhiên, các giao thức đồng thuận chứa đựng các biện pháp để ngăn chặn split brain và các bản sao cũ. Nhờ những chi tiết này, các thuật toán đồng thuận có thể triển khai lưu trữ tuyến tính hóa một cách an toàn. Đây là cách hoạt động của ZooKeeper [21] và etcd [22], chẳng hạn.
- **Nhân bản đa leader (không tuyến tính hóa):** Các hệ thống sử dụng nhân bản đa leader nhìn chung không có tính tuyến tính hóa, bởi vì chúng xử lý đồng thời các thao tác ghi trên nhiều nút và nhân bản chúng một cách bất đồng bộ sang các nút khác. Vì lý do này, chúng có thể tạo ra các thao tác ghi xung đột cần phải giải quyết (xem mục "Xử lý xung đột ghi" - Handling Write Conflicts ở trang 171). Những xung đột như vậy là hệ quả tất yếu của việc thiếu đi một bản sao duy nhất của dữ liệu.
- **Nhân bản không có leader (có lẽ không tuyến tính hóa):** Đối với các hệ thống sử dụng nhân bản không có leader (kiểu Dynamo; xem mục "Leaderless Replication" ở trang 177), người ta đôi khi tuyên bố rằng bạn có thể đạt được "tính nhất quán mạnh" bằng cách yêu cầu đọc và ghi theo đa số (quorum reads and writes: $w + r > n$). Tùy thuộc vào cấu hình chính xác của các tập đa số (quorum) và tùy thuộc vào cách bạn định nghĩa tính nhất quán mạnh, điều này không hẳn là đúng.
  Các phương pháp giải quyết xung đột kiểu "ghi sau cùng thắng" (last write wins) dựa trên đồng hồ thời gian trong ngày (ví dụ: trong Cassandra; xem mục "Dựa vào đồng hồ đồng bộ" ở trang 291) gần như chắc chắn không tuyến tính hóa, bởi vì dấu thời gian (timestamp) của đồng hồ không thể được đảm bảo là nhất quán với thứ tự sự kiện thực tế do độ lệch đồng hồ (clock skew). Các tập đa số lỏng lẻo (sloppy quorums, xem trang 183) cũng phá hủy mọi cơ hội đạt được tính tuyến tính hóa. Ngay cả với các tập đa số nghiêm ngặt (strict quorums), hành vi không tuyến tính hóa vẫn có thể xảy ra, như được minh họa trong phần tiếp theo.

[^4]: Việc phân vùng (sharding) một cơ sở dữ liệu đơn leader, sao cho có một leader riêng cho mỗi phân vùng (partition), không ảnh hưởng đến tính tuyến tính hóa, vì nó chỉ là một đảm bảo trên từng đối tượng đơn lẻ. Các giao dịch xuyên phân vùng lại là một vấn đề khác (xem mục "Giao dịch phân tán và Đồng thuận" ở trang 352).

#### Tính tuyến tính hóa và các tập đa số (quorum)

Theo trực giác, dường như các thao tác đọc và ghi theo tập đa số nghiêm ngặt phải có tính tuyến tính hóa trong mô hình kiểu Dynamo. Tuy nhiên, khi chúng ta có độ trễ mạng biến thiên, việc xảy ra các Race Condition là hoàn toàn có thể, như được minh họa trong Hình 9-6.

> - `Writer`: gửi `set x=1` tới `Replica 1`, `Replica 2`, `Replica 3`
> - `Reader A`: `get x` -> nhận `1` từ Replica 1, `0` từ Replica 2 -> trả về `1`
> - `Reader B` (bắt đầu sau khi Reader A kết thúc): `get x` -> nhận `0` từ Replica 2, `0` từ Replica 3 -> trả về `0`
>
![Hình 9-6](images/fig_9_6.png)

> **Hình 9-6.** Một lần thực thi không có tính tuyến tính hóa, mặc dù sử dụng tập đa số nghiêm ngặt.

![Image 5](image_0355_00.jpeg)

Trong Hình 9-6, giá trị ban đầu của `x` là `0`, và một client ghi đang cập nhật `x` thành `1` bằng cách gửi thao tác ghi tới cả ba bản sao ($n = 3, w = 3$). Đồng thời, client A đọc từ một tập đa số gồm hai nút ($r = 2$) và thấy giá trị mới `1` trên một trong các nút đó. Cũng đồng thời với thao tác ghi, client B đọc từ một tập đa số gồm hai nút khác, và nhận lại giá trị cũ `0` từ cả hai. Điều kiện tập đa số đã được thỏa mãn ($w + r > n$), nhưng lần thực thi này dù vậy vẫn *không* có tính tuyến tính hóa: yêu cầu của B bắt đầu sau khi yêu cầu của A hoàn tất, nhưng B lại trả về giá trị cũ trong khi A trả về giá trị mới. (Một lần nữa, đây lại là tình huống của Alice và Bob từ Hình 9-1.)

Điều thú vị là hoàn toàn có thể làm cho các tập đa số kiểu Dynamo trở nên tuyến tính hóa với cái giá là giảm hiệu năng: bên đọc phải thực hiện *sửa chữa khi đọc (read repair)* (xem mục "Sửa chữa khi đọc và chống entropy" ở trang 178) một cách *đồng bộ*, trước khi trả kết quả về cho ứng dụng [23], và bên ghi phải đọc trạng thái mới nhất của một tập đa số các nút trước khi gửi các thao tác ghi của mình [24, 25]. Tuy nhiên, Riak không thực hiện sửa chữa khi đọc đồng bộ vì ảnh hưởng đến hiệu năng [26]. Cassandra có chờ sửa chữa khi đọc hoàn tất đối với các thao tác đọc theo tập đa số [27], nhưng nó đánh mất tính tuyến tính hóa nếu có nhiều thao tác ghi đồng thời vào cùng một khóa, do sử dụng cách giải quyết xung đột "ghi sau cùng thắng". Hơn nữa, chỉ có các thao tác đọc và ghi tuyến tính hóa mới có thể được triển khai theo cách này; một thao tác compare-and-set tuyến tính hóa thì không thể, vì nó đòi hỏi một thuật toán đồng thuận [28].

Tóm lại, an toàn nhất là giả định rằng một hệ thống không có leader với cơ chế nhân bản kiểu Dynamo *không* cung cấp tính tuyến tính hóa.

### Cái giá của tính tuyến tính hóa

Vì một số phương pháp nhân bản có thể cung cấp tính tuyến tính hóa và một số khác thì không, việc khám phá sâu hơn các ưu và nhược điểm của tính tuyến tính hóa là rất thú vị. Chúng ta đã thảo luận một số trường hợp sử dụng cho các phương pháp nhân bản khác nhau trong Chương 5; ví dụ, chúng ta thấy rằng nhân bản đa leader thường là một lựa chọn tốt cho việc nhân bản đa trung tâm dữ liệu (multi-datacenter replication, xem trang 168). Một ví dụ về bản triển khai như vậy được minh họa trong Hình 9-7.

> - `Datacenter 1` (gồm Clients, Application, DB) <---(Kết nối nhân bản bị gián đoạn / Phân vùng mạng)---> `Datacenter 2` (gồm DB, Application, Clients)
>
![Hình 9-7](images/fig_9_7.png)

> **Hình 9-7.** Một sự cố gián đoạn mạng buộc phải lựa chọn giữa tính tuyến tính hóa và tính sẵn sàng.

Hãy xem xét điều gì xảy ra nếu có sự cố gián đoạn mạng giữa hai trung tâm dữ liệu. Giả sử mạng bên trong mỗi trung tâm dữ liệu vẫn hoạt động và các client có thể kết nối tới các trung tâm dữ liệu, nhưng hai trung tâm dữ liệu không thể kết nối với nhau.

Với cơ chế sở dữ liệu đa leader, mỗi trung tâm dữ liệu có thể tiếp tục hoạt động bình thường: vì các thao tác ghi từ một trung tâm dữ liệu được nhân bản bất đồng bộ sang trung tâm kia, các thao tác ghi chỉ đơn giản là được xếp hàng đợi và trao đổi lại khi kết nối mạng được khôi phục.

Mặt khác, nếu nhân bản đơn leader được sử dụng, thì leader phải nằm ở một trong các trung tâm dữ liệu. Mọi thao tác ghi và mọi thao tác đọc tuyến tính hóa đều phải được gửi đến leader — do đó, đối với bất kỳ client nào kết nối tới một trung tâm dữ liệu follower, các yêu cầu đọc và ghi đó phải được gửi đồng bộ qua mạng tới trung tâm dữ liệu chứa leader. Nếu mạng giữa các trung tâm dữ liệu bị gián đoạn trong một thiết lập đơn leader, các client kết nối tới các trung tâm dữ liệu follower không thể liên lạc với leader, nên họ không thể thực hiện bất kỳ thao tác ghi nào vào cơ sở dữ liệu, cũng như không thể thực hiện bất kỳ thao tác đọc tuyến tính hóa nào. Họ vẫn có thể đọc từ follower, nhưng dữ liệu có thể bị cũ (không tuyến tính hóa). Nếu ứng dụng yêu cầu các thao tác đọc và ghi tuyến tính hóa, sự cố gián đoạn mạng sẽ khiến ứng dụng trở nên không sẵn sàng (unavailable) tại các trung tâm dữ liệu không thể liên lạc với leader.

Nếu các client có thể kết nối trực tiếp tới trung tâm dữ liệu của leader, đây không phải là vấn đề, vì ứng dụng vẫn tiếp tục hoạt động bình thường ở đó. Nhưng các client chỉ có thể tiếp cận được một trung tâm dữ liệu follower sẽ gặp phải tình trạng gián đoạn dịch vụ (outage) cho đến khi đường truyền mạng được sửa chữa.

#### Định lý CAP (CAP theorem)

Vấn đề này không chỉ là hệ quả của nhân bản đơn leader và đa leader: bất kỳ cơ sở dữ liệu tuyến tính hóa nào cũng gặp vấn đề này, bất kể nó được triển khai như thế nào. Vấn đề cũng không chỉ giới hạn ở các bản triển khai đa trung tâm dữ liệu, mà có thể xảy ra trên bất kỳ mạng không đáng tin cậy nào, ngay cả bên trong một trung tâm dữ liệu. Sự đánh đổi là như sau:[^5]

- Nếu ứng dụng của bạn *đòi hỏi tính tuyến tính hóa*, và một số bản sao bị ngắt kết nối khỏi các bản sao khác do sự cố mạng, thì một số bản sao không thể xử lý yêu cầu trong khi bị ngắt kết nối: chúng phải chờ cho đến khi sự cố mạng được khắc phục, hoặc trả về lỗi (dù theo cách nào, chúng đều trở nên *không sẵn sàng*).
- Nếu ứng dụng của bạn *không đòi hỏi tính tuyến tính hóa*, thì nó có thể được viết theo cách mà mỗi bản sao có thể xử lý yêu cầu một cách độc lập, ngay cả khi bị ngắt kết nối khỏi các bản sao khác (ví dụ: đa leader). Trong trường hợp này, ứng dụng có thể duy trì *tính sẵn sàng (availability)* khi đối mặt với sự cố mạng, nhưng hành vi của nó không tuyến tính hóa.

[^5]: Hai lựa chọn này đôi khi được gọi là **CP** (nhất quán nhưng không sẵn sàng khi có phân vùng mạng) và **AP** (sẵn sàng nhưng không nhất quán khi có phân vùng mạng), tương ứng. Tuy nhiên, sơ đồ phân loại này có một số khiếm khuyết [9], vì vậy tốt nhất là nên tránh dùng.

Do đó, các ứng dụng không đòi hỏi tính tuyến tính hóa có thể chịu đựng các sự cố mạng tốt hơn. Nhận định này được biết đến rộng rãi với tên gọi **Định lý CAP (CAP theorem)** [29, 30, 31, 32], được Eric Brewer đặt tên vào năm 2000, mặc dù sự đánh đổi này đã được các nhà thiết kế cơ sở dữ liệu phân tán biết đến từ những năm 1970 [33, 34, 35, 36].

CAP ban đầu được đề xuất như một quy tắc kinh nghiệm, không có các định nghĩa chính xác, với mục tiêu khởi xướng một cuộc thảo luận về các sự đánh đổi trong cơ sở dữ liệu. Vào thời điểm đó, nhiều cơ sở dữ liệu phân tán tập trung vào việc cung cấp ngữ nghĩa tuyến tính hóa trên một cụm máy dùng chung bộ nhớ lưu trữ [18], và CAP đã khuyến khích các kỹ sư cơ sở dữ liệu khám phá một không gian thiết kế rộng lớn hơn về các hệ thống phân tán không chia sẻ tài nguyên (shared-nothing), vốn phù hợp hơn cho việc triển khai các dịch vụ web quy mô lớn [37]. CAP xứng đáng được ghi nhận cho sự chuyển dịch văn hóa này — minh chứng là sự bùng nổ của các công nghệ cơ sở dữ liệu mới kể từ giữa những năm 2000 (được gọi là NoSQL).

> **Định lý CAP không hữu ích**
>
> CAP đôi khi được trình bày dưới dạng *Tính nhất quán (Consistency), Tính sẵn sàng (Availability), Khả năng chịu phân vùng mạng (Partition tolerance): chỉ được chọn 2 trong 3*. Đáng tiếc là cách diễn đạt này gây hiểu nhầm [32] bởi vì phân vùng mạng là một dạng *lỗi*, nên chúng không phải là thứ mà bạn có quyền lựa chọn: chúng sẽ xảy ra bất kể bạn có muốn hay không [38].
>
> Vào những lúc mạng hoạt động bình thường, một hệ thống có thể cung cấp cả tính nhất quán (tính tuyến tính hóa) lẫn tính sẵn sàng toàn phần. Khi một lỗi mạng xảy ra, bạn phải chọn giữa tính tuyến tính hóa hoặc tính sẵn sàng toàn phần. Vì vậy, một cách diễn đạt tốt hơn cho CAP sẽ là *hoặc Nhất quán hoặc Sẵn sàng khi bị Phân vùng* [39]. Một mạng lưới đáng tin cậy hơn sẽ ít phải đưa ra lựa chọn này hơn, nhưng đến một lúc nào đó lựa chọn này là không thể tránh khỏi.
>
> Trong các cuộc thảo luận về CAP, có nhiều định nghĩa mâu thuẫn nhau về thuật ngữ *tính sẵn sàng*, và việc hình thức hóa thành một định lý [30] không khớp với ý nghĩa thông thường của nó [40]. Nhiều hệ thống được gọi là "sẵn sàng cao" (chịu lỗi) thực chất không đáp ứng định nghĩa đặc thù của CAP về tính sẵn sàng. Tựu trung lại, có rất nhiều sự hiểu lầm và nhầm lẫn xoay quanh CAP, và nó không giúp chúng ta hiểu hệ thống tốt hơn, vì vậy tốt nhất là nên tránh dùng CAP.

Định lý CAP như được định nghĩa hình thức [30] có phạm vi rất hẹp: nó chỉ xem xét một mô hình nhất quán (cụ thể là tính tuyến tính hóa) và một loại lỗi (phân vùng mạng,[^6] tức là các nút còn sống nhưng bị ngắt kết nối khỏi nhau). Nó không nói gì về độ trễ mạng, các nút bị chết hay các sự đánh đổi khác. Do đó, mặc dù CAP có tầm ảnh hưởng lớn về mặt lịch sử, nó có rất ít giá trị thực tiễn cho việc thiết kế hệ thống [9, 40]. Có nhiều kết quả bất khả thi thú vị hơn nhiều trong các hệ thống phân tán [41], và CAP ngày nay đã bị thay thế bởi các kết quả chính xác hơn [2, 42], nên hiện tại nó chủ yếu mang giá trị lịch sử.

[^6]: Như đã thảo luận trong mục "Các lỗi mạng trong thực tế" (Network Faults in Practice) ở trang 279, cuốn sách này sử dụng thuật ngữ *phân vùng (partitioning)* để chỉ việc chủ động chia nhỏ một tập dữ liệu lớn thành các tập nhỏ hơn (phân mảnh cơ sở dữ liệu - sharding; xem Chương 6). Ngược lại, một *phân vùng mạng (network partition)* là một loại lỗi mạng cụ thể, mà thông thường chúng ta không xem xét tách biệt với các loại lỗi khác. Tuy nhiên, vì nó là chữ P trong CAP, chúng ta không thể tránh khỏi sự nhầm lẫn này trong trường hợp ở đây.

#### Tính tuyến tính hóa và độ trễ mạng

Mặc dù tính tuyến tính hóa là một đảm bảo hữu ích, nhưng đáng ngạc nhiên là rất ít hệ thống thực sự có tính tuyến tính hóa trong thực tế. Ví dụ, ngay cả RAM trên một CPU đa nhân hiện đại cũng không tuyến tính hóa [43]: nếu một luồng (thread) chạy trên một nhân CPU ghi vào một địa chỉ bộ nhớ, và một luồng trên một nhân CPU khác đọc cùng địa chỉ đó ngay sau đó, không có gì đảm bảo nó sẽ đọc được giá trị do luồng thứ nhất ghi (trừ khi sử dụng một rào cản bộ nhớ - memory barrier hoặc fence [44]).

Lý do cho hành vi này là mỗi nhân CPU đều có bộ nhớ đệm (cache) và bộ đệm lưu trữ (store buffer) riêng. Theo mặc định, việc truy cập bộ nhớ trước tiên đi vào bộ nhớ đệm, và mọi thay đổi được ghi bất đồng bộ ra bộ nhớ chính. Vì việc truy cập dữ liệu trong bộ nhớ đệm nhanh hơn nhiều so với việc đi tới bộ nhớ chính [45], tính năng này là thiết yếu để đạt được hiệu năng tốt trên các CPU hiện đại. Tuy nhiên, lúc này có nhiều bản sao của dữ liệu (một bản trong bộ nhớ chính, và có thể thêm vài bản nữa trong các bộ nhớ đệm khác nhau), và các bản sao này được cập nhật bất đồng bộ, nên tính tuyến tính hóa bị mất đi.

Tại sao lại thực hiện sự đánh đổi này? Hoàn toàn vô nghĩa nếu dùng định lý CAP để biện minh cho mô hình nhất quán bộ nhớ đa nhân: bên trong một máy tính, chúng ta thường giả định giao tiếp là đáng tin cậy, và chúng ta không kỳ vọng một nhân CPU có thể tiếp tục hoạt động bình thường nếu nó bị ngắt kết nối khỏi phần còn lại của máy tính. Lý do từ bỏ tính tuyến tính hóa là **hiệu năng**, chứ không phải khả năng chịu lỗi.

Điều tương tự cũng đúng với nhiều cơ sở dữ liệu phân tán chọn không cung cấp đảm bảo tuyến tính hóa: chúng làm vậy chủ yếu để tăng hiệu năng, chứ không hẳn vì khả năng chịu lỗi [46]. Tính tuyến tính hóa rất chậm — và điều này đúng *mọi lúc*, chứ không chỉ khi có lỗi mạng.

Liệu chúng ta có thể tìm ra một bản triển khai lưu trữ tuyến tính hóa hiệu quả hơn không? Câu trả lời dường như là không: Attiya và Welch [47] đã chứng minh rằng nếu bạn muốn có tính tuyến tính hóa, thời gian phản hồi của các yêu cầu đọc và ghi ít nhất phải tỷ lệ thuận với độ bất định của độ trễ trong mạng. Trong một mạng lưới có độ trễ biến thiên cao, giống như hầu hết các mạng máy tính (xem mục "Thời gian chờ và độ trễ không giới hạn" ở trang 281), thời gian phản hồi của các thao tác đọc và ghi tuyến tính hóa chắc chắn sẽ cao. Một thuật toán nhanh hơn cho tính tuyến tính hóa không tồn tại, nhưng các mô hình nhất quán yếu hơn có thể nhanh hơn nhiều, vì vậy sự đánh đổi này rất quan trọng đối với các hệ thống nhạy cảm với độ trễ (latency). Trong Chương 12, chúng ta sẽ thảo luận một số cách tiếp cận để tránh tính tuyến tính hóa mà không phải hy sinh tính đúng đắn.

## Các đảm bảo về thứ tự (Ordering Guarantees)

Trước đây chúng ta đã nói rằng một thanh ghi tuyến tính hóa hành xử như thể chỉ có một bản sao duy nhất của dữ liệu, và mọi thao tác dường như có hiệu lực một cách nguyên tử tại một thời điểm duy nhất. Định nghĩa này ngụ ý rằng các thao tác được thực thi theo một thứ tự được xác định rõ ràng. Chúng ta đã minh họa thứ tự đó trong Hình 9-4 bằng cách nối các thao tác theo thứ tự mà chúng dường như đã thực thi.

Thứ tự là một chủ đề xuyên suốt cuốn sách này, điều đó cho thấy đây có thể là một ý tưởng nền tảng quan trọng. Hãy điểm lại ngắn gọn một số ngữ cảnh khác mà chúng ta đã thảo luận về thứ tự:

- Trong Chương 5, chúng ta thấy mục đích chính của leader trong cơ chế nhân bản đơn leader là xác định *thứ tự của các thao tác ghi* trong nhật ký nhân bản (replication log) — tức là thứ tự mà các follower áp dụng các thao tác ghi đó. Nếu không có một leader duy nhất, xung đột có thể xảy ra do các thao tác đồng thời (xem mục "Xử lý xung đột ghi" ở trang 171).
- Tính tuần tự hóa (serializability), mà chúng ta đã thảo luận trong Chương 7, là việc đảm bảo các giao dịch hành xử như thể chúng được thực thi theo một thứ tự tuần tự nào đó. Điều này có thể đạt được bằng cách thực thi các giao dịch theo đúng thứ tự nối tiếp đó, hoặc bằng cách cho phép thực thi đồng thời nhưng ngăn chặn các xung đột tuần tự hóa (bằng cách khóa hoặc hủy bỏ).
- Việc sử dụng dấu thời gian (timestamp) và đồng hồ trong các hệ thống phân tán mà chúng ta đã thảo luận trong Chương 8 (xem mục "Dựa vào đồng hồ đồng bộ" ở trang 291) là một nỗ lực khác nhằm đưa trật tự vào một thế giới hỗn loạn, ví dụ để xác định xem thao tác nào trong hai thao tác ghi xảy ra sau.

Hóa ra có những mối liên hệ sâu sắc giữa thứ tự, tính tuyến tính hóa và sự đồng thuận. Mặc dù khái niệm này có phần lý thuyết và trừu tượng hơn phần còn lại của cuốn sách, nhưng nó rất hữu ích để làm rõ sự hiểu biết của chúng ta về những gì hệ thống có thể và không thể làm. Chúng ta sẽ khám phá chủ đề này trong vài mục tiếp theo.

### Thứ tự và Quan hệ nhân quả (Causality)

Có nhiều lý do khiến vấn đề thứ tự liên tục xuất hiện, và một trong số đó là vì nó giúp bảo toàn **quan hệ nhân quả (causality)**. Chúng ta đã thấy một vài ví dụ trong suốt cuốn sách này về tầm quan trọng của quan hệ nhân quả:

- Trong mục "Đọc tiền tố nhất quán" (Consistent Prefix Reads) ở trang 165 (Hình 5-5), chúng ta đã thấy một ví dụ trong đó người quan sát một cuộc trò chuyện nhìn thấy câu trả lời cho một câu hỏi trước, rồi mới thấy câu hỏi được trả lời. Điều này gây bối rối vì nó vi phạm trực giác của chúng ta về nguyên nhân và kết quả: nếu một câu hỏi được trả lời, rõ ràng câu hỏi đó phải xuất hiện trước, bởi vì người đưa ra câu trả lời chắc chắn phải nhìn thấy câu hỏi rồi (giả sử họ không có khả năng ngoại cảm nhìn thấy tương lai). Chúng ta nói rằng có một *sự phụ thuộc nhân quả (causal dependency)* giữa câu hỏi và câu trả lời.
- Một mô hình tương tự xuất hiện trong Hình 5-9, nơi chúng ta xem xét việc nhân bản giữa ba leader và nhận thấy một số thao tác ghi có thể "vượt mặt" các thao tác khác do độ trễ mạng. Từ góc nhìn của một trong các bản sao, nó sẽ trông như thể có một bản cập nhật cho một hàng chưa hề tồn tại. Quan hệ nhân quả ở đây có nghĩa là một hàng phải được tạo ra trước rồi mới có thể được cập nhật.
- Trong mục "Phát hiện các thao tác ghi đồng thời" (Detecting Concurrent Writes) ở trang 184, chúng ta quan sát thấy rằng nếu bạn có hai thao tác A và B, có ba khả năng: hoặc A xảy ra trước B, hoặc B xảy ra trước A, hoặc A và B diễn ra đồng thời. Mối quan hệ *xảy ra trước (happens before)* này là một biểu hiện khác của quan hệ nhân quả: nếu A xảy ra trước B, điều đó có nghĩa là B có thể đã biết về A, hoặc xây dựng dựa trên A, hoặc phụ thuộc vào A. Nếu A và B diễn ra đồng thời, không có liên kết nhân quả nào giữa chúng; nói cách khác, chúng ta chắc chắn rằng không bên nào biết về bên nào.
- Trong bối cảnh cô lập ảnh chụp nhanh (snapshot isolation) cho giao dịch (mục "Snapshot Isolation and Repeatable Read" ở trang 237), chúng ta đã nói rằng một giao dịch đọc từ một *ảnh chụp nhanh nhất quán*. Nhưng "nhất quán" có nghĩa là gì trong ngữ cảnh này? Nó có nghĩa là *nhất quán với quan hệ nhân quả*: nếu ảnh chụp nhanh chứa một câu trả lời, nó cũng phải chứa câu hỏi được trả lời [48]. Việc quan sát toàn bộ cơ sở dữ liệu tại một thời điểm duy nhất làm cho nó nhất quán với quan hệ nhân quả: hiệu ứng của mọi thao tác xảy ra trước thời điểm đó về mặt nhân quả đều hiển thị, nhưng không có thao tác nào xảy ra sau đó về mặt nhân quả có thể được nhìn thấy. Lệch đọc (read skew / non-repeatable reads, như minh họa trong Hình 7-6) có nghĩa là đọc dữ liệu ở một trạng thái vi phạm quan hệ nhân quả.
- Các ví dụ của chúng ta về lệch ghi (write skew) giữa các giao dịch (xem mục "Lệch ghi và Bóng ma" ở trang 246) cũng minh họa các phụ thuộc nhân quả: trong Hình 7-8, Alice được phép rời ca trực vì giao dịch nghĩ rằng Bob vẫn đang trực, và ngược lại. Trong trường hợp này, hành động rời ca trực phụ thuộc nhân quả vào việc quan sát xem ai hiện đang trực. Cô lập ảnh chụp nhanh tuần tự hóa (SSI, xem trang 261) phát hiện lệch ghi bằng cách theo dõi các phụ thuộc nhân quả giữa các giao dịch.
- Trong ví dụ về Alice và Bob xem bóng đá (Hình 9-1), việc Bob nhận được kết quả cũ từ máy chủ sau khi nghe Alice reo lên kết quả là một sự vi phạm quan hệ nhân quả: tiếng reo của Alice phụ thuộc nhân quả vào việc công bố tỷ số, nên Bob cũng phải thấy được tỷ số sau khi nghe Alice nói. Mô hình tương tự lại xuất hiện trong mục "Phụ thuộc thời gian chéo kênh" ở trang 331 dưới hình thức một dịch vụ thay đổi kích thước ảnh.

Quan hệ nhân quả áp đặt một *thứ tự* lên các sự kiện: nguyên nhân đến trước kết quả; một thông điệp được gửi đi trước khi thông điệp đó được nhận; câu hỏi đến trước câu trả lời. Và giống như ngoài đời thực, chuyện này dẫn đến chuyện kia: một nút đọc một số dữ liệu rồi ghi một thứ gì đó làm kết quả, một nút khác đọc thứ vừa được ghi rồi lại ghi một thứ khác nữa, cứ thế tiếp diễn. Những chuỗi thao tác phụ thuộc nhân quả này định nghĩa **thứ tự nhân quả (causal order)** trong hệ thống — tức là cái gì xảy ra trước cái gì.

Nếu một hệ thống tuân theo thứ tự áp đặt bởi quan hệ nhân quả, chúng ta nói rằng nó có **tính nhất quán nhân quả (causally consistent)**. Ví dụ, cô lập ảnh chụp nhanh cung cấp tính nhất quán nhân quả: khi bạn đọc từ cơ sở dữ liệu và thấy một mẩu dữ liệu nào đó, thì bạn cũng phải thấy được bất kỳ dữ liệu nào có trước nó về mặt nhân quả (giả sử nó chưa bị xóa trong lúc đó).

#### Thứ tự nhân quả không phải là thứ tự toàn phần

Một **thứ tự toàn phần (total order)** cho phép so sánh bất kỳ hai phần tử nào, vì vậy nếu bạn có hai phần tử, bạn luôn có thể nói phần tử nào lớn hơn và phần tử nào nhỏ hơn. Ví dụ, các số tự nhiên được sắp xếp theo thứ tự toàn phần: nếu tôi đưa cho bạn hai số bất kỳ, chẳng hạn `5` và `13`, bạn có thể nói ngay cho tôi biết `13` lớn hơn `5`. Tuy nhiên, các tập hợp toán học *không* có thứ tự toàn phần: liệu `{a, b}` có lớn hơn `{b, c}` không? À, bạn không thể thực sự so sánh chúng được, vì không tập nào là tập con của tập kia. Chúng ta nói rằng chúng *không thể so sánh được (incomparable)*, và do đó các tập hợp toán học chỉ có **thứ tự bộ phận (partially ordered)**: trong một số trường hợp, một tập hợp lớn hơn tập hợp khác (nếu một tập chứa tất cả các phần tử của tập kia), nhưng trong các trường hợp khác chúng không thể so sánh được.

Sự khác biệt giữa thứ tự toàn phần và thứ tự bộ phận được phản ánh trong các mô hình nhất quán cơ sở dữ liệu khác nhau:

- **Tính tuyến tính hóa:** Trong một hệ thống tuyến tính hóa, chúng ta có một *thứ tự toàn phần* của các thao tác: nếu hệ thống hành xử như thể chỉ có một bản sao duy nhất của dữ liệu và mọi thao tác đều là nguyên tử, điều này có nghĩa là với bất kỳ hai thao tác nào, chúng ta luôn có thể nói thao tác nào xảy ra trước. Thứ tự toàn phần này được minh họa như một dòng thời gian trong Hình 9-4.
- **Quan hệ nhân quả:** Chúng ta đã nói rằng hai thao tác là *đồng thời (concurrent)* nếu không thao tác nào xảy ra trước thao tác kia (xem mục "Mối quan hệ 'xảy ra trước' và tính đồng thời" ở trang 186). Nói cách khác, hai sự kiện được sắp xếp thứ tự nếu chúng có liên hệ nhân quả (một sự kiện xảy ra trước sự kiện kia), nhưng chúng không thể so sánh được nếu chúng diễn ra đồng thời. Điều này có nghĩa là quan hệ nhân quả định nghĩa một *thứ tự bộ phận*, chứ không phải thứ tự toàn phần: một số thao tác được sắp xếp thứ tự đối với nhau, nhưng một số khác thì không thể so sánh được.

Vì vậy, theo định nghĩa này, không có thao tác đồng thời nào trong một kho dữ liệu tuyến tính hóa: phải có một dòng thời gian duy nhất mà dọc theo đó mọi thao tác đều được sắp xếp theo thứ tự toàn phần. Có thể có nhiều yêu cầu đang chờ được xử lý, nhưng kho dữ liệu đảm bảo rằng mọi yêu cầu đều được xử lý nguyên tử tại một thời điểm duy nhất, tác động lên một bản sao duy nhất của dữ liệu, dọc theo một dòng thời gian duy nhất, không có bất kỳ sự đồng thời nào. Sự đồng thời có nghĩa là dòng thời gian phân nhánh rồi lại hợp nhất — và trong trường hợp này, các thao tác trên các nhánh khác nhau là không thể so sánh được (tức là đồng thời). Chúng ta đã thấy hiện tượng này trong Chương 5: ví dụ, Hình 5-14 không phải là một đường thẳng thứ tự toàn phần, mà là một mớ hỗn độn các thao tác khác nhau diễn ra đồng thời. Các mũi tên trong sơ đồ biểu thị các phụ thuộc nhân quả — thứ tự bộ phận của các thao tác.

Nếu bạn quen thuộc với các hệ thống quản lý phiên bản phân tán như Git, lịch sử phiên bản của chúng rất giống với đồ thị các phụ thuộc nhân quả. Thường thì một commit xảy ra sau một commit khác trên một đường thẳng, nhưng đôi khi bạn có các nhánh (khi nhiều người cùng làm việc đồng thời trên một dự án), và các bản hợp nhất (merge) được tạo ra khi các commit được tạo đồng thời đó được kết hợp lại.

#### Tính tuyến tính hóa mạnh hơn tính nhất quán nhân quả

Vậy mối quan hệ giữa thứ tự nhân quả và tính tuyến tính hóa là gì? Câu trả lời là **tính tuyến tính hóa kéo theo quan hệ nhân quả**: bất kỳ hệ thống nào có tính tuyến tính hóa đều sẽ bảo toàn quan hệ nhân quả một cách chính xác [7]. Đặc biệt, nếu có nhiều kênh giao tiếp trong một hệ thống (như Message Queue và dịch vụ lưu trữ tệp trong Hình 9-5), tính tuyến tính hóa đảm bảo rằng quan hệ nhân quả được bảo toàn tự động mà hệ thống không cần phải làm gì đặc biệt (như truyền qua lại các dấu thời gian giữa các thành phần khác nhau).

Việc tính tuyến tính hóa đảm bảo quan hệ nhân quả chính là điều làm cho các hệ thống tuyến tính hóa trở nên dễ hiểu và hấp dẫn. Tuy nhiên, như đã thảo luận trong mục "Cái giá của tính tuyến tính hóa" ở trang 335, việc làm cho hệ thống tuyến tính hóa có thể gây hại đến hiệu năng và tính sẵn sàng của nó, đặc biệt nếu hệ thống có độ trễ mạng đáng kể (ví dụ, nếu nó được phân tán về mặt địa lý). Vì lý do này, một số hệ thống dữ liệu phân tán đã từ bỏ tính tuyến tính hóa, điều này cho phép chúng đạt được hiệu năng tốt hơn nhưng có thể khiến chúng trở nên khó làm việc cùng.

Tin tốt là một giải pháp dung hòa hoàn toàn khả thi. Tính tuyến tính hóa *không* phải là cách duy nhất để bảo toàn quan hệ nhân quả — còn có những cách khác nữa. Một hệ thống có thể nhất quán nhân quả mà không phải chịu tổn thất hiệu năng của việc làm cho nó tuyến tính hóa (cụ thể, định lý CAP không áp dụng ở đây). Trên thực tế, tính nhất quán nhân quả là mô hình nhất quán mạnh nhất có thể có mà không bị chậm đi do độ trễ mạng, và vẫn duy trì tính sẵn sàng khi đối mặt với lỗi mạng [2, 42].

Trong nhiều trường hợp, các hệ thống thoạt nhìn có vẻ cần tính tuyến tính hóa thực chất chỉ thực sự cần tính nhất quán nhân quả, vốn có thể được triển khai hiệu quả hơn. Dựa trên nhận định này, các nhà nghiên cứu đang khám phá các loại cơ sở dữ liệu mới bảo toàn quan hệ nhân quả, với các đặc tính về hiệu năng và tính sẵn sàng tương tự như các hệ thống nhất quán cuối cùng [49, 50, 51]. Vì nghiên cứu này còn khá mới mẻ, chưa có nhiều kết quả đi vào các hệ thống sản xuất thực tế, và vẫn còn những thách thức cần vượt qua [52, 53]. Tuy nhiên, đây là một hướng đi đầy hứa hẹn cho các hệ thống tương lai.

#### Ghi nhận các phụ thuộc nhân quả

Chúng ta sẽ không đi sâu vào mọi chi tiết vụn vặt về cách các hệ thống không tuyến tính hóa duy trì tính nhất quán nhân quả ở đây, mà chỉ khám phá ngắn gọn một số ý tưởng cốt lõi.

Để duy trì quan hệ nhân quả, bạn cần biết thao tác nào xảy ra trước thao tác nào khác. Đây là một thứ tự bộ phận: các thao tác đồng thời có thể được xử lý theo bất kỳ thứ tự nào, nhưng nếu một thao tác xảy ra trước một thao tác khác, thì chúng phải được xử lý theo đúng thứ tự đó trên mọi bản sao. Do đó, khi một bản sao xử lý một thao tác, nó phải đảm bảo rằng tất cả các thao tác có trước về mặt nhân quả (mọi thao tác xảy ra trước) đều đã được xử lý; nếu một thao tác có trước nào đó bị thiếu, thao tác sau phải chờ cho đến khi thao tác có trước được xử lý xong.

Để xác định các phụ thuộc nhân quả, chúng ta cần một cách nào đó để mô tả "hiểu biết" của một nút trong hệ thống. Nếu một nút đã nhìn thấy giá trị `X` khi nó phát ra thao tác ghi `Y`, thì `X` và `Y` có thể có liên hệ nhân quả. Quá trình phân tích sử dụng loại câu hỏi mà bạn thường thấy trong một cuộc điều tra hình sự về tội gian lận: liệu vị CEO có biết về `X` tại thời điểm họ đưa ra quyết định `Y` hay không?

Các kỹ thuật để xác định thao tác nào xảy ra trước thao tác nào khác tương tự như những gì chúng ta đã thảo luận trong mục "Phát hiện các thao tác ghi đồng thời" ở trang 184. Mục đó thảo luận về quan hệ nhân quả trong một kho dữ liệu không có leader, nơi chúng ta cần phát hiện các thao tác ghi đồng thời vào cùng một khóa để ngăn ngừa mất cập nhật (lost updates). Tính nhất quán nhân quả đi xa hơn nữa: nó cần theo dõi các phụ thuộc nhân quả trên *toàn bộ cơ sở dữ liệu*, chứ không chỉ cho một khóa đơn lẻ. Các vectơ phiên bản (version vector) có thể được tổng quát hóa để làm việc này [54].

Để xác định thứ tự nhân quả, cơ sở dữ liệu cần biết phiên bản dữ liệu nào đã được ứng dụng đọc. Đây là lý do tại sao trong Hình 5-13, số phiên bản từ thao tác trước đó được truyền ngược lại cho cơ sở dữ liệu trong một thao tác ghi. Một ý tưởng tương tự xuất hiện trong cơ chế phát hiện xung đột của SSI, như đã thảo luận trong mục "Cô lập ảnh chụp nhanh tuần tự hóa (SSI)" ở trang 261: khi một giao dịch muốn cam kết, cơ sở dữ liệu kiểm tra xem phiên bản dữ liệu mà nó đã đọc có còn mới nhất hay không. Để làm được điều này, cơ sở dữ liệu theo dõi dữ liệu nào đã được đọc bởi giao dịch nào.

### Sắp xếp theo số thứ tự (Sequence Number Ordering)

Mặc dù quan hệ nhân quả là một khái niệm lý thuyết quan trọng, nhưng việc thực sự theo dõi mọi phụ thuộc nhân quả có thể trở nên thiếu thực tế. Trong nhiều ứng dụng, các client đọc rất nhiều dữ liệu trước khi ghi một thứ gì đó, và khi ấy không rõ liệu thao tác ghi có phụ thuộc nhân quả vào tất cả hay chỉ một vài trong số các lần đọc trước đó. Việc theo dõi tường minh toàn bộ dữ liệu đã đọc sẽ gây ra một chi phí phụ trợ (overhead) rất lớn.

Tuy nhiên, có một cách tốt hơn: chúng ta có thể sử dụng **số thứ tự (sequence number)** hoặc **dấu thời gian (timestamp)** để sắp xếp thứ tự các sự kiện. Một dấu thời gian không nhất thiết phải đến từ đồng hồ thời gian trong ngày (hay đồng hồ vật lý, vốn có nhiều vấn đề như đã thảo luận trong mục "Đồng hồ không đáng tin cậy" ở trang 287). Thay vào đó, nó có thể đến từ một **đồng hồ logic (logical clock)**, vốn là một thuật toán tạo ra một chuỗi các số để định danh các thao tác, thường sử dụng các bộ đếm được tăng lên sau mỗi thao tác.

Những số thứ tự hoặc dấu thời gian như vậy rất nhỏ gọn (chỉ tốn vài byte kích thước), và chúng cung cấp một *thứ tự toàn phần*: tức là mọi thao tác đều có một số thứ tự duy nhất, và bạn luôn có thể so sánh hai số thứ tự để xác định số nào lớn hơn (tức là thao tác nào xảy ra sau).

Cụ thể, chúng ta có thể tạo ra các số thứ tự theo một thứ tự toàn phần *nhất quán với quan hệ nhân quả*: chúng ta cam kết rằng nếu thao tác A xảy ra trước thao tác B về mặt nhân quả, thì A xuất hiện trước B trong thứ tự toàn phần (A có số thứ tự nhỏ hơn B). Các thao tác đồng thời có thể được sắp xếp tùy ý. Một thứ tự toàn phần như vậy ghi nhận toàn bộ thông tin nhân quả, nhưng cũng áp đặt nhiều thứ tự hơn mức mà quan hệ nhân quả thực sự yêu cầu.[^7]

[^7]: Một thứ tự toàn phần *không nhất quán* với quan hệ nhân quả rất dễ tạo ra, nhưng không hữu ích lắm. Ví dụ, bạn có thể tạo một UUID ngẫu nhiên cho mỗi thao tác và so sánh các UUID theo thứ tự từ điển để định nghĩa thứ tự toàn phần của các thao tác. Đây là một thứ tự toàn phần hợp lệ, nhưng các UUID ngẫu nhiên không cho bạn biết gì về việc thao tác nào thực sự xảy ra trước, hay liệu các thao tác có đồng thời hay không.

Trong một cơ sở dữ liệu có nhân bản đơn leader (xem mục "Leaders and Followers" ở trang 152), nhật ký nhân bản định nghĩa một thứ tự toàn phần của các thao tác ghi mà nhất quán với quan hệ nhân quả. Leader có thể đơn giản tăng một bộ đếm cho mỗi thao tác, và nhờ vậy gán một số thứ tự tăng đơn điệu cho mỗi thao tác trong nhật ký nhân bản. Nếu một follower áp dụng các thao tác ghi theo đúng thứ tự chúng xuất hiện trong nhật ký nhân bản, trạng thái của follower luôn nhất quán về mặt nhân quả (ngay cả khi nó đang bị trễ so với leader).

#### Các bộ sinh số thứ tự phi nhân quả

Nếu không có một leader duy nhất (có lẽ vì bạn đang sử dụng cơ sở dữ liệu đa leader hoặc không có leader, hoặc vì cơ sở dữ liệu được phân vùng), thì việc làm sao để tạo ra số thứ tự cho các thao tác trở nên ít rõ ràng hơn. Nhiều phương pháp khác nhau được sử dụng trong thực tế:

- Mỗi nút có thể tự tạo tập hợp số thứ tự độc lập của riêng mình. Ví dụ, nếu bạn có hai nút, một nút có thể chỉ tạo các số lẻ và nút kia chỉ tạo các số chẵn. Nói chung, bạn có thể dành riêng một số bit trong biểu diễn nhị phân của số thứ tự để chứa một định danh nút duy nhất, và điều này sẽ đảm bảo hai nút khác nhau không bao giờ có thể tạo ra cùng một số thứ tự.
- Bạn có thể gắn một dấu thời gian từ đồng hồ thời gian trong ngày (đồng hồ vật lý) vào mỗi thao tác [55]. Các dấu thời gian như vậy không liên tiếp nhau, nhưng nếu chúng có độ phân giải đủ cao, chúng có thể đủ để sắp xếp thứ tự toàn phần cho các thao tác. Thực tế này được sử dụng trong phương pháp giải quyết xung đột ghi sau cùng thắng (xem mục "Dấu thời gian để sắp xếp sự kiện" ở trang 291).
- Bạn có thể cấp phát trước các khối số thứ tự. Ví dụ, nút A có thể chiếm khối số thứ tự từ 1 đến 1.000, và nút B có thể chiếm khối từ 1.001 đến 2.000. Sau đó, mỗi nút có thể độc lập gán các số thứ tự từ khối của mình, và cấp phát một khối mới khi nguồn cung số thứ tự của nó bắt đầu cạn kiệt.

Cả ba lựa chọn này đều có hiệu năng tốt hơn và khả năng mở rộng (scalability) cao hơn so với việc đẩy mọi thao tác qua một leader duy nhất chuyên tăng bộ đếm. Chúng tạo ra một số thứ tự duy nhất, tăng xấp xỉ cho mỗi thao tác. Tuy nhiên, cả ba đều có một vấn đề: **các số thứ tự mà chúng tạo ra không nhất quán với quan hệ nhân quả**.

Các vấn đề về nhân quả xảy ra vì những bộ sinh số thứ tự này không nắm bắt chính xác thứ tự của các thao tác trên các nút khác nhau:

- Mỗi nút có thể xử lý một số lượng thao tác mỗi giây khác nhau. Do đó, nếu một nút tạo số chẵn và nút kia tạo số lẻ, bộ đếm cho số chẵn có thể bị tụt lại sau bộ đếm cho số lẻ, hoặc ngược lại. Nếu bạn có một thao tác mang số lẻ và một thao tác mang số chẵn, bạn không thể biết chính xác thao tác nào xảy ra trước về mặt nhân quả.
- Dấu thời gian từ đồng hồ vật lý chịu ảnh hưởng của độ lệch đồng hồ, điều này có thể khiến chúng không nhất quán với quan hệ nhân quả. Ví dụ, xem Hình 8-3, minh họa một kịch bản trong đó một thao tác xảy ra sau về mặt nhân quả lại thực sự bị gán một dấu thời gian nhỏ hơn.[^8]
- Trong trường hợp bộ cấp phát theo khối, một thao tác có thể được cấp một số thứ tự trong khoảng từ 1.001 đến 2.000, còn một thao tác xảy ra *sau* về mặt nhân quả lại có thể được cấp một số trong khoảng từ 1 đến 1.000. Ở đây, một lần nữa, số thứ tự lại không nhất quán với quan hệ nhân quả.

[^8]: Có thể làm cho các dấu thời gian đồng hồ vật lý nhất quán với quan hệ nhân quả: trong mục "Đồng hồ đồng bộ cho ảnh chụp nhanh toàn cục" ở trang 294, chúng ta đã thảo luận về Spanner của Google, hệ thống ước tính độ lệch đồng hồ dự kiến và chờ hết khoảng bất định trước khi cam kết một thao tác ghi. Phương pháp này đảm bảo rằng một giao dịch xảy ra sau về mặt nhân quả sẽ được cấp một dấu thời gian lớn hơn. Tuy nhiên, hầu hết các đồng hồ không thể cung cấp chỉ số bất định cần thiết đó.

#### Dấu thời gian Lamport (Lamport timestamps)

Mặc dù ba bộ sinh số thứ tự vừa mô tả không nhất quán với quan hệ nhân quả, thực tế có một phương pháp đơn giản để tạo ra các số thứ tự nhất quán với quan hệ nhân quả. Nó được gọi là **dấu thời gian Lamport (Lamport timestamp)**, được Leslie Lamport đề xuất vào năm 1978 [56], trong một bài báo mà ngày nay là một trong những bài báo được trích dẫn nhiều nhất trong lĩnh vực hệ thống phân tán.

Việc sử dụng dấu thời gian Lamport được minh họa trong Hình 9-8. Mỗi nút có một định danh duy nhất, và mỗi nút giữ một bộ đếm ghi nhận số lượng thao tác mà nó đã xử lý. Dấu thời gian Lamport khi đó chỉ đơn giản là một cặp `(bộ đếm, ID nút)` — `(counter, node ID)`. Hai nút đôi khi có thể có cùng giá trị bộ đếm, nhưng bằng cách đưa ID nút vào trong dấu thời gian, mỗi dấu thời gian đều trở nên duy nhất.

> - `Client A`: gửi `write` tới `Node 1` (`counter=1, node=1`) -> nhận `max=1` -> gửi `write` tới `Node 2` kèm `max=1` -> nhận `max=5` -> gửi `write` tới `Node 1` kèm `max=5` -> `Node 1` nhảy bộ đếm lên `5`, tăng thành `(6, 1)`
> - `Client B`: liên tục gửi `write` tới `Node 2` (`max=0` -> `(1,2)`, `(2,2)`, `(3,2)`, `(4,2)`, `(5,2)`)
>
![Hình 9-8](images/fig_9_8.png)

> **Hình 9-8.** Dấu thời gian Lamport cung cấp một thứ tự toàn phần nhất quán với quan hệ nhân quả.

![Image 6](image_0367_00.jpeg)

Một dấu thời gian Lamport không có bất kỳ mối liên hệ nào với đồng hồ thời gian vật lý trong ngày, nhưng nó cung cấp *thứ tự toàn phần*: nếu bạn có hai dấu thời gian, dấu nào có giá trị `counter` lớn hơn là dấu thời gian lớn hơn; nếu các giá trị `counter` bằng nhau, dấu nào có `node ID` lớn hơn là dấu thời gian lớn hơn.

Cho đến đây, mô tả này về cơ bản giống hệt với bộ đếm chẵn/lẻ được mô tả ở mục trước. Ý tưởng mấu chốt về dấu thời gian Lamport, điều làm cho chúng nhất quán với quan hệ nhân quả, là như sau: *mọi nút và mọi client đều theo dõi giá trị `counter` lớn nhất mà nó từng thấy cho đến nay, và đính kèm giá trị lớn nhất đó vào mọi yêu cầu*. Khi một nút nhận được một yêu cầu hoặc phản hồi có giá trị `counter` lớn nhất lớn hơn giá trị bộ đếm của chính nó, nó ngay lập tức tăng bộ đếm của mình lên bằng giá trị lớn nhất đó.

Điều này được thể hiện trong Hình 9-8, nơi client A nhận được giá trị bộ đếm là `5` từ nút 2, và sau đó gửi giá trị lớn nhất `5` đó tới nút 1. Tại thời điểm đó, bộ đếm của nút 1 mới chỉ là `1`, nhưng nó ngay lập tức được đẩy lên `5`, nên thao tác tiếp theo có giá trị bộ đếm tăng lên thành `6`. Miễn là giá trị bộ đếm lớn nhất được mang theo cùng với mọi thao tác, cơ chế này đảm bảo rằng thứ tự từ các dấu thời gian Lamport nhất quán với quan hệ nhân quả, bởi vì mọi phụ thuộc nhân quả đều dẫn đến một dấu thời gian tăng lên.

Dấu thời gian Lamport đôi khi bị nhầm lẫn với vectơ phiên bản (version vector), thứ mà chúng ta đã thấy trong mục "Phát hiện các thao tác ghi đồng thời" ở trang 184. Mặc dù có một số điểm tương đồng, chúng có mục đích khác nhau: vectơ phiên bản có thể phân biệt xem hai thao tác là đồng thời hay thao tác này phụ thuộc nhân quả vào thao tác kia, trong khi dấu thời gian Lamport luôn áp đặt một thứ tự toàn phần. Từ thứ tự toàn phần của dấu thời gian Lamport, bạn không thể biết được hai thao tác là đồng thời hay phụ thuộc nhân quả. Ưu điểm của dấu thời gian Lamport so với vectơ phiên bản là chúng nhỏ gọn hơn.

#### Sắp xếp theo dấu thời gian là chưa đủ

Mặc dù dấu thời gian Lamport định nghĩa một thứ tự toàn phần của các thao tác nhất quán với quan hệ nhân quả, chúng vẫn *chưa đủ* để giải quyết nhiều bài toán phổ biến trong hệ thống phân tán.

Ví dụ, hãy xem xét một hệ thống cần đảm bảo rằng một tên người dùng (username) định danh duy nhất cho một tài khoản người dùng. Nếu hai người dùng cùng lúc cố gắng tạo tài khoản với cùng một tên người dùng, một trong hai người phải thành công và người kia phải thất bại. (Chúng ta đã đề cập đến bài toán này trước đó trong mục "Leader và Khóa" ở trang 301.)

Thoạt nhìn, có vẻ như một thứ tự toàn phần của các thao tác (ví dụ: sử dụng dấu thời gian Lamport) phải đủ để giải quyết bài toán này: nếu hai tài khoản có cùng tên người dùng được tạo ra, hãy chọn tài khoản có dấu thời gian nhỏ hơn làm người thắng (người đã giành được tên người dùng trước), và cho tài khoản có dấu thời gian lớn hơn thất bại. Vì các dấu thời gian được sắp xếp theo thứ tự toàn phần, phép so sánh này luôn hợp lệ.

Cách tiếp cận này hiệu quả cho việc *xác định người thắng sau khi sự việc đã rồi*: một khi bạn đã thu thập tất cả các thao tác tạo tên người dùng trong hệ thống, bạn có thể so sánh dấu thời gian của chúng. Tuy nhiên, nó không đủ khi một nút vừa mới nhận được yêu cầu từ người dùng để tạo một tên người dùng, và cần quyết định *ngay bây giờ* xem yêu cầu đó nên thành công hay thất bại. Tại thời điểm đó, nút không biết liệu một nút khác có đang đồng thời trong quá trình tạo tài khoản với cùng tên người dùng đó hay không, và nút kia có thể gán dấu thời gian nào cho thao tác đó.

Để chắc chắn rằng không có nút nào khác đang đồng thời tạo tài khoản với cùng tên người dùng và có dấu thời gian nhỏ hơn, bạn sẽ phải hỏi thăm mọi nút khác để xem nó đang làm gì [56]. Nếu một trong các nút khác bị hỏng hoặc không thể liên lạc do sự cố mạng, hệ thống này sẽ đình trệ hoàn toàn. Đây không phải là kiểu hệ thống chịu lỗi mà chúng ta cần.

Vấn đề ở đây là thứ tự toàn phần của các thao tác chỉ xuất hiện sau khi bạn đã thu thập *tất cả* các thao tác. Nếu một nút khác đã tạo ra một số thao tác, nhưng bạn chưa biết chúng là gì, bạn không thể xây dựng thứ tự cuối cùng của các thao tác: các thao tác chưa biết từ nút kia có thể cần phải được chèn vào các vị trí khác nhau trong thứ tự toàn phần.

Tóm lại: để triển khai một thứ gì đó như ràng buộc tính duy nhất cho tên người dùng, việc có một thứ tự toàn phần của các thao tác là chưa đủ — bạn còn cần phải biết **khi nào thứ tự đó được chốt (finalized)**. Nếu bạn có một thao tác tạo tên người dùng, và bạn chắc chắn rằng không có nút nào khác có thể chèn một yêu cầu đòi cùng tên người dùng đó vào trước thao tác của bạn trong thứ tự toàn phần, thì khi đó bạn có thể an toàn tuyên bố thao tác thành công.

Ý tưởng về việc biết khi nào thứ tự toàn phần của bạn được chốt được nắm bắt trong chủ đề **phát sóng thứ tự toàn phần (total order broadcast)**.

### Phát sóng thứ tự toàn phần (Total Order Broadcast)

Nếu chương trình của bạn chỉ chạy trên một nhân CPU duy nhất, rất dễ để định nghĩa một thứ tự toàn phần của các thao tác: đó đơn giản là thứ tự mà chúng được CPU thực thi. Tuy nhiên, trong một hệ thống phân tán, việc khiến tất cả các nút nhất trí về cùng một thứ tự toàn phần của các thao tác là rất khó khăn. Trong mục trước, chúng ta đã thảo luận về việc sắp xếp thứ tự bằng dấu thời gian hoặc số thứ tự, nhưng nhận thấy rằng nó không mạnh mẽ bằng nhân bản đơn leader (nếu bạn dùng sắp xếp theo dấu thời gian để triển khai ràng buộc tính duy nhất, bạn không thể chịu đựng bất kỳ lỗi nào).

Như đã thảo luận, nhân bản đơn leader xác định một thứ tự toàn phần của các thao tác bằng cách chọn một nút làm leader và sắp xếp tuần tự mọi thao tác trên một nhân CPU duy nhất của leader đó. Thách thức đặt ra khi đó là làm sao để mở rộng hệ thống nếu thông lượng (throughput) lớn hơn mức một leader đơn lẻ có thể xử lý, và cũng làm sao xử lý chuyển đổi dự phòng nếu leader bị sập (xem mục "Xử lý sự cố mất nút" ở trang 156). Trong tài liệu về hệ thống phân tán, bài toán này được gọi là **phát sóng thứ tự toàn phần (total order broadcast)** hoặc **phát sóng nguyên tử (atomic broadcast)** [25, 57, 58].[^9]

[^9]: Thuật ngữ *phát sóng nguyên tử (atomic broadcast)* mang tính truyền thống, nhưng nó rất dễ gây nhầm lẫn vì không nhất quán với các cách dùng khác của từ *nguyên tử (atomic)*: nó chẳng liên quan gì đến tính nguyên tử trong các giao dịch ACID và chỉ liên quan gián tiếp đến các thao tác nguyên tử (theo nghĩa lập trình đa luồng) hoặc các thanh ghi nguyên tử (lưu trữ tuyến tính hóa). Thuật ngữ *phát đa hướng thứ tự toàn phần (total order multicast)* là một từ đồng nghĩa khác.

> **Phạm vi của đảm bảo thứ tự**
>
> Các cơ sở dữ liệu được phân vùng với một leader riêng cho mỗi phân vùng thường chỉ duy trì thứ tự *trong phạm vi từng phân vùng*, điều đó có nghĩa là chúng không thể cung cấp các đảm bảo nhất quán (ví dụ: ảnh chụp nhanh nhất quán, tham chiếu khóa ngoại) xuyên suốt các phân vùng. Thứ tự toàn phần trên tất cả các phân vùng là khả thi, nhưng đòi hỏi sự điều phối bổ sung [59].

Phát sóng thứ tự toàn phần thường được mô tả như một giao thức trao đổi thông điệp giữa các nút. Một cách phi hình thức, nó đòi hỏi hai thuộc tính an toàn (safety properties) luôn phải được thỏa mãn:

- **Chuyển phát đáng tin cậy (Reliable delivery):** Không có thông điệp nào bị mất: nếu một thông điệp được chuyển phát (deliver) tới một nút, nó sẽ được chuyển phát tới tất cả các nút.
- **Chuyển phát theo thứ tự toàn phần (Totally ordered delivery):** Các thông điệp được chuyển phát tới mọi nút theo *cùng một thứ tự*.

Một thuật toán chuẩn xác cho phát sóng thứ tự toàn phần phải đảm bảo rằng các thuộc tính tin cậy và thứ tự luôn được thỏa mãn, ngay cả khi một nút hoặc mạng gặp sự cố. Tất nhiên, các thông điệp sẽ không được chuyển phát trong khi mạng bị gián đoạn, nhưng một thuật toán có thể tiếp tục thử lại để các thông điệp đi qua được khi mạng cuối cùng được sửa chữa (và khi đó chúng vẫn phải được chuyển phát theo đúng thứ tự).

#### Sử dụng phát sóng thứ tự toàn phần

Các dịch vụ điều phối như ZooKeeper và etcd thực chất triển khai phát sóng thứ tự toàn phần. Thực tế này là một gợi ý cho thấy có một mối liên hệ chặt chẽ giữa phát sóng thứ tự toàn phần và đồng thuận, điều mà chúng ta sẽ khám phá ở phần sau của chương này.

Phát sóng thứ tự toàn phần chính là thứ bạn cần cho việc nhân bản cơ sở dữ liệu: nếu mỗi thông điệp đại diện cho một thao tác ghi vào cơ sở dữ liệu, và mọi bản sao xử lý các thao tác ghi giống nhau theo cùng một thứ tự, thì các bản sao sẽ duy trì sự nhất quán với nhau (ngoại trừ bất kỳ độ trễ nhân bản tạm thời nào). Nguyên lý này được gọi là **nhân bản máy trạng thái (state machine replication)** [60], và chúng ta sẽ quay lại với nó trong Chương 11.

Tương tự, phát sóng thứ tự toàn phần có thể được sử dụng để triển khai các giao dịch tuần tự hóa: như đã thảo luận trong mục "Thực thi nối tiếp thực sự" (Actual Serial Execution) ở trang 252, nếu mỗi thông điệp đại diện cho một giao dịch tất định (deterministic transaction) được thực thi như một thủ tục lưu trữ (stored procedure), và nếu mọi nút xử lý các thông điệp đó theo cùng một thứ tự, thì các phân vùng và bản sao của cơ sở dữ liệu được giữ nhất quán với nhau [61].

Một khía cạnh quan trọng của phát sóng thứ tự toàn phần là thứ tự được *cố định tại thời điểm các thông điệp được chuyển phát*: một nút không được phép chèn hồi tố một thông điệp vào một vị trí sớm hơn trong thứ tự nếu các thông điệp sau đó đã được chuyển phát rồi. Thực tế này làm cho phát sóng thứ tự toàn phần mạnh hơn việc sắp xếp theo dấu thời gian.

Một cách khác để nhìn nhận phát sóng thứ tự toàn phần là nó giống như một cách tạo ra một **nhật ký (log)** (như trong nhật ký nhân bản, nhật ký giao dịch, hoặc nhật ký ghi trước - write-ahead log): việc chuyển phát một thông điệp giống như việc nối thêm (append) vào nhật ký. Vì tất cả các nút đều phải chuyển phát cùng các thông điệp theo cùng một thứ tự, mọi nút đều có thể đọc nhật ký và thấy cùng một chuỗi thông điệp.

Phát sóng thứ tự toàn phần cũng hữu ích để triển khai một dịch vụ khóa cung cấp *thẻ bài rào chắn (fencing token)* (xem mục "Fencing tokens" ở trang 303). Mọi yêu cầu giành lấy khóa được nối thêm như một thông điệp vào nhật ký, và tất cả các thông điệp đều được đánh số tuần tự theo thứ tự chúng xuất hiện trong nhật ký. Số thứ tự đó khi ấy có thể đóng vai trò như một thẻ bài rào chắn, bởi vì nó tăng đơn điệu. Trong ZooKeeper, số thứ tự này được gọi là `zxid` [15].

#### Triển khai lưu trữ tuyến tính hóa bằng phát sóng thứ tự toàn phần

Như minh họa trong Hình 9-4, trong một hệ thống tuyến tính hóa có một thứ tự toàn phần của các thao tác. Điều đó có nghĩa là tính tuyến tính hóa giống hệt như phát sóng thứ tự toàn phần không? Không hẳn, nhưng có những mối liên hệ mật thiết giữa hai khái niệm này.[^10]

[^10]: Theo nghĩa hình thức, một thanh ghi đọc-ghi tuyến tính hóa là một bài toán "dễ hơn". Phát sóng thứ tự toàn phần tương đương với đồng thuận [67], vốn không có giải pháp tất định trong mô hình dừng-sập bất đồng bộ (asynchronous crash-stop model) [68], trong khi một thanh ghi đọc-ghi tuyến tính hóa có thể được triển khai trong cùng mô hình hệ thống đó [23, 24, 25]. Tuy nhiên, việc hỗ trợ các thao tác nguyên tử như compare-and-set hoặc increment-and-get trong một thanh ghi lại làm cho nó tương đương với đồng thuận [28]. Do đó, bài toán đồng thuận và thanh ghi tuyến tính hóa có liên quan mật thiết với nhau.

Phát sóng thứ tự toàn phần mang tính *bất đồng bộ*: các thông điệp được đảm bảo chuyển phát đáng tin cậy theo một thứ tự cố định, nhưng không có đảm bảo nào về *thời điểm* một thông điệp sẽ được chuyển phát (nên một bên nhận có thể bị tụt lại sau các bên khác). Ngược lại, tính tuyến tính hóa là một đảm bảo về *tính cập nhật*: một thao tác đọc được đảm bảo sẽ thấy giá trị mới nhất vừa được ghi.

Tuy nhiên, nếu bạn có phát sóng thứ tự toàn phần, bạn có thể xây dựng lưu trữ tuyến tính hóa ở bên trên nó. Ví dụ, bạn có thể đảm bảo rằng tên người dùng định danh duy nhất các tài khoản người dùng.

Hãy tưởng tượng rằng đối với mọi tên người dùng khả dĩ, bạn có thể có một thanh ghi tuyến tính hóa với một thao tác compare-and-set nguyên tử. Mọi thanh ghi ban đầu có giá trị `null` (cho biết tên người dùng chưa bị chiếm). Khi một người dùng muốn tạo một tên người dùng, bạn thực thi một thao tác compare-and-set trên thanh ghi dành cho tên người dùng đó, đặt nó thành ID tài khoản người dùng, với điều kiện giá trị trước đó của thanh ghi là `null`. Nếu nhiều người dùng cùng lúc cố gắng giành lấy cùng một tên người dùng, chỉ có một trong các thao tác compare-and-set sẽ thành công, vì những người khác sẽ thấy một giá trị khác `null` (do tính tuyến tính hóa).

Bạn có thể triển khai một thao tác compare-and-set tuyến tính hóa như vậy bằng cách sử dụng phát sóng thứ tự toàn phần như một nhật ký chỉ nối thêm (append-only log) như sau [62, 63]:

1. Nối thêm một thông điệp vào nhật ký, tạm thời chỉ định tên người dùng bạn muốn chiếm.
2. Đọc nhật ký, và chờ cho đến khi thông điệp bạn vừa nối thêm được chuyển phát lại cho chính bạn.[^11]
3. Kiểm tra xem có thông điệp nào đòi tên người dùng mà bạn muốn hay không. Nếu thông điệp *đầu tiên* dành cho tên người dùng bạn mong muốn là thông điệp của chính bạn, thì bạn đã thành công: bạn có thể cam kết yêu cầu chiếm tên người dùng (có lẽ bằng cách nối thêm một thông điệp khác vào nhật ký) và xác nhận với client. Nếu thông điệp đầu tiên dành cho tên người dùng bạn mong muốn là từ một người dùng khác, bạn hủy bỏ thao tác.

[^11]: Nếu bạn không chờ, mà xác nhận thao tác ghi ngay lập tức sau khi nó được đưa vào hàng đợi, bạn sẽ nhận được thứ gì đó tương tự như mô hình nhất quán bộ nhớ của các bộ xử lý x86 đa nhân [43]. Mô hình đó không có tính tuyến tính hóa và cũng không nhất quán tuần tự (sequentially consistent).

Bởi vì các mục nhật ký được chuyển phát tới mọi nút theo cùng một thứ tự, nếu có nhiều thao tác ghi đồng thời, tất cả các nút sẽ nhất trí xem thao tác nào đến trước. Việc chọn thao tác đầu tiên trong số các thao tác ghi xung đột làm người thắng và hủy bỏ các thao tác đến sau đảm bảo rằng tất cả các nút đều nhất trí xem một thao tác ghi đã được cam kết hay bị hủy bỏ. Một cách tiếp cận tương tự có thể được sử dụng để triển khai các giao dịch đa đối tượng tuần tự hóa trên nền một nhật ký [62].

Mặc dù quy trình này đảm bảo các thao tác *ghi* tuyến tính hóa, nó không đảm bảo các thao tác *đọc* tuyến tính hóa — nếu bạn đọc từ một kho lưu trữ được cập nhật bất đồng bộ từ nhật ký, dữ liệu có thể bị cũ. (Nói chính xác, quy trình được mô tả ở đây cung cấp *tính nhất quán tuần tự (sequential consistency)* [47, 64], đôi khi còn gọi là *tính nhất quán dòng thời gian (timeline consistency)* [65, 66], một đảm bảo yếu hơn một chút so với tính tuyến tính hóa.) Để làm cho các thao tác đọc trở nên tuyến tính hóa, có một vài lựa chọn:

- Bạn có thể sắp xếp thứ tự các thao tác đọc thông qua nhật ký bằng cách nối thêm một thông điệp, đọc nhật ký, và thực hiện thao tác đọc thực sự khi thông điệp được chuyển phát lại cho bạn. Vị trí của thông điệp trong nhật ký khi đó định nghĩa thời điểm mà thao tác đọc xảy ra. (Đọc theo đa số - quorum reads trong etcd hoạt động hơi giống thế này [16].)
- Nếu nhật ký cho phép bạn lấy vị trí của thông điệp nhật ký mới nhất theo một cách tuyến tính hóa, bạn có thể truy vấn vị trí đó, chờ cho đến khi tất cả các mục tính đến vị trí đó được chuyển phát tới bạn, rồi mới thực hiện thao tác đọc. (Đây là ý tưởng đằng sau thao tác `sync()` của ZooKeeper [15].)
- Bạn có thể thực hiện thao tác đọc từ một bản sao được cập nhật đồng bộ khi ghi, và do đó chắc chắn là mới nhất. (Kỹ thuật này được sử dụng trong nhân bản chuỗi - chain replication [63]; xem thêm mục "Nghiên cứu về Nhân bản" ở trang 155.)

#### Triển khai phát sóng thứ tự toàn phần bằng lưu trữ tuyến tính hóa

Mục trước đã chỉ ra cách xây dựng một thao tác compare-and-set tuyến tính hóa từ phát sóng thứ tự toàn phần. Chúng ta cũng có thể đảo ngược lại, giả sử rằng chúng ta có lưu trữ tuyến tính hóa, và chỉ ra cách xây dựng phát sóng thứ tự toàn phần từ nó.

Cách dễ nhất là giả sử bạn có một thanh ghi tuyến tính hóa lưu trữ một số nguyên và có một thao tác `increment-and-get` (tăng-và-lấy) nguyên tử [28]. Ngoài ra, một thao tác compare-and-set nguyên tử cũng làm được việc này.

Thuật toán rất đơn giản: đối với mỗi thông điệp bạn muốn gửi qua phát sóng thứ tự toàn phần, bạn thực hiện `increment-and-get` trên số nguyên tuyến tính hóa, rồi gắn giá trị nhận được từ thanh ghi làm số thứ tự cho thông điệp. Sau đó bạn có thể gửi thông điệp đó tới tất cả các nút (gửi lại bất kỳ thông điệp nào bị mất), và các bên nhận sẽ chuyển phát các thông điệp một cách liên tiếp theo số thứ tự.

Lưu ý rằng không giống như dấu thời gian Lamport, các con số bạn nhận được từ việc tăng thanh ghi tuyến tính hóa tạo thành một chuỗi *không có khoảng trống*. Do đó, nếu một nút đã chuyển phát thông điệp 4 và nhận được một thông điệp đến có số thứ tự là 6, nó biết rằng mình phải chờ thông điệp 5 trước khi có thể chuyển phát thông điệp 6. Điều này không xảy ra với dấu thời gian Lamport — thực tế, đây chính là điểm khác biệt mấu chốt giữa phát sóng thứ tự toàn phần và sắp xếp theo dấu thời gian.

Làm một số nguyên tuyến tính hóa với thao tác `increment-and-get` nguyên tử khó đến mức nào? Như thường lệ, nếu mọi thứ không bao giờ hỏng, việc đó sẽ rất dễ: bạn chỉ cần giữ nó trong một biến trên một nút. Vấn đề nằm ở việc xử lý tình huống khi kết nối mạng tới nút đó bị gián đoạn, và khôi phục lại giá trị khi nút đó bị sập [59]. Nói chung, nếu bạn suy nghĩ đủ sâu về các bộ sinh số thứ tự tuyến tính hóa, bạn chắc chắn sẽ đi đến một thuật toán đồng thuận.

Đây không phải là sự trùng hợp ngẫu nhiên: người ta có thể chứng minh rằng một thanh ghi compare-and-set (hoặc increment-and-get) tuyến tính hóa và phát sóng thứ tự toàn phần **đều tương đương với đồng thuận** [28, 67]. Nghĩa là, nếu bạn có thể giải quyết một trong những bài toán này, bạn có thể biến đổi nó thành lời giải cho những bài toán còn lại. Đây quả là một nhận thức sâu sắc và đáng kinh ngạc!

Đã đến lúc trực diện giải quyết bài toán đồng thuận, điều mà chúng ta sẽ làm trong phần còn lại của chương này.

## Giao dịch phân tán và Đồng thuận (Distributed Transactions and Consensus)

Đồng thuận là một trong những bài toán quan trọng và nền tảng nhất trong tính toán phân tán. Thoạt nhìn, nó có vẻ đơn giản: một cách phi hình thức, mục tiêu chỉ là khiến nhiều nút cùng nhất trí về một điều gì đó. Bạn có thể nghĩ rằng việc này hẳn không quá khó. Đáng tiếc là đã có rất nhiều hệ thống lỗi được xây dựng dựa trên niềm tin sai lầm rằng bài toán này dễ giải quyết.

Mặc dù đồng thuận rất quan trọng, mục viết về nó lại xuất hiện ở phần sau của cuốn sách bởi vì chủ đề này khá tinh tế, và để hiểu thấu đáo những sự tinh tế đó đòi hỏi một số kiến thức tiên quyết. Ngay cả trong cộng đồng nghiên cứu học thuật, sự hiểu biết về đồng thuận cũng chỉ dần kết tinh qua nhiều thập kỷ, với rất nhiều hiểu lầm dọc đường. Giờ đây, khi đã thảo luận về nhân bản (Chương 5), giao dịch (Chương 7), mô hình hệ thống (Chương 8), tính tuyến tính hóa và phát sóng thứ tự toàn phần (chương này), chúng ta cuối cùng đã sẵn sàng để giải quyết bài toán đồng thuận.

Có một số tình huống mà việc các nút phải nhất trí với nhau là cực kỳ quan trọng. Ví dụ:

- **Bầu chọn leader (Leader election):** Trong một cơ sở dữ liệu với cơ chế nhân bản đơn leader, tất cả các nút cần phải nhất trí nút nào là leader. Vị trí lãnh đạo có thể bị tranh chấp nếu một số nút không thể giao tiếp với các nút khác do lỗi mạng. Trong trường hợp này, đồng thuận rất quan trọng để tránh một pha chuyển đổi dự phòng tồi tệ, dẫn đến tình huống *split brain* trong đó hai nút cùng tin mình là leader (xem mục "Xử lý sự cố mất nút" ở trang 156). Nếu có hai leader, cả hai sẽ cùng chấp nhận các thao tác ghi và dữ liệu của chúng sẽ phân kỳ, dẫn đến bất nhất quán và mất dữ liệu.
- **Cam kết nguyên tử (Atomic commit):** Trong một cơ sở dữ liệu hỗ trợ các giao dịch trải dài trên nhiều nút hoặc nhiều phân vùng, chúng ta gặp vấn đề là một giao dịch có thể thất bại trên một số nút nhưng lại thành công trên các nút khác. Nếu chúng ta muốn duy trì tính nguyên tử của giao dịch (theo nghĩa của ACID; xem mục "Tính nguyên tử" ở trang 223), chúng ta phải khiến tất cả các nút nhất trí về kết cục của giao dịch: hoặc tất cả đều hủy bỏ/hoàn tác (abort/roll back, nếu có bất cứ điều gì trục trặc) hoặc tất cả đều cam kết (commit, nếu không có gì trục trặc). Trường hợp đồng thuận này được gọi là **bài toán cam kết nguyên tử (atomic commit problem)**.

> **Sự bất khả thi của đồng thuận**
>
> Bạn có thể đã nghe nói về **kết quả FLP** [68] — đặt theo tên các tác giả Fischer, Lynch và Paterson — chứng minh rằng không có thuật toán nào *luôn luôn* có thể đạt được đồng thuận nếu có nguy cơ một nút bị sập. Trong một hệ thống phân tán, chúng ta phải giả định rằng các nút có thể sập, vậy nên đồng thuận đáng tin cậy là bất khả thi. Thế nhưng, chúng ta vẫn đang ngồi đây thảo luận về các thuật toán để đạt được đồng thuận. Chuyện gì đang xảy ra vậy?
>
> Câu trả lời là kết quả FLP được chứng minh trong *mô hình hệ thống bất đồng bộ* (xem mục "Mô hình hệ thống và Thực tế" ở trang 306), một mô hình rất khắt khe giả định một thuật toán tất định không được phép sử dụng bất kỳ đồng hồ hay thời gian chờ (timeout) nào. Nếu thuật toán được phép sử dụng thời gian chờ, hoặc một số cách khác để nhận diện các nút nghi ngờ bị sập (ngay cả khi sự nghi ngờ đó đôi khi sai), thì bài toán đồng thuận trở nên giải được [67]. Ngay cả việc chỉ cho phép thuật toán sử dụng các số ngẫu nhiên cũng đủ để vượt qua kết quả bất khả thi này [69]. Do đó, mặc dù kết quả FLP về sự bất khả thi của đồng thuận có tầm quan trọng lý thuyết rất lớn, các hệ thống phân tán thường vẫn có thể đạt được đồng thuận trong thực tế.

Trong mục này, trước tiên chúng ta sẽ xem xét bài toán cam kết nguyên tử chi tiết hơn. Cụ thể, chúng ta sẽ thảo luận về thuật toán **cam kết hai pha (two-phase commit - 2PC)**, vốn là cách phổ biến nhất để giải quyết cam kết nguyên tử và được triển khai trong nhiều cơ sở dữ liệu, hệ thống nhắn tin và máy chủ ứng dụng khác nhau. Hóa ra 2PC là một dạng thuật toán đồng thuận — nhưng không phải là một thuật toán tốt lắm [70, 71]. Bằng cách rút kinh nghiệm từ 2PC, sau đó chúng ta sẽ tiến tới các thuật toán đồng thuận tốt hơn, chẳng hạn như những thuật toán được sử dụng trong ZooKeeper (Zab) và etcd (Raft).[^12]

[^12]: Cam kết nguyên tử được hình thức hóa hơi khác một chút so với đồng thuận: một giao dịch nguyên tử chỉ có thể cam kết nếu *tất cả* các bên tham gia bỏ phiếu cam kết, và phải hủy bỏ nếu bất kỳ bên tham gia nào cần hủy bỏ. Đồng thuận được phép quyết định bất kỳ giá trị nào được đề xuất bởi một trong các bên tham gia. Tuy nhiên, cam kết nguyên tử và đồng thuận có thể quy giảm về nhau [70, 71]. Cam kết nguyên tử không chặn (nonblocking atomic commit) thì khó hơn đồng thuận — xem mục "Cam kết ba pha" ở trang 359.

### Cam kết nguyên tử và Cam kết hai pha (2PC)

Trong Chương 7, chúng ta đã biết rằng mục đích của tính nguyên tử giao dịch là cung cấp ngữ nghĩa đơn giản trong trường hợp có sự cố xảy ra giữa chừng khi đang thực hiện nhiều thao tác ghi. Kết cục của một giao dịch hoặc là một *cam kết (commit)* thành công, trong trường hợp đó toàn bộ các thao tác ghi của giao dịch được lưu bền vững, hoặc là một *hủy bỏ (abort)*, trong trường hợp đó toàn bộ các thao tác ghi của giao dịch được hoàn tác (tức là hủy đi hoặc vứt bỏ).

Tính nguyên tử ngăn không cho các giao dịch thất bại làm rác cơ sở dữ liệu bằng các kết quả dở dang và trạng thái cập nhật nửa vời. Điều này đặc biệt quan trọng đối với các giao dịch đa đối tượng (xem mục "Các thao tác đơn đối tượng và đa đối tượng" ở trang 228) và các cơ sở dữ liệu duy trì chỉ mục thứ cấp (secondary index). Mỗi chỉ mục thứ cấp là một cấu trúc dữ liệu tách biệt với dữ liệu chính — do đó, nếu bạn sửa đổi một số dữ liệu, thay đổi tương ứng cũng cần được thực hiện trong chỉ mục thứ cấp. Tính nguyên tử đảm bảo rằng chỉ mục thứ cấp luôn nhất quán với dữ liệu chính (nếu chỉ mục trở nên bất nhất quán với dữ liệu chính, nó sẽ không còn hữu ích lắm).

#### Từ cam kết nguyên tử đơn nút đến phân tán

Đối với các giao dịch thực thi trên một nút cơ sở dữ liệu đơn lẻ, tính nguyên tử thường được triển khai bởi bộ máy lưu trữ (storage engine). Khi client yêu cầu nút cơ sở dữ liệu cam kết giao dịch, cơ sở dữ liệu lưu bền vững các thao tác ghi của giao dịch (thường vào một nhật ký ghi trước - write-ahead log; xem mục "Làm cho B-tree đáng tin cậy" ở trang 82) rồi nối thêm một bản ghi cam kết vào nhật ký trên đĩa. Nếu cơ sở dữ liệu bị sập giữa quá trình này, giao dịch sẽ được phục hồi từ nhật ký khi nút khởi động lại: nếu bản ghi cam kết đã được ghi thành công xuống đĩa trước khi sập, giao dịch được coi là đã cam kết; nếu chưa, mọi thao tác ghi từ giao dịch đó sẽ bị hoàn tác.

Do đó, trên một nút đơn lẻ, việc cam kết giao dịch phụ thuộc cốt yếu vào *thứ tự* mà dữ liệu được ghi bền vững xuống đĩa: dữ liệu trước, bản ghi cam kết sau [72]. Thời khắc quyết định xem giao dịch cam kết hay hủy bỏ chính là thời điểm ổ đĩa hoàn tất việc ghi bản ghi cam kết: trước thời điểm đó, vẫn có thể hủy bỏ (do sự cố sập), nhưng sau thời điểm đó, giao dịch đã được cam kết (ngay cả khi cơ sở dữ liệu bị sập). Như vậy, chính một thiết bị đơn lẻ (bộ điều khiển của một ổ đĩa cụ thể, gắn vào một nút cụ thể) là thứ làm cho việc cam kết trở nên nguyên tử.

Tuy nhiên, điều gì xảy ra nếu nhiều nút cùng tham gia vào một giao dịch? Ví dụ, có lẽ bạn có một giao dịch đa đối tượng trong một cơ sở dữ liệu được phân vùng, hoặc một chỉ mục thứ cấp được phân vùng theo từ khóa (term-partitioned secondary index, trong đó mục chỉ mục có thể nằm trên một nút khác với dữ liệu chính; xem mục "Phân vùng và Chỉ mục thứ cấp" ở trang 206). Hầu hết các kho dữ liệu phân tán "NoSQL" không hỗ trợ các giao dịch phân tán như vậy, nhưng nhiều hệ thống quan hệ dạng cụm (clustered relational systems) thì có (xem mục "Giao dịch phân tán trong thực tế" ở trang 360).

Trong những trường hợp này, việc chỉ đơn giản gửi yêu cầu cam kết tới tất cả các nút và cam kết độc lập giao dịch trên từng nút là chưa đủ. Làm như vậy, rất dễ xảy ra tình huống việc cam kết thành công trên một số nút nhưng lại thất bại trên các nút khác, điều này sẽ vi phạm đảm bảo về tính nguyên tử:

- Một số nút có thể phát hiện ra vi phạm ràng buộc hoặc xung đột, khiến việc hủy bỏ trở nên cần thiết, trong khi các nút khác lại có thể cam kết thành công.
- Một số yêu cầu cam kết có thể bị mất trên mạng, cuối cùng bị hủy bỏ do hết thời gian chờ (timeout), trong khi các yêu cầu cam kết khác lại đi qua được.
- Một số nút có thể bị sập trước khi bản ghi cam kết được ghi hoàn chỉnh và hoàn tác khi phục hồi, trong khi các nút khác cam kết thành công.

Nếu một số nút cam kết giao dịch nhưng các nút khác lại hủy bỏ nó, các nút sẽ trở nên bất nhất quán với nhau (như trong Hình 7-3). Và một khi giao dịch đã được cam kết trên một nút, nó không thể bị rút lại nữa nếu sau đó hóa ra nó đã bị hủy bỏ trên một nút khác. Vì lý do này, một nút chỉ được phép cam kết một khi nó *chắc chắn rằng tất cả các nút khác trong giao dịch cũng sẽ cam kết*.

Một cam kết giao dịch phải mang tính *không thể thu hồi (irrevocable)* — bạn không được phép đổi ý và hủy bỏ hồi tố một giao dịch sau khi nó đã được cam kết. Lý do cho quy tắc này là một khi dữ liệu đã được cam kết, nó trở nên hiển thị với các giao dịch khác, và do đó các client khác có thể bắt đầu dựa vào dữ liệu đó; nguyên lý này tạo thành nền tảng của mức cô lập *đọc dữ liệu đã cam kết (read committed)*, đã thảo luận trong mục "Read Committed" ở trang 234. Nếu một giao dịch được phép hủy bỏ sau khi cam kết, bất kỳ giao dịch nào đã đọc dữ liệu cam kết đó sẽ dựa trên dữ liệu bị tuyên bố hồi tố là chưa từng tồn tại — nên chúng cũng phải bị hoàn tác theo. (Có thể hủy bỏ hiệu ứng của một giao dịch đã cam kết sau này bằng một giao dịch khác, gọi là *giao dịch bù trừ (compensating transaction)* [73, 74]. Tuy nhiên, từ góc nhìn của cơ sở dữ liệu thì đây là một giao dịch tách biệt, và do đó mọi yêu cầu đúng đắn xuyên giao dịch là vấn đề của ứng dụng.)

#### Giới thiệu về cam kết hai pha (2PC)

**Cam kết hai pha (Two-phase commit - 2PC)** là một thuật toán nhằm đạt được cam kết giao dịch nguyên tử trên nhiều nút — tức là đảm bảo rằng hoặc tất cả các nút đều cam kết, hoặc tất cả các nút đều hủy bỏ. Đây là một thuật toán kinh điển trong cơ sở dữ liệu phân tán [13, 35, 75]. 2PC được sử dụng nội bộ trong một số cơ sở dữ liệu và cũng được cung cấp cho các ứng dụng dưới dạng giao dịch XA [76, 77] (được hỗ trợ bởi Java Transaction API chẳng hạn) hoặc thông qua WS-AtomicTransaction cho các dịch vụ web SOAP [78, 79].

Luồng cơ bản của 2PC được minh họa trong Hình 9-9. Thay vì một yêu cầu cam kết duy nhất, như với giao dịch đơn nút, quy trình cam kết/hủy bỏ trong 2PC được chia thành hai pha (do đó có tên gọi như vậy).

> - `Application` -> `Coordinator`: bắt đầu giao dịch
> - `Application` -> `Database 1`: `write data` (giữ khóa)
> - `Application` -> `Database 2`: `write data` (giữ khóa)
> - **Pha 1:** `Coordinator` gửi `prepare` tới `Database 1` và `Database 2` -> cả hai trả lời `yes`
> - **Pha 2:** `Coordinator` gửi `commit` tới `Database 1` và `Database 2` -> cả hai cam kết và giải phóng khóa
>
![Hình 9-9](images/fig_9_9.png)

> **Hình 9-9.** Một lần thực thi thành công của cam kết hai pha (2PC).

> **Đừng nhầm lẫn giữa 2PC và 2PL**
>
> Cam kết hai pha (2PC) và khóa hai pha (Two-Phase Locking - 2PL, xem trang 257) là hai thứ hoàn toàn khác nhau. 2PC cung cấp cam kết nguyên tử trong cơ sở dữ liệu phân tán, trong khi 2PL cung cấp tính cô lập tuần tự hóa. Để tránh nhầm lẫn, tốt nhất là coi chúng như hai khái niệm hoàn toàn tách biệt và bỏ qua sự tương đồng đáng tiếc trong tên gọi.

2PC sử dụng một thành phần mới thường không xuất hiện trong các giao dịch đơn nút: một **bộ điều phối (coordinator)** (còn được gọi là *trình quản lý giao dịch - transaction manager*). Bộ điều phối thường được triển khai như một thư viện nằm trong cùng tiến trình ứng dụng đang yêu cầu giao dịch (ví dụ: được nhúng trong một Java EE container), nhưng nó cũng có thể là một tiến trình hoặc dịch vụ riêng biệt. Ví dụ về các bộ điều phối như vậy bao gồm Narayana, JOTM, BTM hoặc MSDTC.

Một giao dịch 2PC bắt đầu bằng việc ứng dụng đọc và ghi dữ liệu trên nhiều nút cơ sở dữ liệu như bình thường. Chúng ta gọi các nút cơ sở dữ liệu này là các **bên tham gia (participant)** trong giao dịch. Khi ứng dụng sẵn sàng cam kết, bộ điều phối bắt đầu **pha 1**: nó gửi một yêu cầu `prepare` (chuẩn bị) tới từng nút, hỏi xem liệu chúng có khả năng cam kết hay không. Bộ điều phối sau đó theo dõi phản hồi từ các bên tham gia:

- Nếu *tất cả* các bên tham gia trả lời "có" (yes), cho biết họ đã sẵn sàng cam kết, thì bộ điều phối gửi đi yêu cầu `commit` (cam kết) trong **pha 2**, và việc cam kết thực sự diễn ra.
- Nếu *bất kỳ* bên tham gia nào trả lời "không" (no), bộ điều phối gửi yêu cầu `abort` (hủy bỏ) tới tất cả các nút trong **pha 2**.

Quy trình này hơi giống nghi lễ kết hôn truyền thống trong văn hóa phương Tây: vị mục sư hỏi riêng cô dâu và chú rể xem mỗi người có muốn cưới người kia không, và thường nhận được câu trả lời "Con đồng ý" (I do) từ cả hai. Sau khi nhận được cả hai sự xác nhận, vị mục sư tuyên bố cặp đôi thành vợ chồng: giao dịch được cam kết, và tin vui được phát đi cho toàn thể quan khách. Nếu cô dâu hoặc chú rể không nói "có", buổi lễ bị hủy bỏ [73].

#### Một hệ thống của những lời hứa

Từ mô tả ngắn gọn này, có thể chưa rõ tại sao cam kết hai pha lại đảm bảo tính nguyên tử, trong khi cam kết một pha trên nhiều nút thì không. Chắc chắn là các yêu cầu `prepare` và `commit` cũng có thể dễ dàng bị mất trong trường hợp hai pha chứ. Điều gì làm cho 2PC trở nên khác biệt? Để hiểu tại sao nó hoạt động, chúng ta phải phân tích quy trình chi tiết hơn một chút:

1. Khi ứng dụng muốn bắt đầu một giao dịch phân tán, nó yêu cầu một *ID giao dịch (transaction ID)* từ bộ điều phối. ID giao dịch này là duy nhất trên toàn cục.
2. Ứng dụng bắt đầu một giao dịch đơn nút trên mỗi bên tham gia, và gắn ID giao dịch duy nhất toàn cục đó vào giao dịch đơn nút này. Mọi thao tác đọc và ghi được thực hiện trong một trong các giao dịch đơn nút này. Nếu có bất kỳ trục trặc nào xảy ra ở giai đoạn này (ví dụ: một nút bị sập hoặc một yêu cầu hết thời gian chờ), bộ điều phối hoặc bất kỳ bên tham gia nào đều có thể hủy bỏ.
3. Khi ứng dụng sẵn sàng cam kết, bộ điều phối gửi một yêu cầu `prepare` tới tất cả các bên tham gia, gắn thẻ ID giao dịch toàn cục. Nếu bất kỳ yêu cầu nào trong số này thất bại hoặc hết thời gian chờ, bộ điều phối gửi yêu cầu `abort` cho ID giao dịch đó tới tất cả các bên tham gia.
4. Khi một bên tham gia nhận được yêu cầu `prepare`, nó đảm bảo rằng mình chắc chắn có thể cam kết giao dịch trong mọi tình huống. Điều này bao gồm việc ghi toàn bộ dữ liệu giao dịch xuống đĩa (sự cố sập, mất điện hoặc hết dung lượng đĩa không phải là cái cớ chấp nhận được để từ chối cam kết sau này), và kiểm tra mọi xung đột hay vi phạm ràng buộc. Bằng cách trả lời "có" với bộ điều phối, nút *hứa* sẽ cam kết giao dịch mà không có lỗi nếu được yêu cầu. Nói cách khác, bên tham gia từ bỏ quyền hủy bỏ giao dịch, nhưng vẫn chưa thực sự cam kết nó.
5. Khi bộ điều phối đã nhận được phản hồi cho tất cả các yêu cầu `prepare`, nó đưa ra quyết định dứt khoát về việc cam kết hay hủy bỏ giao dịch (chỉ cam kết nếu tất cả các bên tham gia đều bỏ phiếu "có"). Bộ điều phối phải ghi quyết định đó vào nhật ký giao dịch của mình trên đĩa để biết mình đã quyết định thế nào trong trường hợp sau đó nó bị sập. Đây được gọi là **điểm cam kết (commit point)**.
6. Một khi quyết định của bộ điều phối đã được ghi xuống đĩa, yêu cầu `commit` hoặc `abort` được gửi tới tất cả các bên tham gia. Nếu yêu cầu này thất bại hoặc hết thời gian chờ, bộ điều phối phải *thử lại mãi mãi* cho đến khi thành công. Không thể quay đầu lại được nữa: nếu quyết định là cam kết, quyết định đó phải được thực thi, bất kể mất bao nhiêu lần thử lại. Nếu một bên tham gia đã bị sập trong lúc đó, giao dịch sẽ được cam kết khi nó phục hồi — vì bên tham gia đã bỏ phiếu "có", nó không thể từ chối cam kết khi phục hồi.

Như vậy, giao thức chứa đựng hai "điểm không thể quay đầu" (points of no return) cốt yếu: khi một bên tham gia bỏ phiếu "có", nó hứa rằng chắc chắn sẽ có thể cam kết sau này (mặc dù bộ điều phối vẫn có thể chọn hủy bỏ); và một khi bộ điều phối đã quyết định, quyết định đó là không thể thu hồi. Những lời hứa đó đảm bảo tính nguyên tử của 2PC. (Cam kết nguyên tử đơn nút gộp hai sự kiện này thành một: ghi bản ghi cam kết vào nhật ký giao dịch.)

Quay lại phép ẩn dụ đám cưới, trước khi nói "Con đồng ý", bạn và cô dâu/chú rể của bạn có quyền tự do hủy bỏ giao dịch bằng cách nói "Còn lâu!" (hoặc đại loại thế). Tuy nhiên, sau khi nói "Con đồng ý", bạn không thể rút lại tuyên bố đó. Nếu bạn ngất xỉu sau khi nói "Con đồng ý" và không nghe thấy mục sư nói câu "Các con chính thức trở thành vợ chồng", điều đó không làm thay đổi sự thật là giao dịch đã được cam kết. Khi bạn tỉnh lại sau đó, bạn có thể biết mình đã kết hôn hay chưa bằng cách hỏi mục sư về trạng thái của ID giao dịch toàn cục của mình, hoặc bạn có thể chờ lần thử lại tiếp theo của mục sư cho yêu cầu cam kết (vì việc thử lại vẫn tiếp tục diễn ra trong suốt khoảng thời gian bạn bất tỉnh).

#### Sự cố bộ điều phối (Coordinator failure)

Chúng ta đã thảo luận điều gì xảy ra nếu một trong các bên tham gia hoặc mạng gặp sự cố trong quá trình 2PC: nếu bất kỳ yêu cầu `prepare` nào thất bại hoặc hết thời gian chờ, bộ điều phối sẽ hủy bỏ giao dịch; nếu bất kỳ yêu cầu `commit` hoặc `abort` nào thất bại, bộ điều phối sẽ thử lại chúng vô thời hạn. Tuy nhiên, điều gì xảy ra nếu *bộ điều phối bị sập* thì lại ít rõ ràng hơn.

Nếu bộ điều phối gặp sự cố *trước khi* gửi các yêu cầu `prepare`, một bên tham gia có thể an toàn hủy bỏ giao dịch. Nhưng một khi bên tham gia đã nhận được yêu cầu `prepare` và bỏ phiếu "có", nó không còn có thể đơn phương hủy bỏ được nữa — nó phải chờ nghe phản hồi từ bộ điều phối xem giao dịch đã được cam kết hay bị hủy bỏ. Nếu bộ điều phối bị sập hoặc mạng gặp sự cố tại thời điểm này, bên tham gia không thể làm gì khác ngoài việc *chờ đợi*. Giao dịch của một bên tham gia ở trạng thái này được gọi là **đang nghi ngờ (in doubt)** hoặc **bất định (uncertain)**.

Tình huống này được minh họa trong Hình 9-10. Trong ví dụ cụ thể này, bộ điều phối thực chất đã quyết định cam kết, và `Database 2` đã nhận được yêu cầu `commit`. Tuy nhiên, bộ điều phối bị sập trước khi kịp gửi yêu cầu `commit` tới `Database 1`, và vì vậy `Database 1` không biết nên cam kết hay hủy bỏ. Ngay cả thời gian chờ (timeout) cũng không giúp ích gì ở đây: nếu `Database 1` đơn phương hủy bỏ sau khi hết thời gian chờ, nó sẽ rơi vào trạng thái bất nhất quán với `Database 2`, vốn đã cam kết. Tương tự, việc đơn phương cam kết cũng không an toàn, vì một bên tham gia khác có thể đã hủy bỏ.

> - `Coordinator` gửi `prepare` tới `Database 1` và `Database 2` -> cả hai trả lời `yes`
> - **Pha 2:** `Coordinator` gửi `commit` tới `Database 2`, sau đó **crashed** (bị sập) trước khi gửi tới `Database 1` -> `Database 1` rơi vào trạng thái *in doubt* (không biết nên cam kết hay hủy bỏ).
>
![Hình 9-10](images/fig_9_10.png)

> **Hình 9-10.** Bộ điều phối bị sập sau khi các bên tham gia bỏ phiếu "có". Database 1 không biết nên cam kết hay hủy bỏ.

Nếu không nghe được tin từ bộ điều phối, bên tham gia không có cách nào biết nên cam kết hay hủy bỏ. Về nguyên tắc, các bên tham gia có thể giao tiếp với nhau để tìm hiểu xem mỗi bên đã bỏ phiếu thế nào và đi đến một thỏa thuận nào đó, nhưng điều đó *không* phải là một phần của giao thức 2PC.

Cách duy nhất để 2PC có thể hoàn tất là chờ bộ điều phối phục hồi. Đây là lý do tại sao bộ điều phối phải ghi quyết định cam kết hoặc hủy bỏ của mình vào một nhật ký giao dịch trên đĩa trước khi gửi yêu cầu `commit` hoặc `abort` tới các bên tham gia: khi bộ điều phối phục hồi, nó xác định trạng thái của tất cả các giao dịch đang nghi ngờ bằng cách đọc nhật ký giao dịch của mình. Bất kỳ giao dịch nào không có bản ghi cam kết trong nhật ký của bộ điều phối đều bị hủy bỏ. Do đó, điểm cam kết của 2PC thực chất quy về một cam kết nguyên tử đơn nút thông thường trên bộ điều phối.

#### Cam kết ba pha (Three-phase commit - 3PC)

Cam kết hai pha được gọi là một giao thức cam kết nguyên tử *gây chặn (blocking)* do thực tế là 2PC có thể bị kẹt lại để chờ bộ điều phối phục hồi. Về mặt lý thuyết, có thể làm cho một giao thức cam kết nguyên tử trở nên *không gây chặn (nonblocking)*, để nó không bị kẹt nếu một nút gặp sự cố. Tuy nhiên, làm cho điều này hoạt động trong thực tế lại không hề đơn giản.

Như một giải pháp thay thế cho 2PC, một thuật toán gọi là **cam kết ba pha (three-phase commit - 3PC)** đã được đề xuất [13, 80]. Tuy nhiên, 3PC giả định một mạng lưới có độ trễ bị chặn (bounded delay) và các nút có thời gian phản hồi bị chặn; trong hầu hết các hệ thống thực tế với độ trễ mạng không giới hạn và sự tạm dừng tiến trình (xem Chương 8), nó không thể đảm bảo tính nguyên tử.

Nói chung, cam kết nguyên tử không gây chặn đòi hỏi một *bộ phát hiện lỗi hoàn hảo (perfect failure detector)* [67, 71] — tức là một cơ chế đáng tin cậy để cho biết liệu một nút đã bị sập hay chưa. Trong một mạng lưới có độ trễ không giới hạn, thời gian chờ không phải là một bộ phát hiện lỗi đáng tin cậy, bởi vì một yêu cầu có thể hết thời gian chờ do sự cố mạng ngay cả khi không có nút nào bị sập. Vì lý do này, 2PC vẫn tiếp tục được sử dụng, bất chấp vấn đề đã biết về sự cố bộ điều phối.

### Giao dịch phân tán trong thực tế

Các giao dịch phân tán, đặc biệt là những giao dịch được triển khai bằng cam kết hai pha, có tiếng xấu lẫn lộn. Một mặt, chúng được coi là cung cấp một đảm bảo an toàn quan trọng mà khó có thể đạt được theo cách khác; mặt khác, chúng bị chỉ trích vì gây ra các vấn đề vận hành, hủy hoại hiệu năng, và hứa hẹn nhiều hơn những gì chúng có thể mang lại [81, 82, 83, 84]. Nhiều dịch vụ đám mây chọn không triển khai giao dịch phân tán do các vấn đề vận hành mà chúng gây ra [85, 86].

Một số bản triển khai giao dịch phân tán mang lại tổn thất hiệu năng rất nặng nề — ví dụ, các giao dịch phân tán trong MySQL được báo cáo là chậm hơn gấp 10 lần so với các giao dịch đơn nút [87], nên không có gì ngạc nhiên khi mọi người khuyên tránh sử dụng chúng. Phần lớn chi phí hiệu năng cố hữu trong cam kết hai pha là do việc ép ghi xuống đĩa (`fsync`) bổ sung cần thiết cho việc phục hồi sau sự cố [88], và các vòng khứ hồi mạng (network round-trip) bổ sung.

Tuy nhiên, thay vì bác bỏ hoàn toàn giao dịch phân tán, chúng ta nên xem xét chúng chi tiết hơn một chút, vì có những bài học quan trọng cần rút ra từ chúng. Trước hết, chúng ta nên phân biệt chính xác ý nghĩa của "giao dịch phân tán". Hai loại giao dịch phân tán khá khác nhau thường bị đánh đồng với nhau:

- **Giao dịch phân tán nội bộ cơ sở dữ liệu (Database-internal distributed transactions):** Một số cơ sở dữ liệu phân tán (tức là các cơ sở dữ liệu sử dụng nhân bản và phân vùng trong cấu hình tiêu chuẩn của chúng) hỗ trợ các giao dịch nội bộ giữa các nút của chính cơ sở dữ liệu đó. Ví dụ, VoltDB và bộ máy lưu trữ NDB của MySQL Cluster có hỗ trợ giao dịch nội bộ như vậy. Trong trường hợp này, tất cả các nút tham gia giao dịch đều đang chạy cùng một phần mềm cơ sở dữ liệu.
- **Giao dịch phân tán không đồng nhất (Heterogeneous distributed transactions):** Trong một giao dịch không đồng nhất, các bên tham gia là hai hoặc nhiều công nghệ khác nhau: ví dụ, hai cơ sở dữ liệu từ các nhà cung cấp khác nhau, hoặc thậm chí các hệ thống không phải cơ sở dữ liệu như trình môi giới thông điệp (message broker). Một giao dịch phân tán xuyên suốt các hệ thống này phải đảm bảo cam kết nguyên tử, mặc dù bên trong các hệ thống có thể hoàn toàn khác biệt nhau.

Các giao dịch nội bộ cơ sở dữ liệu không cần phải tương thích với bất kỳ hệ thống nào khác, vì vậy chúng có thể sử dụng bất kỳ giao thức nào và áp dụng các tối ưu hóa dành riêng cho công nghệ cụ thể đó. Vì lý do ấy, các giao dịch phân tán nội bộ cơ sở dữ liệu thường có thể hoạt động khá tốt. Mặt khác, các giao dịch trải dài trên các công nghệ không đồng nhất lại thách thức hơn nhiều.

#### Xử lý thông điệp đúng một lần (Exactly-once message processing)

Các giao dịch phân tán không đồng nhất cho phép tích hợp các hệ thống đa dạng theo những cách mạnh mẽ. Ví dụ, một thông điệp từ hàng đợi thông điệp có thể được xác nhận là đã xử lý *nếu và chỉ nếu* giao dịch cơ sở dữ liệu để xử lý thông điệp đó được cam kết thành công. Điều này được triển khai bằng cách cam kết nguyên tử việc xác nhận thông điệp và các thao tác ghi cơ sở dữ liệu trong một giao dịch duy nhất. Với sự hỗ trợ của giao dịch phân tán, điều này hoàn toàn khả thi, ngay cả khi trình môi giới thông điệp và cơ sở dữ liệu là hai công nghệ không liên quan chạy trên các máy khác nhau.

Nếu việc chuyển phát thông điệp hoặc giao dịch cơ sở dữ liệu thất bại, cả hai đều bị hủy bỏ, và do đó trình môi giới thông điệp có thể an toàn chuyển phát lại thông điệp sau đó. Như vậy, bằng cách cam kết nguyên tử thông điệp và các tác dụng phụ (side effects) của việc xử lý nó, chúng ta có thể đảm bảo rằng thông điệp thực tế được xử lý *đúng một lần (effectively processed exactly once)*, ngay cả khi nó đòi hỏi vài lần thử lại trước khi thành công. Việc hủy bỏ sẽ loại bỏ mọi tác dụng phụ của giao dịch mới hoàn thành một phần.

Tuy nhiên, một giao dịch phân tán như vậy chỉ khả thi nếu tất cả các hệ thống bị ảnh hưởng bởi giao dịch đều có thể sử dụng cùng một giao thức cam kết nguyên tử. Chẳng hạn, giả sử một tác dụng phụ của việc xử lý thông điệp là gửi email, và máy chủ email không hỗ trợ cam kết hai pha: có thể xảy ra trường hợp email bị gửi hai lần trở lên nếu quá trình xử lý thông điệp thất bại và được thử lại. Nhưng nếu mọi tác dụng phụ của việc xử lý thông điệp đều được hoàn tác khi giao dịch bị hủy bỏ, thì bước xử lý có thể được thử lại một cách an toàn như thể chưa có gì xảy ra. Chúng ta sẽ quay lại chủ đề xử lý thông điệp đúng một lần trong Chương 11. Trước tiên, hãy xem xét giao thức cam kết nguyên tử cho phép các giao dịch phân tán không đồng nhất như vậy.

#### Giao dịch XA (XA transactions)

*X/Open XA* (viết tắt của *eXtended Architecture*) là một tiêu chuẩn để triển khai cam kết hai pha xuyên suốt các công nghệ không đồng nhất [76, 77]. Nó được giới thiệu vào năm 1991 và đã được triển khai rộng rãi: XA được hỗ trợ bởi nhiều cơ sở dữ liệu quan hệ truyền thống (bao gồm PostgreSQL, MySQL, DB2, SQL Server và Oracle) và các trình môi giới thông điệp (bao gồm ActiveMQ, HornetQ, MSMQ và IBM MQ).

XA *không* phải là một giao thức mạng — nó chỉ đơn thuần là một C API để giao tiếp với một bộ điều phối giao dịch. Các bản liên kết (binding) cho API này tồn tại ở các ngôn ngữ khác; ví dụ, trong thế giới ứng dụng Java EE, giao dịch XA được triển khai bằng Java Transaction API (JTA), vốn lần lượt được hỗ trợ bởi nhiều trình điều khiển (driver) cho cơ sở dữ liệu dùng Java Database Connectivity (JDBC) và các trình điều khiển cho trình môi giới thông điệp dùng API Java Message Service (JMS).

XA giả định rằng ứng dụng của bạn sử dụng một trình điều khiển mạng hoặc thư viện client để giao tiếp với các cơ sở dữ liệu hoặc dịch vụ nhắn tin tham gia. Nếu trình điều khiển hỗ trợ XA, điều đó có nghĩa là nó gọi XA API để tìm hiểu xem một thao tác có nên là một phần của giao dịch phân tán hay không — và nếu có, nó gửi thông tin cần thiết tới máy chủ cơ sở dữ liệu. Trình điều khiển cũng cung cấp các hàm gọi lại (callback) để thông qua đó bộ điều phối có thể yêu cầu bên tham gia chuẩn bị (`prepare`), cam kết (`commit`) hoặc hủy bỏ (`abort`).

Bộ điều phối giao dịch triển khai XA API. Tiêu chuẩn không quy định cách nó phải được triển khai, nhưng trong thực tế bộ điều phối thường chỉ là một thư viện được nạp vào *cùng tiến trình với ứng dụng* đang phát sinh giao dịch (chứ không phải một dịch vụ riêng biệt). Nó theo dõi các bên tham gia trong một giao dịch, thu thập phản hồi của các bên tham gia sau khi yêu cầu họ chuẩn bị (thông qua một lời gọi ngược vào trình điều khiển), và sử dụng một nhật ký trên đĩa cục bộ để theo dõi quyết định cam kết/hủy bỏ cho từng giao dịch.

Nếu tiến trình ứng dụng bị sập, hoặc máy chủ chạy ứng dụng bị chết, bộ điều phối cũng đi theo nó. Mọi bên tham gia có các giao dịch đã chuẩn bị nhưng chưa cam kết khi đó đều bị mắc kẹt ở trạng thái đang nghi ngờ (in doubt). Vì nhật ký của bộ điều phối nằm trên đĩa cục bộ của máy chủ ứng dụng, máy chủ đó phải được khởi động lại, và thư viện điều phối phải đọc nhật ký để phục hồi kết cục cam kết/hủy bỏ của từng giao dịch. Chỉ khi đó bộ điều phối mới có thể sử dụng các hàm gọi lại XA của trình điều khiển cơ sở dữ liệu để yêu cầu các bên tham gia cam kết hoặc hủy bỏ một cách thích hợp. Máy chủ cơ sở dữ liệu không thể liên hệ trực tiếp với bộ điều phối, vì mọi giao tiếp đều phải đi qua thư viện client của nó.

#### Giữ khóa trong khi đang nghi ngờ

Tại sao chúng ta lại quan tâm nhiều đến việc một giao dịch bị mắc kẹt ở trạng thái đang nghi ngờ? Chẳng lẽ phần còn lại của hệ thống không thể cứ tiếp tục công việc của mình, và mặc kệ giao dịch đang nghi ngờ đó rồi nó sẽ được dọn dẹp sau sao?

Vấn đề nằm ở **việc khóa (locking)**. Như đã thảo luận trong mục "Read Committed" ở trang 234, các giao dịch cơ sở dữ liệu thường chiếm một khóa độc quyền cấp độ hàng (row-level exclusive lock) trên bất kỳ hàng nào chúng sửa đổi, để ngăn chặn ghi bẩn (dirty writes). Ngoài ra, nếu bạn muốn có tính cô lập tuần tự hóa, một cơ sở dữ liệu sử dụng khóa hai pha (2PL) cũng sẽ phải chiếm một khóa chia sẻ (shared lock) trên bất kỳ hàng nào được giao dịch đọc (xem trang 257).

Cơ sở dữ liệu không thể giải phóng các khóa đó cho đến khi giao dịch cam kết hoặc hủy bỏ (được minh họa bằng vùng tô đậm trong Hình 9-9). Do đó, khi sử dụng cam kết hai pha, một giao dịch phải giữ chặt các khóa trong suốt khoảng thời gian nó đang ở trạng thái nghi ngờ. Nếu bộ điều phối bị sập và mất 20 phút để khởi động lại, các khóa đó sẽ bị giữ suốt 20 phút. Nếu nhật ký của bộ điều phối bị mất hoàn toàn vì lý do nào đó, các khóa đó sẽ bị giữ *mãi mãi* — hoặc ít nhất là cho đến khi tình huống được quản trị viên giải quyết thủ công.

Trong khi các khóa đó bị giữ, không có giao dịch nào khác có thể sửa đổi các hàng đó. Tùy thuộc vào cơ sở dữ liệu, các giao dịch khác thậm chí có thể bị chặn không cho đọc các hàng đó. Như vậy, các giao dịch khác không thể cứ thế tiếp tục công việc của mình — nếu chúng muốn truy cập vào cùng dữ liệu đó, chúng sẽ bị chặn. Điều này có thể khiến phần lớn ứng dụng của bạn trở nên không sẵn sàng cho đến khi giao dịch đang nghi ngờ được giải quyết.

#### Phục hồi sau sự cố bộ điều phối

Về lý thuyết, nếu bộ điều phối bị sập và được khởi động lại, nó sẽ phục hồi sạch sẽ trạng thái của mình từ nhật ký và giải quyết mọi giao dịch đang nghi ngờ. Tuy nhiên, trong thực tế, **các giao dịch đang nghi ngờ bị mồ côi (orphaned in-doubt transactions)** thực sự có xảy ra [89, 90] — tức là các giao dịch mà bộ điều phối không thể quyết định kết cục vì bất kỳ lý do gì (ví dụ: vì nhật ký giao dịch đã bị mất hoặc bị hỏng do lỗi phần mềm). Những giao dịch này không thể được giải quyết tự động, nên chúng nằm lì mãi mãi trong cơ sở dữ liệu, giữ khóa và chặn các giao dịch khác.

Ngay cả việc khởi động lại máy chủ cơ sở dữ liệu cũng không khắc phục được vấn đề này, vì một bản triển khai 2PC chuẩn xác phải bảo toàn các khóa của một giao dịch đang nghi ngờ ngay cả qua các lần khởi động lại (nếu không nó sẽ có nguy cơ vi phạm đảm bảo tính nguyên tử). Đó là một tình huống tiến thoái lưỡng nan.

Lối thoát duy nhất là để quản trị viên quyết định thủ công xem nên cam kết hay hoàn tác các giao dịch đó. Quản trị viên phải kiểm tra các bên tham gia của từng giao dịch đang nghi ngờ, xác định xem có bên tham gia nào đã cam kết hoặc hủy bỏ hay chưa, rồi áp dụng cùng kết cục đó cho các bên tham gia còn lại. Việc giải quyết vấn đề có thể đòi hỏi rất nhiều công sức thủ công, và nhiều khả năng phải được thực hiện dưới áp lực căng thẳng và thời gian gấp gáp trong một sự cố gián đoạn sản xuất nghiêm trọng (nếu không, tại sao bộ điều phối lại rơi vào trạng thái tồi tệ đến vậy?).

Nhiều bản triển khai XA có một cửa thoát hiểm khẩn cấp gọi là **quyết định heuristic (heuristic decisions)**: cho phép một bên tham gia đơn phương quyết định hủy bỏ hoặc cam kết một giao dịch đang nghi ngờ mà không cần quyết định dứt khoát từ bộ điều phối [76, 77, 91]. Nói cho rõ ràng, *heuristic* ở đây là một cách nói giảm nói tránh cho việc *có thể phá vỡ tính nguyên tử*, vì nó vi phạm hệ thống các lời hứa trong cam kết hai pha. Do đó, các quyết định heuristic chỉ dành cho việc thoát khỏi các tình huống thảm họa, chứ không phải để sử dụng thường xuyên.

#### Những hạn chế của giao dịch phân tán

Các giao dịch XA giải quyết bài toán thực tế và quan trọng là giữ cho nhiều hệ thống dữ liệu tham gia nhất quán với nhau, nhưng như chúng ta đã thấy, chúng cũng mang lại những vấn đề vận hành nghiêm trọng. Đặc biệt, nhận thức cốt lõi là bản thân bộ điều phối giao dịch cũng là một dạng cơ sở dữ liệu (nơi lưu trữ kết cục giao dịch), và do vậy nó cần được tiếp cận với sự cẩn trọng tương tự như bất kỳ cơ sở dữ liệu quan trọng nào khác:

- Nếu bộ điều phối không được nhân bản mà chỉ chạy trên một máy đơn lẻ, nó là một điểm lỗi đơn lẻ (SPOF) cho toàn bộ hệ thống (vì sự cố của nó khiến các máy chủ ứng dụng khác bị chặn trên các khóa đang bị giữ bởi giao dịch đang nghi ngờ). Đáng ngạc nhiên là nhiều bản triển khai bộ điều phối không có tính sẵn sàng cao theo mặc định, hoặc chỉ có hỗ trợ nhân bản sơ sài.
- Nhiều ứng dụng phía máy chủ được phát triển theo mô hình phi trạng thái (stateless, như được HTTP ưa chuộng), với toàn bộ trạng thái bền vững được lưu trong cơ sở dữ liệu, điều này có lợi thế là các máy chủ ứng dụng có thể được thêm vào và gỡ bỏ tùy ý. Tuy nhiên, khi bộ điều phối là một phần của máy chủ ứng dụng, nó làm thay đổi bản chất của việc triển khai. Đột nhiên, nhật ký của bộ điều phối trở thành một phần cốt yếu của trạng thái hệ thống bền vững — quan trọng ngang hàng với chính các cơ sở dữ liệu, vì nhật ký bộ điều phối là bắt buộc để phục hồi các giao dịch đang nghi ngờ sau một sự cố sập. Các máy chủ ứng dụng như vậy không còn phi trạng thái nữa.
- Vì XA cần tương thích với một loạt các hệ thống dữ liệu rộng lớn, nó tất yếu là một mẫu số chung thấp nhất. Ví dụ, nó không thể phát hiện tắc nghẽn (deadlock) xuyên suốt các hệ thống khác nhau (vì điều đó đòi hỏi một giao thức chuẩn hóa để các hệ thống trao đổi thông tin về các khóa mà mỗi giao dịch đang chờ), và nó không hoạt động với SSI (xem trang 261), vì điều đó đòi hỏi một giao thức để nhận diện xung đột xuyên suốt các hệ thống khác nhau.
- Đối với các giao dịch phân tán nội bộ cơ sở dữ liệu (không phải XA), các hạn chế không lớn đến thế — ví dụ, một phiên bản phân tán của SSI là hoàn toàn khả thi. Tuy nhiên, vẫn còn vấn đề là để 2PC cam kết thành công một giao dịch, *tất cả* các bên tham gia đều phải phản hồi. Hệ quả là nếu bất kỳ phần nào của hệ thống bị hỏng, giao dịch cũng thất bại theo. Các giao dịch phân tán do đó có xu hướng khuếch đại lỗi, đi ngược lại mục tiêu xây dựng các hệ thống chịu lỗi của chúng ta.

Những sự thật này có nghĩa là chúng ta nên từ bỏ mọi hy vọng giữ cho nhiều hệ thống nhất quán với nhau không? Không hẳn — có những phương pháp thay thế cho phép chúng ta đạt được điều tương tự mà không phải chịu nỗi đau của các giao dịch phân tán không đồng nhất. Chúng ta sẽ quay lại với chúng trong Chương 11 và 12. Nhưng trước tiên, chúng ta nên hoàn tất chủ đề về đồng thuận.

### Đồng thuận chịu lỗi (Fault-Tolerant Consensus)

Một cách phi hình thức, đồng thuận nghĩa là khiến nhiều nút cùng nhất trí về một điều gì đó. Chẳng hạn, nếu nhiều người cùng lúc cố gắng đặt chỗ ngồi cuối cùng trên máy bay, hoặc cùng một chỗ ngồi trong rạp hát, hoặc cố gắng đăng ký tài khoản với cùng một tên người dùng, thì một thuật toán đồng thuận có thể được sử dụng để xác định xem thao tác nào trong số các thao tác xung đột lẫn nhau này sẽ là người thắng.

Bài toán đồng thuận thường được hình thức hóa như sau: một hoặc nhiều nút có thể *đề xuất (propose)* các giá trị, và thuật toán đồng thuận *quyết định (decide)* chọn một trong các giá trị đó. Trong ví dụ đặt chỗ ngồi, khi nhiều khách hàng cùng lúc cố gắng mua chỗ ngồi cuối cùng, mỗi nút xử lý yêu cầu của một khách hàng có thể đề xuất ID của khách hàng mà nó đang phục vụ, và quyết định sẽ chỉ ra khách hàng nào trong số đó giành được chỗ ngồi.

Trong cách hình thức hóa này, một thuật toán đồng thuận phải thỏa mãn các thuộc tính sau [25]:[^13]

- **Nhất trí đồng nhất (Uniform agreement):** Không có hai nút nào quyết định khác nhau.
- **Tính toàn vẹn (Integrity):** Không có nút nào quyết định hai lần.
- **Tính hợp lệ (Validity):** Nếu một nút quyết định giá trị $v$, thì $v$ phải được đề xuất bởi một nút nào đó.
- **Tính kết thúc (Termination):** Mọi nút không bị sập cuối cùng đều quyết định được một giá trị nào đó.

[^13]: Biến thể cụ thể này của đồng thuận được gọi là *đồng thuận đồng nhất (uniform consensus)*, vốn tương đương với đồng thuận thông thường trong các hệ thống bất đồng bộ với các bộ phát hiện lỗi không đáng tin cậy [71]. Tài liệu học thuật thường gọi là các *tiến trình (processes)* thay vì các *nút (nodes)*, nhưng chúng tôi dùng từ *nút* ở đây để nhất quán với phần còn lại của cuốn sách.

Các thuộc tính *nhất trí đồng nhất* và *tính toàn vẹn* định nghĩa ý tưởng cốt lõi của đồng thuận: mọi người đều quyết định cùng một kết cục, và một khi đã quyết định, bạn không thể đổi ý. Thuộc tính *tính hợp lệ* tồn tại chủ yếu để loại bỏ các giải pháp tầm thường: ví dụ, bạn có thể có một thuật toán luôn quyết định `null`, bất kể điều gì đã được đề xuất; thuật toán này sẽ thỏa mãn thuộc tính nhất trí và toàn vẹn, nhưng không thỏa mãn thuộc tính hợp lệ.

Nếu bạn không quan tâm đến khả năng chịu lỗi, thì việc thỏa mãn ba thuộc tính đầu tiên rất dễ: bạn chỉ cần gán cứng một nút làm "nhà độc tài", và để nút đó đưa ra mọi quyết định. Tuy nhiên, nếu nút duy nhất đó bị sập, hệ thống không thể đưa ra bất kỳ quyết định nào nữa. Trên thực tế, đây chính là điều chúng ta đã thấy trong trường hợp cam kết hai pha: nếu bộ điều phối bị sập, các bên tham gia đang nghi ngờ không thể quyết định nên cam kết hay hủy bỏ.

Thuộc tính *tính kết thúc* hình thức hóa ý tưởng về khả năng chịu lỗi. Về cơ bản, nó nói rằng một thuật toán đồng thuận không thể cứ ngồi yên không làm gì mãi mãi — nói cách khác, nó phải tạo ra tiến triển. Ngay cả khi một số nút bị sập, các nút còn lại vẫn phải đạt được quyết định. (*Tính kết thúc* là một thuộc tính sống - liveness property, trong khi ba thuộc tính kia là các thuộc tính an toàn - safety properties; xem mục "An toàn và Sống" ở trang 308.)

Mô hình hệ thống của đồng thuận giả định rằng khi một nút "bị sập", nó đột ngột biến mất và không bao giờ quay trở lại. (Thay vì một lỗi phần mềm, hãy tưởng tượng có một trận động đất, và trung tâm dữ liệu chứa nút của bạn bị phá hủy bởi một trận lở đất. Bạn phải giả định rằng nút của bạn bị chôn vùi dưới 10 mét bùn và sẽ không bao giờ trực tuyến trở lại.) Trong mô hình hệ thống này, bất kỳ thuật toán nào phải chờ một nút phục hồi đều không thể thỏa mãn thuộc tính tính kết thúc. Đặc biệt, 2PC không đáp ứng các yêu cầu về tính kết thúc.

Tất nhiên, nếu *tất cả* các nút đều bị sập và không có nút nào đang chạy, thì không thuật toán nào có thể quyết định được bất cứ điều gì. Có một giới hạn về số lượng lỗi mà một thuật toán có thể chịu đựng: thực tế, có thể chứng minh được rằng bất kỳ thuật toán đồng thuận nào đều đòi hỏi ít nhất một **đa số (majority)** các nút hoạt động chính xác để đảm bảo tính kết thúc [67]. Đa số đó có thể tạo thành một tập đa số (quorum) một cách an toàn (xem mục "Quorums for reading and writing" ở trang 179). Do đó, thuộc tính tính kết thúc phụ thuộc vào giả định rằng *ít hơn một nửa* số nút bị sập hoặc không thể liên lạc.

Tuy nhiên, hầu hết các bản triển khai đồng thuận đều đảm bảo rằng các thuộc tính an toàn — nhất trí, toàn vẹn và hợp lệ — *luôn luôn* được đáp ứng, ngay cả khi đa số nút bị sập hoặc có sự cố mạng nghiêm trọng [92]. Do đó, một sự cố mất điện/mạng quy mô lớn có thể làm hệ thống ngừng khả năng xử lý yêu cầu, nhưng nó không thể làm hỏng hệ thống đồng thuận bằng cách khiến nó đưa ra các quyết định sai lệch.

Hầu hết các thuật toán đồng thuận giả định rằng không có *lỗi Byzantine (Byzantine faults)*, như đã thảo luận trong mục "Byzantine Faults" ở trang 304. Nghĩa là, nếu một nút không tuân thủ đúng giao thức (ví dụ, nếu nó gửi các thông điệp mâu thuẫn nhau tới các nút khác nhau), nó có thể phá vỡ các thuộc tính an toàn của giao thức. Có thể làm cho đồng thuận chống chịu được lỗi Byzantine miễn là ít hơn một phần ba số nút bị lỗi Byzantine [25, 93], nhưng chúng ta không có đủ không gian để thảo luận chi tiết các thuật toán đó trong cuốn sách này.

#### Thuật toán đồng thuận và phát sóng thứ tự toàn phần

Các thuật toán đồng thuận chịu lỗi nổi tiếng nhất là *Viewstamped Replication (VSR)* [94, 95], *Paxos* [96, 97, 98, 99], *Raft* [22, 100, 101], và *Zab* [15, 21, 102]. Có khá nhiều điểm tương đồng giữa các thuật toán này, nhưng chúng không giống hệt nhau [103]. Trong cuốn sách này chúng ta sẽ không đi vào đầy đủ chi tiết của từng thuật toán khác nhau: chỉ cần nắm được một số ý tưởng cấp cao mà chúng có điểm chung là đủ, trừ khi bạn đang tự mình triển khai một hệ thống đồng thuận (điều có lẽ là không nên — nó rất khó [98, 104]).

Hầu hết các thuật toán này thực ra không trực tiếp sử dụng mô hình hình thức được mô tả ở đây (đề xuất và quyết định một giá trị đơn lẻ, trong khi thỏa mãn các thuộc tính nhất trí, toàn vẹn, hợp lệ và kết thúc). Thay vào đó, chúng quyết định một *chuỗi các giá trị*, điều này biến chúng thành các thuật toán **phát sóng thứ tự toàn phần**, như đã thảo luận trước đó trong chương này (xem mục "Phát sóng thứ tự toàn phần" ở trang 348).

Hãy nhớ rằng phát sóng thứ tự toàn phần đòi hỏi các thông điệp được chuyển phát đúng một lần, theo cùng một thứ tự, tới tất cả các nút. Nếu bạn nghĩ về điều đó, việc này tương đương với việc thực hiện nhiều vòng đồng thuận: trong mỗi vòng, các nút đề xuất thông điệp mà chúng muốn gửi tiếp theo, và sau đó quyết định thông điệp tiếp theo sẽ được chuyển phát trong thứ tự toàn phần [67]. Vì vậy, phát sóng thứ tự toàn phần tương đương với *các vòng đồng thuận lặp đi lặp lại* (mỗi quyết định đồng thuận tương ứng với một lần chuyển phát thông điệp):

- Nhờ thuộc tính *nhất trí* của đồng thuận, tất cả các nút quyết định chuyển phát cùng các thông điệp theo cùng một thứ tự.
- Nhờ thuộc tính *toàn vẹn*, các thông điệp không bị trùng lặp.
- Nhờ thuộc tính *hợp lệ*, các thông điệp không bị hỏng và không bị bịa đặt từ hư không.
- Nhờ thuộc tính *kết thúc*, các thông điệp không bị mất.

Viewstamped Replication, Raft và Zab triển khai trực tiếp phát sóng thứ tự toàn phần, bởi vì làm như vậy hiệu quả hơn là thực hiện các vòng đồng thuận lặp đi lặp lại mỗi lần một giá trị. Trong trường hợp của Paxos, sự tối ưu hóa này được gọi là *Multi-Paxos*.

#### Nhân bản đơn leader và đồng thuận

Trong Chương 5 chúng ta đã thảo luận về nhân bản đơn leader (xem mục "Leaders and Followers" ở trang 152), vốn nhận tất cả các thao tác ghi tới leader và áp dụng chúng lên các follower theo cùng một thứ tự, nhờ đó giữ cho các bản sao được cập nhật. Chẳng phải đây về cơ bản là phát sóng thứ tự toàn phần sao? Tại sao trong Chương 5 chúng ta lại không phải lo lắng về đồng thuận?

Câu trả lời quy về *cách leader được chọn*. Nếu leader được chọn và cấu hình thủ công bởi con người trong đội ngũ vận hành của bạn, về cơ bản bạn đang có một "thuật toán đồng thuận" thuộc chủng loại độc tài: chỉ một nút được phép chấp nhận các thao tác ghi (tức là đưa ra quyết định về thứ tự các thao tác ghi trong nhật ký nhân bản), và nếu nút đó bị sập, hệ thống trở nên không sẵn sàng cho việc ghi cho đến khi người vận hành cấu hình thủ công một nút khác làm leader. Một hệ thống như vậy có thể hoạt động tốt trong thực tế, nhưng nó không thỏa mãn thuộc tính *tính kết thúc* của đồng thuận bởi vì nó đòi hỏi sự can thiệp của con người để tạo ra tiến triển.

Một số cơ sở dữ liệu thực hiện bầu chọn leader và chuyển đổi dự phòng tự động, thăng cấp một follower lên làm leader mới nếu leader cũ bị sập (xem mục "Xử lý sự cố mất nút" ở trang 156). Điều này đưa chúng ta tiến gần hơn tới phát sóng thứ tự toàn phần có khả năng chịu lỗi, và do đó tiến gần tới việc giải quyết đồng thuận.

Tuy nhiên, có một vấn đề. Trước đây chúng ta đã thảo luận về bài toán split brain, và nói rằng tất cả các nút cần phải nhất trí ai là leader — nếu không hai nút khác nhau có thể tự cho mình là leader, và hậu quả là đưa cơ sở dữ liệu vào trạng thái bất nhất quán. Do đó, *chúng ta cần đồng thuận để bầu chọn một leader*. Nhưng nếu các thuật toán đồng thuận được mô tả ở đây thực chất là các thuật toán phát sóng thứ tự toàn phần, và phát sóng thứ tự toàn phần giống như nhân bản đơn leader, và nhân bản đơn leader lại đòi hỏi một leader, thì...

Dường như để bầu ra một leader, trước tiên chúng ta cần một leader. Để giải quyết đồng thuận, trước tiên chúng ta phải giải quyết đồng thuận. Làm thế nào chúng ta thoát ra khỏi câu đố hóc búa này?

#### Đánh số kỷ nguyên (Epoch numbering) và các tập đa số

Tất cả các giao thức đồng thuận được thảo luận cho đến nay đều sử dụng nội bộ một leader dưới hình thức này hay hình thức khác, nhưng chúng không đảm bảo rằng leader đó là duy nhất. Thay vào đó, chúng có thể đưa ra một đảm bảo yếu hơn: các giao thức định nghĩa một **số kỷ nguyên (epoch number)** (được gọi là *số lá phiếu - ballot number* trong Paxos, *số góc nhìn - view number* trong Viewstamped Replication, và *số nhiệm kỳ - term number* trong Raft) và đảm bảo rằng *trong phạm vi mỗi kỷ nguyên, leader là duy nhất*.

Mỗi khi leader hiện tại bị cho là đã chết, một cuộc bỏ phiếu được bắt đầu giữa các nút để bầu ra một leader mới. Cuộc bầu cử này được cấp một số kỷ nguyên tăng lên, và do đó các số kỷ nguyên được sắp xếp theo thứ tự toàn phần và tăng đơn điệu. Nếu có xung đột giữa hai leader khác nhau ở hai kỷ nguyên khác nhau (có lẽ vì leader trước đó thực ra chưa hề chết), thì leader có số kỷ nguyên cao hơn sẽ thắng thế.

Trước khi một leader được phép quyết định bất cứ điều gì, trước tiên nó phải kiểm tra xem có leader nào khác với số kỷ nguyên cao hơn có thể đưa ra quyết định xung đột hay không. Làm thế nào một leader biết được mình chưa bị phế truất bởi một nút khác? Hãy nhớ lại mục "Sự thật được định nghĩa bởi đa số" ở trang 300: một nút không thể nhất thiết tin tưởng vào phán đoán của chính mình — chỉ vì một nút nghĩ rằng mình là leader, điều đó không có nghĩa là các nút khác chấp nhận nó làm leader.

Thay vào đó, nó phải thu thập phiếu bầu từ một **tập đa số (quorum)** các nút (xem mục "Quorums for reading and writing" ở trang 179). Đối với mọi quyết định mà một leader muốn đưa ra, nó phải gửi giá trị được đề xuất tới các nút khác và chờ một tập đa số các nút phản hồi ủng hộ đề xuất đó. Tập đa số này thường, nhưng không phải luôn luôn, bao gồm đa số (hơn một nửa) số nút [105]. Một nút chỉ bỏ phiếu ủng hộ một đề xuất nếu nó không biết về bất kỳ leader nào khác có kỷ nguyên cao hơn.

Như vậy, chúng ta có *hai vòng bỏ phiếu*: một lần để chọn leader, và lần thứ hai để bỏ phiếu cho đề xuất của leader. Nhận thức cốt lõi là các tập đa số cho hai cuộc bỏ phiếu đó phải *giao nhau*: nếu một cuộc bỏ phiếu cho một đề xuất thành công, ít nhất một trong số các nút đã bỏ phiếu cho nó chắc chắn cũng đã tham gia vào cuộc bầu cử leader gần nhất [105]. Do đó, nếu cuộc bỏ phiếu cho một đề xuất không làm lộ ra bất kỳ kỷ nguyên nào có số cao hơn, leader hiện tại có thể kết luận rằng chưa có cuộc bầu cử leader nào với số kỷ nguyên cao hơn diễn ra, và vì vậy chắc chắn rằng mình vẫn đang nắm giữ vai trò lãnh đạo. Khi đó nó có thể an toàn quyết định giá trị được đề xuất.

Quy trình bỏ phiếu này thoạt nhìn có vẻ tương tự như cam kết hai pha. Sự khác biệt lớn nhất là trong 2PC bộ điều phối không được bầu chọn, và các thuật toán đồng thuận chịu lỗi chỉ yêu cầu phiếu bầu từ đa số các nút, trong khi 2PC yêu cầu phiếu "có" từ *mọi* bên tham gia. Hơn nữa, các thuật toán đồng thuận định nghĩa một quy trình phục hồi để các nút có thể đưa nhau về trạng thái nhất quán sau khi một leader mới được bầu, đảm bảo rằng các thuộc tính an toàn luôn được đáp ứng. Những khác biệt này là chìa khóa cho tính đúng đắn và khả năng chịu lỗi của một thuật toán đồng thuận.

#### Những hạn chế của đồng thuận

Các thuật toán đồng thuận là một bước đột phá vĩ đại cho các hệ thống phân tán: chúng mang lại các thuộc tính an toàn cụ thể (nhất trí, toàn vẹn và hợp lệ) cho các hệ thống mà mọi thứ khác đều bất định, và dù vậy chúng vẫn duy trì khả năng chịu lỗi (có thể tạo ra tiến triển miễn là đa số các nút đang hoạt động và có thể liên lạc được). Chúng cung cấp phát sóng thứ tự toàn phần, và do đó chúng cũng có thể triển khai các thao tác nguyên tử tuyến tính hóa theo cách chịu lỗi (xem mục "Triển khai lưu trữ tuyến tính hóa bằng phát sóng thứ tự toàn phần" ở trang 350).

Tuy nhiên, chúng không được sử dụng ở mọi nơi, bởi vì các lợi ích đi kèm với một cái giá:

- Quá trình mà các nút bỏ phiếu cho các đề xuất trước khi chúng được quyết định là một dạng nhân bản đồng bộ. Như đã thảo luận trong mục "Nhân bản đồng bộ so với bất đồng bộ" ở trang 153, các cơ sở dữ liệu thường được cấu hình để sử dụng nhân bản bất đồng bộ. Trong cấu hình này, một số dữ liệu đã cam kết có khả năng bị mất khi chuyển đổi dự phòng — nhưng nhiều người chọn chấp nhận rủi ro này để đổi lấy hiệu năng tốt hơn.
- Các hệ thống đồng thuận luôn đòi hỏi một đa số nghiêm ngặt để hoạt động. Điều này có nghĩa là bạn cần tối thiểu 3 nút để chịu được 1 lỗi (2 nút còn lại trong 3 nút tạo thành đa số), hoặc tối thiểu 5 nút để chịu được 2 lỗi (3 nút còn lại trong 5 nút tạo thành đa số). Nếu một sự cố mạng cô lập một số nút khỏi phần còn lại, chỉ có phần mạng chiếm đa số mới có thể tạo ra tiến triển, và phần còn lại bị chặn (xem thêm mục "Cái giá của tính tuyến tính hóa" ở trang 335).
- Hầu hết các thuật toán đồng thuận giả định một tập hợp nút cố định tham gia bỏ phiếu, điều đó có nghĩa là bạn không thể cứ thế thêm hoặc bớt nút trong cụm. Các phần mở rộng thành viên động (dynamic membership) cho thuật toán đồng thuận cho phép tập hợp các nút trong cụm thay đổi theo thời gian, nhưng chúng ít được hiểu rõ hơn nhiều so với các thuật toán thành viên tĩnh.
- Các hệ thống đồng thuận thường dựa vào thời gian chờ (timeout) để phát hiện các nút bị sập. Trong các môi trường có độ trễ mạng biến thiên cao, đặc biệt là các hệ thống phân tán về mặt địa lý, thường xảy ra trường hợp một nút hiểu nhầm rằng leader đã sập do một sự cố mạng thoáng qua. Mặc dù lỗi này không làm hại các thuộc tính an toàn, việc bầu chọn leader thường xuyên dẫn đến hiệu năng tồi tệ vì hệ thống có thể kết thúc bằng việc dành nhiều thời gian để chọn leader hơn là làm bất kỳ công việc hữu ích nào.
- Đôi khi, các thuật toán đồng thuận đặc biệt nhạy cảm với các sự cố mạng. Ví dụ, Raft đã được chứng minh là có những trường hợp biên khó chịu [106]: nếu toàn bộ mạng hoạt động bình thường ngoại trừ một đường truyền mạng cụ thể liên tục không ổn định, Raft có thể rơi vào tình huống quyền lãnh đạo liên tục nảy qua lại giữa hai nút, hoặc leader hiện tại liên tục bị ép từ chức, khiến hệ thống thực tế không bao giờ tạo ra tiến triển. Các thuật toán đồng thuận khác cũng có những vấn đề tương tự, và việc thiết kế các thuật toán vững vàng hơn trước các mạng lưới không đáng tin cậy vẫn là một bài toán nghiên cứu mở.

### Các dịch vụ thành viên và điều phối (Membership and Coordination Services)

Các dự án như ZooKeeper hay etcd thường được mô tả là "kho lưu trữ khóa-giá trị phân tán" hoặc "dịch vụ điều phối và cấu hình". API của một dịch vụ như vậy trông khá giống với API của một cơ sở dữ liệu: bạn có thể đọc và ghi giá trị cho một khóa cho trước, và duyệt qua các khóa. Vậy nếu chúng về cơ bản là cơ sở dữ liệu, tại sao chúng lại phải tốn công sức triển khai một thuật toán đồng thuận làm gì? Điều gì làm cho chúng khác biệt với bất kỳ loại cơ sở dữ liệu nào khác?

Để hiểu điều này, sẽ rất hữu ích nếu khám phá ngắn gọn cách một dịch vụ như ZooKeeper được sử dụng. Với tư cách là một nhà phát triển ứng dụng, bạn hiếm khi cần sử dụng ZooKeeper trực tiếp, bởi vì nó thực chất không phù hợp để làm một cơ sở dữ liệu đa năng. Nhiều khả năng bạn sẽ sử dụng nó gián tiếp thông qua một số dự án khác: ví dụ, HBase, Hadoop YARN, OpenStack Nova và Kafka đều dựa vào ZooKeeper chạy ở tầng nền. Những dự án này nhận được gì từ nó?

ZooKeeper và etcd được thiết kế để chứa lượng dữ liệu nhỏ có thể nằm gọn hoàn toàn trong bộ nhớ (mặc dù chúng vẫn ghi xuống đĩa để đảm bảo tính bền vững) — vì vậy bạn sẽ không muốn lưu trữ toàn bộ dữ liệu ứng dụng của mình ở đây. Lượng dữ liệu nhỏ đó được nhân bản trên tất cả các nút bằng một thuật toán phát sóng thứ tự toàn phần có khả năng chịu lỗi. Như đã thảo luận trước đó, phát sóng thứ tự toàn phần chính xác là thứ bạn cần cho việc nhân bản cơ sở dữ liệu: nếu mỗi thông điệp đại diện cho một thao tác ghi vào cơ sở dữ liệu, việc áp dụng các thao tác ghi giống nhau theo cùng một thứ tự giữ cho các bản sao nhất quán với nhau.

ZooKeeper được mô phỏng theo dịch vụ khóa Chubby của Google [14, 98], triển khai không chỉ phát sóng thứ tự toàn phần (và do đó là đồng thuận), mà còn một tập hợp thú vị các tính năng khác hóa ra lại đặc biệt hữu ích khi xây dựng các hệ thống phân tán:

- **Các thao tác nguyên tử tuyến tính hóa:** Sử dụng một thao tác compare-and-set nguyên tử, bạn có thể triển khai một cái khóa: nếu nhiều nút cùng lúc cố gắng thực hiện cùng một thao tác, chỉ một trong số chúng sẽ thành công. Giao thức đồng thuận đảm bảo rằng thao tác sẽ mang tính nguyên tử và tuyến tính hóa, ngay cả khi một nút bị sập hoặc mạng bị gián đoạn tại bất kỳ thời điểm nào. Một khóa phân tán thường được triển khai dưới dạng một *hợp đồng thuê (lease)*, có thời gian hết hạn để cuối cùng nó được giải phóng trong trường hợp client bị sập (xem mục "Tạm dừng tiến trình" ở trang 295).
- **Thứ tự toàn phần của các thao tác:** Như đã thảo luận trong mục "Leader và Khóa" ở trang 301, khi một tài nguyên nào đó được bảo vệ bởi khóa hoặc hợp đồng thuê, bạn cần một *thẻ bài rào chắn (fencing token)* để ngăn các client xung đột với nhau trong trường hợp tạm dừng tiến trình. Thẻ bài rào chắn là một con số tăng đơn điệu mỗi khi khóa được giành lấy. ZooKeeper cung cấp điều này bằng cách sắp xếp thứ tự toàn phần tất cả các thao tác và cấp cho mỗi thao tác một ID giao dịch tăng đơn điệu (`zxid`) và số phiên bản (`cversion`) [15].
- **Phát hiện lỗi (Failure detection):** Các client duy trì một phiên làm việc (session) dài hạn trên các máy chủ ZooKeeper, và client cùng máy chủ định kỳ trao đổi nhịp tim (heartbeat) để kiểm tra xem nút kia còn sống hay không. Ngay cả khi kết nối tạm thời bị gián đoạn, hoặc một nút ZooKeeper bị sập, phiên làm việc vẫn duy trì hoạt động. Tuy nhiên, nếu các nhịp tim ngừng lại trong một khoảng thời gian dài hơn thời gian chờ của phiên (session timeout), ZooKeeper tuyên bố phiên đó đã chết. Mọi khóa được giữ bởi một phiên có thể được cấu hình để tự động giải phóng khi phiên hết hạn (ZooKeeper gọi đây là các *nút tạm thời - ephemeral nodes*).
- **Thông báo thay đổi (Change notifications):** Một client không chỉ có thể đọc các khóa và giá trị được tạo bởi một client khác, mà còn có thể theo dõi (watch) chúng để phát hiện thay đổi. Nhờ vậy, một client có thể biết được khi nào một client khác gia nhập cụm (dựa trên giá trị nó ghi vào ZooKeeper), hoặc nếu một client khác bị sập (vì phiên của nó hết hạn và các nút tạm thời của nó biến mất). Bằng cách đăng ký nhận thông báo, một client tránh được việc phải liên tục thăm dò (poll) để tìm hiểu về các thay đổi.

Trong số các tính năng này, chỉ có các thao tác nguyên tử tuyến tính hóa thực sự đòi hỏi đồng thuận. Tuy nhiên, chính sự kết hợp của các tính năng này đã làm cho các hệ thống như ZooKeeper trở nên cực kỳ hữu ích cho việc điều phối phân tán.

#### Phân bổ công việc cho các nút

Một ví dụ mà mô hình ZooKeeper/Chubby hoạt động hiệu quả là nếu bạn có nhiều thực thể (instance) của một tiến trình hoặc dịch vụ, và một trong số chúng cần được chọn làm leader hoặc nút chính (primary). Nếu leader bị sập, một trong các nút khác sẽ tiếp quản. Điều này tất nhiên hữu ích cho các cơ sở dữ liệu đơn leader, nhưng nó cũng hữu ích cho các bộ lập lịch tác vụ (job scheduler) và các hệ thống có trạng thái tương tự.

Một ví dụ khác nảy sinh khi bạn có một tài nguyên được phân vùng (cơ sở dữ liệu, luồng thông điệp, kho lưu trữ tệp, hệ thống actor phân tán, v.v.) và cần quyết định xem phân vùng nào được gán cho nút nào. Khi các nút mới gia nhập cụm, một số phân vùng cần được di chuyển từ các nút hiện có sang các nút mới để cân bằng lại tải (xem mục "Tái cân bằng phân vùng" - Rebalancing Partitions ở trang 209). Khi các nút bị gỡ bỏ hoặc gặp sự cố, các nút khác cần tiếp quản công việc của các nút bị lỗi.

Những loại tác vụ này có thể đạt được bằng cách sử dụng khéo léo các thao tác nguyên tử, các nút tạm thời và các thông báo trong ZooKeeper. Nếu được thực hiện đúng cách, cách tiếp cận này cho phép ứng dụng tự động phục hồi sau sự cố mà không cần sự can thiệp của con người. Việc này không hề dễ dàng, bất chấp sự xuất hiện của các thư viện như Apache Curator [17] mọc lên để cung cấp các công cụ cấp cao hơn trên nền API client của ZooKeeper — nhưng nó vẫn tốt hơn nhiều so với việc cố gắng tự triển khai các thuật toán đồng thuận cần thiết từ con số không, vốn có một lịch sử thất bại thảm hại [107].

Một ứng dụng ban đầu có thể chỉ chạy trên một nút duy nhất, nhưng cuối cùng có thể phát triển lên tới hàng nghìn nút. Việc cố gắng thực hiện bỏ phiếu đa số trên quá nhiều nút như vậy sẽ cực kỳ kém hiệu quả. Thay vào đó, ZooKeeper chạy trên một số lượng nút cố định (thường là 3 hoặc 5) và thực hiện các cuộc bỏ phiếu đa số giữa những nút đó trong khi hỗ trợ một số lượng lớn các client tiềm năng. Do đó, ZooKeeper cung cấp một cách để "thuê ngoài" (outsourcing) một phần công việc điều phối các nút (đồng thuận, sắp xếp thứ tự thao tác và phát hiện lỗi) cho một dịch vụ bên ngoài.

Thông thường, loại dữ liệu được quản lý bởi ZooKeeper thay đổi khá chậm: nó đại diện cho các thông tin như "nút đang chạy trên `10.1.1.23` là leader cho phân vùng 7", thứ có thể thay đổi ở thang thời gian tính bằng phút hoặc giờ. Nó không được thiết kế để lưu trữ trạng thái thời gian chạy (runtime state) của ứng dụng, vốn có thể thay đổi hàng nghìn hoặc thậm chí hàng triệu lần mỗi giây. Nếu trạng thái ứng dụng cần được nhân bản từ nút này sang nút khác, các công cụ khác (chẳng hạn như Apache BookKeeper [108]) có thể được sử dụng.

#### Khám phá dịch vụ (Service discovery)

ZooKeeper, etcd và Consul cũng thường được dùng cho **khám phá dịch vụ (service discovery)** — tức là tìm ra địa chỉ IP bạn cần kết nối tới để tiếp cận một dịch vụ cụ thể. Trong các môi trường trung tâm dữ liệu đám mây, nơi việc các máy ảo liên tục được tạo ra và tắt đi là chuyện bình thường, bạn thường không biết trước địa chỉ IP của các dịch vụ của mình. Thay vào đó, bạn có thể cấu hình các dịch vụ sao cho khi khởi động, chúng đăng ký các điểm cuối mạng (network endpoint) của mình vào một sổ đăng ký dịch vụ (service registry), nơi các dịch vụ khác có thể tìm thấy chúng.

Tuy nhiên, việc khám phá dịch vụ có thực sự đòi hỏi đồng thuận hay không lại ít rõ ràng hơn. Hệ thống phân giải tên miền (DNS) là cách truyền thống để tra cứu địa chỉ IP cho một tên dịch vụ, và nó sử dụng nhiều lớp bộ nhớ đệm để đạt được hiệu năng và tính sẵn sàng tốt. Các thao tác đọc từ DNS tuyệt đối không có tính tuyến tính hóa, và thường không bị coi là vấn đề nếu kết quả từ một truy vấn DNS hơi bị cũ một chút [109]. Điều quan trọng hơn là DNS luôn sẵn sàng một cách đáng tin cậy và vững vàng trước các sự cố gián đoạn mạng.

Mặc dù khám phá dịch vụ không đòi hỏi đồng thuận, việc bầu chọn leader thì có. Do đó, nếu hệ thống đồng thuận của bạn đã biết ai là leader, thì việc sử dụng thông tin đó để giúp các dịch vụ khác khám phá xem ai là leader cũng rất hợp lý. Vì mục đích này, một số hệ thống đồng thuận hỗ trợ các *bản sao bộ nhớ đệm chỉ đọc (read-only caching replicas)*. Các bản sao này nhận nhật ký của tất cả các quyết định từ thuật toán đồng thuận một cách bất đồng bộ, nhưng không tích cực tham gia bỏ phiếu. Do vậy chúng có thể phục vụ các yêu cầu đọc không cần tính tuyến tính hóa.

#### Dịch vụ thành viên (Membership services)

ZooKeeper và các công cụ tương tự có thể được xem như một phần của lịch sử nghiên cứu lâu đời về **dịch vụ thành viên (membership services)**, vốn bắt nguồn từ những năm 1980 và rất quan trọng trong việc xây dựng các hệ thống có độ tin cậy cao, ví dụ như cho kiểm soát không lưu [110].

Một dịch vụ thành viên xác định những nút nào hiện đang hoạt động và là thành viên còn sống của một cụm. Như chúng ta đã thấy xuyên suốt Chương 8, do độ trễ mạng không giới hạn nên không thể phát hiện một cách đáng tin cậy xem một nút khác đã bị sập hay chưa. Tuy nhiên, nếu bạn kết hợp việc phát hiện lỗi với đồng thuận, các nút có thể đi đến một thỏa thuận về việc nút nào nên được coi là còn sống hay không.

Vẫn có thể xảy ra trường hợp một nút bị tuyên bố nhầm là đã chết bởi đồng thuận, mặc dù thực tế nó vẫn còn sống. Nhưng dù vậy, việc một hệ thống có sự nhất trí về việc những nút nào cấu thành nên tập thành viên hiện tại vẫn rất hữu ích. Ví dụ, việc chọn một leader có thể chỉ đơn giản là chọn nút có số thứ tự thấp nhất trong số các thành viên hiện tại, nhưng cách tiếp cận này sẽ không hoạt động nếu các nút khác nhau có ý kiến bất đồng về việc ai là thành viên hiện tại.

## Tóm tắt (Summary)

Trong chương này, chúng ta đã xem xét các chủ đề về tính nhất quán và đồng thuận từ nhiều góc độ khác nhau. Chúng ta đã đi sâu tìm hiểu về **tính tuyến tính hóa (linearizability)**, một mô hình nhất quán phổ biến: mục tiêu của nó là làm cho dữ liệu được nhân bản trông như thể chỉ có một bản sao duy nhất, và làm cho mọi thao tác tác động lên nó một cách nguyên tử. Mặc dù tính tuyến tính hóa rất hấp dẫn vì nó dễ hiểu — nó làm cho một cơ sở dữ liệu hành xử như một biến trong một chương trình đơn luồng — nhưng nó có nhược điểm là chậm, đặc biệt là trong các môi trường có độ trễ mạng lớn.

Chúng ta cũng đã khám phá **quan hệ nhân quả (causality)**, thứ áp đặt một thứ tự lên các sự kiện trong hệ thống (cái gì xảy ra trước cái gì, dựa trên nguyên nhân và kết quả). Không giống như tính tuyến tính hóa, vốn đặt tất cả các thao tác trên một dòng thời gian duy nhất được sắp xếp theo thứ tự toàn phần, quan hệ nhân quả cung cấp cho chúng ta một mô hình nhất quán yếu hơn: một số thứ có thể diễn ra đồng thời, nên lịch sử phiên bản giống như một dòng thời gian có phân nhánh và hợp nhất. Tính nhất quán nhân quả không có chi phí điều phối phụ trợ như tính tuyến tính hóa và ít nhạy cảm hơn nhiều với các sự cố mạng.

Tuy nhiên, ngay cả khi chúng ta ghi nhận được thứ tự nhân quả (ví dụ sử dụng dấu thời gian Lamport), chúng ta đã thấy rằng có một số thứ không thể triển khai theo cách này: trong mục "Sắp xếp theo dấu thời gian là chưa đủ" ở trang 347, chúng ta đã xem xét ví dụ về việc đảm bảo một tên người dùng là duy nhất và từ chối các lượt đăng ký đồng thời cho cùng một tên người dùng. Nếu một nút sắp chấp nhận một lượt đăng ký, bằng cách nào đó nó cần biết rằng không có nút nào khác đang đồng thời trong quá trình đăng ký cùng tên đó. Bài toán này đã dẫn chúng ta tới **đồng thuận (consensus)**.

Chúng ta đã thấy rằng đạt được đồng thuận nghĩa là quyết định một điều gì đó sao cho tất cả các nút đều nhất trí về những gì đã được quyết định, và sao cho quyết định đó là không thể thu hồi. Đào sâu thêm một chút, hóa ra một loạt các bài toán thực chất đều có thể quy giảm về đồng thuận và tương đương lẫn nhau (theo nghĩa là nếu bạn có lời giải cho một trong số chúng, bạn có thể dễ dàng biến đổi nó thành lời giải cho một trong những bài toán còn lại). Các bài toán tương đương như vậy bao gồm:

- **Các thanh ghi compare-and-set tuyến tính hóa:** Thanh ghi cần quyết định một cách nguyên tử xem có thiết lập giá trị của nó hay không, dựa trên việc giá trị hiện tại của nó có bằng tham số được truyền vào trong thao tác hay không.
- **Cam kết giao dịch nguyên tử:** Một cơ sở dữ liệu phải quyết định xem nên cam kết hay hủy bỏ một giao dịch phân tán.
- **Phát sóng thứ tự toàn phần:** Hệ thống nhắn tin phải quyết định thứ tự chuyển phát các thông điệp.
- **Khóa và hợp đồng thuê:** Khi nhiều client cùng chạy đua để giành lấy một khóa hoặc hợp đồng thuê, khóa phải quyết định xem ai giành được nó thành công.
- **Dịch vụ thành viên/điều phối:** Với một bộ phát hiện lỗi (ví dụ: thời gian chờ), hệ thống phải quyết định xem những nút nào còn sống, và những nút nào nên bị coi là đã chết vì phiên của chúng đã hết hạn.
- **Ràng buộc tính duy nhất:** Khi nhiều giao dịch cùng lúc cố gắng tạo các bản ghi xung đột có cùng khóa, ràng buộc phải quyết định xem cho phép giao dịch nào và giao dịch nào phải thất bại với lỗi vi phạm ràng buộc.

Tất cả những điều này đều đơn giản nếu bạn chỉ có một nút duy nhất, hoặc nếu bạn sẵn sàng giao phó khả năng ra quyết định cho một nút duy nhất. Đây là những gì xảy ra trong một cơ sở dữ liệu đơn leader: toàn bộ quyền lực ra quyết định được trao cho leader, đó là lý do tại sao các cơ sở dữ liệu như vậy có thể cung cấp các thao tác tuyến tính hóa, ràng buộc tính duy nhất, nhật ký nhân bản được sắp xếp theo thứ tự toàn phần, và nhiều thứ khác nữa.

Tuy nhiên, nếu vị leader đơn lẻ đó bị sập, hoặc nếu một sự cố gián đoạn mạng khiến leader không thể liên lạc được, một hệ thống như vậy trở nên không thể tạo ra bất kỳ tiến triển nào. Có ba cách để xử lý tình huống đó:

1. Chờ leader phục hồi, và chấp nhận rằng hệ thống sẽ bị chặn trong lúc đó. Nhiều bộ điều phối giao dịch XA/JTA chọn phương án này. Cách tiếp cận này không giải quyết hoàn toàn bài toán đồng thuận vì nó không thỏa mãn thuộc tính tính kết thúc: nếu leader không phục hồi, hệ thống có thể bị chặn mãi mãi.
2. Chuyển đổi dự phòng thủ công bằng cách để con người chọn một nút leader mới và cấu hình lại hệ thống để sử dụng nó. Nhiều cơ sở dữ liệu quan hệ áp dụng cách tiếp cận này. Đây là một dạng đồng thuận bằng "ý trời" (act of God) — người vận hành, nằm bên ngoài hệ thống máy tính, đưa ra quyết định. Tốc độ chuyển đổi dự phòng bị giới hạn bởi tốc độ hành động của con người, vốn thường chậm hơn máy tính.
3. Sử dụng một thuật toán để tự động chọn một leader mới. Cách tiếp cận này đòi hỏi một thuật toán đồng thuận, và nên sử dụng một thuật toán đã được kiểm chứng có thể xử lý đúng đắn các điều kiện mạng bất lợi [107].

Mặc dù một cơ sở dữ liệu đơn leader có thể cung cấp tính tuyến tính hóa mà không cần thực thi thuật toán đồng thuận trên mỗi thao tác ghi, nó *vẫn* đòi hỏi đồng thuận để duy trì vai trò lãnh đạo và cho các lần thay đổi lãnh đạo. Vì vậy, theo một nghĩa nào đó, việc có một leader chỉ là "đẩy quả bóng trách nhiệm đi chỗ khác": đồng thuận vẫn bắt buộc phải có, chỉ là ở một nơi khác và ít thường xuyên hơn mà thôi.

Tin tốt là các thuật toán và hệ thống chịu lỗi cho đồng thuận thực sự tồn tại, và chúng ta đã thảo luận ngắn gọn về chúng trong chương này. Các công cụ như ZooKeeper đóng vai trò quan trọng trong việc cung cấp một dịch vụ đồng thuận, phát hiện lỗi và thành viên được "thuê ngoài" mà các ứng dụng có thể sử dụng. Nó không dễ sử dụng, nhưng vẫn tốt hơn nhiều so với việc cố gắng tự phát triển các thuật toán của riêng bạn có thể chống chịu được mọi vấn đề đã thảo luận trong Chương 8. Nếu bạn thấy mình muốn làm một trong những thứ có thể quy giảm về đồng thuận, và bạn muốn nó có khả năng chịu lỗi, thì lời khuyên là nên sử dụng một công cụ như ZooKeeper.

Tuy vậy, không phải hệ thống nào cũng nhất thiết cần đến đồng thuận: ví dụ, các hệ thống nhân bản không có leader và đa leader thường không sử dụng đồng thuận toàn cục. Các xung đột xảy ra trong những hệ thống này (xem mục "Xử lý xung đột ghi" ở trang 171) là hệ quả của việc không có sự đồng thuận giữa các leader khác nhau, nhưng có lẽ điều đó cũng ổn thôi: có lẽ chúng ta chỉ cần xoay xở mà không cần tính tuyến tính hóa và học cách làm việc tốt hơn với dữ liệu có lịch sử phiên bản phân nhánh và hợp nhất.

Chương này đã tham chiếu đến một khối lượng lớn các nghiên cứu về lý thuyết hệ thống phân tán. Mặc dù các bài báo và chứng minh lý thuyết không phải lúc nào cũng dễ hiểu, và đôi khi đưa ra những giả định thiếu thực tế, chúng lại vô cùng giá trị trong việc định hướng cho công việc thực tiễn trong lĩnh vực này: chúng giúp chúng ta suy luận về những gì có thể và không thể làm được, đồng thời giúp chúng ta tìm ra những cách thức phản trực giác mà các hệ thống phân tán thường mắc lỗi. Nếu bạn có thời gian, danh sách tài liệu tham khảo rất đáng để khám phá.

Điều này đưa chúng ta đến phần kết thúc của Phần II cuốn sách này, trong đó chúng ta đã đề cập đến nhân bản (Chương 5), phân vùng (Chương 6), giao dịch (Chương 7), các mô hình lỗi hệ thống phân tán (Chương 8), và cuối cùng là tính nhất quán và đồng thuận (Chương 9). Giờ đây khi đã đặt xong một nền móng lý thuyết vững chắc, trong Phần III chúng ta sẽ quay trở lại với các hệ thống thực tiễn hơn, và thảo luận về cách xây dựng các ứng dụng mạnh mẽ từ những khối xây dựng không đồng nhất.

## Tài liệu tham khảo (References)

[1] Peter Bailis and Ali Ghodsi: “Eventual Consistency Today: Limitations, Extensions, and Beyond,” *ACM Queue*, volume 11, number 3, pages 55-63, March 2013. doi:10.1145/2460276.2462076

[2] Prince Mahajan, Lorenzo Alvisi, and Mike Dahlin: “Consistency, Availability, and Convergence,” University of Texas at Austin, Department of Computer Science, Tech Report UTCS TR-11-22, May 2011.

[3] Alex Scotti: “Adventures in Building Your Own Database,” at All Your Base, November 2015.

[4] Peter Bailis, Aaron Davidson, Alan Fekete, et al.: “Highly Available Transactions: Virtues and Limitations,” at 40th International Conference on Very Large Data Bases (VLDB), September 2014. Extended version published as pre-print arXiv:1302.0309 [cs.DB].

[5] Paolo Viotti and Marko Vukolić: “Consistency in Non-Transactional Distributed Storage Systems,” arXiv:1512.00168, 12 April 2016.

[6] Maurice P. Herlihy and Jeannette M. Wing: “Linearizability: A Correctness Condition for Concurrent Objects,” *ACM Transactions on Programming Languages and Systems (TOPLAS)*, volume 12, number 3, pages 463-492, July 1990. doi:10.1145/78969.78972

[7] Leslie Lamport: “On interprocess communication,” *Distributed Computing*, volume 1, number 2, pages 77-101, June 1986. doi:10.1007/BF01786228

[8] David K. Gifford: “Information Storage in a Decentralized Computer System,” Xerox Palo Alto Research Centers, CSL-81-8, June 1981.

[9] Martin Kleppmann: “Please Stop Calling Databases CP or AP,” martin.kleppmann.com, May 11, 2015.

[10] Kyle Kingsbury: “Call Me Maybe: MongoDB Stale Reads,” aphyr.com, April 20, 2015.

[11] Kyle Kingsbury: “Computational Techniques in Knossos,” aphyr.com, May 17, 2014.

[12] Peter Bailis: “Linearizability Versus Serializability,” bailis.org, September 24, 2014.

[13] Philip A. Bernstein, Vassos Hadzilacos, and Nathan Goodman: *Concurrency Control and Recovery in Database Systems*. Addison-Wesley, 1987. ISBN: 978-0-201-10715-9, available online at research.microsoft.com.

[14] Mike Burrows: “The Chubby Lock Service for Loosely-Coupled Distributed Systems,” at 7th USENIX Symposium on Operating System Design and Implementation (OSDI), November 2006.

[15] Flavio P. Junqueira and Benjamin Reed: *ZooKeeper: Distributed Process Coordination*. O’Reilly Media, 2013. ISBN: 978-1-449-36130-3

[16] “etcd 2.0.12 Documentation,” CoreOS, Inc., 2015.

[17] “Apache Curator,” Apache Software Foundation, curator.apache.org, 2015.

[18] Morali Vallath: *Oracle 10g RAC Grid, Services & Clustering*. Elsevier Digital Press, 2006. ISBN: 978-1-555-58321-7

[19] Peter Bailis, Alan Fekete, Michael J Franklin, et al: “Coordination-Avoiding Database Systems,” *Proceedings of the VLDB Endowment*, volume 8, number 3, pages 185-196, November 2014.

[20] Kyle Kingsbury: “Call Me Maybe: etcd and Consul,” aphyr.com, June 9, 2014.

[21] Flavio P. Junqueira, Benjamin C. Reed, and Marco Serafini: “Zab: High-Performance Broadcast for Primary-Backup Systems,” at 41st IEEE International Conference on Dependable Systems and Networks (DSN), June 2011. doi:10.1109/DSN.2011.5958223

[22] Diego Ongaro and John K. Ousterhout: “In Search of an Understandable Consensus Algorithm (Extended Version),” at USENIX Annual Technical Conference (ATC), June 2014.

[23] Hagit Attiya, Amotz Bar-Noy, and Danny Dolev: “Sharing Memory Robustly in Message-Passing Systems,” *Journal of the ACM*, volume 42, number 1, pages 124-142, January 1995. doi:10.1145/200836.200869

[24] Nancy Lynch and Alex Shvartsman: “Robust Emulation of Shared Memory Using Dynamic Quorum-Acknowledged Broadcasts,” at 27th Annual International Symposium on Fault-Tolerant Computing (FTCS), June 1997. doi:10.1109/FTCS.1997.614100

[25] Christian Cachin, Rachid Guerraoui, and Luis Rodrigues: *Introduction to Reliable and Secure Distributed Programming*, 2nd edition. Springer, 2011. ISBN: 978-3-642-15259-7, doi:10.1007/978-3-642-15260-3

[26] Sam Elliott, Mark Allen, and Martin Kleppmann: personal communication, thread on twitter.com, October 15, 2015.

[27] Niklas Ekström, Mikhail Panchenko, and Jonathan Ellis: “Possible Issue with Read Repair?,” email thread on cassandra-dev mailing list, October 2012.

[28] Maurice P. Herlihy: “Wait-Free Synchronization,” *ACM Transactions on Programming Languages and Systems (TOPLAS)*, volume 13, number 1, pages 124-149, January 1991. doi:10.1145/114005.102808

[29] Armando Fox and Eric A. Brewer: “Harvest, Yield, and Scalable Tolerant Systems,” at 7th Workshop on Hot Topics in Operating Systems (HotOS), March 1999. doi:10.1109/HOTOS.1999.798396

[30] Seth Gilbert and Nancy Lynch: “Brewer’s Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services,” *ACM SIGACT News*, volume 33, number 2, pages 51-59, June 2002. doi:10.1145/564585.564601

[31] Seth Gilbert and Nancy Lynch: “Perspectives on the CAP Theorem,” *IEEE Computer Magazine*, volume 45, number 2, pages 30-36, February 2012. doi:10.1109/MC.2011.389

[32] Eric A. Brewer: “CAP Twelve Years Later: How the ‘Rules’ Have Changed,” *IEEE Computer Magazine*, volume 45, number 2, pages 23-29, February 2012. doi:10.1109/MC.2012.37

[33] Susan B. Davidson, Hector Garcia-Molina, and Dale Skeen: “Consistency in Partitioned Networks,” *ACM Computing Surveys*, volume 17, number 3, pages 341-370, September 1985. doi:10.1145/5505.5508

[34] Paul R. Johnson and Robert H. Thomas: “RFC 677: The Maintenance of Duplicate Databases,” Network Working Group, January 27, 1975.

[35] Bruce G. Lindsay, Patricia Griffiths Selinger, C. Galtieri, et al.: “Notes on Distributed Databases,” IBM Research, Research Report RJ2571(33471), July 1979.

[36] Michael J. Fischer and Alan Michael: “Sacrificing Serializability to Attain High Availability of Data in an Unreliable Network,” at 1st ACM Symposium on Principles of Database Systems (PODS), March 1982. doi:10.1145/588111.588124

[37] Eric A. Brewer: “NoSQL: Past, Present, Future,” at QCon San Francisco, November 2012.

[38] Henry Robinson: “CAP Confusion: Problems with ‘Partition Tolerance’,” blog.cloudera.com, April 26, 2010.

[39] Adrian Cockcroft: “Migrating to Microservices,” at QCon London, March 2014.

[40] Martin Kleppmann: “A Critique of the CAP Theorem,” arXiv:1509.05393, September 17, 2015.

[41] Nancy A. Lynch: “A Hundred Impossibility Proofs for Distributed Computing,” at 8th ACM Symposium on Principles of Distributed Computing (PODC), August 1989. doi:10.1145/72981.72982

[42] Hagit Attiya, Faith Ellen, and Adam Morrison: “Limitations of Highly-Available Eventually-Consistent Data Stores,” at ACM Symposium on Principles of Distributed Computing (PODC), July 2015. doi:10.1145/2767386.2767419

[43] Peter Sewell, Susmit Sarkar, Scott Owens, et al.: “x86-TSO: A Rigorous and Usable Programmer’s Model for x86 Multiprocessors,” *Communications of the ACM*, volume 53, number 7, pages 89-97, July 2010. doi:10.1145/1785414.1785443

[44] Martin Thompson: “Memory Barriers/Fences,” mechanicalsympathy.blogspot.co.uk, July 24, 2011.

[45] Ulrich Drepper: “What Every Programmer Should Know About Memory,” akkadia.org, November 21, 2007.

[46] Daniel J. Abadi: “Consistency Tradeoffs in Modern Distributed Database System Design,” *IEEE Computer Magazine*, volume 45, number 2, pages 37-42, February 2012. doi:10.1109/MC.2012.33

[47] Hagit Attiya and Jennifer L. Welch: “Sequential Consistency Versus Linearizability,” *ACM Transactions on Computer Systems (TOCS)*, volume 12, number 2, pages 91-122, May 1994. doi:10.1145/176575.176576

[48] Mustaque Ahamad, Gil Neiger, James E. Burns, et al.: “Causal Memory: Definitions, Implementation, and Programming,” *Distributed Computing*, volume 9, number 1, pages 37-49, March 1995. doi:10.1007/BF01784241

[49] Wyatt Lloyd, Michael J. Freedman, Michael Kaminsky, and David G. Andersen: “Stronger Semantics for Low-Latency Geo-Replicated Storage,” at 10th USENIX Symposium on Networked Systems Design and Implementation (NSDI), April 2013.

[50] Marek Zawirski, Annette Bieniusa, Valter Balegas, et al.: “SwiftCloud: Fault-Tolerant Geo-Replication Integrated All the Way to the Client Machine,” INRIA Research Report 8347, August 2013.

[51] Peter Bailis, Ali Ghodsi, Joseph M Hellerstein, and Ion Stoica: “Bolt-on Causal Consistency,” at ACM International Conference on Management of Data (SIGMOD), June 2013.

[52] Philippe Ajoux, Nathan Bronson, Sanjeev Kumar, et al.: “Challenges to Adopting Stronger Consistency at Scale,” at 15th USENIX Workshop on Hot Topics in Operating Systems (HotOS), May 2015.

[53] Peter Bailis: “Causality Is Expensive (and What to Do About It),” bailis.org, February 5, 2014.

[54] Ricardo Gonçalves, Paulo Sérgio Almeida, Carlos Baquero, and Victor Fonte: “Concise Server-Wide Causality Management for Eventually Consistent Data Stores,” at 15th IFIP International Conference on Distributed Applications and Interoperable Systems (DAIS), June 2015. doi:10.1007/978-3-319-19129-4_6

[55] Rob Conery: “A Better ID Generator for PostgreSQL,” rob.conery.io, May 29, 2014.

[56] Leslie Lamport: “Time, Clocks, and the Ordering of Events in a Distributed System,” *Communications of the ACM*, volume 21, number 7, pages 558-565, July 1978. doi:10.1145/359545.359563

[57] Xavier Défago, André Schiper, and Péter Urbán: “Total Order Broadcast and Multicast Algorithms: Taxonomy and Survey,” *ACM Computing Surveys*, volume 36, number 4, pages 372-421, December 2004. doi:10.1145/1041680.1041682

[58] Hagit Attiya and Jennifer Welch: *Distributed Computing: Fundamentals, Simulations and Advanced Topics*, 2nd edition. John Wiley & Sons, 2004. ISBN: 978-0-471-45324-6, doi:10.1002/0471478210

[59] Mahesh Balakrishnan, Dahlia Malkhi, Vijayan Prabhakaran, et al.: “CORFU: A Shared Log Design for Flash Clusters,” at 9th USENIX Symposium on Networked Systems Design and Implementation (NSDI), April 2012.

[60] Fred B. Schneider: “Implementing Fault-Tolerant Services Using the State Machine Approach: A Tutorial,” *ACM Computing Surveys*, volume 22, number 4, pages 299-319, December 1990.

[61] Alexander Thomson, Thaddeus Diamond, Shu-Chun Weng, et al.: “Calvin: Fast Distributed Transactions for Partitioned Database Systems,” at ACM International Conference on Management of Data (SIGMOD), May 2012.

[62] Mahesh Balakrishnan, Dahlia Malkhi, Ted Wobber, et al.: “Tango: Distributed Data Structures over a Shared Log,” at 24th ACM Symposium on Operating Systems Principles (SOSP), November 2013. doi:10.1145/2517349.2522732

[63] Robbert van Renesse and Fred B. Schneider: “Chain Replication for Supporting High Throughput and Availability,” at 6th USENIX Symposium on Operating System Design and Implementation (OSDI), December 2004.

[64] Leslie Lamport: “How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs,” *IEEE Transactions on Computers*, volume 28, number 9, pages 690-691, September 1979. doi:10.1109/TC.1979.1675439

[65] Enis Söztutar, Devaraj Das, and Carter Shanklin: “Apache HBase High Availability at the Next Level,” hortonworks.com, January 22, 2015.

[66] Brian F Cooper, Raghu Ramakrishnan, Utkarsh Srivastava, et al.: “PNUTS: Yahoo!’s Hosted Data Serving Platform,” at 34th International Conference on Very Large Data Bases (VLDB), August 2008. doi:10.14778/1454159.1454167

[67] Tushar Deepak Chandra and Sam Toueg: “Unreliable Failure Detectors for Reliable Distributed Systems,” *Journal of the ACM*, volume 43, number 2, pages 225-267, March 1996. doi:10.1145/226643.226647

[68] Michael J. Fischer, Nancy Lynch, and Michael S. Paterson: “Impossibility of Distributed Consensus with One Faulty Process,” *Journal of the ACM*, volume 32, number 2, pages 374-382, April 1985. doi:10.1145/3149.214121

[69] Michael Ben-Or: “Another Advantage of Free Choice: Completely Asynchronous Agreement Protocols,” at 2nd ACM Symposium on Principles of Distributed Computing (PODC), August 1983. doi:10.1145/800221.806707

[70] Jim N. Gray and Leslie Lamport: “Consensus on Transaction Commit,” *ACM Transactions on Database Systems (TODS)*, volume 31, number 1, pages 133-160, March 2006. doi:10.1145/1132863.1132867

[71] Rachid Guerraoui: “Revisiting the Relationship Between Non-Blocking Atomic Commitment and Consensus,” at 9th International Workshop on Distributed Algorithms (WDAG), September 1995. doi:10.1007/BFb0022140

[72] Thanumalayan Sankaranarayana Pillai, Vijay Chidambaram, Ramnatthan Alagappan, et al.: “All File Systems Are Not Created Equal: On the Complexity of Crafting Crash-Consistent Applications,” at 11th USENIX Symposium on Operating Systems Design and Implementation (OSDI), October 2014.

[73] Jim Gray: “The Transaction Concept: Virtues and Limitations,” at 7th International Conference on Very Large Data Bases (VLDB), September 1981.

[74] Hector Garcia-Molina and Kenneth Salem: “Sagas,” at ACM International Conference on Management of Data (SIGMOD), May 1987. doi:10.1145/38713.38742

[75] C. Mohan, Bruce G. Lindsay, and Ron Obermarck: “Transaction Management in the R* Distributed Database Management System,” *ACM Transactions on Database Systems*, volume 11, number 4, pages 378-396, December 1986. doi:10.1145/7239.7266

[76] “Distributed Transaction Processing: The XA Specification,” X/Open Company Ltd., Technical Standard XO/CAE/91/300, December 1991. ISBN: 978-1-872-63024-3

[77] Mike Spille: “XA Exposed, Part II,” jroller.com, April 3, 2004.

[78] Ivan Silva Neto and Francisco Reverbel: “Lessons Learned from Implementing WS-Coordination and WS-AtomicTransaction,” at 7th IEEE/ACIS International Conference on Computer and Information Science (ICIS), May 2008. doi:10.1109/ICIS.2008.75

[79] James E. Johnson, David E. Langworthy, Leslie Lamport, and Friedrich H. Vogt: “Formal Specification of a Web Services Protocol,” at 1st International Workshop on Web Services and Formal Methods (WS-FM), February 2004. doi:10.1016/j.entcs.2004.02.022

[80] Dale Skeen: “Nonblocking Commit Protocols,” at ACM International Conference on Management of Data (SIGMOD), April 1981. doi:10.1145/582318.582339

[81] Gregor Hohpe: “Your Coffee Shop Doesn’t Use Two-Phase Commit,” *IEEE Software*, volume 22, number 2, pages 64-66, March 2005. doi:10.1109/MS.2005.52

[82] Pat Helland: “Life Beyond Distributed Transactions: An Apostate’s Opinion,” at 3rd Biennial Conference on Innovative Data Systems Research (CIDR), January 2007.

[83] Jonathan Oliver: “My Beef with MSDTC and Two-Phase Commits,” blog.jonathanoliver.com, April 4, 2011.

[84] Oren Eini (Ayende Rahien): “The Fallacy of Distributed Transactions,” ayende.com, July 17, 2014.

[85] Clemens Vasters: “Transactions in Windows Azure (with Service Bus) — An Email Discussion,” vasters.com, July 30, 2012.

[86] “Understanding Transactionality in Azure,” NServiceBus Documentation, Particular Software, 2015.

[87] Randy Wigginton, Ryan Lowe, Marcos Albe, and Fernando Ipar: “Distributed Transactions in MySQL,” at MySQL Conference and Expo, April 2013.

[88] Mike Spille: “XA Exposed, Part I,” jroller.com, April 3, 2004.

[89] Ajmer Dhariwal: “Orphaned MSDTC Transactions (-2 spids),” eraofdata.com, December 12, 2008.

[90] Paul Randal: “Real World Story of DBCC PAGE Saving the Day,” sqlskills.com, June 19, 2013.

[91] “in-doubt xact resolution Server Configuration Option,” SQL Server 2016 documentation, Microsoft, Inc., 2016.

[92] Cynthia Dwork, Nancy Lynch, and Larry Stockmeyer: “Consensus in the Presence of Partial Synchrony,” *Journal of the ACM*, volume 35, number 2, pages 288-323, April 1988. doi:10.1145/42282.42283

[93] Miguel Castro and Barbara H. Liskov: “Practical Byzantine Fault Tolerance and Proactive Recovery,” *ACM Transactions on Computer Systems*, volume 20, number 4, pages 396-461, November 2002. doi:10.1145/571637.571640

[94] Brian M. Oki and Barbara H. Liskov: “Viewstamped Replication: A New Primary Copy Method to Support Highly-Available Distributed Systems,” at 7th ACM Symposium on Principles of Distributed Computing (PODC), August 1988. doi:10.1145/62546.62549

[95] Barbara H. Liskov and James Cowling: “Viewstamped Replication Revisited,” Massachusetts Institute of Technology, Tech Report MIT-CSAIL-TR-2012-021, July 2012.

[96] Leslie Lamport: “The Part-Time Parliament,” *ACM Transactions on Computer Systems*, volume 16, number 2, pages 133-169, May 1998. doi:10.1145/279227.279229

[97] Leslie Lamport: “Paxos Made Simple,” *ACM SIGACT News*, volume 32, number 4, pages 51-58, December 2001.

[98] Tushar Deepak Chandra, Robert Griesemer, and Joshua Redstone: “Paxos Made Live - An Engineering Perspective,” at 26th ACM Symposium on Principles of Distributed Computing (PODC), June 2007.

[99] Robbert van Renesse: “Paxos Made Moderately Complex,” cs.cornell.edu, March 2011.

[100] Diego Ongaro: “Consensus: Bridging Theory and Practice,” PhD Thesis, Stanford University, August 2014.

[101] Heidi Howard, Malte Schwarzkopf, Anil Madhavapeddy, and Jon Crowcroft: “Raft Refloated: Do We Have Consensus?,” *ACM SIGOPS Operating Systems Review*, volume 49, number 1, pages 12-21, January 2015. doi:10.1145/2723872.2723876

[102] André Medeiros: “ZooKeeper’s Atomic Broadcast Protocol: Theory and Practice,” Aalto University School of Science, March 20, 2012.

[103] Robbert van Renesse, Nicolas Schiper, and Fred B. Schneider: “Vive La Différence: Paxos vs. Viewstamped Replication vs. Zab,” *IEEE Transactions on Dependable and Secure Computing*, volume 12, number 4, pages 472-484, September 2014. doi:10.1109/TDSC.2014.2355848

[104] Will Portnoy: “Lessons Learned from Implementing Paxos,” blog.willportnoy.com, June 14, 2012.

[105] Heidi Howard, Dahlia Malkhi, and Alexander Spiegelman: “Flexible Paxos: Quorum Intersection Revisited,” arXiv:1608.06696, August 24, 2016.

[106] Heidi Howard and Jon Crowcroft: “Coracle: Evaluating Consensus at the Internet Edge,” at Annual Conference of the ACM Special Interest Group on Data Communication (SIGCOMM), August 2015. doi:10.1145/2829988.2790010

[107] Kyle Kingsbury: “Call Me Maybe: Elasticsearch 1.5.0,” aphyr.com, April 27, 2015.

[108] Ivan Kelly: “BookKeeper Tutorial,” github.com, October 2014.

[109] Camille Fournier: “Consensus Systems for the Skeptical Architect,” at Craft Conference, Budapest, Hungary, April 2015.

[110] Kenneth P. Birman: “A History of the Virtual Synchrony Replication Model,” in *Replication: Theory and Practice*, Springer LNCS volume 5959, chapter 6, pages 91-120, 2010. ISBN: 978-3-642-11293-5, doi:10.1007/978-3-642-11294-2_6
