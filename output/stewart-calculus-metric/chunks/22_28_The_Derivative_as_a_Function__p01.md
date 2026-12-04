# 2.8 Đạo hàm như một hàm số (The Derivative as a Function)

## Hàm đạo hàm (The Derivative Function)

Trong mục trước, chúng ta đã xét **đạo hàm (derivative)** của một **hàm số (function)** $f$ tại một số cố định $a$:
$$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h} \qquad (1)$$

Bây giờ ta thay đổi góc nhìn và cho số $a$ biến thiên. Nếu thay $a$ trong Phương trình (1) bằng một biến $x$, ta thu được
$$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h} \qquad (2)$$

Với mọi số $x$ mà **giới hạn (limit)** này tồn tại, ta gán cho $x$ giá trị là số $f'(x)$. Nhờ đó, ta có thể xem $f'$ như một hàm số mới, được gọi là đạo hàm của $f$ và được xác định bởi Phương trình (2). Ta biết rằng giá trị của $f'$ tại $x$, tức $f'(x)$, có thể được diễn giải về mặt hình học là hệ số góc của **tiếp tuyến (tangent line)** với đồ thị của $f$ tại điểm $(x, f(x))$.

Hàm số $f'$ được gọi là đạo hàm (derivative) của $f$ vì nó được “suy ra” (derived) từ $f$ thông qua phép lấy giới hạn trong Phương trình (2). **Miền xác định (domain)** của $f'$ là tập hợp $\{x \mid f'(x) \text{ tồn tại}\}$ và có thể nhỏ hơn miền xác định của $f$.

### VÍ DỤ 1

Đồ thị của hàm số $f$ được cho trong *Hình 1*. Hãy dùng đồ thị này để phác họa đồ thị của đạo hàm $f'$.

![Hình 1](../images/22_28_The_Derivative_as_a_Function/fig_1.png)

*Hình 1.*

**Lời giải.** Ta có thể ước lượng giá trị của đạo hàm tại bất kỳ giá trị $x$ nào bằng cách vẽ tiếp tuyến tại điểm $(x, f(x))$ và ước lượng hệ số góc của nó. Chẳng hạn, với $x = 3$, ta vẽ một tiếp tuyến tại $P$ trong *Hình 2* và ước lượng hệ số góc của nó vào khoảng $-\frac{2}{3}$. (Chúng ta đã vẽ một tam giác để hỗ trợ ước lượng hệ số góc.) Do đó $f'(3) \approx -\frac{2}{3} \approx -0.67$ và điều này cho phép ta chấm điểm $P'(3, -0.67)$ trên đồ thị của $f'$ nằm ngay phía dưới $P$. (Hệ số góc của đồ thị $f$ trở thành tung độ $y$ trên đồ thị $f'$.)

![Hình 2](../images/22_28_The_Derivative_as_a_Function/fig_2.png)

*Hình 2.*

Hệ số góc của tiếp tuyến được vẽ tại $A$ có vẻ vào khoảng $-1$, nên ta chấm điểm $A'$ có tung độ $y = -1$ trên đồ thị của $f'$ (nằm ngay phía dưới $A$). Các tiếp tuyến tại $B$ và $D$ nằm ngang, nên đạo hàm bằng $0$ tại đó và đồ thị của $f'$ cắt trục $x$ (nơi $y = 0$) tại các điểm $B'$ và $D'$, nằm ngay phía dưới $B$ và $D$. Giữa $B$ và $D$, đồ thị của $f$ dốc nhất tại $C$ và tiếp tuyến tại đó có vẻ có hệ số góc bằng $1$, vì vậy giá trị lớn nhất của $f'(x)$ giữa $B'$ và $D'$ là $1$ (tại $C'$). Lưu ý rằng giữa $B$ và $D$ các tiếp tuyến có hệ số góc dương, nên $f'(x)$ dương tại đó (đồ thị của $f'$ nằm phía trên trục $x$). Nhưng ở bên phải của $D$, các tiếp tuyến có hệ số góc âm, nên $f'(x)$ âm tại đó (đồ thị của $f'$ nằm phía dưới trục $x$). $\blacksquare$

### VÍ DỤ 2

(a) Nếu $f(x) = x^3 - x$, hãy tìm công thức cho $f'(x)$.

(b) Minh họa công thức này bằng cách so sánh đồ thị của $f$ và $f'$.

**Lời giải.** (a) Khi sử dụng Phương trình (2) để tính đạo hàm, ta phải nhớ rằng biến lấy giới hạn là $h$ và $x$ tạm thời được xem như một hằng số trong suốt quá trình tính giới hạn.
$$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h} = \lim_{h \to 0} \frac{[(x + h)^3 - (x + h)] - [x^3 - x]}{h}$$
$$= \lim_{h \to 0} \frac{x^3 + 3x^2h + 3xh^2 + h^3 - x - h - x^3 + x}{h}$$
$$= \lim_{h \to 0} \frac{3x^2h + 3xh^2 + h^3 - h}{h}$$
$$= \lim_{h \to 0} (3x^2 + 3xh + h^2 - 1) = 3x^2 - 1$$

(b) Ta dùng máy tính vẽ đồ thị $f$ và $f'$ trong *Hình 3*. Lưu ý rằng $f'(x) = 0$ khi $f$ có các tiếp tuyến nằm ngang và $f'(x)$ dương khi các tiếp tuyến có hệ số góc dương. Vì vậy các đồ thị này đóng vai trò kiểm chứng cho kết quả của ta ở phần (a). $\blacksquare$

![Hình 3](../images/22_28_The_Derivative_as_a_Function/fig_3.png)

*Hình 3.*

### VÍ DỤ 3

Nếu $f(x) = \sqrt{x}$, hãy tìm đạo hàm của $f$. Nêu miền xác định của $f'$.

**Lời giải.**
$$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h} = \lim_{h \to 0} \frac{\sqrt{x + h} - \sqrt{x}}{h}$$
$$= \lim_{h \to 0} \left(\frac{\sqrt{x + h} - \sqrt{x}}{h} \cdot \frac{\sqrt{x + h} + \sqrt{x}}{\sqrt{x + h} + \sqrt{x}}\right) \qquad \text{(Trục căn thức ở tử số.)}$$
$$= \lim_{h \to 0} \frac{(x + h) - x}{h(\sqrt{x + h} + \sqrt{x})} = \lim_{h \to 0} \frac{h}{h(\sqrt{x + h} + \sqrt{x})}$$
$$= \lim_{h \to 0} \frac{1}{\sqrt{x + h} + \sqrt{x}} = \frac{1}{\sqrt{x} + \sqrt{x}} = \frac{1}{2\sqrt{x}}$$

Ta thấy rằng $f'(x)$ tồn tại nếu $x > 0$, nên miền xác định của $f'$ là $(0, \infty)$. Miền này nhỏ hơn một chút so với miền xác định của $f$, vốn là $[0, \infty)$. $\blacksquare$

Hãy kiểm tra xem kết quả của Ví dụ 3 có hợp lý không bằng cách quan sát đồ thị của $f$ và $f'$ trong *Hình 4*. Khi $x$ gần $0$, $\sqrt{x}$ cũng gần $0$, do đó $f'(x) = 1/(2\sqrt{x})$ rất lớn và điều này tương ứng với các tiếp tuyến dốc gần điểm $(0, 0)$ trong *Hình 4*(a) và các giá trị lớn của $f'(x)$ ngay bên phải điểm $0$ trong *Hình 4*(b). Khi $x$ lớn, $f'(x)$ rất nhỏ và điều này tương ứng với các tiếp tuyến thoải hơn ở phía cực phải của đồ thị $f$ và **đường tiệm cận ngang (horizontal asymptote)** của đồ thị $f'$.

![Hình 4](../images/22_28_The_Derivative_as_a_Function/fig_4.png)

*Hình 4.*

### VÍ DỤ 4

Tìm $f'$ nếu $f(x) = \dfrac{1 - x}{2 + x}$.

> **Nhắc lại đại số:** $\dfrac{a}{b} - \dfrac{c}{d} = \dfrac{ad - bc}{bd}$

**Lời giải.**
$$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h} = \lim_{h \to 0} \frac{\dfrac{1 - (x + h)}{2 + (x + h)} - \dfrac{1 - x}{2 + x}}{h}$$
$$= \lim_{h \to 0} \frac{(1 - x - h)(2 + x) - (1 - x)(2 + x + h)}{h(2 + x + h)(2 + x)}$$
$$= \lim_{h \to 0} \frac{(2 - x - 2h - x^2 - xh) - (2 - x + h - x^2 - xh)}{h(2 + x + h)(2 + x)}$$
$$= \lim_{h \to 0} \frac{-3h}{h(2 + x + h)(2 + x)} = \lim_{h \to 0} \frac{-3}{(2 + x + h)(2 + x)} = -\frac{3}{(2 + x)^2} \qquad \blacksquare$$

## Các ký hiệu khác (Other Notations)

Nếu ta sử dụng ký hiệu truyền thống $y = f(x)$ để chỉ ra rằng **biến độc lập (independent variable)** là $x$ và **biến phụ thuộc (dependent variable)** là $y$, thì một số ký hiệu thay thế phổ biến cho đạo hàm là như sau:
$$f'(x) = y' = \frac{dy}{dx} = \frac{df}{dx} = \frac{d}{dx} f(x) = Df(x) = D_x f(x)$$

Các ký hiệu $D$ và $\dfrac{d}{dx}$ được gọi là **toán tử vi phân (differentiation operators)** vì chúng biểu thị phép toán **vi phân (differentiation)**, tức là quá trình tính đạo hàm.

Ký hiệu $\dfrac{dy}{dx}$, do Leibniz đưa ra, không nên được xem như một tỷ số (tạm thời là vậy); nó đơn giản chỉ là một ký hiệu đồng nghĩa với $f'(x)$. Dẫu vậy, đây là một ký hiệu rất hữu ích và gợi ý tốt, đặc biệt khi dùng kết hợp với ký hiệu số gia. Tham chiếu lại Phương trình 2.7.6, ta có thể viết lại định nghĩa đạo hàm theo ký hiệu Leibniz dưới dạng
$$\frac{dy}{dx} = \lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x}$$

Nếu muốn biểu thị giá trị của đạo hàm $\dfrac{dy}{dx}$ theo ký hiệu Leibniz tại một số cụ thể $a$, ta sử dụng ký hiệu
$$\left.\frac{dy}{dx}\right|_{x = a} \qquad \text{hoặc} \qquad \frac{dy}{dx}\Big]_{x = a}$$
vốn đồng nghĩa với $f'(a)$. Dấu gạch đứng có nghĩa là “tính giá trị tại”.

> **Leibniz**
>
> Gottfried Wilhelm Leibniz sinh tại Leipzig vào năm 1646 và theo học luật, thần học, triết học và toán học tại trường đại học ở đó, tốt nghiệp cử nhân ở tuổi 17. Sau khi nhận bằng tiến sĩ luật ở tuổi 20, Leibniz bước vào ngành ngoại giao và dành phần lớn cuộc đời đi lại giữa các thủ đô châu Âu trong các sứ mệnh chính trị. Đặc biệt, ông đã nỗ lực ngăn chặn mối đe dọa quân sự của Pháp đối với Đức và tìm cách hòa giải giữa Giáo hội Công giáo và Tin Lành. Việc nghiên cứu toán học nghiêm túc của ông chỉ thực sự bắt đầu vào năm 1672 khi ông đang trong một sứ mệnh ngoại giao ở Paris. Tại đó, ông đã chế tạo một chiếc máy tính cơ học và gặp gỡ các nhà khoa học, như Huygens, những người đã hướng sự chú ý của ông tới những phát triển mới nhất trong toán học và khoa học. Leibniz tìm cách phát triển một hệ thống logic ký hiệu và hệ thống ký hiệu học nhằm đơn giản hóa lập luận logic. Cụ thể, phiên bản **giải tích (calculus)** mà ông công bố vào năm 1684 đã thiết lập nên hệ thống ký hiệu và các quy tắc tìm đạo hàm mà chúng ta sử dụng ngày nay. Đáng tiếc là một cuộc tranh chấp quyền ưu tiên gay gắt đã nổ ra vào thập niên 1690 giữa những người ủng hộ Newton và những người ủng hộ Leibniz về việc ai là người phát minh ra giải tích trước. Leibniz thậm chí còn bị các thành viên của Hội Hoàng gia Anh cáo buộc đạo văn. Sự thật là mỗi người đã phát minh ra giải tích một cách độc lập. Newton đi đến phiên bản giải tích của mình trước nhưng vì e ngại tranh cãi nên đã không công bố ngay lập tức. Vì thế, công trình giải tích năm 1684 của Leibniz là công trình đầu tiên được xuất bản.
>
> *Chú thích nguồn lịch sử trong bản gốc:*
> 2. Howard Eves, *An Introduction to the History of Mathematics*, 6th ed. (New York: Saunders, 1990), pp. 391, 395.
> 3. Morris Kline, *Mathematical Thought from Ancient to Modern Times* (New York: Oxford University Press, 1972), pp. 344, 346.
> 4. Uta Merzbach and Carl Boyer, *A History of Mathematics*, 3rd ed. (Hoboken, NJ: Wiley, 2011), pp. 323, 356.

### Định nghĩa

Một hàm số $f$ được gọi là **khả vi (differentiable)** tại $a$ nếu $f'(a)$ tồn tại. Hàm số đó khả vi trên một khoảng mở $(a, b)$ [hoặc $(a, \infty)$ hoặc $(-\infty, a)$ hoặc $(-\infty, \infty)$] nếu nó khả vi tại mọi số trong khoảng đó.

### VÍ DỤ 5

Hàm số $f(x) = |x|$ khả vi ở đâu?

**Lời giải.** Nếu $x > 0$, thì $|x| = x$ và ta có thể chọn $h$ đủ nhỏ sao cho $x + h > 0$ và do đó $|x + h| = x + h$. Vì vậy, với $x > 0$, ta có
$$f'(x) = \lim_{h \to 0} \frac{|x + h| - |x|}{h} = \lim_{h \to 0} \frac{(x + h) - x}{h} = \lim_{h \to 0} \frac{h}{h} = \lim_{h \to 0} 1 = 1$$
và do đó $f$ khả vi với mọi $x > 0$.

Tương tự, với $x < 0$ ta có $|x| = -x$ và có thể chọn $h$ đủ nhỏ sao cho $x + h < 0$ và do đó $|x + h| = -(x + h)$. Vì vậy, với $x < 0$,
$$f'(x) = \lim_{h \to 0} \frac{|x + h| - |x|}{h} = \lim_{h \to 0} \frac{-(x + h) - (-x)}{h} = \lim_{h \to 0} \frac{-h}{h} = \lim_{h \to 0} (-1) = -1$$
và do đó $f$ khả vi với mọi $x < 0$.

Với $x = 0$, ta phải khảo sát
$$f'(0) = \lim_{h \to 0} \frac{f(0 + h) - f(0)}{h} = \lim_{h \to 0} \frac{|0 + h| - |0|}{h} = \lim_{h \to 0} \frac{|h|}{h} \qquad \text{(nếu tồn tại)}$$

Hãy tính riêng giới hạn bên trái và giới hạn bên phải:
$$\lim_{h \to 0^+} \frac{|h|}{h} = \lim_{h \to 0^+} \frac{h}{h} = \lim_{h \to 0^+} 1 = 1 \qquad \text{và} \qquad \lim_{h \to 0^-} \frac{|h|}{h} = \lim_{h \to 0^-} \frac{-h}{h} = \lim_{h \to 0^-} (-1) = -1$$

Vì các giới hạn này khác nhau nên $f'(0)$ không tồn tại. Vậy $f$ khả vi tại mọi $x$ ngoại trừ $0$.

Công thức cho $f'$ được cho bởi
$$f'(x) = \begin{cases} 1 & \text{nếu } x > 0 \\ -1 & \text{nếu } x < 0 \end{cases}$$
và đồ thị của nó được minh họa trong *Hình 5*(b). Thực tế rằng $f'(0)$ không tồn tại được phản ánh về mặt hình học qua việc đường cong $y = |x|$ không có tiếp tuyến tại $(0, 0)$. [Xem *Hình 5*(a).] $\blacksquare$

![Hình 5](../images/22_28_The_Derivative_as_a_Function/fig_5.png)

*Hình 5.*

Cả **tính liên tục (continuity)** lẫn **tính khả vi (differentiability)** đều là những tính chất đáng mong muốn của một hàm số. Định lý sau đây cho thấy hai tính chất này liên hệ với nhau như thế nào.

### Định lý 4

Nếu $f$ khả vi tại $a$, thì $f$ liên tục tại $a$.

**Chứng minh.** Để chứng minh $f$ liên tục tại $a$, ta phải chứng tỏ rằng $\lim_{x \to a} f(x) = f(a)$. Ta sẽ làm điều này bằng cách chứng tỏ hiệu $f(x) - f(a)$ tiến tới $0$.

Giả thiết đã cho là $f$ khả vi tại $a$, nghĩa là
$$f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$
tồn tại (xem Phương trình 2.7.5). Để kết nối cái đã cho và cái chưa biết, ta chia rồi nhân $f(x) - f(a)$ với $x - a$ (điều này thực hiện được khi $x \neq a$):
$$f(x) - f(a) = \frac{f(x) - f(a)}{x - a}(x - a)$$

Do đó, sử dụng Luật giới hạn 4, ta có thể viết
$$\lim_{x \to a} \bigl[f(x) - f(a)\bigr] = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}(x - a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a} \cdot \lim_{x \to a} (x - a) = f'(a) \cdot 0 = 0$$

Để sử dụng kết quả vừa chứng minh, ta bắt đầu từ $f(x)$ rồi cộng và trừ $f(a)$:
$$\lim_{x \to a} f(x) = \lim_{x \to a} \bigl[f(a) + (f(x) - f(a))\bigr] = \lim_{x \to a} f(a) + \lim_{x \to a} \bigl[f(x) - f(a)\bigr] = f(a) + 0 = f(a)$$

Vậy $f$ liên tục tại $a$. $\blacksquare$

> **Kỹ năng giải toán (PS):** Một khía cạnh quan trọng của việc giải quyết vấn đề là cố gắng tìm ra mối liên hệ giữa cái đã cho và cái chưa biết. Xem Bước 2 (Lập kế hoạch) trong *Các nguyên tắc giải quyết vấn đề* sau Chương 1.

**Ghi chú.** Mệnh đề đảo của Định lý 4 là **sai**; tức là có những hàm số liên tục nhưng không khả vi. Chẳng hạn, hàm số $f(x) = |x|$ liên tục tại $0$ vì
$$\lim_{x \to 0} f(x) = \lim_{x \to 0} |x| = 0 = f(0)$$
(Xem Ví dụ 2.3.7.) Nhưng trong Ví dụ 5 ta đã chỉ ra rằng $f$ không khả vi tại $0$.

## Khi nào một hàm số không khả vi? (How Can a Function Fail To Be Differentiable?)

Chúng ta đã thấy hàm số $y = |x|$ trong Ví dụ 5 không khả vi tại $0$, và *Hình 5*(a) cho thấy đồ thị của nó đổi hướng đột ngột khi $x = 0$. Nói chung, nếu đồ thị của một hàm số $f$ có một “góc nhọn” (corner) hay “điểm gãy” (kink), thì đồ thị của $f$ không có tiếp tuyến tại điểm này và $f$ không khả vi tại đó. [Khi cố gắng tính $f'(a)$, ta thấy giới hạn trái và giới hạn phải khác nhau.]

Định lý 4 cho ta một cách khác để một hàm số không có đạo hàm. Định lý nói rằng nếu $f$ không liên tục tại $a$, thì $f$ không khả vi tại $a$. Vì vậy tại mọi điểm gián đoạn (chẳng hạn, một điểm gián đoạn nhảy), $f$ đều không khả vi.

Khả năng thứ ba là đường cong có tiếp tuyến thẳng đứng khi $x = a$; nghĩa là $f$ liên tục tại $a$ và
$$\lim_{x \to a} |f'(x)| = \infty$$

Điều này có nghĩa là các tiếp tuyến ngày càng dốc hơn khi $x \to a$. *Hình 6* minh họa một cách để điều này xảy ra; *Hình 7*(c) minh họa một cách khác. *Hình 7* minh họa cả ba khả năng mà chúng ta vừa thảo luận.

![Hình 6](../images/22_28_The_Derivative_as_a_Function/fig_6.png)

*Hình 6.*

![Hình 7](../images/22_28_The_Derivative_as_a_Function/fig_7.png)

*Hình 7.*

Một **máy tính vẽ đồ thị (graphing calculator)** hoặc máy tính cung cấp một góc nhìn khác về tính khả vi. Nếu $f$ khả vi tại $a$, thì khi phóng to về phía điểm $(a, f(a))$, đồ thị sẽ duỗi thẳng ra và trông ngày càng giống một đường thẳng. (Xem *Hình 8*. Ta đã thấy một ví dụ cụ thể về điều này trong *Hình 2.7.2*.) Nhưng dù có phóng to bao nhiêu về phía một điểm như trong *Hình 6* và *Hình 7*(a), ta vẫn không thể loại bỏ được mũi nhọn hay góc gãy (xem *Hình 9*).

![Hình 8](../images/22_28_The_Derivative_as_a_Function/fig_8.png)

*Hình 8.*

![Hình 9](../images/22_28_The_Derivative_as_a_Function/fig_9.png)

*Hình 9.*

## Đạo hàm cấp cao (Higher Derivatives)

Nếu $f$ là một hàm khả vi, thì đạo hàm $f'$ của nó cũng là một hàm số, nên $f'$ có thể có đạo hàm của riêng nó, được ký hiệu là $(f')' = f''$. Hàm số mới $f''$ này được gọi là **đạo hàm cấp hai (second derivative)** của $f$ vì nó là đạo hàm của đạo hàm của $f$. Sử dụng ký hiệu Leibniz, ta viết đạo hàm cấp hai của $y = f(x)$ như sau:
$$\underbrace{\frac{d}{dx}\left(\frac{dy}{dx}\right)}_{\text{đạo hàm của đạo hàm cấp một}} = \underbrace{\frac{d^2y}{dx^2}}_{\text{đạo hàm cấp hai}}$$

### VÍ DỤ 6

Nếu $f(x) = x^3 - x$, hãy tìm và diễn giải $f''(x)$.

**Lời giải.** Trong Ví dụ 2, ta đã tìm được đạo hàm cấp một là $f'(x) = 3x^2 - 1$. Do đó đạo hàm cấp hai là
$$f''(x) = (f')'(x) = \lim_{h \to 0} \frac{f'(x + h) - f'(x)}{h} = \lim_{h \to 0} \frac{\bigl[3(x + h)^2 - 1\bigr] - \bigl[3x^2 - 1\bigr]}{h}$$
$$= \lim_{h \to 0} \frac{3x^2 + 6xh + 3h^2 - 1 - 3x^2 + 1}{h} = \lim_{h \to 0} (6x + 3h) = 6x$$

Đồ thị của $f$, $f'$, và $f''$ được thể hiện trong *Hình 10*.

![Hình 10](../images/22_28_The_Derivative_as_a_Function/fig_10.png)

*Hình 10.*

Ta có thể diễn giải $f''(x)$ là hệ số góc của đường cong $y = f'(x)$ tại điểm $(x, f'(x))$. Nói cách khác, đó là **tốc độ thay đổi (rate of change)** của hệ số góc của đường cong ban đầu $y = f(x)$. Lưu ý từ *Hình 10* rằng $f''(x)$ âm khi $y = f'(x)$ có hệ số góc âm và dương khi $y = f'(x)$ có hệ số góc dương. Vì vậy các đồ thị này giúp kiểm chứng lại các phép tính của chúng ta. $\blacksquare$

Nói chung, ta có thể diễn giải đạo hàm cấp hai như là tốc độ thay đổi của một tốc độ thay đổi. Ví dụ quen thuộc nhất của điều này là **gia tốc (acceleration)**, được định nghĩa như sau.

Nếu $s = s(t)$ là hàm vị trí của một vật chuyển động theo đường thẳng, ta biết rằng đạo hàm cấp một của nó biểu thị vận tốc $v(t)$ của vật như một hàm theo thời gian:
$$v(t) = s'(t) = \frac{ds}{dt}$$

**Tốc độ thay đổi tức thì (instantaneous rate of change)** của vận tốc theo thời gian được gọi là gia tốc $a(t)$ của vật. Do đó hàm gia tốc là đạo hàm của hàm vận tốc và vì vậy là đạo hàm cấp hai của hàm vị trí:
$$a(t) = v'(t) = s''(t) \qquad \text{hoặc, theo ký hiệu Leibniz,} \qquad a = \frac{dv}{dt} = \frac{d^2s}{dt^2}$$

Gia tốc chính là sự thay đổi vận tốc mà bạn cảm nhận được khi tăng tốc hoặc giảm tốc trên ô tô.

**Đạo hàm cấp ba (third derivative)** $f'''$ là đạo hàm của đạo hàm cấp hai: $f''' = (f'')'$. Vì vậy $f'''(x)$ có thể được diễn giải là hệ số góc của đường cong $y = f''(x)$ hoặc là tốc độ thay đổi của $f''(x)$. Nếu $y = f(x)$, thì các ký hiệu thay thế cho đạo hàm cấp ba là
$$y''' = f'''(x) = \frac{d}{dx}\left(\frac{d^2y}{dx^2}\right) = \frac{d^3y}{dx^3}$$

Ta cũng có thể diễn giải đạo hàm cấp ba về mặt vật lý trong trường hợp hàm số là hàm vị trí $s = s(t)$ của một vật chuyển động dọc theo một đường thẳng. Bởi vì $s''' = (s'')' = a'$, đạo hàm cấp ba của hàm vị trí chính là đạo hàm của hàm gia tốc và được gọi là **độ giật (jerk)**:
$$j = \frac{da}{dt} = \frac{d^3s}{dt^3}$$

Do đó độ giật $j$ là tốc độ thay đổi của gia tốc. Tên gọi này rất xác đáng vì một độ giật lớn đồng nghĩa với sự thay đổi đột ngột của gia tốc, gây ra chuyển động giật cục.

Quá trình lấy đạo hàm có thể được tiếp tục. **Đạo hàm cấp bốn (fourth derivative)** $f''''$ thường được ký hiệu là $f^{(4)}$. Nói chung, **đạo hàm cấp $n$ ($n$th derivative)** của $f$ được ký hiệu là $f^{(n)}$ và thu được từ $f$ bằng cách lấy đạo hàm $n$ lần. Nếu $y = f(x)$, ta viết
$$y^{(n)} = f^{(n)}(x) = \frac{d^ny}{dx^n}$$

### VÍ DỤ 7

Nếu $f(x) = x^3 - x$, hãy tìm $f'''(x)$ và $f^{(4)}(x)$.

**Lời giải.** Trong Ví dụ 6 ta đã tìm được $f''(x) = 6x$. Đồ thị của đạo hàm cấp hai có phương trình $y = 6x$, nên đó là một đường thẳng có hệ số góc bằng $6$. Vì đạo hàm $f'''(x)$ là hệ số góc của $f''(x)$, ta có $f'''(x) = 6$ với mọi giá trị của $x$. Do đó $f'''$ là một hàm hằng và đồ thị của nó là một đường thẳng nằm ngang. Vì vậy, với mọi giá trị của $x$,
$$f^{(4)}(x) = 0 \qquad \blacksquare$$

Chúng ta đã thấy một ứng dụng của đạo hàm cấp hai và cấp ba xuất hiện trong việc phân tích chuyển động của các vật thể bằng gia tốc và độ giật. Ta sẽ khảo sát một ứng dụng khác của đạo hàm cấp hai trong Mục 4.3, nơi ta chỉ ra cách thông tin về $f''$ cho chúng ta biết hình dạng đồ thị của $f$. Trong Chương 11, chúng ta sẽ thấy cách các đạo hàm cấp hai và cấp cao hơn cho phép biểu diễn hàm số dưới dạng tổng của các **chuỗi (series)** vô hạn.

## 2.8 Bài tập

**1–2** Sử dụng đồ thị cho sẵn để ước lượng giá trị của mỗi đạo hàm. Sau đó phác họa đồ thị của $f'$.

**1.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

(a) $f'(0)$ &emsp; (b) $f'(1)$ &emsp; (c) $f'(2)$ &emsp; (d) $f'(3)$

(e) $f'(4)$ &emsp; (f) $f'(5)$ &emsp; (g) $f'(6)$ &emsp; (h) $f'(7)$

**2.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

(a) $f'(-3)$ &emsp; (b) $f'(-2)$ &emsp; (c) $f'(-1)$

(d) $f'(0)$ &emsp; (e) $f'(1)$ &emsp; (f) $f'(2)$

(g) $f'(3)$

**3.** Ghép đồ thị của mỗi hàm số trong (a)–(d) với đồ thị đạo hàm của nó trong I–IV. Giải thích lý do cho các lựa chọn của bạn.

*(kèm các đồ thị (a)–(d) và I–IV trong bản gốc)*

**4–11** Đồ lại hoặc sao chép đồ thị của hàm số $f$ đã cho. (Giả sử hai trục có cùng tỷ lệ chia.) Sau đó dùng phương pháp của Ví dụ 1 để phác họa đồ thị của $f'$ ngay phía dưới nó.

**4.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**5.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**6.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**7.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**8.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**9.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**10.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**11.** *(kèm đồ thị $y = f(x)$ trong bản gốc)*

**12.** Hình vẽ cho thấy đồ thị của hàm số quần thể $P(t)$ đối với các tế bào nấm men trong một môi trường nuôi cấy phòng thí nghiệm. Dùng phương pháp của Ví dụ 1 để vẽ đồ thị của đạo hàm $P'(t)$. Đồ thị của $P'$ cho chúng ta biết điều gì về quần thể nấm men?

*(kèm đồ thị $P$ (tế bào nấm men) theo $t$ (giờ) trong bản gốc)*

**13.** Một viên pin sạc được cắm vào bộ sạc. Đồ thị cho thấy $C(t)$, phần trăm dung lượng đầy mà pin đạt được như một hàm theo thời gian $t$ đã trôi qua (tính bằng giờ).

(a) Ý nghĩa của đạo hàm $C'(t)$ là gì?

(b) Phác họa đồ thị của $C'(t)$. Đồ thị này cho bạn biết điều gì?

*(kèm đồ thị phần trăm dung lượng đầy theo $t$ (giờ) trong bản gốc)*

**14.** Đồ thị (từ Bộ Năng lượng Hoa Kỳ) cho thấy tốc độ lái xe ảnh hưởng thế nào đến mức tiêu thụ nhiên liệu. Mức tiết kiệm nhiên liệu $F$ được đo bằng lít trên $100\text{ km}$ và tốc độ $v$ được đo bằng kilômét trên giờ.

(a) Ý nghĩa của đạo hàm $F'(v)$ là gì?

(b) Phác họa đồ thị của $F'(v)$.

*(Lưu ý: Các bài tập 15–20 bị khuyết trong tệp trích xuất PDF gốc.)*

**21–32** Tìm đạo hàm của hàm số bằng định nghĩa đạo hàm. Nêu miền xác định của hàm số và miền xác định của đạo hàm của nó.

**21.** $f(x) = 3x - 8$

**22.** $f(x) = mx + b$

**23.** $f(t) = 2.5t^2 + 6t$

**24.** $f(x) = 4 + 8x - 5x^2$

**25.** $A(p) = 4p^3 + 3p$

**26.** $F(t) = t^3 - 5t + 1$

**27.** $f(x) = \dfrac{[?]}{x^2 - 4}$ *(lưu ý: tử số bị mất khi trích xuất PDF gốc)*

**28.** $F(v) = \dfrac{[?]}{v + 2}$ *(lưu ý: tử số bị mất khi trích xuất PDF gốc)*

**29.** $g(u) = \dfrac{u + 1}{4u - 1}$

**30.** $f(x) = x^4$

**31.** $f(x) = \dfrac{[?]}{\sqrt{1 + x}}$ *(hoặc $\sqrt{1 + x}$; lưu ý: phần tử số/dấu phân số bị mất khi trích xuất PDF gốc)*

**32.** $g(x) = \dfrac{[?]}{1 + \sqrt{x}}$ *(lưu ý: tử số bị mất khi trích xuất PDF gốc)*

**33.** (a) Phác họa đồ thị của $f(x) = 1 + \sqrt{x + 3}$ bằng cách bắt đầu từ đồ thị của $y = \sqrt{x}$ và sử dụng các phép biến đổi ở Mục 1.3.

(b) Dùng đồ thị từ phần (a) để phác họa đồ thị của $f'$.

(c) Dùng định nghĩa đạo hàm để tìm $f'(x)$. Miền xác định của $f$ và của $f'$ là gì?

(d) Vẽ đồ thị $f'$ và so sánh với bản phác họa của bạn ở phần (b).

**34.** (a) Nếu $f(x) = x + \dfrac{1}{x}$, hãy tìm $f'(x)$.

(b) Kiểm tra xem đáp án của bạn ở phần (a) có hợp lý hay không bằng cách so sánh đồ thị của $f$ và $f'$.

**35.** (a) Nếu $f(x) = x^4 + 2x$, hãy tìm $f'(x)$.

(b) Kiểm tra xem đáp án của bạn ở phần (a) có hợp lý hay không bằng cách so sánh đồ thị của $f$ và $f'$.

**36.** Bảng dưới đây cho biết số lượng $N(t)$, tính theo đơn vị nghìn, các ca phẫu thuật thẩm mỹ ít xâm lấn được thực hiện tại Hoa Kỳ qua các năm $t$ khác nhau. *(Lưu ý: các giá trị năm $t$ ở hàng/cột đầu bị mất khi trích xuất PDF gốc.)*

| $t$ | $N(t)$ (nghìn ca) |
| :--- | :--- |
| $[?]$ | $5,500$ |
| $[?]$ | $4,897$ |
| $[?]$ | $7,470$ |
| $[?]$ | $9,138$ |
| $[?]$ | $10,897$ |
| $[?]$ | $11,561$ |
| $[?]$ | $13,035$ |
| $[?]$ | $13,945$ |

*Nguồn: Hiệp hội Bác sĩ Phẫu thuật Thẩm mỹ Hoa Kỳ (American Society of Plastic Surgeons)*

(a) Ý nghĩa của $N'(t)$ là gì? Đơn vị của nó là gì?

(b) Lập một bảng các giá trị ước lượng cho $N'(t)$.

(c) Vẽ đồ thị $N$ và $N'$.

(d) Làm thế nào để có thể thu được các giá trị chính xác hơn cho $N'(t)$?
