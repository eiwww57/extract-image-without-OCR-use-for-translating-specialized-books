# 1.5 Hàm nghịch đảo và logarit (Inverse Functions and Logarithms)

## Nguyên tắc giải toán (Principles of Problem Solving) — tiếp theo

**Làm ngược (Work Backward).** Đôi khi, việc tưởng tượng rằng bài toán của bạn đã được giải xong rồi đi ngược lại từng bước cho đến khi chạm tới các dữ kiện đã cho sẽ rất hữu ích. Tại thời điểm đó, bạn có thể đảo ngược các bước của mình và qua đó xây dựng được lời giải cho bài toán ban đầu. Quy trình này thường được dùng khi giải phương trình. Chẳng hạn, khi giải phương trình $3x - 5 = 7$, ta giả sử $x$ là một số thỏa mãn $3x - 5 = 7$ rồi làm ngược lại. Ta cộng $5$ vào mỗi vế của phương trình rồi chia mỗi vế cho $3$ để được $x = 4$. Vì mỗi bước này đều có thể đảo ngược được, nên ta đã giải xong bài toán.

**Đặt mục tiêu phụ (Establish Subgoals).** Trong một bài toán phức tạp, việc đặt ra các mục tiêu phụ (trong đó tình huống mong muốn mới chỉ đạt được một phần) thường rất có ích. Nếu trước hết ta đạt được các mục tiêu phụ này, thì sau đó ta có thể dựa vào chúng để tiến tới mục tiêu cuối cùng.

**Suy luận gián tiếp (Indirect Reasoning).** Đôi khi cần phải tiếp cận một bài toán theo hướng gián tiếp. Khi dùng phép chứng minh bằng **phản chứng (proof by contradiction)** để chứng minh $P$ suy ra $Q$, ta giả sử rằng $P$ đúng và $Q$ sai, rồi tìm cách chỉ ra tại sao điều này không thể xảy ra. Bằng cách nào đó, ta phải sử dụng thông tin này để đi đến một mâu thuẫn với những gì ta biết chắc chắn là đúng.

**Quy nạp toán học (Mathematical Induction).** Khi chứng minh các mệnh đề liên quan đến một số nguyên dương $n$, ta thường dùng nguyên lý sau đây.

> **Nguyên lý Quy nạp Toán học (Principle of Mathematical Induction)**
> Cho $S_n$ là một mệnh đề về số nguyên dương $n$. Giả sử rằng:
> 1. $S_1$ đúng.
> 2. $S_{k+1}$ đúng bất cứ khi nào $S_k$ đúng.
>
> Khi đó $S_n$ đúng với mọi số nguyên dương $n$.

Điều này hoàn toàn hợp lý bởi vì $S_1$ đúng, nên từ điều kiện 2 (với $k = 1$) suy ra $S_2$ đúng. Sau đó, dùng điều kiện 2 với $k = 2$, ta thấy $S_3$ đúng. Lại dùng điều kiện 2, lần này với $k = 3$, ta có $S_4$ đúng. Quy trình này có thể tiếp tục mãi mãi.

### 3. THỰC HIỆN KẾ HOẠCH (CARRY OUT THE PLAN)

Ở Bước 2, một kế hoạch đã được vạch ra. Khi thực hiện kế hoạch đó, ta phải kiểm tra từng giai đoạn của kế hoạch và viết ra các chi tiết chứng minh rằng mỗi giai đoạn đều đúng.

### 4. NHÌN LẠI (LOOK BACK)

Sau khi hoàn tất lời giải, thật khôn ngoan khi nhìn lại nó, một phần để xem ta có mắc sai sót nào trong lời giải không, và một phần để xem liệu có cách nào dễ hơn để giải bài toán hay không. Một lý do khác để nhìn lại là nó sẽ giúp ta làm quen với phương pháp giải, và điều này có thể hữu ích để giải một bài toán trong tương lai. Descartes đã nói: *"Mỗi bài toán tôi giải được trở thành một quy tắc để sau này giải các bài toán khác."*

Những nguyên tắc giải toán này được minh họa trong các ví dụ sau. Trước khi xem lời giải, bạn hãy tự mình thử giải các bài toán này, và tham khảo các nguyên tắc giải toán nếu bạn gặp bế tắc. Bạn có thể thấy việc thỉnh thoảng tham khảo lại mục này rất hữu ích khi giải bài tập trong các chương còn lại của cuốn sách.

---

### VÍ DỤ 1

Biểu diễn cạnh huyền $h$ của một tam giác vuông có diện tích $25\text{ m}^2$ như một **hàm số (function)** của chu vi $P$ của nó.

**Lời giải.** Trước hết hãy sắp xếp thông tin bằng cách xác định đại lượng chưa biết và các dữ kiện đã cho *(Hiểu bài toán)*:
- Chưa biết: cạnh huyền $h$
- Các đại lượng đã cho: chu vi $P$, diện tích $25\text{ m}^2$

Việc vẽ một sơ đồ rất có ích và ta thực hiện điều đó trong *Hình 1* *(Vẽ hình)*.

![Hình 1](../images/13_15_Inverse_Functions_and_Logarithms/fig_1.png)

*Hình 1.*

Để liên hệ các đại lượng đã cho với đại lượng chưa biết *(Kết nối dữ kiện với ẩn số)*, ta đưa thêm hai biến phụ $a$ và $b$ là độ dài hai cạnh góc vuông còn lại của tam giác *(Đưa thêm yếu tố phụ)*. Điều này cho phép ta biểu diễn điều kiện đã cho — tam giác là tam giác vuông — bằng Định lý Pythagore:
$$h^2 = a^2 + b^2 \qquad (1)$$
Các mối liên hệ khác giữa các biến có được bằng cách viết biểu thức cho diện tích và chu vi:
$$25 = \dfrac{1}{2}ab \qquad (2)$$
$$P = a + b + h \qquad (3)$$

Vì $P$ đã cho, lưu ý rằng bây giờ ta có ba phương trình với ba ẩn $a$, $b$ và $h$. Mặc dù đã có đủ số phương trình, chúng không dễ giải một cách trực tiếp. Nhưng nếu sử dụng chiến lược giải toán là cố gắng nhận ra một điều gì đó quen thuộc *(Liên hệ với cái quen thuộc)*, ta có thể giải các phương trình này bằng một phương pháp dễ dàng hơn.

Hãy nhìn vào vế phải của các Phương trình 1, 2 và 3. Các biểu thức này có gợi cho bạn nhớ tới công thức quen thuộc nào không? Lưu ý rằng chúng chứa các thành phần của một hằng đẳng thức quen thuộc:
$$(a + b)^2 = a^2 + 2ab + b^2$$
Sử dụng ý tưởng này, ta biểu diễn $(a + b)^2$ theo hai cách. Từ Phương trình 1 và 2, ta có
$$(a + b)^2 = (a^2 + b^2) + 2ab = h^2 + 4(25) = h^2 + 100$$
Từ Phương trình 3, ta có
$$(a + b)^2 = (P - h)^2 = P^2 - 2Ph + h^2$$
Do đó
$$h^2 + 100 = P^2 - 2Ph + h^2$$
$$2Ph = P^2 - 100$$
$$h = \dfrac{P^2 - 100}{2P}$$
Đây chính là biểu thức cần tìm cho $h$ như một hàm số của $P$. $\blacksquare$

Như ví dụ tiếp theo minh họa, ta thường cần phải sử dụng nguyên tắc giải toán là **xét các trường hợp (taking cases)** khi làm việc với giá trị tuyệt đối.

---

### VÍ DỤ 2

Giải bất phương trình $|x - 3| + |x + 2| < 11$.

**Lời giải.** Nhắc lại định nghĩa của giá trị tuyệt đối:
$$|x| = \begin{cases} x & \text{nếu } x \ge 0 \\ -x & \text{nếu } x < 0 \end{cases}$$
Suy ra
$$|x - 3| = \begin{cases} x - 3 & \text{nếu } x - 3 \ge 0 \\ -(x - 3) & \text{nếu } x - 3 < 0 \end{cases} = \begin{cases} x - 3 & \text{nếu } x \ge 3 \\ -x + 3 & \text{nếu } x < 3 \end{cases}$$
Tương tự,
$$|x + 2| = \begin{cases} x + 2 & \text{nếu } x + 2 \ge 0 \\ -(x + 2) & \text{nếu } x + 2 < 0 \end{cases} = \begin{cases} x + 2 & \text{nếu } x \ge -2 \\ -x - 2 & \text{nếu } x < -2 \end{cases}$$

Các biểu thức này cho thấy ta phải xét ba trường hợp *(Xét các trường hợp)*:
$$x < -2 \qquad -2 \le x < 3 \qquad x \ge 3$$

- **TRƯỜNG HỢP I.** Nếu $x < -2$, ta có
  $$|x - 3| + |x + 2| < 11$$
  $$-x + 3 - x - 2 < 11$$
  $$-2x < 10 \implies x > -5$$
  Kết hợp với điều kiện $x < -2$, ta được $-5 < x < -2$.

- **TRƯỜNG HỢP II.** Nếu $-2 \le x < 3$, bất phương trình đã cho trở thành
  $$-x + 3 + x + 2 < 11$$
  $$5 < 11 \quad \text{(luôn đúng)}$$

- **TRƯỜNG HỢP III.** Nếu $x \ge 3$, bất phương trình trở thành
  $$x - 3 + x + 2 < 11$$
  $$2x < 12 \implies x < 6$$

Kết hợp các Trường hợp I, II và III, ta thấy bất phương trình được thỏa mãn khi $-5 < x < 6$. Vậy tập nghiệm là khoảng $(-5, 6)$. $\blacksquare$

Trong ví dụ sau đây, trước hết ta dự đoán đáp án bằng cách xem xét các trường hợp riêng và nhận ra một quy luật *(Tìm quy luật)*. Sau đó ta chứng minh giả thuyết của mình bằng quy nạp toán học. Khi sử dụng Nguyên lý Quy nạp Toán học, ta thực hiện theo ba bước:
- **Bước 1.** Chứng minh $S_n$ đúng khi $n = 1$.
- **Bước 2.** Giả sử $S_n$ đúng khi $n = k$ và suy ra $S_n$ đúng khi $n = k + 1$.
- **Bước 3.** Kết luận rằng $S_n$ đúng với mọi $n$ theo Nguyên lý Quy nạp Toán học.

---

### VÍ DỤ 3

Nếu $f_0(x) = \dfrac{x}{x + 1}$ và $f_{n+1} = f_0 \circ f_n$ với $n = 0, 1, 2, \ldots$, hãy tìm công thức cho $f_n(x)$.

**Lời giải.** Ta bắt đầu bằng việc tìm công thức cho $f_n(x)$ trong các trường hợp riêng $n = 1, 2$ và $3$ *(Tương tự: Thử một bài toán tương tự, đơn giản hơn)*:
$$f_1(x) = (f_0 \circ f_0)(x) = f_0(f_0(x)) = f_0\!\left(\dfrac{x}{x+1}\right) = \dfrac{\dfrac{x}{x+1}}{\dfrac{x}{x+1} + 1} = \dfrac{\dfrac{x}{x+1}}{\dfrac{2x+1}{x+1}} = \dfrac{x}{2x + 1}$$
$$f_2(x) = (f_0 \circ f_1)(x) = f_0(f_1(x)) = f_0\!\left(\dfrac{x}{2x+1}\right) = \dfrac{\dfrac{x}{2x+1}}{\dfrac{x}{2x+1} + 1} = \dfrac{\dfrac{x}{2x+1}}{\dfrac{3x+1}{2x+1}} = \dfrac{x}{3x + 1}$$
$$f_3(x) = (f_0 \circ f_2)(x) = f_0(f_2(x)) = f_0\!\left(\dfrac{x}{3x+1}\right) = \dfrac{\dfrac{x}{3x+1}}{\dfrac{x}{3x+1} + 1} = \dfrac{\dfrac{x}{3x+1}}{\dfrac{4x+1}{3x+1}} = \dfrac{x}{4x + 1}$$

Ta nhận thấy một quy luật: hệ số của $x$ ở mẫu số của $f_n(x)$ là $n + 1$ trong cả ba trường hợp vừa tính. Vì vậy ta đưa ra dự đoán rằng, nói chung,
$$f_n(x) = \dfrac{x}{(n + 1)x + 1} \qquad (4)$$

Để chứng minh điều này, ta sử dụng Nguyên lý Quy nạp Toán học. Ta đã kiểm chứng được rằng (4) đúng với $n = 1$. Giả sử công thức đúng với $n = k$, tức là
$$f_k(x) = \dfrac{x}{(k + 1)x + 1}$$
Khi đó
$$f_{k+1}(x) = (f_0 \circ f_k)(x) = f_0(f_k(x)) = f_0\!\left(\dfrac{x}{(k + 1)x + 1}\right) = \dfrac{\dfrac{x}{(k + 1)x + 1}}{\dfrac{x}{(k + 1)x + 1} + 1} = \dfrac{\dfrac{x}{(k + 1)x + 1}}{\dfrac{(k + 2)x + 1}{(k + 1)x + 1}} = \dfrac{x}{(k + 2)x + 1}$$
Biểu thức này cho thấy (4) đúng với $n = k + 1$. Do đó, theo quy nạp toán học, công thức đúng với mọi số nguyên dương $n$. $\blacksquare$

---

## Bài toán (Problems)

1. Một cạnh góc vuông của tam giác vuông có độ dài $4\text{ cm}$. Biểu diễn độ dài đường cao vuông góc với cạnh huyền như một hàm số theo độ dài cạnh huyền.

2. Đường cao vuông góc với cạnh huyền của một tam giác vuông dài $12\text{ cm}$. Biểu diễn độ dài cạnh huyền như một hàm số theo chu vi.

3. Giải phương trình $\big|\,4x - |x + 1|\,\big| = 3$.

4. Giải bất phương trình $|x - 1| - |x - 3| \ge 5$.

5. Vẽ phác đồ thị của hàm số $f(x) = \big|\,x^2 - 4|x| + 3\,\big|$.

6. Vẽ phác đồ thị của hàm số $g(x) = |x^2 - 1| - |x^2 - 4|$.

7. Vẽ đồ thị của phương trình $x + |x| = y + |y|$.

8. Vẽ phác miền trong mặt phẳng gồm tất cả các điểm $(x, y)$ sao cho $|x - y| + |x| - |y| \le 2$.

9. Ký hiệu $\max\{a, b, \ldots\}$ có nghĩa là số lớn nhất trong các số $a, b, \ldots$. Vẽ phác đồ thị của mỗi hàm số sau:
   (a) $f(x) = \max\{x, 1/x\}$
   (b) $f(x) = \max\{\sin x, \cos x\}$
   (c) $f(x) = \max\{x^2, 2 + x, 2 - x\}$

10. Vẽ phác miền trong mặt phẳng được xác định bởi mỗi phương trình hoặc bất phương trình sau:
    (a) $\max\{x, 2y\} = 1$
    (b) $-1 \le \max\{x, 2y\} \le 1$
    (c) $\max\{x, y^2\} = 1$

11. Chứng tỏ rằng nếu $x > 0$ và $x \neq 1$, thì
    $$\dfrac{1}{\log_2 x} + \dfrac{1}{\log_3 x} + \dfrac{1}{\log_5 x} = \dfrac{1}{\log_{30} x}$$

12. Tìm số nghiệm của phương trình $\sin x = \dfrac{x}{100}$.

13. Tìm giá trị chính xác của $\sin 1^\circ + \sin 2^\circ + \sin 3^\circ + \cdots + \sin 200^\circ$ (hoặc $\sin^2 1^\circ + \sin^2 2^\circ + \cdots + \sin^2 200^\circ$ theo ký hiệu trong bản gốc).

14. (a) Chứng tỏ rằng hàm số $f(x) = \ln(x + \sqrt{x^2 + 1})$ là một **hàm lẻ (odd function)**.
    (b) Tìm **hàm nghịch đảo (inverse function)** của $f$.

15. Giải bất phương trình $\ln(x^2 - 2x - 2) \le 0$.

16. Dùng suy luận gián tiếp để chứng minh rằng $\log_2 5$ là một số vô tỷ.

17. Một tài xế bắt đầu một hành trình. Trong nửa đầu quãng đường, cô lái xe với tốc độ thong thả $50\text{ km/h}$; cô lái nửa sau với tốc độ $100\text{ km/h}$. Tốc độ trung bình của cô trong chuyến đi này là bao nhiêu?

18. Có đúng là $f \circ (g + h) = f \circ g + f \circ h$ không?

19. Chứng minh rằng nếu $n$ là một số nguyên dương, thì $7^n - 1$ chia hết cho $6$.

20. Chứng minh rằng $1 + 3 + 5 + \cdots + (2n - 1) = n^2$.

21. Nếu $f_0(x) = x^2$ và $f_{n+1}(x) = f_0(f_n(x))$ với $n = 0, 1, 2, \ldots$, hãy tìm công thức cho $f_n(x)$.

22. (a) Nếu $f_0(x) = \dfrac{1}{2 - x}$ và $f_{n+1} = f_0 \circ f_n$ với $n = 0, 1, 2, \ldots$, hãy tìm biểu thức cho $f_n(x)$ và dùng quy nạp toán học để chứng minh.
    (b) Vẽ đồ thị $f_0, f_1, f_2, f_3$ trên cùng một màn hình và mô tả tác động của việc hợp lặp lại nhiều lần.
