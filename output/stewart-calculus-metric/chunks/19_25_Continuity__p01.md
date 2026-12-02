# 2.5 Tính liên tục (Continuity)

## Tính liên tục của một hàm số (Continuity of a Function)

Ở Mục 2.3 ta thấy giới hạn (limit) của một hàm số khi $x$ tiến tới $a$ thường có thể tìm bằng cách tính giá trị hàm tại $a$. Các hàm có tính chất đó được gọi là **liên tục (continuous)** tại $a$. Định nghĩa toán học của **tính liên tục (continuity)** khớp khá sát với nghĩa thông thường của từ “liên tục” (một quá trình liên tục diễn ra không bị ngắt quãng).

### Định nghĩa 1

Một hàm số $f$ liên tục tại số $a$ nếu
$\lim_{x\to a} f(x)=f(a).$

Định nghĩa 1 ngầm đòi hỏi ba điều nếu $f$ liên tục tại $a$:

1. $f(a)$ xác định (tức $a$ thuộc miền xác định (domain) của $f$)
2. $\lim_{x\to a} f(x)$ tồn tại
3. $\lim_{x\to a} f(x)=f(a)$

Định nghĩa nói rằng $f$ liên tục tại $a$ nếu $f(x)$ tiến tới $f(a)$ khi $x$ tiến tới $a$. Vậy hàm liên tục $f$ có tính chất: thay đổi nhỏ của $x$ chỉ gây thay đổi nhỏ của $f(x)$. Thật vậy, thay đổi của $f(x)$ có thể giữ nhỏ tùy ý bằng cách giữ thay đổi của $x$ đủ nhỏ.

Nếu $f$ xác định gần $a$ (tức xác định trên một khoảng mở chứa $a$, có thể trừ tại $a$), ta nói $f$ **gián đoạn (discontinuous)** tại $a$ (hoặc $f$ có **điểm gián đoạn (discontinuity)** tại $a$) nếu $f$ không liên tục tại $a$.

Các hiện tượng vật lý thường liên tục. Chẳng hạn, độ dịch chuyển hoặc vận tốc của xe biến thiên liên tục theo thời gian, cũng như chiều cao của một người. Nhưng gián đoạn vẫn xảy ra, ví dụ trong dòng điện. [Hàm Heaviside (Heaviside function), đã giới thiệu ở Mục 2.2, gián đoạn tại $0$ vì $\lim_{t\to 0} H(t)$ không tồn tại.]

Về mặt hình học, có thể nghĩ hàm liên tục tại mọi số trên một khoảng như hàm có đồ thị không bị đứt: có thể vẽ đồ thị mà không nhấc bút khỏi giấy.

Như *Hình 1*, nếu $f$ liên tục thì các điểm $(x,f(x))$ trên đồ thị tiến tới điểm $(a,f(a))$ trên đồ thị — không có khoảng trống trên đường cong.

![Hình 1](../images/19_25_Continuity/fig_1.png)

*Hình 1.*

### VÍ DỤ 1

*Hình 2* cho đồ thị của hàm $f$. $f$ gián đoạn tại những số nào? Vì sao?

![Hình 2](../images/19_25_Continuity/fig_2.png)

*Hình 2.*

**Lời giải.** Có vẻ gián đoạn khi $a=1$ vì đồ thị bị đứt. Lý do chính thức: $f(1)$ không xác định.

Đồ thị cũng đứt khi $a=3$, nhưng lý do khác: $f(3)$ xác định nhưng $\lim_{x\to 3} f(x)$ không tồn tại (giới hạn trái và phải khác nhau). Vậy $f$ gián đoạn tại $3$.

Còn $a=5$? Ở đây $f(5)$ xác định và $\lim_{x\to 5} f(x)$ tồn tại (giới hạn trái và phải bằng nhau). Nhưng
$\lim_{x\to 5} f(x)\neq f(5),$
nên $f$ gián đoạn tại $5$. $\blacksquare$

Bây giờ xét cách phát hiện gián đoạn khi hàm cho bởi công thức.

### VÍ DỤ 2

Mỗi hàm sau gián đoạn ở đâu?

(a) $f(x)=\dfrac{x^{2}-x-2}{x-2}$

(b) $f(x)=\begin{cases}\dfrac{x^{2}-x-2}{x-2} & \text{nếu } x\neq 2\\ 1 & \text{nếu } x=2\end{cases}$

(c) $f(x)=\begin{cases}\dfrac{1}{x^{2}} & \text{nếu } x\neq 0\\ 1 & \text{nếu } x=0\end{cases}$

(d) $f(x)=\llbracket x\rrbracket$ (hàm phần nguyên lớn nhất / greatest integer function)

**Lời giải.** (a) $f(2)$ không xác định nên $f$ gián đoạn tại $2$. Sau này sẽ thấy $f$ liên tục tại mọi số khác.

(b) Ở đây $f(2)=1$ xác định và
$\lim_{x\to 2} f(x)=\lim_{x\to 2}\frac{x^{2}-x-2}{x-2}=\lim_{x\to 2}\frac{(x-2)(x+1)}{x-2}=\lim_{x\to 2}(x+1)=3$
tồn tại. Nhưng $\lim_{x\to 2} f(x)\neq f(2)$, nên $f$ không liên tục tại $2$.

(c) $f(0)=1$ xác định nhưng $\lim_{x\to 0} f(x)=\lim_{x\to 0}\dfrac{1}{x^{2}}$ không tồn tại (xem Ví dụ 2.2.6). Vậy $f$ gián đoạn tại $0$.

(d) Hàm phần nguyên lớn nhất $f(x)=\llbracket x\rrbracket$ gián đoạn tại mọi số nguyên vì $\lim_{x\to n}\llbracket x\rrbracket$ không tồn tại nếu $n$ nguyên (xem Ví dụ 2.3.10 và Bài tập 2.3.55). $\blacksquare$

*Hình 3* là đồ thị các hàm trong Ví dụ 2. Mỗi trường hợp không thể vẽ mà không nhấc bút vì có lỗ, đứt, hoặc nhảy trên đồ thị. Loại gián đoạn ở (a) và (b) gọi là **gián đoạn khử được (removable discontinuity)** vì có thể khử bằng cách định nghĩa lại $f$ chỉ tại số $2$. [Nếu đặt $f(2)=3$ thì $f$ tương đương $t(x)=x+1$, hàm liên tục.] Gián đoạn ở (c) gọi là **gián đoạn vô hạn (infinite discontinuity)**. Các gián đoạn ở (d) gọi là **gián đoạn nhảy (jump discontinuities)** vì hàm “nhảy” từ giá trị này sang giá trị khác.

![Hình 3](../images/19_25_Continuity/fig_3.png)

*Hình 3. Đồ thị các hàm trong Ví dụ 2: (a)–(b) gián đoạn khử được; (c) vô hạn; (d) nhảy.*

### Định nghĩa 2

Hàm $f$ **liên tục bên phải** tại số $a$ nếu
$\lim_{x\to a^{+}} f(x)=f(a)$
và **liên tục bên trái** tại $a$ nếu
$\lim_{x\to a^{-}} f(x)=f(a).$

### VÍ DỤ 3

Tại mỗi số nguyên $n$, hàm $f(x)=\llbracket x\rrbracket$ [xem *Hình 3*(d)] liên tục bên phải nhưng gián đoạn bên trái vì
$\lim_{x\to n^{+}} f(x)=\lim_{x\to n^{+}}\llbracket x\rrbracket=n=f(n)$
nhưng
$\lim_{x\to n^{-}} f(x)=\lim_{x\to n^{-}}\llbracket x\rrbracket=n-1\neq f(n).$ $\blacksquare$

### Định nghĩa 3

Hàm $f$ **liên tục trên một khoảng** nếu liên tục tại mọi số trong khoảng đó. (Nếu $f$ chỉ xác định một phía của điểm cuối khoảng, “liên tục tại điểm cuối” hiểu là liên tục bên phải hoặc bên trái tương ứng.)

### VÍ DỤ 4

Chứng tỏ $f(x)=1-\sqrt{1-x^{2}}$ liên tục trên khoảng $[-1,1]$.

**Lời giải.** Nếu $-1<a<1$, dùng các Luật giới hạn ở Mục 2.3:
$\lim_{x\to a} f(x)=\lim_{x\to a}\bigl(1-\sqrt{1-x^{2}}\bigr)=1-\lim_{x\to a}\sqrt{1-x^{2}}$
$=1-\sqrt{\lim_{x\to a}(1-x^{2})}=1-\sqrt{1-a^{2}}=f(a).$
Vậy theo Định nghĩa 1, $f$ liên tục tại $a$ nếu $-1<a<1$. Tính tương tự cho thấy
$\lim_{x\to -1^{+}} f(x)=1=f(-1)\quad\text{và}\quad\lim_{x\to 1^{-}} f(x)=1=f(1),$
nên $f$ liên tục bên phải tại $-1$ và liên tục bên trái tại $1$. Theo Định nghĩa 3, $f$ liên tục trên $[-1,1]$. Đồ thị $f$ ở *Hình 4* là nửa dưới của đường tròn
$x^{2}+(y-1)^{2}=1.$ $\blacksquare$

![Hình 4](../images/19_25_Continuity/fig_4.png)

*Hình 4. $y=1-\sqrt{1-x^{2}}$.*

## Tính chất của hàm liên tục (Properties of Continuous Functions)

Thay vì luôn dùng Định nghĩa 1–3 như Ví dụ 4, thường tiện dùng định lý sau — xây hàm liên tục phức tạp từ hàm đơn giản.

### Định lý 4

Nếu $f$ và $t$ liên tục tại $a$ và $c$ là hằng số thì các hàm sau cũng liên tục tại $a$:

1. $f+t$
2. $f-t$
3. $cf$
4. $ft$
5. $\dfrac{f}{t}$ nếu $t(a)\neq 0$

**Chứng minh.** Mỗi phần theo Luật giới hạn tương ứng ở Mục 2.3. Ví dụ phần 1: vì $f$ và $t$ liên tục tại $a$,
$\lim_{x\to a} f(x)=f(a),\qquad\lim_{x\to a} t(x)=t(a).$
Do đó
$\lim_{x\to a}(f+t)(x)=\lim_{x\to a}\bigl(f(x)+t(x)\bigr)=\lim_{x\to a} f(x)+\lim_{x\to a} t(x)=f(a)+t(a)=(f+t)(a).$
Vậy $f+t$ liên tục tại $a$. $\blacksquare$

Từ Định lý 4 và Định nghĩa 3: nếu $f$ và $t$ liên tục trên một khoảng thì $f+t$, $f-t$, $cf$, $ft$, và (nếu $t$ không bao giờ $0$) $f/t$ cũng liên tục trên khoảng đó.

Định lý sau đã nêu ở Mục 2.3 dưới tên **Tính chất thế trực tiếp (Direct Substitution Property)**.

### Định lý 5

(a) Mọi đa thức liên tục mọi nơi; tức liên tục trên $\mathbb{R}=(-\infty,\infty)$.

(b) Mọi hàm hữu tỷ liên tục tại mọi điểm nó xác định; tức liên tục trên miền xác định của nó.

**Chứng minh.** (a) Đa thức có dạng
$P(x)=c_{n}x^{n}+c_{n-1}x^{n-1}+\cdots+c_{1}x+c_{0}$
với $c_{0},\ldots,c_{n}$ hằng. Ta có $\lim_{x\to a} c_{0}=c_{0}$ và $\lim_{x\to a} x^{m}=a^{m}$ ($m=1,\ldots,n$). Đó chính là nói $f(x)=x^{m}$ liên tục. Theo phần 3 Định lý 4, $t(x)=c x^{m}$ liên tục. Vì $P$ là tổng các hàm dạng đó và một hàm hằng, phần 1 Định lý 4 cho $P$ liên tục.

(b) Hàm hữu tỷ có dạng $f(x)=\dfrac{P(x)}{Q(x)}$ với $P$, $Q$ đa thức. Miền xác định $D=\{x\in\mathbb{R}: Q(x)\neq 0\}$. Từ (a), $P$ và $Q$ liên tục mọi nơi; theo phần 5 Định lý 4, $f$ liên tục tại mọi số trong $D$. $\blacksquare$

Minh họa Định lý 5: thể tích quả cầu biến thiên liên tục theo bán kính vì $V(r)=\dfrac{4}{3}\pi r^{3}$ là đa thức theo $r$. Tương tự, nếu ném bóng thẳng đứng với vận tốc ban đầu $15\,\mathrm{m/s}$ thì độ cao (mét) sau $t$ giây là $h=15t-4{,}9t^{2}$ — cũng đa thức, nên độ cao liên tục theo thời gian như ta kỳ vọng.

Biết hàm nào liên tục giúp tính một số giới hạn rất nhanh. So với Ví dụ 2.3.2(b):

### VÍ DỤ 5

Tìm $\displaystyle\lim_{x\to -2}\dfrac{x^{3}+2x^{2}-1}{5-3x}$.

**Lời giải.** Hàm $f(x)=\dfrac{x^{3}+2x^{2}-1}{5-3x}$ là hữu tỷ nên theo Định lý 5 liên tục trên miền $\{x:x\neq 5/3\}$. Do đó
$\lim_{x\to -2}\frac{x^{3}+2x^{2}-1}{5-3x}=\lim_{x\to -2} f(x)=f(-2)=\frac{(-2)^{3}+2(-2)^{2}-1}{5-3(-2)}=\frac{-8+8-1}{5+6}=-\frac{1}{11}.$ $\blacksquare$

Hầu hết hàm quen thuộc liên tục tại mọi số trong miền xác định. Luật giới hạn 11 ở Mục 2.3 chính là nói các hàm căn liên tục. Từ đồ thị $\sin$ và $\cos$ (Hình 1.2.19) ta đoán chúng liên tục.

Từ định nghĩa $\sin$ và $\cos$, tọa độ điểm $P$ trên *Hình 5* là $(\cos\theta,\sin\theta)$. Khi $\theta\to 0$, $P$ tiến tới $(1,0)$ nên $\cos\theta\to 1$ và $\sin\theta\to 0$. Vậy
$\lim_{\theta\to 0}\cos\theta=1,\qquad\lim_{\theta\to 0}\sin\theta=0.\qquad(6)$
Vì $\cos 0=1$ và $\sin 0=0$, (6) khẳng định $\cos$ và $\sin$ liên tục tại $0$. Công thức cộng sau đó suy ra chúng liên tục mọi nơi (xem Bài tập 66 và 67).

![Hình 5](../images/19_25_Continuity/fig_5.png)

*Hình 5.*

(Cách khác chứng minh (6): dùng Định lý kẹp với bất đẳng thức $\sin\theta<\theta$ với $\theta>0$, chứng minh ở Mục 3.3.)

Theo phần 5 Định lý 4, $\tan x=\dfrac{\sin x}{\cos x}$ liên tục trừ khi $\cos x=0$, tức $x$ là bội lẻ của $\pi/2$. Vậy $y=\tan x$ có gián đoạn vô hạn khi $x=\pm\pi/2,\ \pm 3\pi/2,\ \pm 5\pi/2,\ldots$ (xem *Hình 6*).

![Hình 6](../images/19_25_Continuity/fig_6.png)

*Hình 6. $y=\tan x$.*

Hàm nghịch đảo (inverse function) của mọi hàm liên tục một-một (one-to-one) cũng liên tục. (Chứng minh ở Phụ lục F; trực giác hình học: đồ thị $f^{-1}$ phản xạ đồ thị $f$ qua $y=x$, nên nếu $f$ không đứt thì $f^{-1}$ cũng không.) Vậy các hàm lượng giác nghịch đảo liên tục.

Ở Mục 1.4 ta định nghĩa hàm mũ (exponential function) $y=b^{x}$ để “lấp lỗ” trên đồ thị khi $x$ hữu tỷ — chính định nghĩa đó làm $y=b^{x}$ liên tục trên $\mathbb{R}$. Do đó hàm nghịch đảo $y=\log_{b} x$ liên tục trên $(0,\infty)$.

### Định lý 7

Các loại hàm sau liên tục tại mọi số trong miền xác định của chúng:

- đa thức
- hàm hữu tỷ
- hàm căn
- hàm lượng giác (trigonometric functions)
- hàm lượng giác nghịch đảo
- hàm mũ
- hàm logarit

### VÍ DỤ 6

Hàm $f(x)=\dfrac{\ln x+\tan^{-1}x}{x^{2}-1}$ liên tục ở đâu?

**Lời giải.** Theo Định lý 7, $y=\ln x$ liên tục với $x>0$ và $y=\tan^{-1}x$ liên tục trên $\mathbb{R}$. Theo phần 1 Định lý 4, $y=\ln x+\tan^{-1}x$ liên tục trên $(0,\infty)$. Mẫu số $y=x^{2}-1$ là đa thức nên liên tục mọi nơi. Theo phần 5 Định lý 4, $f$ liên tục tại mọi $x>0$ trừ khi $x^{2}-1=0\Leftrightarrow x=\pm 1$. Vì miền đã yêu cầu $x>0$, chỉ loại $x=1$. Vậy $f$ liên tục trên $(0,1)$ và $(1,\infty)$. $\blacksquare$

### VÍ DỤ 7

Tính $\displaystyle\lim_{x\to\pi}\dfrac{\sin x}{2+\cos x}$.

**Lời giải.** Định lý 7: $y=\sin x$ liên tục. Mẫu số $y=2+\cos x$ là tổng hai hàm liên tục nên liên tục; và không bao giờ $0$ vì $\cos x\ge -1$ nên $2+\cos x>0$. Vậy tỷ số $f(x)=\dfrac{\sin x}{2+\cos x}$ liên tục mọi nơi. Theo định nghĩa hàm liên tục,
$\lim_{x\to\pi}\frac{\sin x}{2+\cos x}=\lim_{x\to\pi} f(x)=f(\pi)=\frac{\sin\pi}{2+\cos\pi}=\frac{0}{2+(-1)}=0.$ $\blacksquare$

Cách khác kết hợp hàm liên tục $f$ và $t$ là lập **hàm hợp (composite function)** $f\circ t$. Hệ quả của định lý sau:

### Định lý 8

Nếu $f$ liên tục tại $b$ và $\lim_{x\to a} t(x)=b$ thì
$\lim_{x\to a} f\bigl(t(x)\bigr)=f(b).$
Nói cách khác,
$\lim_{x\to a} f\bigl(t(x)\bigr)=f\Bigl(\lim_{x\to a} t(x)\Bigr).$

Định lý nói: có thể đưa ký hiệu giới hạn “qua” ký hiệu hàm nếu hàm liên tục và giới hạn tồn tại — đảo thứ tự hai ký hiệu.

Trực giác: nếu $x$ gần $a$ thì $t(x)$ gần $b$; vì $f$ liên tục tại $b$, $f(t(x))$ gần $f(b)$. Chứng minh ở Phụ lục F.

### VÍ DỤ 8

Tính $\displaystyle\lim_{x\to 1}\arcsin\Bigl(\dfrac{1-\sqrt{x}}{1-x}\Bigr)$.

**Lời giải.** Vì $\arcsin$ liên tục, áp dụng Định lý 8:
$\lim_{x\to 1}\arcsin\Bigl(\frac{1-\sqrt{x}}{1-x}\Bigr)=\arcsin\Bigl(\lim_{x\to 1}\frac{1-\sqrt{x}}{1-x}\Bigr)$
$=\arcsin\Bigl(\lim_{x\to 1}\frac{1-\sqrt{x}}{(1-\sqrt{x})(1+\sqrt{x})}\Bigr)=\arcsin\Bigl(\lim_{x\to 1}\frac{1}{1+\sqrt{x}}\Bigr)=\arcsin\frac{1}{2}=\frac{\pi}{6}.$ $\blacksquare$

Áp dụng Định lý 8 với $f(x)=\sqrt[n]{x}$ ($n$ nguyên dương):
$f\bigl(t(x)\bigr)=\sqrt[n]{t(x)},\qquad f\Bigl(\lim_{x\to a} t(x)\Bigr)=\sqrt[n]{\lim_{x\to a} t(x)}.$
Thay vào Định lý 8 được
$\lim_{x\to a}\sqrt[n]{t(x)}=\sqrt[n]{\lim_{x\to a} t(x)},$
tức Luật giới hạn 7 đã được chứng minh (giả sử các căn tồn tại).

### Định lý 9

Nếu $t$ liên tục tại $a$ và $f$ liên tục tại $t(a)$ thì hàm hợp $f\circ t$ cho bởi $(f\circ t)(x)=f(t(x))$ liên tục tại $a$.

Thường nói không chính thức: “hàm liên tục của hàm liên tục là hàm liên tục.”

**Chứng minh.** Vì $t$ liên tục tại $a$, $\lim_{x\to a} t(x)=t(a)$. Vì $f$ liên tục tại $b=t(a)$, Định lý 8 cho
$\lim_{x\to a} f\bigl(t(x)\bigr)=f\bigl(t(a)\bigr),$
tức $h(x)=f(t(x))$ liên tục tại $a$; vậy $f\circ t$ liên tục tại $a$. $\blacksquare$

### VÍ DỤ 9

Các hàm sau liên tục ở đâu?

(a) $h(x)=\sin(x^{2})$

(b) $F(x)=\ln(1+\cos x)$

**Lời giải.** (a) $h(x)=f(t(x))$ với $t(x)=x^{2}$ và $f(x)=\sin x$. $t$ liên tục trên $\mathbb{R}$ (đa thức) và $f$ liên tục mọi nơi; theo Định lý 9, $h=f\circ t$ liên tục trên $\mathbb{R}$.

(b) Theo Định lý 7, $f(x)=\ln x$ liên tục và $t(x)=1+\cos x$ liên tục. Theo Định lý 9, $F(x)=f(t(x))$ liên tục ở mọi điểm nó xác định. Biểu thức $\ln(1+\cos x)$ xác định khi $1+\cos x>0$, không xác định khi $\cos x=-1$, tức $x=\pm\pi,\ \pm 3\pi,\ldots$. Vậy $F$ gián đoạn khi $x$ là bội lẻ của $\pi$ và liên tục trên các khoảng giữa các giá trị đó (xem *Hình 7*). $\blacksquare$

![Hình 7](../images/19_25_Continuity/fig_7.png)

*Hình 7. $y=\ln(1+\cos x)$.*

## Định lý giá trị trung gian (The Intermediate Value Theorem)

Tính chất quan trọng của hàm liên tục được nêu bởi định lý sau (chứng minh trong sách giải tích nâng cao hơn).

### Định lý 10 (Định lý giá trị trung gian)

Giả sử $f$ liên tục trên đoạn đóng $[a,b]$ và $N$ là số bất kỳ nằm giữa $f(a)$ và $f(b)$, với $f(a)\neq f(b)$. Khi đó tồn tại số $c$ trong $(a,b)$ sao cho $f(c)=N$.

Định lý nói hàm liên tục nhận mọi giá trị trung gian giữa $f(a)$ và $f(b)$. Minh họa ở *Hình 8*: $N$ có thể đạt một lần [phần (a)] hoặc nhiều lần [phần (b)].

![Hình 8](../images/19_25_Continuity/fig_8.png)

*Hình 8.*

Nếu nghĩ hàm liên tục là hàm đồ thị không lỗ/không đứt, dễ tin định lý đúng. Hình học: mọi đường ngang $y=N$ giữa $y=f(a)$ và $y=f(b)$ như *Hình 9* — đồ thị không thể “nhảy qua” đường đó; phải cắt $y=N$ ở đâu đó. Quan trọng: $f$ trong Định lý 10 phải liên tục. Nói chung định lý **không** đúng với hàm gián đoạn (xem Bài tập 52).

![Hình 9](../images/19_25_Continuity/fig_9.png)

*Hình 9.*

Một ứng dụng là định vị nghiệm phương trình.

### VÍ DỤ 10

Chứng tỏ phương trình $4x^{3}-6x^{2}+3x-2=0$ có nghiệm giữa $1$ và $2$.

**Lời giải.** Đặt $f(x)=4x^{3}-6x^{2}+3x-2$. Tìm $c\in(1,2)$ với $f(c)=0$. Lấy $a=1$, $b=2$, $N=0$ trong Định lý 10.
$f(1)=4-6+3-2=-1<0,\qquad f(2)=32-24+6-2=12>0.$
Vậy $f(1)<0<f(2)$; $N=0$ nằm giữa $f(1)$ và $f(2)$. $f$ liên tục vì là đa thức, nên Định lý giá trị trung gian cho số $c$ giữa $1$ và $2$ với $f(c)=0$. Nói khác: phương trình có ít nhất một nghiệm trong $(1,2)$.

Định vị chính xác hơn bằng cách dùng lại định lý: $f(1{,}2)=-0{,}128<0$ và $f(1{,}3)=0{,}548>0$ nên nghiệm nằm giữa $1{,}2$ và $1{,}3$. Máy tính (thử–sai) cho $f(1{,}22)=-0{,}007008<0$ và $f(1{,}23)=0{,}056068>0$, nên nghiệm nằm trong $(1{,}22,1{,}23)$. $\blacksquare$

Có thể dùng máy tính vẽ đồ thị (graphing calculator) minh họa Ví dụ 10. *Hình 10* là đồ thị $f$ trong khung nhìn $[-1,3]$ × $[-3,3]$ — thấy đồ thị cắt trục $x$ giữa $1$ và $2$. *Hình 11* là kết quả phóng to khung $[1{,}2,1{,}3]$ × $[-0{,}2,0{,}2]$.

![Hình 10](../images/19_25_Continuity/fig_10.png)

*Hình 10.*

![Hình 11](../images/19_25_Continuity/fig_11.png)

*Hình 11.*

Thật ra Định lý giá trị trung gian còn nằm trong cách thiết bị vẽ đồ thị hoạt động: máy tính một số hữu hạn điểm trên đồ thị và bật các pixel chứa chúng; nó giả sử hàm liên tục và nhận mọi giá trị trung gian giữa hai điểm liên tiếp, rồi “nối các chấm” bằng cách bật các pixel trung gian.

## 2.5 Bài tập

1. Viết phương trình diễn đạt rằng hàm $f$ liên tục tại số $4$.

2. Nếu $f$ liên tục trên $(-\infty,\infty)$, bạn có thể nói gì về đồ thị của nó?

3. (a) Từ đồ thị $f$ cho sẵn, nêu các số mà $f$ gián đoạn và giải thích vì sao.

(b) Với mỗi số ở (a), xác định $f$ liên tục bên phải, bên trái, hay không phía nào.

4. Từ đồ thị $t$ cho sẵn, nêu các số mà $t$ gián đoạn và giải thích vì sao.

**5–6** Cho đồ thị hàm $f$.

(a) Tại những số $a$ nào $\lim_{x\to a} f(x)$ không tồn tại?

(b) Tại những số $a$ nào $f$ không liên tục?

(c) Tại những số $a$ nào $\lim_{x\to a} f(x)$ tồn tại nhưng $f$ không liên tục tại $a$?

7–10 Phác họa đồ thị hàm $f$ xác định trên $\mathbb{R}$ và liên tục trừ các gián đoạn nêu.

7. Gián đoạn khử được tại $-2$, gián đoạn vô hạn tại $2$.

8. Gián đoạn nhảy tại $-3$, gián đoạn khử được tại $4$.

9. Gián đoạn tại $0$ và $3$, nhưng liên tục bên phải tại $0$ và bên trái tại $3$.

10. Chỉ liên tục bên trái tại $-1$; không liên tục bên trái lẫn bên phải tại $3$.

11. Phí cầu đường $T$ trên một đoạn đường là $\$5$, trừ giờ cao điểm (7–10 sáng và 4–7 chiều) khi phí là $\$7$.

(a) Phác họa đồ thị $T$ theo thời gian $t$ (giờ kể từ nửa đêm).

(b) Thảo luận các gián đoạn của hàm và ý nghĩa đối với người dùng đường.

12. Giải thích vì sao mỗi hàm liên tục hoặc gián đoạn.

(a) Nhiệt độ tại một vị trí cụ thể như hàm của thời gian
