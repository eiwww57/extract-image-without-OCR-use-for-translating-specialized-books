## 3.7 Kiểm soát tắc nghẽn TCP

Trong mục này, chúng tôi quay lại nghiên cứu TCP. Như đã học ở Mục 3.5, TCP cung cấp dịch vụ vận chuyển đáng tin cậy giữa hai tiến trình chạy trên các host khác nhau. Thành phần then chốt khác của TCP là cơ chế kiểm soát tắc nghẽn. Như đã nêu ở mục trước, phiên bản TCP mà ta có thể gọi là TCP cổ điển (“Classic” TCP)—phiên bản TCP được chuẩn hóa trong [RFC 2581] và gần đây nhất [RFC 5681]—dùng kiểm soát tắc nghẽn đầu cuối–đầu cuối thay vì kiểm soát tắc nghẽn có hỗ trợ mạng, vì tầng IP không cung cấp phản hồi tường minh cho các hệ thống đầu cuối về tắc nghẽn mạng. Trước hết chúng tôi trình bày kỹ phiên bản TCP “cổ điển” này trong Mục 3.7.1. Trong Mục 3.7.2, ta xem các biến thể TCP mới hơn dùng chỉ báo tắc nghẽn tường minh do tầng mạng cung cấp, hoặc khác TCP “cổ điển” ở một số điểm. Sau đó ta bàn thách thức đảm bảo công bằng giữa các luồng tầng vận chuyển phải chia sẻ một liên kết tắc nghẽn.

### 3.7.1 Kiểm soát tắc nghẽn TCP cổ điển

Cách tiếp cận của TCP là mỗi bên gửi giới hạn tốc độ đưa lưu lượng vào kết nối của mình theo mức tắc nghẽn mạng mà nó cảm nhận. Nếu bên gửi TCP cảm nhận ít tắc nghẽn trên đường đi tới đích, bên gửi TCP tăng tốc độ gửi; nếu bên gửi cảm nhận có tắc nghẽn dọc đường, bên gửi giảm tốc độ gửi. Cách tiếp cận này đặt ra ba câu hỏi. Thứ nhất, bên gửi TCP giới hạn tốc độ đưa lưu lượng vào kết nối như thế nào? Thứ hai, bên gửi TCP nhận biết tắc nghẽn trên đường đi tới đích ra sao? Và thứ ba, bên gửi nên dùng thuật toán gì để thay đổi tốc độ gửi theo tắc nghẽn đầu cuối–đầu cuối mà nó cảm nhận?

Host A

Phản hồi mạng qua bên nhận

Phản hồi mạng trực tiếp Host B

![Hình 3.49](images/fig_3_49.png)

*Hình 3.49 ♦ Hai đường phản hồi cho thông tin tắc nghẽn do mạng chỉ báo*

Nhãn trên hình: Host A; Host B; Phản hồi mạng qua bên nhận; Phản hồi mạng trực tiếp.

Trước hết hãy xem bên gửi TCP giới hạn tốc độ đưa lưu lượng vào kết nối như thế nào. Ở Mục 3.5, ta thấy mỗi phía kết nối TCP gồm bộ đệm nhận, bộ đệm gửi và một số biến (LastByteRead, rwnd, v.v.). Cơ chế kiểm soát tắc nghẽn TCP chạy ở bên gửi theo dõi thêm một biến, cửa sổ tắc nghẽn (congestion window). Cửa sổ tắc nghẽn, ký hiệu cwnd, đặt ràng buộc lên tốc độ bên gửi TCP có thể đưa lưu lượng vào mạng. Cụ thể, lượng dữ liệu chưa được xác nhận ở bên gửi không được vượt minimum của cwnd và rwnd, tức:

\[
\text{LastByteSent} - \text{LastByteAcked} \leq \min\{\text{cwnd},\ \text{rwnd}\}
\]

Để tập trung vào kiểm soát tắc nghẽn (thay vì kiểm soát luồng), từ nay ta giả sử bộ đệm nhận TCP đủ lớn để có thể bỏ qua ràng buộc cửa sổ nhận; vì vậy lượng dữ liệu chưa xác nhận ở bên gửi chỉ bị giới hạn bởi cwnd. Ta cũng giả sử bên gửi luôn có dữ liệu để gửi, tức mọi phân đoạn trong cửa sổ tắc nghẽn đều được gửi. Ràng buộc trên giới hạn lượng dữ liệu chưa xác nhận ở bên gửi và do đó gián tiếp giới hạn tốc độ gửi của bên gửi. Để thấy điều này, xét một kết nối mà mất gói và độ trễ truyền phân đoạn có thể bỏ qua. Khi đó, xấp xỉ, đầu mỗi RTT, ràng buộc cho phép bên gửi đưa cwnd byte dữ liệu vào kết nối; cuối RTT bên gửi nhận xác nhận cho dữ liệu. Vậy tốc độ gửi của bên gửi xấp xỉ cwnd/RTT byte/giây. Bằng cách điều chỉnh giá trị cwnd, bên gửi có thể điều chỉnh tốc độ đưa dữ liệu vào kết nối.

Tiếp theo, xét bên gửi TCP nhận biết tắc nghẽn trên đường đi tới đích như thế nào. Ta định nghĩa *sự kiện mất gói* (loss event) ở bên gửi TCP là khi xảy ra timeout hoặc nhận ba xác nhận trùng (duplicate ACK) từ bên nhận. (Nhắc lại thảo luận ở Mục 3.5.4 về sự kiện timeout trong Hình 3.33 và chỉnh sửa sau đó để gồm truyền lại nhanh (fast retransmit) khi nhận ba xác nhận trùng.) Khi tắc nghẽn quá mức, một (hoặc nhiều) bộ đệm router dọc đường tràn, khiến một datagram (chứa phân đoạn TCP) bị loại. Datagram bị loại dẫn tới sự kiện mất gói ở bên gửi—timeout hoặc ba xác nhận trùng—mà bên gửi hiểu là dấu hiệu tắc nghẽn trên đường từ bên gửi tới bên nhận.

Sau khi đã xem cách phát hiện tắc nghẽn, hãy xét trường hợp lạc quan hơn khi mạng không tắc nghẽn, tức khi không xảy ra sự kiện mất gói. Trong trường hợp này, xác nhận cho các phân đoạn trước đó chưa được xác nhận sẽ tới bên gửi TCP. Như ta sẽ thấy, TCP coi việc các xác nhận này tới là dấu hiệu mọi thứ ổn—các phân đoạn đang truyền vào mạng được giao thành công tới đích—và dùng xác nhận để tăng kích thước cửa sổ tắc nghẽn (và do đó tăng tốc độ truyền). Lưu ý nếu xác nhận tới tương đối chậm (ví dụ đường đi đầu cuối–đầu cuối có độ trễ cao hoặc có liên kết băng thông thấp), cửa sổ tắc nghẽn sẽ tăng tương đối chậm. Ngược lại, nếu xác nhận tới nhanh, cửa sổ tắc nghẽn sẽ tăng nhanh hơn. Vì TCP dùng xác nhận để kích hoạt (hoặc nhịp) việc tăng kích thước cửa sổ tắc nghẽn, người ta nói TCP là *tự nhịp* (self-clocking).

Với cơ chế điều chỉnh giá trị cwnd để điều khiển tốc độ gửi, câu hỏi then chốt vẫn là: Bên gửi TCP nên xác định tốc độ gửi ra sao? Nếu các bên gửi TCP cùng gửi quá nhanh, chúng có thể làm tắc nghẽn mạng, dẫn tới kiểu sụp đổ tắc nghẽn như Hình 3.48. Đúng vậy, phiên bản TCP ta sắp học được phát triển để đáp ứng sụp đổ tắc nghẽn Internet quan sát được [Jacobson 1988] dưới các phiên bản TCP trước. Tuy nhiên, nếu các bên gửi TCP quá thận trọng và gửi quá chậm, chúng có thể không tận dụng băng thông mạng; tức các bên gửi TCP có thể gửi nhanh hơn mà không làm tắc nghẽn mạng. Vậy các bên gửi TCP xác định tốc độ gửi thế nào để không làm tắc nghẽn mạng đồng thời dùng hết băng thông sẵn có? Các bên gửi TCP có được điều phối tường minh, hay có cách phân tán để các bên gửi TCP đặt tốc độ gửi chỉ dựa trên thông tin cục bộ? TCP trả lời các câu hỏi này bằng các nguyên tắc dẫn dắt sau:

- Một phân đoạn bị mất ngụ ý tắc nghẽn, và do đó tốc độ bên gửi TCP nên giảm khi một phân đoạn bị mất. Nhắc lại thảo luận ở Mục 3.5.4, sự kiện timeout hoặc nhận bốn xác nhận cho một phân đoạn cho trước (một ACK gốc rồi ba duplicate ACK) được hiểu là chỉ báo ngầm *sự kiện mất gói* cho phân đoạn sau phân đoạn được xác nhận bốn lần, kích hoạt truyền lại phân đoạn mất. Từ góc nhìn kiểm soát tắc nghẽn, câu hỏi là bên gửi TCP nên giảm kích thước cửa sổ tắc nghẽn và do đó tốc độ gửi ra sao để đáp ứng sự kiện mất gói suy ra này.

- Một phân đoạn được xác nhận cho thấy mạng đang giao phân đoạn của bên gửi tới bên nhận, và do đó tốc độ bên gửi có thể tăng khi ACK tới cho phân đoạn trước đó chưa được xác nhận. Việc xác nhận tới được coi là dấu hiệu ngầm mọi thứ ổn—phân đoạn được giao thành công từ bên gửi tới bên nhận, và mạng chưa tắc nghẽn. Kích thước cửa sổ tắc nghẽn vì vậy có thể tăng.

- Dò băng thông (bandwidth probing). Với ACK báo đường nguồn–đích không tắc nghẽn và sự kiện mất gói báo đường tắc nghẽn, chiến lược của TCP để điều chỉnh tốc độ truyền là tăng tốc độ khi ACK tới cho đến khi xảy ra sự kiện mất gói, lúc đó tốc độ truyền giảm. Bên gửi TCP vì vậy tăng tốc độ truyền để dò tốc độ bắt đầu tắc nghẽn, lùi khỏi mức đó, rồi lại dò xem ngưỡng tắc nghẽn đã đổi chưa. Hành vi bên gửi TCP có lẽ tương tự đứa trẻ xin (và được) ngày càng nhiều quà cho đến khi bị bảo “Không!”, lùi một chút, rồi không lâu sau lại bắt đầu xin tiếp. Lưu ý không có báo hiệu tường minh trạng thái tắc nghẽn từ mạng—ACK và sự kiện mất gói là tín hiệu ngầm—và mỗi bên gửi TCP hành động trên thông tin cục bộ, không đồng bộ với các bên gửi TCP khác.

Với tổng quan kiểm soát tắc nghẽn TCP này, ta đã sẵn sàng xem chi tiết thuật toán kiểm soát tắc nghẽn TCP nổi tiếng, lần đầu mô tả trong [Jacobson 1988] và được chuẩn hóa trong [RFC 5681]. Thuật toán có ba thành phần chính: (1) khởi động chậm (slow start), (2) tránh tắc nghẽn (congestion avoidance), và (3) phục hồi nhanh (fast recovery). Khởi động chậm và tránh tắc nghẽn là thành phần bắt buộc của TCP, khác nhau ở cách tăng kích thước cwnd khi nhận ACK. Ta sẽ thấy ngay khởi động chậm tăng cwnd nhanh hơn (dù tên gọi vậy!) so với tránh tắc nghẽn. Phục hồi nhanh được khuyến nghị nhưng không bắt buộc cho bên gửi TCP.

#### Khởi động chậm

Khi kết nối TCP bắt đầu, giá trị cwnd thường khởi tạo bằng một giá trị nhỏ 1 MSS [RFC 3390], cho tốc độ gửi ban đầu xấp xỉ MSS/RTT. Ví dụ nếu MSS = 500 byte và RTT = 200 ms, tốc độ gửi ban đầu chỉ khoảng 20 kbps. Vì băng thông sẵn có cho bên gửi TCP có thể lớn hơn nhiều so với MSS/RTT, bên gửi TCP muốn tìm lượng băng thông sẵn có nhanh. Vì vậy, ở trạng thái khởi động chậm, giá trị cwnd bắt đầu ở 1 MSS và tăng thêm 1 MSS mỗi khi một phân đoạn đã truyền được xác nhận lần đầu. Trong ví dụ Hình 3.50, TCP gửi phân đoạn đầu vào mạng

Host A Host B

một phân đoạn

hai phân đoạn

bốn phân đoạn RTT

Thời gian Thời gian

![Hình 3.50](images/fig_3_50.png)

*Hình 3.50 ♦ Khởi động chậm TCP*

Nhãn trên hình: Host A; Host B; một phân đoạn; hai phân đoạn; bốn phân đoạn; RTT; Thời gian.

và chờ xác nhận. Khi xác nhận này tới, bên gửi TCP tăng cửa sổ tắc nghẽn thêm một MSS và gửi ra hai phân đoạn cỡ tối đa. Các phân đoạn này được xác nhận, bên gửi tăng cửa sổ tắc nghẽn thêm 1 MSS cho mỗi phân đoạn được xác nhận, đưa cửa sổ tắc nghẽn lên 4 MSS, v.v. Quá trình này khiến tốc độ gửi nhân đôi mỗi RTT. Vậy tốc độ gửi TCP bắt đầu chậm nhưng tăng theo cấp số nhân trong pha khởi động chậm.

Nhưng tăng trưởng theo cấp số nhân này kết thúc khi nào? Khởi động chậm đưa ra vài câu trả lời. Thứ nhất, nếu có sự kiện mất gói (tức tắc nghẽn) được báo bằng timeout, bên gửi TCP đặt cwnd bằng 1 và bắt đầu lại quá trình khởi động chậm. Nó cũng đặt giá trị biến trạng thái thứ hai, ssthresh (viết tắt của “slow start threshold” — ngưỡng khởi động chậm), bằng cwnd/2—một nửa giá trị cửa sổ tắc nghẽn khi phát hiện tắc nghẽn. Cách thứ hai khởi động chậm có thể kết thúc gắn trực tiếp với giá trị ssthresh. Vì ssthresh bằng một nửa cwnd khi lần trước phát hiện tắc nghẽn, việc tiếp tục nhân đôi cwnd khi nó đạt hoặc vượt ssthresh có thể hơi liều. Vì vậy, khi cwnd bằng ssthresh, khởi động chậm kết thúc và TCP chuyển sang chế độ tránh tắc nghẽn. Như ta sẽ thấy, TCP tăng cwnd thận trọng hơn khi ở chế độ tránh tắc nghẽn. Cách cuối khởi động chậm có thể kết thúc là khi phát hiện ba xác nhận trùng; lúc đó TCP thực hiện truyền lại nhanh (xem Mục 3.5.4) và vào trạng thái phục hồi nhanh, như bàn dưới đây. Hành vi TCP trong khởi động chậm được tóm tắt trong mô tả máy trạng thái hữu hạn (FSM) kiểm soát tắc nghẽn TCP ở Hình 3.51. Thuật toán khởi động chậm bắt nguồn từ [Jacobson 1988]; cách tiếp cận tương tự khởi động chậm cũng được đề xuất độc lập trong [Jain 1986].

#### Tránh tắc nghẽn

Khi vào trạng thái tránh tắc nghẽn, giá trị cwnd xấp xỉ một nửa giá trị khi lần trước gặp tắc nghẽn—tắc nghẽn có thể sắp xảy ra! Vì vậy, thay vì nhân đôi cwnd mỗi RTT, TCP dùng cách thận trọng hơn và chỉ tăng cwnd thêm một MSS mỗi RTT [RFC 5681]. Có thể làm bằng vài cách. Cách phổ biến là bên gửi TCP tăng cwnd thêm MSS·(MSS/cwnd) mỗi khi có xác nhận mới. Ví dụ nếu MSS là 1.460 byte và cwnd là 14.600 byte, thì 10 phân đoạn được gửi trong một RTT. Mỗi ACK tới (giả sử một ACK mỗi phân đoạn) tăng kích thước cửa sổ tắc nghẽn thêm 1/10 MSS, và sau khi nhận ACK cho cả 10 phân đoạn, cửa sổ tắc nghẽn đã tăng thêm một MSS.

Nhưng tăng tuyến tính của tránh tắc nghẽn (1 MSS mỗi RTT) kết thúc khi nào? Thuật toán tránh tắc nghẽn của TCP xử lý timeout giống trường hợp khởi động chậm: cwnd đặt về 1 MSS, ssthresh cập nhật bằng một nửa cwnd khi sự kiện mất gói xảy ra. Tuy nhiên, nhắc lại sự kiện mất gói cũng có thể do ba xác nhận trùng.

Trong trường hợp này, mạng vẫn tiếp tục giao một số phân đoạn từ bên gửi tới bên nhận (như cho thấy việc nhận duplicate ACK). Vì vậy hành vi TCP với loại sự kiện mất gói này nên ít mạnh hơn so với mất gói do timeout: TCP giảm cwnd còn một nửa (cộng thêm 3 MSS để tính ba duplicate ACK đã nhận) và ghi ssthresh bằng một nửa cwnd khi nhận ba duplicate ACK. Sau đó vào trạng thái phục hồi nhanh.

#### Phục hồi nhanh

Trong phục hồi nhanh, giá trị cwnd tăng thêm 1 MSS cho mỗi duplicate ACK nhận được cho phân đoạn thiếu đã khiến TCP vào trạng thái phục hồi nhanh. Cuối cùng, khi ACK tới cho phân đoạn thiếu, TCP vào trạng thái tránh tắc nghẽn sau khi “xì” (deflate) cwnd. Nếu xảy ra timeout, phục hồi nhanh chuyển sang trạng thái khởi động chậm sau các hành động giống khởi động chậm và tránh tắc nghẽn: cwnd đặt về 1 MSS, ssthresh bằng một nửa cwnd khi sự kiện mất gói xảy ra.

![Hình 3.51](images/fig_3_51.png)

*Hình 3.51 ♦ Mô tả FSM kiểm soát tắc nghẽn TCP*

Nhãn trên hình (tóm tắt): Khởi động chậm; Tránh tắc nghẽn; Phục hồi nhanh; timeout → ssthresh = cwnd/2, cwnd = 1 MSS; duplicate ACK → dupACKcount++; dupACKcount == 3 → ssthresh = cwnd/2, cwnd = ssthresh + 3·MSS, truyền lại phân đoạn thiếu; ACK mới → cwnd = cwnd + MSS·(MSS/cwnd) (tránh tắc nghẽn) hoặc cwnd = cwnd + MSS (phục hồi nhanh); ACK mới sau phục hồi nhanh → cwnd = ssthresh; cwnd > ssthresh → chuyển tránh tắc nghẽn.

> **VideoNote:** Khám phá hành vi TCP (Examining the behavior of TCP)

> **TCP SPLITTING: TỐI ƯU HIỆU NĂNG DỊCH VỤ ĐÁM MÂY**
>
> Với dịch vụ đám mây như tìm kiếm, thư điện tử và mạng xã hội, người ta muốn độ phản hồi cao, lý tưởng là tạo cho người dùng cảm giác dịch vụ chạy ngay trên hệ thống đầu cuối của họ (kể cả smartphone). Đây có thể là thách thức lớn vì người dùng thường ở xa trung tâm dữ liệu phục vụ nội dung động của dịch vụ đám mây. Đúng vậy, nếu hệ thống đầu cuối xa trung tâm dữ liệu, RTT sẽ lớn, có thể dẫn tới hiệu năng thời gian phản hồi kém do khởi động chậm TCP. Lấy độ trễ nhận phản hồi truy vấn tìm kiếm làm nghiên cứu tình huống. Thường máy chủ cần ba cửa sổ TCP trong khởi động chậm để giao phản hồi [Pathak 2010]. Vậy thời gian từ khi hệ thống đầu cuối khởi tạo kết nối TCP đến khi nhận gói cuối của phản hồi xấp xỉ 4·RTT (một RTT thiết lập TCP cộng ba RTT cho ba cửa sổ dữ liệu) cộng thời gian xử lý tại trung tâm dữ liệu. Các độ trễ RTT này có thể gây trễ đáng kể khi trả kết quả tìm kiếm cho một phần đáng kể truy vấn. Hơn nữa, có thể mất gói đáng kể trên mạng truy cập, dẫn tới truyền lại TCP và độ trễ còn lớn hơn.
>
> Một cách giảm bớt và cải thiện hiệu năng cảm nhận của người dùng là (1) triển khai máy chủ front-end gần người dùng hơn, và (2) dùng *TCP splitting* (tách TCP) bằng cách ngắt kết nối TCP tại máy chủ front-end. Với TCP splitting, máy khách thiết lập TCP tới front-end gần, và front-end duy trì kết nối TCP bền vững tới trung tâm dữ liệu với cửa sổ tắc nghẽn TCP rất lớn [Tariq 2008, Pathak 2010, Chen 2011]. Cách này, thời gian phản hồi xấp xỉ 4·RTT<sub>FE</sub> + RTT<sub>BE</sub> + thời gian xử lý, trong đó RTT<sub>FE</sub> là RTT giữa máy khách và front-end, RTT<sub>BE</sub> là RTT giữa front-end và trung tâm dữ liệu (máy chủ back-end). Nếu front-end gần máy khách, thời gian phản hồi xấp xỉ RTT cộng thời gian xử lý, vì RTT<sub>FE</sub> có thể bỏ qua và RTT<sub>BE</sub> xấp xỉ RTT. Tóm lại, TCP splitting có thể giảm độ trễ mạng xấp xỉ từ 4·RTT xuống RTT, cải thiện đáng kể hiệu năng cảm nhận, đặc biệt với người dùng xa trung tâm dữ liệu gần nhất. TCP splitting cũng giúp giảm độ trễ truyền lại TCP do mất gói trên mạng truy cập. Google và Akamai đã dùng rộng rãi máy chủ CDN trên mạng truy cập (nhắc lại Mục 2.6) để thực hiện TCP splitting cho dịch vụ đám mây họ hỗ trợ [Chen 2011].

Phục hồi nhanh là thành phần được khuyến nghị nhưng không bắt buộc của TCP [RFC 5681]. Thú vị là phiên bản TCP sớm, TCP Tahoe, vô điều kiện cắt cửa sổ tắc nghẽn xuống 1 MSS và vào pha khởi động chậm sau sự kiện mất gói do timeout hoặc ba duplicate ACK. Phiên bản TCP mới hơn, TCP Reno, tích hợp phục hồi nhanh. Hình 3.52 minh họa tiến hóa cửa sổ tắc nghẽn TCP cho cả Reno và Tahoe. Trong hình, ngưỡng ban đầu bằng 8 MSS. Tám vòng truyền đầu, Tahoe và Reno hành động giống nhau. Cửa sổ tắc nghẽn tăng rất nhanh theo cấp số nhân trong khởi động chậm và chạm ngưỡng ở vòng truyền thứ tư. Cửa sổ tắc nghẽn sau đó tăng tuyến tính cho đến khi xảy ra sự kiện ba duplicate ACK, ngay sau vòng truyền 8. Lưu ý cửa sổ tắc nghẽn là 12·MSS khi sự kiện mất gói này xảy ra. ssthresh đặt bằng 0,5·cwnd = 6·MSS. Với TCP Reno, cửa sổ tắc nghẽn đặt cwnd = 9·MSS rồi tăng tuyến tính. Với TCP Tahoe, cửa sổ tắc nghẽn đặt 1 MSS và tăng theo cấp số nhân cho đến khi đạt ssthresh, lúc đó tăng tuyến tính. Hình 3.51 trình bày mô tả FSM đầy đủ các thuật toán kiểm soát tắc nghẽn TCP—khởi động chậm, tránh tắc nghẽn và phục hồi nhanh. Hình cũng chỉ nơi có thể truyền phân đoạn mới hoặc truyền lại. Dù quan trọng phân biệt kiểm soát lỗi/truyền lại TCP và kiểm soát tắc nghẽn TCP, cũng quan trọng thấy hai khía cạnh này của TCP gắn chặt không tách rời.

0 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 Vòng truyền TCP Tahoe ssthresh

ssthresh Cửa sổ tắc nghẽn (theo phân đoạn)

9 10 11 12 13 14 15 2 4 6 8 10 12 14 16

TCP Reno

![Hình 3.52](images/fig_3_52.png)

*Hình 3.52 ♦ Tiến hóa cửa sổ tắc nghẽn TCP (Tahoe và Reno)*

Nhãn trên hình: Vòng truyền; Cửa sổ tắc nghẽn (theo phân đoạn); TCP Tahoe; TCP Reno; ssthresh.

#### Kiểm soát tắc nghẽn TCP: Nhìn lại

Sau khi đi sâu chi tiết khởi động chậm, tránh tắc nghẽn và phục hồi nhanh, đáng để lùi lại nhìn tổng thể. Bỏ qua pha khởi động chậm ban đầu khi kết nối bắt đầu và giả sử mất gói được báo bằng ba duplicate ACK thay vì timeout, kiểm soát tắc nghẽn TCP gồm tăng tuyến tính (cộng) cwnd 1 MSS mỗi RTT rồi giảm một nửa (nhân) cwnd khi có ba duplicate ACK. Vì lý do đó, kiểm soát tắc nghẽn TCP thường được gọi là dạng tăng cộng giảm nhân (additive-increase, multiplicative-decrease — AIMD). Kiểm soát tắc nghẽn AIMD tạo hành vi “răng cưa” như Hình 3.53, cũng minh họa trực quan trực giác trước đó về TCP “dò” băng thông—TCP tăng tuyến tính kích thước cửa sổ tắc nghẽn (và do đó tốc độ truyền) cho đến khi có ba duplicate ACK. Sau đó giảm cửa sổ tắc nghẽn còn một nửa rồi lại tăng tuyến tính, dò xem còn băng thông sẵn có không. Thuật toán AIMD của TCP phát triển dựa trên rất nhiều kinh nghiệm kỹ thuật và thử nghiệm kiểm soát tắc nghẽn trên mạng vận hành. Mười năm sau khi TCP ra đời, phân tích lý thuyết cho thấy thuật toán kiểm soát tắc nghẽn TCP đóng vai trò thuật toán tối ưu hóa phân tán bất đồng bộ, đồng thời tối ưu vài khía cạnh quan trọng của hiệu năng người dùng và mạng [Kelly 1998]. Một lý thuyết kiểm soát tắc nghẽn phong phú đã được xây dựng sau đó [Srikant 2012].

24 K

16 K

8 K

Thời gian Cửa sổ tắc nghẽn

![Hình 3.53](images/fig_3_53.png)

*Hình 3.53 ♦ Kiểm soát tắc nghẽn tăng cộng giảm nhân*

Nhãn trên hình: Cửa sổ tắc nghẽn; Thời gian.

#### TCP CUBIC

Với cách tăng cộng giảm nhân của TCP Reno để kiểm soát tắc nghẽn, người ta tự hỏi liệu đây có phải cách tốt nhất để “dò” tốc độ gửi gói vừa dưới ngưỡng gây mất gói. Đúng vậy, cắt tốc độ gửi một nửa (hoặc tệ hơn, cắt xuống một gói mỗi RTT như TCP Tahoe sớm) rồi tăng khá chậm theo thời gian có thể quá thận trọng. Nếu trạng thái liên kết tắc nghẽn nơi mất gói xảy ra ít đổi, có lẽ nên tăng nhanh tốc độ gửi để tiệm cận tốc độ trước khi mất và chỉ sau đó dò băng thông thận trọng. Trực giác này là cốt lõi biến thể TCP gọi là TCP CUBIC [Ha 2008, RFC 8312]. TCP CUBIC chỉ khác TCP Reno một chút. Cửa sổ tắc nghẽn vẫn chỉ tăng khi nhận ACK; khởi động chậm và phục hồi nhanh giữ nguyên. CUBIC chỉ đổi pha tránh tắc nghẽn, như sau:

- Gọi W<sub>max</sub> là kích thước cửa sổ kiểm soát tắc nghẽn của TCP khi lần trước phát hiện mất, và K là thời điểm trong tương lai khi kích thước cửa sổ CUBIC lại đạt W<sub>max</sub>, giả sử không còn mất. Vài tham số CUBIC có thể chỉnh quyết định K, tức cửa sổ tắc nghẽn đạt lại W<sub>max</sub> nhanh thế nào.

- CUBIC tăng cửa sổ tắc nghẽn theo hàm lập phương khoảng cách giữa thời điểm hiện tại t và K. Khi t còn xa K, mức tăng cửa sổ lớn hơn nhiều so với khi t gần K. Tức CUBIC tăng nhanh tốc độ gửi TCP để tiệm cận tốc độ trước khi mất W<sub>max</sub>, rồi mới dò băng thông thận trọng khi tiệm cận W<sub>max</sub>.

- Khi t lớn hơn K, quy tắc lập phương ngụ ý mức tăng cửa sổ CUBIC nhỏ khi t vẫn gần K (tốt nếu mức tắc nghẽn liên kết gây mất ít đổi) nhưng tăng nhanh khi t vượt K (cho phép CUBIC nhanh hơn tìm điểm vận hành mới nếu mức tắc nghẽn liên kết đã đổi đáng kể).

Theo các quy tắc này, hiệu năng lý tưởng TCP Reno và TCP CUBIC được so sánh trong Hình 3.54, chỉnh từ [Huston 2017]. Ta thấy pha khởi động chậm

Thời gian Tốc độ gửi TCP TCP Reno TCP CUBIC

W<sub>max</sub>

t0 | t1 | t2 | t3 | t4 Chú thích:

![Hình 3.54](images/fig_3_54.png)

*Hình 3.54 ♦ Tốc độ gửi trong tránh tắc nghẽn: TCP Reno và TCP CUBIC*

Nhãn trên hình: Thời gian; Tốc độ gửi TCP; TCP Reno; TCP CUBIC; W<sub>max</sub>; t0–t4.

kết thúc tại t0. Khi mất gói do tắc nghẽn xảy ra tại t1, t2 và t3, CUBIC tăng nhanh gần W<sub>max</sub> hơn (do đó thông lượng tổng thể cao hơn TCP Reno). Ta thấy trực quan TCP CUBIC cố giữ luồng lâu nhất có thể ngay dưới ngưỡng tắc nghẽn (không biết với bên gửi). Lưu ý tại t3, mức tắc nghẽn có lẽ giảm đáng kể, cho phép cả Reno và CUBIC đạt tốc độ gửi cao hơn W<sub>max</sub>. TCP CUBIC gần đây được triển khai rộng. Trong khi đo khoảng 2000 trên máy chủ Web phổ biến cho thấy gần như tất cả chạy một phiên bản TCP Reno [Padhye 2001], đo gần đây hơn trên 5.000 máy chủ Web phổ biến nhất cho thấy gần 50% chạy TCP CUBIC [Yang 2014], cũng là TCP mặc định trên Linux.

#### Mô tả vĩ mô thông lượng TCP Reno

Với hành vi răng cưa của TCP Reno, tự nhiên xét thông lượng trung bình (tức tốc độ trung bình) của kết nối TCP Reno sống lâu có thể là bao nhiêu. Trong phân tích này, ta bỏ qua các pha khởi động chậm sau sự kiện timeout. (Các pha này thường rất ngắn vì bên gửi thoát pha theo cấp số nhân rất nhanh.) Trong một khoảng RTT cụ thể, tốc độ TCP gửi dữ liệu là hàm cửa sổ tắc nghẽn và RTT hiện tại. Khi cửa sổ w byte và RTT hiện tại là RTT giây, tốc độ truyền TCP xấp xỉ w/RTT. TCP sau đó dò thêm băng thông bằng cách tăng w thêm 1 MSS mỗi RTT cho đến khi có sự kiện mất gói. Gọi W là giá trị w khi có sự kiện mất gói. Giả sử RTT và W xấp xỉ không đổi trong suốt kết nối, tốc độ truyền TCP nằm trong khoảng W/(2·RTT) đến W/RTT. Các giả định này dẫn tới mô hình vĩ mô đơn giản hóa mạnh cho hành vi trạng thái ổn định của TCP. Mạng loại một gói của kết nối khi tốc độ tăng tới W/RTT; tốc độ sau đó cắt một nửa rồi tăng MSS/RTT mỗi RTT cho đến khi lại đạt W/RTT. Quá trình lặp lại. Vì thông lượng TCP (tức tốc độ) tăng tuyến tính giữa hai cực trị, ta có

\[
\text{thông lượng trung bình của kết nối} = \frac{0{,}75 \cdot W}{\text{RTT}}
\]

Dùng mô hình lý tưởng hóa cao này cho động học trạng thái ổn định TCP, ta cũng có thể suy ra biểu thức thú vị liên hệ tỷ lệ mất của kết nối với băng thông sẵn có [Mathis 1997]. Lời suy ra nêu trong bài tập về nhà. Mô hình tinh vi hơn được chứng minh thực nghiệm khớp dữ liệu đo là [Padhye 2000].

### 3.7.2 Thông báo tắc nghẽn tường minh có hỗ trợ mạng và kiểm soát tắc nghẽn dựa trên độ trễ

Kể từ khi chuẩn hóa ban đầu khởi động chậm và tránh tắc nghẽn cuối thập niên 1980 [RFC 1122], TCP đã triển khai kiểm soát tắc nghẽn đầu cuối–đầu cuối như Mục 3.7.1: bên gửi TCP không nhận chỉ báo tắc nghẽn tường minh từ tầng mạng mà suy ra tắc nghẽn qua mất gói quan sát được. Gần đây hơn, mở rộng cho cả IP và TCP [RFC 3168] đã được đề xuất, triển khai và đưa vào vận hành, cho phép mạng báo tắc nghẽn tường minh tới bên gửi và bên nhận TCP. Ngoài ra, nhiều biến thể giao thức kiểm soát tắc nghẽn TCP được đề xuất suy ra tắc nghẽn bằng độ trễ gói đo được. Ta xem cả kiểm soát tắc nghẽn có hỗ trợ mạng và dựa trên độ trễ trong mục này.

#### Thông báo tắc nghẽn tường minh (ECN)

Explicit Congestion Notification [RFC 3168] là dạng kiểm soát tắc nghẽn có hỗ trợ mạng được thực hiện trong Internet. Như Hình 3.55, cả TCP và IP đều tham gia. Ở tầng mạng, hai bit (bốn giá trị có thể) trong trường Type of Service của tiêu đề datagram IP (ta bàn ở Mục 4.3) dùng cho ECN. Một cấu hình bit ECN do router dùng để báo router đang gặp tắc nghẽn. Chỉ báo tắc nghẽn này được mang trong datagram IP đã đánh dấu tới host đích, host đích rồi báo host gửi, như Hình 3.55. RFC 3168 không định nghĩa khi nào router coi là tắc nghẽn; đó là lựa chọn cấu hình do nhà cung cấp router và nhà vận hành mạng quyết định. Tuy nhiên, trực giác là bit chỉ báo tắc nghẽn có thể đặt để báo bắt đầu tắc nghẽn cho bên gửi trước khi thực sự mất gói. Cấu hình thứ hai của bit ECN do host gửi dùng để báo router rằng bên gửi và bên nhận hỗ trợ ECN, tức có thể phản ứng khi mạng chỉ báo tắc nghẽn ECN. Như Hình 3.55, khi TCP ở host nhận chỉ báo tắc nghẽn ECN qua datagram nhận được, TCP host nhận báo TCP host gửi bằng cách đặt bit ECE (Explicit Congestion Notification Echo) trong phân đoạn ACK TCP từ bên nhận tới bên gửi (xem Hình 3.29). Bên gửi TCP, đổi lại, phản ứng ACK có chỉ báo tắc nghẽn bằng cách giảm một nửa cửa sổ tắc nghẽn, như khi phản ứng phân đoạn mất dùng truyền lại nhanh, và đặt bit CWR (Congestion Window Reduced) trong tiêu đề phân đoạn TCP tiếp theo từ bên gửi tới bên nhận.

Các giao thức tầng vận chuyển khác ngoài TCP cũng có thể dùng ECN do tầng mạng báo hiệu. Datagram Congestion Control Protocol (DCCP) [RFC 4340] cung cấp dịch vụ không đáng tin cậy kiểu UDP, overhead thấp, có kiểm soát tắc nghẽn, dùng ECN. DCTCP (Data Center TCP) [Alizadeh 2010, RFC 8257] và DCQCN (Data Center Quantized Congestion Notification) [Zhu 2015] thiết kế riêng cho mạng trung tâm dữ liệu cũng dùng ECN. Đo Internet gần đây cho thấy triển khai khả năng ECN ngày càng tăng trên máy chủ phổ biến và router dọc đường tới các máy chủ đó [Kühlewind 2013].

#### Kiểm soát tắc nghẽn dựa trên độ trễ

Nhắc lại từ thảo luận ECN: router tắc nghẽn có thể đặt bit chỉ báo tắc nghẽn để báo bắt đầu tắc nghẽn cho bên gửi trước khi bộ đệm đầy khiến gói bị loại tại router đó. Điều này cho phép bên gửi giảm tốc độ gửi sớm hơn, hy vọng trước khi mất gói, tránh mất gói và truyền lại tốn kém. Cách tránh tắc nghẽn thứ hai cũng dựa trên độ trễ để chủ động phát hiện bắt đầu tắc nghẽn trước khi mất gói. Trong TCP Vegas [Brakmo 1995], bên gửi đo RTT của đường nguồn–đích cho mọi gói được xác nhận. Gọi RTT<sub>min</sub> là minimum các phép đo tại bên gửi; điều này xảy ra khi đường không tắc nghẽn và gói chỉ chịu độ trễ hàng đợi tối thiểu. Nếu kích thước cửa sổ tắc nghẽn TCP Vegas là cwnd, thông lượng khi không tắc nghẽn sẽ là cwnd/RTT<sub>min</sub>. Trực giác đằng sau TCP Vegas là nếu thông lượng thực đo được của bên gửi gần với giá trị này, tốc độ gửi TCP có thể tăng vì (theo định nghĩa và đo đạc) đường chưa tắc nghẽn. Tuy nhiên nếu thông lượng đo được thấp hơn đáng kể so với thông lượng không tắc nghẽn, đường đã tắc nghẽn và bên gửi Vegas giảm tốc độ gửi. Chi tiết xem [Brakmo 1995].

ECN Echo = 1 Host A Host B

ECN = 11 Bit ECN Echo đặt trong phân đoạn ACK TCP bên nhận–bên gửi

Bit ECN đặt trong tiêu đề datagram IP tại router tắc nghẽn

![Hình 3.55](images/fig_3_55.png)

*Hình 3.55 ♦ Thông báo tắc nghẽn tường minh: kiểm soát tắc nghẽn có hỗ trợ mạng*

Nhãn trên hình: Host A; Host B; ECN Echo = 1; ECN = 11; Bit ECN đặt trong tiêu đề datagram IP tại router tắc nghẽn; Bit ECN Echo đặt trong phân đoạn ACK TCP bên nhận–bên gửi.

TCP Vegas vận hành theo trực giác các bên gửi TCP nên “Giữ đường ống vừa đầy, nhưng không hơn” [Kleinrock 2018]. “Giữ đầy đường ống” nghĩa là các liên kết (đặc biệt liên kết nút cổ chai giới hạn thông lượng kết nối) luôn bận truyền, làm việc hữu ích; “nhưng không hơn” nghĩa là không lợi gì (trừ tăng độ trễ!) nếu cho hàng đợi lớn tích tụ trong khi vẫn giữ đường ống đầy. Giao thức kiểm soát tắc nghẽn BBR [Cardwell 2017] xây trên ý tưởng TCP Vegas và tích hợp cơ chế cạnh tranh công bằng (xem Mục 3.7.3) với các bên gửi TCP không dùng BBR. [Cardwell 2017] báo cáo năm 2016 Google bắt đầu dùng BBR cho mọi lưu lượng TCP trên mạng B4 riêng [Jain 2013] nối các trung tâm dữ liệu Google, thay CUBIC. BBR cũng đang được triển khai trên máy chủ Web Google và YouTube. Các giao thức kiểm soát tắc nghẽn TCP dựa trên độ trễ khác gồm TIMELY cho mạng trung tâm dữ liệu [Mittal 2015], và Compound TCP (CTCP) [Tan 2006] và FAST [Wei 2006] cho mạng tốc độ cao, khoảng cách xa.

### 3.7.3 Công bằng

Xét K kết nối TCP, mỗi kết nối một đường đầu cuối–đầu cuối khác nhau, nhưng đều đi qua một liên kết nút cổ chai có tốc độ truyền R bps. (Theo *liên kết nút cổ chai*, ta muốn nói với mỗi kết nối, mọi liên kết khác trên đường kết nối không tắc nghẽn và có dung lượng truyền dồi dào so với liên kết nút cổ chai.) Giả sử mỗi kết nối truyền một tệp lớn và không có lưu lượng UDP qua liên kết nút cổ chai. Cơ chế kiểm soát tắc nghẽn được gọi là *công bằng* nếu tốc độ truyền trung bình mỗi kết nối xấp xỉ R/K; tức mỗi kết nối được phần băng thông liên kết như nhau. Thuật toán tăng cộng giảm nhân (AIMD) của TCP có công bằng không, đặc biệt khi các kết nối TCP có thể bắt đầu lúc khác nhau và do đó có kích thước cửa sổ khác nhau tại một thời điểm? [Chiu 1989] đưa lời giải thích thanh lịch và trực quan vì sao kiểm soát tắc nghẽn TCP hội tụ để các kết nối TCP cạnh tranh chia đều băng thông liên kết nút cổ chai. Hãy xét trường hợp đơn giản hai kết nối TCP chia sẻ một liên kết tốc độ R, như Hình 3.55. Giả sử hai kết nối cùng MSS và RTT (để nếu cùng kích thước cửa sổ tắc nghẽn thì cùng thông lượng), có nhiều dữ liệu cần gửi, và không có kết nối TCP hay datagram UDP khác trên liên kết chia sẻ. Cũng bỏ qua pha khởi động chậm TCP và giả sử các kết nối TCP luôn hoạt động ở chế độ CA (AIMD). Hình 3.56 vẽ thông lượng hai kết nối TCP đạt được. Nếu TCP chia băng thông liên kết đều giữa hai kết nối, thông lượng đạt được nên nằm dọc mũi tên 45 độ (phần băng thông bằng nhau) từ gốc. Lý tưởng, tổng hai thông lượng bằng R. (Chắc chắn mỗi kết nối nhận phần bằng nhau nhưng bằng không của dung lượng liên kết không phải tình huống mong muốn!) Vậy mục tiêu là thông lượng đạt được nằm gần giao điểm đường phần băng thông bằng nhau và đường sử dụng hết băng thông trong Hình 3.56.

Giả sử kích thước cửa sổ TCP sao cho tại một thời điểm, kết nối 1 và 2 đạt thông lượng tại điểm A trong Hình 3.56. Vì băng thông liên kết mà hai kết nối cùng dùng nhỏ hơn R, không có mất gói, và cả hai tăng cửa sổ thêm 1 MSS mỗi RTT nhờ thuật toán tránh tắc nghẽn TCP. Vậy thông lượng chung hai kết nối đi dọc đường 45 độ (cùng tăng cho cả hai) bắt đầu từ A. Cuối cùng băng thông chung vượt R, và cuối cùng có mất gói. Giả sử kết nối 1 và 2 mất gói khi thông lượng tại điểm B. Kết nối 1 và 2 giảm cửa sổ một nửa. Thông lượng đạt được vì vậy tại điểm C, giữa đường từ B tới gốc. Vì dùng băng thông chung nhỏ hơn R tại C, hai kết nối lại tăng thông lượng dọc đường 45 độ từ C. Cuối cùng lại mất gói, ví dụ tại D, và hai kết nối lại giảm cửa sổ một nửa, v.v. Bạn nên tự thuyết phục rằng băng thông hai kết nối đạt cuối cùng dao động dọc đường phần băng thông bằng nhau. Bạn cũng nên thuyết phục rằng hai kết nối hội tụ hành vi này bất kể vị trí trong không gian hai chiều! Dù nhiều giả định lý tưởng đứng sau kịch bản, nó vẫn cho cảm giác trực quan vì sao TCP dẫn tới chia sẻ băng thông đều giữa các kết nối. Trong kịch bản lý tưởng, ta giả sử chỉ kết nối TCP qua liên kết nút cổ chai, các kết nối cùng RTT, và mỗi cặp host–đích chỉ một kết nối TCP. Trong thực tế, các điều kiện thường không thỏa, và ứng dụng máy khách–máy chủ có thể nhận phần băng thông rất không đều. Đặc biệt, đã chứng minh khi

Kết nối TCP 2

Kết nối TCP 1 Bộ định tuyến nút cổ chai dung lượng R

![Hình 3.56](images/fig_3_56.png)

*Hình 3.56 ♦ Hai kết nối TCP chia sẻ một liên kết nút cổ chai*

Nhãn trên hình: Kết nối TCP 1; Kết nối TCP 2; Bộ định tuyến nút cổ chai; dung lượng R.

nhiều kết nối chia sẻ nút cổ chai chung, các phiên có RTT nhỏ hơn có thể nắm băng thông sẵn có tại liên kết nhanh hơn khi nó rảnh (tức mở cửa sổ tắc nghẽn nhanh hơn) và do đó được thông lượng cao hơn kết nối có RTT lớn hơn [Lakshman 1997].

#### Công bằng và UDP

Ta vừa thấy kiểm soát tắc nghẽn TCP điều tiết tốc độ truyền ứng dụng qua cơ chế cửa sổ tắc nghẽn. Nhiều ứng dụng đa phương tiện, như điện thoại Internet và hội nghị video, thường không chạy trên TCP vì lý do này—chúng không muốn tốc độ truyền bị bóp, kể cả khi mạng rất tắc nghẽn. Thay vào đó các ứng dụng này thích chạy trên UDP, không có kiểm soát tắc nghẽn tích hợp. Khi chạy trên UDP, ứng dụng có thể đẩy âm thanh và video vào mạng ở tốc độ không đổi và thỉnh thoảng mất gói, thay vì giảm tốc độ xuống mức “công bằng” lúc tắc nghẽn và không mất gói. Từ góc nhìn TCP, ứng dụng đa phương tiện chạy UDP không công bằng—chúng không hợp tác với kết nối khác hay điều chỉnh tốc độ truyền thích đáng. Vì kiểm soát tắc nghẽn TCP giảm tốc độ truyền khi tắc nghẽn tăng (mất gói), trong khi nguồn UDP không cần, nguồn UDP có thể đẩy lưu lượng TCP ra khỏi đường.

R

R Phần băng thông bằng nhau

Thông lượng kết nối 1 Thông lượng kết nối 2 D B

C A Đường sử dụng hết băng thông

![Hình 3.57](images/fig_3_57.png)

*Hình 3.57 ♦ Thông lượng đạt được bởi kết nối TCP 1 và 2*

Nhãn trên hình: Thông lượng kết nối 1; Thông lượng kết nối 2; Phần băng thông bằng nhau; Đường sử dụng hết băng thông; các điểm A, B, C, D.