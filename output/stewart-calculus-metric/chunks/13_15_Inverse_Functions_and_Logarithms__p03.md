# 1.5 Hàm nghịch đảo và logarit (Inverse Functions and Logarithms)

## Nguyên tắc giải toán (Principles of Problem Solving) — tiếp

**Làm ngược (Work backward).** Đôi khi giả sử bài đã giải xong rồi **đi ngược** từng bước đến dữ liệu đã cho; đảo chiều ta được lời giải. Hay dùng khi giải phương trình: giải \(3x-5=7\) bằng cách giả sử \(x\) thỏa \(3x-5=7\), cộng 5 hai vế, chia 3 được \(x=4\) — các bước đảo được nên đã giải xong.

**Đặt mục tiêu phụ (Establish subgoals).** Bài phức tạp: đạt từng mục tiêu trung gian rồi ghép lại.

**Suy luận gián tiếp (Indirect reasoning).** Chứng minh \(P\Rightarrow Q\) bằng **phản chứng (proof by contradiction)**: giả \(P\) đúng, \(Q\) sai, chứng minh điều này mâu thuẫn với điều đã biết chắc chắn đúng.

**Quy nạp toán học (Mathematical induction).** Với mệnh đề \(S_n\) về số nguyên dương \(n\):

> **Nguyên lý quy nạp toán học (Principle of Mathematical Induction).**  
> 1. \(S_1\) đúng.  
> 2. \(S_{k+1}\) đúng khi \(S_k\) đúng.  
> Khi đó \(S_n\) đúng với mọi \(n\) dương.

Hợp lý vì từ \(S_1\) và bước 2 suy ra \(S_2\), \(S_3\), … vô hạn.

**3. THỰC HIỆN KẾ HOẠCH (CARRY OUT THE PLAN)** — kiểm tra từng bước, viết chi tiết.

**4. NHÌN LẠI (LOOK BACK)** — sai sót? Cách ngắn hơn? Làm quen phương pháp cho bài sau. Descartes: “Mỗi bài tôi giải được trở thành quy tắc giải bài khác.”

Các ví dụ sau minh họa; nên tự thử trước khi xem lời giải.

---

### VÍ DỤ 1

Biểu diễn cạnh huyền \(h\) của tam giác vuông diện tích \(25\,\text{m}^2\) như hàm số của chu vi \(P\).

**Lời giải.** **Hiểu bài:** ẩn \(h\); cho chu vi \(P\), diện tích \(25\,\text{m}^2\).

**Vẽ hình** (*Hình 1*): tam giác vuông cạnh \(a\), \(b\), huyền \(h\).

![Hình 1](../images/13_15_Inverse_Functions_and_Logarithms/fig_1.png)

*Hình 1.*

**Kết nối:** Định lý Pythagore: \(h^2=a^2+b^2\). Diện tích: \(25=\tfrac{1}{2}ab\). Chu vi: \(P=a+b+h\).

Ba phương trình, ba ẩn \(a,b,h\) — khó giải trực tiếp. **Nhận dạng quen:** vế phải gợi \((a+b)^2=a^2+2ab+b^2\).

Từ (1), (2): \((a+b)^2 = h^2+4\cdot 25 = h^2+100\).

Từ (3): \((a+b)^2=(P-h)^2=P^2-2Ph+h^2\).

Suy ra \(h^2+100=P^2-2Ph+h^2\), tức \(2Ph=P^2-100\),

$$h=\frac{P^2-100}{2P}.$$

Đây là \(h\) theo \(P\). ■

---

### VÍ DỤ 2

Giải bất phương trình \(|x-3|+|x+2|<11\).

**Lời giải.** \(|x|=\begin{cases}x & x\ge 0\\-x & x<0\end{cases}\).

$$|x-3|=\begin{cases}x-3 & x\ge 3\\-(x-3) & x<3\end{cases}=\begin{cases}x-3 & x\ge 3\\-x+3 & x<3\end{cases}$$

$$|x+2|=\begin{cases}x+2 & x\ge -2\\-x-2 & x<-2\end{cases}$$

**Chia ba trường hợp:**

- **I.** \(x<-2\): \(|x-3|+|x+2|=-x+3-x-2=-2x+1<11 \Rightarrow -2x<10 \Rightarrow x>-5\). Kết hợp: \(-5<x<-2\).

- **II.** \(-2\le x<3\): \(-x+3+x+2=5<11\) — luôn đúng.

- **III.** \(x\ge 3\): \(x-3+x+2=2x-1<11 \Rightarrow 2x<12 \Rightarrow x<6\).

Hợp I, II, III: \(-5<x<6\), nghiệm \((-5,6)\). ■

---

### VÍ DỤ 3

\(f_0(x)=\dfrac{x}{x+1}\), \(f_{n+1}=f_0\circ f_n\) (\(n=0,1,2,\ldots\)). Tìm công thức \(f_n(x)\).

**Lời giải.** Tính \(n=1,2,3\):

\(f_1(x)=f_0(f_0(x))=\dfrac{2x+1}{x+2}\), \(\;f_2(x)=\dfrac{3x+1}{2x+3}\), \(\;f_3(x)=\dfrac{4x+1}{3x+4}\).

Mẫu số: hệ số \(x\) ở mẫu là \(n+1\). Đoán:

$$f_n(x)=\frac{(n+1)x+1}{nx+1}. \tag{4}$$

**Quy nạp:** (4) đúng với \(n=1\). Giả đúng với \(n=k\):

$$f_k(x)=\frac{(k+1)x+1}{kx+1}.$$

$$f_{k+1}(x)=f_0(f_k(x))=f_0\!\left(\frac{(k+1)x+1}{kx+1}\right)
=\frac{(k+2)x+1}{(k+1)x+1}.$$

Vậy (4) đúng với \(n=k+1\); theo quy nạp, đúng mọi \(n\) dương. ■

---

## Bài toán (Problems)

1. Một cạnh góc vuông tam giác vuông dài 4 cm. Biểu diễn độ dài đường cao hạ từ góc vuông xuống huyền như hàm số của huyền.

2. Đường cao từ góc vuông xuống huyền bằng 12 cm. Biểu diễn huyền như hàm số của chu vi tam giác.

3. Giải \(|4x-2|+|x+1||=3\) (theo sách gốc).

4. Giải bất phương trình \(|x^2-1|+2|x^2-3|>5\).

5. Phác \(f(x)=|x^2-4|+|x|+3|\).

6. Phác \(t(x)=|x^2-1|-|x^2-4|\).

7. Vẽ \(x+|x|=y+|y|\).

8. Phác vùng \(\{(x,y): |x-y|+|x|+|y|<2\}\).

9. Ký hiệu \(\max\{a,b,\ldots\}\) là lớn nhất trong các số. Phác:

   (a) \(f(x)=\max\{x,\,1/x\}\)

   (b) \(f(x)=\max\{\sin x,\,\cos x\}\)

   (c) \(f(x)=\max\{x^2,\,2+x,\,2-x\}\)

10. Phác vùng xác định bởi:

    (a) \(\max\{x,\,2y\}=1\)

    (b) \(-1<\max\{x,\,2y\}<1\)

    (c) \(\max\{x,\,y^2\}=1\)

11. Chứng minh nếu \(x>0\) và \(x\neq 1\) thì \(\log_2 x + \log_3 x + \log_5 x = \log_{30} x\).

12. Số nghiệm phương trình \(\sin x = 100\)?

13. Tính chính xác \(\sin 1^\circ + \sin 2^\circ + \sin 3^\circ + \cdots + \sin 200^\circ\) (theo độ).

14. (a) Chứng minh \(f(x)=\ln(x+\sqrt{x^2+1})\) là hàm lẻ (odd).

    (b) Tìm hàm nghịch đảo của \(f\).

15. Giải \(\ln(x^2-2x-2)<0\).

16. Dùng suy luận gián tiếp chứng minh \(\log_2 5\) vô tỷ.

17. Lái xe: nửa quãng đường đầu 50 km/h, nửa sau 100 km/h. Tốc độ trung bình cả hành trình?

18. Có đúng \(f\circ(t+h)=f\circ t + f\circ h\) không?

19. Chứng minh nếu \(n\) nguyên dương thì \(7^n-1\) chia hết cho 6.

20. Chứng minh \(1+3+5+\cdots+(2n-1)=n^2\).

21. \(f_0(x)=x^2\), \(f_{n+1}(x)=f_0(f_n(x))\) — công thức \(f_n(x)\)?

22. (a) \(f_0(x)=\dfrac{2}{2-x}\), \(f_{n+1}=f_0\circ f_n\) — biểu thức \(f_n(x)\) và chứng minh quy nạp.

    (b) Vẽ \(f_0,f_1,f_2,f_3\) chung màn hình; mô tả hợp lặp.
