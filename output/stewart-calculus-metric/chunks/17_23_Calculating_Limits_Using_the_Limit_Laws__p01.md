# 2.3 Tính giới hạn bằng các Luật giới hạn (Calculating Limits Using the Limit Laws)

## Bài tập 2.2 (tiếp theo)

41. Tìm đường tiệm cận đứng (vertical asymptote) của hàm số (function) $f(x) = \dfrac{x - 1}{2x + 4}$.

42. (a) Tìm các đường tiệm cận đứng của hàm số $y = \dfrac{x^2 + 1}{3x - 2x^2}$.

    (b) Xác nhận câu trả lời của bạn ở phần (a) bằng cách vẽ đồ thị hàm số.

43. Xác định $\displaystyle\lim_{x \to 1^-} \dfrac{1}{x^3 - 1}$ và $\displaystyle\lim_{x \to 1^+} \dfrac{1}{x^3 - 1}$

    (a) bằng cách tính giá trị $f(x) = \dfrac{1}{x^3 - 1}$ tại các giá trị $x$ tiến tới $1$ từ bên trái và từ bên phải,

    (b) bằng cách lập luận như trong Ví dụ 7, và

    (c) từ đồ thị của $f$.

44. (a) Bằng cách vẽ đồ thị hàm số $f(x) = \dfrac{\cos 2x - \cos x}{x^2}$ và phóng to (zoom in) về phía điểm mà đồ thị cắt trục $y$, hãy ước lượng giá trị của $\displaystyle\lim_{x \to 0} f(x)$.

    (b) Kiểm tra câu trả lời ở phần (a) bằng cách tính $f(x)$ tại các giá trị $x$ tiến tới $0$.

45. (a) Ước lượng giá trị của giới hạn (limit) $\displaystyle\lim_{x \to 0} (1 + x)^{1/x}$ đến năm chữ số thập phân. Con số này trông có quen thuộc không?

    (b) Minh họa phần (a) bằng cách vẽ đồ thị hàm số $y = (1 + x)^{1/x}$.

46. (a) Vẽ đồ thị hàm số $f(x) = e^x + \ln|x - 4|$ với $0 \le x \le 5$. Bạn có nghĩ đồ thị đó biểu diễn chính xác $f$ không?

    (b) Làm thế nào để thu được đồ thị biểu diễn $f$ tốt hơn?

47. (a) Tính giá trị hàm số $f(x) = x^2 - \dfrac{2^x}{1000}$ tại $x = 1;\ 0{,}8;\ 0{,}6;\ 0{,}4;\ 0{,}2;\ 0{,}1;$ và $0{,}05$, rồi đoán giá trị của $\displaystyle\lim_{x \to 0} \left(x^2 - \dfrac{2^x}{1000}\right)$.

    (b) Tính $f(x)$ tại $x = 0{,}04;\ 0{,}02;\ 0{,}01;\ 0{,}005;\ 0{,}003;$ và $0{,}001$. Hãy đoán lại.

48. (a) Tính giá trị hàm số $h(x) = \dfrac{\tan x - x}{x^3}$ tại $x = 1;\ 0{,}5;\ 0{,}1;\ 0{,}05;\ 0{,}01;$ và $0{,}005$.

    (b) Đoán giá trị của $\displaystyle\lim_{x \to 0} \dfrac{\tan x - x}{x^3}$.

    (c) Tính $h(x)$ tại các giá trị $x$ nhỏ dần liên tiếp cho đến khi bạn cuối cùng thu được giá trị $0$ cho $h(x)$. Bạn có còn tự tin rằng dự đoán ở phần (b) là đúng không? Giải thích vì sao cuối cùng bạn lại nhận được các giá trị $0$. (Trong Mục 4.4 sẽ giải thích một phương pháp để tính giới hạn này.)

    (d) Vẽ đồ thị hàm $h$ trong khung nhìn $[-1, 1] \times [0, 1]$. Sau đó phóng to về phía điểm mà đồ thị cắt trục $y$ để ước lượng giới hạn của $h(x)$ khi $x$ tiến tới $0$. Tiếp tục phóng to cho đến khi bạn quan sát thấy sự biến dạng trong đồ thị của $h$. So sánh với các kết quả ở phần (c).

49. Dùng đồ thị để ước lượng phương trình của tất cả các đường tiệm cận đứng của đường cong $y = \tan(2\sin x)$ với $-\pi \le x \le \pi$. Sau đó tìm phương trình chính xác của các đường tiệm cận này.

50. Xét hàm số $f(x) = \tan\dfrac{1}{x}$.

    (a) Chứng tỏ rằng $f(x) = 0$ với $x = \dfrac{1}{\pi},\ \dfrac{1}{2\pi},\ \dfrac{1}{3\pi},\ \ldots$

    (b) Chứng tỏ rằng $f(x) = 1$ với $x = \dfrac{4}{\pi},\ \dfrac{4}{5\pi},\ \dfrac{4}{9\pi},\ \ldots$

    (c) Bạn có thể kết luận gì về $\displaystyle\lim_{x \to 0^+} \tan\dfrac{1}{x}$?

51. Trong thuyết tương đối, khối lượng của một hạt có vận tốc $v$ là
    $$m = \dfrac{m_0}{\sqrt{1 - v^2/c^2}}$$
    trong đó $m_0$ là khối lượng của hạt khi đứng yên và $c$ là tốc độ ánh sáng. Điều gì xảy ra khi $v \to c^-$?

---

## Tính chất của giới hạn (Properties of Limits)

Trong Mục 2.2, ta đã sử dụng máy tính bỏ túi và đồ thị để dự đoán giá trị của các giới hạn, nhưng ta cũng thấy rằng những phương pháp đó không phải lúc nào cũng dẫn đến đáp án đúng. Trong mục này, ta sử dụng các tính chất sau đây của giới hạn, gọi là **các Luật giới hạn (Limit Laws)**, để tính giới hạn.

<!-- red-callout-box -->
<div class="red-callout-box" style="border: 1.5px solid #e02020; padding: 14px 18px; margin: 16px 0; border-radius: 2px;">
<div style="color: #e02020; font-weight: 700; font-size: 1.05em; margin-bottom: 8px;">Các Luật giới hạn</div>

Giả sử $c$ là một hằng số và các giới hạn $\displaystyle\lim_{x \to a} f(x)$ và $\displaystyle\lim_{x \to a} g(x)$ tồn tại. Khi đó:

1. $\displaystyle\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$ *(Luật Tổng)*
2. $\displaystyle\lim_{x \to a} [f(x) - g(x)] = \lim_{x \to a} f(x) - \lim_{x \to a} g(x)$ *(Luật Hiệu)*
3. $\displaystyle\lim_{x \to a} [cf(x)] = c \lim_{x \to a} f(x)$ *(Luật Nhân hằng số)*
4. $\displaystyle\lim_{x \to a} [f(x)g(x)] = \lim_{x \to a} f(x) \cdot \lim_{x \to a} g(x)$ *(Luật Tích)*
5. $\displaystyle\lim_{x \to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle\lim_{x \to a} f(x)}{\displaystyle\lim_{x \to a} g(x)}$ nếu $\displaystyle\lim_{x \to a} g(x) \neq 0$ *(Luật Thương)*

</div>
<!-- /red-callout-box -->

Năm luật này có thể phát biểu bằng lời như sau:

1. Giới hạn của một tổng bằng tổng các giới hạn.
2. Giới hạn của một hiệu bằng hiệu các giới hạn.
3. Giới hạn của một hằng số nhân với một hàm số bằng hằng số đó nhân với giới hạn của hàm số.
4. Giới hạn của một tích bằng tích các giới hạn.
5. Giới hạn của một thương bằng thương các giới hạn (với điều kiện giới hạn của mẫu số khác $0$).

Rất dễ tin rằng các tính chất này đúng. Chẳng hạn, nếu $f(x)$ gần với $L$ và $g(x)$ gần với $M$, thì hợp lý khi kết luận rằng $f(x) + g(x)$ gần với $L + M$. Điều này cho ta một cơ sở trực giác để tin rằng Luật 1 đúng. Trong Mục 2.4, ta sẽ đưa ra định nghĩa chính xác về giới hạn và dùng nó để chứng minh luật này. Chứng minh của các luật còn lại được trình bày trong Phụ lục F.

### VÍ DỤ 1

Sử dụng các Luật giới hạn và đồ thị của $f$ và $g$ trong *Hình 1* để tính các giới hạn sau, nếu chúng tồn tại.

![Hình 1](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_1.png)

*Hình 1.*

(a) $\displaystyle\lim_{x \to -2} [f(x) + 5g(x)]$

(b) $\displaystyle\lim_{x \to 1} [f(x)g(x)]$

(c) $\displaystyle\lim_{x \to 2} \dfrac{f(x)}{g(x)}$

**Lời giải.** (a) Từ đồ thị của $f$ và $g$, ta thấy rằng
$$\lim_{x \to -2} f(x) = 1 \quad \text{và} \quad \lim_{x \to -2} g(x) = -1.$$
Do đó ta có
$$\begin{aligned}
\lim_{x \to -2} [f(x) + 5g(x)] &= \lim_{x \to -2} f(x) + \lim_{x \to -2} [5g(x)] && \text{(theo Luật giới hạn 1)} \\
&= \lim_{x \to -2} f(x) + 5\lim_{x \to -2} g(x) && \text{(theo Luật giới hạn 3)} \\
&= 1 + 5(-1) = -4.
\end{aligned}$$

(b) Ta thấy $\displaystyle\lim_{x \to 1} f(x) = 2$. Nhưng $\displaystyle\lim_{x \to 1} g(x)$ không tồn tại vì các giới hạn trái và phải khác nhau:
$$\lim_{x \to 1^-} g(x) = -2, \qquad \lim_{x \to 1^+} g(x) = -1.$$
Vì vậy ta không thể dùng Luật 4 cho giới hạn cần tìm. Nhưng ta có thể dùng Luật 4 cho các giới hạn một phía:
$$\lim_{x \to 1^-} [f(x)g(x)] = \lim_{x \to 1^-} f(x) \cdot \lim_{x \to 1^-} g(x) = 2(-2) = -4,$$
$$\lim_{x \to 1^+} [f(x)g(x)] = \lim_{x \to 1^+} f(x) \cdot \lim_{x \to 1^+} g(x) = 2(-1) = -2.$$
Các giới hạn trái và phải không bằng nhau, nên $\displaystyle\lim_{x \to 1} [f(x)g(x)]$ không tồn tại.

(c) Đồ thị cho thấy
$$\lim_{x \to 2} f(x) \approx 1{,}4 \quad \text{và} \quad \lim_{x \to 2} g(x) = 0.$$
Vì giới hạn của mẫu số bằng $0$, ta không thể dùng Luật 5. Giới hạn đã cho không tồn tại vì mẫu số tiến tới $0$ trong khi tử số tiến tới một số khác $0$. $\blacksquare$

Nếu ta áp dụng Luật Tích lặp lại nhiều lần với $g(x) = f(x)$, ta thu được luật sau đây.

> 6. $\displaystyle\lim_{x \to a} [f(x)]^n = \left[\lim_{x \to a} f(x)\right]^n$ với $n$ là số nguyên dương *(Luật Lũy thừa)*

Một tính chất tương tự, mà bạn được yêu cầu chứng minh trong Bài tập 2.5.69, cũng đúng cho căn thức:

> 7. $\displaystyle\lim_{x \to a} \sqrt[n]{f(x)} = \sqrt[n]{\lim_{x \to a} f(x)}$ với $n$ là số nguyên dương *(Luật Căn)*
>    *(Nếu $n$ chẵn, ta giả sử rằng $\displaystyle\lim_{x \to a} f(x) > 0$.)*

Khi áp dụng bảy luật giới hạn này, ta cần dùng hai giới hạn đặc biệt sau:

> 8. $\displaystyle\lim_{x \to a} c = c$
> 9. $\displaystyle\lim_{x \to a} x = a$

Các giới hạn này hiển nhiên về mặt trực giác (hãy phát biểu chúng bằng lời hoặc vẽ đồ thị của $y = c$ và $y = x$), nhưng các chứng minh dựa trên định nghĩa chính xác được yêu cầu trong Bài tập 2.4.23–24.

Nếu bây giờ ta đặt $f(x) = x$ trong Luật 6 và dùng Luật 9, ta thu được một giới hạn đặc biệt hữu ích cho các hàm lũy thừa.

> 10. $\displaystyle\lim_{x \to a} x^n = a^n$ với $n$ là số nguyên dương

Nếu ta đặt $f(x) = x$ trong Luật 7 và dùng Luật 9, ta thu được một giới hạn đặc biệt tương tự cho căn thức. (Đối với căn bậc hai, chứng minh được phác thảo trong Bài tập 2.4.37.)

> 11. $\displaystyle\lim_{x \to a} \sqrt[n]{x} = \sqrt[n]{a}$ với $n$ là số nguyên dương *(Nếu $n$ chẵn, ta giả sử $a > 0$.)*

### VÍ DỤ 2

Tính các giới hạn sau và giải thích từng bước.

(a) $\displaystyle\lim_{x \to 5} (2x^2 - 3x + 4)$

(b) $\displaystyle\lim_{x \to -2} \dfrac{x^3 + 2x^2 - 1}{5 - 3x}$

**Lời giải.** (a)
$$\begin{aligned}
\lim_{x \to 5} (2x^2 - 3x + 4) &= \lim_{x \to 5} (2x^2) - \lim_{x \to 5} (3x) + \lim_{x \to 5} 4 && \text{(theo Luật 2 và 1)} \\
&= 2\lim_{x \to 5} x^2 - 3\lim_{x \to 5} x + \lim_{x \to 5} 4 && \text{(theo Luật 3)} \\
&= 2(5^2) - 3(5) + 4 && \text{(theo Luật 10, 9 và 8)} \\
&= 39.
\end{aligned}$$

(b) Ta bắt đầu bằng cách dùng Luật 5, nhưng việc dùng luật này chỉ được biện minh đầy đủ ở bước cuối khi ta thấy các giới hạn của tử số và mẫu số đều tồn tại và giới hạn của mẫu số khác $0$.
$$\begin{aligned}
\lim_{x \to -2} \dfrac{x^3 + 2x^2 - 1}{5 - 3x} &= \dfrac{\displaystyle\lim_{x \to -2} (x^3 + 2x^2 - 1)}{\displaystyle\lim_{x \to -2} (5 - 3x)} && \text{(theo Luật 5)} \\
&= \dfrac{\displaystyle\lim_{x \to -2} x^3 + 2\lim_{x \to -2} x^2 - \lim_{x \to -2} 1}{\displaystyle\lim_{x \to -2} 5 - 3\lim_{x \to -2} x} && \text{(theo Luật 1, 2 và 3)} \\
&= \dfrac{(-2)^3 + 2(-2)^2 - 1}{5 - 3(-2)} && \text{(theo Luật 10, 9 và 8)} \\
&= -\dfrac{1}{11}. \quad \blacksquare
\end{aligned}$$

---

## Tính giới hạn bằng phép thế trực tiếp (Evaluating Limits by Direct Substitution)

Trong Ví dụ 2(a), ta đã xác định được $\displaystyle\lim_{x \to 5} f(x) = 39$, với $f(x) = 2x^2 - 3x + 4$. Lưu ý rằng $f(5) = 39$; nói cách khác, ta sẽ thu được kết quả đúng chỉ bằng cách thay $5$ cho $x$. Tương tự, phép thế trực tiếp cũng cho đáp án đúng ở phần (b). Các hàm số trong Ví dụ 2 lần lượt là một đa thức và một hàm hữu tỷ, và việc sử dụng tương tự các Luật giới hạn chứng minh rằng phép thế trực tiếp luôn đúng đối với các hàm số như vậy (xem Bài tập 59 và 60). Ta phát biểu sự kiện này như sau.

> **Tính chất thế trực tiếp (Direct Substitution Property)**
> Nếu $f$ là một đa thức hoặc một hàm hữu tỷ và $a$ nằm trong miền xác định (domain) của $f$, thì
> $$\lim_{x \to a} f(x) = f(a).$$

> **Newton và Giới hạn (Newton and Limits)**
>
> Isaac Newton sinh vào ngày Giáng sinh năm 1642, năm mất của Galileo. Khi vào Đại học Cambridge năm 1661, Newton chưa biết nhiều về toán học, nhưng ông học rất nhanh bằng cách đọc Euclid và Descartes và dự các bài giảng của Isaac Barrow. Cambridge phải đóng cửa vì dịch hạch từ năm 1665 đến năm 1666, và Newton trở về nhà để suy ngẫm về những gì ông đã học. Hai năm đó mang lại thành quả đáng kinh ngạc vì trong thời gian ấy ông đã thực hiện bốn khám phá lớn: (1) biểu diễn hàm số dưới dạng tổng của các chuỗi vô hạn (series), bao gồm định lý nhị thức; (2) công trình về giải tích (calculus) vi phân và tích phân; (3) các định luật chuyển động và định luật vạn vật hấp dẫn; và (4) các thí nghiệm lăng kính về bản chất của ánh sáng và màu sắc. Vì e ngại tranh cãi và chỉ trích, ông ngần ngại công bố các khám phá của mình, và phải đến năm 1687, trước sự thúc giục của nhà thiên văn học Halley, Newton mới xuất bản cuốn *Principia Mathematica*. Trong tác phẩm này — chuyên luận khoa học vĩ đại nhất từng được viết — Newton đã trình bày phiên bản giải tích của ông và dùng nó để nghiên cứu cơ học, động lực học chất lưu và chuyển động sóng, cũng như giải thích chuyển động của các hành tinh và sao chổi.
>
> Khởi nguồn của giải tích xuất hiện từ việc tính diện tích và thể tích của các học giả Hy Lạp cổ đại như Eudoxus và Archimedes. Dù các khía cạnh của ý tưởng về giới hạn đã ngầm ẩn trong “phương pháp vét cạn” của họ, Eudoxus và Archimedes chưa bao giờ phát biểu tường minh khái niệm giới hạn. Tương tự, các nhà toán học như Cavalieri, Fermat và Barrow — những người tiền nhiệm trực tiếp của Newton trong quá trình phát triển giải tích — thực chất đã không sử dụng giới hạn. Chính Isaac Newton là người đầu tiên nói rõ ràng về giới hạn. Ông giải thích rằng ý tưởng cốt lõi đằng sau giới hạn là các đại lượng “tiến lại gần nhau hơn bất kỳ hiệu cho trước nào”. Newton tuyên bố giới hạn là khái niệm cơ bản trong giải tích, nhưng phải đến các nhà toán học sau này như Cauchy thì những ý tưởng của ông về giới hạn mới được làm sáng tỏ.

Các hàm số có Tính chất thế trực tiếp được gọi là **liên tục (continuous)** tại $a$ và sẽ được nghiên cứu trong Mục 2.5. Tuy nhiên, không phải mọi giới hạn đều có thể tính ngay bằng phép thế trực tiếp, như các ví dụ sau đây cho thấy.

### VÍ DỤ 3

Tìm $\displaystyle\lim_{x \to 1} \dfrac{x^2 - 1}{x - 1}$.

**Lời giải.** Đặt $f(x) = (x^2 - 1)/(x - 1)$. Ta không thể tìm giới hạn bằng cách thay $x = 1$ vì $f(1)$ không xác định. Ta cũng không thể áp dụng Luật Thương vì giới hạn của mẫu số bằng $0$. Thay vào đó, ta cần thực hiện một số biến đổi đại số sơ bộ. Ta phân tích tử số thành nhân tử theo hiệu hai bình phương:
$$\dfrac{x^2 - 1}{x - 1} = \dfrac{(x - 1)(x + 1)}{x - 1}.$$
Tử số và mẫu số có nhân tử chung là $x - 1$. Khi lấy giới hạn khi $x$ tiến tới $1$, ta có $x \neq 1$ và do đó $x - 1 \neq 0$. Vì vậy ta có thể khử nhân tử chung $x - 1$, rồi tính giới hạn bằng phép thế trực tiếp như sau:
$$\lim_{x \to 1} \dfrac{x^2 - 1}{x - 1} = \lim_{x \to 1} \dfrac{(x - 1)(x + 1)}{x - 1} = \lim_{x \to 1} (x + 1) = 1 + 1 = 2.$$
Giới hạn trong ví dụ này đã xuất hiện ở Ví dụ 2.1.1 khi tìm tiếp tuyến (tangent line) của parabol $y = x^2$ tại điểm $(1, 1)$. $\blacksquare$

**CHÚ Ý.** Trong Ví dụ 3, ta đã tính được giới hạn bằng cách thay hàm số đã cho $f(x) = (x^2 - 1)/(x - 1)$ bằng một hàm số đơn giản hơn, $g(x) = x + 1$, có cùng giới hạn. Điều này hợp lệ vì $f(x) = g(x)$ ngoại trừ khi $x = 1$, và khi tính giới hạn khi $x$ tiến tới $1$, ta không xét điều gì xảy ra khi $x$ thực sự bằng $1$. Nói chung, ta có sự kiện hữu ích sau đây.

> Nếu $f(x) = g(x)$ khi $x \neq a$, thì $\displaystyle\lim_{x \to a} f(x) = \lim_{x \to a} g(x)$, với điều kiện các giới hạn tồn tại.

### VÍ DỤ 4

Tìm $\displaystyle\lim_{x \to 1} g(x)$ với
$$g(x) = \begin{cases} x + 1 & \text{nếu } x \neq 1 \\ \pi & \text{nếu } x = 1. \end{cases}$$

**Lời giải.** Ở đây $g$ xác định tại $x = 1$ và $g(1) = \pi$, nhưng giá trị của giới hạn khi $x$ tiến tới $1$ không phụ thuộc vào giá trị của hàm số tại $1$. Vì $g(x) = x + 1$ với $x \neq 1$, ta có
$$\lim_{x \to 1} g(x) = \lim_{x \to 1} (x + 1) = 2. \quad \blacksquare$$

Lưu ý rằng các giá trị của hai hàm số trong Ví dụ 3 và Ví dụ 4 giống hệt nhau ngoại trừ khi $x = 1$ (xem *Hình 2*) và do đó chúng có cùng giới hạn khi $x$ tiến tới $1$.

![Hình 2](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_2.png)

*Hình 2.*

Chú ý rằng trong Ví dụ 3, ta không có giới hạn vô hạn mặc dù mẫu số tiến tới $0$ khi $x \to 1$. Khi cả tử số và mẫu số đều tiến tới $0$, giới hạn có thể là vô hạn hoặc có thể là một giá trị hữu hạn nào đó.

### VÍ DỤ 5

Tính $\displaystyle\lim_{h \to 0} \dfrac{(3 + h)^2 - 9}{h}$.

**Lời giải.** Nếu ta đặt
$$F(h) = \dfrac{(3 + h)^2 - 9}{h}$$
thì như trong Ví dụ 3, ta không thể tính $\displaystyle\lim_{h \to 0} F(h)$ bằng cách cho $h = 0$ vì $F(0)$ không xác định. Nhưng nếu ta rút gọn $F(h)$ về mặt đại số, ta thấy rằng
$$F(h) = \dfrac{(9 + 6h + h^2) - 9}{h} = \dfrac{6h + h^2}{h} = \dfrac{h(6 + h)}{h} = 6 + h.$$
(Nhớ lại rằng ta chỉ xét $h \neq 0$ khi cho $h$ tiến tới $0$.) Như vậy
$$\lim_{h \to 0} \dfrac{(3 + h)^2 - 9}{h} = \lim_{h \to 0} (6 + h) = 6. \quad \blacksquare$$

### VÍ DỤ 6

Tìm $\displaystyle\lim_{t \to 0} \dfrac{\sqrt{t^2 + 9} - 3}{t^2}$.

**Lời giải.** Ta không thể áp dụng Luật Thương ngay lập tức vì giới hạn của mẫu số bằng $0$. Ở đây phép biến đổi đại số sơ bộ là khử căn thức ở tử số (nhân liên hợp):
$$\begin{aligned}
\lim_{t \to 0} \dfrac{\sqrt{t^2 + 9} - 3}{t^2} &= \lim_{t \to 0} \dfrac{\sqrt{t^2 + 9} - 3}{t^2} \cdot \dfrac{\sqrt{t^2 + 9} + 3}{\sqrt{t^2 + 9} + 3} \\
&= \lim_{t \to 0} \dfrac{(t^2 + 9) - 9}{t^2(\sqrt{t^2 + 9} + 3)} = \lim_{t \to 0} \dfrac{t^2}{t^2(\sqrt{t^2 + 9} + 3)} \\
&= \lim_{t \to 0} \dfrac{1}{\sqrt{t^2 + 9} + 3} = \dfrac{1}{\sqrt{\displaystyle\lim_{t \to 0}(t^2 + 9)} + 3} && \text{(Ở đây ta dùng nhiều tính chất của giới hạn: 5, 1, 7, 8, 10.)} \\
&= \dfrac{1}{3 + 3} = \dfrac{1}{6}.
\end{aligned}$$
Phép tính này xác nhận dự đoán mà ta đã đưa ra ở Ví dụ 2.2.1. $\blacksquare$

---

## Sử dụng giới hạn một phía (Using One-Sided Limits)

Một số giới hạn được tính tốt nhất bằng cách tìm các giới hạn bên trái và bên phải trước. Định lý sau đây nhắc lại điều ta đã khám phá ở Mục 2.2. Nó nói rằng một giới hạn hai phía tồn tại nếu và chỉ nếu cả hai giới hạn một phía đều tồn tại và bằng nhau.

### Định lý 1

$\displaystyle\lim_{x \to a} f(x) = L$ nếu và chỉ nếu $\displaystyle\lim_{x \to a^-} f(x) = L = \lim_{x \to a^+} f(x)$.

Khi tính giới hạn một phía, ta sử dụng sự kiện là các Luật giới hạn cũng đúng cho giới hạn một phía.

### VÍ DỤ 7

Chứng tỏ rằng $\displaystyle\lim_{x \to 0} |x| = 0$.

**Lời giải.** Nhớ lại rằng
$$|x| = \begin{cases} x & \text{nếu } x \ge 0 \\ -x & \text{nếu } x < 0. \end{cases}$$
Vì $|x| = x$ với $x > 0$, ta có
$$\lim_{x \to 0^+} |x| = \lim_{x \to 0^+} x = 0.$$
Với $x < 0$ ta có $|x| = -x$, và do đó
$$\lim_{x \to 0^-} |x| = \lim_{x \to 0^-} (-x) = 0.$$
Vì vậy, theo Định lý 1,
$$\lim_{x \to 0} |x| = 0. \quad \blacksquare$$

Kết quả của Ví dụ 7 trông hoàn toàn hợp lý từ *Hình 3*.

![Hình 3](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_3.png)

*Hình 3.*

### VÍ DỤ 8

Chứng minh rằng $\displaystyle\lim_{x \to 0} \dfrac{|x|}{x}$ không tồn tại.

**Lời giải.** Sử dụng các tính chất rằng $|x| = x$ khi $x > 0$ và $|x| = -x$ khi $x < 0$, ta có
$$\lim_{x \to 0^+} \dfrac{|x|}{x} = \lim_{x \to 0^+} \dfrac{x}{x} = \lim_{x \to 0^+} 1 = 1,$$
$$\lim_{x \to 0^-} \dfrac{|x|}{x} = \lim_{x \to 0^-} \dfrac{-x}{x} = \lim_{x \to 0^-} (-1) = -1.$$
Vì các giới hạn bên phải và bên trái khác nhau, theo Định lý 1 suy ra $\displaystyle\lim_{x \to 0} \dfrac{|x|}{x}$ không tồn tại.

Đồ thị của hàm số $f(x) = |x|/x$ được trình bày trong *Hình 4* và củng cố các giới hạn một phía mà ta vừa tìm được. $\blacksquare$

![Hình 4](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_4.png)

*Hình 4.*

### VÍ DỤ 9

Nếu
$$f(x) = \begin{cases} \sqrt{x - 4} & \text{nếu } x > 4 \\ 8 - 2x & \text{nếu } x < 4 \end{cases}$$
hãy xác định xem $\displaystyle\lim_{x \to 4} f(x)$ có tồn tại hay không.

*(Trong Ví dụ 2.4.4 sẽ chứng tỏ rằng $\displaystyle\lim_{x \to 0^+} \sqrt{x} = 0$.)*

**Lời giải.** Vì $f(x) = \sqrt{x - 4}$ với $x > 4$, ta có
$$\lim_{x \to 4^+} f(x) = \lim_{x \to 4^+} \sqrt{x - 4} = \sqrt{4 - 4} = 0.$$
Vì $f(x) = 8 - 2x$ với $x < 4$, ta có
$$\lim_{x \to 4^-} f(x) = \lim_{x \to 4^-} (8 - 2x) = 8 - 2 \cdot 4 = 0.$$
Các giới hạn bên phải và bên trái bằng nhau. Do đó giới hạn tồn tại và
$$\lim_{x \to 4} f(x) = 0.$$
Đồ thị của $f$ được trình bày trong *Hình 5*. $\blacksquare$

![Hình 5](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_5.png)

*Hình 5.*

### VÍ DỤ 10

Hàm phần nguyên lớn nhất (greatest integer function) được định nghĩa bởi $\llbracket x \rrbracket = \text{số nguyên lớn nhất nhỏ hơn hoặc bằng } x$. (Chẳng hạn, $\llbracket 4 \rrbracket = 4$, $\llbracket 4{,}8 \rrbracket = 4$, $\llbracket \pi \rrbracket = 3$, $\llbracket \sqrt{2} \rrbracket = 1$, $\llbracket -\tfrac{1}{2} \rrbracket = -1$.) Chứng tỏ rằng $\displaystyle\lim_{x \to 3} \llbracket x \rrbracket$ không tồn tại.

*(Các ký hiệu khác cho $\llbracket x \rrbracket$ là $[x]$ và $\lfloor x \rfloor$. Hàm phần nguyên lớn nhất đôi khi được gọi là hàm sàn (floor function).)*

**Lời giải.** Đồ thị của hàm phần nguyên lớn nhất được trình bày trong *Hình 6*. Vì $\llbracket x \rrbracket = 3$ với $3 \le x < 4$, ta có
$$\lim_{x \to 3^+} \llbracket x \rrbracket = \lim_{x \to 3^+} 3 = 3.$$
Vì $\llbracket x \rrbracket = 2$ với $2 \le x < 3$, ta có
$$\lim_{x \to 3^-} \llbracket x \rrbracket = \lim_{x \to 3^-} 2 = 2.$$
Vì các giới hạn một phía này không bằng nhau, $\displaystyle\lim_{x \to 3} \llbracket x \rrbracket$ không tồn tại theo Định lý 1. $\blacksquare$

![Hình 6](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_6.png)

*Hình 6. Hàm phần nguyên lớn nhất*

---

## Định lý Kẹp (The Squeeze Theorem)

Hai định lý sau đây mô tả mối liên hệ giữa giới hạn của các hàm số khi giá trị của một hàm số lớn hơn (hoặc bằng) giá trị của hàm số khác. Chứng minh của chúng có thể được tìm thấy trong Phụ lục F.

### Định lý 2

Nếu $f(x) \le g(x)$ khi $x$ ở gần $a$ (ngoại trừ có thể tại $a$) và giới hạn của $f$ và $g$ đều tồn tại khi $x$ tiến tới $a$, thì
$$\lim_{x \to a} f(x) \le \lim_{x \to a} g(x).$$

### Định lý 3 (Định lý Kẹp — The Squeeze Theorem)

Nếu $f(x) \le g(x) \le h(x)$ khi $x$ ở gần $a$ (ngoại trừ có thể tại $a$) và
$$\lim_{x \to a} f(x) = \lim_{x \to a} h(x) = L$$
thì
$$\lim_{x \to a} g(x) = L.$$

Định lý Kẹp — đôi khi được gọi là Định lý Bánh kẹp (Sandwich Theorem) hoặc Định lý Ép (Pinching Theorem) — được minh họa trong *Hình 7*. Định lý nói rằng nếu $g(x)$ bị kẹp giữa $f(x)$ và $h(x)$ ở gần $a$, và nếu $f$ và $h$ có cùng giới hạn $L$ tại $a$, thì $g$ buộc phải có cùng giới hạn $L$ tại $a$.

![Hình 7](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_7.png)

*Hình 7.*

### VÍ DỤ 11

Chứng tỏ rằng $\displaystyle\lim_{x \to 0} x^2 \sin\dfrac{1}{x} = 0$.

**Lời giải.** Trước hết lưu ý rằng ta không thể viết lại giới hạn này thành tích của hai giới hạn $\displaystyle\lim_{x \to 0} x^2$ và $\displaystyle\lim_{x \to 0} \sin(1/x)$ vì $\displaystyle\lim_{x \to 0} \sin(1/x)$ không tồn tại (xem Ví dụ 2.2.5). Ta có thể tìm giới hạn này bằng cách sử dụng Định lý Kẹp.

Để áp dụng Định lý Kẹp, ta cần tìm một hàm $f$ nhỏ hơn $g(x) = x^2 \sin(1/x)$ và một hàm $h$ lớn hơn $g$ sao cho cả $f(x)$ và $h(x)$ đều tiến tới $0$ khi $x \to 0$. Để làm điều này, ta sử dụng hiểu biết về hàm sin. Vì giá trị sin của bất kỳ số nào cũng nằm giữa $-1$ và $1$, ta có thể viết
$$-1 \le \sin\dfrac{1}{x} \le 1 \qquad (4)$$
Bất đẳng thức vẫn đúng khi nhân với một số dương. Ta biết rằng $x^2 \ge 0$ với mọi $x$, do đó khi nhân hai vế của các bất đẳng thức trong (4) với $x^2$, ta thu được
$$-x^2 \le x^2 \sin\dfrac{1}{x} \le x^2$$
như minh họa trong *Hình 8*. Ta biết rằng
$$\lim_{x \to 0} x^2 = 0 \quad \text{và} \quad \lim_{x \to 0} (-x^2) = 0.$$
Chọn $f(x) = -x^2$, $g(x) = x^2 \sin(1/x)$, và $h(x) = x^2$ trong Định lý Kẹp, ta thu được
$$\lim_{x \to 0} x^2 \sin\dfrac{1}{x} = 0. \quad \blacksquare$$

![Hình 8](../images/17_23_Calculating_Limits_Using_the_Limit_Laws/fig_8.png)

*Hình 8. $y = x^2\sin(1/x)$*

---

## 2.3 Bài tập

1. Cho biết
   $$\lim_{x \to 2} f(x) = 4, \qquad \lim_{x \to 2} g(x) = -2, \qquad \lim_{x \to 2} h(x) = 0.$$
   Hãy tìm các giới hạn có tồn tại. Nếu giới hạn không tồn tại, giải thích vì sao.

   (a) $\displaystyle\lim_{x \to 2} [f(x) + 5g(x)]$

   (b) $\displaystyle\lim_{x \to 2} [g(x)]^3$

   (c) $\displaystyle\lim_{x \to 2} \sqrt{f(x)}$

   (d) $\displaystyle\lim_{x \to 2} \dfrac{3f(x)}{g(x)}$

   (e) $\displaystyle\lim_{x \to 2} \dfrac{g(x)}{h(x)}$

   (f) $\displaystyle\lim_{x \to 2} \dfrac{g(x)h(x)}{f(x)}$

2. Đồ thị của $f$ và $g$ được cho sẵn. Sử dụng chúng để tính từng giới hạn, nếu nó tồn tại. Nếu giới hạn không tồn tại, giải thích vì sao.

   (a) $\displaystyle\lim_{x \to 2} [f(x) + g(x)]$

   (b) $\displaystyle\lim_{x \to 0} [f(x) - g(x)]$

   (c) $\displaystyle\lim_{x \to -1} [f(x)g(x)]$

   (d) $\displaystyle\lim_{x \to 3} \dfrac{f(x)}{g(x)}$

   (e) $\displaystyle\lim_{x \to 2} [x^2 f(x)]$

   (f) $f(-1) + \displaystyle\lim_{x \to -1} g(x)$

**3–9** Tính giới hạn và giải thích từng bước bằng cách chỉ rõ (các) Luật giới hạn thích hợp.

3. $\displaystyle\lim_{x \to 5} (4x^2 - 5x)$

4. $\displaystyle\lim_{x \to -3} (2x^3 + 6x^2 - 9)$

5. $\displaystyle\lim_{v \to 2} (v^2 + 2v)(2v^3 - 5)$

6. $\displaystyle\lim_{t \to 7} \dfrac{3t^2 + 1}{t^2 - 5t + 2}$

7. $\displaystyle\lim_{u \to -2} \sqrt{9 - u^3 + 2u^2}$

8. $\displaystyle\lim_{x \to 3} \sqrt[3]{x + 5}\,(2x^2 - 3x)$

9. $\displaystyle\lim_{t \to -1} \left(\dfrac{2t^5 - t^4}{5t^2 + 4}\right)$

10. (a) Phương trình sau có điểm gì sai?
    $$\dfrac{x^2 + x - 6}{x - 2} = x + 3$$

    (b) Xét theo phần (a), hãy giải thích vì sao phương trình
    $$\lim_{x \to 2} \dfrac{x^2 + x - 6}{x - 2} = \lim_{x \to 2} (x + 3)$$
    lại đúng.

**11–34** Tính giới hạn, nếu nó tồn tại.

11. $\displaystyle\lim_{x \to -2} (3x - 7)$

12. $\displaystyle\lim_{x \to 6} \left(8 - \dfrac{1}{2}x\right)$

13. $\displaystyle\lim_{t \to 4} \dfrac{t^2 - 2t - 8}{t - 4}$

14. $\displaystyle\lim_{x \to \square} \dfrac{x^2 + 3x}{x^2 - x - 12}$ *[Lưu ý: bản gốc PDF bị khuyết giá trị đích của $x$; với $x^2 - x - 12 = (x-4)(x+3)$, hai nghiệm mẫu số là $-3$ và $4$ — xem thêm Bài tập 16.]*

15. $\displaystyle\lim_{x \to 2} \dfrac{x^2 + 5x + 4}{x - 2}$

16. $\displaystyle\lim_{x \to \square} \dfrac{x^2 + 3x}{x^2 - x - 12}$ *[Lưu ý: bản gốc PDF bị khuyết giá trị đích của $x$ — xem Bài tập 14.]*

17. $\displaystyle\lim_{x \to -2} \dfrac{x^2 - x - 6}{3x^2 + 5x - 2}$

18. $\displaystyle\lim_{x \to -5} \dfrac{2x^2 + 9x - 5}{x^2 - 25}$

19. $\displaystyle\lim_{t \to 3} \dfrac{t^3 - 27}{t^2 - 9}$

20. $\displaystyle\lim_{u \to -1} \dfrac{u + 1}{u^3 + 1}$

21. $\displaystyle\lim_{h \to 0} \dfrac{(h - 3)^2 - 9}{h}$

22. $\displaystyle\lim_{x \to 9} \dfrac{9 - x}{3 - \sqrt{x}}$

23. $\displaystyle\lim_{h \to 0} \dfrac{\sqrt{9 + h} - 3}{h}$

24. $\displaystyle\lim_{x \to 2} \dfrac{2 - x}{\sqrt{x + 2} - 2}$

25. $\displaystyle\lim_{x \to \square} \dfrac{x - 1}{x - 3}$ *[Lưu ý: bản gốc PDF bị khuyết giá trị đích của $x$ và có thể bị khuyết dấu phân số/số hạng ở dạng phân thức phức.]*

26. $\displaystyle\lim_{h \to 0} \dfrac{(-2 + h)^{-1} + 2^{-1}}{h}$

27. $\displaystyle\lim_{t \to 0} \dfrac{\sqrt{1 + t} - \sqrt{1 - t}}{t}$

28. $\displaystyle\lim_{t \to 0} \left(\dfrac{1}{t} - \dfrac{1}{t^2 + t}\right)$

29. $\displaystyle\lim_{x \to 16} \dfrac{4 - \sqrt{x}}{16x - x^2}$

30. $\displaystyle\lim_{x \to 2} \dfrac{x^2 - 4x + 4}{x^4 - 3x^2 - 4}$

31. $\displaystyle\lim_{t \to 0} \left(\dfrac{1}{t\sqrt{1 + t}} - \dfrac{1}{t}\right)$

32. $\displaystyle\lim_{x \to -4} \dfrac{\sqrt{x^2 + 9} - 5}{x + 4}$

33. $\displaystyle\lim_{h \to 0} \dfrac{(x + h)^3 - x^3}{h}$

34. $\displaystyle\lim_{h \to 0} \dfrac{\dfrac{1}{(x + h)^2} - \dfrac{1}{x^2}}{h}$

35. (a) Ước lượng giá trị của $\displaystyle\lim_{x \to 0} \dfrac{x}{\sqrt{1 + 3x} - 1}$ bằng cách vẽ đồ thị hàm số $f(x) = x/(\sqrt{1 + 3x} - 1)$.

    (b) Lập bảng giá trị của $f(x)$ với $x$ gần $0$ và đoán giá trị của giới hạn.

    (c) Sử dụng các Luật giới hạn để chứng minh dự đoán của bạn là đúng.

36. (a) Sử dụng đồ thị của $f(x) = \sqrt{3 + x} - \sqrt{3}$ *[Lưu ý: bản gốc PDF bị khuyết mẫu số của $f(x)$]* để ước lượng giá trị của $\displaystyle\lim_{x \to 0} f(x)$ đến hai chữ số thập phân.

    (b) Sử dụng bảng giá trị của $f(x)$ để ước lượng giới hạn đến bốn chữ số thập phân.

    (c) Sử dụng các Luật giới hạn để tìm giá trị chính xác của giới hạn.

37. Sử dụng Định lý Kẹp để chứng tỏ rằng
    $$\lim_{x \to 0} x^2 \cos\dfrac{20}{x} = 0.$$
    Minh họa bằng cách vẽ đồ thị các hàm $f(x) = -x^2$, $g(x) = x^2 \cos(20/x)$, và $h(x) = x^2$ trên cùng một màn hình.

38. Sử dụng Định lý Kẹp để chứng tỏ rằng
    $$\lim_{x \to 0} \sqrt{x^3 + x^2} \sin\dfrac{\pi}{x} = 0$$
    *(Lưu ý: ký hiệu $\pi/$ hoặc $1/$ trong $\sin$ bị mờ trong bản gốc PDF; kết quả đúng cho cả $\sin(\pi/x)$ lẫn $\sin(1/x)$).* Minh họa bằng cách vẽ đồ thị các hàm $f$, $g$, và $h$ (theo ký hiệu của Định lý Kẹp) trên cùng một màn hình.

39. Nếu $4x - 9 \le f(x) \le x^2 - 4x + 7$ với $x \ge 0$, hãy tìm $\displaystyle\lim_{x \to 4} f(x)$.

40. Nếu $2x \le g(x) \le x^4 - x^2 + 2$ với mọi $x$, hãy tính $\displaystyle\lim_{x \to 1} g(x)$.

41. Chứng minh rằng $\displaystyle\lim_{x \to 0} x^4 \cos\dfrac{2}{x} = 0$.

42. Chứng minh rằng $\displaystyle\lim_{x \to 0^+} \sqrt{x}\, e^{\sin(\pi/x)} = 0$.

**43–48** Tìm giới hạn, nếu nó tồn tại. Nếu giới hạn không tồn tại, giải thích vì sao.

43. $\displaystyle\lim_{x \to -4} (|x + 4| - 2x)$

44. $\displaystyle\lim_{x \to \square} \dfrac{\square}{2x + 8}$ *[Lưu ý: bản gốc PDF chỉ trích xuất được phần cận và mẫu số `x -> ... 2x + 8`, bị khuyết tử số và giá trị đích của $x$.]*

45. $\displaystyle\lim_{x \to 0{,}5^-} \dfrac{2x - 1}{|2x^3 - x^2|}$

46. $\displaystyle\lim_{x \to -2} \dfrac{2 - |x|}{2 + x}$

47. $\displaystyle\lim_{x \to 0^-} \left(\dfrac{1}{x} - \cdots\right)$ *[Lưu ý: bản gốc PDF bị khuyết số hạng sau dấu trừ trong ngoặc.]*

48. $\displaystyle\lim_{x \to 0^+} \left(\dfrac{1}{x} - \cdots\right)$ *[Lưu ý: bản gốc PDF bị khuyết số hạng sau dấu trừ trong ngoặc.]*

49. **Hàm dấu (The Signum Function)** Hàm dấu (signum hoặc sign), ký hiệu là $\operatorname{sgn}$, được định nghĩa bởi
    $$\operatorname{sgn} x = \begin{cases} -1 & \text{nếu } x < 0 \\ 0 & \text{nếu } x = 0 \\ 1 & \text{nếu } x > 0. \end{cases}$$

    (a) Phác họa đồ thị của hàm số này.

    (b) Tìm từng giới hạn sau hoặc giải thích vì sao nó không tồn tại.

    (i) $\displaystyle\lim_{x \to 0^+} \operatorname{sgn} x$ \quad (ii) $\displaystyle\lim_{x \to 0^-} \operatorname{sgn} x$ \quad (iii) $\displaystyle\lim_{x \to 0} \operatorname{sgn} x$ \quad (iv) $\displaystyle\lim_{x \to 0} |\operatorname{sgn} x|$

50. Cho $g(x) = \operatorname{sgn}(\sin x)$.

    (a) Tìm từng giới hạn sau hoặc giải thích vì sao nó không tồn tại.

    (i) $\displaystyle\lim_{x \to 0^+} g(x)$ \quad (ii) $\displaystyle\lim_{x \to 0^-} g(x)$ \quad (iii) $\displaystyle\lim_{x \to 0} g(x)$ \quad (iv) $\displaystyle\lim_{x \to \pi^+} g(x)$ \quad (v) $\displaystyle\lim_{x \to \pi^-} g(x)$ \quad (vi) $\displaystyle\lim_{x \to \pi} g(x)$

    (b) Với những giá trị nào của $a$ thì $\displaystyle\lim_{x \to a} g(x)$ không tồn tại?

    (c) Phác họa đồ thị của $g$.

51. Cho $g(x) = \dfrac{x^2 + x - 6}{|x - 2|}$.

    (a) Tìm (i) $\displaystyle\lim_{x \to 2^+} g(x)$ \quad (ii) $\displaystyle\lim_{x \to 2^-} g(x)$

    (b) $\displaystyle\lim_{x \to 2} g(x)$ có tồn tại không?

    (c) Phác họa đồ thị của $g$.

52. Cho
    $$f(x) = \begin{cases} x^2 + 1 & \text{nếu } x < 1 \\ (x - 2)^2 & \text{nếu } x \ge 1. \end{cases}$$

    (a) Tìm $\displaystyle\lim_{x \to 1^-} f(x)$ và $\displaystyle\lim_{x \to 1^+} f(x)$.

    (b) $\displaystyle\lim_{x \to 1} f(x)$ có tồn tại không?

    (c) Phác họa đồ thị của $f$.

53. Cho
    $$B(t) = \begin{cases} 4 - \dfrac{1}{2}t & \text{nếu } t < 2 \\ \sqrt{t + c} & \text{nếu } t \ge 2. \end{cases}$$
    Tìm giá trị của $c$ sao cho $\displaystyle\lim_{t \to 2} B(t)$ tồn tại.

54. Cho hàm số từng khúc (piecewise function) $g(x)$ với các điều kiện: khi $x < 1$; khi $x = 1$; khi $1 < x \le 2$; khi $x > 2$ *(Lưu ý: bản gốc PDF bị gộp/khuyết giá trị ở bốn nhánh biểu thức của $g(x)$, chỉ còn chuỗi ký tự `2 - x^2`, `x - 3`)*.

    (a) Tính từng đại lượng sau, nếu nó tồn tại.

    (i) $\displaystyle\lim_{x \to 1^-} g(x)$ \quad (ii) $\displaystyle\lim_{x \to 1} g(x)$ \quad (iii) $g(1)$ \quad (iv) $\displaystyle\lim_{x \to 2^-} g(x)$ \quad (v) $\displaystyle\lim_{x \to 2^+} g(x)$ \quad (vi) $\displaystyle\lim_{x \to 2} g(x)$

    (b) Phác họa đồ thị của $g$.

55. (a) Nếu ký hiệu $\llbracket \ \rrbracket$ biểu thị hàm phần nguyên lớn nhất đã định nghĩa trong Ví dụ 10, hãy tính:

    (i) $\displaystyle\lim_{x \to -2^+} \llbracket x \rrbracket$ \quad (ii) $\displaystyle\lim_{x \to -2} \llbracket x \rrbracket$ \quad (iii) $\displaystyle\lim_{x \to -2{,}4} \llbracket x \rrbracket$

    (b) Nếu $n$ là một số nguyên, hãy tính:

    (i) $\displaystyle\lim_{x \to n^-} \llbracket x \rrbracket$ \quad (ii) $\displaystyle\lim_{x \to n^+} \llbracket x \rrbracket$

    (c) Với những giá trị nào của $a$ thì $\displaystyle\lim_{x \to a} \llbracket x \rrbracket$ tồn tại?

56. Cho $f(x) = \llbracket \cos x \rrbracket$, $-\pi \le x \le \pi$.

    (a) Phác họa đồ thị của $f$.

    (b) Tính từng giới hạn sau, nếu nó tồn tại.

    (i) $\displaystyle\lim_{x \to 0} f(x)$ \quad (ii) $\displaystyle\lim_{x \to (\pi/2)^-} f(x)$ \quad (iii) $\displaystyle\lim_{x \to (\pi/2)^+} f(x)$ \quad (iv) $\displaystyle\lim_{x \to \pi/2} f(x)$

    (c) Với những giá trị nào của $a$ thì $\displaystyle\lim_{x \to a} f(x)$ tồn tại?

57. Nếu $f(x) = \llbracket x \rrbracket + \llbracket -x \rrbracket$, hãy chứng tỏ rằng $\displaystyle\lim_{x \to 2} f(x)$ tồn tại nhưng không bằng $f(2)$.

58. Trong thuyết tương đối, công thức co Lorentz
    $$L = L_0\sqrt{1 - v^2/c^2}$$
    biểu diễn chiều dài $L$ của một vật theo vận tốc $v$ của nó đối với một người quan sát, trong đó $L_0$ là chiều dài của vật khi đứng yên và $c$ là tốc độ ánh sáng. Hãy tìm $\displaystyle\lim_{v \to c^-} L$ và giải thích kết quả. Vì sao cần phải lấy giới hạn bên trái?

59. Nếu $p$ là một đa thức, hãy chứng tỏ rằng $\displaystyle\lim_{x \to a} p(x) = p(a)$.

60. Nếu $r$ là một hàm hữu tỷ, hãy sử dụng Bài tập 59 để chứng tỏ rằng $\displaystyle\lim_{x \to a} r(x) = r(a)$ với mọi số $a$ thuộc miền xác định của $r$.

61. Nếu $\displaystyle\lim_{x \to 1} \dfrac{f(x) - 8}{x - 1} = 10$, hãy tìm $\displaystyle\lim_{x \to 1} f(x)$.

62. Nếu $\displaystyle\lim_{x \to 0} \dfrac{f(x)}{x^2} = 5$, hãy tìm các giới hạn sau.

    (a) $\displaystyle\lim_{x \to 0} f(x)$ \qquad (b) $\displaystyle\lim_{x \to 0} \dfrac{f(x)}{x}$ *(Lưu ý: bản gốc PDF bị khuyết mẫu số $x$ ở phần (b).)*

63. Nếu
    $$f(x) = \begin{cases} x^2 & \text{nếu } x \text{ là số hữu tỷ} \\ \square & \text{nếu } x \text{ là số vô tỷ} \end{cases}$$
    *(Lưu ý: bản gốc PDF bị khuyết giá trị tại nhánh $x$ vô tỷ)*, hãy chứng minh rằng $\displaystyle\lim_{x \to 0} f(x) = 0$.

64. Hãy chỉ ra bằng một ví dụ rằng $\displaystyle\lim_{x \to a} [f(x) + g(x)]$ có thể tồn tại ngay cả khi cả $\displaystyle\lim_{x \to a} f(x)$ lẫn $\displaystyle\lim_{x \to a} g(x)$ đều không tồn tại.

65. Hãy chỉ ra bằng một ví dụ rằng $\displaystyle\lim_{x \to a} [f(x)g(x)]$ có thể tồn tại ngay cả khi cả $\displaystyle\lim_{x \to a} f(x)$ lẫn $\displaystyle\lim_{x \to a} g(x)$ đều không tồn tại.

66. Tính $\displaystyle\lim_{x \to 2} \dfrac{\sqrt{6 - x} - 2}{\sqrt{3 - x} - 1}$.

67. Có tồn tại số $a$ sao cho
    $$\lim_{x \to -2} \dfrac{3x^2 + ax + a + 3}{x^2 + x - 2}$$
    tồn tại hay không? Nếu có, hãy tìm giá trị của $a$ và giá trị của giới hạn đó.

68. Hình vẽ cho thấy một đường tròn cố định $C_1$ có phương trình $(x - 1)^2 + y^2 = 1$ và một đường tròn thu nhỏ $C_2$ có bán kính $r$ và tâm tại gốc tọa độ. $P$ là điểm $(0, r)$, $Q$ là giao điểm phía trên của hai đường tròn, và $R$ là giao điểm của đường thẳng $PQ$ với trục $x$. Điều gì xảy ra với $R$ khi $C_2$ thu nhỏ lại, tức là khi $r \to 0^+$?
