## 2.6 Bài tập (tiếp theo)

71. Dùng đồ thị để tìm một số $N$ sao cho nếu $x > N$ thì
$$\left|\frac{3x^{2}+1}{2x^{2}+x+1}-1.5\right| < 0.05$$

72. Đối với **giới hạn (limit)** $\displaystyle\lim_{x\to\infty}\frac{1-3x}{\sqrt{x^{2}+1}}=-3$, hãy minh họa Định nghĩa 7 bằng cách tìm các giá trị của $N$ tương ứng với $\varepsilon=0.1$ và $\varepsilon=0.05$.

73. Đối với giới hạn $\displaystyle\lim_{x\to -\infty}\frac{1-3x}{\sqrt{x^{2}+1}}=3$, hãy minh họa Định nghĩa 8 bằng cách tìm các giá trị của $N$ tương ứng với $\varepsilon=0.1$ và $\varepsilon=0.05$.

74. Đối với giới hạn $\displaystyle\lim_{x\to\infty}\sqrt{x}\ln x=\infty$, hãy minh họa Định nghĩa 9 bằng cách tìm một giá trị của $N$ tương ứng với $M=100$.

75. (a) Ta phải lấy $x$ lớn đến mức nào để $1/x^{2} < 0.0001$?

    (b) Lấy $r=2$ trong Định lý 5, ta có phát biểu
    $$\lim_{x\to\infty}\frac{1}{x^{2}}=0$$
    Hãy chứng minh trực tiếp điều này bằng Định nghĩa 7.

76. (a) Ta phải lấy $x$ lớn đến mức nào để $1/\sqrt{x} < 0.0001$?

    (b) Lấy $r=\frac{1}{2}$ trong Định lý 5, ta có phát biểu
    $$\lim_{x\to\infty}\frac{1}{\sqrt{x}}=0$$
    Hãy chứng minh trực tiếp điều này bằng Định nghĩa 7.

77. Dùng Định nghĩa 8 để chứng minh rằng $\displaystyle\lim_{x\to -\infty}\frac{1}{x}=0$.

78. Chứng minh bằng Định nghĩa 9 rằng $\displaystyle\lim_{x\to\infty} x^{3}=\infty$.

79. Dùng Định nghĩa 9 để chứng minh rằng $\displaystyle\lim_{x\to\infty} e^{x}=\infty$.

80. Hãy phát biểu một định nghĩa chính xác cho $\displaystyle\lim_{x\to -\infty} f(x)=-\infty$. Sau đó dùng định nghĩa của bạn để chứng minh rằng
$$\lim_{x\to -\infty}(1+x^{3})=-\infty$$

81. (a) Chứng minh rằng
    $$\lim_{x\to\infty} f(x)=\lim_{t\to 0^{+}} f(1/t) \qquad \text{và} \qquad \lim_{x\to -\infty} f(x)=\lim_{t\to 0^{-}} f(1/t)$$
    giả sử các giới hạn này tồn tại.

    (b) Dùng phần (a) và Bài tập 65 để tìm $\displaystyle\lim_{x\to 0^{+}} x\sin 1[\ldots]$ *(Lưu ý: phần biểu thức ngay sau $\sin 1$ bị mất ký tự trong bản trích xuất PDF gốc.)*

---

# 2.7 Đạo hàm và Tốc độ thay đổi (Derivatives and Rates of Change)

Bây giờ, khi đã định nghĩa giới hạn và học các kỹ thuật tính giới hạn, chúng ta quay lại bài toán tìm **tiếp tuyến (tangent line)** và vận tốc từ Mục 2.1. Dạng giới hạn đặc biệt xuất hiện trong cả hai bài toán này được gọi là **đạo hàm (derivative)**, và ta sẽ thấy nó có thể được diễn giải như một **tốc độ thay đổi (rate of change)** trong bất kỳ ngành khoa học tự nhiên, khoa học xã hội hay kỹ thuật nào.

## Tiếp tuyến (Tangents)

Nếu đường cong $C$ có phương trình $y=f(x)$ và ta muốn tìm tiếp tuyến với $C$ tại điểm $P(a,f(a))$, thì ta xét (như đã làm ở Mục 2.1) một điểm lân cận $Q(x,f(x))$, với $x\neq a$, và tính hệ số góc của **cát tuyến (secant line)** $PQ$:
$$m_{PQ}=\frac{f(x)-f(a)}{x-a}$$

Sau đó ta cho $Q$ tiến tới $P$ dọc theo đường cong $C$ bằng cách cho $x$ tiến tới $a$. Nếu $m_{PQ}$ tiến tới một số $m$, thì ta định nghĩa tiếp tuyến $t$ là đường thẳng đi qua $P$ với hệ số góc $m$. (Điều này tương đương với việc nói rằng tiếp tuyến là vị trí giới hạn của cát tuyến $PQ$ khi $Q$ tiến tới $P$. Xem *Hình 1.*)

![Hình 1](../images/21_27_Derivatives_and_Rates_of_Change/fig_1.png)

*Hình 1.*

### Định nghĩa 1

Tiếp tuyến với đường cong $y=f(x)$ tại điểm $P(a,f(a))$ là đường thẳng đi qua $P$ có hệ số góc
$$m=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$$
với điều kiện giới hạn này tồn tại.

> **Ghi chú:** Phương trình đường thẳng dạng điểm–hệ số góc đi qua điểm $(x_{1},y_{1})$ với hệ số góc $m$:
> $$y-y_{1}=m(x-x_{1})$$

Trong ví dụ đầu tiên, ta kiểm chứng lại dự đoán đã đưa ra ở Ví dụ 2.1.1.

### VÍ DỤ 1

Tìm phương trình tiếp tuyến với parabol $y=x^{2}$ tại điểm $P(1,1)$.

**Lời giải.** Ở đây ta có $a=1$ và $f(x)=x^{2}$, nên hệ số góc là
$$\begin{aligned}
m &= \lim_{x\to 1}\frac{f(x)-f(1)}{x-1}=\lim_{x\to 1}\frac{x^{2}-1}{x-1} \\
&= \lim_{x\to 1}\frac{(x-1)(x+1)}{x-1}=\lim_{x\to 1}(x+1)=1+1=2
\end{aligned}$$

Dùng phương trình đường thẳng dạng điểm–hệ số góc, ta tìm được phương trình tiếp tuyến tại $(1,1)$ là
$$y-1=2(x-1) \qquad \text{hay} \qquad y=2x-1 \quad \blacksquare$$

Đôi khi ta gọi hệ số góc của tiếp tuyến với một đường cong tại một điểm là *hệ số góc của đường cong* tại điểm đó. Ý tưởng là nếu ta phóng to đủ gần vào điểm đó, đường cong trông gần như một đường thẳng. *Hình 2* minh họa quá trình này cho đường cong $y=x^{2}$ trong Ví dụ 1. Càng phóng to, parabol càng trông giống một đường thẳng. Nói cách khác, đường cong trở nên gần như không thể phân biệt được với tiếp tuyến của nó.

![Hình 2](../images/21_27_Derivatives_and_Rates_of_Change/fig_2.png)

*Hình 2.*

Có một biểu thức khác cho hệ số góc của tiếp tuyến mà đôi khi dễ sử dụng hơn. Nếu đặt $h=x-a$, thì $x=a+h$ và do đó hệ số góc của cát tuyến $PQ$ là
$$m_{PQ}=\frac{f(a+h)-f(a)}{h}$$

(Xem *Hình 3*, nơi minh họa trường hợp $h>0$ và $Q$ nằm bên phải $P$. Tuy nhiên, nếu $h<0$, thì $Q$ sẽ nằm bên trái $P$.) Lưu ý rằng khi $x$ tiến tới $a$, $h$ tiến tới $0$ (vì $h=x-a$) và do đó biểu thức cho hệ số góc của tiếp tuyến trong Định nghĩa 1 trở thành
$$m=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h} \tag{2}$$

![Hình 3](../images/21_27_Derivatives_and_Rates_of_Change/fig_3.png)

*Hình 3.*

### VÍ DỤ 2

Tìm phương trình tiếp tuyến với hyperbol $y=3/x$ tại điểm $(3,1)$.

**Lời giải.** Đặt $f(x)=3/x$. Khi đó, theo Công thức (2), hệ số góc của tiếp tuyến tại $(3,1)$ là
$$\begin{aligned}
m &= \lim_{h\to 0}\frac{f(3+h)-f(3)}{h}=\lim_{h\to 0}\frac{\dfrac{3}{3+h}-1}{h}=\lim_{h\to 0}\frac{\dfrac{3-(3+h)}{3+h}}{h} \\
&= \lim_{h\to 0}\frac{-h}{h(3+h)}=\lim_{h\to 0}\frac{-1}{3+h}=-\frac{1}{3}
\end{aligned}$$

Do đó phương trình tiếp tuyến tại điểm $(3,1)$ là
$$y-1=-\frac{1}{3}(x-3)$$
rút gọn thành
$$x+3y-6=0$$

Đường hyperbol và tiếp tuyến của nó được vẽ trong *Hình 4*. $\blacksquare$

![Hình 4](../images/21_27_Derivatives_and_Rates_of_Change/fig_4.png)

*Hình 4.*

## Vận tốc (Velocities)

Ở Mục 2.1, ta đã khảo sát chuyển động của một quả bóng thả rơi từ tháp CN và định nghĩa vận tốc của nó là giá trị giới hạn của các vận tốc trung bình trên những khoảng thời gian ngày càng ngắn. Tổng quát, giả sử một vật chuyển động dọc theo một đường thẳng theo phương trình chuyển động $s=f(t)$, trong đó $s$ là độ dịch chuyển (khoảng cách có hướng) của vật tính từ gốc tọa độ tại thời điểm $t$. **Hàm số (function)** $f$ mô tả chuyển động được gọi là *hàm vị trí (position function)* của vật. Trong khoảng thời gian từ $t=a$ đến $t=a+h$, độ thay đổi vị trí là $f(a+h)-f(a)$. (Xem *Hình 5.*)

![Hình 5](../images/21_27_Derivatives_and_Rates_of_Change/fig_5.png)

*Hình 5.*

Vận tốc trung bình trên khoảng thời gian này là
$$\text{vận tốc trung bình}=\frac{\text{độ dịch chuyển}}{\text{thời gian}}=\frac{f(a+h)-f(a)}{h}$$
chính là hệ số góc của cát tuyến $PQ$ trong *Hình 6*. Bây giờ giả sử ta tính các vận tốc trung bình trên những khoảng thời gian $[a,a+h]$ ngày càng ngắn. Nói cách khác, ta cho $h$ tiến tới $0$. Cũng như trong ví dụ quả bóng rơi, ta định nghĩa vận tốc (hay **vận tốc tức thời (instantaneous velocity)**) $v(a)$ tại thời điểm $t=a$ là giới hạn của các vận tốc trung bình này.

![Hình 6](../images/21_27_Derivatives_and_Rates_of_Change/fig_6.png)

*Hình 6.*

### Định nghĩa 3

Vận tốc tức thời của một vật có hàm vị trí $f(t)$ tại thời điểm $t=a$ là
$$v(a)=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}$$
với điều kiện giới hạn này tồn tại.

Điều này có nghĩa là vận tốc tại thời điểm $t=a$ bằng hệ số góc của tiếp tuyến tại $P$ (hãy so sánh Công thức (2) và biểu thức trong Định nghĩa 3). Bây giờ khi đã biết cách tính giới hạn, hãy xét lại bài toán quả bóng rơi từ Ví dụ 2.1.3.

### VÍ DỤ 3

Giả sử một quả bóng được thả rơi từ đài quan sát trên cao của tháp CN, cách mặt đất $450\text{ m}$.

(a) Vận tốc của quả bóng sau $5$ giây là bao nhiêu?

(b) Quả bóng chuyển động nhanh đến mức nào khi chạm đất?

> **Nhắc lại từ Mục 2.1:** Quãng đường (tính bằng mét) rơi được sau $t$ giây là $4.9t^{2}$.

**Lời giải.** Vì đề bài hỏi hai vận tốc khác nhau, cách hiệu quả là bắt đầu bằng việc tìm vận tốc tại một thời điểm tổng quát $t=a$. Sử dụng phương trình chuyển động $s=f(t)=4.9t^{2}$, ta có
$$\begin{aligned}
v(a) &= \lim_{h\to 0}\frac{f(a+h)-f(a)}{h}=\lim_{h\to 0}\frac{4.9(a+h)^{2}-4.9a^{2}}{h} \\
&= \lim_{h\to 0}\frac{4.9(a^{2}+2ah+h^{2}-a^{2})}{h}=\lim_{h\to 0}\frac{4.9(2ah+h^{2})}{h} \\
&= \lim_{h\to 0}\frac{4.9h(2a+h)}{h}=\lim_{h\to 0}4.9(2a+h)=9.8a
\end{aligned}$$

(a) Vận tốc sau $5$ giây là $v(5)=(9.8)(5)=49\text{ m/s}$.

(b) Vì đài quan sát cách mặt đất $450\text{ m}$, quả bóng sẽ chạm đất tại thời điểm $t$ khi $s(t)=450$, tức là
$$4.9t^{2}=450$$
Điều này cho $t^{2}=\dfrac{450}{4.9}$ và $t=\sqrt{\dfrac{450}{4.9}}\approx 9.6\text{ s}$.

Do đó, vận tốc của quả bóng ngay khi chạm đất là
$$v\left(\sqrt{\frac{450}{4.9}}\right)=9.8\sqrt{\frac{450}{4.9}}\approx 94\text{ m/s} \quad \blacksquare$$

## Đạo hàm (Derivatives)

Ta đã thấy cùng một dạng giới hạn xuất hiện khi tìm hệ số góc của tiếp tuyến (Công thức (2)) hoặc vận tốc của một vật (Định nghĩa 3). Thực tế, các giới hạn có dạng
$$\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}$$
xuất hiện bất cứ khi nào ta tính một tốc độ thay đổi trong bất kỳ ngành khoa học hay kỹ thuật nào, chẳng hạn như tốc độ phản ứng trong hóa học hay chi phí biên trong kinh tế học. Vì dạng giới hạn này xuất hiện rộng rãi như vậy, nó được đặt một tên gọi và ký hiệu riêng.

### Định nghĩa 4

Đạo hàm của một hàm số $f$ tại một số $a$, ký hiệu là $f'(a)$, là
$$f'(a)=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}$$
nếu giới hạn này tồn tại.

$f'(a)$ đọc là “$f$ phẩy tại $a$” (tiếng Anh: *f prime of a*).

Nếu viết $x=a+h$, thì ta có $h=x-a$ và $h$ tiến tới $0$ khi và chỉ khi $x$ tiến tới $a$. Vì vậy, một cách phát biểu tương đương cho định nghĩa đạo hàm, như ta đã thấy khi tìm tiếp tuyến (xem Định nghĩa 1), là
$$f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a} \tag{5}$$

> **Ghi chú:** Định nghĩa 4 và Công thức (5) là tương đương, nên ta có thể dùng một trong hai để tính đạo hàm. Trong thực hành, Định nghĩa 4 thường dẫn đến phép tính đơn giản hơn.

### VÍ DỤ 4

Dùng Định nghĩa 4 để tìm đạo hàm của hàm số $f(x)=x^{2}-8x+9$ tại các số (a) $2$ và (b) $a$.

**Lời giải.**

(a) Từ Định nghĩa 4 ta có
$$\begin{aligned}
f'(2) &= \lim_{h\to 0}\frac{f(2+h)-f(2)}{h}=\lim_{h\to 0}\frac{(2+h)^{2}-8(2+h)+9-(-3)}{h} \\
&= \lim_{h\to 0}\frac{4+4h+h^{2}-16-8h+9+3}{h}=\lim_{h\to 0}\frac{h^{2}-4h}{h} \\
&= \lim_{h\to 0}\frac{h(h-4)}{h}=\lim_{h\to 0}(h-4)=-4
\end{aligned}$$

(b)
$$\begin{aligned}
f'(a) &= \lim_{h\to 0}\frac{f(a+h)-f(a)}{h} \\
&= \lim_{h\to 0}\frac{[(a+h)^{2}-8(a+h)+9]-[a^{2}-8a+9]}{h} \\
&= \lim_{h\to 0}\frac{a^{2}+2ah+h^{2}-8a-8h+9-a^{2}+8a-9}{h} \\
&= \lim_{h\to 0}\frac{2ah+h^{2}-8h}{h}=\lim_{h\to 0}(2a+h-8)=2a-8
\end{aligned}$$

Để kiểm tra lại kết quả ở phần (a), lưu ý rằng nếu cho $a=2$, thì $f'(2)=2(2)-8=-4$. $\blacksquare$

### VÍ DỤ 5

Dùng Công thức (5) để tìm đạo hàm của hàm số $f(x)=1/\sqrt{x}$ tại số $a$ ($a>0$).

**Lời giải.** Từ Công thức (5) ta thu được
$$\begin{aligned}
f'(a) &= \lim_{x\to a}\frac{f(x)-f(a)}{x-a}=\lim_{x\to a}\frac{\dfrac{1}{\sqrt{x}}-\dfrac{1}{\sqrt{a}}}{x-a} \\
&= \lim_{x\to a}\frac{\dfrac{1}{\sqrt{x}}-\dfrac{1}{\sqrt{a}}}{x-a}\cdot\frac{\sqrt{a}\sqrt{x}}{\sqrt{a}\sqrt{x}}=\lim_{x\to a}\frac{\sqrt{a}-\sqrt{x}}{\sqrt{ax}(x-a)} \\
&= \lim_{x\to a}\frac{\sqrt{a}-\sqrt{x}}{\sqrt{ax}(x-a)}\cdot\frac{\sqrt{a}+\sqrt{x}}{\sqrt{a}+\sqrt{x}}=\lim_{x\to a}\frac{-(x-a)}{\sqrt{ax}(x-a)(\sqrt{a}+\sqrt{x})} \\
&= \lim_{x\to a}\frac{-1}{\sqrt{ax}(\sqrt{a}+\sqrt{x})}=-\frac{1}{\sqrt{a^{2}}(\sqrt{a}+\sqrt{a})}=-\frac{1}{a\cdot 2\sqrt{a}}=-\frac{1}{2a^{3/2}}
\end{aligned}$$

Bạn có thể kiểm chứng rằng việc dùng Định nghĩa 4 cũng cho cùng kết quả. $\blacksquare$

Ta đã định nghĩa tiếp tuyến với đường cong $y=f(x)$ tại điểm $P(a,f(a))$ là đường thẳng đi qua $P$ và có hệ số góc $m$ cho bởi Công thức (1) hoặc (2). Vì theo Định nghĩa 4 (và Công thức (5)), đại lượng này chính là đạo hàm $f'(a)$, nên bây giờ ta có thể phát biểu như sau:

Tiếp tuyến với $y=f(x)$ tại $(a,f(a))$ là đường thẳng đi qua $(a,f(a))$ có hệ số góc bằng $f'(a)$, tức đạo hàm của $f$ tại $a$.

Nếu sử dụng phương trình đường thẳng dạng điểm–hệ số góc, ta có thể viết phương trình tiếp tuyến với đường cong $y=f(x)$ tại điểm $(a,f(a))$:
$$y-f(a)=f'(a)(x-a)$$

### VÍ DỤ 6

Tìm phương trình tiếp tuyến với parabol $y=x^{2}-8x+9$ tại điểm $(3,-6)$.

**Lời giải.** Từ Ví dụ 4(b), ta biết đạo hàm của $f(x)=x^{2}-8x+9$ tại số $a$ là $f'(a)=2a-8$. Do đó hệ số góc của tiếp tuyến tại $(3,-6)$ là $f'(3)=2(3)-8=-2$. Vậy phương trình tiếp tuyến, được minh họa trong *Hình 7*, là
$$y-(-6)=(-2)(x-3) \qquad \text{hay} \qquad y=-2x \quad \blacksquare$$

![Hình 7](../images/21_27_Derivatives_and_Rates_of_Change/fig_7.png)

*Hình 7.*

## Tốc độ thay đổi (Rates of Change)

Giả sử $y$ là một đại lượng phụ thuộc vào một đại lượng khác là $x$. Khi đó $y$ là một hàm số của $x$ và ta viết $y=f(x)$. Nếu $x$ thay đổi từ $x_{1}$ đến $x_{2}$, thì độ thay đổi của $x$ (còn gọi là *số gia (increment)* của $x$) là
$$\Delta x=x_{2}-x_{1}$$
và độ thay đổi tương ứng của $y$ là
$$\Delta y=f(x_{2})-f(x_{1})$$

**Thương hiệu (difference quotient)**
$$\frac{\Delta y}{\Delta x}=\frac{f(x_{2})-f(x_{1})}{x_{2}-x_{1}}$$
được gọi là *tốc độ thay đổi trung bình (average rate of change)* của $y$ theo $x$ trên đoạn $[x_{1},x_{2}]$ và có thể được diễn giải là hệ số góc của cát tuyến $PQ$ trong *Hình 8*.

![Hình 8](../images/21_27_Derivatives_and_Rates_of_Change/fig_8.png)

*Hình 8.*

Tương tự như với vận tốc, ta xét tốc độ thay đổi trung bình trên những khoảng ngày càng nhỏ bằng cách cho $x_{2}$ tiến tới $x_{1}$ và do đó cho $\Delta x$ tiến tới $0$. Giới hạn của các tốc độ thay đổi trung bình này được gọi là **tốc độ thay đổi tức thời (instantaneous rate of change)** (hay gọi tắt là tốc độ thay đổi) của $y$ theo $x$ tại $x=x_{1}$, và (tương tự trường hợp vận tốc) được diễn giải là hệ số góc của tiếp tuyến với đường cong $y=f(x)$ tại $P(x_{1},f(x_{1}))$:
$$\text{tốc độ thay đổi tức thời}=\lim_{\Delta x\to 0}\frac{\Delta y}{\Delta x}=\lim_{x_{2}\to x_{1}}\frac{f(x_{2})-f(x_{1})}{x_{2}-x_{1}}$$

Ta nhận ra giới hạn này chính là đạo hàm $f'(x_{1})$.

Ta đã biết một cách diễn giải của đạo hàm $f'(a)$ là hệ số góc của tiếp tuyến với đường cong $y=f(x)$ khi $x=a$. Giờ đây ta có cách diễn giải thứ hai:

Đạo hàm $f'(a)$ là tốc độ thay đổi tức thời của $y=f(x)$ theo $x$ khi $x=a$.

Mối liên hệ với cách diễn giải thứ nhất là nếu ta phác họa đường cong $y=f(x)$, thì tốc độ thay đổi tức thời chính là hệ số góc của tiếp tuyến với đường cong này tại điểm có $x=a$. Điều này có nghĩa là khi đạo hàm lớn (và do đó đường cong dốc, như tại điểm $P$ trong *Hình 9*), các giá trị $y$ thay đổi nhanh. Khi đạo hàm nhỏ, đường cong tương đối thoải (như tại điểm $Q$) và các giá trị $y$ thay đổi chậm.

![Hình 9](../images/21_27_Derivatives_and_Rates_of_Change/fig_9.png)

*Hình 9.*

Đặc biệt, nếu $s=f(t)$ là hàm vị trí của một hạt chuyển động dọc theo một đường thẳng, thì $f'(a)$ là tốc độ thay đổi của độ dịch chuyển $s$ theo thời gian $t$. Nói cách khác, $f'(a)$ là vận tốc của hạt tại thời điểm $t=a$. *Tốc độ (speed)* của hạt là giá trị tuyệt đối của vận tốc, tức là $|f'(a)|$.

Trong ví dụ tiếp theo, ta thảo luận ý nghĩa của đạo hàm của một hàm số được định nghĩa bằng lời.

### VÍ DỤ 7

Một nhà sản xuất chế tạo các cuộn vải có khổ rộng cố định. Chi phí sản xuất $x$ mét loại vải này là $C=f(x)$ đô la.

(a) Đạo hàm $f'(x)$ có ý nghĩa gì? Đơn vị của nó là gì?

(b) Về mặt thực tế, việc nói $f'(1000)=9$ có ý nghĩa gì?

(c) Theo bạn giá trị nào lớn hơn, $f'(50)$ hay $f'(500)$? Còn $f'(5000)$ thì sao?

**Lời giải.**

(a) Đạo hàm $f'(x)$ là tốc độ thay đổi tức thời của $C$ theo $x$; tức là $f'(x)$ biểu thị tốc độ thay đổi của chi phí sản xuất theo số mét vải được sản xuất. (Các nhà kinh tế gọi tốc độ thay đổi này là *chi phí biên (marginal cost)*. Ý tưởng này được thảo luận chi tiết hơn ở Mục 3.7 và 4.7.)

Vì $f'(x)=\displaystyle\lim_{\Delta x\to 0}\frac{\Delta C}{\Delta x}$, đơn vị của $f'(x)$ giống với đơn vị của thương hiệu $\Delta C/\Delta x$. Do $\Delta C$ được đo bằng đô la và $\Delta x$ được đo bằng mét, suy ra đơn vị của $f'(x)$ là đô la trên mét.

(b) Phát biểu $f'(1000)=9$ có nghĩa là sau khi đã sản xuất $1000$ mét vải, tốc độ tăng của chi phí sản xuất là $\$9/\text{mét}$. (Khi $x=1000$, $C$ đang tăng nhanh gấp $9$ lần so với $x$.)

> **Ghi chú:** Ở đây ta đang giả sử hàm chi phí có tính chất ổn định; nói cách khác, $C(x)$ không dao động mạnh quanh $x=1000$.

Vì $\Delta x=1$ rất nhỏ so với $x=1000$, ta có thể dùng phép xấp xỉ
$$f'(1000)\approx\frac{\Delta C}{\Delta x}=\frac{\Delta C}{1}=\Delta C$$
và nói rằng chi phí sản xuất mét vải thứ $1000$ (hoặc thứ $1001$) vào khoảng $\$9$.

(c) Tốc độ tăng của chi phí sản xuất (trên mỗi mét) có lẽ sẽ thấp hơn khi $x=500$ so với khi $x=50$ (chi phí làm mét thứ $500$ thấp hơn chi phí làm mét thứ $50$) nhờ *tính kinh tế theo quy mô (economies of scale)*. (Nhà sản xuất tận dụng hiệu quả hơn các chi phí cố định của quá trình sản xuất.) Vì vậy
$$f'(50) > f'(500)$$

Tuy nhiên, khi quy mô sản xuất mở rộng lớn hơn nữa, hoạt động ở quy mô lớn có thể trở nên kém hiệu quả và có thể phát sinh chi phí làm thêm giờ. Do đó hoàn toàn có khả năng tốc độ tăng chi phí cuối cùng sẽ bắt đầu tăng trở lại. Vì vậy có thể xảy ra trường hợp
$$f'(5000) > f'(500) \quad \blacksquare$$

Trong ví dụ sau, ta ước lượng tốc độ thay đổi của nợ công quốc gia theo thời gian. Ở đây hàm số không được cho bởi một công thức mà bởi một bảng giá trị.

### VÍ DỤ 8

Gọi $D(t)$ là nợ quốc gia của Hoa Kỳ tại thời điểm $t$. Bảng bên lề cung cấp các giá trị xấp xỉ của hàm số này thông qua các ước tính cuối năm, tính bằng tỷ đô la, từ năm $2000$ đến năm $2016$. Hãy diễn giải và ước lượng giá trị của $D'(2008)$.

| $t$ | $D(t)$ |
| :---: | :---: |
| $2000$ | $5662.2$ |
| $2004$ | $7596.1$ |
| $2008$ | $10{,}699.8$ |
| $2012$ | $16{,}432.7$ |
| $2016$ | $19{,}976.8$ |

*Nguồn: Bộ Tài chính Hoa Kỳ (US Dept. of the Treasury)* *(Lưu ý: Các mốc năm $t$ trong cột đầu được khôi phục khớp với các khoảng thời gian ở bảng dưới do bị tách khi trích xuất PDF.)*

**Lời giải.** Đạo hàm $D'(2008)$ có nghĩa là tốc độ thay đổi của $D$ theo $t$ khi $t=2008$, tức là tốc độ gia tăng của nợ quốc gia trong năm $2008$. Theo Công thức (5),
$$D'(2008)=\lim_{t\to 2008}\frac{D(t)-D(2008)}{t-2008}$$

Một cách để ước lượng giá trị này là so sánh các tốc độ thay đổi trung bình trên những khoảng thời gian khác nhau bằng cách tính các thương hiệu, như được tổng hợp trong bảng sau.

| Khoảng thời gian $t$ | Tốc độ thay đổi trung bình $= \dfrac{D(t)-D(2008)}{t-2008}$ |
| :---: | :---: |
| $[2000, 2008]$ | $629.7$ |
| $[2004, 2008]$ | $775.93$ |
| $[2008, 2012]$ | $1433.23$ |
| $[2008, 2016]$ | $1159.63$ |

> **Lưu ý về đơn vị:** Đơn vị của tốc độ thay đổi trung bình $\Delta D/\Delta t$ là đơn vị của $\Delta D$ chia cho đơn vị của $\Delta t$, tức là tỷ đô la mỗi năm. Tốc độ thay đổi tức thời là giới hạn của các tốc độ thay đổi trung bình, nên nó được đo bằng cùng đơn vị: tỷ đô la mỗi năm.

Từ bảng này, ta thấy $D'(2008)$ nằm đâu đó giữa $775.93$ và $1433.23$ tỷ đô la mỗi năm. [Ở đây ta đưa ra giả định hợp lý rằng nợ công không biến động quá thất thường giữa năm $2004$ và $2012$.] Một ước lượng tốt cho tốc độ gia tăng nợ quốc gia Hoa Kỳ vào năm $2008$ sẽ là trung bình cộng của hai con số này, tức là
$$D'(2008)\approx 1105\text{ tỷ đô la mỗi năm}$$

Một phương pháp khác là vẽ đồ thị hàm nợ công và ước lượng hệ số góc của tiếp tuyến khi $t=2008$. $\blacksquare$

Trong các Ví dụ 3, 7 và 8, ta đã thấy ba ví dụ cụ thể về tốc độ thay đổi: vận tốc của một vật là tốc độ thay đổi của độ dịch chuyển theo thời gian; chi phí biên là tốc độ thay đổi của chi phí sản xuất theo số lượng sản phẩm được tạo ra; tốc độ thay đổi của nợ công theo thời gian là vấn đề được quan tâm trong kinh tế học. Dưới đây là một vài ví dụ khác về tốc độ thay đổi:

- Trong vật lý, tốc độ thay đổi của công theo thời gian được gọi là *công suất (power)*.
- Các nhà hóa học nghiên cứu một phản ứng hóa học quan tâm đến tốc độ thay đổi nồng độ của một chất phản ứng theo thời gian (gọi là *tốc độ phản ứng (rate of reaction)*).
- Một nhà sinh học quan tâm đến tốc độ thay đổi quần thể của một tập đoàn vi khuẩn theo thời gian.

Thực tế, việc tính các tốc độ thay đổi đóng vai trò quan trọng trong mọi ngành khoa học tự nhiên, trong kỹ thuật, và ngay cả trong các ngành khoa học xã hội. Các ví dụ chi tiết hơn sẽ được trình bày trong Mục 3.7.

Tất cả các tốc độ thay đổi này đều là đạo hàm và do đó đều có thể được diễn giải là hệ số góc của tiếp tuyến. Điều này mang lại ý nghĩa sâu sắc hơn cho việc giải bài toán tiếp tuyến. Bất cứ khi nào ta giải một bài toán liên quan đến tiếp tuyến, ta không chỉ giải một bài toán hình học. Ta cũng đang ngầm giải quyết hàng loạt bài toán về tốc độ thay đổi trong khoa học và kỹ thuật.

---

## 2.7 Bài tập

1. Một đường cong có phương trình $y=f(x)$.

   (a) Viết biểu thức cho hệ số góc của cát tuyến đi qua hai điểm $P(3,f(3))$ và $Q(x,f(x))$.

   (b) Viết biểu thức cho hệ số góc của tiếp tuyến tại $P$.

2. Vẽ đồ thị đường cong $y=e^{x}$ trong các khung nhìn $[-1,1]\times[0,2]$, $[-0.5,0.5]\times[0.5,1.5]$ và $[-0.1,0.1]\times[0.9,1.1]$. Bạn nhận xét gì về đường cong khi phóng to về phía điểm $(0,1)$?

3. (a) Tìm hệ số góc của tiếp tuyến với parabol $y=x^{2}+3x$ tại điểm $(-1,-2)$:
   (i) dùng Định nghĩa 1
   (ii) dùng Công thức (2)

   (b) Tìm phương trình tiếp tuyến ở phần (a).

   (c) Vẽ parabol và tiếp tuyến đó. Để kiểm tra kết quả, hãy phóng to về phía điểm $(-1,-2)$ cho đến khi parabol và tiếp tuyến không thể phân biệt được với nhau.

4. (a) Tìm hệ số góc của tiếp tuyến với đường cong $y=x^{3}+1$ tại điểm $(1,2)$:
   (i) dùng Định nghĩa 1
   (ii) dùng Công thức (2)

   (b) Tìm phương trình tiếp tuyến ở phần (a).

   (c) Vẽ đường cong và tiếp tuyến trong các khung nhìn nhỏ dần có tâm tại $(1,2)$ cho đến khi đường cong và đường thẳng dường như trùng khít nhau.

**5–8** Tìm phương trình tiếp tuyến với đường cong tại điểm đã cho.

5. $y=2x^{2}-5x+1,\quad (3,4)$

6. $y=x^{2}-2x^{3},\quad (1,-1)$

7. $y=\dfrac{x+2}{x-3},\quad (2,-4)$

8. $y=\sqrt{1-3x},\quad (-1,2)$

9. (a) Tìm hệ số góc của tiếp tuyến với đường cong $y=3+4x^{2}-2x^{3}$ tại điểm có hoành độ $x=a$.

   (b) Tìm phương trình các tiếp tuyến tại các điểm $(1,5)$ và $(2,3)$.

   (c) Vẽ đường cong và cả hai tiếp tuyến trên cùng một màn hình.

10. (a) Tìm hệ số góc của tiếp tuyến với đường cong $y=2\sqrt{x}$ tại điểm có hoành độ $x=a$.
