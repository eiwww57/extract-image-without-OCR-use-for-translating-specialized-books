Bây giờ chúng ta sẽ đi sâu hơn vào các thách thức kỹ thuật nảy sinh trong mạng vô tuyến và di động. Chúng ta sẽ bắt đầu bằng cách xem xét từng liên kết vô tuyến riêng lẻ, hoãn thảo luận về tính di động (mobility) đến sau này trong chương.

## 7.2 Liên kết vô tuyến và đặc tính mạng

Liên kết vô tuyến khác các đối tác có dây của chúng theo nhiều cách quan trọng:

- **Suy giảm cường độ tín hiệu.** Bức xạ điện từ suy yếu khi đi qua vật chất (ví dụ tín hiệu vô tuyến xuyên qua tường). Ngay cả trong không gian tự do, tín hiệu cũng phân tán, dẫn đến cường độ tín hiệu giảm (đôi khi gọi là suy hao đường truyền (path loss)) khi khoảng cách giữa bên gửi và bên nhận tăng.

- **Nhiễu từ nguồn khác.** Các nguồn vô tuyến phát trong cùng dải tần sẽ gây nhiễu lẫn nhau. Ví dụ, điện thoại không dây 2,4 GHz và LAN vô tuyến 802.11b phát trong cùng dải tần. Do đó, người dùng LAN vô tuyến 802.11b vừa nói chuyện trên điện thoại không dây 2,4 GHz có thể kỳ vọng rằng cả mạng lẫn điện thoại đều không hoạt động đặc biệt tốt. Ngoài nhiễu từ các nguồn phát, nhiễu điện từ trong môi trường (ví dụ động cơ gần đó, lò vi sóng) cũng có thể gây nhiễu. Vì lý do này, một số chuẩn 802.11 mới hơn hoạt động trong dải tần 5 GHz.

- **Lan truyền đa đường (multipath propagation).** Lan truyền đa đường xảy ra khi các phần của sóng điện từ phản xạ khỏi vật thể và mặt đất, đi theo các đường có độ dài khác nhau giữa bên gửi và bên nhận. Điều này làm tín hiệu nhận được tại bên nhận bị mờ. Các vật thể chuyển động giữa bên gửi và bên nhận có thể khiến lan truyền đa đường thay đổi theo thời gian.

Để biết thảo luận chi tiết về đặc tính, mô hình và đo lường kênh vô tuyến, xem [Anderson 1995; Almers 2007]. Thảo luận trên gợi ý rằng lỗi bit sẽ phổ biến hơn trên liên kết vô tuyến so với liên kết có dây. Vì vậy, có lẽ không ngạc nhiên khi các giao thức liên kết vô tuyến (như giao thức 802.11 mà chúng ta sẽ xem xét ở mục sau) không chỉ dùng mã phát hiện lỗi CRC mạnh, mà còn các giao thức truyền dữ liệu đáng tin cậy (reliable-data-transfer) ở mức liên kết để truyền lại các khung dữ liệu (frame) bị hỏng. Sau khi đã xem xét các tổn hại có thể xảy ra trên kênh vô tuyến, ta chuyển sự chú ý sang host nhận tín hiệu vô tuyến. Host này nhận tín hiệu điện từ là sự kết hợp của dạng suy giảm của tín hiệu gốc do bên gửi truyền (suy giảm do suy hao và hiệu ứng lan truyền đa đường ta vừa bàn, cùng các yếu tố khác) và nhiễu nền trong môi trường. **Tỷ số tín hiệu trên nhiễu (signal-to-noise ratio, SNR)** là thước đo tương đối cường độ tín hiệu nhận được (tức thông tin đang được truyền) so với nhiễu này. SNR thường được đo bằng đơn vị decibel (dB), đơn vị mà một số người cho rằng các kỹ sư điện chủ yếu dùng để làm rối các nhà khoa học máy tính. SNR, đo bằng dB, bằng 20 lần tỷ số logarit cơ số 10 của biên độ tín hiệu nhận được trên biên độ nhiễu. Với mục đích ở đây, ta chỉ cần biết SNR càng lớn thì bên nhận càng dễ tách tín hiệu đã truyền khỏi nhiễu nền. Hình 7.3 (điều chỉnh từ [Holland 2001]) cho thấy **tỷ lệ lỗi bit (bit error rate, BER)** — nói đại khái, xác suất một bit được truyền bị nhận sai ở bên nhận — theo SNR đối với ba kỹ thuật điều chế (modulation) khác nhau để mã hóa thông tin truyền trên kênh vô tuyến lý tưởng hóa. Lý thuyết điều chế và mã hóa, cùng với tách tín hiệu và BER, vượt xa phạm vi giáo trình này (xem [Schwartz 1980; Goldsmith 2005] để thảo luận các chủ đề này). Dù vậy, Hình 7.3 minh họa một số đặc tính tầng vật lý quan trọng để hiểu các giao thức truyền thông vô tuyến ở tầng cao hơn:

![Hình 7.3](images/fig_7_3.png)

*Hình 7.3 ♦ Tỷ lệ lỗi bit, tốc độ truyền và SNR*

Nhãn trên hình: SNR (dB); BER; BPSK (1 Mbps); QAM16 (4 Mbps); QAM256 (8 Mbps); 0 | 10 | 20 | 30 | 40.

- Với một sơ đồ điều chế cho trước, SNR càng cao thì BER càng thấp. Vì bên gửi có thể tăng SNR bằng cách tăng công suất phát, bên gửi có thể giảm xác suất một khung dữ liệu bị nhận lỗi bằng cách tăng công suất phát. Tuy nhiên, lưu ý rằng có lẽ ít lợi ích thực tế khi tăng công suất vượt một ngưỡng nhất định, chẳng hạn để giảm BER từ 10<sup>−12</sup> xuống 10<sup>−13</sup>. Còn có những bất lợi khi tăng công suất phát: bên gửi phải tiêu hao nhiều năng lượng hơn (mối quan tâm quan trọng đối với người dùng di động chạy pin), và các lần truyền của bên gửi càng có khả năng gây nhiễu cho lần truyền của bên gửi khác (xem Hình 7.4(b)).

- Với SNR cho trước, kỹ thuật điều chế có tốc độ truyền bit cao hơn (dù lỗi hay không) sẽ có BER cao hơn. Ví dụ, trong Hình 7.3, với SNR 10 dB, điều chế BPSK với tốc độ truyền 1 Mbps có BER nhỏ hơn 10<sup>−7</sup>, trong khi với điều chế QAM16 tốc độ 4 Mbps, BER là 10<sup>−1</sup>, quá cao để dùng thực tế. Tuy nhiên, với SNR 20 dB, QAM16 có tốc độ truyền 4 Mbps và BER 10<sup>−7</sup>, còn BPSK chỉ có tốc độ 1 Mbps và BER thấp đến mức (theo nghĩa đen) «vượt khỏi biểu đồ». Nếu chấp nhận BER 10<sup>−7</sup>, tốc độ truyền cao hơn do QAM16 mang lại sẽ khiến nó trở thành kỹ thuật điều chế ưu tiên trong tình huống này. Những cân nhắc này dẫn tới đặc tính cuối cùng, mô tả tiếp theo.

- Có thể dùng lựa chọn động kỹ thuật điều chế tầng vật lý để thích ứng kỹ thuật điều chế với điều kiện kênh. SNR (và do đó BER) có thể thay đổi do tính di động hoặc do thay đổi môi trường. Điều chế và mã hóa thích ứng (adaptive modulation and coding) được dùng trong WiFi 802.11 và trong mạng dữ liệu tế bào 4G và 5G mà ta sẽ học ở Mục 7.3 và 7.4. Điều này cho phép, ví dụ, chọn kỹ thuật điều chế cung cấp tốc độ truyền cao nhất có thể với ràng buộc về BER, cho đặc tính kênh nhất định.

Tỷ lệ lỗi bit cao hơn và thay đổi theo thời gian không phải là khác biệt duy nhất giữa liên kết có dây và liên kết vô tuyến. Hãy nhớ rằng với liên kết quảng bá có dây, mọi nút đều nhận các lần truyền từ mọi nút khác. Với liên kết vô tuyến, tình huống không đơn giản vậy, như Hình 7.4 cho thấy. Giả sử Trạm A đang truyền tới Trạm B. Giả sử thêm Trạm C đang truyền tới Trạm B. Với cái gọi là **bài toán thiết bị đầu cuối ẩn (hidden terminal problem)**, vật cản vật lý trong môi trường (ví dụ núi hoặc tòa nhà) có thể ngăn A và C nghe thấy lần truyền của nhau, dù các lần truyền của A và C thực sự đang gây nhiễu tại đích B. Điều này được minh họa ở Hình 7.4(a). Kịch bản thứ hai dẫn tới va chạm không phát hiện được tại bên nhận xuất phát từ **fading** (suy giảm) cường độ tín hiệu khi lan truyền qua môi trường vô tuyến. Hình 7.4(b) minh họa trường hợp A và C được đặt sao cho tín hiệu của chúng không đủ mạnh để phát hiện lần truyền của nhau, nhưng vẫn đủ mạnh để gây nhiễu lẫn nhau tại trạm B. Như ta sẽ thấy ở Mục 7.3, bài toán thiết bị đầu cuối ẩn và fading khiến đa truy cập trong mạng vô tuyến phức tạp hơn đáng kể so với mạng có dây.

![Hình 7.4](images/fig_7_4.png)

*Hình 7.4 ♦ Bài toán thiết bị đầu cuối ẩn do vật cản (a) và fading (b)*

Nhãn trên hình: A; B; C; Vị trí (Location) a.; b.; Cường độ tín hiệu (Signal strength); 0.

### 7.2.1 CDMA

Hãy nhớ từ Chương 6 rằng khi các host giao tiếp qua môi trường dùng chung, cần một giao thức để tín hiệu do nhiều bên gửi gửi không gây nhiễu tại các bên nhận. Ở Chương 6, chúng ta đã mô tả ba lớp giao thức truy cập môi trường: phân chia kênh (channel partitioning), truy cập ngẫu nhiên (random access) và lần lượt (taking turns). **CDMA** (code division multiple access — truy cập đa phương phân mã) thuộc họ giao thức phân chia kênh. Nó phổ biến trong công nghệ LAN vô tuyến và tế bào. Vì CDMA quan trọng trong thế giới vô tuyến, chúng ta sẽ xem nhanh CDMA trước khi đi vào các công nghệ truy cập vô tuyến cụ thể ở các mục sau. Trong giao thức CDMA, mỗi bit được gửi được mã hóa bằng cách nhân bit đó với một tín hiệu (mã) thay đổi với tốc độ nhanh hơn nhiều (gọi là tốc độ chip (chipping rate)) so với chuỗi bit dữ liệu gốc. Hình 7.5 cho thấy kịch bản mã hóa/giải mã CDMA đơn giản, lý tưởng hóa. Giả sử tốc độ các bit dữ liệu gốc đến bộ mã hóa CDMA xác định đơn vị thời gian; tức mỗi bit dữ liệu gốc cần truyền đòi hỏi một khe thời gian một bit (one-bit slot time). Gọi $d_i$ là giá trị bit dữ liệu cho khe bit thứ $i$. Vì tiện toán, ta biểu diễn bit dữ liệu có giá trị 0 bằng $-1$. Mỗi khe bit được chia tiếp thành $M$ mini-khe; trong Hình 7.5, $M = 8$, dù thực tế $M$ lớn hơn nhiều. Mã CDMA do bên gửi dùng gồm một dãy $M$ giá trị, $c_m$, $m = 1, \ldots, M$, mỗi giá trị là $+1$ hoặc $-1$. Trong ví dụ ở Hình 7.5, mã CDMA $M$ bit do bên gửi dùng là $(1, 1, 1, -1, 1, -1, -1, -1)$. Để minh họa CDMA hoạt động thế nào, hãy tập trung vào bit dữ liệu thứ $i$, $d_i$. Với mini-khe thứ $m$ trong thời gian truyền bit của $d_i$, đầu ra của bộ mã hóa CDMA, $Z_{i,m}$, là giá trị của $d_i$ nhân với bit thứ $m$ trong mã CDMA được gán, $c_m$:

$$Z_{i,m} = d_i \cdot c_m \tag{7.1}$$

Trong một thế giới đơn giản, không có bên gửi gây nhiễu, bên nhận sẽ nhận các bit đã mã hóa $Z_{i,m}$ và khôi phục bit dữ liệu gốc $d_i$ bằng cách tính:

$$d_i = \frac{1}{M} \sum_{m=1}^{M} Z_{i,m} \cdot c_m \tag{7.2}$$

Bạn đọc có thể muốn đi qua chi tiết ví dụ trong Hình 7.5 để thấy các bit dữ liệu gốc thực sự được khôi phục đúng tại bên nhận bằng Phương trình 7.2.

![Hình 7.5](images/fig_7_5.png)

*Hình 7.5 ♦ Ví dụ CDMA đơn giản: Mã hóa ở bên gửi, giải mã ở bên nhận*

Nhãn trên hình: Bit dữ liệu (Data bits); Mã (Code); Bên gửi (Sender); Đầu ra kênh (Channel output); $Z_{i,m}$; Bên nhận (Receiver); $Z_{i,m} = d_i \cdot c_m$; $\frac{1}{M}\sum_{m=1}^{M} Z_{i,m} \cdot c_m$; Đầu vào nhận được khe thời gian 0 / 1 (Time slot 0 / 1 received input); Đầu ra kênh khe thời gian 0 / 1 (Time slot 0 / 1 channel output); $d_0 = 1$; $d_1 = -1$; Mã 1 (Code 1).

Tuy nhiên, thế giới xa với lý tưởng, và như đã nêu, CDMA phải hoạt động khi có các bên gửi gây nhiễu đang mã hóa và truyền dữ liệu bằng mã được gán khác. Nhưng làm sao bộ thu CDMA có thể khôi phục các bit dữ liệu gốc của một bên gửi khi các bit đó đang bị lẫn với bit do các bên gửi khác truyền? CDMA hoạt động với giả định các tín hiệu bit truyền gây nhiễu là cộng tính. Điều này có nghĩa, ví dụ, nếu ba bên gửi gửi giá trị 1 và bên gửi thứ tư gửi giá trị $-1$ trong cùng mini-khe, thì tín hiệu nhận được ở mọi bên nhận trong mini-khe đó là 2 (vì $1 + 1 + 1 - 1 = 2$). Khi có nhiều bên gửi, bên gửi $s$ tính các lần truyền đã mã hóa $Z^s_{i,m}$ theo đúng cách như ở Phương trình 7.1. Tuy nhiên, giá trị nhận được tại một bên nhận trong mini-khe thứ $m$ của khe bit thứ $i$ giờ là tổng các bit được truyền từ mọi bên gửi $N$ trong mini-khe đó:

$$Z^{*}_{i,m} = \sum_{s=1}^{N} Z^{s}_{i,m}$$

Đáng kinh ngạc, nếu các mã của các bên gửi được chọn cẩn thận, mỗi bên nhận có thể khôi phục dữ liệu do một bên gửi cho trước gửi từ tín hiệu tổng hợp chỉ bằng cách dùng mã của bên gửi đó đúng như ở Phương trình 7.2:

$$d_i = \frac{1}{M} \sum_{m=1}^{M} Z^{*}_{i,m} \cdot c_m \tag{7.3}$$

như minh họa trong Hình 7.6, với ví dụ CDMA hai bên gửi. Mã CDMA $M$ bit do bên gửi phía trên dùng là $(1, 1, 1, -1, 1, -1, -1, -1)$, còn mã CDMA do bên gửi phía dưới dùng là $(1, -1, 1, 1, 1, -1, 1, 1)$. Hình 7.6 minh họa bên nhận khôi phục các bit dữ liệu gốc từ bên gửi phía trên. Lưu ý rằng bên nhận có thể tách dữ liệu từ bên gửi 1 dù có lần truyền gây nhiễu từ bên gửi 2.

![Hình 7.6](images/fig_7_6.png)

*Hình 7.6 ♦ Ví dụ CDMA hai bên gửi: Bên nhận khôi phục dữ liệu từ bên gửi 1*

Nhãn trên hình: Bên gửi 1; Bên gửi 2; Bên nhận; Tín hiệu tổng hợp trên kênh.

Hãy nhớ phép ví von tiệc cocktail từ Chương 6. Giao thức CDMA tương tự việc khách tiệc nói nhiều ngôn ngữ; trong hoàn cảnh đó con người thực sự khá giỏi bám vào cuộc trò chuyện bằng ngôn ngữ mình hiểu, trong khi lọc bỏ các cuộc trò chuyện còn lại. Ta thấy ở đây CDMA là giao thức phân chia kênh vì nó phân vùng không gian mã (codespace) (thay vì thời gian hoặc tần số) và gán cho mỗi nút một phần riêng trong không gian mã đó. Thảo luận về CDMA ở đây tất nhiên chỉ mang tính ngắn gọn; trong thực tế phải giải quyết nhiều vấn đề khó. Thứ nhất, để các bộ thu CDMA có thể tách tín hiệu của một bên gửi cụ thể, các mã CDMA phải được chọn cẩn thận. Thứ hai, thảo luận của chúng ta giả định cường độ tín hiệu nhận được từ các bên gửi khác nhau là như nhau; trên thực tế điều này có thể khó đạt. Có một khối tài liệu đáng kể bàn các vấn đề này và vấn đề khác liên quan CDMA; xem [Pickholtz 1982; Viterbi 1995] để biết chi tiết.