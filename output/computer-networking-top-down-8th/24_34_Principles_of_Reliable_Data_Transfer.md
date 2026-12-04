các hàm đặt ở các tầng thấp hơn có thể thừa hoặc ít giá trị so với chi phí cung cấp chúng ở tầng cao hơn.” Vì IP được thiết kế chạy trên hầu hết mọi giao thức tầng 2, việc tầng vận chuyển cung cấp kiểm tra lỗi như một biện pháp an toàn là hữu ích. Mặc dù UDP có kiểm tra lỗi, nó không làm gì để phục hồi sau lỗi. Một số triển khai UDP đơn giản loại bỏ phân đoạn bị hỏng; số khác chuyển phân đoạn hỏng cho ứng dụng kèm cảnh báo. Như vậy là kết thúc phần bàn về UDP. Chúng ta sớm thấy TCP cũng cung cấp truyền dữ liệu đáng tin cậy (reliable data transfer) cho ứng dụng của nó, cùng các dịch vụ khác mà UDP không có. Tất nhiên TCP cũng phức tạp hơn UDP. Trước khi bàn TCP, hữu ích nếu lùi lại một bước và trước hết thảo luận các nguyên lý nền tảng của truyền dữ liệu đáng tin cậy.

## 3.4 Nguyên lý truyền dữ liệu đáng tin cậy

Trong mục này, chúng tôi xem xét bài toán truyền dữ liệu đáng tin cậy trong bối cảnh tổng quát. Điều này là phù hợp vì bài toán triển khai truyền dữ liệu đáng tin cậy không chỉ xảy ra ở tầng vận chuyển mà còn ở tầng liên kết và tầng ứng dụng. Bài toán tổng quát do đó có tầm quan trọng trung tâm đối với mạng máy tính. Thật vậy, nếu phải liệt kê “top mười” bài toán nền tảng trong toàn bộ mạng máy tính, đây sẽ là ứng viên dẫn đầu. Ở mục tiếp theo, chúng ta sẽ xem TCP và chỉ ra, cụ thể, TCP khai thác nhiều nguyên lý sắp được mô tả. Hình 3.8 minh họa khung làm việc cho việc nghiên cứu truyền dữ liệu đáng tin cậy. Trừu tượng dịch vụ cung cấp cho thực thể tầng trên là một kênh đáng tin cậy mà qua đó dữ liệu có thể được truyền. Với kênh đáng tin cậy, không có bit dữ liệu nào bị hỏng (đảo từ 0 thành 1 hoặc ngược lại) hoặc mất, và tất cả được giao theo đúng thứ tự đã gửi. Đây chính xác là mô hình dịch vụ TCP cung cấp cho các ứng dụng Internet gọi nó. Trách nhiệm của giao thức truyền dữ liệu đáng tin cậy là triển khai trừu tượng dịch vụ này. Nhiệm vụ này trở nên khó vì tầng bên dưới giao thức truyền dữ liệu đáng tin cậy có thể không đáng tin cậy. Ví dụ TCP là giao thức truyền dữ liệu đáng tin cậy được triển khai trên tầng mạng đầu cuối–đầu cuối không đáng tin cậy (IP). Nói chung hơn, tầng bên dưới hai điểm cuối giao tiếp đáng tin cậy có thể là một liên kết vật lý đơn (như với giao thức truyền dữ liệu tầng liên kết) hoặc một internetwork toàn cầu (như với giao thức tầng vận chuyển). Tuy nhiên, cho mục đích của chúng ta, ta có thể xem tầng thấp hơn này đơn giản như một kênh điểm–điểm không đáng tin cậy. Trong mục này, chúng ta sẽ dần dần xây dựng phía gửi và phía nhận của một giao thức truyền dữ liệu đáng tin cậy, xét các mô hình kênh bên dưới ngày càng phức tạp. Chẳng hạn, ta sẽ xem cần cơ chế giao thức nào khi kênh bên dưới có thể làm hỏng bit hoặc làm mất cả gói tin. Một giả định ta duy trì xuyên suốt thảo luận ở đây là gói tin sẽ được giao theo thứ tự đã gửi, với khả năng một số gói bị mất; tức kênh bên dưới sẽ không sắp xếp lại gói tin. Hình 3.8(b) minh họa các giao diện của giao thức truyền dữ liệu của ta. Phía gửi của giao thức truyền dữ liệu sẽ được tầng trên gọi qua `rdt_send()`. Nó sẽ chuyển dữ liệu cần giao cho tầng trên ở phía nhận. (Ở đây *rdt* là viết tắt của *reliable data transfer protocol* và `_send` cho biết phía gửi của rdt đang được gọi. Bước đầu khi phát triển bất kỳ giao thức nào là chọn tên hay!) Ở phía nhận, `rdt_rcv()` được gọi khi một gói tin đến từ phía nhận của kênh. Khi giao thức rdt muốn giao dữ liệu lên tầng trên, nó làm vậy bằng cách gọi `deliver_data()`. Trong phần sau, ta dùng thuật ngữ “gói tin (Packet)” thay vì “phân đoạn (segment)” tầng vận chuyển. Vì lý thuyết phát triển trong mục này áp dụng cho mạng máy tính nói chung chứ không chỉ tầng vận chuyển Internet, thuật ngữ chung “gói tin” có lẽ phù hợp hơn ở đây.

![Hình 3.8](images/fig_3_8.png)

*Hình 3.8 ♦ Truyền dữ liệu đáng tin cậy: Mô hình dịch vụ và triển khai dịch vụ*

Nhãn trên hình: a. Dịch vụ được cung cấp — Kênh đáng tin cậy; Kênh không đáng tin cậy; Tầng ứng dụng; Tầng vận chuyển; Tầng mạng; Tiến trình gửi; Tiến trình nhận; Chú thích: Dữ liệu; Gói tin. b. Triển khai dịch vụ — Giao thức truyền dữ liệu đáng tin cậy (phía gửi); Giao thức truyền dữ liệu đáng tin cậy (phía nhận); `rdt_send()`; `udt_send()`; `rdt_rcv()`; `deliver_data()`.

Trong mục này, ta chỉ xét trường hợp truyền dữ liệu một chiều, tức từ phía gửi sang phía nhận. Trường hợp truyền dữ liệu hai chiều đáng tin cậy (song công đầy đủ, full-duplex) về mặt khái niệm không khó hơn nhưng giải thích đáng kể tẻ nhạt hơn. Dù chỉ xét truyền một chiều, quan trọng là lưu ý phía gửi và phía nhận của giao thức vẫn cần truyền gói tin theo cả hai hướng, như Hình 3.8 chỉ ra. Ta sớm thấy, ngoài trao đổi gói tin chứa dữ liệu cần truyền, phía gửi và phía nhận của rdt còn cần trao đổi gói tin điều khiển qua lại. Cả phía gửi và phía nhận của rdt đều gửi gói tin sang phía kia bằng lời gọi `udt_send()` (ở đây *udt* là *unreliable data transfer*).

### 3.4.1 Xây dựng giao thức truyền dữ liệu đáng tin cậy

Giờ ta lần lượt đi qua một loạt giao thức, mỗi giao thức phức tạp hơn, để đạt một giao thức truyền dữ liệu đáng tin cậy hoàn hảo.

#### Truyền dữ liệu đáng tin cậy trên kênh hoàn toàn đáng tin cậy: rdt1.0

Trước hết ta xét trường hợp đơn giản nhất, kênh bên dưới hoàn toàn đáng tin cậy. Bản thân giao thức, gọi là rdt1.0, là tầm thường. Định nghĩa máy trạng thái hữu hạn (finite-state machine, FSM) cho bên gửi và bên nhận rdt1.0 được cho ở Hình 3.9. FSM ở Hình 3.9(a) định nghĩa hoạt động bên gửi, FSM ở Hình 3.9(b) định nghĩa hoạt động bên nhận. Quan trọng là có FSM riêng cho bên gửi và bên nhận. FSM bên gửi và bên nhận trong Hình 3.9 mỗi bên chỉ có một trạng thái. Mũi tên trong mô tả FSM chỉ chuyển trạng thái của giao thức. (Vì mỗi FSM trong Hình 3.9 chỉ có một trạng thái, mọi chuyển tiếp buộc phải từ trạng thái đó quay lại chính nó; ta sẽ sớm thấy sơ đồ trạng thái phức tạp hơn.) Sự kiện gây chuyển tiếp được ghi phía trên đường ngang gắn nhãn chuyển tiếp, và hành động khi sự kiện xảy ra ghi phía dưới đường ngang. Khi không có hành động trên một sự kiện, hoặc không có sự kiện mà vẫn có hành động, ta dùng ký hiệu Λ phía dưới hoặc phía trên đường ngang để biểu thị tường minh việc không có hành động hoặc sự kiện. Trạng thái khởi tầu của FSM được chỉ bằng mũi tên nét đứt. Dù FSM trong Hình 3.9 chỉ có một trạng thái, các FSM sắp tới có nhiều trạng thái, nên cần xác định trạng thái khởi tầu của mỗi FSM. Phía gửi của rdt đơn giản nhận dữ liệu từ tầng trên qua sự kiện `rdt_send(data)`, tạo gói tin chứa dữ liệu (hành động `make_pkt(data)`) và gửi gói tin vào kênh. Trên thực tế, sự kiện `rdt_send(data)` sẽ đến từ lời gọi thủ tục (ví dụ tới `rdt_send()`) của ứng dụng tầng trên.

![Hình 3.9](images/fig_3_9.png)

*Hình 3.9 ♦ rdt1.0 — Giao thức cho kênh hoàn toàn đáng tin cậy*

Nhãn trên hình: a. rdt1.0: phía gửi — Chờ gọi từ tầng trên; `rdt_send(data)`; `packet=make_pkt(data)`; `udt_send(packet)`. b. rdt1.0: phía nhận — Chờ gọi từ tầng dưới; `rdt_rcv(packet)`; `extract(packet,data)`; `deliver_data(data)`.

Ở phía nhận, rdt nhận gói tin từ kênh bên dưới qua sự kiện `rdt_rcv(packet)`, lấy dữ liệu khỏi gói tin (hành động `extract(packet, data)`) và chuyển dữ liệu lên tầng trên (hành động `deliver_data(data)`). Trên thực tế, sự kiện `rdt_rcv(packet)` sẽ đến từ lời gọi thủ tục (ví dụ tới `rdt_rcv()`) từ giao thức tầng dưới. Trong giao thức đơn giản này, không có khác biệt giữa đơn vị dữ liệu và gói tin. Mọi luồng gói tin đều từ bên gửi sang bên nhận; với kênh hoàn toàn đáng tin cậy, phía nhận không cần phản hồi cho bên gửi vì không có gì có thể sai! Ta cũng giả định phía nhận có thể nhận dữ liệu nhanh bằng tốc độ bên gửi gửi. Vì vậy phía nhận không cần yêu cầu bên gửi chậm lại!

#### Truyền dữ liệu đáng tin cậy trên kênh có lỗi bit: rdt2.0

Mô hình thực tế hơn của kênh bên dưới là các bit trong gói tin có thể bị hỏng. Lỗi bit thường xảy ra ở thành phần vật lý của mạng khi gói tin được truyền, lan truyền hoặc được đệm. Ta vẫn tạm giả định mọi gói tin gửi đi đều được nhận (dù bit có thể hỏng) theo đúng thứ tự đã gửi. Trước khi phát triển giao thức truyền thông tin đáng tin cậy trên kênh như vậy, hãy xem con người có thể xử lý tình huống này thế nào. Hãy nghĩ bạn đọc một tin nhắn dài qua điện thoại. Trong kịch bản điển hình, người ghi có thể nói “OK” sau mỗi câu đã nghe, hiểu và ghi lại. Nếu người ghi nghe câu bị méo, bạn được yêu cầu nhắc lại câu đó. Giao thức đọc–ghi tin nhắn này dùng cả xác nhận dương (“OK”) và xác nhận âm (“Xin nhắc lại.”). Các thông điệp điều khiển này cho phép bên nhận báo bên gửi biết phần nào đã nhận đúng và phần nào nhận sai nên cần lặp lại. Trong mạng máy tính, giao thức truyền dữ liệu đáng tin cậy dựa trên truyền lại như vậy được gọi là giao thức ARQ (*Automatic Repeat reQuest*). Về cơ bản, ba khả năng bổ sung của giao thức cần có trong ARQ để xử lý lỗi bit:

- **Phát hiện lỗi.** Trước hết cần cơ chế để bên nhận phát hiện khi có lỗi bit. Nhớ lại ở mục trước UDP dùng trường tổng kiểm Internet cho đúng mục đích này. Ở Chương 6, ta sẽ xem kỹ hơn kỹ thuật phát hiện và sửa lỗi; các kỹ thuật này cho phép bên nhận phát hiện và có thể sửa lỗi bit gói tin. Hiện tại ta chỉ cần biết các kỹ thuật này đòi hỏi bên gửi gửi thêm bit (ngoài bit dữ liệu gốc) tới bên nhận; các bit này được gom vào trường tổng kiểm của gói tin dữ liệu rdt2.0.

- **Phản hồi từ bên nhận.** Vì bên gửi và bên nhận thường chạy trên các hệ thống đầu cuối khác nhau, có thể cách nhau hàng nghìn dặm, cách duy nhất để bên gửi biết quan điểm của bên nhận (ở đây là gói tin có được nhận đúng hay không) là bên nhận cung cấp phản hồi tường minh cho bên gửi. Trả lời ACK (xác nhận dương) và NAK (xác nhận âm) trong kịch bản đọc–ghi là ví dụ phản hồi như vậy. Giao thức rdt2.0 của ta tương tự sẽ gửi gói tin ACK và NAK từ bên nhận về bên gửi. Về nguyên lý, các gói tin này chỉ cần dài một bit; ví dụ giá trị 0 có thể biểu thị NAK và giá trị 1 biểu thị ACK.

- **Truyền lại.** Gói tin nhận lỗi ở bên nhận sẽ được bên gửi truyền lại.

Hình 3.10 cho biểu diễn FSM của rdt2.0, giao thức truyền dữ liệu dùng phát hiện lỗi, xác nhận dương và xác nhận âm. Phía gửi của rdt2.0 có hai trạng thái. Ở trạng thái ngoài cùng bên trái, giao thức phía gửi chờ dữ liệu được chuyển xuống từ tầng trên. Khi xảy ra sự kiện `rdt_send(data)`, bên gửi tạo gói tin (`sndpkt`) chứa dữ liệu cần gửi, kèm tổng kiểm gói tin (ví dụ như Mục 3.3.2 với phân đoạn UDP), rồi gửi gói tin qua thao tác `udt_send(sndpkt)`. Ở trạng thái ngoài cùng bên phải, giao thức phía gửi chờ gói tin ACK hoặc NAK từ bên nhận. Nếu nhận gói tin ACK (ký hiệu `rdt_rcv(rcvpkt) && isACK(rcvpkt)` trong Hình 3.10 tương ứng sự kiện này), bên gửi biết gói tin vừa truyền đã được nhận đúng và giao thức trở về trạng thái chờ dữ liệu từ tầng trên. Nếu nhận NAK, giao thức truyền lại gói tin cuối và chờ ACK hoặc NAK bên nhận trả về đối với gói tin truyền lại. Quan trọng là khi bên gửi ở trạng thái chờ ACK hoặc NAK, nó không thể nhận thêm dữ liệu từ tầng trên; tức sự kiện `rdt_send()` không thể xảy ra; điều đó chỉ xảy ra sau khi bên gửi nhận ACK và rời trạng thái này. Vì vậy bên gửi sẽ không gửi mảnh dữ liệu mới cho đến khi chắc chắn bên nhận đã nhận đúng gói tin hiện tại. Do hành vi này, các giao thức như rdt2.0 được gọi là giao thức **dừng-và-chờ (stop-and-wait)**.

![Hình 3.10](images/fig_3_10.png)

*Hình 3.10 ♦ rdt2.0 — Giao thức cho kênh có lỗi bit*

Nhãn trên hình: a. rdt2.0: phía gửi — Chờ gọi từ tầng trên; Chờ ACK hoặc NAK; `rdt_send(data)`; `sndpkt=make_pkt(data,checksum)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && isNAK(rcvpkt)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && isACK(rcvpkt)`. b. rdt2.0: phía nhận — Chờ gọi từ tầng dưới; `rdt_rcv(rcvpkt) && corrupt(rcvpkt)`; `sndpkt=make_pkt(NAK)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt)`; `extract(rcvpkt,data)`; `deliver_data(data)`; `sndpkt=make_pkt(ACK)`; `udt_send(sndpkt)`.

FSM phía nhận của rdt2.0 vẫn chỉ có một trạng thái. Khi gói tin đến, bên nhận trả lời ACK hoặc NAK tùy gói tin có bị hỏng hay không. Trong Hình 3.10, ký hiệu `rdt_rcv(rcvpkt) && corrupt(rcvpkt)` tương ứng sự kiện gói tin được nhận và bị phát hiện lỗi. Giao thức rdt2.0 có vẻ hoạt động được nhưng, không may, có lỗ hổng chết người. Cụ thể, ta chưa tính tới khả năng gói tin ACK hoặc NAK cũng bị hỏng! (Trước khi đọc tiếp, bạn nên nghĩ cách sửa.) Không may, sơ suất nhỏ này không vô hại như có vẻ. Tối thiểu ta cần thêm bit tổng kiểm vào gói tin ACK/NAK để phát hiện lỗi như vậy. Câu hỏi khó hơn là giao thức phục hồi thế nào khi ACK hoặc NAK bị lỗi. Khó khăn ở chỗ nếu ACK hoặc NAK bị hỏng, bên gửi không có cách biết bên nhận đã nhận đúng mảnh dữ liệu vừa truyền hay chưa.

Xét ba khả năng xử lý ACK hoặc NAK bị hỏng:

- Với khả năng thứ nhất, xem con người có thể làm gì khi đọc–ghi tin. Nếu người nói không hiểu trả lời “OK” hoặc “Xin nhắc lại” của người ghi, người nói có lẽ hỏi: “Bạn nói gì?” (đưa loại gói tin mới từ người nói sang người ghi vào giao thức). Người ghi sẽ nhắc lại câu trả lời. Nhưng nếu câu “Bạn nói gì?” bị méo? Người ghi không biết câu méo là phần đọc hay yêu cầu nhắc lại câu trả lời cuối, có lẽ lại đáp “Bạn nói gì?” — và câu trả lời đó cũng có thể méo. Rõ ràng ta đang đi vào ngõ cụt.

- Phương án thứ hai là thêm đủ bit tổng kiểm để bên gửi không chỉ phát hiện mà còn phục hồi lỗi bit. Cách này giải quyết ngay vấn đề cho kênh có thể làm hỏng gói tin nhưng không làm mất.

- Phương án thứ ba là bên gửi đơn giản truyền lại gói tin dữ liệu hiện tại khi nhận ACK hoặc NAK bị méo. Tuy nhiên cách này đưa gói tin trùng lặp vào kênh bên gửi–bên nhận. Khó khăn cốt lõi với gói tin trùng là bên nhận không biết ACK hoặc NAK cuối cùng nó gửi có được bên gửi nhận đúng hay không. Do đó bên nhận không thể biết trước gói tin đến chứa dữ liệu mới hay là truyền lại!

Giải pháp đơn giản cho vấn đề mới (và được hầu hết giao thức truyền dữ liệu hiện có, gồm TCP, áp dụng) là thêm trường mới vào gói tin dữ liệu và cho bên gửi đánh **số thứ tự (sequence number)** gói tin dữ liệu trong trường này. Bên nhận chỉ cần kiểm tra số thứ tự để biết gói tin nhận được có phải truyền lại hay không. Với trường hợp đơn giản của giao thức dừng-và-chờ, số thứ tự 1 bit là đủ, vì cho phép bên nhận biết bên gửi đang truyền lại gói tin vừa truyền (số thứ tự gói tin nhận trùng số thứ tự gói tin nhận gần nhất) hay gói tin mới (số thứ tự thay đổi, tiến “về phía trước” theo số học modulo-2). Vì hiện ta giả định kênh không làm mất gói tin, gói tin ACK và NAK không cần chỉ số thứ tự gói tin mà chúng xác nhận. Bên gửi biết ACK hoặc NAK nhận được (dù méo hay không) được sinh đáp lại gói tin dữ liệu vừa truyền gần nhất. Hình 3.11 và 3.12 cho mô tả FSM của rdt2.1, phiên bản đã sửa của rdt2.0. FSM bên gửi và bên nhận rdt2.1 mỗi bên giờ có gấp đôi số trạng thái trước, vì trạng thái giao thức phải phản ánh gói tin đang được gửi (bên gửi) hoặc đang được mong đợi (bên nhận) có số thứ tự 0 hay 1. Lưu ý các hành động ở trạng thái gửi hoặc mong đợi gói tin đánh số 0 là ảnh gương của trạng thái gói tin đánh số 1; khác biệt chủ yếu ở xử lý số thứ tự. Giao thức rdt2.1 dùng cả xác nhận dương và âm từ bên nhận tới bên gửi. Khi nhận gói tin không đúng thứ tự, bên nhận gửi xác nhận dương cho gói tin đã nhận. Khi nhận gói tin hỏng, bên nhận gửi xác nhận âm.

![Hình 3.11](images/fig_3_11.png)

*Hình 3.11 ♦ Bên gửi rdt2.1*

Nhãn trên hình: Chờ gọi 0 từ tầng trên; Chờ ACK hoặc NAK 0; Chờ gọi 1 từ tầng trên; Chờ ACK hoặc NAK 1; `rdt_send(data)`; `sndpkt=make_pkt(0,data,checksum)` / `make_pkt(1,...)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && (corrupt(rcvpkt)|| isNAK(rcvpkt))`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && isACK(rcvpkt)`.

![Hình 3.12](images/fig_3_12.png)

*Hình 3.12 ♦ Bên nhận rdt2.1*

Nhãn trên hình: Chờ 0 từ tầng dưới; Chờ 1 từ tầng dưới; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && has_seq0(rcvpkt)` / `has_seq1(rcvpkt)`; `extract(rcvpkt,data)`; `deliver_data(data)`; `sndpkt=make_pkt(ACK,checksum)` hoặc `make_pkt(NAK,checksum)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && corrupt(rcvpkt)`.

Ta có thể đạt hiệu ứng tương tự NAK nếu thay vì gửi NAK, ta gửi ACK cho gói tin nhận đúng gần nhất. Bên gửi nhận hai ACK cho cùng một gói tin (tức nhận ACK trùng lặp) biết rằng bên nhận không nhận đúng gói tin ngay sau gói tin được ACK hai lần. Giao thức truyền dữ liệu đáng tin cậy không dùng NAK cho kênh có lỗi bit là rdt2.2, cho ở Hình 3.13 và 3.14. Một thay đổi tinh vi giữa rdt2.1 và rdt2.2 là bên nhận giờ phải gồm số thứ tự gói tin được xác nhận trong thông điệp ACK (làm bằng cách thêm đối số `ACK,0` hoặc `ACK,1` trong `make_pkt()` ở FSM bên nhận), và bên gửi phải kiểm tra số thứ tự gói tin được xác nhận trong ACK nhận được (bằng đối số 0 hoặc 1 trong `isACK()` ở FSM bên gửi).

#### Truyền dữ liệu đáng tin cậy trên kênh mất gói và có lỗi bit: rdt3.0

Giả sử ngoài làm hỏng bit, kênh bên dưới còn có thể làm mất gói tin — sự kiện không hiếm trong mạng máy tính ngày nay (gồm Internet). Giờ giao thức phải đối phó thêm hai mối quan tâm: làm sao phát hiện mất gói và làm gì khi mất gói. Việc dùng tổng kiểm, số thứ tự, gói tin ACK và truyền lại — các kỹ thuật đã phát triển trong rdt2.2 — giúp trả lời mối quan tâm thứ hai. Mối quan tâm đầu đòi hỏi thêm cơ chế giao thức. Có nhiều hướng xử lý mất gói (thêm vài hướng trong bài tập cuối chương). Ở đây ta đặt gánh nặng phát hiện và phục hồi mất gói lên bên gửi. Giả sử bên gửi truyền gói tin dữ liệu và gói tin đó, hoặc ACK của bên nhận cho gói tin đó, bị mất. Trong cả hai trường hợp, bên gửi không nhận phản hồi từ bên nhận. Nếu bên gửi chịu chờ đủ lâu để chắc chắn gói tin đã mất, nó có thể đơn giản truyền lại gói tin dữ liệu. Bạn nên tự thuyết phục rằng giao thức này thật sự hoạt động. Nhưng bên gửi phải chờ bao lâu để chắc chắn có gì đó đã mất? Bên gửi rõ ràng phải chờ ít nhất bằng độ trễ vòng quanh giữa bên gửi và bên nhận (có thể gồm đệm tại router trung gian) cộng thời gian xử lý gói tin ở bên nhận. Trong nhiều mạng, độ trễ cực đại xấu nhất này rất khó ước lượng, chứ đừng nói biết chắc. Hơn nữa, giao thức lý tưởng phục hồi mất gói càng sớm càng tốt; chờ độ trễ xấu nhất có thể kéo dài thời gian chờ trước khi bắt đầu phục hồi lỗi. Cách thực tế được áp dụng là bên gửi chọn một giá trị thời gian sao cho mất gói có khả năng xảy ra, dù không chắc chắn. Nếu không nhận ACK trong khoảng thời gian đó, gói tin được truyền lại. Lưu ý nếu gói tin gặp độ trễ đặc biệt lớn, bên gửi có thể truyền lại dù cả gói tin dữ liệu lẫn ACK đều không mất. Điều này mở khả năng gói tin dữ liệu trùng trên kênh bên gửi–bên nhận. May mắn là rdt2.2 đã đủ chức năng (số thứ tự) để xử lý gói tin trùng. Từ góc nhìn bên gửi, truyền lại là phương thuốc vạn năng. Bên gửi không biết gói tin dữ liệu bị mất, ACK bị mất, hay gói tin hoặc ACK chỉ bị trễ quá mức. Trong mọi trường hợp, hành động giống nhau: truyền lại. Triển khai cơ chế truyền lại theo thời gian cần bộ đếm thời gian có thể ngắt bên gửi sau khi hết một khoảng thời gian. Bên gửi do đó cần (1) khởi động bộ đếm mỗi lần gửi gói tin (lần đầu hoặc truyền lại), (2) phản ứng ngắt bộ đếm (hành động thích hợp), và (3) dừng bộ đếm. Hình 3.15 cho FSM bên gửi của rdt3.0, giao thức truyền dữ liệu đáng tin cậy trên kênh có thể làm hỏng hoặc mất gói tin; trong bài tập về nhà, bạn sẽ được yêu cầu đưa ra FSM bên nhận cho rdt3.0. Hình 3.16 cho cách giao thức hoạt động khi không mất hoặc trễ gói tin và cách xử lý mất gói tin dữ liệu.

![Hình 3.13](images/fig_3_13.png)

*Hình 3.13 ♦ Bên gửi rdt2.2*

Nhãn trên hình: Chờ gọi 0/1 từ tầng trên; Chờ ACK 0/1; `rdt_send(data)`; `sndpkt=make_pkt(0|1,data,checksum)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && (corrupt(rcvpkt)|| isACK(rcvpkt,1|0))`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && isACK(rcvpkt,0|1)`.

![Hình 3.14](images/fig_3_14.png)

*Hình 3.14 ♦ Bên nhận rdt2.2*

Nhãn trên hình: Chờ 0/1 từ tầng dưới; `rdt_rcv(rcvpkt) && (corrupt(rcvpkt)|| has_seq0|has_seq1(rcvpkt))`; `sndpkt=make_pkt(ACK,0|1,checksum)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && has_seq1|has_seq0(rcvpkt)`; `extract(rcvpkt,data)`; `deliver_data(data)`.

![Hình 3.15](images/fig_3_15.png)

*Hình 3.15 ♦ Bên gửi rdt3.0*

Nhãn trên hình: Chờ gọi 0/1 từ tầng trên; Chờ ACK 0/1; `timeout`; `udt_send(sndpkt)`; `start_timer` / `stop_timer`; `rdt_send(data)`; `sndpkt=make_pkt(0|1,data,checksum)`; `udt_send(sndpkt)`; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && isACK(rcvpkt,0|1)`; `rdt_rcv(rcvpkt) && (corrupt(rcvpkt)|| isACK(rcvpkt,0|1))`.

![Hình 3.16](images/fig_3_16.png)

*Hình 3.16 ♦ Hoạt động của rdt3.0, giao thức bit xen kẽ (alternating-bit protocol)*

Nhãn trên hình: a. Hoạt động không mất gói — Bên gửi / Bên nhận; `send pkt0`, `rcv pkt0 send ACK0`, `pkt1`, `ACK0`, v.v. b. Mất gói tin — `(loss) X`. c. Mất ACK. d. Hết thời gian chờ sớm — `timeout resend pkt1`; `detect duplicate`.

Trong Hình 3.16, thời gian tiến từ trên xuống dưới; thời điểm nhận gói tin nhất thiết muộn hơn thời điểm gửi do độ trễ truyền và lan truyền. Trong Hình 3.16(b)–(d), dấu ngoặc phía gửi chỉ thời điểm đặt bộ đếm và sau đó hết thời gian chờ. Một số khía cạnh tinh vi hơn của giao thức được khám phá trong bài tập cuối mục này. Vì số thứ tự gói tin xen kẽ giữa 0 và 1, giao thức rdt3.0 đôi khi được gọi là **giao thức bit xen kẽ (alternating-bit protocol)**. Ta đã gom đủ các yếu tố then chốt của giao thức truyền dữ liệu. Tổng kiểm, số thứ tự, bộ đếm thời gian, và gói tin xác nhận dương và âm đều đóng vai trò then chốt và cần thiết trong hoạt động giao thức. Giờ ta đã có giao thức truyền dữ liệu đáng tin cậy hoạt động được!

### 3.4.2 Giao thức truyền dữ liệu đáng tin cậy dùng đường ống (pipelined)

Giao thức rdt3.0 về chức năng là đúng, nhưng khó ai hài lòng với hiệu năng của nó, đặc biệt trên mạng tốc độ cao ngày nay. Vấn đề hiệu năng của rdt3.0 nằm ở chỗ nó là giao thức dừng-và-chờ. Để thấy tác động hiệu năng của hành vi dừng-và-chờ, xét trường hợp lý tưởng hai máy chủ, một ở bờ Tây Hoa Kỳ và một ở bờ Đông, như Hình 3.17. Độ trễ lan truyền vòng quanh tốc độ ánh sáng giữa hai hệ thống đầu cuối, RTT, khoảng 30 mili giây. Giả sử chúng được nối bởi kênh có tốc độ truyền $R$ bằng 1 Gbps ($10^9$ bit/giây). Với kích thước gói tin $L$ bằng 1.000 byte (8.000 bit) mỗi gói, gồm cả tiêu đề và dữ liệu, thời gian thực sự truyền gói tin vào liên kết 1 Gbps là

$$d_{\text{trans}} = \frac{L}{R} = \frac{8000\ \text{bit}}{10^9\ \text{bit/giây}} = 8\ \mu\text{s}$$

Hình 3.18(a) cho thấy với giao thức dừng-và-chờ, nếu bên gửi bắt đầu gửi gói tin tại $t = 0$, thì tại $t = L/R = 8\ \mu\text{s}$, bit cuối vào kênh ở phía gửi. Gói tin thực hiện hành trình xuyên lục địa 15 ms, bit cuối gói tin xuất hiện ở bên nhận tại $t = \text{RTT}/2 + L/R = 15{,}008$ ms. Giả sử đơn giản gói tin ACK cực nhỏ (bỏ qua thời gian truyền) và bên nhận có thể gửi ACK ngay khi nhận bit cuối gói tin dữ liệu, ACK quay về bên gửi tại $t = \text{RTT} + L/R = 30{,}008$ ms. Lúc đó bên gửi mới truyền được thông điệp tiếp theo. Vậy trong 30,008 ms, bên gửi chỉ thực sự gửi 0,008 ms. Nếu định nghĩa **mức sử dụng (utilization)** của bên gửi (hoặc kênh) là phần thời gian bên gửi thực sự bận gửi bit vào kênh, phân tích trong Hình 3.18(a) cho thấy giao thức dừng-và-chờ có mức sử dụng bên gửi $U_{\text{sender}}$ khá tệ:

$$U_{\text{sender}} = \frac{L/R}{\text{RTT} + L/R} = \frac{0{,}008}{30{,}008} = 0{,}00027$$

![Hình 3.17](images/fig_3_17.png)

*Hình 3.17 ♦ Giao thức dừng-và-chờ so với giao thức đường ống*

Nhãn trên hình: a. Giao thức dừng-và-chờ đang hoạt động — Gói tin dữ liệu; Gói tin ACK. b. Giao thức đường ống đang hoạt động.

![Hình 3.18](images/fig_3_18.png)

*Hình 3.18 ♦ Gửi dừng-và-chờ và gửi đường ống*

Nhãn trên hình: a. Hoạt động dừng-và-chờ — Bên gửi; Bên nhận; RTT; Bit đầu/cuối gói tin đầu được truyền; ACK đến, gửi gói tiếp theo, $t = \text{RTT} + L/R$. b. Hoạt động đường ống — Bit cuối gói 2/3 đến, gửi ACK.

Tức bên gửi chỉ bận 2,7 phần trăm của một phần trăm thời gian! Theo cách khác, bên gửi chỉ gửi được 1.000 byte trong 30,008 mili giây, **thông lượng (Throughput)** hiệu dụng chỉ 267 kbps — dù có liên kết 1 Gbps! Hãy tưởng tượng quản trị viên mạng vừa trả giá cao cho liên kết gigabit nhưng chỉ đạt thông lượng 267 kilobit/giây! Đây là ví dụ sống động về cách giao thức mạng có thể giới hạn khả năng phần cứng mạng bên dưới. Ta cũng đã bỏ qua thời gian xử lý giao thức tầng thấp ở bên gửi và bên nhận, cùng độ trễ xử lý và xếp hàng tại router trung gian giữa hai bên. Gồm các hiệu ứng này chỉ làm tăng độ trễ và làm nổi bật thêm hiệu năng kém. Giải pháp cho vấn đề hiệu năng cụ thể này đơn giản: thay vì hoạt động theo kiểu dừng-và-chờ, cho phép bên gửi gửi nhiều gói tin mà không chờ xác nhận, như Hình 3.17(b). Hình 3.18(b) cho thấy nếu bên gửi được phép truyền ba gói tin trước khi phải chờ xác nhận, mức sử dụng bên gửi gần như gấp ba. Vì nhiều gói tin đang trên đường từ bên gửi tới bên nhận có thể hình dung như lấp đầy một đường ống, kỹ thuật này được gọi là **đường ống (pipelining)**. Đường ống có các hệ quả sau đối với giao thức truyền dữ liệu đáng tin cậy:

- Phạm vi số thứ tự phải tăng, vì mỗi gói tin đang trên đường (không tính truyền lại) phải có số thứ tự duy nhất và có thể có nhiều gói tin chưa được xác nhận đồng thời trên đường.

- Phía gửi và phía nhận của giao thức có thể phải đệm nhiều hơn một gói tin. Tối thiểu bên gửi phải đệm gói tin đã truyền nhưng chưa được xác nhận. Đệm gói tin nhận đúng cũng có thể cần ở bên nhận, như bàn dưới đây.

- Phạm vi số thứ tự cần và nhu cầu đệm phụ thuộc cách giao thức truyền dữ liệu phản ứng với gói tin mất, hỏng và trễ quá mức. Hai hướng cơ bản phục hồi lỗi khi dùng đường ống: **Go-Back-N (GBN)** và **lặp chọn lọc (Selective Repeat, SR)**.

### 3.4.3 Go-Back-N (GBN)

Trong giao thức **Go-Back-N (GBN)**, bên gửi được phép truyền nhiều gói tin (khi có sẵn) mà không chờ xác nhận, nhưng bị giới hạn không có quá số tối đa $N$ gói tin chưa xác nhận trong đường ống. Ta mô tả GBN khá chi tiết trong mục này. Trước khi đọc tiếp, bạn được khuyến khích thử hoạt hình GBN (hoạt hình tương tác rất hay) trên trang Web đồng hành. Hình 3.19 cho góc nhìn bên gửi về phạm vi số thứ tự trong GBN. Nếu định nghĩa *base* là số thứ tự của gói tin chưa xác nhận cũ nhất và *nextseqnum* là số thứ tự nhỏ nhất chưa dùng (tức số thứ tự gói tin sẽ gửi tiếp theo), bốn khoảng trong phạm vi số thứ tự có thể xác định. Số thứ tự trong khoảng $[0,\ \text{base}-1]$ tương ứng gói tin đã truyền và đã được xác nhận. Khoảng $[\text{base},\ \text{nextseqnum}-1]$ tương ứng gói tin đã gửi nhưng chưa xác nhận. Số thứ tự trong $[\text{nextseqnum},\ \text{base}+N-1]$ có thể dùng cho gói tin có thể gửi ngay khi dữ liệu đến từ tầng trên. Cuối cùng, số thứ tự lớn hơn hoặc bằng $\text{base}+N$ không thể dùng cho đến khi một gói tin chưa xác nhận trong đường ống (cụ thể gói tin có số thứ tự *base*) được xác nhận. Như Hình 3.19 gợi ý, phạm vi số thứ tự cho phép của gói tin đã truyền nhưng chưa xác nhận có thể xem như **cửa sổ trượt (sliding window)** kích thước $N$ trên không gian số thứ tự. Khi giao thức chạy, cửa sổ này trượt về phía trước trên không gian số thứ tự. Vì lý do đó $N$ thường gọi là kích thước cửa sổ và bản thân GBN là giao thức cửa sổ trượt. Bạn có thể thắc mắc tại sao lại giới hạn số gói tin chưa xác nhận còn tồn tại bằng $N$. Sao không cho số không giới hạn? Ta sẽ thấy ở Mục 3.5 **kiểm soát luồng** là một lý do giới hạn bên gửi. Ta sẽ xem thêm lý do khác ở Mục 3.7 khi nghiên cứu **kiểm soát tắc nghẽn** của TCP. Trên thực tế, số thứ tự gói tin được mang trong trường độ dài cố định trong tiêu đề gói tin. Nếu $k$ là số bit trong trường số thứ tự, phạm vi số thứ tự là $[0,\ 2^k - 1]$. Với phạm vi hữu hạn, mọi số học liên quan số thứ tự phải dùng số học modulo $2^k$. (Tức không gian số thứ tự có thể hình dung như vòng kích thước $2^k$, số thứ tự $2^k - 1$ ngay sau đó là số thứ tự 0.) Nhớ lại rdt3.0 có số thứ tự 1 bit và phạm vi $[0,1]$. Một số bài tập cuối chương khám phá hệ quả của phạm vi số thứ tự hữu hạn. Ta sẽ thấy ở Mục 3.5 TCP có trường số thứ tự 32 bit, trong đó số thứ tự TCP đếm byte trong luồng byte chứ không phải gói tin. Hình 3.20 và 3.21 cho mô tả FSM mở rộng bên gửi và bên nhận của giao thức GBN dựa trên ACK, không dùng NAK. Ta gọi mô tả FSM này là FSM mở rộng vì đã thêm biến (tương tự biến ngôn ngữ lập trình) *base* và *nextseqnum*, và thêm phép toán trên các biến cùng hành động có điều kiện liên quan các biến này. Lưu ý đặc tả FSM mở rộng bắt đầu giống đặc tả kiểu ngôn ngữ lập trình. [Bochman 1984] là khảo sát xuất sắc về mở rộng FSM và kỹ thuật dựa trên ngôn ngữ lập trình khác để đặc tả giao thức.

![Hình 3.19](images/fig_3_19.png)

*Hình 3.19 ♦ Góc nhìn bên gửi về số thứ tự trong Go-Back-N*

Nhãn trên hình: `base`; `nextseqnum`; Kích thước cửa sổ $N$; Chú thích — Đã ACK; Đã gửi, chưa ACK; Dùng được, chưa gửi; Không dùng được.

![Hình 3.20](images/fig_3_20.png)

*Hình 3.20 ♦ Mô tả FSM mở rộng bên gửi GBN*

Nhãn trên hình: `rdt_send(data)`; `if(nextseqnum<base+N){ ... } else refuse_data(data)`; `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt)`; `base=getacknum(rcvpkt)+1`; `stop_timer` / `start_timer`; `timeout`; `udt_send(sndpkt[base])` … `udt_send(sndpkt[nextseqnum-1])`; `base=1`; `nextseqnum=1`; Chờ.

![Hình 3.21](images/fig_3_21.png)

*Hình 3.21 ♦ Mô tả FSM mở rộng bên nhận GBN*

Nhãn trên hình: `rdt_rcv(rcvpkt) && notcorrupt(rcvpkt) && hasseqnum(rcvpkt,expectedseqnum)`; `extract(rcvpkt,data)`; `deliver_data(data)`; `sndpkt=make_pkt(expectedseqnum,ACK,checksum)`; `udt_send(sndpkt)`; `expectedseqnum++`; `expectedseqnum=1`; `sndpkt=make_pkt(0,ACK,checksum)`; `default`; `udt_send(sndpkt)`; Chờ.

Bên gửi GBN phải phản ứng ba loại sự kiện:

- **Gọi từ tầng trên.** Khi `rdt_send()` được gọi từ tầng trên, bên gửi trước hết kiểm tra cửa sổ đã đầy chưa, tức có đúng $N$ gói tin chưa xác nhận hay không. Nếu cửa sổ chưa đầy, gói tin được tạo và gửi, biến được cập nhật thích hợp. Nếu cửa sổ đầy, bên gửi đơn giản trả dữ liệu lại tầng trên — chỉ báo ngầm cửa sổ đầy. Tầng trên có lẽ phải thử lại sau. Trong triển khai thực, bên gửi có khả năng đệm (nhưng không gửi ngay) dữ liệu này, hoặc có cơ chế đồng bộ (ví dụ semaphore hoặc cờ) cho phép tầng trên gọi `rdt_send()` chỉ khi cửa sổ chưa đầy.

- **Nhận ACK.** Trong GBN, xác nhận cho gói tin có số thứ tự $n$ được hiểu là **xác nhận tích lũy (cumulative acknowledgment)**, chỉ mọi gói tin có số thứ tự tới và gồm $n$ đã được bên nhận đúng. Ta sẽ quay lại vấn đề này khi xem phía nhận GBN.

- **Sự kiện hết thời gian chờ (timeout).** Tên giao thức “Go-Back-N” bắt nguồn từ hành vi bên gửi khi có gói tin mất hoặc trễ quá mức. Như giao thức dừng-và-chờ, bộ đếm thời gian lại được dùng để phục hồi mất gói tin dữ liệu hoặc ACK. Nếu **hết thời gian chờ**, bên gửi truyền lại mọi gói tin đã gửi trước đó nhưng chưa được xác nhận. Bên gửi trong Hình 3.20 chỉ dùng một bộ đếm, có thể xem như bộ đếm cho gói tin cũ nhất đã truyền nhưng chưa xác nhận. Nếu nhận ACK mà vẫn còn gói tin đã truyền chưa xác nhận, bộ đếm được khởi động lại. Nếu không còn gói tin chưa xác nhận, bộ đếm dừng.

Hành động bên nhận trong GBN cũng đơn giản. Nếu gói tin có số thứ tự $n$ được nhận đúng và đúng thứ tự (tức dữ liệu giao tầng trên gần nhất đến từ gói tin số $n-1$), bên nhận gửi ACK cho gói tin $n$ và giao phần dữ liệu của gói tin lên tầng trên. Trong mọi trường hợp khác, bên nhận loại bỏ gói tin và gửi lại ACK cho gói tin đúng thứ tự nhận gần nhất. Lưu ý vì gói tin được giao lần lượt lên tầng trên, nếu gói tin $k$ đã nhận và giao, mọi gói tin có số thứ tự nhỏ hơn $k$ cũng đã được giao. Do đó dùng xác nhận tích lũy là lựa chọn tự nhiên cho GBN. Trong GBN, bên nhận loại bỏ gói tin không đúng thứ tự. Dù có vẻ lãng phí khi bỏ gói tin nhận đúng (nhưng không đúng thứ tự), có lý do cho việc đó. Nhớ lại bên nhận phải giao dữ liệu đúng thứ tự lên tầng trên. Giả sử đang mong gói tin $n$ nhưng gói tin $n+1$ đến. Vì dữ liệu phải giao đúng thứ tự, bên nhận có thể đệm gói tin $n+1$ rồi giao sau khi nhận và giao gói tin $n$. Nhưng nếu gói tin $n$ mất, cả $n$ và $n+1$ cuối cùng sẽ được truyền lại do quy tắc truyền lại GBN ở bên gửi. Vì vậy bên nhận có thể đơn giản loại bỏ gói tin $n+1$. Ưu điểm là đệm bên nhận đơn giản — bên nhận không cần đệm gói tin không đúng thứ tự. Trong khi bên gửi phải duy trì biên trên và dưới cửa sổ cùng vị trí *nextseqnum* trong cửa sổ, bên nhận chỉ cần giữ số thứ tự của gói tin đúng thứ tự tiếp theo, giá trị trong biến *expectedseqnum* ở FSM bên nhận Hình 3.21. Tất nhiên nhược điểm của việc bỏ gói tin nhận đúng là truyền lại gói tin đó sau này có thể lại mất hoặc méo và cần thêm truyền lại. Hình 3.22 cho hoạt động GBN với cửa sổ bốn gói tin. Do giới hạn cửa sổ, bên gửi gửi gói tin 0 đến 3 nhưng sau đó phải chờ một hoặc nhiều gói trong số đó được xác nhận trước khi tiếp tục. Mỗi ACK tiếp theo (ví dụ ACK0 và ACK1) đến, cửa sổ trượt và bên gửi có thể truyền một gói tin mới (lần lượt pkt4 và pkt5). Ở bên nhận, gói tin 2 mất nên gói tin 3, 4 và 5 bị coi là không đúng thứ tự và bị loại bỏ. Trước khi kết thúc phần GBN, đáng lưu ý triển khai giao thức này trong ngăn xếp giao thức có lẽ có cấu trúc tương tự FSM mở rộng Hình 3.20. Triển khai cũng có lẽ dưới dạng các thủ tục thực hiện hành động đáp ứng các sự kiện có thể xảy ra. Trong lập trình hướng sự kiện, các thủ tục được gọi bởi thủ tục khác trong ngăn xếp giao thức hoặc do ngắt. Ở bên gửi, các sự kiện là (1) lời gọi từ thực thể tầng trên tới `rdt_send()`, (2) ngắt bộ đếm, và (3) lời gọi từ tầng dưới tới `rdt_rcv()` khi gói tin đến. Bài tập lập trình cuối chương cho bạn cơ hội triển khai các hàm này trong môi trường mạng mô phỏng nhưng thực tế. Ta lưu ý GBN gần như gồm mọi kỹ thuật sẽ gặp khi nghiên cứu thành phần truyền dữ liệu đáng tin cậy của TCP ở Mục 3.5: số thứ tự, xác nhận tích lũy, tổng kiểm, và thao tác hết thời gian chờ/truyền lại.

![Hình 3.22](images/fig_3_22.png)

*Hình 3.22 ♦ Go-Back-N đang hoạt động*

Nhãn trên hình: Bên gửi / Bên nhận; `send pkt0` … `send pkt3 (wait)`; `rcv ACK0 send pkt4`; `pkt2 timeout`; `rcv pkt0 send ACK0`; `rcv pkt3, discard send ACK1`; `X (loss)`; v.v.

### 3.4.4 Lặp chọn lọc (Selective Repeat, SR)

GBN cho phép bên gửi tiềm năng “lấp đầy đường ống” trong Hình 3.17 bằng gói tin, tránh vấn đề mức sử dụng kênh của giao thức dừng-và-chờ. Tuy nhiên có kịch bản GBN tự gặp vấn đề hiệu năng. Cụ thể, khi cửa sổ và tích sản băng thông–độ trễ đều lớn, nhiều gói tin có thể đang trên đường ống. Một lỗi gói tin duy nhất có thể khiến GBN truyền lại số lượng lớn gói tin, nhiều gói không cần thiết. Khi xác suất lỗi kênh tăng, đường ống có thể đầy các truyền lại thừa. Hãy tưởng tượng, trong kịch bản đọc–ghi tin, mỗi lần một từ bị méo, phải nhắc lại 1.000 từ xung quanh (ví dụ cửa sổ 1.000 từ). Việc đọc sẽ chậm lại vì lặp lại quá nhiều từ. Như tên gợi ý, giao thức **lặp chọn lọc (Selective Repeat, SR)** tránh truyền lại không cần thiết bằng cách cho bên gửi chỉ truyền lại gói tin mà nó nghi ngờ bên nhận nhận sai (mất hoặc hỏng). Truyền lại từng gói theo nhu cầu đòi hỏi bên nhận xác nhận riêng từng gói tin nhận đúng. Cửa sổ kích thước $N$ lại được dùng để giới hạn số gói tin chưa xác nhận trong đường ống. Khác với GBN, bên gửi đã nhận ACK cho một số gói tin trong cửa sổ. Hình 3.23 cho góc nhìn không gian số thứ tự của bên gửi SR. Hình 3.24 liệt kê các hành động của bên gửi SR. Bên nhận SR sẽ xác nhận gói tin nhận đúng dù có đúng thứ tự hay không. Gói tin không đúng thứ tự được đệm cho đến khi nhận gói tin còn thiếu (gói tin có số thứ tự nhỏ hơn), lúc đó một loạt gói tin có thể được giao đúng thứ tự lên tầng trên. Hình 3.25 liệt kê hành động bên nhận SR. Hình 3.26 cho ví dụ SR khi có mất gói. Trong Hình 3.26, bên nhận ban đầu đệm gói tin 3, 4 và 5, và giao chúng cùng gói tin 2 lên tầng trên khi cuối cùng nhận được gói tin 2.

![Hình 3.23](images/fig_3_23.png)

*Hình 3.23 ♦ Góc nhìn không gian số thứ tự bên gửi và bên nhận SR*

Nhãn trên hình: a. Góc nhìn bên gửi — `send_base`; `nextseqnum`; Kích thước cửa sổ $N$; Đã ACK; Đã gửi, chưa ACK; Dùng được, chưa gửi; Không dùng được; Không đúng thứ tự (đã đệm) nhưng đã ACK. b. Góc nhìn bên nhận — `rcv_base`; Kích thước cửa sổ $N$; Mong đợi, chưa nhận; Chấp nhận được (trong cửa sổ); Không dùng được.

<!-- text-figure: 3_24 -->
> **Hình 3.24 ♦ Sự kiện và hành động bên gửi SR**
>
> 1. **Dữ liệu nhận từ tầng trên.** Khi dữ liệu đến từ tầng trên, bên gửi SR kiểm tra số thứ tự khả dụng tiếp theo cho gói tin. Nếu số thứ tự nằm trong cửa sổ bên gửi, dữ liệu được đóng gói và gửi; nếu không thì hoặc đệm hoặc trả lại tầng trên để truyền sau, như trong GBN.
> 2. **Hết thời gian chờ.** Bộ đếm thời gian lại được dùng bảo vệ chống mất gói tin. Tuy nhiên mỗi gói tin giờ phải có bộ đếm logic riêng, vì chỉ một gói tin được truyền khi hết thời gian chờ. Một bộ đếm phần cứng đơn có thể mô phỏng nhiều bộ đếm logic [Varghese 1997].
> 3. **Nhận ACK.** Nếu nhận ACK, bên gửi SR đánh dấu gói tin đó đã được xác nhận, miễn là nó nằm trong cửa sổ. Nếu số thứ tự gói tin bằng *send_base*, cơ sở cửa sổ được đẩy tới gói tin chưa xác nhận có số thứ tự nhỏ nhất. Nếu cửa sổ dịch chuyển và còn gói tin chưa truyền có số thứ tự giờ nằm trong cửa sổ, các gói tin đó được truyền.

<!-- text-figure: 3_25 -->
> **Hình 3.25 ♦ Sự kiện và hành động bên nhận SR**
>
> 1. Gói tin có số thứ tự trong $[\text{rcv\_base},\ \text{rcv\_base}+N-1]$ được nhận đúng. Trong trường hợp này gói tin nằm trong cửa sổ bên nhận và gói tin ACK chọn lọc được trả về bên gửi. Nếu gói tin chưa từng nhận trước đó, nó được đệm. Nếu gói tin có số thứ tự bằng cơ sở cửa sổ nhận (*rcv_base* trong Hình 3.23), gói tin này và mọi gói tin đã đệm có số thứ tự liên tiếp (bắt đầu từ *rcv_base*) được giao lên tầng trên. Cửa sổ nhận được đẩy về phía trước bằng số gói tin đã giao lên tầng trên. Ví dụ, xét Hình 3.26. Khi nhận gói tin có số thứ tự *rcv_base*=2, gói tin 2 và 3, 4, 5 có thể được giao lên tầng trên.
> 2. Gói tin có số thứ tự trong $[\text{rcv\_base}-N,\ \text{rcv\_base}-1]$ được nhận đúng. Trong trường hợp này phải sinh ACK, dù đây là gói tin bên nhận đã từng xác nhận.
> 3. **Các trường hợp khác.** Bỏ qua gói tin.

Quan trọng là ở Bước 2 trong Hình 3.25, bên nhận **xác nhận lại (reacknowledge)** — thay vì bỏ qua — gói tin đã nhận có số thứ tự nhất định dưới cơ sở cửa sổ hiện tại. Bạn nên tự thuyết phục rằng việc xác nhận lại này thật sự cần. Với không gian số thứ tự bên gửi và bên nhận trong Hình 3.23, ví dụ nếu không có ACK cho gói tin *send_base* lan truyền từ bên nhận tới bên gửi, bên gửi cuối cùng sẽ truyền lại gói tin *send_base*, dù (với ta, không phải với bên gửi!) rõ ràng bên nhận đã nhận gói tin đó. Nếu bên nhận không xác nhận gói tin này, cửa sổ bên gửi sẽ không bao giờ tiến! Ví dụ minh họa khía cạnh quan trọng của giao thức SR (và nhiều giao thức khác): bên gửi và bên nhận không luôn có cùng quan điểm về phần nào đã nhận đúng và phần nào chưa. Với SR, điều này nghĩa là cửa sổ bên gửi và bên nhận không luôn trùng khớp.

![Hình 3.26](images/fig_3_26.png)

*Hình 3.26 ♦ Hoạt động SR*

Nhãn trên hình: Dòng thời gian Bên gửi / Bên nhận; `pkt0` … `pkt5 sent`; `ACK0` …; `pkt3 rcvd, buffered, ACK3 sent`; `pkt2 TIMEOUT, pkt2 resent`; `pkt2 rcvd, pkt2,pkt3,pkt4,pkt5 delivered, ACK2 sent`; `X (loss)`; thanh trạng thái số thứ tự 0–9.

Sự không đồng bộ giữa cửa sổ bên gửi và bên nhận có hệ quả quan trọng khi đối mặt thực tế phạm vi số thứ tự hữu hạn. Xét ví dụ phạm vi hữu hạn bốn số thứ tự gói tin 0, 1, 2, 3 và cửa sổ kích thước ba. Giả sử gói tin 0 đến 2 được truyền và nhận đúng cùng được xác nhận ở bên nhận. Lúc này cửa sổ bên nhận phủ gói tin thứ tư, năm và sáu, có số thứ tự 3, 0 và 1. Xét hai kịch bản. Kịch bản thứ nhất, Hình 3.27(a), ACK cho ba gói tin đầu bị mất và bên gửi truyền lại các gói tin đó. Bên nhận vì vậy tiếp theo nhận gói tin số thứ tự 0 — bản sao gói tin đầu đã gửi. Kịch bản thứ hai, Hình 3.27(b), ACK cho ba gói tin đầu đều đến đúng. Bên gửi đẩy cửa sổ và gửi gói tin thứ tư, năm và sáu, số thứ tự 3, 0 và 1. Gói tin số 3 mất nhưng gói tin số 0 đến — gói tin chứa dữ liệu mới. Giờ xét góc nhìn bên nhận trong Hình 3.27, có “màn che” hình tượng giữa bên gửi và bên nhận vì bên nhận không “nhìn thấy” hành động bên gửi. Bên nhận chỉ quan sát chuỗi thông điệp nhận từ kênh và gửi vào kênh. Theo nó, hai kịch bản trong Hình 3.27 là giống hệt. Không có cách phân biệt truyền lại gói tin đầu với truyền lần đầu gói tin thứ năm. Rõ ràng cửa sổ nhỏ hơn không gian số thứ tự đúng một đơn vị sẽ không hoạt động. Nhưng cửa sổ phải nhỏ đến mức nào? Một bài tập cuối chương yêu cầu bạn chứng minh kích thước cửa sổ phải nhỏ hơn hoặc bằng một nửa kích thước không gian số thứ tự đối với giao thức SR. Trên trang Web đồng hành có hoạt hình minh họa hoạt động SR. Hãy thử các thí nghiệm giống khi dùng hoạt hình GBN. Kết quả có khớp kỳ vọng không?

![Hình 3.27](images/fig_3_27.png)

*Hình 3.27 ♦ Bế tắc bên nhận SR khi cửa sổ quá lớn: Gói tin mới hay truyền lại?*

Nhãn trên hình: a. Cửa sổ bên gửi (sau khi nhận); b. Cửa sổ bên nhận (sau khi nhận); `pkt0 timeout retransmit pkt0`; nhận gói tin số thứ tự 0; các thanh cửa sổ 0 1 2 3; ACK0/ACK1/ACK2 bị mất (x) hoặc đến đúng.

Điều này kết thúc phần bàn về giao thức truyền dữ liệu đáng tin cậy. Ta đã đi một quãng dài và giới thiệu nhiều cơ chế cùng cung cấp truyền dữ liệu đáng tin cậy. Bảng 3.1 tóm tắt các cơ chế này. Giờ đã thấy mọi cơ chế hoạt động và nhìn được “bức tranh lớn”, chúng tôi khuyến khích bạn đọc lại mục này để thấy các cơ chế được bổ sung dần như thế nào để đối phó mô hình kênh ngày càng phức tạp (và thực tế hơn) nối bên gửi và bên nhận, hoặc để cải thiện hiệu năng giao thức. Hãy kết thúc phần truyền dữ liệu đáng tin cậy bằng cách xét một giả định còn lại trong mô hình kênh nền. Nhớ lại ta đã giả định gói tin không thể bị sắp xếp lại trong kênh giữa bên gửi và bên nhận. Điều này thường hợp lý khi hai bên được nối bởi một dây vật lý đơn. Tuy nhiên khi “kênh” nối hai bên là mạng, sắp xếp lại gói tin có thể xảy ra. Một biểu hiện của sắp xếp lại là bản sao cũ của gói tin có số thứ tự hoặc xác nhận $x$ có thể xuất hiện, dù cửa sổ bên gửi hay bên nhận không chứa $x$. Với sắp xếp lại, kênh có thể xem như về cơ bản đệm gói tin và tự phát các gói tin đó bất cứ lúc nào trong tương lai. Vì số thứ tự có thể tái sử dụng, cần cẩn trọng chống gói tin trùng như vậy. Cách thực tế là đảm bảo số thứ tự không được tái sử dụng cho đến khi bên gửi “chắc chắn” mọi gói tin đã gửi trước đó có số thứ tự $x$ không còn trong mạng. Làm vậy bằng cách giả định gói tin không thể “sống” trong mạng lâu hơn một thời gian sống tối đa cố định. Thời gian sống tối đa gói tin khoảng ba phút được giả định trong phần mở rộng TCP cho mạng tốc độ cao [RFC 7323]. [Sunshine 1978] mô tả phương pháp dùng số thứ tự sao cho hoàn toàn tránh vấn đề sắp xếp lại.

**Bảng 3.1 ♦ Tóm tắt cơ chế truyền dữ liệu đáng tin cậy và cách dùng**

| Cơ chế | Cách dùng, ghi chú |
| :--- | :--- |
| Tổng kiểm (Checksum) | Dùng phát hiện lỗi bit trong gói tin truyền đi. |
| Bộ đếm thời gian (Timer) | Dùng để hết thời gian chờ/truyền lại gói tin, có thể vì gói tin (hoặc ACK của nó) mất trong kênh. Vì hết thời gian chờ có thể xảy ra khi gói tin chỉ bị trễ chứ không mất (hết thời gian chờ sớm), hoặc khi bên nhận đã nhận gói tin nhưng ACK về bên gửi bị mất, bên nhận có thể nhận bản sao trùng gói tin. |
| Số thứ tự (Sequence number) | Đánh số tuần tự gói tin dữ liệu từ bên gửi tới bên nhận. Khoảng trống trong số thứ tự gói tin nhận cho phép bên nhận phát hiện mất gói. Gói tin có số thứ tự trùng cho phép bên nhận phát hiện bản sao trùng. |
| Xác nhận (Acknowledgment) | Bên nhận dùng báo bên gửi một hoặc một tập gói tin đã nhận đúng. Xác nhận thường mang số thứ tự gói tin hoặc tập gói tin được xác nhận. Xác nhận có thể riêng lẻ hoặc tích lũy, tùy giao thức. |
| Xác nhận âm (Negative acknowledgment) | Bên nhận dùng báo bên gửi một gói tin chưa nhận đúng. Xác nhận âm thường mang số thứ tự gói tin nhận sai. |
| Cửa sổ, đường ống (Window, pipelining) | Bên gửi có thể bị giới hạn chỉ gửi gói tin có số thứ tự nằm trong một khoảng cho trước. Cho phép truyền nhiều gói tin chưa được xác nhận có thể tăng mức sử dụng bên gửi so với chế độ dừng-và-chờ. Ta sớm thấy kích thước cửa sổ có thể đặt theo khả năng nhận và đệm của bên nhận, mức tắc nghẽn mạng, hoặc cả hai. |