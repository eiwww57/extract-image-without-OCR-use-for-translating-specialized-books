# 2.1 Bài toán tiếp tuyến và vận tốc (The Tangent and Velocity Problems)

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

Trong mục này ta thấy **giới hạn (limit)** xuất hiện khi ta muốn tìm **tiếp tuyến (tangent line)** của một đường cong hoặc **vận tốc (velocity)** của một vật.

## Bài toán tiếp tuyến (The Tangent Problem)

Từ *tangent* bắt nguồn từ tiếng Latin *tangens*, nghĩa là “chạm”. Ta có thể hình dung tiếp tuyến với đường cong như một đường thẳng chạm cong và theo cùng hướng với cong tại điểm tiếp xúc. Làm sao làm ý này chính xác?

Với đường tròn, ta có thể theo Euclid: tiếp tuyến là đường thẳng cắt đường tròn đúng một lần, như *Hình 1*(a). Với đường cong phức tạp hơn, định nghĩa đó không đủ. *Hình 1*(b) cho thấy một đường trông như tiếp tuyến của đường cong \(C\) tại \(P\) nhưng cắt \(C\) hai lần.

![Hình 1](../images/15_21_The_Tangent_and_Velocity_Problems/fig_1.png)

*Hình 1.*

Cụ thể, xét tìm tiếp tuyến của parabol \(y = x^2\) trong ví dụ sau.

**VÍ DỤ 1** Tìm phương trình tiếp tuyến của parabol \(y = x^2\) tại điểm \(P(1, 1)\).

**LỜI GIẢI.** Ta có phương trình tiếp tuyến ngay khi biết độ dốc \(m\). Khó khăn là chỉ biết một điểm \(P\) trên đường thẳng, trong khi cần hai điểm để tính độ dốc. Tuy nhiên, chọn điểm \(Q(x, x^2)\) gần trên parabol (như *Hình 2*) rồi tính độ dốc \(m_{PQ}\) của **đường cát (secant line)** \(PQ\). (Từ Latin *secans*, nghĩa là cắt: đường cắt đường cong nhiều hơn một lần.) Chọn \(x \neq 1\) để \(Q \neq P\). Khi đó

![Hình 2](../images/15_21_The_Tangent_and_Velocity_Problems/fig_2.png)

*Hình 2.*

$$m_{PQ} = \frac{x^2 - 1}{x - 1}$$

Ví dụ, với \(Q(1.5, 2.25)\) ta có \(m_{PQ} = \dfrac{2.25 - 1}{1.5 - 1} = \dfrac{1.25}{0.5} = 2.5\).

Các bảng lề cho thấy giá trị của \(m_{PQ}\) với vài giá trị \(x\) gần \(1\):

| \(x\) | \(m_{PQ}\) | | \(x\) | \(m_{PQ}\) |
| --- | --- | --- | --- | --- |
| 1.5 | 2.5 | | 0.5 | 1.5 |
| 1.1 | 2.1 | | 0.9 | 1.9 |
| 1.01 | 2.01 | | 0.99 | 1.99 |
| 1.001 | 2.001 | | 0.999 | 1.999 |

\(Q\) càng gần \(P\) thì \(x\) càng gần \(1\) và, theo các bảng, \(m_{PQ}\) càng gần \(2\). Điều đó gợi ý độ dốc tiếp tuyến là \(m = 2\). Ta nói độ dốc tiếp tuyến là **giới hạn** của các độ dốc đường cát và viết

$$Q \to P \quad m_{PQ} \to m \qquad \text{hay} \qquad \lim_{x \to 1} \frac{x^2 - 1}{x - 1} = 2$$

Giả sử độ dốc tiếp tuyến đúng là \(2\), dùng dạng điểm–độ dốc [\(y - y_1 = m(x - x_1)\), xem Phụ lục B] để viết phương trình tiếp tuyến qua \((1, 1)\):

$$y - 1 = 2(x - 1) \qquad \text{hay} \qquad y = 2x - 1 \qquad \blacksquare$$

## Mục 2.1 Bài toán tiếp tuyến và vận tốc

*Hình 3* minh họa quá trình giới hạn trong Ví dụ 1. Khi \(Q\) tiến về \(P\) dọc parabol, các đường cát tương ứng quay quanh \(P\) và tiến tới tiếp tuyến \(L\).

![Hình 3](../images/15_21_The_Tangent_and_Velocity_Problems/fig_3.png)

*Hình 3.*

Nhiều hàm trong khoa học không cho bởi phương trình tường minh mà bởi dữ liệu thực nghiệm. Ví dụ sau cho thấy cách ước lượng độ dốc tiếp tuyến đồ thị hàm như vậy.

**VÍ DỤ 2** Tia laser xung hoạt động bằng cách tích điện trên tụ điện rồi xả đột ngột khi bắn. Bảng mô tả điện tích \(Q\) còn lại trên tụ (coulomb) tại thời điểm \(t\) (giây sau khi bắn). Dùng dữ liệu vẽ đồ thị hàm và ước lượng độ dốc tiếp tuyến tại \(t = 0.04\). (Lưu ý: độ dốc tiếp tuyến là dòng điện từ tụ tới laser, đo bằng ampe.)

**LỜI GIẢI.** *Hình 4* vẽ dữ liệu và nối các điểm để phác đồ thị xấp xỉ.

![Hình 4](../images/15_21_The_Tangent_and_Velocity_Problems/fig_4.png)

*Hình 4.*

| \(t\) (giây) | \(Q\) (coulomb) |
| --- | --- |
| 0.02 | 8.187 |
| 0.04 | 6.703 |
| 0.06 | 5.488 |
| 0.08 | 4.493 |
| 0.1 | 3.676 |

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

Với \(P(0.04, 6.703)\) và \(R(0, 10)\) trên đồ thị, độ dốc cát \(PR\) là

$$m_{PR} = \frac{10 - 6.703}{0 - 0.04} = -82.425$$

Bảng bên cho kết quả tương tự với các đường cát khác:

| Điểm thứ hai | \(m\) (ước lượng) |
| --- | --- |
| \((0, 10)\) | \(-82.425\) |
| \((0.02, 8.187)\) | \(-74.200\) |
| \((0.06, 5.488)\) | \(-60.750\) |
| \((0.08, 4.493)\) | \(-55.250\) |
| \((0.1, 3.676)\) | \(-50.450\) |

Từ bảng, ta kỳ vọng độ dốc tiếp tuyến tại \(t = 0.04\) nằm giữa \(-74.20\) và \(-60.75\). Trung bình hai đường cát gần nhất: \(\dfrac{1}{2}(-74.20 - 60.75) = -67.475\), nên ước lượng độ dốc tiếp tuyến khoảng \(-67.5\).

Cách khác: vẽ xấp xỉ tiếp tuyến tại \(P\) và đo cạnh tam giác \(ABC\) như *Hình 5*. Cho ước lượng độ dốc

![Hình 5](../images/15_21_The_Tangent_and_Velocity_Problems/fig_5.png)

*Hình 5.*

$$\frac{|BC|}{|AC|} \approx \frac{8.0 - 5.4}{0.06 - 0.02} = -65.0 \qquad \blacksquare$$

Ý nghĩa vật lý của đáp án Ví dụ 2: dòng điện từ tụ tới laser sau \(0.04\) giây khoảng \(-265\) ampe (dấu phụ thuộc quy ước; độ lớn khoảng \(265\) A).

## Bài toán vận tốc (The Velocity Problem)

Khi lái trong phố, bạn thấy tốc độ trên đồng hồ không giữ lâu — **vận tốc (velocity)** xe không hằng. Ta giả sử xe có vận tốc xác định từng lúc; vậy **vận tốc tức thì (instantaneous velocity)** được định nghĩa thế nào?

**Bài toán vận tốc:** Tìm vận tốc tức thì của vật chuyển động thẳng tại một thời điểm, biết vị trí tại mọi thời điểm.

Ví dụ sau: vận tốc quả bóng rơi tự do. Bốn thế kỷ trước Galileo phát hiện quãng đường rơi tỉ lệ bình phương thời gian (mô hình bỏ sức cản không khí). Nếu quãng đường sau \(t\) giây là \(s(t)\) mét, trên bề mặt Trái Đất:

$$s(t) = 4.9t^2$$

**VÍ DỤ 3** Một quả bóng thả từ tầng quan sát trên Tháp CN Toronto, cách mặt đất \(450\) m. Tìm vận tốc quả bóng sau \(5\) giây.

**LỜI GIẢI.** Khó khăn khi tìm vận tốc tức thì tại \(t = 5\) là chỉ có một khoảnh khắc, không có khoảng thời gian. Ta **xấp xỉ** bằng **vận tốc trung bình (average velocity)** trên khoảng ngắn, ví dụ một phần mười giây từ \(t = 5\) đến \(t = 5.1\):

$$\text{vận tốc trung bình} = \frac{\text{đổi vị trí}}{\text{thời gian trôi qua}} = \frac{s(5.1) - s(5)}{0.1} = \frac{4.9(5.1)^2 - 4.9(5)^2}{0.1} = 49.49 \text{ m/s}$$

| Khoảng thời gian | Vận tốc trung bình (m/s) |
| --- | --- |
| \(5 < t < 5.1\) | 49.49 |
| \(5 < t < 5.05\) | 49.245 |
| \(5 < t < 5.01\) | 49.049 |
| \(5 < t < 5.001\) | 49.0049 |

Khi rút ngắn khoảng, vận tốc trung bình có vẻ tiến sát \(49\) m/s. **Vận tốc tức thì** tại \(t = 5\) là giới hạn của các vận tốc trung bình trên các khoảng ngày càng ngắn bắt đầu tại \(t = 5\). Vậy vận tốc tức thì sau \(5\) giây có vẻ là \(49\) m/s. \(\blacksquare\)

Bạn có thể thấy các phép tính giống phần tìm tiếp tuyến. Có mối liên hệ chặt giữa hai bài toán. Vẽ đồ thị \(s(t)\) (như *Hình 6*), lấy \(P(5, 4.9 \cdot 5^2)\) và \(Q(5 + h, 4.9(5 + h)^2)\). Độ dốc cát \(PQ\) là

![Hình 6](../images/15_21_The_Tangent_and_Velocity_Problems/fig_6.png)

*Hình 6.*

$$m_{PQ} = \frac{4.9(5 + h)^2 - 4.9 \cdot 5^2}{(5 + h) - 5},$$

trùng vận tốc trung bình trên \([5, 5 + h]\). Vậy vận tốc tại \(t = 5\) (giới hạn các vận tốc trung bình khi \(h \to 0\)) bằng độ dốc tiếp tuyến tại \(P\) (giới hạn độ dốc các đường cát).

Ví dụ 1 và 3 cho thấy để giải bài toán tiếp tuyến và vận tốc ta phải tính được giới hạn. Sau khi học cách tính giới hạn trong năm mục tiếp theo, ta quay lại tiếp tuyến và vận tốc ở Mục 2.7.

*Steve Allen / Stockbyte / Getty Images — Tháp CN, Toronto.*

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

## Bài tập 2.1

**1.** Bể chứa \(1000\) lít nước, thoát đáy trong nửa giờ. Bảng cho thể tích \(V\) còn lại (lít) sau \(t\) phút.

(a) Nếu \(P\) là điểm \((15, 250)\) trên đồ thị \(V\), tìm độ dốc các đường cát \(PQ\) khi \(Q\) có \(t = 5,\, 10,\, 20,\, 25,\, 30\).

(b) Ước lượng độ dốc tiếp tuyến tại \(P\) bằng trung bình độ dốc hai đường cát.

(c) Dùng đồ thị \(V\) ước lượng độ dốc tiếp tuyến tại \(P\). (Độ dốc này là **tốc độ thay đổi (rate of change)** — lưu lượng thoát sau \(15\) phút.)

**2.** Học sinh đeo đồng hồ thông minh đếm bước chân trong ngày. Bảng cho số bước ghi được \(t\) phút sau \(3\) giờ chiều ngày đầu đeo.

(a) Tìm độ dốc đường cát ứng với các khoảng \(t\) sau. Các độ dốc biểu diễn điều gì? (i) \([0, 40]\) (ii) \([10, 20]\) (iii) \([20, 30]\)

(b) Ước lượng nhịp đi bộ (bước/phút) lúc \(3{:}20\) chiều bằng trung bình độ dốc hai đường cát.

**3.** Điểm \(P(2, 1)\) thuộc đường cong \(y = \dfrac{1}{1 - x}\).

(a) Nếu \(Q\bigl(x,\, \dfrac{1}{1 - x}\bigr)\), tìm độ dốc cát \(PQ\) (sáu chữ số thập phân) với: (i) \(1.5\) (ii) \(1.9\) (iii) \(1.99\) (iv) \(1.999\) (v) \(2.5\) (vi) \(2.1\) (vii) \(2.01\) (viii) \(2.001\)

(b) Từ (a), đoán độ dốc tiếp tuyến tại \(P(2, 1)\).

(c) Dùng độ dốc (b) để tìm phương trình tiếp tuyến tại \(P(2, 1)\).

**4.** Điểm \(P(0.5, 0)\) thuộc đường cong \(y = \cos x\).

(a) Nếu \(Q(x, \cos x)\), tìm độ dốc cát \(PQ\) (sáu chữ số thập phân) với: (i) \(0\) (ii) \(0.4\) (iii) \(0.49\) (iv) \(0.499\) (v) \(1\) (vi) \(0.6\) (vii) \(0.51\) (viii) \(0.501\)

(b) Từ (a), đoán độ dốc tiếp tuyến tại \(P(0.5, 0)\).

(c) Dùng độ dốc (b) tìm phương trình tiếp tuyến tại \(P(0.5, 0)\).

(d) Phác đồ thị cong, hai đường cát và tiếp tuyến.

**5.** Mặt sàn cầu treo cách mặt sông \(80\) m. Hòn sỏi rơi; độ cao (m) trên mặt nước sau \(t\) giây là \(y = 80 - 4.9t^2\).

(a) Tìm vận tốc trung bình của hòn sỏi trong khoảng bắt đầu \(t = 4\) và kéo dài (i) \(0.1\) s (ii) \(0.05\) s (iii) \(0.01\) s

(b) Ước lượng vận tốc tức thì sau \(4\) giây.

**6.** Ném đá lên trên sao Hỏa với vận tốc \(10\) m/s; độ cao (m) sau \(t\) giây là \(y = 10t - 1.86t^2\).

(a) Vận tốc trung bình trên các khoảng: (i) \([1, 2]\) (ii) \([1, 1.5]\) (iii) \([1, 1.1]\) (iv) \([1, 1.01]\) (v) \([1, 1.001]\)

(b) Ước lượng vận tốc tức thì khi \(t = 1\).

**7.** Bảng cho vị trí người đi mô tô sau khi tăng tốc từ chỗ. (\(t\) giây, \(s\) mét.)

| \(t\) | 0 | 1.5 | 2.5 | 3.5 | 4.5 | 5.5 |
| --- | --- | --- | --- | --- | --- | --- |
| \(s\) | 0 | 6.3 | 14.2 | 24.1 | 38.0 | 53.9 |

(a) Vận tốc trung bình trên: (i) \([2, 4]\) (ii) \([3, 4]\) (iii) \([4, 5]\) (iv) \([4, 6]\)

(b) Dùng đồ thị \(s\) theo \(t\) ước lượng vận tốc tức thì khi \(t = 3\).

**8.** Độ dịch chuyển (cm) của hạt dao động trên đường thẳng: \(s = 2\sin t + 3\cos t\), \(t\) tính bằng giây.

(a) Vận tốc trung bình trên: (i) \([1, 2]\) (ii) \([1, 1.1]\) (iii) \([1, 1.01]\) (iv) \([1, 1.001]\)

(b) Ước lượng vận tốc tức thì khi \(t = 1\).

**9.** Điểm \(P(1, 0)\) thuộc đường cong \(y = \sin\bigl(10\pi/x\bigr)\).

(a) Nếu \(Q\bigl(x,\, \sin(10\pi/x)\bigr)\), tìm độ dốc cát \(PQ\) (bốn chữ số thập phân) với \(x = 2,\, 1.5,\, 1.4,\, 1.3,\, 1.2,\, 1.1,\, 0.5,\, 0.6,\, 0.7,\, 0.8,\, 0.9\). Các độ dốc có hội tụ không?

(b) Giải thích bằng đồ thị vì sao độ dốc cát (a) không gần độ dốc tiếp tuyến tại \(P\).

(c) Chọn đường cát thích hợp để ước lượng độ dốc tiếp tuyến tại \(P\).
