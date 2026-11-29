# 1.4 Hàm mũ (Exponential Functions)

# CHƯƠNG 1    Hàm số và mô hình

**62.** Một máy bay bay với tốc độ 560 km/h ở độ cao hai kilomet và lúc \(t = 0\) bay thẳng qua một trạm radar.

(a) Biểu diễn khoảng cách ngang \(d\) (km) máy bay đã bay như hàm số của \(t\).

(b) Biểu diễn khoảng cách \(s\) giữa máy bay và trạm radar như hàm số của \(d\).

(c) Dùng hàm hợp để biểu diễn \(s\) như hàm số của \(t\).

**63.** **Hàm Heaviside (Heaviside function)** \(H\) định nghĩa bởi
$$H(t) = \begin{cases} 0 & \text{nếu } t < 0 \\ 1 & \text{nếu } t \geqslant 0 \end{cases}$$
Hàm này dùng trong nghiên cứu mạch điện để mô tả dòng điện hoặc điện áp đột ngột khi công tắc bật ngay lập tức.

(a) Phác đồ thị của hàm Heaviside.

(b) Phác đồ thị điện áp \(V(t)\) trong mạch nếu công tắc bật lúc \(t = 0\) và 120 volt được áp ngay lập tức. Viết công thức cho \(V(t)\) theo \(H(t)\).

(c) Phác đồ thị điện áp \(V(t)\) nếu công tắc bật lúc \(t = 5\) giây và 240 volt được áp ngay lập tức. Viết công thức cho \(V(t)\) theo \(H(t)\). (Bắt đầu tại \(t = 5\) tương ứng với một phép tịnh tiến.)

**64.** **Hàm ramp (ramp function)**. Hàm Heaviside ở Bài 63 cũng có thể định nghĩa hàm ramp \(y = ctH(t)\), biểu diễn điện áp hoặc dòng tăng dần trong mạch.

(a) Phác đồ thị hàm ramp \(y = tH(t)\).

(b) Phác đồ thị điện áp \(V(t)\) nếu công tắc bật lúc \(t = 0\) và điện áp tăng dần tới 120 volt trong 60 giây. Viết công thức cho \(V(t)\) theo \(H(t)\) với \(t < 60\).

(c) Phác đồ thị điện áp \(V(t)\) nếu công tắc bật lúc \(t = -7\) giây và điện áp tăng dần tới 100 volt trong 25 giây. Viết công thức cho \(V(t)\) theo \(H(t)\) với \(t < 32\).

**65.** Cho \(f\) và \(g\) là hai hàm tuyến tính với \(f(x) = m_1 x + b_1\) và \(g(x) = m_2 x + b_2\). Hỏi \(f \circ g\) có luôn là hàm tuyến tính không? Nếu có, hệ số góc của đồ thị là bao nhiêu?

**66.** Nếu bạn gửi \(x\) đô-la với lãi suất 4% một năm, lãi kép hằng năm, thì số tiền \(A(x)\) sau một năm là \(A(x) = 1{,}04x\). Tìm \(A \circ A\), \(A \circ A \circ A\), và \(A \circ A \circ A \circ A\). Các hàm hợp này biểu thị điều gì? Tìm công thức cho hợp của \(n\) bản sao của \(A\).

**67.** (a) Nếu \(g(x) = 2x + 1\) và \(h(x) = 4x^2 + 4x + 7\), tìm \(f\) sao cho \(f \circ g = h\). (Nghĩ xem cần thao tác gì lên công thức của \(g\) để được \(h\).)

(b) Nếu \(f(x) = 3x + 5\) và \(h(x) = 3x^2 + 3x + 2\), tìm \(g\) sao cho \(f \circ g = h\).

**68.** Nếu \(f(x) = \sqrt{x + 4}\) và \(h(x) = \sqrt{4x - 1}\), tìm \(g\) sao cho \(g \circ f = h\).

**69.** Giả sử \(g\) là hàm chẵn và đặt \(h = f \circ g\). Hỏi \(h\) có luôn là hàm chẵn không?

**70.** Giả sử \(g\) là hàm lẻ và đặt \(h = f \circ g\). Hỏi \(h\) có luôn là hàm lẻ không? Nếu \(f\) lẻ thì sao? Nếu \(f\) chẵn thì sao?

**71.** Cho \(f(x)\) là hàm với miền \(\mathbb{R}\).

(a) Chứng minh \(E(x) = f(x) + f(-x)\) là hàm chẵn.

(b) Chứng minh \(O(x) = f(x) - f(-x)\) là hàm lẻ.

(c) Chứng minh mọi hàm \(f(x)\) có thể viết thành tổng một hàm chẵn và một hàm lẻ.

(d) Biểu diễn \(f(x) = 2^x + (x - 3)^2\) thành tổng một hàm chẵn và một hàm lẻ.

---

## Hàm mũ (Exponential Functions)

Hàm \(f(x) = 2^x\) gọi là **hàm mũ (exponential function)** vì biến \(x\) là số mũ. Không nhầm với hàm lũy thừa \(t(x) = x^2\), trong đó biến là cơ số.

### Hàm mũ và đồ thị của chúng

Nói chung, hàm mũ có dạng \(f(x) = b^x\) với \(b\) là hằng số dương. Nhắc lại ý nghĩa:

Nếu \(x = n\) là số nguyên dương thì
$$b^n = \underbrace{b \cdot b \cdots b}_{n \text{ thừa số}}.$$

Nếu \(x = 0\) thì \(b^0 = 1\); nếu \(x = -n\) với \(n\) nguyên dương thì \(b^{-n} = \dfrac{1}{b^n}\).

Nếu \(x\) hữu tỉ, \(x = p/q\) với \(p,q\) nguyên và \(q > 0\), thì
$$b^x = b^{p/q} = \sqrt[q]{b^p} = \left(\sqrt[q]{b}\right)^p.$$

Còn \(b^x\) khi \(x\) **vô tỉ** nghĩa là gì? Ví dụ \(2^{\sqrt{3}}\) hay \(5^{\pi}\)?

Ta xem đồ thị \(y = 2^x\) khi \(x\) chỉ hữu tỉ (*Hình 1*). Ta muốn mở rộng miền xác định để gồm cả số vô tỉ. Ở *Hình 1* có các “lỗ” tương ứng giá trị vô tỉ của \(x\); ta muốn lấp các lỗ bằng cách định nghĩa \(f(x) = 2^x\), \(x \in \mathbb{R}\), sao cho \(f\) tăng. Vì \(\sqrt{3}\) thỏa \(1{,}7 < \sqrt{3} < 1{,}8\) nên
$$2^{1{,}7} < 2^{\sqrt{3}} < 2^{1{,}8},$$
và \(2^{1{,}7}\), \(2^{1{,}8}\) đã xác định vì \(1{,}7\), \(1{,}8\) là hữu tỉ. Tương tự, xấp xỉ \(\sqrt{3}\) tốt hơn cho xấp xỉ \(2^{\sqrt{3}}\) tốt hơn:
$$\begin{aligned}
1{,}73 < \sqrt{3} < 1{,}74 &\Rightarrow 2^{1{,}73} < 2^{\sqrt{3}} < 2^{1{,}74} \\
1{,}732 < \sqrt{3} < 1{,}733 &\Rightarrow 2^{1{,}732} < 2^{\sqrt{3}} < 2^{1{,}733} \\
&\vdots
\end{aligned}$$

![Hình 1](../images/12_14_Exponential_Functions/fig_1.png)

*Hình 1.*

Có đúng một số lớn hơn mọi \(2^{1{,}7}\), \(2^{1{,}73}\), \(2^{1{,}732}\), \(\ldots\) và nhỏ hơn mọi \(2^{1{,}8}\), \(2^{1{,}74}\), \(2^{1{,}733}\), \(\ldots\). Ta **định nghĩa** \(2^{\sqrt{3}}\) là số đó. Quy trình xấp xỉ trên cho \(2^{\sqrt{3}} \approx 3{,}321997\) (sáu chữ số thập phân). Tương tự định nghĩa \(2^x\) (hay \(b^x\) nếu \(b > 0\)) với mọi \(x\) vô tỉ. *Hình 2* cho thấy các lỗ ở *Hình 1* đã được lấp đầy để hoàn thành đồ thị \(f(x) = 2^x\), \(x \in \mathbb{R}\).

![Hình 2](../images/12_14_Exponential_Functions/fig_2.png)

*Hình 2.*

Một chứng minh chi tiết có trong J. Marsden và A. Weinstein, *Calculus Unlimited* (Menlo Park, CA: Benjamin/Cummings, 1981).

Ở Phụ lục G ta trình bày cách tiếp cận khác tới hàm mũ và logarit bằng tích phân.

### MỤC 1.4 Hàm mũ

Đồ thị các hàm \(y = b^x\) với các cơ số \(b\) khác nhau cho ở *Hình 3*. Mọi đồ thị đi qua \((0,1)\) vì \(b^0 = 1\) khi \(b \neq 0\). Khi \(b\) lớn hơn, hàm mũ tăng nhanh hơn (với \(x > 0\)).

![Hình 3](../images/12_14_Exponential_Functions/fig_3.png)

*Hình 3.*

Từ *Hình 3*, về cơ bản có ba loại hàm mũ \(y = b^x\): nếu \(0 < b < 1\) thì hàm giảm; nếu \(b = 1\) thì hằng số; nếu \(b > 1\) thì tăng. Ba trường hợp minh họa ở *Hình 4*. Nếu \(b \neq 1\) thì \(y = b^x\) có miền xác định \(\mathbb{R}\) và miền giá trị \((0, \infty)\). Vì \(\left(\dfrac{1}{b}\right)^x = b^{-x}\), đồ thị \(y = \left(\dfrac{1}{b}\right)^x\) là phản xạ của \(y = b^x\) qua trục \(y\).

![Hình 4](../images/12_14_Exponential_Functions/fig_4.png)

*Hình 4.*

*Nếu \(0 < b < 1\), \(b^x \to 0\) khi \(x \to +\infty\); nếu \(b > 1\), \(b^x \to 0\) khi \(x \to -\infty\). Trong cả hai trường hợp trục \(x\) là đường tiệm cận ngang. Sẽ bàn ở Mục 2.6.*

Một lý do quan trọng của hàm mũ là các tính chất sau. Với \(x,y\) hữu tỉ, các luật này đã quen từ đại số sơ cấp; có thể chứng minh chúng đúng với mọi số thực \(x,y\).

**Luật mũ (Laws of Exponents).** Nếu \(a,b\) dương và \(x,y\) là số thực bất kỳ thì

1. \(b^{x+y} = b^x b^y\)
2. \(b^{x-y} = \dfrac{b^x}{b^y}\)
3. \((b^x)^y = b^{xy}\)
4. \((ab)^x = a^x b^x\)

www.StewartCalculus.com — ôn và luyện Luật mũ: *Review of Algebra*. Ôn phản xạ và dịch chuyển đồ thị: Mục 1.3.

### VÍ DỤ 1

Phác đồ thị \(y = 3 - 2^x\) và xác định miền xác định, miền giá trị.

**Lời giải.** Phản xạ đồ thị \(y = 2^x\) (*Hình 2* và *Hình 5(a)*) qua trục \(x\) được \(y = -2^x\) (*Hình 5(b)*). Dịch lên 3 đơn vị được \(y = 3 - 2^x\) (*Hình 5(c)*). Miền xác định là \(\mathbb{R}\), miền giá trị là \((-\infty, 3)\).

![Hình 5](../images/12_14_Exponential_Functions/fig_5.png)

*Hình 5.*

### VÍ DỤ 2

Dùng máy tính vẽ đồ thị so sánh hàm mũ \(f(x) = 2^x\) và hàm lũy thừa \(g(x) = x^2\). Hàm nào tăng nhanh hơn khi \(x\) lớn?

**Lời giải.** *Hình 6* vẽ hai hàm trong cửa sổ \([-2, 6] \times [0, 40]\). Hai đồ thị cắt nhau ba lần, nhưng với \(x > 4\) đồ thị \(f(x) = 2^x\) nằm trên \(g(x) = x^2\). *Hình 7* cho cái nhìn rộng hơn: với \(x\) lớn, \(2^x\) tăng xa nhanh hơn \(x^2\).

![Hình 6](../images/12_14_Exponential_Functions/fig_6.png)

*Hình 6.*

![Hình 7](../images/12_14_Exponential_Functions/fig_7.png)

*Hình 7.*

*Ví dụ 2 cho thấy \(y = 2^x\) tăng nhanh hơn \(y = x^2\). Để thấy \(f(x)=2^x\) tăng nhanh đến mức nào, tưởng tượng một tờ giấy dày 25 micromet, gấp đôi 50 lần: mỗi lần gấp đôi độ dày nhân đôi, nên độ dày cuối là \(2^{50}/2500\) cm — hơn 17 triệu dặm!*

### Ứng dụng của hàm mũ

Hàm mũ xuất hiện rất thường xuyên trong mô hình tự nhiên và xã hội. Ở đây ta nêu sơ bộ cách nó xuất hiện khi mô tả quần thể tăng hoặc tải virus giảm; các chương sau sẽ đi sâu hơn.

Xét quần thể vi khuẩn trong môi trường dinh dưỡng đồng nhất. Lấy mẫu theo khoảng thời gian cho thấy quần thể nhân đôi mỗi giờ. Số vi khuẩn lúc \(t\) (giờ) là \(p(t)\), ban đầu \(p(0) = 1000\):
$$p(1) = 2p(0) = 2 \cdot 1000,\quad p(2) = 2p(1) = 2^2 \cdot 1000,\quad p(3) = 2p(2) = 2^3 \cdot 1000.$$

Theo mẫu trên, nói chung \(p(t) = 2^t \cdot 1000 = (1000)\,2^t\) — bội số hằng số của \(y = 2^t\), thể hiện tăng trưởng nhanh như *Hình 7*. Trong điều kiện lý tưởng (không gian, dinh dưỡng không giới hạn, không bệnh) tăng trưởng mũ là điển hình trong tự nhiên.

### VÍ DỤ 3

*Bảng 1* cho dữ liệu dân số thế giới trong thế kỷ XX; *Hình 8* là biểu đồ phân tán tương ứng. Các điểm gợi ý tăng mũ, nên dùng máy tính vẽ đồ thị (hoặc máy tính) có hồi quy mũ, áp dụng bình phương tối thiểu, được mô hình
$$P(t) = (1{,}43653 \times 10^9)\,(1{,}01395)^t$$
với \(t = 0\) tương ứng năm 1900. *Hình 9* vẽ hàm mũ này cùng dữ liệu gốc; đường cong khớp khá tốt. Giai đoạn tăng chậm tương đối được giải thích bởi hai cuộc chiến tranh thế giới và Đại suy thoái những năm 1930.

![Hình 8](../images/12_14_Exponential_Functions/fig_8.png)

*Hình 8.*

![Hình 9](../images/12_14_Exponential_Functions/fig_9.png)

*Hình 9.*

*Bảng 1. Dân số thế giới*

| \(t\) (năm kể từ 1900) | Dân số \(P\) (triệu) |
| :---: | ---: |
| 0 | 1650 |
| 10 | 1750 |
| 20 | 1860 |
| 30 | 2070 |
| 40 | 2300 |
| 50 | 2560 |
| 60 | 3040 |
| 70 | 3710 |
| 80 | 4450 |
| 90 | 5280 |
| 100 | 6080 |
| 110 | 6870 |

### VÍ DỤ 4

Năm 1995 có bài báo mô tả tác dụng của protease inhibitor ABT-538 lên HIV-1.¹ *Bảng 2* cho tải virus huyết tương \(V(t)\) của bệnh nhân 303, đo bằng bản sao RNA trên mL, \(t\) ngày sau khi bắt đầu điều trị ABT-538. Biểu đồ phân tán ở *Hình 10*. Sự sụt mạnh của tải virus gợi đồ thị \(y = b^x\) ở *Hình 3* và *Hình 4(a)* với \(b < 1\). Mô hình hóa \(V(t)\) bằng hàm mũ. Khớp dữ liệu *Bảng 2* với dạng \(y = a \cdot b^t\) được
$$V = 96{,}39785 \cdot (0{,}818656)^t.$$
*Hình 11* vẽ hàm này cùng các điểm dữ liệu; mô hình khớp khá tốt trong tháng điều trị đầu.

![Hình 10](../images/12_14_Exponential_Functions/fig_10.png)

*Hình 10.*

![Hình 11](../images/12_14_Exponential_Functions/fig_11.png)

*Hình 11.*

*Bảng 2*

| \(t\) (ngày) | \(V(t)\) |
| :---: | ---: |
| 1 | 76,0 |
| 4 | 53,0 |
| 8 | 18,0 |
| 11 | 9,4 |
| 15 | 5,2 |
| 22 | 3,6 |

Ví dụ 3 dùng \(y = a b^t\), \(b > 1\), cho quần thể tăng; Ví dụ 4 dùng \(b < 1\) cho tải virus giảm. Ở Mục 3.8 ta sẽ xem thêm các lượng tăng hoặc giảm mũ, gồm giá trị tài khoản đầu tư với lãi kép và khối lượng phóng xạ còn lại khi vật liệu phân rã.

---

### Số \(e\)

Trong các cơ số có thể của hàm mũ, có một cơ số tiện nhất cho giải tích. Cách đồ thị \(y = b^x\) cắt trục \(y\) ảnh hưởng tới chọn \(b\). *Hình 12* và *Hình 13* cho tiếp tuyến tới \(y = 2^x\) và \(y = 3^x\) tại \((0,1)\). (Tiếp tuyến định nghĩa chính xác ở Mục 2.7; hiện tại có thể coi tiếp tuyến là đường chạm đồ thị đúng một điểm.) Hệ số góc tiếp tuyến tại \((0,1)\): với \(y = 2^x\) khoảng \(m \approx 0{,}7\), với \(y = 3^x\) khoảng \(m \approx 1{,}1\). Như ta sẽ thấy ở Chương 3, một số công thức giải tích đơn giản hơn nhiều nếu chọn \(b\) sao cho hệ số góc tiếp tuyến tới \(y = b^x\) tại \((0,1)\) **đúng bằng 1** (*Hình 14*). Thực ra có số như vậy, ký hiệu \(e\) (Leonhard Euler, 1727, có lẽ từ chữ *exponential*).

![Hình 12](../images/12_14_Exponential_Functions/fig_12.png)

*Hình 12.*

![Hình 13](../images/12_14_Exponential_Functions/fig_13.png)

*Hình 13.*

![Hình 14](../images/12_14_Exponential_Functions/fig_14.png)

*Hình 14.*

Không lạ khi \(e\) nằm giữa 2 và 3, và đồ thị \(y = e^x\) nằm giữa \(y = 2^x\) và \(y = 3^x\) (*Hình 15*). Ở Chương 3, \(e \approx 2{,}71828\) (năm chữ số thập phân). Hàm \(f(x) = e^x\) gọi là **hàm mũ tự nhiên (natural exponential function)**.

![Hình 15](../images/12_14_Exponential_Functions/fig_15.png)

*Hình 15.*

### VÍ DỤ 5

Vẽ \(y = \dfrac{1}{2}e^{-x} - 1\) và nêu miền xác định, miền giá trị.

**Lời giải.** Bắt đầu từ \(y = e^x\) (*Hình 14*, *Hình 16(a)*), phản xạ qua trục \(y\) được \(y = e^{-x}\) (*Hình 16(b)*; tiếp tuyến tại giao trục \(y\) có hệ số góc \(-1\)). Co dọc hệ số \(\dfrac{1}{2}\) được \(y = \dfrac{1}{2}e^{-x}\) (*Hình 16(c)*). Cuối cùng dịch xuống 1 đơn vị (*Hình 16(d)*). Miền xác định \(\mathbb{R}\), miền giá trị \((-1, \infty)\).

![Hình 16](../images/12_14_Exponential_Functions/fig_16.png)

*Hình 16.*

### VÍ DỤ 6

Dùng máy tính vẽ đồ thị tìm các \(x\) sao cho \(e^x > 1\,000\,000\).

**Lời giải.** *Hình 17* vẽ \(y = e^x\) và đường ngang \(y = 1\,000\,000\). Hai đường cắt nhau khi \(x \approx 13{,}8\). Vậy \(e^x > 10^6\) khi \(x > 13{,}8\) — có lẽ đáng ngạc nhiên là \(e^x\) đã vượt một triệu khi \(x\) chỉ khoảng 14.

![Hình 17](../images/12_14_Exponential_Functions/fig_17.png)

*Hình 17.*

---

¹ D. Ho et al., “Rapid Turnover of Plasma Virions and CD4 Lymphocytes in HIV-1 Infection,” *Nature* 373 (1995): 123–126.

## Bài tập 1.4

**1–2.** Dùng Luật mũ viết lại và rút gọn mỗi biểu thức.

**1.** (a) \(2^{6x}\) (b) \((2^3)^6\) (c) \(\sqrt[4]{x^5}\) (d) \(\dfrac{x^3 x^n}{x^{n+1}}\) (e) \([b^3(3b^{-1})]^{-2}\) (f) \(\dfrac{2x^2y^2}{(3x^{-2}y)^2}\)

**2.** (a) \(\sqrt[3]{\dfrac{4}{x^3}}\) (b) \(27^{2y3}\) (c) \(2x^2(3x^5)^2\) (d) \((2x^{-2})^{-3x^{-3}}\) (e) \(\dfrac{3a^{3/2}a^{1/2}}{a^{-1}}\) (f) \(\left(\dfrac{a}{b}\right)^{1/3}\left(\dfrac{ab}{\sqrt[3]{ab}}\right)^3\)

**3.** (a) Viết phương trình định nghĩa hàm mũ với cơ số \(b > 0\).

(b) Miền xác định của hàm này là gì?

(c) Nếu \(b \neq 1\), miền giá trị là gì?

(d) Phác thảo hình dạng chung đồ thị hàm mũ cho: (i) \(b > 1\) (ii) \(b = 1\) (iii) \(0 < b < 1\).

**4.** (a) Số \(e\) được định nghĩa thế nào?

(b) Giá trị xấp xỉ của \(e\)?

(c) Hàm mũ tự nhiên là gì?

**5–8.** Vẽ các hàm cho trên cùng một màn hình. Các đồ thị liên hệ thế nào?

**5.** \(y = 2^x\), \(y = e^x\), \(y = 5^x\), \(y = 20^x\)

**6.** \(y = e^x\), \(y = e^{2x}\), \(y = 8^x\), \(y = 8^{2x}\)

**7.** \(y = 3^x\), \(y = 10^x\), \(y = \left(\dfrac{1}{3}\right)^x\), \(y = \left(\dfrac{1}{10}\right)^x\)

**8.** \(y = 0{,}9^x\), \(y = 0{,}6^x\), \(y = 0{,}3^x\), \(y = 0{,}1^x\)

**9–14.** Phác thảo sơ bộ bằng tay, dùng *Hình 3*, *Hình 15* và các biến đổi Mục 1.3 nếu cần.

**9.** \(g(x) = 3^x + 1\) **10.** \(h(x) = -2\left(\dfrac{1}{2}\right)^x + 3\)

**11.** \(y = 2e^{2x}\) **12.** \(y = 4^{x-1}\)

**13.** \(y = -\dfrac{1}{2} + 2e^{-x}\) **14.** \(y = e^{|x|}\)

**15.** Từ đồ thị \(y = e^x\), viết phương trình đồ thị thu được khi:

(a) dịch xuống 2 đơn vị (b) dịch sang phải 2 đơn vị (c) phản xạ qua trục \(x\)

(d) phản xạ qua trục \(y\) (e) phản xạ qua \(x\) rồi qua \(y\)

**16.** Từ đồ thị \(y = e^x\), tìm phương trình đồ thị thu được khi:

(a) phản xạ qua đường \(y = 4\) (b) phản xạ qua đường \(x = 2\)

**17–18.** Tìm miền xác định.

**17.** (a) \(f(x) = \dfrac{1}{1 - e^x} + \dfrac{1}{1 + e^{1/2x^2}}\) (b) \(f(x) = 1 + \dfrac{1}{1 + e^{\cos x}}\)

**18.** (a) \(g(t) = \sqrt{10 - t^2 - 100}\) (b) \(g(t) = \sin(e^{t^2 - 1})\)

**19–20.** Tìm hàm mũ \(f(x) = C b^x\) có đồ thị như hình.

**19.** Đồ thị đi qua \((-1, 3)\) và \((1, \tfrac{1}{3})\).

**20.** Đồ thị đi qua \((1, 6)\) và \((3, 24)\).

**21.** Nếu \(f(x) = 5^x\), chứng minh \(\dfrac{f(x+h) - f(x)}{h} = 5^x \cdot \dfrac{5^h - 1}{h}\).

**22.** Được mời một công việc một tháng. Bạn chọn cách trả lương nào?

I. Một triệu đô-la vào cuối tháng.

II. Một xu ngày đầu, hai xu ngày hai, bốn xu ngày ba, và nói chung \(2^{n-1}\) xu vào ngày thứ \(n\).

**23.** Đồ thị \(f(x) = x^2\) và \(g(x) = 2^x\) vẽ trên lưới với đơn vị 3 cm. Chứng minh cách gốc 1 m về phía phải, chiều cao đồ thị \(f\) là 15 m còn chiều cao đồ thị \(g\) khoảng 419 km.

**24.** So sánh \(f(x) = x^5\) và \(g(x) = 5^x\) bằng cách vẽ trong vài cửa sổ. Tìm mọi giao điểm chính xác đến một chữ số thập phân. Hàm nào tăng nhanh hơn khi \(x\) lớn?

**25.** So sánh \(f(x) = x^{10}\) và \(g(x) = e^x\). Khi nào đồ thị \(g\) vượt đồ thị \(f\)?

**26.** Dùng đồ thị ước lượng các \(x\) sao cho \(e^x > 1\,000\,000\,000\).

**27.** Một nhà nghiên cứu muốn xác định thời gian nhân đôi quần thể vi khuẩn *Giardia lamblia*. Ông nuôi cấy và đếm mỗi bốn giờ. Dữ liệu trong bảng.

| Thời gian (giờ) | 0 | 4 | 8 | 12 | 16 | 20 | 24 |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số vi khuẩn (CFU/mL) | 37 | 47 | 63 | 78 | 105 | 130 | 173 |

*(Ảnh: Sebastian Kaulitzki / Shutterstock.com — G. lamblia)*

(a) Vẽ biểu đồ phân tán.

(b) Dùng máy tính tìm đường cong mũ \(f(t) = a \cdot b^t\) mô hình hóa quần thể sau \(t\) giờ.

(c) Vẽ mô hình (b) cùng biểu đồ (a). Ước lượng thời gian để số vi khuẩn nhân đôi.

**28.** Bảng cho dân số Hoa Kỳ (triệu người) các năm 1900–2010. Dùng hồi quy mũ mô hình hóa dân số Mỹ từ 1900. Dùng mô hình ước lượng dân số năm 1925 và dự đoán năm 2020.

| Năm | Dân số |
| :---: | ---: |
| 1900 | 76 |
| 1910 | 92 |
| 1920 | 106 |
| 1930 | 123 |
| 1940 | 131 |
| 1950 | 150 |
| 1960 | 179 |
| 1970 | 203 |
| 1980 | 227 |
| 1990 | 250 |
| 2000 | 281 |
| 2010 | 310 |

**29.** Một quần thể vi khuẩn bắt đầu với 500 vi khuẩn và nhân đôi mỗi nửa giờ.

(a) Có bao nhiêu vi khuẩn sau 3 giờ?

(b) Sau \(t\) giờ?

(c) Sau 40 phút?

(d) Vẽ hàm quần thể và ước lượng thời điểm đạt 100 000.

**30.** Quần thể sóc xám được thả vào một vùng 18 năm trước. Sinh học ghi nhận quần thể nhân đôi mỗi sáu năm, hiện có 600 con.

(a) Quần thể ban đầu?

(b) Dân số kỳ vọng \(t\) năm sau khi thả?

(c) Ước lượng quần thể 10 năm nữa.

**31.** Ở Ví dụ 4, tải virus \(V\) là 76,0 bản sao RNA/mL sau một ngày điều trị. Dùng đồ thị \(V\) ở *Hình 11* ước lượng thêm bao lâu để tải virus giảm còn một nửa mức đó.

**32.** Sau khi hấp thụ hoàn toàn, rượu được chuyển hóa. Giả sử nồng độ cồn trong máu (BAC) lúc nửa đêm là \(0{,}14\ \mathrm{g/dL}\). Sau 1,5 giờ BAC bằng một nửa.

(a) Tìm mô hình mũ cho BAC \(t\) giờ sau nửa đêm.

(b) Vẽ BAC và dùng đồ thị xác định khi nào BAC chạm giới hạn pháp lý \(0{,}08\ \mathrm{g/dL}\).

*Nguồn: P. Wilkinson et al., “Pharmacokinetics of Ethanol after Oral Administration in the Fasting State,” *Journal of Pharmacokinetics and Biopharmaceutics* 5 (1977): 207–224.*

**33.** Vẽ \(f(x) = \dfrac{1}{1 - e^{1/x}} + \dfrac{1}{1 + e^{1/x}}\) — \(f\) có vẻ là hàm lẻ. Chứng minh.

**34.** Vẽ một số hàm \(f(x) = \dfrac{1}{1 + ae^{bx}}\), \(a > 0\). Đồ thị thay đổi thế nào khi \(b\) đổi? Khi \(a\) đổi?

**35.** Vẽ một số hàm \(f(x) = a(e^{x/a} + e^{-x/a})\), \(a > 0\). Đồ thị thay đổi thế nào khi \(a\) tăng?
