# 3.1 Đạo hàm của Hàm đa thức và Hàm mũ (Derivatives of Polynomials and Exponential Functions)

Trong mục này, ta sẽ học cách lấy **đạo hàm (derivative)** — tức thực hiện **phép vi phân (differentiation)** — đối với các hàm hằng, hàm lũy thừa, hàm đa thức và **hàm mũ (exponential function)**.

## Hàm hằng (Constant Functions)

Hãy bắt đầu với **hàm số (function)** đơn giản nhất trong mọi hàm số: hàm hằng $f(x) = c$. Đồ thị của hàm số này là đường thẳng nằm ngang $y = c$ có hệ số góc bằng $0$, do đó ta phải có $f'(x) = 0$. (Xem *Hình 1*.)

![Hình 1](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_1.png)

*Hình 1. Đồ thị của $f(x) = c$ là đường thẳng $y = c$, nên $f'(x) = 0$.*

Một chứng minh chặt chẽ từ định nghĩa của đạo hàm cũng rất dễ dàng:
$$f'(x) = \lim_{h \to 0} \dfrac{f(x+h) - f(x)}{h} = \lim_{h \to 0} \dfrac{c - c}{h} = \lim_{h \to 0} 0 = 0$$

Theo ký hiệu Leibniz, ta viết quy tắc này như sau.

**Đạo hàm của Hàm hằng**
$$\dfrac{d}{dx}(c) = 0$$

## Hàm lũy thừa (Power Functions)

Tiếp theo ta xét các hàm số $f(x) = x^n$, trong đó $n$ là một số nguyên dương. Nếu $n = 1$, đồ thị của $f(x) = x$ là đường thẳng $y = x$, có hệ số góc bằng $1$. (Xem *Hình 2*.) Vì vậy
$$\dfrac{d}{dx}(x) = 1 \qquad (1)$$
(Bạn cũng có thể kiểm chứng Phương trình 1 từ định nghĩa của đạo hàm.)

![Hình 2](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_2.png)

*Hình 2. Đồ thị của $f(x) = x$ là đường thẳng $y = x$, nên $f'(x) = 1$.*

Ta đã khảo sát các trường hợp $n = 2$ và $n = 3$. Thực tế, ở Mục 2.8 (Bài tập 19 và 20), ta đã tìm được rằng
$$\dfrac{d}{dx}(x^2) = 2x \qquad \dfrac{d}{dx}(x^3) = 3x^2 \qquad (2)$$

Với $n = 4$, ta tìm đạo hàm của $f(x) = x^4$ như sau:
$$\begin{aligned}
f'(x) &= \lim_{h \to 0} \dfrac{f(x+h) - f(x)}{h} = \lim_{h \to 0} \dfrac{(x+h)^4 - x^4}{h} \\
&= \lim_{h \to 0} \dfrac{x^4 + 4x^3h + 6x^2h^2 + 4xh^3 + h^4 - x^4}{h} \\
&= \lim_{h \to 0} \dfrac{4x^3h + 6x^2h^2 + 4xh^3 + h^4}{h} \\
&= \lim_{h \to 0} (4x^3 + 6x^2h + 4xh^2 + h^3) = 4x^3
\end{aligned}$$
Do đó
$$\dfrac{d}{dx}(x^4) = 4x^3 \qquad (3)$$

So sánh các phương trình trong (1), (2) và (3), ta thấy một quy luật đang dần hiện ra. Có vẻ rất hợp lý khi dự đoán rằng, khi $n$ là một số nguyên dương thì $(d/dx)(x^n) = nx^{n-1}$. Điều này hóa ra là đúng. Ta sẽ chứng minh theo hai cách; cách chứng minh thứ hai sử dụng Định lý Nhị thức (Binomial Theorem).

**Quy tắc Lũy thừa (Power Rule)**
Nếu $n$ là một số nguyên dương, thì
$$\dfrac{d}{dx}(x^n) = nx^{n-1}$$

**CHỨNG MINH THỨ NHẤT.** Công thức
$$x^n - a^n = (x - a)(x^{n-1} + x^{n-2}a + \cdots + xa^{n-2} + a^{n-1})$$
có thể được kiểm chứng đơn giản bằng cách nhân bung vế phải (hoặc bằng cách tính tổng của thừa số thứ hai như một **chuỗi (series)** hình học). Nếu $f(x) = x^n$, ta có thể dùng Phương trình 2.7.5 cho $f'(a)$ và đẳng thức trên để viết:
$$\begin{aligned}
f'(a) &= \lim_{x \to a} \dfrac{f(x) - f(a)}{x - a} = \lim_{x \to a} \dfrac{x^n - a^n}{x - a} \\
&= \lim_{x \to a} (x^{n-1} + x^{n-2}a + \cdots + xa^{n-2} + a^{n-1}) \\
&= a^{n-1} + a^{n-2}a + \cdots + aa^{n-2} + a^{n-1} = na^{n-1}
\end{aligned}$$

**CHỨNG MINH THỨ HAI.**
$$f'(x) = \lim_{h \to 0} \dfrac{f(x+h) - f(x)}{h} = \lim_{h \to 0} \dfrac{(x+h)^n - x^n}{h}$$
Khi tìm đạo hàm của $x^4$, ta phải khai triển $(x+h)^4$. Ở đây ta cần khai triển $(x+h)^n$ và ta sử dụng Định lý Nhị thức để làm điều đó:
$$\begin{aligned}
f'(x) &= \lim_{h \to 0} \dfrac{\left[x^n + nx^{n-1}h + \dfrac{n(n-1)}{2}x^{n-2}h^2 + \cdots + nxh^{n-1} + h^n\right] - x^n}{h} \\
&= \lim_{h \to 0} \dfrac{nx^{n-1}h + \dfrac{n(n-1)}{2}x^{n-2}h^2 + \cdots + nxh^{n-1} + h^n}{h} \\
&= \lim_{h \to 0} \left[nx^{n-1} + \dfrac{n(n-1)}{2}x^{n-2}h + \cdots + nxh^{n-2} + h^{n-1}\right] = nx^{n-1}
\end{aligned}$$
bởi vì mọi số hạng trừ số hạng đầu tiên đều chứa nhân tử $h$ và do đó đều tiến tới $0$. $\blacksquare$

Ta minh họa Quy tắc Lũy thừa bằng nhiều ký hiệu khác nhau trong Ví dụ 1. (Định lý Nhị thức được trình bày ở Trang tham khảo 1.)

### VÍ DỤ 1
(a) Nếu $f(x) = x^6$, thì $f'(x) = 6x^5$.
(b) Nếu $y = x^{1000}$, thì $y' = 1000x^{999}$.
(c) Nếu $y = t^4$, thì $\dfrac{dy}{dt} = 4t^3$.
(d) $\dfrac{d}{dr}(r^3) = 3r^2$. $\blacksquare$

Vậy còn các hàm lũy thừa với số mũ nguyên âm thì sao? Trong Bài tập 69, bạn được yêu cầu kiểm chứng từ định nghĩa của đạo hàm rằng
$$\dfrac{d}{dx}\left(\dfrac{1}{x}\right) = -\dfrac{1}{x^2}$$
Ta có thể viết lại phương trình này thành
$$\dfrac{d}{dx}(x^{-1}) = (-1)x^{-2}$$
và như vậy Quy tắc Lũy thừa đúng khi $n = -1$. Thực tế, ta sẽ chỉ ra trong mục tiếp theo [Bài tập 3.2.66(c)] rằng quy tắc này đúng với mọi số nguyên âm.

Còn nếu số mũ là một phân số thì sao? Trong Ví dụ 2.8.3, ta đã tìm được rằng
$$\dfrac{d}{dx}\sqrt{x} = \dfrac{1}{2\sqrt{x}}$$
có thể viết thành
$$\dfrac{d}{dx}(x^{1/2}) = \dfrac{1}{2}x^{-1/2}$$
Điều này cho thấy Quy tắc Lũy thừa vẫn đúng ngay cả khi số mũ bằng $\frac{1}{2}$. Thực tế, trong Mục 3.6, ta sẽ chứng minh rằng quy tắc này đúng với mọi số mũ thực $n$.

**Quy tắc Lũy thừa (Dạng tổng quát)**
Nếu $n$ là bất kỳ số thực nào, thì
$$\dfrac{d}{dx}(x^n) = nx^{n-1}$$

### VÍ DỤ 2
Tính đạo hàm của:
(a) $f(x) = \dfrac{1}{x^2}$
(b) $y = \sqrt[3]{x^2}$

**Lời giải.** Trong mỗi trường hợp, ta viết lại hàm số dưới dạng một lũy thừa của $x$.
(a) Vì $f(x) = x^{-2}$, ta áp dụng Quy tắc Lũy thừa với $n = -2$:
$$f'(x) = \dfrac{d}{dx}(x^{-2}) = -2x^{-2-1} = -2x^{-3} = -\dfrac{2}{x^3}$$
(b)
$$\dfrac{dy}{dx} = \dfrac{d}{dx}(\sqrt[3]{x^2}) = \dfrac{d}{dx}(x^{2/3}) = \dfrac{2}{3}x^{(2/3)-1} = \dfrac{2}{3}x^{-1/3} \quad \blacksquare$$

*Hình 3* vẽ đồ thị hàm số $y$ trong Ví dụ 2(b) và đạo hàm $y'$ của nó. Lưu ý rằng $y$ không khả vi tại $0$ ($y'$ không xác định tại đó). Cũng quan sát thấy rằng hàm số $y$ là **hàm tăng (increasing function)** khi $y'$ dương và là **hàm giảm (decreasing function)** khi $y'$ âm. Trong Chương 4, ta sẽ chứng minh rằng nói chung, một hàm số tăng khi đạo hàm của nó dương và giảm khi đạo hàm của nó âm.

![Hình 3](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_3.png)

*Hình 3. $y = \sqrt[3]{x^2}$.*

Quy tắc Lũy thừa cho phép ta tìm các **tiếp tuyến (tangent line)** mà không cần dùng đến định nghĩa của đạo hàm. Nó cũng cho phép ta tìm các đường pháp tuyến (normal lines). Đường pháp tuyến của một đường cong $C$ tại điểm $P$ là đường thẳng đi qua $P$ và vuông góc với tiếp tuyến tại $P$. (Trong quang học, Định luật Phản xạ liên quan đến góc giữa tia sáng và đường pháp tuyến của thấu kính.)

### VÍ DỤ 3
Tìm phương trình tiếp tuyến và đường pháp tuyến của đường cong $y = x\sqrt{x}$ tại điểm $(1, 1)$. Minh họa bằng cách vẽ đồ thị của đường cong và các đường thẳng này.

**Lời giải.** Đạo hàm của $f(x) = x\sqrt{x} = x \cdot x^{1/2} = x^{3/2}$ là
$$f'(x) = \dfrac{3}{2}x^{(3/2)-1} = \dfrac{3}{2}x^{1/2} = \dfrac{3}{2}\sqrt{x}$$
Vì vậy hệ số góc của tiếp tuyến tại $(1, 1)$ là $f'(1) = \frac{3}{2}$. Do đó phương trình tiếp tuyến là
$$y - 1 = \dfrac{3}{2}(x - 1) \qquad \text{hay} \qquad y = \dfrac{3}{2}x - \dfrac{1}{2}$$
Đường pháp tuyến vuông góc với tiếp tuyến, nên hệ số góc của nó là số đối nghịch đảo của $\frac{3}{2}$, tức là $-\frac{2}{3}$. Vậy phương trình đường pháp tuyến là
$$y - 1 = -\dfrac{2}{3}(x - 1) \qquad \text{hay} \qquad y = -\dfrac{2}{3}x + \dfrac{5}{3}$$
Ta vẽ đường cong cùng tiếp tuyến và đường pháp tuyến trong *Hình 4*. $\blacksquare$

![Hình 4](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_4.png)

*Hình 4. $y = x\sqrt{x}$.*

---

## Các đạo hàm mới từ các đạo hàm cũ

Khi các hàm số mới được tạo thành từ các hàm số cũ bằng phép cộng, phép trừ hoặc phép nhân với một hằng số, đạo hàm của chúng có thể được tính theo đạo hàm của các hàm số cũ. Cụ thể, công thức sau đây phát biểu rằng đạo hàm của một hằng số nhân với một hàm số bằng hằng số đó nhân với đạo hàm của hàm số.

**Quy tắc Nhân hằng số (The Constant Multiple Rule)**
Nếu $c$ là một hằng số và $f$ là một hàm số khả vi, thì
$$\dfrac{d}{dx}[cf(x)] = c\dfrac{d}{dx}f(x)$$

**CHỨNG MINH.** Đặt $g(x) = cf(x)$. Khi đó
$$\begin{aligned}
g'(x) &= \lim_{h \to 0} \dfrac{g(x+h) - g(x)}{h} = \lim_{h \to 0} \dfrac{cf(x+h) - cf(x)}{h} \\
&= \lim_{h \to 0} c\left[\dfrac{f(x+h) - f(x)}{h}\right] = c\lim_{h \to 0} \dfrac{f(x+h) - f(x)}{h} \qquad \text{(theo Luật Giới hạn 3)} \\
&= cf'(x) \quad \blacksquare
\end{aligned}$$

*Ý nghĩa hình học của Quy tắc Nhân hằng số:* Nhân với $c = 2$ sẽ kéo giãn đồ thị theo phương thẳng đứng lên gấp $2$ lần. Tất cả các độ dâng (rises) đều tăng gấp đôi trong khi độ chạy ngang (runs) giữ nguyên. Do đó các hệ số góc cũng tăng gấp đôi.

### VÍ DỤ 4
(a) $\dfrac{d}{dx}(3x^4) = 3\dfrac{d}{dx}(x^4) = 3(4x^3) = 12x^3$
(b) $\dfrac{d}{dx}(-x) = \dfrac{d}{dx}[(-1)x] = (-1)\dfrac{d}{dx}(x) = -1(1) = -1$. $\blacksquare$

Quy tắc tiếp theo cho ta biết rằng đạo hàm của một tổng (hoặc hiệu) các hàm số bằng tổng (hoặc hiệu) các đạo hàm.

**Quy tắc Tổng và Hiệu (The Sum and Difference Rules)**
Nếu $f$ và $g$ đều khả vi, thì
$$\dfrac{d}{dx}[f(x) + g(x)] = \dfrac{d}{dx}f(x) + \dfrac{d}{dx}g(x)$$
$$\dfrac{d}{dx}[f(x) - g(x)] = \dfrac{d}{dx}f(x) - \dfrac{d}{dx}g(x)$$

**CHỨNG MINH.** Để chứng minh Quy tắc Tổng, ta đặt $F(x) = f(x) + g(x)$. Khi đó
$$\begin{aligned}
F'(x) &= \lim_{h \to 0} \dfrac{F(x+h) - F(x)}{h} \\
&= \lim_{h \to 0} \dfrac{[f(x+h) + g(x+h)] - [f(x) + g(x)]}{h} \\
&= \lim_{h \to 0} \left[\dfrac{f(x+h) - f(x)}{h} + \dfrac{g(x+h) - g(x)}{h}\right] \\
&= \lim_{h \to 0} \dfrac{f(x+h) - f(x)}{h} + \lim_{h \to 0} \dfrac{g(x+h) - g(x)}{h} \qquad \text{(theo Luật Giới hạn 1)} \\
&= f'(x) + g'(x)
\end{aligned}$$
Để chứng minh Quy tắc Hiệu, ta viết $f - g$ thành $f + (-1)g$ rồi áp dụng Quy tắc Tổng và Quy tắc Nhân hằng số. $\blacksquare$

Quy tắc Tổng có thể mở rộng cho tổng của bất kỳ số lượng hàm số nào. Chẳng hạn, áp dụng định lý này hai lần, ta được
$$(f + g + h)' = [(f + g) + h]' = (f + g)' + h' = f' + g' + h'$$

Quy tắc Nhân hằng số, Quy tắc Tổng và Quy tắc Hiệu có thể kết hợp với Quy tắc Lũy thừa để lấy đạo hàm bất kỳ đa thức nào, như ba ví dụ sau minh họa.

### VÍ DỤ 5
$$\begin{aligned}
\dfrac{d}{dx}(x^8 + 12x^5 - 4x^4 + 10x^3 - 6x + 5) &= \dfrac{d}{dx}(x^8) + 12\dfrac{d}{dx}(x^5) - 4\dfrac{d}{dx}(x^4) + 10\dfrac{d}{dx}(x^3) - 6\dfrac{d}{dx}(x) + \dfrac{d}{dx}(5) \\
&= 8x^7 + 12(5x^4) - 4(4x^3) + 10(3x^2) - 6(1) + 0 \\
&= 8x^7 + 60x^4 - 16x^3 + 30x^2 - 6 \quad \blacksquare
\end{aligned}$$

Dùng ký hiệu dấu phẩy, ta có thể viết Quy tắc Tổng và Hiệu thành
$$(f + g)' = f' + g' \qquad (f - g)' = f' - g'$$

### VÍ DỤ 6
Tìm các điểm trên đường cong $y = x^4 - 6x^2 + 4$ nơi tiếp tuyến nằm ngang.

**Lời giải.** Tiếp tuyến nằm ngang xuất hiện tại nơi đạo hàm bằng $0$. Ta có
$$\dfrac{dy}{dx} = \dfrac{d}{dx}(x^4) - 6\dfrac{d}{dx}(x^2) + \dfrac{d}{dx}(4) = 4x^3 - 12x + 0 = 4x(x^2 - 3)$$
Do đó $dy/dx = 0$ nếu $x = 0$ hoặc $x^2 - 3 = 0$, tức là $x = \pm\sqrt{3}$. Vậy đường cong đã cho có tiếp tuyến nằm ngang khi $x = 0$, $\sqrt{3}$ và $-\sqrt{3}$. Các điểm tương ứng là $(0, 4)$, $(\sqrt{3}, -5)$ và $(-\sqrt{3}, -5)$. (Xem *Hình 5*.) $\blacksquare$

![Hình 5](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_5.png)

*Hình 5. Đường cong $y = x^4 - 6x^2 + 4$ và các tiếp tuyến nằm ngang của nó.*

### VÍ DỤ 7
Phương trình chuyển động của một chất điểm là $s = 2t^3 - 5t^2 + 3t + 4$, trong đó $s$ đo bằng centimét và $t$ đo bằng giây. Tìm gia tốc như một hàm theo thời gian. Gia tốc sau $2$ giây là bao nhiêu?

**Lời giải.** Vận tốc và gia tốc là
$$v(t) = \dfrac{ds}{dt} = 6t^2 - 10t + 3$$
$$a(t) = \dfrac{dv}{dt} = 12t - 10$$
Gia tốc sau $2$ giây là $a(2) = 14\text{ cm/s}^2$. $\blacksquare$

---

## Hàm mũ (Exponential Functions)

Hãy thử tính đạo hàm của hàm mũ $f(x) = b^x$ bằng định nghĩa của đạo hàm:
$$\begin{aligned}
f'(x) &= \lim_{h \to 0} \dfrac{f(x+h) - f(x)}{h} = \lim_{h \to 0} \dfrac{b^{x+h} - b^x}{h} \\
&= \lim_{h \to 0} \dfrac{b^x b^h - b^x}{h} = \lim_{h \to 0} \dfrac{b^x(b^h - 1)}{h}
\end{aligned}$$
Thừa số $b^x$ không phụ thuộc vào $h$, nên ta có thể đưa nó ra trước **giới hạn (limit)**:
$$f'(x) = b^x \lim_{h \to 0} \dfrac{b^h - 1}{h}$$
Lưu ý rằng giới hạn này chính là giá trị đạo hàm của $f$ tại $0$, tức là
$$\lim_{h \to 0} \dfrac{b^h - 1}{h} = f'(0)$$
Do đó ta đã chứng minh được rằng nếu hàm mũ $f(x) = b^x$ khả vi tại $0$, thì nó khả vi ở mọi nơi và
$$f'(x) = f'(0) b^x \qquad (4)$$
Phương trình này nói rằng **tốc độ thay đổi (rate of change)** của bất kỳ hàm mũ nào cũng tỉ lệ thuận với chính hàm số đó. (Hệ số góc tỉ lệ thuận với chiều cao.)

Bằng chứng số học cho sự tồn tại của $f'(0)$ được cho trong bảng bên trái đối với các trường hợp $b = 2$ và $b = 3$. (Các giá trị được làm tròn chính xác đến bốn chữ số thập phân.)

| $h$ | $\dfrac{2^h - 1}{h}$ | $\dfrac{3^h - 1}{h}$ |
| :--- | :--- | :--- |
| $0.1$ | $0.71773$ | $1.16123$ |
| $0.01$ | $0.69556$ | $1.10467$ |
| $0.001$ | $0.69339$ | $1.09922$ |
| $0.0001$ | $0.69317$ | $1.09867$ |
| $0.00001$ | $0.69315$ | $1.09862$ |

Có thể chứng minh được rằng các giới hạn này tồn tại và
$$\text{với } b = 2, \quad f'(0) = \lim_{h \to 0} \dfrac{2^h - 1}{h} \approx 0.693$$
$$\text{với } b = 3, \quad f'(0) = \lim_{h \to 0} \dfrac{3^h - 1}{h} \approx 1.099$$
Do đó, từ Phương trình 4 ta có
$$\dfrac{d}{dx}(2^x) \approx (0.693)2^x \qquad \dfrac{d}{dx}(3^x) \approx (1.099)3^x$$

Trong mọi lựa chọn có thể cho cơ số $b$ trong Phương trình 4, công thức vi phân đơn giản nhất xảy ra khi $f'(0) = 1$. Xét các ước lượng của $f'(0)$ với $b = 2$ và $b = 3$, có vẻ hợp lý khi tồn tại một số $b$ nằm giữa $2$ và $3$ mà tại đó $f'(0) = 1$. Theo truyền thống, người ta ký hiệu giá trị này bằng chữ cái $e$. (Thực tế, đó chính là cách ta đã giới thiệu $e$ ở Mục 1.4.) Do đó ta có định nghĩa sau.

**Định nghĩa số $e$**
$e$ là số sao cho
$$\lim_{h \to 0} \dfrac{e^h - 1}{h} = 1$$

Trong Bài tập 1, ta sẽ thấy rằng $e$ nằm giữa $2.7$ và $2.8$. Về sau ta sẽ có thể chứng minh được rằng, chính xác đến năm chữ số thập phân,
$$e \approx 2.71828$$
Về mặt hình học, điều này có nghĩa là trong tất cả các hàm mũ $y = b^x$, hàm số $f(x) = e^x$ là hàm duy nhất có tiếp tuyến tại $(0, 1)$ với hệ số góc $f'(0)$ đúng bằng $1$. (Xem *Hình 6* và *Hình 7*.)

![Hình 6](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_6.png)

*Hình 6.*

![Hình 7](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_7.png)

*Hình 7.*

Nếu ta đặt $b = e$ và do đó $f'(0) = 1$ vào Phương trình 4, nó trở thành công thức vi phân quan trọng sau đây.

**Đạo hàm của Hàm mũ tự nhiên (Natural Exponential Function)**
$$\dfrac{d}{dx}(e^x) = e^x$$

Như vậy **hàm mũ tự nhiên (natural exponential function)** $f(x) = e^x$ có tính chất là đạo hàm của chính nó. Ý nghĩa hình học của sự kiện này là hệ số góc của tiếp tuyến với đường cong $y = e^x$ tại một điểm $(x, e^x)$ bằng đúng tung độ của điểm đó (xem *Hình 7*).

### VÍ DỤ 8
Nếu $f(x) = e^x - x$, hãy tìm $f'$ và $f''$. So sánh đồ thị của $f$ và $f'$.

**Lời giải.** Áp dụng Quy tắc Hiệu, ta có
$$f'(x) = \dfrac{d}{dx}(e^x - x) = \dfrac{d}{dx}(e^x) - \dfrac{d}{dx}(x) = e^x - 1$$
Ở Mục 2.8 ta đã định nghĩa đạo hàm cấp hai là đạo hàm của $f'$, nên
$$f''(x) = \dfrac{d}{dx}(e^x - 1) = \dfrac{d}{dx}(e^x) - \dfrac{d}{dx}(1) = e^x$$
Hàm số $f$ và đạo hàm $f'$ của nó được vẽ đồ thị trong *Hình 8*. Lưu ý rằng $f$ có tiếp tuyến nằm ngang khi $x = 0$; điều này tương ứng với việc $f'(0) = 0$. Cũng lưu ý rằng với $x > 0$, $f'(x)$ dương và $f$ đồng biến. Khi $x < 0$, $f'(x)$ âm và $f$ nghịch biến. $\blacksquare$

![Hình 8](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_8.png)

*Hình 8.*

### VÍ DỤ 9
Tại điểm nào trên đường cong $y = e^x$ thì tiếp tuyến song song với đường thẳng $y = 2x$?

**Lời giải.** Vì $y = e^x$, ta có $y' = e^x$. Gọi hoành độ của điểm cần tìm là $a$. Khi đó hệ số góc của tiếp tuyến tại điểm đó là $e^a$. Tiếp tuyến này sẽ song song với đường thẳng $y = 2x$ nếu nó có cùng hệ số góc, tức là $2$. Cho hai hệ số góc bằng nhau, ta được
$$e^a = 2 \implies a = \ln 2$$
Do đó điểm cần tìm là $(a, e^a) = (\ln 2, 2)$. (Xem *Hình 9*.) $\blacksquare$

![Hình 9](../images/24_31_Derivatives_of_Polynomials_and_Exponential_Fu/fig_9.png)

*Hình 9.*

---

## 3.1 Bài tập

1. (a) Số $e$ được định nghĩa như thế nào?
   (b) Dùng máy tính để ước lượng giá trị của các giới hạn
   $$\lim_{h \to 0} \dfrac{2.7^h - 1}{h} \qquad \text{và} \qquad \lim_{h \to 0} \dfrac{2.8^h - 1}{h}$$
   chính xác đến hai chữ số thập phân. Bạn có thể kết luận gì về giá trị của $e$?

2. (a) Vẽ phác bằng tay đồ thị của hàm số $f(x) = e^x$, đặc biệt chú ý đến cách đồ thị cắt trục $Oy$. Hệ số góc của tiếp tuyến tại điểm đó là bao nhiêu?
   (b) Các hàm số $f(x) = e^x$ và $g(x) = x^e$ thuộc loại hàm gì? So sánh công thức đạo hàm của $f$ và $g$.
   (c) Trong hai hàm số ở câu (b), hàm nào tăng nhanh hơn khi $x$ lớn?

**3–34** Tính đạo hàm của hàm số.

3. $g(x) = 4x + 7$
4. $g(t) = 5t + 4t^2$
5. $f(x) = x^{75} - x + 3$
6. $g(x) = \frac{7}{4}x^2 - 3x + 12$
7. $f(t) = -2e^t$
8. $F(t) = t^3 + e^3$
9. $W(v) = 1.8v^{-3}$
10. $r(z) = z^{-5} - z^{1/2}$
11. $f(x) = x^{3/2} + x^{-3}$
12. $V(t) = t^{-3/5} + t^4$
13. $s(t) = \dfrac{1}{t} + \dfrac{1}{t^2}$
14. $r(t) = \dfrac{a}{t^2} + \dfrac{b}{t^4}$
15. $y = 2x + \sqrt{x}$
16. $h(w) = \sqrt{2}\,w - \sqrt{2}$
17. $g(x) = \sqrt{x} + \sqrt[4]{x}$
18. $W(t) = \sqrt{t} - 2e^t$
19. $f(x) = x^3(x + 3)$
20. $F(t) = (2t - 3)^2$
21. $y = 3e^x + \dfrac{4}{\sqrt[3]{x}}$
22. $S(R) = 4\pi R^2$
23. $f(x) = \dfrac{3x^2 + x}{3}$
24. $y = \dfrac{\sqrt{x} + x}{x^2}$
25. $G(r) = \dfrac{3r^{3/2} + r^{5/2}}{r}$
26. $G(t) = \sqrt{5t} + \dfrac{\sqrt{7}}{t}$
27. $j(x) = x^{2.4} + e^{2.4}$
28. $k(r) = e^r + r^e$
29. $F(z) = \dfrac{A + Bz + Cz^2}{z^2}$
30. $G(q) = (1 + q^{-1})^2$
31. $D(t) = \dfrac{1 + 16t^2}{(4t)^3}$
32. $f(v) = \dfrac{\sqrt[3]{v} - 2ve^v}{v}$
33. $P(w) = \dfrac{2w^2 - w + 4}{\sqrt{w}}$
34. $y = e^{x+1} + 1$

**35–36** Tìm $dy/dx$ và $dy/dt$.

35. $y = tx^2 + t^3x$
36. $y = t\sqrt{x} + x\sqrt{t}$

**37–40** Tìm phương trình tiếp tuyến của đường cong tại điểm đã cho.

37. $y = 2x^3 - x^2 + 2$, $(1, 3)$
38. $y = 2e^x + x$, $(0, 2)$
39. $y = x + \dfrac{2}{x}$, $(2, 3)$
40. $y = \sqrt[4]{x} - x$, $(1, 0)$

**41–42** Tìm phương trình tiếp tuyến và đường pháp tuyến của đường cong tại điểm đã cho.

41. $y = x^4 + 2e^x$, $(0, 2)$
42. $y = x^{3/2}$, $(1, 1)$

**43–44** Tìm phương trình tiếp tuyến của đường cong tại điểm đã cho. Minh họa bằng cách vẽ đồ thị của đường cong và tiếp tuyến trên cùng một màn hình.

43. $y = 3x^2 - x^3$, $(1, 2)$
44. $y = x - \sqrt{x}$, $(1, 0)$

**45–46** Tìm $f'(x)$. So sánh đồ thị của $f$ và $f'$ và dùng chúng để giải thích tại sao câu trả lời của bạn là hợp lý.

45. $f(x) = x^4 - 2x^3 + x^2$
46. $f(x) = x^5 - 2x^3 + x - 1$

47. (a) Vẽ đồ thị hàm số $f(x) = x^4 - 3x^3 - 6x^2 + 7x + 30$ trong khung nhìn $[-3, 5]$ theo $[-10, 50]$.
    (b) Dùng đồ thị ở câu (a) để ước lượng các hệ số góc, vẽ phác bằng tay đồ thị của $f'$. (Xem Ví dụ 2.8.1.)
    (c) Tính $f'(x)$ và dùng biểu thức này để vẽ đồ thị $f'$. So sánh với bản vẽ phác ở câu (b).

48. (a) Vẽ đồ thị hàm số $g(x) = e^x - 3x^2$ trong khung nhìn $[-1, 4]$ theo $[-8, 8]$.
    (b) Dùng đồ thị ở câu (a) để ước lượng các hệ số góc, vẽ phác bằng tay đồ thị của $g'$. (Xem Ví dụ 2.8.1.)
    (c) Tính $g'(x)$ và dùng biểu thức này để vẽ đồ thị $g'$. So sánh với bản vẽ phác ở câu (b).

**49–50** Tìm đạo hàm cấp một và cấp hai của hàm số.

49. $f(x) = 0.001x^5 - 0.02x^3$
50. $G(r) = \sqrt{r} + \sqrt[3]{r}$

**51–52** Tìm đạo hàm cấp một và cấp hai của hàm số. Kiểm tra xem đáp án của bạn có hợp lý không bằng cách so sánh đồ thị của $f$, $f'$ và $f''$.

51. $f(x) = 2x - 5x^{3/4}$
52. $f(x) = e^x - x^3$

53. Phương trình chuyển động của một chất điểm là $s = t^3 - 3t$, trong đó $s$ tính bằng mét và $t$ tính bằng giây. Tìm
    (a) vận tốc và gia tốc như các hàm theo $t$,
    (b) gia tốc sau $2\text{ s}$, và
    (c) gia tốc khi vận tốc bằng $0$.

54. Phương trình chuyển động của một chất điểm là $s = t^4 - 2t^3 + t^2 - t$, trong đó $s$ tính bằng mét và $t$ tính bằng giây.
    (a) Tìm vận tốc và gia tốc như các hàm theo $t$.
    (b) Tìm gia tốc sau $1\text{ s}$.
    (c) Vẽ đồ thị các hàm vị trí, vận tốc và gia tốc trên cùng một màn hình.

55. Các nhà sinh học đã đề xuất một đa thức bậc ba để mô hình hóa chiều dài $L$ của cá đá Alaska (Alaskan rockfish) ở tuổi $A$:
    $$L = 0.0390A^3 - 0.945A^2 + 10.03A + 3.07$$
    trong đó $L$ đo bằng centimét và $A$ đo bằng năm. Tính $\left.\dfrac{dL}{dA}\right|_{A=12}$ và diễn giải kết quả của bạn.

56. Số lượng loài cây $S$ trên một diện tích $A$ cho trước trong một khu bảo tồn rừng được mô hình hóa bằng hàm lũy thừa $S(A) = 0.882A^{0.842}$, trong đó $A$ đo bằng mét vuông. Tìm $S'(100)$ và diễn giải kết quả của bạn.

57. Định luật Boyle phát biểu rằng khi một mẫu khí bị nén ở nhiệt độ không đổi, áp suất $P$ của khí tỉ lệ nghịch với thể tích $V$ của khí.
    (a) Giả sử áp suất của một mẫu không khí chiếm thể tích $0.106\text{ m}^3$ ở $25^\circ\text{C}$ là $50\text{ kPa}$. Hãy viết $V$ như một hàm theo $P$.
    (b) Tính $dV/dP$ khi $P = 50\text{ kPa}$. Ý nghĩa của đạo hàm này là gì? Đơn vị của nó là gì?

58. Lốp ô tô cần được bơm đúng áp suất vì bơm quá căng hoặc quá non có thể làm mòn gai lốp sớm. Dữ liệu trong bảng cho thấy tuổi thọ lốp $L$ (tính bằng nghìn kilômét) đối với một loại lốp nhất định ở các mức áp suất $P$ khác nhau (tính bằng $\text{kPa}$).

    | $P$ | $179$ | $193$ | $214$ | $242$ | $262$ | $290$ | $311$ |
    | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
    | $L$ | $80$ | $106$ | $126$ | $130$ | $119$ | $113$ | $95$ |

    (a) Dùng máy tính hoặc phần mềm máy tính để mô hình hóa tuổi thọ lốp bằng một hàm bậc hai theo áp suất.
    (b) Dùng mô hình để ước lượng $dL/dP$ khi $P = 200$ và khi $P = 300$. Ý nghĩa của đạo hàm này là gì? Đơn vị của nó là gì? Ý nghĩa của dấu của các đạo hàm là gì?

59. Tìm các điểm trên đường cong $y = x^3 + 3x^2 - 9x + 10$ nơi tiếp tuyến nằm ngang.

60. Với giá trị nào của $x$ thì đồ thị hàm số $f(x) = e^x - 2x$ có tiếp tuyến nằm ngang?

61. Chứng tỏ rằng đường cong $y = 2e^x + 3x + 5x^3$ không có tiếp tuyến nào có hệ số góc bằng $2$.

62. Tìm phương trình đường thẳng vừa tiếp xúc với đường cong $y = x^4 + 1$ vừa song song với đường thẳng $32x - y = 15$.

63. Tìm phương trình của hai đường thẳng cùng tiếp xúc với đường cong $y = x^3 - 3x^2 + 3x - 3$ và song song với đường thẳng $3x - y = 15$.

64. Tại điểm nào trên đường cong $y = 1 + 2e^x - 3x$ thì tiếp tuyến song song với đường thẳng $3x - y = 5$? Minh họa bằng cách vẽ đồ thị của đường cong và cả hai đường thẳng.

65. Tìm phương trình đường pháp tuyến của đường cong $y = \sqrt{x}$ song song với đường thẳng $2x + y = 1$.

66. Đường pháp tuyến của parabol $y = x^2 - 1$ tại điểm $(-1, 0)$ cắt parabol tại điểm thứ hai ở đâu? Minh họa bằng một hình vẽ phác.

67. Vẽ một sơ đồ để chỉ ra rằng có hai tiếp tuyến với parabol $y = x^2$ đi qua điểm $(0, -4)$. Tìm tọa độ các tiếp điểm nơi các tiếp tuyến này tiếp xúc với parabol.

68. (a) Tìm phương trình của cả hai đường thẳng đi qua điểm $(2, -3)$ và tiếp xúc với parabol $y = x^2 + x$.
    (b) Chứng tỏ rằng không có đường thẳng nào đi qua điểm $(2, 7)$ mà tiếp xúc với parabol. Sau đó vẽ sơ đồ để thấy lý do tại sao.

69. Dùng định nghĩa của đạo hàm để chứng minh rằng nếu $f(x) = 1/x$, thì $f'(x) = -1/x^2$. (Điều này chứng minh Quy tắc Lũy thừa cho trường hợp $n = -1$.)

70. Tìm đạo hàm cấp $n$ của mỗi hàm số bằng cách tính vài đạo hàm đầu tiên và quan sát quy luật xuất hiện:
    (a) $f(x) = x^n$
    (b) $f(x) = 1/x$

71. Tìm một đa thức bậc hai $P$ sao cho $P(2) = 5$, $P'(2) = 3$, và $P''(2) = 2$.

72. Phương trình $y'' + y' - 2y = x^2$ được gọi là một **phương trình vi phân (differential equation)** vì nó chứa một hàm số chưa biết $y$ và các đạo hàm $y'$, $y''$ của nó. Tìm các hằng số $A$, $B$ và $C$ sao cho hàm số $y = Ax^2 + Bx + C$ thỏa mãn phương trình này. (Phương trình vi phân sẽ được học chi tiết ở Chương 9.)

73. Tìm một hàm bậc ba $y = ax^3 + bx^2 + cx + d$ có đồ thị có các tiếp tuyến nằm ngang tại các điểm $(-2, 6)$ và $(2, 0)$.

74. Tìm một parabol có phương trình $y = ax^2 + bx + c$ có hệ số góc bằng $4$ tại $x = 1$, hệ số góc bằng $-8$ tại $x = -1$, và đi qua điểm $(2, 15)$.

75. Cho
    $$f(x) = \begin{cases} x^2 + 1 & \text{nếu } x < 1 \\ x + 1 & \text{nếu } x \ge 1 \end{cases}$$
    Hàm $f$ có khả vi tại $1$ không? Vẽ phác đồ thị của $f$ và $f'$.

76. Hàm số $g$ sau đây khả vi tại những số nào?
    $$g(x) = \begin{cases} 2x & \text{nếu } x \le 0 \\ 2x - x^2 & \text{nếu } 0 < x < 2 \\ 2 - x & \text{nếu } x \ge 2 \end{cases}$$
    Hãy viết công thức cho $g'$ và vẽ phác đồ thị của $g$ và $g'$.

77. (a) Hàm số $f(x) = |x^2 - 9|$ khả vi với những giá trị nào của $x$? Tìm công thức cho $f'$.
    (b) Vẽ phác đồ thị của $f$ và $f'$.

78. Hàm số $h(x) = |x - 1| + |x + 2|$ khả vi ở đâu? Viết công thức cho $h'$ và vẽ phác đồ thị của $h$ và $h'$.

79. Tìm parabol có phương trình $y = ax^2 + bx$ có tiếp tuyến tại $(1, 1)$ mang phương trình $y = 3x - 2$.

80. Giả sử đường cong $y = x^4 + ax^3 + bx^2 + cx + d$ có tiếp tuyến khi $x = 0$ mang phương trình $y = 2x + 1$ và tiếp tuyến khi $x = 1$ mang phương trình $y = 2 - 3x$. Tìm các giá trị của $a$, $b$, $c$ và $d$.

81. Với những giá trị nào của $a$ và $b$ thì đường thẳng $2x + y = b$ tiếp xúc với parabol $y = ax^2$ khi $x = 2$?

82. Tìm giá trị của $c$ sao cho đường thẳng $y = \frac{3}{2}x + 6$ tiếp xúc với đường cong $y = c\sqrt{x}$.

83. Giá trị của $c$ là bao nhiêu để đường thẳng $y = 2x + 3$ tiếp xúc với parabol $y = cx^2$?

84. Đồ thị của bất kỳ hàm bậc hai $f(x) = ax^2 + bx + c$ nào cũng là một parabol. Chứng minh rằng trung bình cộng hệ số góc của các tiếp tuyến với parabol tại hai đầu mút của bất kỳ đoạn $[p, q]$ nào cũng bằng hệ số góc của tiếp tuyến tại trung điểm của đoạn đó.

85. Cho
    $$f(x) = \begin{cases} x^2 & \text{nếu } x \le 2 \\ mx + b & \text{nếu } x > 2 \end{cases}$$
    Tìm các giá trị của $m$ và $b$ để $f$ khả vi ở mọi nơi.

86. Tìm các số $a$ và $b$ sao cho hàm số $g$ sau đây khả vi tại $1$:
    $$g(x) = \begin{cases} ax^3 - 3x & \text{nếu } x \le 1 \\ bx^2 + 2 & \text{nếu } x > 1 \end{cases}$$

87. Tính $\lim_{x \to 1} \dfrac{x^{1000} - 1}{x - 1}$.

88. Một tiếp tuyến được vẽ tới hyperbol $xy = c$ tại một điểm $P$ như minh họa trong hình vẽ.
    (a) Chứng tỏ rằng trung điểm của đoạn thẳng bị cắt từ tiếp tuyến này bởi các trục tọa độ chính là $P$.
    (b) Chứng tỏ rằng tam giác tạo bởi tiếp tuyến và các trục tọa độ luôn có cùng diện tích, bất kể $P$ nằm ở đâu trên hyperbol.

89. Vẽ một sơ đồ chỉ ra hai đường thẳng vuông góc cắt nhau trên trục $Oy$ và đều tiếp xúc với parabol $y = x^2$. Hai đường thẳng này cắt nhau ở đâu?

90. Vẽ phác hai parabol $y = x^2$ và $y = x^2 - 2x + 2$. Bạn có nghĩ rằng tồn tại một đường thẳng tiếp xúc với cả hai đường cong không? Nếu có, tìm phương trình của nó. Nếu không, giải thích vì sao.

91. Nếu $c > \frac{1}{2}$, có bao nhiêu đường thẳng đi qua điểm $(0, c)$ là đường pháp tuyến của parabol $y = x^2$? Còn nếu $c \le \frac{1}{2}$ thì sao?

---

### ĐỒ ÁN ỨNG DỤNG: THIẾT KẾ TÀU LƯỢN SIÊU TỐC TỐT HƠN

Giả sử bạn được giao thiết kế đoạn lên dốc và xuống dốc đầu tiên cho một tàu lượn siêu tốc mới. Qua nghiên cứu ảnh chụp những tàu lượn yêu thích, bạn quyết định chọn độ dốc đoạn lên là $0.8$ và độ dốc đoạn xuống là $-1.6$. Bạn quyết định nối hai đoạn thẳng $y = L_1(x)$ và $y = L_2(x)$ này bằng một phần của parabol $y = f(x) = ax^2 + bx + c$, trong đó $x$ và $f(x)$ được đo bằng mét. Để đường ray mượt mà, không có sự thay đổi hướng đột ngột, bạn muốn các đoạn thẳng $L_1$ và $L_2$ tiếp xúc với parabol tại các điểm chuyển tiếp $P$ và $Q$. (Xem hình vẽ.) Để đơn giản hóa các phương trình, bạn chọn gốc tọa độ tại $P$.

1. (a) Giả sử khoảng cách theo phương ngang giữa $P$ và $Q$ là $30\text{ m}$. Hãy viết các phương trình theo $a$, $b$ và $c$ để đảm bảo đường ray mượt tại các điểm chuyển tiếp.
   (b) Giải hệ phương trình ở câu (a) để tìm $a$, $b$, $c$ nhằm xác định công thức của $f(x)$.
   (c) Vẽ đồ thị $L_1$, $f$ và $L_2$ để kiểm chứng bằng đồ thị rằng các đoạn chuyển tiếp là mượt.
   (d) Tìm độ chênh lệch độ cao giữa $P$ và $Q$.

2. Lời giải ở Bài toán 1 có vẻ mượt về hình dạng, nhưng khi đi có thể không cho cảm giác êm vì **hàm từng khúc (piecewise function)** [gồm $L_1(x)$ với $x \le 0$, $f(x)$ với $0 < x < 30$, và $L_2(x)$ với $x \ge 30$] không có đạo hàm cấp hai liên tục. Vì vậy bạn quyết định cải tiến thiết kế bằng cách chỉ dùng hàm bậc hai $q(x) = ax^2 + bx + c$ trên khoảng $3 \le x \le 27$ và nối nó với các hàm tuyến tính bằng hai hàm bậc ba:
   $$g(x) = kx^3 + lx^2 + mx + n \qquad 0 \le x < 3$$
   $$h(x) = px^3 + qx^2 + rx + s \qquad 27 < x \le 30$$
   (a) Viết một hệ phương trình gồm $11$ ẩn số để đảm bảo các hàm số cùng đạo hàm cấp một và cấp hai của chúng khớp nhau tại các điểm chuyển tiếp.
   (b) Giải hệ phương trình ở câu (a) để tìm công thức cho $q(x)$, $g(x)$ và $h(x)$.
   (c) Vẽ đồ thị $L_1$, $g$, $q$, $h$ và $L_2$, rồi so sánh với đồ thị ở Bài toán 1(c).
