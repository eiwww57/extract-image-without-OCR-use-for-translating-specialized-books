# 2.6 Giới hạn ở vô cực; Đường tiệm cận ngang (Limits at Infinity; Horizontal Asymptotes)

Trong các Mục 2.2 và 2.4, chúng ta đã khảo sát các giới hạn vô cực và đường tiệm cận đứng của một đường cong $y=f(x)$. Khi đó, ta cho $x$ tiến tới một số và kết quả là giá trị của $y$ trở nên lớn tùy ý (dương hoặc âm). Trong mục này, ta cho $x$ trở nên lớn tùy ý (dương hoặc âm) và xem điều gì xảy ra với $y$.

## Giới hạn ở vô cực và Đường tiệm cận ngang (Limits at Infinity and Horizontal Asymptotes)

Hãy bắt đầu bằng việc khảo sát hành vi của hàm số (function) $f$ xác định bởi
$$f(x)=\dfrac{x^{2}-1}{x^{2}+1}$$
khi $x$ trở nên lớn. Bảng dưới đây cho các giá trị của hàm số này chính xác đến sáu chữ số thập phân, và đồ thị của $f$ được vẽ bằng máy tính trong *Hình 1*.

![Hình 1](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_1.png)

*Hình 1.*

*Hình 1.* $y=\dfrac{x^{2}-1}{x^{2}+1}$ và đường tiệm cận ngang $y=1$.

| $x$ | $f(x)$ |
| :--- | :--- |
| $0$ | $-1$ |
| $\pm 1$ | $0$ |
| $\pm 2$ | $0.600000$ |
| $\pm 3$ | $0.800000$ |
| $\pm 4$ | $0.882353$ |
| $\pm 5$ | $0.923077$ |
| $\pm 10$ | $0.980198$ |
| $\pm 50$ | $0.999200$ |
| $\pm 100$ | $0.999800$ |
| $\pm 1000$ | $0.999998$ |

Bạn có thể thấy rằng khi $x$ càng lúc càng lớn, các giá trị của $f(x)$ càng lúc càng gần $1$. (Đồ thị của $f$ tiến gần đường thẳng nằm ngang $y=1$ khi ta nhìn về bên phải.) Thực tế, có vẻ như ta có thể làm cho các giá trị của $f(x)$ gần $1$ tùy ý bằng cách lấy $x$ đủ lớn. Tình huống này được biểu diễn bằng ký hiệu như sau:
$$\lim_{x\to\infty}\dfrac{x^{2}-1}{x^{2}+1}=1$$

Nói chung, ta dùng ký hiệu
$$\lim_{x\to\infty} f(x)=L$$
để chỉ ra rằng các giá trị của $f(x)$ tiến tới $L$ khi $x$ ngày càng lớn.

### Định nghĩa 1 (Định nghĩa trực quan về giới hạn ở vô cực)

Giả sử $f$ là hàm số xác định trên một khoảng $(a,\infty)$. Khi đó
$$\lim_{x\to\infty} f(x)=L$$
có nghĩa là các giá trị của $f(x)$ có thể được làm cho gần $L$ tùy ý bằng cách đòi hỏi $x$ đủ lớn.

Một ký hiệu khác cho $\lim_{x\to\infty} f(x)=L$ là $f(x)\to L$ khi $x\to\infty$.

Ký hiệu $\infty$ không biểu thị một con số. Tuy nhiên, biểu thức $\lim_{x\to\infty} f(x)=L$ thường được đọc là “giới hạn (limit) của $f(x)$ khi $x$ tiến tới vô cực bằng $L$”, hoặc “giới hạn của $f(x)$ khi $x$ trở nên vô hạn bằng $L$”, hoặc “giới hạn của $f(x)$ khi $x$ tăng không bị chặn bằng $L$”. Ý nghĩa của các cụm từ đó được cho bởi Định nghĩa 1. Một định nghĩa chính xác hơn, tương tự định nghĩa $\varepsilon,\delta$ ở Mục 2.4, được trình bày ở cuối mục này.

Minh họa hình học của Định nghĩa 1 được thể hiện trong *Hình 2*. Chú ý rằng có nhiều cách để đồ thị của $f$ tiến tới đường thẳng $y=L$ (được gọi là **đường tiệm cận ngang (horizontal asymptote)**) khi ta nhìn về phía cực phải của mỗi đồ thị.

![Hình 2](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_2.png)

*Hình 2.*

*Hình 2.* Các ví dụ minh họa $\lim_{x\to\infty} f(x)=L$.

Quay lại *Hình 1*, ta thấy rằng với các giá trị âm có trị tuyệt đối lớn của $x$, các giá trị của $f(x)$ cũng gần $1$. Bằng cách cho $x$ giảm qua các giá trị âm không bị chặn, ta có thể làm cho $f(x)$ gần $1$ tùy ý. Điều này được biểu diễn bằng cách viết
$$\lim_{x\to -\infty}\dfrac{x^{2}-1}{x^{2}+1}=1$$

Định nghĩa tổng quát như sau.

### Định nghĩa 2

Giả sử $f$ là hàm số xác định trên một khoảng $(-\infty,a)$. Khi đó
$$\lim_{x\to -\infty} f(x)=L$$
có nghĩa là các giá trị của $f(x)$ có thể được làm cho gần $L$ tùy ý bằng cách đòi hỏi $x$ âm đủ lớn về trị tuyệt đối.

Một lần nữa, ký hiệu $-\infty$ không biểu thị một con số, nhưng biểu thức $\lim_{x\to -\infty} f(x)=L$ thường được đọc là “giới hạn của $f(x)$ khi $x$ tiến tới âm vô cực bằng $L$”. Định nghĩa 2 được minh họa trong *Hình 3*. Chú ý rằng đồ thị tiến gần đường thẳng $y=L$ khi ta nhìn về phía cực trái của mỗi đồ thị.

![Hình 3](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_3.png)

*Hình 3.*

*Hình 3.* Các ví dụ minh họa $\lim_{x\to -\infty} f(x)=L$.

### Định nghĩa 3

Đường thẳng $y=L$ được gọi là **đường tiệm cận ngang** của đường cong $y=f(x)$ nếu hoặc
$$\lim_{x\to\infty} f(x)=L \qquad \text{hoặc} \qquad \lim_{x\to -\infty} f(x)=L$$

Chẳng hạn, đường cong minh họa trong *Hình 1* có đường thẳng $y=1$ là một đường tiệm cận ngang vì
$$\lim_{x\to\infty}\dfrac{x^{2}-1}{x^{2}+1}=1$$

Một ví dụ về đường cong có hai đường tiệm cận ngang là $y=\tan^{-1}x$. (Xem *Hình 4*.) Thật vậy,
$$\lim_{x\to -\infty}\tan^{-1}x=-\dfrac{\pi}{2} \qquad \lim_{x\to\infty}\tan^{-1}x=\dfrac{\pi}{2} \qquad (4)$$
nên cả hai đường thẳng $y=-\pi/2$ và $y=\pi/2$ đều là đường tiệm cận ngang. (Điều này suy ra từ việc các đường thẳng $x=\pm\pi/2$ là các **đường tiệm cận đứng (vertical asymptotes)** của đồ thị hàm tang.)

![Hình 4](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_4.png)

*Hình 4.*

*Hình 4.* $y=\tan^{-1}x$.

### VÍ DỤ 1

Tìm các giới hạn vô cực, giới hạn ở vô cực và các đường tiệm cận (asymptotes) cho hàm số $f$ có đồ thị được cho trong *Hình 5*.

![Hình 5](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_5.png)

*Hình 5.*

**Lời giải.** Ta thấy các giá trị của $f(x)$ trở nên lớn khi $x\to -1$ từ cả hai phía, nên
$$\lim_{x\to -1} f(x)=\infty$$
Chú ý rằng $f(x)$ trở nên âm lớn về trị tuyệt đối khi $x$ tiến tới $2$ từ bên trái, nhưng dương lớn khi $x$ tiến tới $2$ từ bên phải. Vậy
$$\lim_{x\to 2^{-}} f(x)=-\infty \qquad \text{và} \qquad \lim_{x\to 2^{+}} f(x)=\infty$$
Do đó cả hai đường thẳng $x=-1$ và $x=2$ đều là đường tiệm cận đứng.

Khi $x$ trở nên lớn, có vẻ như $f(x)$ tiến tới $4$. Nhưng khi $x$ giảm qua các giá trị âm, $f(x)$ tiến tới $2$. Vậy
$$\lim_{x\to\infty} f(x)=4 \qquad \text{và} \qquad \lim_{x\to -\infty} f(x)=2$$
Điều này có nghĩa là cả $y=4$ và $y=2$ đều là đường tiệm cận ngang. $\blacksquare$

### VÍ DỤ 2

Tìm $\lim_{x\to\infty}\dfrac{1}{x}$ và $\lim_{x\to -\infty}\dfrac{1}{x}$.

**Lời giải.** Quan sát thấy khi $x$ lớn thì $1/x$ nhỏ. Chẳng hạn,
$$\dfrac{1}{100}=0.01 \qquad \dfrac{1}{10{,}000}=0.0001 \qquad \dfrac{1}{1{,}000{,}000}=0.000001$$
Thực tế, bằng cách lấy $x$ đủ lớn, ta có thể làm cho $1/x$ gần $0$ tùy ý. Do đó, theo Định nghĩa 1, ta có
$$\lim_{x\to\infty}\dfrac{1}{x}=0$$
Lập luận tương tự cho thấy khi $x$ âm lớn về trị tuyệt đối thì $1/x$ âm nhỏ về trị tuyệt đối, nên ta cũng có
$$\lim_{x\to -\infty}\dfrac{1}{x}=0$$
Suy ra đường thẳng $y=0$ (trục $x$) là một đường tiệm cận ngang của đường cong $y=1/x$. (Đây là một đường hyperbol; xem *Hình 6*.) $\blacksquare$

![Hình 6](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_6.png)

*Hình 6.*

*Hình 6.* $\lim_{x\to\infty}\dfrac{1}{x}=0$, $\lim_{x\to -\infty}\dfrac{1}{x}=0$.

## Tính giới hạn ở vô cực (Evaluating Limits at Infinity)

Hầu hết các Luật giới hạn (Limit Laws) đã nêu trong Mục 2.3 cũng đúng đối với giới hạn ở vô cực. Có thể chứng minh rằng các Luật giới hạn liệt kê ở Mục 2.3 (ngoại trừ Luật 10 và Luật 11) vẫn hợp lệ nếu thay “$x\to a$” bằng “$x\to\infty$” hoặc “$x\to -\infty$”. Đặc biệt, nếu kết hợp Luật 6 và Luật 7 với các kết quả của Ví dụ 2, ta thu được quy tắc quan trọng sau để tính giới hạn.

### Định lý 5

Nếu $r>0$ là một số hữu tỷ, thì
$$\lim_{x\to\infty}\dfrac{1}{x^{r}}=0$$
Nếu $r>0$ là một số hữu tỷ sao cho $x^{r}$ xác định với mọi $x$, thì
$$\lim_{x\to -\infty}\dfrac{1}{x^{r}}=0$$

### VÍ DỤ 3

Tính giới hạn sau và chỉ rõ những tính chất nào của giới hạn được sử dụng ở mỗi bước.
$$\lim_{x\to\infty}\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}$$

**Lời giải.** Khi $x$ trở nên lớn, cả tử số và mẫu số đều trở nên lớn, nên không hiển nhiên tỷ số của chúng sẽ ra sao. Ta cần thực hiện một số biến đổi đại số sơ bộ. Để tính giới hạn ở vô cực của bất kỳ hàm hữu tỷ nào, trước tiên ta chia cả tử số và mẫu số cho lũy thừa bậc cao nhất của $x$ xuất hiện ở mẫu số. (Ta có thể giả sử $x\neq 0$, vì ta chỉ quan tâm đến các giá trị lớn của $x$.) Trong trường hợp này, lũy thừa bậc cao nhất của $x$ ở mẫu số là $x^{2}$, nên ta có
$$\begin{aligned}
\lim_{x\to\infty}\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}
&=\lim_{x\to\infty}\dfrac{\dfrac{3x^{2}-x-2}{x^{2}}}{\dfrac{5x^{2}+4x+1}{x^{2}}}
=\lim_{x\to\infty}\dfrac{3-\dfrac{1}{x}-\dfrac{2}{x^{2}}}{5+\dfrac{4}{x}+\dfrac{1}{x^{2}}}\\
&=\dfrac{\lim_{x\to\infty}\left(3-\dfrac{1}{x}-\dfrac{2}{x^{2}}\right)}{\lim_{x\to\infty}\left(5+\dfrac{4}{x}+\dfrac{1}{x^{2}}\right)} \qquad\text{(theo Luật giới hạn 5)}\\
&=\dfrac{\lim_{x\to\infty}3-\lim_{x\to\infty}\dfrac{1}{x}-2\lim_{x\to\infty}\dfrac{1}{x^{2}}}{\lim_{x\to\infty}5+4\lim_{x\to\infty}\dfrac{1}{x}+\lim_{x\to\infty}\dfrac{1}{x^{2}}} \qquad\text{(theo các Luật 1, 2 và 3)}\\
&=\dfrac{3-0-0}{5+0+0} \qquad\text{(theo Luật 8 và Định lý 5)}\\
&=\dfrac{3}{5}
\end{aligned}$$
Một phép tính tương tự cho thấy giới hạn khi $x\to -\infty$ cũng bằng $\dfrac{3}{5}$. *Hình 7* minh họa các kết quả tính toán này bằng cách cho thấy đồ thị của hàm hữu tỷ đã cho tiến tới đường tiệm cận ngang $y=\dfrac{3}{5}=0.6$ như thế nào. $\blacksquare$

![Hình 7](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_7.png)

*Hình 7.*

*Hình 7.* $y=\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}$.

### VÍ DỤ 4

Tìm các đường tiệm cận ngang của đồ thị hàm số $f(x)=\dfrac{\sqrt{2x^{2}+1}}{3x-5}$.

**Lời giải.** Chia cả tử số và mẫu số cho $x$ (là lũy thừa bậc cao nhất của $x$ ở mẫu số) và sử dụng các tính chất của giới hạn, ta có
$$\begin{aligned}
\lim_{x\to\infty}\dfrac{\sqrt{2x^{2}+1}}{3x-5}
&=\lim_{x\to\infty}\dfrac{\dfrac{\sqrt{2x^{2}+1}}{x}}{\dfrac{3x-5}{x}}
=\lim_{x\to\infty}\dfrac{\sqrt{\dfrac{2x^{2}+1}{x^{2}}}}{3-\dfrac{5}{x}} \qquad\text{(vì }\sqrt{x^{2}}=x\text{ với }x>0\text{)}\\
&=\dfrac{\lim_{x\to\infty}\sqrt{2+\dfrac{1}{x^{2}}}}{\lim_{x\to\infty}\left(3-\dfrac{5}{x}\right)}
=\dfrac{\sqrt{\lim_{x\to\infty}2+\lim_{x\to\infty}\dfrac{1}{x^{2}}}}{\lim_{x\to\infty}3-5\lim_{x\to\infty}\dfrac{1}{x}}
=\dfrac{\sqrt{2+0}}{3-5\cdot 0}=\dfrac{\sqrt{2}}{3}
\end{aligned}$$
Do đó đường thẳng $y=\sqrt{2}/3$ là một đường tiệm cận ngang của đồ thị hàm $f$.

Khi tính giới hạn lúc $x\to -\infty$, ta phải nhớ rằng với $x<0$, ta có $\sqrt{x^{2}}=|x|=-x$. Vì vậy khi chia tử số cho $x$, với $x<0$ ta được
$$\dfrac{\sqrt{2x^{2}+1}}{x}=\dfrac{\sqrt{2x^{2}+1}}{-\sqrt{x^{2}}}=-\sqrt{\dfrac{2x^{2}+1}{x^{2}}}=-\sqrt{2+\dfrac{1}{x^{2}}}$$
Do đó
$$\lim_{x\to -\infty}\dfrac{\sqrt{2x^{2}+1}}{3x-5}=\lim_{x\to -\infty}\dfrac{-\sqrt{2+\dfrac{1}{x^{2}}}}{3-\dfrac{5}{x}}=\dfrac{-\sqrt{2+\lim_{x\to -\infty}\dfrac{1}{x^{2}}}}{3-5\lim_{x\to -\infty}\dfrac{1}{x}}=-\dfrac{\sqrt{2}}{3}$$
Vậy đường thẳng $y=-\sqrt{2}/3$ cũng là một đường tiệm cận ngang. Xem *Hình 8*. $\blacksquare$

![Hình 8](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_8.png)

*Hình 8.*

*Hình 8.* $y=\dfrac{\sqrt{2x^{2}+1}}{3x-5}$.

### VÍ DỤ 5

Tính $\lim_{x\to\infty}\bigl(\sqrt{x^{2}+1}-x\bigr)$.

**Lời giải.** Vì cả $\sqrt{x^{2}+1}$ và $x$ đều lớn khi $x$ lớn, nên khó thấy điều gì xảy ra với hiệu của chúng, do đó ta dùng đại số để viết lại hàm số. (Ta có thể xem hàm đã cho có mẫu số bằng $1$.) Trước tiên ta nhân tử số và mẫu số với biểu thức căn liên hợp:
$$\begin{aligned}
\lim_{x\to\infty}\bigl(\sqrt{x^{2}+1}-x\bigr)
&=\lim_{x\to\infty}\bigl(\sqrt{x^{2}+1}-x\bigr)\dfrac{\sqrt{x^{2}+1}+x}{\sqrt{x^{2}+1}+x}\\
&=\lim_{x\to\infty}\dfrac{(x^{2}+1)-x^{2}}{\sqrt{x^{2}+1}+x}
=\lim_{x\to\infty}\dfrac{1}{\sqrt{x^{2}+1}+x}
\end{aligned}$$
Chú ý rằng mẫu số của biểu thức cuối cùng này ($\sqrt{x^{2}+1}+x$) trở nên lớn khi $x\to\infty$ (nó lớn hơn $x$). Vậy
$$\lim_{x\to\infty}\bigl(\sqrt{x^{2}+1}-x\bigr)=\lim_{x\to\infty}\dfrac{1}{\sqrt{x^{2}+1}+x}=0$$
*Hình 9* minh họa kết quả này. $\blacksquare$

![Hình 9](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_9.png)

*Hình 9.*

*Hình 9.* $y=\sqrt{x^{2}+1}-x$.

> **Chiến lược giải quyết vấn đề (PS):** Chiến lược giải quyết vấn đề cho các Ví dụ 6 và 7 là *đưa thêm một yếu tố phụ* (xem *Các nguyên tắc giải quyết vấn đề* sau Chương 1). Ở đây, yếu tố phụ trợ được đưa thêm vào là biến mới $t$.

### VÍ DỤ 6

Tính $\lim_{x\to 2^{+}}\arctan\left(\dfrac{1}{x-2}\right)$.

**Lời giải.** Nếu đặt $t=1/(x-2)$, ta biết rằng $t\to\infty$ khi $x\to 2^{+}$. Do đó, theo phương trình thứ hai trong (4), ta có
$$\lim_{x\to 2^{+}}\arctan\left(\dfrac{1}{x-2}\right)=\lim_{t\to\infty}\arctan t=\dfrac{\pi}{2} \qquad \blacksquare$$

Đồ thị của hàm mũ tự nhiên (natural exponential function) $y=e^{x}$ có đường thẳng $y=0$ (trục $x$) làm đường tiệm cận ngang. (Điều này cũng đúng với bất kỳ hàm mũ (exponential function) nào có cơ số $b>1$.) Thực tế, từ đồ thị trong *Hình 10* và bảng giá trị tương ứng, ta thấy rằng
$$\lim_{x\to -\infty} e^{x}=0 \qquad (6)$$
Chú ý rằng các giá trị của $e^{x}$ tiến tới $0$ rất nhanh.

![Hình 10](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_10.png)

*Hình 10.*

| $x$ | $e^{x}$ |
| :--- | :--- |
| $0$ | $1.00000$ |
| $-1$ | $0.36788$ |
| $-2$ | $0.13534$ |
| $-3$ | $0.04979$ |
| $-5$ | $0.00674$ |
| $-8$ | $0.00034$ |
| $-10$ | $0.00005$ |

*Hình 10.* $y=e^{x}$.

### VÍ DỤ 7

Tính $\lim_{x\to 0^{-}} e^{1/x}$.

**Lời giải.** Nếu đặt $t=1/x$, ta biết rằng $t\to -\infty$ khi $x\to 0^{-}$. Do đó, theo (6),
$$\lim_{x\to 0^{-}} e^{1/x}=\lim_{t\to -\infty} e^{t}=0$$
(Xem Bài tập 81.) $\blacksquare$

### VÍ DỤ 8

Tính $\lim_{x\to\infty}\sin x$.

**Lời giải.** Khi $x$ tăng, các giá trị của $\sin x$ dao động giữa $1$ và $-1$ vô số lần và do đó chúng không tiến tới bất kỳ một số xác định nào. Vậy $\lim_{x\to\infty}\sin x$ không tồn tại. $\blacksquare$

## Giới hạn vô cực ở vô cực (Infinite Limits at Infinity)

Ký hiệu
$$\lim_{x\to\infty} f(x)=\infty$$
được dùng để chỉ ra rằng các giá trị của $f(x)$ trở nên lớn khi $x$ trở nên lớn. Ý nghĩa tương tự được gắn cho các ký hiệu sau:
$$\lim_{x\to -\infty} f(x)=\infty \qquad \lim_{x\to\infty} f(x)=-\infty \qquad \lim_{x\to -\infty} f(x)=-\infty$$

### VÍ DỤ 9

Tìm $\lim_{x\to\infty} x^{3}$ và $\lim_{x\to -\infty} x^{3}$.

**Lời giải.** Khi $x$ trở nên lớn, $x^{3}$ cũng trở nên lớn. Chẳng hạn,
$$10^{3}=1000 \qquad 100^{3}=1{,}000{,}000 \qquad 1000^{3}=1{,}000{,}000{,}000$$
Thực tế, ta có thể làm cho $x^{3}$ lớn tùy ý bằng cách đòi hỏi $x$ đủ lớn. Do đó ta có thể viết
$$\lim_{x\to\infty} x^{3}=\infty$$
Tương tự, khi $x$ âm lớn về trị tuyệt đối thì $x^{3}$ cũng vậy. Vậy
$$\lim_{x\to -\infty} x^{3}=-\infty$$
Các phát biểu giới hạn này cũng có thể thấy từ đồ thị của $y=x^{3}$ trong *Hình 11*. $\blacksquare$

![Hình 11](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_11.png)

*Hình 11.*

*Hình 11.* $\lim_{x\to\infty} x^{3}=\infty$, $\lim_{x\to -\infty} x^{3}=-\infty$.

Nhìn vào *Hình 10*, ta thấy rằng $\lim_{x\to\infty} e^{x}=\infty$ nhưng, như *Hình 12* chứng tỏ, $y=e^{x}$ trở nên lớn khi $x\to\infty$ với tốc độ nhanh hơn nhiều so với $y=x^{3}$.

![Hình 12](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_12.png)

*Hình 12.*

*Hình 12.* $e^{x}$ lớn hơn $x^{3}$ rất nhiều khi $x$ lớn.

### VÍ DỤ 10

Tìm $\lim_{x\to\infty}(x^{2}-x)$.

**Lời giải.** Luật giới hạn 2 nói rằng giới hạn của một hiệu bằng hiệu các giới hạn, với điều kiện các giới hạn đó tồn tại. Ta không thể dùng Luật 2 ở đây vì
$$\lim_{x\to\infty} x^{2}=\infty \qquad \text{và} \qquad \lim_{x\to\infty} x=\infty$$
Nói chung, các Luật giới hạn không thể áp dụng cho giới hạn vô cực vì $\infty$ không phải là một con số ($\infty-\infty$ không thể xác định được). Tuy nhiên, ta có thể viết
$$\lim_{x\to\infty}(x^{2}-x)=\lim_{x\to\infty} x(x-1)=\infty$$
vì cả $x$ và $x-1$ đều trở nên lớn tùy ý nên tích của chúng cũng vậy. $\blacksquare$

### VÍ DỤ 11

Tìm $\lim_{x\to\infty}\dfrac{x^{2}+x}{3-x}$.

**Lời giải.** Như trong Ví dụ 3, ta chia tử số và mẫu số cho lũy thừa bậc cao nhất của $x$ ở mẫu số, ở đây đơn giản là $x$:
$$\lim_{x\to\infty}\dfrac{x^{2}+x}{3-x}=\lim_{x\to\infty}\dfrac{x+1}{\dfrac{3}{x}-1}=-\infty$$
vì $x+1\to\infty$ và $3/x-1\to 0-1=-1$ khi $x\to\infty$. $\blacksquare$

Ví dụ tiếp theo cho thấy bằng cách sử dụng các giới hạn vô cực ở vô cực cùng với các giao điểm với trục tọa độ, ta có thể hình dung sơ bộ đồ thị của một đa thức mà không cần phải chấm quá nhiều điểm.

### VÍ DỤ 12

Phác họa đồ thị của $y=(x-2)^{4}(x+1)^{3}(x-1)$ bằng cách tìm các giao điểm của nó với các trục tọa độ và các giới hạn khi $x\to\infty$ và khi $x\to -\infty$.

**Lời giải.** Giao điểm với trục $y$ là $f(0)=(-2)^{4}(1)^{3}(-1)=-16$, và các giao điểm với trục $x$ tìm được bằng cách đặt $y=0$: $x=2, -1, 1$. Chú ý rằng vì $(x-2)^{4}$ không bao giờ âm nên hàm số không đổi dấu tại $2$; do đó đồ thị không cắt ngang trục $x$ tại $2$. Đồ thị cắt ngang trục $x$ tại $-1$ và $1$.

Khi $x$ dương lớn, cả ba nhân tử đều lớn, nên
$$\lim_{x\to\infty}(x-2)^{4}(x+1)^{3}(x-1)=\infty$$
Khi $x$ âm lớn về trị tuyệt đối, nhân tử thứ nhất dương lớn còn nhân tử thứ hai và thứ ba đều âm lớn về trị tuyệt đối, nên
$$\lim_{x\to -\infty}(x-2)^{4}(x+1)^{3}(x-1)=\infty$$
Kết hợp thông tin này, ta có bản phác họa sơ bộ đồ thị trong *Hình 13*. $\blacksquare$

![Hình 13](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_13.png)

*Hình 13.*

*Hình 13.* $y=(x-2)^{4}(x+1)^{3}(x-1)$.

## Định nghĩa chính xác (Precise Definitions)

Định nghĩa 1 có thể được phát biểu một cách chính xác như sau.

### Định nghĩa 7 (Định nghĩa chính xác về giới hạn ở vô cực)

Giả sử $f$ là hàm số xác định trên một khoảng $(a,\infty)$. Khi đó
$$\lim_{x\to\infty} f(x)=L$$
có nghĩa là với mọi $\varepsilon>0$ tồn tại một số $N$ tương ứng sao cho
$$\text{nếu } x>N \quad\text{thì}\quad |f(x)-L|<\varepsilon$$

Bằng lời, điều này nói rằng các giá trị của $f(x)$ có thể được làm cho gần $L$ tùy ý (nằm trong khoảng cách $\varepsilon$, với $\varepsilon$ là số dương bất kỳ) bằng cách đòi hỏi $x$ đủ lớn (lớn hơn $N$, trong đó $N$ phụ thuộc vào $\varepsilon$). Về mặt hình học, điều này nói rằng bằng cách giữ $x$ đủ lớn (lớn hơn một số $N$ nào đó), ta có thể làm cho đồ thị của $f$ nằm giữa hai đường thẳng nằm ngang cho trước $y=L-\varepsilon$ và $y=L+\varepsilon$ như trong *Hình 14*. Điều này phải đúng bất kể ta chọn $\varepsilon$ nhỏ đến đâu. *Hình 15* cho thấy nếu chọn giá trị $\varepsilon$ nhỏ hơn thì có thể cần đến giá trị $N$ lớn hơn.

![Hình 14](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_14.png)

*Hình 14.*

![Hình 15](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_15.png)

*Hình 15.*

*Hình 14.* $\lim_{x\to\infty} f(x)=L$.

*Hình 15.* $\lim_{x\to\infty} f(x)=L$.

Tương tự, một phiên bản chính xác của Định nghĩa 2 được cho bởi Định nghĩa 8, được minh họa trong *Hình 16*.

![Hình 16](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_16.png)

*Hình 16.*

### Định nghĩa 8

Giả sử $f$ là hàm số xác định trên một khoảng $(-\infty,a)$. Khi đó
$$\lim_{x\to -\infty} f(x)=L$$
có nghĩa là với mọi $\varepsilon>0$ tồn tại một số $N$ tương ứng sao cho
$$\text{nếu } x<N \quad\text{thì}\quad |f(x)-L|<\varepsilon$$

*Hình 16.* $\lim_{x\to -\infty} f(x)=L$.

Trong Ví dụ 3 ta đã tính được rằng
$$\lim_{x\to\infty}\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}=\dfrac{3}{5}$$
Trong ví dụ tiếp theo, ta dùng máy tính cầm tay (hoặc máy tính) để liên hệ phát biểu này với Định nghĩa 7 với $L=\frac{3}{5}=0.6$ và $\varepsilon=0.1$.

### VÍ DỤ 13

Dùng đồ thị để tìm một số $N$ sao cho
$$\text{nếu } x>N \quad\text{thì}\quad \left|\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}-0.6\right|<0.1$$

**Lời giải.** Ta viết lại bất đẳng thức đã cho dưới dạng
$$0.5<\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}<0.7$$
Ta cần xác định các giá trị của $x$ mà tại đó đường cong đã cho nằm giữa hai đường thẳng nằm ngang $y=0.5$ và $y=0.7$. Vì vậy ta vẽ đồ thị của đường cong và các đường thẳng này trong *Hình 17*. Sau đó ta dùng đồ thị để ước lượng rằng đường cong cắt đường thẳng $y=0.5$ khi $x\approx 6.7$. Về phía bên phải của con số này, có vẻ như đường cong luôn nằm giữa hai đường thẳng $y=0.5$ và $y=0.7$. Làm tròn lên cho chắc chắn, ta có thể nói rằng
$$\text{nếu } x>7 \quad\text{thì}\quad \left|\dfrac{3x^{2}-x-2}{5x^{2}+4x+1}-0.6\right|<0.1$$
Nói cách khác, với $\varepsilon=0.1$, ta có thể chọn $N=7$ (hoặc bất kỳ số nào lớn hơn) trong Định nghĩa 7. $\blacksquare$

![Hình 17](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_17.png)

*Hình 17.*

### VÍ DỤ 14

Dùng Định nghĩa 7 để chứng minh rằng $\lim_{x\to\infty}\dfrac{1}{x}=0$.

**Lời giải.** Cho trước $\varepsilon>0$, ta muốn tìm $N$ sao cho
$$\text{nếu } x>N \quad\text{thì}\quad \left|\dfrac{1}{x}-0\right|<\varepsilon$$
Khi tính giới hạn, ta có thể giả sử $x>0$. Khi đó
$$\dfrac{1}{x}<\varepsilon \iff x>\dfrac{1}{\varepsilon}$$
Hãy chọn $N=1/\varepsilon$. Vậy nếu $x>N=\dfrac{1}{\varepsilon}$ thì
$$\left|\dfrac{1}{x}-0\right|=\dfrac{1}{x}<\varepsilon$$
Do đó, theo Định nghĩa 7,
$$\lim_{x\to\infty}\dfrac{1}{x}=0$$
*Hình 18* minh họa phép chứng minh bằng cách chỉ ra một số giá trị của $\varepsilon$ và các giá trị tương ứng của $N$. $\blacksquare$

![Hình 18](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_18.png)

*Hình 18.*

Cuối cùng, ta lưu ý rằng giới hạn vô cực ở vô cực có thể được định nghĩa như sau. Minh họa hình học được cho trong *Hình 19*.

![Hình 19](../images/20_26_Limits_at_Infinity_Horizontal_Asymptotes/fig_19.png)

*Hình 19.*

### Định nghĩa 9 (Định nghĩa chính xác về giới hạn vô cực ở vô cực)

Giả sử $f$ là hàm số xác định trên một khoảng $(a,\infty)$. Khi đó
$$\lim_{x\to\infty} f(x)=\infty$$
có nghĩa là với mọi số dương $M$ tồn tại một số dương $N$ tương ứng sao cho
$$\text{nếu } x>N \quad\text{thì}\quad f(x)>M$$

Các định nghĩa tương tự cũng áp dụng khi ký hiệu $\infty$ được thay bằng $-\infty$. (Xem Bài tập 80.)

*Hình 19.* $\lim_{x\to\infty} f(x)=\infty$.

## 2.6 Bài tập

1. Giải thích bằng lời của chính bạn ý nghĩa của mỗi biểu thức sau.

   (a) $\lim_{x\to\infty} f(x)=5$

   (b) $\lim_{x\to -\infty} f(x)=3$

2. (a) Đồ thị của $y=f(x)$ có thể cắt một đường tiệm cận đứng không? Nó có thể cắt một đường tiệm cận ngang không? Minh họa bằng cách phác họa đồ thị.

   (b) Đồ thị của $y=f(x)$ có thể có bao nhiêu đường tiệm cận ngang? Phác họa các đồ thị để minh họa các khả năng.

3. Đối với hàm số $f$ có đồ thị cho sẵn, hãy nêu các đại lượng sau.

   (a) $\lim_{x\to\infty} f(x)$

   (b) $\lim_{x\to -\infty} f(x)$

   (c) $\lim_{x\to 1} f(x)$

   (d) $\lim_{x\to 3} f(x)$

   (e) Các phương trình của các đường tiệm cận

4. Đối với hàm số $g$ có đồ thị cho sẵn, hãy nêu các đại lượng sau.

   (a) $\lim_{x\to\infty} g(x)$

   (b) $\lim_{x\to -\infty} g(x)$

   (c) $\lim_{x\to 0} g(x)$

   (d) $\lim_{x\to 2^{-}} g(x)$

   (e) $\lim_{x\to 2^{+}} g(x)$

   (f) Các phương trình của các đường tiệm cận

**5–10** Phác họa đồ thị của một ví dụ về hàm số $f$ thỏa mãn tất cả các điều kiện đã cho.

5. $f(2)=4$, $f(-2)=-4$, $\lim_{x\to -\infty} f(x)=0$, $\lim_{x\to\infty} f(x)=2$

6. $f(0)=0$, $\lim_{x\to 1^{-}} f(x)=\infty$, $\lim_{x\to 1^{+}} f(x)=-\infty$, $\lim_{x\to -\infty} f(x)=-2$, $\lim_{x\to\infty} f(x)=-2$

7. $\lim_{x\to 0} f(x)=\infty$, $\lim_{x\to 3^{-}} f(x)=-\infty$, $\lim_{x\to 3^{+}} f(x)=\infty$, $\lim_{x\to -\infty} f(x)=1$, $\lim_{x\to\infty} f(x)=-1$

8. $\lim_{x\to -\infty} f(x)=-\infty$, $\lim_{x\to -2^{-}} f(x)=\infty$, $\lim_{x\to -2^{+}} f(x)=-\infty$, $\lim_{x\to 2} f(x)=\infty$, $\lim_{x\to\infty} f(x)=\infty$

9. $f(0)=0$, $\lim_{x\to 1} f(x)=-\infty$, $\lim_{x\to\infty} f(x)=-\infty$, $f$ là hàm lẻ

10. $\lim_{x\to -\infty} f(x)=-1$, $\lim_{x\to 0^{-}} f(x)=\infty$, $\lim_{x\to 0^{+}} f(x)=-\infty$, $\lim_{x\to 3^{-}} f(x)=1$, $f(3)=4$, $\lim_{x\to 3^{+}} f(x)=4$, $\lim_{x\to\infty} f(x)=1$

11. Dự đoán giá trị của giới hạn $\lim_{x\to\infty}\dfrac{x^{2}}{2^{x}}$ bằng cách tính giá trị hàm số $f(x)=x^{2}/2^{x}$ tại $x=0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 50$ và $100$. Sau đó dùng đồ thị của $f$ để củng cố dự đoán của bạn.

12. (a) Dùng đồ thị của $f(x)=\left(1-\dfrac{2}{x}\right)^{x}$ để ước lượng giá trị của $\lim_{x\to\infty} f(x)$ chính xác đến hai chữ số thập phân.

    (b) Dùng một bảng giá trị của $f(x)$ để ước lượng giới hạn đó chính xác đến bốn chữ số thập phân.

**13–14** Tính giới hạn và biện giải từng bước bằng cách chỉ ra các tính chất thích hợp của giới hạn.

13. $\lim_{x\to\infty}\dfrac{2x^{2}-7}{5x^{2}+x-3}$

14. $\lim_{x\to\infty}\sqrt{\dfrac{9x^{3}+8x-4}{3-5x+x^{3}}}$

**15–42** Tìm giới hạn hoặc chứng tỏ giới hạn đó không tồn tại.

15. $\lim_{x\to\infty}\dfrac{4x+3}{5x-1}$

16. $\lim_{x\to\infty}\dfrac{1}{3x+7}$

17. $\lim_{t\to -\infty}\dfrac{3t^{2}+t}{t^{3}-4t+1}$

18. $\lim_{t\to -\infty}\dfrac{6t^{2}+t-5}{9-2t^{2}}$

19. $\lim_{r\to\infty}\dfrac{r-r^{3}}{2-r^{2}+3r^{3}}$

20. $\lim_{x\to\infty}\dfrac{3x^{3}-8x+2}{4x^{3}-5x^{2}-2}$

21. $\lim_{x\to\infty}\dfrac{4-\sqrt{x}}{2+\sqrt{x}}$

22. $\lim_{u\to -\infty}\dfrac{(u^{2}+1)(2u^{2}-1)}{(u^{2}+2)^{2}}$

23. $\lim_{x\to\infty}\dfrac{\sqrt{x+3x^{2}}}{4x-1}$

24. $\lim_{t\to\infty}\dfrac{t+3}{\sqrt{2t^{2}-1}}$

25. $\lim_{x\to\infty}\dfrac{\sqrt{1+4x^{6}}}{2-x^{3}}$

26. $\lim_{x\to -\infty}\dfrac{\sqrt{1+4x^{6}}}{2-x^{3}}$

27. $\lim_{x\to -\infty}\dfrac{2x^{5}-x}{x^{4}+3}$

28. $\lim_{q\to\infty}\dfrac{q^{3}+6q-4}{4q^{2}-3q+3}$

29. $\lim_{t\to\infty}\bigl(\sqrt{25t^{2}+2}-5t\bigr)$

30. $\lim_{x\to -\infty}\bigl(\sqrt{4x^{2}+3x}+2x\bigr)$

31. $\lim_{x\to\infty}\bigl(\sqrt{x^{2}+ax}-\sqrt{x^{2}+bx}\bigr)$

32. $\lim_{x\to\infty}(x-\sqrt{x})$

33. $\lim_{x\to -\infty}(x^{2}+2x^{7})$

34. $\lim_{x\to\infty}(e^{-x}+2\cos 3x)$

35. $\lim_{x\to\infty}(e^{-2x}\cos x)$

36. $\lim_{x\to\infty}\dfrac{\sin^{2}x}{x^{2}+1}$

37. $\lim_{x\to\infty}\dfrac{1-e^{x}}{1+2e^{x}}$

38. $\lim_{x\to\infty}\dfrac{e^{3x}-e^{-3x}}{e^{3x}+e^{-3x}}$

39. $\lim_{x\to (\pi/2)^{+}} e^{\sec x}$

40. $\lim_{x\to 0^{+}}\tan^{-1}(\ln x)$

41. $\lim_{x\to\infty}[\ln(1+x^{2})-\ln(1+x)]$

42. $\lim_{x\to\infty}[\ln(2+x)-\ln(1+x)]$

43. (a) Với $f(x)=\dfrac{1}{\ln x}$, hãy tìm mỗi giới hạn sau.

    (i) $\lim_{x\to 0^{+}} f(x)$ \quad (ii) $\lim_{x\to 1^{-}} f(x)$ \quad (iii) $\lim_{x\to 1^{+}} f(x)$

    (b) Dùng một bảng giá trị để ước lượng $\lim_{x\to\infty} f(x)$.

    (c) Sử dụng thông tin từ các phần (a) và (b) để phác họa sơ bộ đồ thị của $f$.

44. (a) Với $f(x)=-\dfrac{1}{x^{2}\ln x}$, hãy tìm mỗi giới hạn sau.

    (i) $\lim_{x\to\infty} f(x)$ \quad (ii) $\lim_{x\to 0^{+}} f(x)$ \quad (iii) $\lim_{x\to 1^{-}} f(x)$ \quad (iv) $\lim_{x\to 1^{+}} f(x)$

    (b) Sử dụng thông tin từ phần (a) để phác họa sơ bộ đồ thị của $f$.

45. (a) Ước lượng giá trị của $\lim_{x\to -\infty}\bigl(\sqrt{x^{2}+x+1}+x\bigr)$ bằng cách vẽ đồ thị hàm số $f(x)=\sqrt{x^{2}+x+1}+x$.

    (b) Dùng một bảng giá trị của $f(x)$ để dự đoán giá trị của giới hạn.

    (c) Chứng minh dự đoán của bạn là đúng.

46. (a) Dùng đồ thị của $f(x)=\sqrt{3x^{2}+8x+6}-\sqrt{3x^{2}+3x+1}$ để ước lượng giá trị của $\lim_{x\to\infty} f(x)$ chính xác đến một chữ số thập phân.

    (b) Dùng một bảng giá trị của $f(x)$ để ước lượng giới hạn chính xác đến bốn chữ số thập phân.

    (c) Tìm giá trị chính xác của giới hạn.

**47–52** Tìm các đường tiệm cận ngang và đường tiệm cận đứng của mỗi đường cong. Bạn có thể muốn dùng máy tính vẽ đồ thị (graphing calculator) (hoặc máy tính) để kiểm tra lại bài làm bằng cách vẽ đường cong và ước lượng các đường tiệm cận.

47. $y=\dfrac{5+4x}{x+3}$

48. $y=\dfrac{2x^{2}+1}{3x^{2}+2x-1}$

49. $y=\dfrac{2x^{2}+x-1}{x^{2}+x-2}$

50. $y=\dfrac{1+x^{4}}{x^{2}-x^{4}}$

51. $y=\dfrac{x^{3}-x}{x^{2}-6x+5}$

52. $y=\dfrac{2e^{x}}{e^{x}-5}$

53. Ước lượng đường tiệm cận ngang của hàm số
    $$f(x)=\dfrac{3x^{3}+500x^{2}}{x^{3}+500x^{2}+100x+2000}$$
    bằng cách vẽ đồ thị $f$ với $-10\le x\le 10$. Sau đó tính phương trình của đường tiệm cận bằng cách tính giới hạn. Bạn giải thích sự sai khác này như thế nào?

54. (a) Vẽ đồ thị hàm số $f(x)=\dfrac{\sqrt{2x^{2}+1}}{3x-5}$. Bạn quan sát thấy bao nhiêu đường tiệm cận ngang và đứng? Dùng đồ thị để ước lượng giá trị của các giới hạn
    $$\lim_{x\to\infty}\dfrac{\sqrt{2x^{2}+1}}{3x-5} \qquad \text{và} \qquad \lim_{x\to -\infty}\dfrac{\sqrt{2x^{2}+1}}{3x-5}$$

    (b) Bằng cách tính các giá trị của $f(x)$, hãy đưa ra các ước lượng bằng số cho các giới hạn ở phần (a).

    (c) Tính các giá trị chính xác của các giới hạn ở phần (a). Bạn thu được cùng một giá trị hay các giá trị khác nhau cho hai giới hạn này? [Xét câu trả lời ở phần (a), có thể bạn sẽ cần kiểm tra lại phép tính của mình cho giới hạn thứ hai.]

55. Cho $P$ và $Q$ là các đa thức. Hãy tìm $\lim_{x\to\infty}\dfrac{P(x)}{Q(x)}$ nếu bậc của $P$ là (a) nhỏ hơn bậc của $Q$ và (b) lớn hơn bậc của $Q$.

56. Phác họa sơ bộ đường cong $y=x^{n}$ ($n$ là số nguyên) cho năm trường hợp sau:
    (i) $n=0$ \quad (ii) $n>0$, $n$ lẻ \quad (iii) $n>0$, $n$ chẵn \quad (iv) $n<0$, $n$ lẻ \quad (v) $n<0$, $n$ chẵn
    Sau đó dùng các hình phác họa này để tìm các giới hạn sau.

    (a) $\lim_{x\to 0^{+}} x^{n}$ \quad (b) $\lim_{x\to 0^{-}} x^{n}$ \quad (c) $\lim_{x\to\infty} x^{n}$ \quad (d) $\lim_{x\to -\infty} x^{n}$

57. Tìm công thức của một hàm số $f$ thỏa mãn các điều kiện sau:
    $$\lim_{x\to\pm\infty} f(x)=0, \quad \lim_{x\to 0} f(x)=-\infty, \quad f(2)=0, \quad \lim_{x\to 3^{-}} f(x)=\infty, \quad \lim_{x\to 3^{+}} f(x)=-\infty$$

58. Tìm công thức của một hàm số có các đường tiệm cận đứng $x=1$ và $x=3$ và đường tiệm cận ngang $y=1$.

59. Một hàm số $f$ là tỷ số của hai hàm bậc hai và có một đường tiệm cận đứng $x=4$ cùng với duy nhất một giao điểm với trục $x$ là $x=1$. Biết rằng $f$ có một điểm gián đoạn khử được (removable discontinuity) tại $x=-1$ và $\lim_{x\to -1} f(x)=2$. Hãy tính

    (a) $f(0)$ \qquad (b) $\lim_{x\to\infty} f(x)$

**60–64** Tìm các giới hạn khi $x\to\infty$ và khi $x\to -\infty$. Dùng thông tin này cùng với các giao điểm với trục tọa độ để phác họa sơ bộ đồ thị như trong Ví dụ 12.

60. $y=2x^{3}-x^{4}$

61. $y=x^{4}-x^{6}$

62. $y=x^{3}(x+2)^{2}(x-1)$

63. $y=(3-x)(1+x)^{2}(1-x)^{4}$

64. $y=x^{2}(x^{2}-1)^{2}(x+2)$

65. (a) Dùng Định lý kẹp (Squeeze Theorem) để tính $\lim_{x\to\infty}\dfrac{\sin x}{x}$.

    (b) Vẽ đồ thị $f(x)=\dfrac{\sin x}{x}$. Đồ thị cắt đường tiệm cận bao nhiêu lần?

66. **Hành vi đầu mút của một hàm số (End Behavior of a Function)** Bằng hành vi đầu mút của một hàm số, ta muốn nói đến hành vi các giá trị của nó khi $x\to\infty$ và khi $x\to -\infty$.

    (a) Mô tả và so sánh hành vi đầu mút của các hàm số
    $$P(x)=3x^{5}-5x^{3}+2x \qquad Q(x)=3x^{5}$$
    bằng cách vẽ đồ thị cả hai hàm trong các khung nhìn $[-2,2]$ × $[-2,2]$ và $[-10,10]$ × $[-10{,}000, 10{,}000]$.

    (b) Hai hàm số được gọi là có cùng hành vi đầu mút nếu tỷ số của chúng tiến tới $1$ khi $x\to\infty$. Hãy chứng tỏ $P$ và $Q$ có cùng hành vi đầu mút.

67. Tìm $\lim_{x\to\infty} f(x)$ nếu, với mọi $x>1$,
    $$\dfrac{10e^{x}-21}{2e^{x}}<f(x)<\dfrac{5\sqrt{x}}{\sqrt{x-1}}$$

68. (a) Một bể chứa $5000\text{ L}$ nước tinh khiết. Nước muối có chứa $30\text{ g}$ muối trên mỗi lít nước được bơm vào bể với tốc độ $25\text{ L/phút}$. Chứng tỏ rằng nồng độ muối sau $t$ phút (tính bằng gam trên lít) là
    $$C(t)=\dfrac{30t}{200+t}$$

    (b) Điều gì xảy ra với nồng độ khi $t\to\infty$?

69. Trong Chương 9, ta sẽ có thể chứng minh rằng, dưới một số giả thiết nhất định, vận tốc $v(t)$ của một hạt mưa đang rơi tại thời điểm $t$ là
    $$v(t)=v^{*}(1-e^{-gt/v^{*}})$$
    trong đó $g$ là gia tốc trọng trường và $v^{*}$ là vận tốc giới hạn của hạt mưa.

    (a) Tìm $\lim_{t\to\infty} v(t)$.

    (b) Vẽ đồ thị $v(t)$ nếu $v^{*}=1\text{ m/s}$ và $g=9.8\text{ m/s}^{2}$. Mất bao lâu để vận tốc của hạt mưa đạt $99\%$ vận tốc giới hạn của nó?

70. (a) Bằng cách vẽ đồ thị $y=e^{-x/10}$ và $y=0.1$ trên cùng một màn hình, hãy tìm xem bạn cần lấy $x$ lớn đến mức nào để $e^{-x/10}<0.1$.

    (b) Bạn có thể giải phần (a) mà không cần dùng đồ thị không?
