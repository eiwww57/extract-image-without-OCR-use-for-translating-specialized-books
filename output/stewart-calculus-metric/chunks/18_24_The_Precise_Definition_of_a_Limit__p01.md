# 2.4 Định nghĩa chính xác của giới hạn (The Precise Definition of a Limit)

## Định nghĩa chính xác của giới hạn (The Precise Definition of a Limit)

Định nghĩa trực giác về **giới hạn (limit)** nêu ở Mục 2.2 chưa đủ chặt chẽ cho một số mục đích vì những cụm từ như “$x$ gần $2$” và “$f(x)$ ngày càng tiến gần $L$” còn mơ hồ. Để có thể chứng minh một cách dứt khoát rằng

$$\lim_{x\to 0}\left(x^{3}+\frac{\cos 5x}{10{,}000}\right)=0.0001 \qquad \text{hoặc} \qquad \lim_{x\to 0}\frac{\sin x}{x}=1,$$

ta cần phát biểu định nghĩa giới hạn một cách chính xác.

Để tạo động lực cho định nghĩa chính xác của giới hạn, hãy xét **hàm số (function)**

$$f(x)=\begin{cases} 2x-1 & \text{nếu } x\neq 3 \\ 6 & \text{nếu } x=3 \end{cases}$$

Về mặt trực giác, rõ ràng khi $x$ gần $3$ nhưng $x\neq 3$, thì $f(x)$ gần $5$, và do đó $\lim_{x\to 3} f(x)=5$. Để nắm được thông tin chi tiết hơn về cách $f(x)$ biến thiên khi $x$ gần $3$, ta đặt câu hỏi sau:

$x$ phải gần $3$ đến mức nào để $f(x)$ sai khác $5$ ít hơn $0.1$?

Khoảng cách từ $x$ đến $3$ là $|x-3|$ và khoảng cách từ $f(x)$ đến $5$ là $|f(x)-5|$, nên bài toán của ta là tìm một số $\delta$ (chữ cái Hy Lạp *delta*) sao cho

$$|f(x)-5|<0.1 \quad \text{nếu} \quad |x-3|<\delta \ \text{nhưng} \ x\neq 3$$

Nếu $|x-3|>0$ thì $x\neq 3$, do đó một cách phát biểu tương đương của bài toán là tìm một số $\delta$ sao cho

$$|f(x)-5|<0.1 \quad \text{nếu} \quad 0<|x-3|<\delta$$

Chú ý rằng nếu $0<|x-3|<(0.1)/2=0.05$, thì

$$|f(x)-5|=|(2x-1)-5|=|2x-6|=2|x-3|<2(0.05)=0.1$$

tức là

$$|f(x)-5|<0.1 \quad \text{nếu} \quad 0<|x-3|<0.05$$

Như vậy, một đáp án cho bài toán là $\delta=0.05$; nghĩa là nếu $x$ nằm trong khoảng cách $0.05$ tính từ $3$, thì $f(x)$ sẽ nằm trong khoảng cách $0.1$ tính từ $5$.

Nếu ta thay số $0.1$ trong bài toán bằng số nhỏ hơn là $0.01$, thì bằng cùng phương pháp đó ta tìm được rằng $f(x)$ sẽ sai khác $5$ ít hơn $0.01$ miễn là $x$ sai khác $3$ ít hơn $(0.01)/2=0.005$:

$$|f(x)-5|<0.01 \quad \text{nếu} \quad 0<|x-3|<0.005$$

Tương tự,

$$|f(x)-5|<0.001 \quad \text{nếu} \quad 0<|x-3|<0.0005$$

Các số $0.1$, $0.01$ và $0.001$ mà ta vừa xét là những **dung sai sai số (error tolerances)** mà ta có thể cho phép. Để $5$ là giới hạn chính xác của $f(x)$ khi $x$ tiến tới $3$, ta không chỉ phải làm cho hiệu giữa $f(x)$ và $5$ nhỏ hơn ba con số này; ta phải làm được điều đó nhỏ hơn *mọi* số dương bất kỳ. Và bằng cùng lập luận như trên, ta hoàn toàn làm được! Nếu ký hiệu $\varepsilon$ (chữ cái Hy Lạp *epsilon*) cho một số dương tùy ý, thì như trước ta tìm được

$$|f(x)-5|<\varepsilon \quad \text{nếu} \quad 0<|x-3|<\delta=\frac{\varepsilon}{2} \tag{1}$$

Đây là cách nói chính xác rằng $f(x)$ gần $5$ khi $x$ gần $3$, bởi vì (1) cho thấy ta có thể làm cho các giá trị của $f(x)$ nằm trong một khoảng cách $\varepsilon$ tùy ý quanh $5$ bằng cách giới hạn các giá trị của $x$ nằm trong khoảng cách $\varepsilon/2$ quanh $3$ (nhưng $x\neq 3$).

Lưu ý rằng (1) có thể viết lại như sau:

$$\text{nếu } 3-\delta < x < 3+\delta \ (x\neq 3) \quad \text{thì} \quad 5-\varepsilon < f(x) < 5+\varepsilon$$

và điều này được minh họa trong *Hình 1*. Bằng cách lấy các giá trị của $x$ ($\neq 3$) nằm trong khoảng $(3-\delta, 3+\delta)$, ta có thể làm cho các giá trị của $f(x)$ nằm trong khoảng $(5-\varepsilon, 5+\varepsilon)$. Dựa theo mô hình của (1), ta đưa ra định nghĩa chính xác của giới hạn.

![Hình 1](../images/18_24_The_Precise_Definition_of_a_Limit/fig_1.png)

*Hình 1.*

### Định nghĩa 2 (Định nghĩa chính xác của giới hạn)

Giả sử $f$ là một hàm số xác định trên một **khoảng mở (open interval)** chứa số $a$, có thể ngoại trừ tại chính $a$. Khi đó ta nói rằng giới hạn của $f(x)$ khi $x$ tiến tới $a$ là $L$, và ta viết

$$\lim_{x\to a} f(x)=L$$

nếu với mọi số $\varepsilon > 0$ đều tồn tại một số $\delta > 0$ sao cho

$$\text{nếu } 0<|x-a|<\delta \quad \text{thì} \quad |f(x)-L|<\varepsilon$$

Theo truyền thống, người ta dùng các chữ cái Hy Lạp $\varepsilon$ và $\delta$ trong định nghĩa chính xác của giới hạn.

Vì $|x-a|$ là khoảng cách từ $x$ đến $a$ và $|f(x)-L|$ là khoảng cách từ $f(x)$ đến $L$, và vì $\varepsilon$ có thể nhỏ tùy ý, định nghĩa giới hạn có thể phát biểu bằng lời như sau:

$\lim_{x\to a} f(x)=L$ nghĩa là khoảng cách giữa $f(x)$ và $L$ có thể làm nhỏ tùy ý bằng cách đòi hỏi khoảng cách từ $x$ đến $a$ đủ nhỏ (nhưng khác $0$).

Hoặc nói cách khác, $\lim_{x\to a} f(x)=L$ nghĩa là các giá trị của $f(x)$ có thể làm gần $L$ bao nhiêu tùy thích bằng cách đòi hỏi $x$ đủ gần $a$ (nhưng không bằng $a$).

Ta cũng có thể phát biểu lại Định nghĩa 2 theo ngôn ngữ khoảng bằng cách nhận xét rằng bất đẳng thức $|x-a|<\delta$ tương đương với $-\delta<x-a<\delta$, từ đó có thể viết thành $a-\delta<x<a+\delta$. Ngoài ra, $0<|x-a|$ đúng khi và chỉ khi $x-a\neq 0$, tức là $x\neq a$. Tương tự, bất đẳng thức $|f(x)-L|<\varepsilon$ tương đương với cặp bất đẳng thức $L-\varepsilon<f(x)<L+\varepsilon$. Do đó, theo ngôn ngữ khoảng, Định nghĩa 2 có thể phát biểu như sau:

$\lim_{x\to a} f(x)=L$ nghĩa là với mọi $\varepsilon>0$ (dù $\varepsilon$ nhỏ đến đâu), ta có thể tìm được $\delta>0$ sao cho nếu $x$ nằm trong khoảng mở $(a-\delta,a+\delta)$ và $x\neq a$, thì $f(x)$ nằm trong khoảng mở $(L-\varepsilon,L+\varepsilon)$.

Ta diễn giải phát biểu này về mặt hình học bằng cách biểu diễn hàm số qua một sơ đồ mũi tên như trong *Hình 2*, trong đó $f$ ánh xạ một tập con của $\mathbb{R}$ lên một tập con khác của $\mathbb{R}$.

![Hình 2](../images/18_24_The_Precise_Definition_of_a_Limit/fig_2.png)

*Hình 2.*

Định nghĩa giới hạn nói rằng nếu cho trước bất kỳ khoảng nhỏ $(L-\varepsilon,L+\varepsilon)$ nào quanh $L$, thì ta có thể tìm được một khoảng $(a-\delta,a+\delta)$ quanh $a$ sao cho $f$ ánh xạ mọi điểm trong $(a-\delta,a+\delta)$ (có thể trừ điểm $a$) vào trong khoảng $(L-\varepsilon,L+\varepsilon)$. (Xem *Hình 3*.)

![Hình 3](../images/18_24_The_Precise_Definition_of_a_Limit/fig_3.png)

*Hình 3.*

Một cách diễn giải hình học khác của giới hạn có thể đưa ra thông qua đồ thị của hàm số. Nếu cho trước $\varepsilon>0$, ta vẽ các đường thẳng nằm ngang $y=L+\varepsilon$ và $y=L-\varepsilon$ cùng với đồ thị của $f$. (Xem *Hình 4*.) Nếu $\lim_{x\to a} f(x)=L$, thì ta có thể tìm được một số $\delta>0$ sao cho nếu giới hạn $x$ nằm trong khoảng $(a-\delta,a+\delta)$ và lấy $x\neq a$, thì đường cong $y=f(x)$ nằm hoàn toàn giữa hai đường thẳng $y=L-\varepsilon$ và $y=L+\varepsilon$. (Xem *Hình 5*.) Bạn có thể thấy rằng nếu đã tìm được một giá trị $\delta$ như vậy, thì mọi giá trị $\delta$ nhỏ hơn cũng đều thỏa mãn.

![Hình 4](../images/18_24_The_Precise_Definition_of_a_Limit/fig_4.png)

*Hình 4.*

![Hình 5](../images/18_24_The_Precise_Definition_of_a_Limit/fig_5.png)

*Hình 5.*

Điều quan trọng cần nhận thức là quá trình minh họa trong *Hình 4* và *Hình 5* phải đúng với *mọi* số dương $\varepsilon$, bất kể nó được chọn nhỏ đến đâu. *Hình 6* cho thấy nếu chọn một giá trị $\varepsilon$ nhỏ hơn, thì có thể đòi hỏi một giá trị $\delta$ nhỏ hơn.

![Hình 6](../images/18_24_The_Precise_Definition_of_a_Limit/fig_6.png)

*Hình 6.*

### VÍ DỤ 1

Vì $f(x)=x^{3}-5x+6$ là một đa thức, từ **Tính chất thế trực tiếp (Direct Substitution Property)** ta biết rằng $\lim_{x\to 1} f(x)=f(1)=1^{3}-5(1)+6=2$. Hãy dùng đồ thị để tìm một số $\delta$ sao cho nếu $x$ nằm trong phạm vi $\delta$ quanh $1$, thì $y$ nằm trong phạm vi $0.2$ quanh $2$, tức là

$$\text{nếu } |x-1|<\delta \quad \text{thì} \quad |(x^{3}-5x+6)-2|<0.2$$

Nói cách khác, hãy tìm một số $\delta$ ứng với $\varepsilon=0.2$ trong định nghĩa giới hạn đối với hàm $f(x)=x^{3}-5x+6$ tại $a=1$ và $L=2$.

**Lời giải.** Đồ thị của $f$ được cho trong *Hình 7*; ta quan tâm đến vùng lân cận điểm $(1,2)$. Chú ý rằng ta có thể viết lại bất đẳng thức $|(x^{3}-5x+6)-2|<0.2$ thành

![Hình 7](../images/18_24_The_Precise_Definition_of_a_Limit/fig_7.png)

*Hình 7.*

$$-0.2 < (x^{3}-5x+6)-2 < 0.2$$

hay tương đương

$$1.8 < x^{3}-5x+6 < 2.2$$

Vì vậy ta cần xác định các giá trị của $x$ mà tại đó đường cong $y=x^{3}-5x+6$ nằm giữa hai đường thẳng ngang $y=1.8$ và $y=2.2$. Do đó, ta vẽ đồ thị của các đường $y=x^{3}-5x+6$, $y=1.8$ và $y=2.2$ gần điểm $(1,2)$ trong *Hình 8*.

![Hình 8](../images/18_24_The_Precise_Definition_of_a_Limit/fig_8.png)

*Hình 8.*

Ta ước lượng được hoành độ giao điểm của đường thẳng $y=2.2$ và đường cong $y=x^{3}-5x+6$ là vào khoảng $0.911$. Tương tự, $y=x^{3}-5x+6$ cắt đường thẳng $y=1.8$ khi $x\approx 1.124$. Do đó, làm tròn vào phía $1$ để đảm bảo an toàn, ta có thể nói rằng

$$\text{nếu } 0.92 < x < 1.12 \quad \text{thì} \quad 1.8 < x^{3}-5x+6 < 2.2$$

Khoảng $(0.92,1.12)$ này không đối xứng qua $x=1$. Khoảng cách từ $x=1$ đến đầu mút trái là $1-0.92=0.08$ và khoảng cách đến đầu mút phải là $0.12$. Ta có thể chọn $\delta$ là số nhỏ hơn trong hai số này, tức là $\delta=0.08$. Khi đó ta có thể viết lại các bất đẳng thức theo khoảng cách như sau:

$$\text{nếu } |x-1|<0.08 \quad \text{thì} \quad |(x^{3}-5x+6)-2|<0.2$$

Điều này đơn giản nói rằng bằng cách giữ $x$ trong phạm vi $0.08$ quanh $1$, ta giữ được $f(x)$ trong phạm vi $0.2$ quanh $2$. Mặc dù ta chọn $\delta=0.08$, bất kỳ giá trị dương nào nhỏ hơn của $\delta$ cũng đều thỏa mãn. $\blacksquare$

Quy trình đồ thị dùng trong Ví dụ 1 minh họa cho định nghĩa với $\varepsilon=0.2$, nhưng nó không *chứng minh* rằng giới hạn bằng $2$. Một phép chứng minh phải cung cấp được một giá trị $\delta$ cho *mọi* $\varepsilon$.

Khi chứng minh các phát biểu về giới hạn, sẽ rất hữu ích nếu coi định nghĩa giới hạn như một thử thách. Trước hết, nó thách thức bạn bằng một số $\varepsilon$. Sau đó bạn phải đưa ra được một giá trị $\delta$ phù hợp. Bạn phải làm được điều này cho *mọi* $\varepsilon>0$, chứ không chỉ một $\varepsilon$ cụ thể.

Hãy hình dung một cuộc đấu giữa hai người, A và B, và tưởng tượng bạn là B. Người A quy định rằng số cố định $L$ phải được xấp xỉ bởi các giá trị của $f(x)$ với độ chính xác nằm trong $\varepsilon$ (chẳng hạn, $0.01$). Người B sau đó đáp trả bằng cách tìm một số $\delta$ sao cho nếu $0<|x-a|<\delta$, thì $|f(x)-L|<\varepsilon$. Sau đó A có thể trở nên khắt khe hơn và thách thức B bằng một giá trị $\varepsilon$ nhỏ hơn (chẳng hạn, $0.0001$). Một lần nữa B phải đáp trả bằng cách tìm một giá trị $\delta$ tương ứng. Thông thường giá trị $\varepsilon$ càng nhỏ, thì giá trị $\delta$ tương ứng càng phải nhỏ. Nếu B luôn thắng, bất kể A chọn $\varepsilon$ nhỏ đến đâu, thì $\lim_{x\to a} f(x)=L$.

### VÍ DỤ 2

Chứng minh rằng $\lim_{x\to 3}(4x-5)=7$.

**Lời giải.**

1. *Phân tích sơ bộ bài toán (dự đoán giá trị của $\delta$).* Cho $\varepsilon$ là một số dương bất kỳ. Ta muốn tìm một số $\delta$ sao cho

$$\text{nếu } 0<|x-3|<\delta \quad \text{thì} \quad |(4x-5)-7|<\varepsilon$$

Nhưng $|(4x-5)-7|=|4x-12|=|4(x-3)|=4|x-3|$. Do đó ta muốn có $\delta$ sao cho

$$\text{nếu } 0<|x-3|<\delta \quad \text{thì} \quad 4|x-3|<\varepsilon$$

tức là

$$\text{nếu } 0<|x-3|<\delta \quad \text{thì} \quad |x-3|<\frac{\varepsilon}{4}$$

Điều này gợi ý rằng ta nên chọn $\delta=\varepsilon/4$.

2. *Chứng minh (chỉ ra giá trị này thỏa mãn).* Với $\varepsilon>0$ cho trước, chọn $\delta=\varepsilon/4$. Nếu $0<|x-3|<\delta$, thì

$$|(4x-5)-7|=|4x-12|=4|x-3|<4\delta=4\left(\frac{\varepsilon}{4}\right)=\varepsilon$$

Như vậy,

$$\text{nếu } 0<|x-3|<\delta \quad \text{thì} \quad |(4x-5)-7|<\varepsilon$$

Do đó, theo định nghĩa của giới hạn,

$$\lim_{x\to 3}(4x-5)=7 \qquad \blacksquare$$

Ví dụ này được minh họa bởi *Hình 9*.

![Hình 9](../images/18_24_The_Precise_Definition_of_a_Limit/fig_9.png)

*Hình 9.*

Lưu ý rằng trong lời giải của Ví dụ 2 có hai giai đoạn — dự đoán và chứng minh. Ta đã thực hiện một phân tích sơ bộ giúp dự đoán được giá trị của $\delta$. Nhưng sau đó ở giai đoạn thứ hai, ta phải quay lại và chứng minh một cách cẩn thận, chặt chẽ theo logic rằng dự đoán của mình là đúng. Quy trình này rất tiêu biểu trong toán học. Đôi khi trước hết ta cần đưa ra một dự đoán hợp lý về đáp án của bài toán, rồi sau đó chứng minh dự đoán đó là chính xác.

### VÍ DỤ 3

Chứng minh rằng $\lim_{x\to 3} x^{2}=9$.

**Lời giải.**

1. *Dự đoán giá trị của $\delta$.* Cho trước $\varepsilon>0$. Ta phải tìm một số $\delta>0$ sao cho

$$\text{nếu } 0<|x-3|<\delta \quad \text{thì} \quad |x^{2}-9|<\varepsilon$$

Để liên hệ $|x^{2}-9|$ với $|x-3|$, ta viết $|x^{2}-9|=|(x+3)(x-3)|$. Khi đó ta muốn

$$\text{nếu } 0<|x-3|<\delta \quad \text{thì} \quad |x+3||x-3|<\varepsilon$$

> **Cauchy và Giới hạn (Cauchy and Limits)**
>
> Sau khi **giải tích (calculus)** được phát minh vào thế kỷ 17, tiếp nối là một giai đoạn phát triển tự do của bộ môn này trong thế kỷ 18. Các nhà toán học như anh em nhà Bernoulli và Euler hăm hở khai thác sức mạnh của giải tích và táo bạo khám phá các hệ quả của lý thuyết toán học mới mẻ, tuyệt vời này mà không quá bận tâm liệu các phép chứng minh của họ đã hoàn toàn chặt chẽ hay chưa. Ngược lại, thế kỷ 19 là Thời đại của sự Chặt chẽ (Age of Rigor) trong toán học. Đã có một phong trào quay trở về nền tảng của môn học — đưa ra các định nghĩa cẩn thận và những chứng minh chặt chẽ.
>
> Đứng đầu phong trào này là nhà toán học người Pháp Augustin-Louis Cauchy (1789–1857), người khởi đầu là một kỹ sư quân sự trước khi trở thành giáo sư toán học tại Paris. Cauchy đã tiếp thu ý tưởng về giới hạn của Newton — vốn được nhà toán học Pháp Jean d’Alembert giữ gìn trong thế kỷ 18 — và làm cho nó chính xác hơn. Định nghĩa giới hạn của ông viết như sau: “Khi các giá trị liên tiếp gán cho một biến số tiến vô hạn tới một giá trị cố định sao cho cuối cùng sai khác với nó ít hơn bất kỳ lượng nào ta muốn, thì giá trị cố định cuối cùng đó được gọi là giới hạn của tất cả các giá trị kia.”
>
> Nhưng khi Cauchy sử dụng định nghĩa này trong các ví dụ và phép chứng minh, ông thường dùng các bất đẳng thức delta-epsilon tương tự như trong mục này. Một chứng minh điển hình của Cauchy bắt đầu bằng: “Gọi $\delta$ và $\varepsilon$ là hai số rất nhỏ; . . .” Ông dùng $\varepsilon$ vì sự tương ứng giữa *epsilon* và từ tiếng Pháp *erreur* (sai số), và $\delta$ vì *delta* tương ứng với *différence* (hiệu/sai khác). Về sau, nhà toán học Đức Karl Weierstrass (1815–1897) đã phát biểu định nghĩa giới hạn chính xác như trong Định nghĩa 2 của chúng ta.

Chú ý rằng nếu ta có thể tìm được một hằng số dương $C$ sao cho $|x+3|<C$, thì

$$|x+3||x-3|<C|x-3|$$

và ta có thể làm cho $C|x-3|<\varepsilon$ bằng cách lấy $|x-3|<\varepsilon/C$, nên ta có thể chọn $\delta=\varepsilon/C$. Ta có thể tìm được một số $C$ như vậy nếu hạn chế $x$ nằm trong một khoảng nào đó có tâm tại $3$. Thật vậy, vì ta chỉ quan tâm đến các giá trị của $x$ gần $3$, nên hoàn toàn hợp lý khi giả sử $x$ nằm trong khoảng cách $1$ tính từ $3$, tức là $|x-3|<1$. Khi đó $2<x<4$, suy ra $5<x+3<7$. Như vậy ta có $|x+3|<7$, nên $C=7$ là một lựa chọn phù hợp cho hằng số này.

Nhưng lúc này có hai điều kiện ràng buộc lên $|x-3|$, cụ thể là

$$|x-3|<1 \qquad \text{và} \qquad |x-3|<\frac{\varepsilon}{C}=\frac{\varepsilon}{7}$$

Để bảo đảm cả hai bất đẳng thức này cùng được thỏa mãn, ta lấy $\delta$ là số nhỏ hơn trong hai số $1$ và $\varepsilon/7$. Ký hiệu cho điều này là $\delta=\min\{1,\varepsilon/7\}$.

2. *Chỉ ra giá trị này thỏa mãn.* Với $\varepsilon>0$ cho trước, đặt $\delta=\min\{1,\varepsilon/7\}$. Nếu $0<|x-3|<\delta$, thì $|x-3|<1 \Rightarrow 2<x<4 \Rightarrow |x+3|<7$ (như ở phần 1). Ta cũng có $|x-3|<\varepsilon/7$, nên

$$|x^{2}-9|=|x+3||x-3|<7\cdot\frac{\varepsilon}{7}=\varepsilon$$

Điều này chứng tỏ $\lim_{x\to 3} x^{2}=9$. $\blacksquare$

## Giới hạn một phía (One-Sided Limits)

Các định nghĩa trực giác về **giới hạn một phía (one-sided limits)** đã nêu ở Mục 2.2 có thể được phát biểu lại một cách chính xác như sau.

### Định nghĩa 3 (Định nghĩa chính xác của giới hạn trái)

$$\lim_{x\to a^{-}} f(x)=L$$

nếu với mọi số $\varepsilon>0$ đều tồn tại một số $\delta>0$ sao cho

$$\text{nếu } a-\delta<x<a \quad \text{thì} \quad |f(x)-L|<\varepsilon$$

### Định nghĩa 4 (Định nghĩa chính xác của giới hạn phải)

$$\lim_{x\to a^{+}} f(x)=L$$

nếu với mọi số $\varepsilon>0$ đều tồn tại một số $\delta>0$ sao cho

$$\text{nếu } a<x<a+\delta \quad \text{thì} \quad |f(x)-L|<\varepsilon$$

Chú ý rằng Định nghĩa 3 giống với Định nghĩa 2 ngoại trừ việc $x$ bị giới hạn nằm ở nửa trái $(a-\delta,a)$ của khoảng $(a-\delta,a+\delta)$. Trong Định nghĩa 4, $x$ bị giới hạn nằm ở nửa phải $(a,a+\delta)$ của khoảng $(a-\delta,a+\delta)$.

### VÍ DỤ 4

Dùng Định nghĩa 4 để chứng minh rằng $\lim_{x\to 0^{+}}\sqrt{x}=0$.

**Lời giải.**

1. *Dự đoán giá trị của $\delta$.* Cho $\varepsilon$ là một số dương bất kỳ. Ở đây $a=0$ và $L=0$, nên ta muốn tìm một số $\delta$ sao cho

$$\text{nếu } 0<x<\delta \quad \text{thì} \quad |\sqrt{x}-0|<\varepsilon$$

tức là

$$\text{nếu } 0<x<\delta \quad \text{thì} \quad \sqrt{x}<\varepsilon$$

hoặc, bình phương hai vế của bất đẳng thức $\sqrt{x}<\varepsilon$, ta được

$$\text{nếu } 0<x<\delta \quad \text{thì} \quad x<\varepsilon^{2}$$

Điều này gợi ý rằng ta nên chọn $\delta=\varepsilon^{2}$.

2. *Chỉ ra giá trị này thỏa mãn.* Với $\varepsilon>0$ cho trước, đặt $\delta=\varepsilon^{2}$. Nếu $0<x<\delta$, thì

$$\sqrt{x}<\sqrt{\delta}=\sqrt{\varepsilon^{2}}=\varepsilon$$

nên $|\sqrt{x}-0|<\varepsilon$. Theo Định nghĩa 4, điều này chứng tỏ $\lim_{x\to 0^{+}}\sqrt{x}=0$. $\blacksquare$

## Các luật giới hạn (The Limit Laws)

Như các ví dụ trước cho thấy, không phải lúc nào cũng dễ chứng minh các phát biểu giới hạn bằng định nghĩa $\varepsilon,\delta$. Thật vậy, nếu ta được cho một hàm phức tạp hơn như $f(x)=\dfrac{6x^{2}-8x+9}{2x^{2}-1}$, phép chứng minh sẽ đòi hỏi rất nhiều sự khéo léo. May mắn là điều này không cần thiết, vì các Luật giới hạn nêu ở Mục 2.3 có thể được chứng minh bằng Định nghĩa 2, và sau đó giới hạn của những hàm phức tạp có thể tìm được một cách chặt chẽ từ các Luật giới hạn mà không cần dùng trực tiếp đến định nghĩa. Chẳng hạn, ta chứng minh Luật tổng:

$$\text{Nếu } \lim_{x\to a} f(x)=L \text{ và } \lim_{x\to a} g(x)=M \text{ đều tồn tại, thì } \lim_{x\to a}\bigl[f(x)+g(x)\bigr]=L+M$$

Các luật còn lại được chứng minh trong phần bài tập và trong Phụ lục F.

**Chứng minh Luật tổng.** Cho trước $\varepsilon>0$. Ta phải tìm $\delta>0$ sao cho

$$\text{nếu } 0<|x-a|<\delta \quad \text{thì} \quad |f(x)+g(x)-(L+M)|<\varepsilon$$

Dùng **Bất đẳng thức tam giác (Triangle Inequality)** [$|a+b|\le|a|+|b|$, xem Phụ lục A], ta có thể viết

$$|f(x)+g(x)-(L+M)|=|(f(x)-L)+(g(x)-M)|\le |f(x)-L|+|g(x)-M| \tag{5}$$

Ta làm cho $|f(x)+g(x)-(L+M)|$ nhỏ hơn $\varepsilon$ bằng cách làm cho từng số hạng $|f(x)-L|$ và $|g(x)-M|$ nhỏ hơn $\varepsilon/2$.

Vì $\varepsilon/2>0$ và $\lim_{x\to a} f(x)=L$, tồn tại một số $\delta_{1}>0$ sao cho

$$\text{nếu } 0<|x-a|<\delta_{1} \quad \text{thì} \quad |f(x)-L|<\frac{\varepsilon}{2}$$

Tương tự, vì $\lim_{x\to a} g(x)=M$, tồn tại một số $\delta_{2}>0$ sao cho

$$\text{nếu } 0<|x-a|<\delta_{2} \quad \text{thì} \quad |g(x)-M|<\frac{\varepsilon}{2}$$

Đặt $\delta=\min\{\delta_{1},\delta_{2}\}$, số nhỏ hơn trong hai số $\delta_{1}$ và $\delta_{2}$. Chú ý rằng nếu $0<|x-a|<\delta$ thì $0<|x-a|<\delta_{1}$ và $0<|x-a|<\delta_{2}$, do đó

$$|f(x)-L|<\frac{\varepsilon}{2} \qquad \text{và} \qquad |g(x)-M|<\frac{\varepsilon}{2}$$

Vì vậy, theo (5),

$$|f(x)+g(x)-(L+M)|\le |f(x)-L|+|g(x)-M|<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon$$

Tóm lại, nếu $0<|x-a|<\delta$, thì $|f(x)+g(x)-(L+M)|<\varepsilon$. Do đó, theo định nghĩa của giới hạn,

$$\lim_{x\to a}\bigl[f(x)+g(x)\bigr]=L+M \qquad \blacksquare$$

## Giới hạn vô hạn (Infinite Limits)

Giới hạn vô hạn cũng có thể được định nghĩa một cách chính xác. Sau đây là phiên bản chính xác của Định nghĩa 2.2.4.

### Định nghĩa 6 (Định nghĩa chính xác của giới hạn vô hạn)

Giả sử $f$ là một hàm số xác định trên một khoảng mở chứa số $a$, có thể ngoại trừ tại chính $a$. Khi đó

$$\lim_{x\to a} f(x)=\infty$$

nghĩa là với mọi số dương $M$ đều tồn tại một số dương $\delta$ sao cho

$$\text{nếu } 0<|x-a|<\delta \quad \text{thì} \quad f(x)>M$$

Điều này nói rằng các giá trị của $f(x)$ có thể làm lớn tùy ý (lớn hơn bất kỳ số $M$ cho trước nào) bằng cách đòi hỏi $x$ đủ gần $a$ (trong phạm vi khoảng cách $\delta$, trong đó $\delta$ phụ thuộc vào $M$, nhưng với $x\neq a$).

Một minh họa hình học được thể hiện ở *Hình 10*. Cho trước bất kỳ đường thẳng nằm ngang $y=M$ nào, ta có thể tìm được một số $\delta>0$ sao cho nếu giới hạn $x$ nằm trong khoảng $(a-\delta,a+\delta)$ nhưng $x\neq a$, thì đường cong $y=f(x)$ nằm phía trên đường thẳng $y=M$. Bạn có thể thấy rằng nếu chọn một $M$ lớn hơn, thì có thể đòi hỏi một $\delta$ nhỏ hơn.

![Hình 10](../images/18_24_The_Precise_Definition_of_a_Limit/fig_10.png)

*Hình 10.*

### VÍ DỤ 5

Dùng Định nghĩa 6 để chứng minh rằng $\lim_{x\to 0}\dfrac{1}{x^{2}}=\infty$.

**Lời giải.** Cho $M$ là một số dương bất kỳ. Ta muốn tìm một số $\delta$ sao cho

$$\text{nếu } 0<|x|<\delta \quad \text{thì} \quad \frac{1}{x^{2}}>M$$

Nhưng

$$\frac{1}{x^{2}}>M \iff x^{2}<\frac{1}{M} \iff \sqrt{x^{2}}<\sqrt{\frac{1}{M}} \iff |x|<\frac{1}{\sqrt{M}}$$

Vậy nếu ta chọn $\delta=1/\sqrt{M}$ và $0<|x|<\delta=1/\sqrt{M}$, thì $1/x^{2}>M$. Điều này chứng tỏ $1/x^{2}\to\infty$ khi $x\to 0$. $\blacksquare$

Tương tự, sau đây là phiên bản chính xác của Định nghĩa 2.2.5. Nó được minh họa bởi *Hình 11*.

![Hình 11](../images/18_24_The_Precise_Definition_of_a_Limit/fig_11.png)

*Hình 11.*

### Định nghĩa

Giả sử $f$ là một hàm số xác định trên một khoảng mở chứa số $a$, có thể ngoại trừ tại chính $a$. Khi đó

$$\lim_{x\to a} f(x)=-\infty$$

nghĩa là với mọi số âm $N$ đều tồn tại một số dương $\delta$ sao cho

$$\text{nếu } 0<|x-a|<\delta \quad \text{thì} \quad f(x)<N$$

## 2.4 Bài tập

1. Dùng đồ thị của $f$ cho sẵn để tìm một số $\delta$ sao cho nếu $|x-1|<\delta$ thì $|f(x)-1|<0.2$.

2. Dùng đồ thị của $f$ cho sẵn để tìm một số $\delta$ sao cho nếu $0<|x-3|<\delta$ thì $|f(x)-2|<0.5$.

3. Dùng đồ thị cho sẵn của $f(x)=\sqrt{x}$ để tìm một số $\delta$ sao cho nếu $|x-4|<\delta$ thì $|\sqrt{x}-2|<0.4$.

4. Dùng đồ thị cho sẵn của $f(x)=x^{2}$ để tìm một số $\delta$ sao cho nếu $|x-1|<\delta$ thì $|x^{2}-1|<1$.

5. Dùng đồ thị để tìm một số $\delta$ sao cho nếu $|x-2|<\delta$ thì $|\sqrt{x^{2}+5}-3|<0.3$.

6. Dùng đồ thị để tìm một số $\delta$ sao cho nếu $\left|x-\dfrac{\pi}{6}\right|<\delta$ thì $\left|\cos^{2}x-\dfrac{3}{4}\right|<0.1$.

7. Đối với giới hạn $\lim_{x\to 2}(x^{3}-3x+4)=6$, hãy minh họa Định nghĩa 2 bằng cách tìm các giá trị của $\delta$ tương ứng với $\varepsilon=0.2$ và $\varepsilon=0.1$.

8. Đối với giới hạn $\lim_{x\to 0}\dfrac{e^{2x}-1}{x}=2$, hãy minh họa Định nghĩa 2 bằng cách tìm các giá trị của $\delta$ tương ứng với $\varepsilon=0.5$ và $\varepsilon=0.1$.

9. (a) Dùng đồ thị để tìm một số $\delta$ sao cho nếu $2<x<2+\delta$ thì $\dfrac{1}{\ln(x-1)}>100$.

   (b) Phần (a) gợi ý giới hạn nào là đúng?

10. Cho biết $\lim_{x\to\pi}\csc^{2}x=\infty$, hãy minh họa Định nghĩa 6 bằng cách tìm các giá trị của $\delta$ tương ứng với (a) $M=500$ và (b) $M=1000$.

11. Một thợ cơ khí được yêu cầu chế tạo một đĩa kim loại hình tròn có diện tích $1000\text{ cm}^{2}$.

    (a) Bán kính nào tạo ra một chiếc đĩa như vậy?

    (b) Nếu người thợ được phép sai số tối đa $\pm 5\text{ cm}^{2}$ về diện tích đĩa, thì người thợ phải kiểm soát bán kính gần đến mức nào so với bán kính lý tưởng ở phần (a)?

    (c) Theo định nghĩa $\varepsilon,\delta$ của $\lim_{x\to a} f(x)=L$, $x$ là gì? $f(x)$ là gì? $a$ là gì? $L$ là gì? Giá trị $\varepsilon$ nào được cho? Giá trị $\delta$ tương ứng là bao nhiêu?

12. Các lò nuôi tinh thể được dùng trong nghiên cứu để xác định cách tốt nhất nhằm chế tạo các tinh thể dùng trong linh kiện điện tử. Để tinh thể phát triển đúng cách, nhiệt độ phải được kiểm soát chính xác bằng cách điều chỉnh công suất đầu vào. Giả sử mối liên hệ được cho bởi $T(w)=0.1w^{2}+2.155w+20$, trong đó $T$ là nhiệt độ tính bằng độ Celsius và $w$ là công suất đầu vào tính bằng watt.

    (a) Cần bao nhiêu công suất để duy trì nhiệt độ ở $200^{\circ}\text{C}$?

    (b) Nếu nhiệt độ được phép biến thiên quanh $200^{\circ}\text{C}$ tối đa $\pm 1^{\circ}\text{C}$, thì khoảng công suất watt nào được phép đối với công suất đầu vào?

    (c) Theo định nghĩa $\varepsilon,\delta$ của $\lim_{x\to a} f(x)=L$, $x$ là gì? $f(x)$ là gì? $a$ là gì? $L$ là gì? Giá trị $\varepsilon$ nào được cho? Giá trị $\delta$ tương ứng là bao nhiêu?

13. (a) Tìm một số $\delta$ sao cho nếu $|x-2|<\delta$, thì $|4x-8|<\varepsilon$, với $\varepsilon=0.1$.

    (b) Lặp lại phần (a) với $\varepsilon=0.01$.

14. Cho biết $\lim_{x\to 2}(5x-7)=3$, hãy minh họa Định nghĩa 2 bằng cách tìm các giá trị của $\delta$ tương ứng với $\varepsilon=0.1$, $\varepsilon=0.05$ và $\varepsilon=0.01$.

**15–18** Chứng minh phát biểu bằng cách dùng định nghĩa $\varepsilon,\delta$ của giới hạn và minh họa bằng một sơ đồ giống *Hình 9*.

15. $\lim_{x\to 4}\left(\dfrac{1}{2}x-1\right)=1$

16. $\lim_{x\to 2}(2-3x)=-4$

17. $\lim_{x\to -2}(-2x+1)=5$

18. $\lim_{x\to 1}(2x-5)=-3$

**19–32** Chứng minh phát biểu bằng cách dùng định nghĩa $\varepsilon,\delta$ của giới hạn.

19. $\lim_{x\to 9}\left(1-\dfrac{1}{3}x\right)=-2$

20. $\lim_{x\to 5}\left(\dfrac{3}{2}x-\dfrac{1}{2}\right)=7$

21. $\lim_{x\to 4}\dfrac{x^{2}-2x-8}{x-4}=6$

22. $\lim_{x\to -1.5}\dfrac{9-4x^{2}}{3+2x}=6$

23. $\lim_{x\to a} x=a$

24. $\lim_{x\to a} c=c$

25. $\lim_{x\to 0} x^{2}=0$

26. $\lim_{x\to 0} x^{3}=0$

27. $\lim_{x\to 0} |x|=0$

28. $\lim_{x\to -6^{+}}\sqrt[8]{6+x}=0$

29. $\lim_{x\to 2}(x^{2}-4x+5)=1$

30. $\lim_{x\to 2}(x^{2}+2x-7)=1$

31. $\lim_{x\to -2}(x^{2}-1)=3$

32. $\lim_{x\to 2} x^{3}=8$

33. Kiểm chứng rằng một lựa chọn khác của $\delta$ để chứng tỏ $\lim_{x\to 3} x^{2}=9$ trong Ví dụ 3 là $\delta=\min\{2,\varepsilon/8\}$.

34. Kiểm chứng, bằng một lập luận hình học, rằng lựa chọn lớn nhất có thể của $\delta$ để chứng tỏ $\lim_{x\to 3} x^{2}=9$ là $\delta=\sqrt{9+\varepsilon}-3$.

35. (a) Đối với giới hạn $\lim_{x\to 1}(x^{3}+x+1)=3$, hãy dùng đồ thị để tìm một giá trị của $\delta$ ứng với $\varepsilon=0.4$.

    (b) Bằng cách giải phương trình bậc ba $x^{3}+x+1=3+\varepsilon$, hãy tìm giá trị lớn nhất có thể của $\delta$ thỏa mãn với mọi $\varepsilon>0$ cho trước.

    (c) Thay $\varepsilon=0.4$ vào đáp án phần (b) và so sánh với đáp án phần (a).

36. Chứng minh rằng $\lim_{x\to 2}\dfrac{1}{x}=\dfrac{1}{2}$.

37. Chứng minh rằng $\lim_{x\to a}\sqrt{x}=\sqrt{a}$ nếu $a>0$. [Gợi ý: Dùng $|\sqrt{x}-\sqrt{a}|=\dfrac{|x-a|}{\sqrt{x}+\sqrt{a}}$.]

38. Nếu $H$ là **hàm Heaviside (Heaviside function)** được định nghĩa ở Mục 2.2, hãy chứng minh bằng Định nghĩa 2 rằng $\lim_{t\to 0} H(t)$ không tồn tại. [Gợi ý: Dùng chứng minh gián tiếp như sau. Giả sử giới hạn là $L$. Lấy $\varepsilon=\dfrac{1}{2}$ trong định nghĩa giới hạn và tìm cách dẫn đến mâu thuẫn.]

39. Nếu hàm $f$ được định nghĩa bởi
    $$f(x)=\begin{cases}0 & \text{nếu } x \text{ là số hữu tỷ}\\ 1 & \text{nếu } x \text{ là số vô tỷ}\end{cases}$$
    hãy chứng minh rằng $\lim_{x\to 0} f(x)$ không tồn tại.

40. Bằng cách so sánh các Định nghĩa 2, 3 và 4, hãy chứng minh Định lý 2.3.1:
    $$\lim_{x\to a} f(x)=L \quad \text{khi và chỉ khi} \quad \lim_{x\to a^{-}} f(x)=L=\lim_{x\to a^{+}} f(x)$$

41. Ta phải lấy $x$ gần $-3$ đến mức nào để $(x+3)^{4}>10{,}000$?

42. Chứng minh, bằng cách dùng Định nghĩa 6, rằng $\lim_{x\to -3}(x+3)^{4}=\infty$.

43. Chứng minh rằng $\lim_{x\to 0^{+}}\ln x=-\infty$.

44. Giả sử rằng $\lim_{x\to a} f(x)=\infty$ và $\lim_{x\to a} g(x)=c$, trong đó $c$ là một số thực. Hãy chứng minh từng phát biểu sau.

    (a) $\lim_{x\to a}\bigl[f(x)+g(x)\bigr]=\infty$

    (b) $\lim_{x\to a}\bigl[f(x)g(x)\bigr]=\infty$ nếu $c>0$

    (c) $\lim_{x\to a}\bigl[f(x)g(x)\bigr]=-\infty$ nếu $c<0$
