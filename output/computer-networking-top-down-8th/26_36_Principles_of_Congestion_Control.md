- Host nguồn nhận phân đoạn TCP RST từ host đích. Điều này có nghĩa phân đoạn SYN đã tới host đích, nhưng host đích không chạy ứng dụng nào với cổng TCP 6789. Tuy nhiên kẻ tấn công ít nhất biết rằng các phân đoạn nhắm tới host tại cổng 6789 không bị chặn bởi tường lửa (firewall) nào trên đường đi giữa host nguồn và host đích. (Tường lửa được bàn ở Chương 8.)

- Host nguồn không nhận gì. Khả năng cao phân đoạn SYN bị chặn bởi tường lửa trung gian và không bao giờ tới host đích.

Nmap là công cụ mạnh có thể “khảo sát mục tiêu” không chỉ các cổng TCP mở mà còn cổng UDP mở, tường lửa và cấu hình của chúng, thậm chí phiên bản ứng dụng và hệ điều hành. Phần lớn việc này thực hiện bằng cách thao tác các phân đoạn quản lý kết nối TCP. Bạn có thể tải nmap từ www.nmap.org. Như vậy là kết thúc phần giới thiệu kiểm soát lỗi và kiểm soát luồng trong TCP. Ở Mục 3.7, ta sẽ quay lại TCP và xem xét kiểm soát tắc nghẽn (congestion control) của TCP khá chi tiết. Trước khi làm vậy, ta trước hết lùi lại và xem các vấn đề kiểm soát tắc nghẽn trong bối cảnh rộng hơn.

## 3.6 Nguyên lý kiểm soát tắc nghẽn

Trong các mục trước, ta đã xem xét cả nguyên lý chung lẫn các cơ chế TCP cụ thể dùng để cung cấp dịch vụ truyền dữ liệu đáng tin cậy trước mất gói tin. Ta đã nêu trước đó rằng, trên thực tế, mất gói thường do tràn bộ đệm Router khi mạng bị tắc nghẽn. Truyền lại gói tin do đó chỉ xử lý triệu chứng của tắc nghẽn mạng (mất một phân đoạn tầng vận chuyển cụ thể) chứ không xử lý nguyên nhân tắc nghẽn mạng — quá nhiều nguồn cố gắng gửi dữ liệu với tốc độ quá cao. Để xử lý nguyên nhân tắc nghẽn mạng, cần có cơ chế hạn chế (throttle) bên gửi khi mạng bị tắc nghẽn. Trong mục này, ta xem xét bài toán kiểm soát tắc nghẽn trong bối cảnh tổng quát, nhằm hiểu vì sao tắc nghẽn là điều xấu, tắc nghẽn mạng biểu hiện thế nào trong hiệu năng mà ứng dụng tầng trên nhận được, và các hướng tiếp cận có thể tránh hoặc phản ứng với tắc nghẽn mạng. Việc nghiên cứu kiểm soát tắc nghẽn tổng quát hơn như vậy là phù hợp vì, giống truyền dữ liệu đáng tin cậy, đây nằm trong “top mười” các bài toán nền tảng quan trọng nhất của mạng máy tính. Mục tiếp theo chứa nghiên cứu chi tiết thuật toán kiểm soát tắc nghẽn của TCP.

### 3.6.1 Nguyên nhân và chi phí của tắc nghẽn

Hãy bắt đầu nghiên cứu kiểm soát tắc nghẽn tổng quát bằng cách xem xét ba kịch bản ngày càng phức tạp mà tắc nghẽn xảy ra. Trong mỗi trường hợp, ta sẽ xem tắc nghẽn xảy ra vì sao ngay từ đầu và chi phí của tắc nghẽn (tính theo tài nguyên không được tận dụng hết và hiệu năng kém mà hệ thống đầu cuối nhận được). Ta (chưa) tập trung vào cách phản ứng hoặc tránh tắc nghẽn mà tập trung vào vấn đề đơn giản hơn: hiểu điều gì xảy ra khi các host tăng tốc độ truyền và mạng trở nên tắc nghẽn.

#### Kịch bản 1: Hai bên gửi, một Router với bộ đệm vô hạn

Ta bắt đầu với có lẽ kịch bản tắc nghẽn đơn giản nhất: Hai host (A và B) mỗi bên có một kết nối chia sẻ một bước nhảy đơn giữa nguồn và đích, như Hình 3.43. Giả sử ứng dụng trên Host A đang gửi dữ liệu vào kết nối (ví dụ chuyển dữ liệu xuống giao thức tầng vận chuyển qua socket) với tốc độ trung bình $l_{\text{in}}$ byte/giây. Dữ liệu này là *gốc* theo nghĩa mỗi đơn vị dữ liệu chỉ được đưa vào socket một lần. Giao thức tầng vận chuyển bên dưới rất đơn giản: dữ liệu được đóng gói và gửi; không có phục hồi lỗi (ví dụ truyền lại), kiểm soát luồng hay kiểm soát tắc nghẽn. Bỏ qua chi phí thêm do gắn tiêu đề tầng vận chuyển và các tầng thấp hơn, tốc độ Host A “đưa” lưu lượng tới Router trong kịch bản đầu này là $l_{\text{in}}$ byte/giây. Host B hoạt động tương tự, và ta giả sử đơn giản nó cũng gửi với tốc độ $l_{\text{in}}$ byte/giây. Gói tin từ Host A và Host B đi qua Router và trên một liên kết đầu ra dùng chung có dung lượng $R$. Router có bộ đệm cho phép lưu gói tin đến khi tốc độ đến gói vượt dung lượng liên kết đầu ra. Trong kịch bản đầu này, ta giả sử Router có lượng bộ đệm vô hạn. Hình 3.44 vẽ hiệu năng kết nối của Host A trong kịch bản đầu. Đồ thị bên trái vẽ thông lượng (throughput) theo kết nối (số byte mỗi giây tại bên nhận) là hàm của tốc độ gửi kết nối.

![Hình 3.43](images/fig_3_43.png)

*Hình 3.43 ♦ Kịch bản tắc nghẽn 1: Hai kết nối chia sẻ một bước nhảy với bộ đệm vô hạn*

Nhãn trên hình: Host A; Host B; Host C; Host D; Bộ đệm đầu ra dùng chung không giới hạn; Liên kết đầu ra dùng chung; $l_{\text{in}}$: dữ liệu gốc; $l_{\text{out}}$.

Với tốc độ gửi từ 0 đến $R/2$, thông lượng tại bên nhận bằng tốc độ gửi của bên gửi — mọi thứ bên gửi gửi đều được bên nhận nhận với độ trễ hữu hạn. Khi tốc độ gửi trên $R/2$, tuy nhiên, thông lượng chỉ còn $R/2$. Giới hạn trên này của thông lượng là hệ quả của việc chia sẻ dung lượng liên kết giữa hai kết nối. Liên kết đơn giản không thể giao gói tin tới bên nhận với tốc độ trạng thái ổn định vượt quá $R/2$. Dù Host A và Host B đặt tốc độ gửi cao đến đâu, mỗi bên cũng không bao giờ thấy thông lượng cao hơn $R/2$. Đạt thông lượng $R/2$ trên mỗi kết nối có vẻ là điều tốt vì liên kết được tận dụng đầy đủ khi giao gói tin tới đích. Tuy nhiên đồ thị bên phải trong Hình 3.44 cho thấy hậu quả của việc vận hành gần dung lượng liên kết. Khi tốc độ gửi tiến tới $R/2$ (từ bên trái), độ trễ trung bình ngày càng lớn. Khi tốc độ gửi vượt $R/2$, số gói xếp hàng trung bình trong Router không bị chặn trên, và độ trễ trung bình giữa nguồn và đích trở thành vô hạn (giả sử các kết nối vận hành ở các tốc độ gửi này trong thời gian vô hạn và có lượng bộ đệm vô hạn). Vậy dù vận hành với thông lượng tổng gần $R$ có thể lý tưởng về mặt thông lượng, lại xa lý tưởng về mặt độ trễ. Ngay cả trong kịch bản (cực kỳ) lý tưởng hóa này, ta đã thấy một chi phí của mạng tắc nghẽn — độ trễ xếp hàng lớn xảy ra khi tốc độ đến gói tiệm cận dung lượng liên kết.

![Hình 3.44](images/fig_3_44.png)

*Hình 3.44 ♦ Kịch bản tắc nghẽn 1: Thông lượng và độ trễ theo tốc độ gửi của host*

Nhãn trên hình: a. Thông lượng — $R/2$; $l_{\text{in}}$; b. Độ trễ — $R/2$; $l_{\text{in}}$; $l_{\text{out}}$.

#### Kịch bản 2: Hai bên gửi và một Router với bộ đệm hữu hạn

Giờ ta sửa nhẹ kịch bản 1 theo hai cách sau (xem Hình 3.45). Thứ nhất, lượng bộ đệm Router được giả định hữu hạn. Hệ quả của giả định thực tế này là gói tin sẽ bị loại khi đến bộ đệm đã đầy. Thứ hai, ta giả sử mỗi kết nối đáng tin cậy. Nếu một gói tin chứa phân đoạn tầng vận chuyển bị loại tại Router, bên gửi cuối cùng sẽ truyền lại. Vì gói tin có thể được truyền lại, ta phải cẩn thận hơn khi dùng thuật ngữ tốc độ gửi. Cụ thể, ta lại ký hiệu tốc độ ứng dụng gửi dữ liệu gốc vào socket là $l_{\text{in}}$ byte/giây. Tốc độ tầng vận chuyển gửi phân đoạn (chứa dữ liệu gốc và dữ liệu truyền lại) vào mạng sẽ ký hiệu $l'_{\text{in}}$ byte/giây. $l'_{\text{in}}$ đôi khi được gọi là tải đưa vào mạng (offered load). Hiệu năng đạt được trong kịch bản 2 giờ phụ thuộc mạnh vào cách thực hiện truyền lại.

Trước hết, xét trường hợp phi thực tế Host A bằng cách nào đó (ma thuật!) xác định được bộ đệm trong Router còn trống hay không và chỉ gửi gói khi bộ đệm trống. Trong trường hợp này không xảy ra mất gói, $l_{\text{in}}$ bằng $l'_{\text{in}}$, và thông lượng kết nối bằng $l_{\text{in}}$. Trường hợp này được cho ở Hình 3.46(a). Về mặt thông lượng, hiệu năng là lý tưởng — mọi thứ được gửi đều được nhận. Lưu ý tốc độ gửi trung bình của host không thể vượt $R/2$ trong kịch bản này vì giả định không bao giờ mất gói.

Xét tiếp trường hợp hơi thực tế hơn: bên gửi chỉ truyền lại khi chắc chắn gói tin đã mất. (Giả định này cũng hơi gượng. Tuy nhiên, host gửi có thể đặt thời gian chờ đủ lớn để gần như chắc chắn gói tin chưa được xác nhận thì đã mất.) Trong trường hợp này hiệu năng có thể trông như Hình 3.46(b). Để thấy điều gì đang xảy ra, xét trường hợp tải đưa vào $l'_{\text{in}}$ (tốc độ truyền dữ liệu gốc cộng truyền lại) bằng $R/2$. Theo Hình 3.46(b), ở giá trị tải đưa vào này, tốc độ dữ liệu được giao tới ứng dụng bên nhận là $R/3$. Vậy trong 0,5$R$ đơn vị dữ liệu được truyền, trung bình 0,333$R$ byte/giây là dữ liệu gốc và trung bình 0,166$R$ byte/giây là dữ liệu truyền lại. Ta thấy ở đây một chi phí khác của mạng tắc nghẽn — bên gửi phải truyền lại để bù gói tin bị loại (mất) do tràn bộ đệm.

![Hình 3.45](images/fig_3_45.png)

*Hình 3.45 ♦ Kịch bản 2: Hai host (có truyền lại) và Router với bộ đệm hữu hạn*

Nhãn trên hình: Host A; Host B; Host C; Host D; Bộ đệm đầu ra dùng chung hữu hạn; $l_{\text{in}}$: dữ liệu gốc; $l'_{\text{in}}$: dữ liệu gốc cộng dữ liệu truyền lại; $l_{\text{out}}$.

Cuối cùng, xét trường hợp bên gửi có thể hết thời gian chờ sớm và truyền lại gói tin đã bị trễ trong hàng đợi nhưng chưa mất. Trong trường hợp này cả gói dữ liệu gốc lẫn bản truyền lại đều có thể tới bên nhận. Tất nhiên bên nhận chỉ cần một bản và sẽ loại bỏ bản truyền lại. Khi đó công việc Router chuyển tiếp bản truyền lại của gói gốc bị lãng phí, vì bên nhận đã nhận bản gốc. Router lẽ ra nên dùng dung lượng truyền liên kết để gửi gói tin khác. Đây là thêm một chi phí của mạng tắc nghẽn — truyền lại không cần thiết khi độ trễ lớn có thể khiến Router dùng băng thông liên kết để chuyển tiếp các bản sao không cần của cùng một gói tin. Hình 3.46(c) cho thông lượng theo tải đưa vào khi giả sử mỗi gói tin trung bình được Router chuyển tiếp hai lần. Vì mỗi gói được chuyển tiếp hai lần, thông lượng có giá trị tiệm cận $R/4$ khi tải đưa vào tiến tới $R/2$.

![Hình 3.46](images/fig_3_46.png)

*Hình 3.46 ♦ Hiệu năng kịch bản 2 với bộ đệm hữu hạn*

Nhãn trên hình: a. — $l'_{\text{in}}$; $R/2$; $l_{\text{out}}$; b. — $l'_{\text{in}}$; $R/2$; $R/3$; $l_{\text{out}}$; c. — $l'_{\text{in}}$; $R/2$; $R/4$; $l_{\text{out}}$.

#### Kịch bản 3: Bốn bên gửi, Router với bộ đệm hữu hạn và đường đi nhiều bước nhảy

Trong kịch bản tắc nghẽn cuối cùng, bốn host truyền gói tin, mỗi host trên đường hai bước nhảy chồng lấn, như Hình 3.47. Ta lại giả sử mỗi host dùng cơ chế thời gian chờ/truyền lại để triển khai dịch vụ truyền dữ liệu đáng tin cậy, mọi host có cùng giá trị $l_{\text{in}}$, và mọi liên kết Router có dung lượng $R$ byte/giây.

Xét kết nối từ Host A tới Host C, đi qua Router R1 và R2. Kết nối A–C chia sẻ Router R1 với kết nối D–B và chia sẻ Router R2 với kết nối B–D. Với các giá trị $l_{\text{in}}$ cực nhỏ, tràn bộ đệm hiếm (như kịch bản 1 và 2), và thông lượng xấp xỉ bằng tải đưa vào. Với $l_{\text{in}}$ lớn hơn một chút, thông lượng tương ứng cũng lớn hơn vì nhiều dữ liệu gốc được đưa vào mạng và giao tới đích, trong khi tràn vẫn hiếm. Vậy với $l_{\text{in}}$ nhỏ, tăng $l_{\text{in}}$ làm tăng $l_{\text{out}}$. Sau khi xét lưu lượng cực thấp, hãy xem trường hợp $l_{\text{in}}$ (và do đó $l'_{\text{in}}$) cực lớn.

Xét Router R2. Lưu lượng A–C tới R2 (sau khi được chuyển tiếp từ R1) có tốc độ đến tại R2 tối đa là $R$, dung lượng liên kết từ R1 tới R2, bất kể $l_{\text{in}}$. Nếu $l'_{\text{in}}$ cực lớn cho mọi kết nối (kể cả kết nối B–D), tốc độ đến lưu lượng B–D tại R2 có thể lớn hơn nhiều so với lưu lượng A–C. Vì lưu lượng A–C và B–D phải tranh bộ đệm hạn chế tại R2, lượng lưu lượng A–C vượt qua R2 thành công (tức không mất do tràn bộ đệm) ngày càng nhỏ khi tải đưa vào từ B–D ngày càng lớn. Ở giới hạn, khi tải đưa vào tiến tới vô hạn, bộ đệm trống tại R2 lập tức được gói B–D lấp đầy, và thông lượng kết nối A–C tại R2 về 0. Điều này kéo theo thông lượng đầu cuối–đầu cuối A–C về 0 trong giới hạn lưu lượng nặng. Các cân nhắc này dẫn tới đánh đổi tải đưa vào so với thông lượng trong Hình 3.48.

![Hình 3.47](images/fig_3_47.png)

*Hình 3.47 ♦ Bốn bên gửi, Router với bộ đệm hữu hạn và đường đi nhiều bước nhảy*

Nhãn trên hình: Host A; Host B; Host C; Host D; R1; R2; R3; R4; Bộ đệm đầu ra dùng chung hữu hạn; $l_{\text{in}}$: dữ liệu gốc; $l'_{\text{in}}$: dữ liệu gốc cộng dữ liệu truyền lại; $l_{\text{out}}$.

Lý do thông lượng cuối cùng giảm khi tải đưa vào tăng trở nên rõ khi xem lượng công việc lãng phí của mạng. Trong kịch bản lưu lượng cao nêu trên, bất cứ khi nào gói tin bị loại tại Router bước nhảy thứ hai, công việc Router bước nhảy đầu đã làm khi chuyển tiếp gói tới Router thứ hai trở thành “lãng phí”. Mạng cũng không khá hơn (chính xác hơn, cũng tệ không kém) nếu Router đầu đơn giản loại gói đó và nhàn rỗi. Điểm quan trọng hơn: dung lượng truyền Router đầu dùng để chuyển tiếp gói tới Router thứ hai lẽ ra có thể được dùng có lợi hơn để truyền gói tin khác. (Ví dụ khi chọn gói để truyền, Router có thể ưu tiên gói đã đi qua một số Router thượng nguồn.) Vậy ta thấy thêm một chi phí khi loại gói do tắc nghẽn — khi gói bị loại dọc đường đi, dung lượng truyền đã dùng ở mỗi liên kết thượng nguồn để chuyển gói tới điểm nó bị loại cuối cùng đều bị lãng phí.

![Hình 3.48](images/fig_3_48.png)

*Hình 3.48 ♦ Hiệu năng kịch bản 3 với bộ đệm hữu hạn và đường đi nhiều bước nhảy*

Nhãn trên hình: $l'_{\text{in}}$; $l_{\text{out}}$; $R/2$.

### 3.6.2 Các hướng tiếp cận kiểm soát tắc nghẽn

Ở Mục 3.7, ta sẽ xem cách tiếp cận cụ thể của TCP về kiểm soát tắc nghẽn rất chi tiết. Ở đây, ta xác định hai hướng tiếp cận kiểm soát tắc nghẽn rộng được áp dụng trong thực tế và thảo luận các kiến trúc mạng cùng giao thức kiểm soát tắc nghẽn cụ thể thể hiện các hướng này. Ở mức cao nhất, ta có thể phân biệt các cách tiếp cận kiểm soát tắc nghẽn theo việc tầng mạng có cung cấp hỗ trợ tường minh cho tầng vận chuyển nhằm mục đích kiểm soát tắc nghẽn hay không:

- **Kiểm soát tắc nghẽn đầu cuối (end-to-end congestion control).** Trong cách tiếp cận đầu cuối, tầng mạng không cung cấp hỗ trợ tường minh cho tầng vận chuyển về kiểm soát tắc nghẽn. Ngay cả sự hiện diện tắc nghẽn mạng phải được hệ thống đầu cuối suy luận chỉ dựa trên hành vi mạng quan sát được (ví dụ mất gói tin và độ trễ). Ta sẽ sớm thấy ở Mục 3.7.1 TCP theo hướng đầu cuối này vì tầng IP không bắt buộc phản hồi cho host về tắc nghẽn mạng. Mất phân đoạn TCP (thể hiện bằng hết thời gian chờ hoặc nhận ba bản xác nhận trùng lặp) được coi là dấu hiệu tắc nghẽn mạng, và TCP giảm kích thước cửa sổ tương ứng. Ta cũng sẽ thấy đề xuất gần đây hơn cho kiểm soát tắc nghẽn TCP dùng độ trễ vòng quanh phân đoạn tăng dần làm chỉ báo tắc nghẽn mạng gia tăng.

- **Kiểm soát tắc nghẽn có hỗ trợ từ mạng (network-assisted congestion control).** Với kiểm soát tắc nghẽn có hỗ trợ từ mạng, Router cung cấp phản hồi tường minh cho bên gửi và/hoặc bên nhận về trạng thái tắc nghẽn của mạng. Phản hồi này có thể đơn giản chỉ là một bit báo tắc nghẽn tại một liên kết — cách tiếp cận trong các kiến trúc IBM SNA sớm [Schwartz 1982], DECnet [Jain 1989; Ramakrishnan 1990] và ATM [Black 1995]. Phản hồi phức tạp hơn cũng có thể. Ví dụ, trong kiểm soát tắc nghẽn Tốc độ bit khả dụng (Available Bit Rate — ABR) của ATM, Router báo cho bên gửi tốc độ gửi tối đa mà nó (Router) có thể hỗ trợ trên liên kết đầu ra. Như đã nêu, các phiên bản mặc định Internet của IP và TCP áp dụng cách tiếp cận đầu cuối về kiểm soát tắc nghẽn. Ta sẽ thấy, tuy nhiên, ở Mục 3.7.2 rằng gần đây IP và TCP cũng có thể tùy chọn triển khai kiểm soát tắc nghẽn có hỗ trợ từ mạng.

Đối với kiểm soát tắc nghẽn có hỗ trợ từ mạng, thông tin tắc nghẽn thường được phản hồi từ mạng về bên gửi theo một trong hai cách, như Hình 3.49. Phản hồi trực tiếp có thể được gửi từ Router mạng tới bên gửi. Dạng thông báo này thường là gói nghẽn (choke packet) (về cơ bản nói: “Tôi đang tắc nghẽn!”). Dạng thông báo thứ hai và phổ biến hơn xảy ra khi Router đánh dấu/cập nhật trường trong gói tin đang chảy từ bên gửi tới bên nhận để báo tắc nghẽn. Khi nhận gói tin được đánh dấu, bên nhận báo cho bên gửi chỉ báo tắc nghẽn. Dạng thông báo sau này tốn một thời gian vòng quanh đầy đủ.

![Hình 3.49](images/fig_3_49.png)

*Hình 3.49 ♦ Hai đường phản hồi cho thông tin tắc nghẽn do mạng chỉ báo*

Nhãn trên hình: Host A; Host B; Phản hồi trực tiếp từ mạng (Direct network feedback); Phản hồi mạng qua bên nhận (Network feedback via receiver).