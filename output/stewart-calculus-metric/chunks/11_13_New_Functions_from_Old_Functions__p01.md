# 1.3 Hàm số mới từ hàm số cũ (New Functions from Old Functions)

# CHƯƠNG 1    Hàm số và mô hình

**33.** Bảng cho mức tiêu thụ dầu trung bình hằng ngày trên thế giới từ 1985 đến 2015, tính bằng nghìn thùng mỗi ngày. (a) Vẽ biểu đồ phân tán (scatter plot) và quyết định mô hình tuyến tính có phù hợp không. (b) Tìm và vẽ đường hồi quy (regression line). (c) Dùng mô hình tuyến tính ước lượng tiêu thụ dầu năm 2002 và 2017.

| Số năm kể từ 1985 | Nghìn thùng dầu mỗi ngày |
| :---: | ---: |
| 0 | 60 083 |
| 5 | 66 533 |
| 10 | 70 099 |
| 15 | 76 784 |
| 20 | 84 077 |
| 25 | 87 302 |
| 30 | 94 071 |

*Nguồn: US Energy Information Administration*

**34.** Bảng cho khoảng cách trung bình \(d\) của các hành tinh đến Mặt Trời (đơn vị là khoảng cách từ Trái Đất đến Mặt Trời) và chu kỳ \(T\) (thời gian quay quanh quỹ đạo, tính bằng năm). (a) Khớp mô hình lũy thừa (power model) với dữ liệu. (b) Định luật thứ ba Kepler về chuyển động hành tinh phát biểu: “Bình phương chu kỳ quay của một hành tinh tỉ lệ với lập phương khoảng cách trung bình của nó đến Mặt Trời.” Mô hình của bạn có củng cố Định luật thứ ba Kepler không?

| Hành tinh | \(d\) | \(T\) |
| :--- | ---: | ---: |
| Sao Thủy | 0,387 | 0,241 |
| Sao Kim | 0,723 | 0,615 |
| Trái Đất | 1,000 | 1,000 |
| Sao Hỏa | 1,523 | 1,881 |
| Sao Mộc | 5,203 | 11,861 |
| Sao Thổ | 9,541 | 29,457 |
| Sao Thiên Vương | 19,190 | 84,008 |
| Sao Hải Vương | 30,086 | 164,784 |

**35.** Hợp lý khi diện tích một vùng càng lớn thì số loài cư trú càng nhiều. Nhiều nhà sinh thái học mô hình hóa quan hệ loài–diện tích bằng hàm lũy thừa. Cụ thể, số loài \(S\) của dơi trong các hang ở miền trung Mexico liên hệ với diện tích bề mặt \(A\) của hang qua phương trình \(S = 0{,}7A^{0{,}3}\). (a) Hang Misión Imposible gần Puebla, Mexico, có diện tích \(A = 60\ \mathrm{m}^2\). Bạn kỳ vọng bao nhiêu loài dơi trong hang đó? (b) Nếu phát hiện bốn loài dơi trong một hang, ước lượng diện tích hang.

**36.** Bảng cho số loài \(N\) của bò sát và lưỡng cư trên các đảo Caribe và diện tích đảo \(A\) (km²). (a) Dùng hàm lũy thừa mô hình hóa \(N\) theo \(A\). (b) Đảo Dominica có diện tích 753 km². Bạn kỳ vọng bao nhiêu loài bò sát và lưỡng cư trên Dominica?

| Đảo | \(A\) (km²) | \(N\) |
| :--- | ---: | ---: |
| Saba | 10 | 5 |
| Montserrat | 103 | 9 |
| Puerto Rico | 8 959 | 40 |
| Jamaica | 11 424 | 39 |
| Hispaniola | 79 192 | 84 |
| Cuba | 114 524 | 76 |

**37.** Giả sử một lực hoặc năng lượng phát ra từ một nguồn điểm và lan đều mọi hướng, như ánh sáng bóng đèn hay lực hấp dẫn của một hành tinh. Ở khoảng cách \(r\) từ nguồn, cường độ \(I\) bằng độ mạnh nguồn \(S\) chia cho diện tích mặt cầu bán kính \(r\). Chứng minh \(I\) thỏa luật nghịch bình phương (inverse square law) \(I = kS/r^2\), với \(k\) hằng số dương.

---

## Hàm số mới từ hàm số cũ

Trong mục này ta xuất phát từ các hàm cơ bản đã trình bày ở Mục 1.2 và tạo hàm mới bằng cách **dịch chuyển**, **kéo giãn** và **phản xạ** đồ thị của chúng. Ta cũng cho thấy cách kết hợp hai hàm bằng các phép số học chuẩn và bằng **hàm hợp (composite function)**.

### Biến đổi hàm số (Transformations of Functions)

Áp dụng các biến đổi nhất định lên đồ thị của một hàm cho trước, ta có thể thu được đồ thị của các hàm liên quan. Điều này giúp ta phác thảo nhanh đồ thị nhiều hàm bằng tay, và viết phương trình cho đồ thị đã cho.

### MỤC 1.3 Hàm số mới từ hàm số cũ

Trước hết xét **phép tịnh tiến (translation)** đồ thị. Nếu \(c\) là số dương thì đồ thị \(y = f(x) + c\) chính là đồ thị \(y = f(x)\) **dịch lên** \(c\) đơn vị (mỗi tung độ tăng thêm \(c\)). Tương tự, nếu \(g(x) = f(x - c)\) với \(c > 0\), thì giá trị của \(g\) tại \(x\) bằng giá trị của \(f\) tại \(x - c\) (cách \(x\) đúng \(c\) đơn vị về bên trái). Vậy đồ thị \(y = f(x - c)\) là đồ thị \(y = f(x)\) **dịch sang phải** \(c\) đơn vị (xem *Hình 1*).

![Hình 1](../images/11_13_New_Functions_from_Old_Functions/fig_1.png)

*Hình 1.*

**Dịch chuyển dọc và ngang.** Giả sử \(c > 0\).

- Để có đồ thị \(y = f(x) + c\), dịch đồ thị \(y = f(x)\) lên \(c\) đơn vị.
- Để có \(y = f(x) - c\), dịch xuống \(c\) đơn vị.
- Để có \(y = f(x - c)\), dịch sang phải \(c\) đơn vị.
- Để có \(y = f(x + c)\), dịch sang trái \(c\) đơn vị.

Xét biến đổi **kéo giãn** và **phản xạ**. Nếu \(c > 1\), đồ thị \(y = cf(x)\) là đồ thị \(y = f(x)\) **kéo giãn dọc** hệ số \(c\) (mỗi tung độ nhân \(c\)). Đồ thị \(y = -f(x)\) là đồ thị \(y = f(x)\) **phản xạ qua trục \(x\)** vì điểm \((x, y)\) được thay bởi \((x, -y)\) (xem *Hình 2* và bảng sau).

![Hình 2](../images/11_13_New_Functions_from_Old_Functions/fig_2.png)

*Hình 2.*

**Kéo giãn và phản xạ dọc, ngang.** Giả sử \(c > 1\).

| Muốn có đồ thị | Thao tác |
| :--- | :--- |
| \(y = cf(x)\) | Kéo giãn dọc hệ số \(c\) |
| \(y = \dfrac{1}{c}f(x)\) | Co dọc hệ số \(c\) |
| \(y = f(cx)\) | Co ngang hệ số \(c\) |
| \(y = f\!\left(\dfrac{x}{c}\right)\) | Kéo giãn ngang hệ số \(c\) |
| \(y = -f(x)\) | Phản xạ qua trục \(x\) |
| \(y = f(-x)\) | Phản xạ qua trục \(y\) |

*Hình 3* minh họa các biến đổi kéo giãn khi áp dụng cho \(\cos x\) với \(c = 2\). Ví dụ, để có \(y = 2\cos x\) ta nhân tung độ mỗi điểm trên đồ thị \(y = \cos x\) với 2 — đồ thị \(y = \cos x\) được kéo dọc hệ số 2.

![Hình 3](../images/11_13_New_Functions_from_Old_Functions/fig_3.png)

*Hình 3.*

### VÍ DỤ 1

Cho đồ thị \(y = \sqrt{x}\), dùng biến đổi vẽ các đồ thị \(y = \sqrt{x} - 2\), \(y = \sqrt{x - 2}\), \(y = -\sqrt{x}\), \(y = 2\sqrt{x}\) và \(y = \sqrt{-x}\).

**Lời giải.** Đồ thị căn bậc hai \(y = \sqrt{x}\) (lấy từ *Hình 1.2.13(a)*) cho ở *Hình 4(a)*. Ở các phần khác: \(y = \sqrt{x} - 2\) bằng dịch xuống 2 đơn vị; \(y = \sqrt{x - 2}\) bằng dịch sang phải 2 đơn vị; \(y = -\sqrt{x}\) phản xạ qua \(x\); \(y = 2\sqrt{x}\) kéo dọc hệ số 2; \(y = \sqrt{-x}\) phản xạ qua \(y\).

![Hình 4](../images/11_13_New_Functions_from_Old_Functions/fig_4.png)

*Hình 4.*

### VÍ DỤ 2

Phác thảo đồ thị \(f(x) = x^2 + 6x + 10\).

**Lời giải.** **Hoàn thành bình phương (completing the square)**, ta viết
$$y = x^2 + 6x + 10 = (x + 3)^2 + 1.$$
Vậy lấy parabol \(y = x^2\), dịch trái 3 đơn vị rồi lên 1 đơn vị (*Hình 5*).

![Hình 5](../images/11_13_New_Functions_from_Old_Functions/fig_5.png)

*Hình 5.*

### VÍ DỤ 3

Phác thảo đồ thị từng hàm. (a) \(y = \sin 2x\) (b) \(y = 1 - \sin x\)

**Lời giải.** (a) Đồ thị \(y = \sin 2x\) thu từ \(y = \sin x\) bằng cách **nén ngang** hệ số 2 (*Hình 6*, *Hình 7*). Chu kỳ của \(y = \sin x\) là \(2\pi\), nên chu kỳ của \(y = \sin 2x\) là \(2\pi/2 = \pi\).

![Hình 6](../images/11_13_New_Functions_from_Old_Functions/fig_6.png)

*Hình 6.*

![Hình 7](../images/11_13_New_Functions_from_Old_Functions/fig_7.png)

*Hình 7.*

(b) Bắt đầu từ \(y = \sin x\), phản xạ qua \(x\) được \(y = -\sin x\), rồi dịch lên 1 đơn vị được \(y = 1 - \sin x\) (*Hình 8*).

![Hình 8](../images/11_13_New_Functions_from_Old_Functions/fig_8.png)

*Hình 8.*

### VÍ DỤ 4

*Hình 9* cho đồ thị số giờ ban ngày theo thời điểm trong năm ở vài vĩ độ. Philadelphia ở khoảng vĩ độ 40°B; tìm hàm mô hình hóa độ dài ban ngày tại Philadelphia.

![Hình 9](../images/11_13_New_Functions_from_Old_Functions/fig_9.png)

*Hình 9.*

*Hình 9. Đồ thị độ dài ban ngày từ 21/3 đến 21/12 ở các vĩ độ. Nguồn: L. Harrison, *Daylight, Twilight, Darkness and Time* (New York: Silver, Burdett, 1935), 40.*

**Lời giải.** Mỗi đường cong giống một sin đã dịch và kéo giãn. Nhìn đường màu xanh: tại vĩ độ Philadelphia, ban ngày khoảng 14,8 giờ vào 21/6 và 9,2 giờ vào 21/12, nên **biên độ** (hệ số kéo dọc sin) là \(\dfrac{14{,}8 - 9{,}2}{2} = 2{,}8\). Nếu đo thời gian \(t\) theo ngày, chu kỳ mô hình nên là 365; chu kỳ \(y = \sin t\) là \(2\pi\), nên hệ số kéo ngang là \(2\pi/365\). Đường cong bắt đầu chu kỳ ngày 21/3 — ngày thứ 80 trong năm — nên dịch phải 80 đơn vị. Thêm dịch lên 12 đơn vị. Vậy độ dài ban ngày tại Philadelphia trong ngày thứ \(t\) của năm:
$$L(t) = 12 + 2{,}8\sin\!\left(\frac{2\pi}{365}(t - 80)\right).$$

Một biến đổi khác đáng chú ý là **giá trị tuyệt đối** của hàm. Nếu \(y = |f(x)|\), theo định nghĩa \(|f(x)|\) ta có \(y = f(x)\) khi \(f(x) \ge 0\) và \(y = -f(x)\) khi \(f(x) < 0\). Cách vẽ \(y = |f(x)|\) từ \(y = f(x)\): phần trên trục \(x\) giữ nguyên, phần dưới phản xạ qua \(x\).

### VÍ DỤ 5

Phác thảo \(y = |x^2 - 1|\).

**Lời giải.** Vẽ parabol \(y = x^2 - 1\) ở *Hình 10(a)* bằng cách dịch \(y = x^2\) xuống 1 đơn vị. Đồ thị nằm dưới \(x\) khi \(-1 < x < 1\); phản xạ phần đó qua \(x\) được *Hình 10(b)*.

![Hình 10](../images/11_13_New_Functions_from_Old_Functions/fig_10.png)

*Hình 10.*

### Tổ hợp hàm số (Combinations of Functions)

Hai hàm \(f\) và \(g\) có thể kết hợp thành \(f + g\), \(f - g\), \(fg\) và \(f/g\) tương tự cộng, trừ, nhân, chia số thực.

> **Định nghĩa.** Cho \(f\), \(g\); **tổng**, **hiệu**, **tích**, **thương**:
> $$(f + g)(x) = f(x) + g(x),\quad (f - g)(x) = f(x) - g(x),$$
> $$(fg)(x) = f(x)g(x),\quad \left(\frac{f}{g}\right)(x) = \frac{f(x)}{g(x)}.$$

Miền xác định của \(f\) là \(A\), của \(g\) là \(B\) thì miền của \(f + g\) (và \(f - g\)) là **giao** \(A \cap B\). Ví dụ: \(f(x) = \sqrt{x}\), miền \(A = [0, \infty)\); \(g(x) = \sqrt{2 - x}\), miền \(B = (-\infty, 2]\); miền \((f + g)(x) = \sqrt{x} + \sqrt{2 - x}\) là \(A \cap B = [0, 2]\). Miền \(fg\) cũng là \(A \cap B\). Vì không chia cho 0, miền \(f/g\) là \(\{x \in A \cap B \mid g(x) \ne 0\}\). Ví dụ \(f(x) = x^2\), \(g(x) = x^2 - 1\) thì miền \(\dfrac{x^2}{x^2 - 1}\) là \(\{x \mid x \ne \pm 1\}\) hay \((-\infty, -1) \cup (-1, 1) \cup (1, \infty)\).

Có cách khác để tạo hàm mới: \(y = f(u) = \sqrt{u}\), \(u = g(x) = x^2 + 1\). Vì \(y\) phụ thuộc \(u\) và \(u\) phụ thuộc \(x\), \(y\) cuối cùng là hàm của \(x\). Thế:
$$y = f(u) = f(g(x)) = f(x^2 + 1) = \sqrt{x^2 + 1}.$$
Quy trình gọi là **hợp (composition)** vì hàm mới ghép từ hai hàm cho sẵn.

Nói chung, với \(f\), \(g\), lấy \(x\) trong miền của \(g\) và tính \(g(x)\). Nếu \(g(x)\) thuộc miền của \(f\), tính được \(f(g(x))\). Đầu ra hàm này là đầu vào hàm kia. Ta được \(h(x) = f(g(x))\) — **hàm hợp (composite function)** của \(f\) và \(g\), ký hiệu \(f \circ g\) (“\(f\) vòng \(g\)”).

Miền xác định của \(f \circ g\) là mọi \(x\) trong miền \(g\) sao cho \(g(x)\) thuộc miền \(f\). Nói cách khác, \((f \circ g)(x)\) xác định khi cả \(g(x)\) và \(f(g(x))\) đều xác định. *Hình 11* minh họa \(f \circ g\) như hai “máy”.

![Hình 11](../images/11_13_New_Functions_from_Old_Functions/fig_11.png)

*Hình 11.*

### VÍ DỤ 6

Cho \(f(x) = x^2\), \(g(x) = x - 3\). Tìm \(f \circ g\) và \(g \circ f\).

**Lời giải.**
$$(f \circ g)(x) = f(g(x)) = f(x - 3) = (x - 3)^2,$$
$$(g \circ f)(x) = g(f(x)) = g(x^2) = x^2 - 3.$$

> **Ghi chú.** Từ Ví dụ 6, nói chung \(f \circ g \ne g \circ f\). Ký hiệu \(f \circ g\) nghĩa là áp dụng \(g\) trước, \(f\) sau. Ở Ví dụ 6, \(f \circ g\) trừ 3 rồi bình phương; \(g \circ f\) bình phương rồi trừ 3.

### VÍ DỤ 7

Cho \(f(x) = \sqrt{x}\), \(g(x) = \sqrt{2 - x}\). Tìm từng hàm và miền xác định. (a) \(f \circ g\) (b) \(g \circ f\) (c) \(f \circ f\) (d) \(g \circ g\)

**Lời giải.** (a) \((f \circ g)(x) = f(\sqrt{2 - x}) = \sqrt{\sqrt{2 - x}} = (2 - x)^{1/4}\). Miền: \(2 - x \ge 0 \Rightarrow x \le 2\), khoảng \((-\infty, 2]\).

(b) \((g \circ f)(x) = g(\sqrt{x}) = \sqrt{2 - \sqrt{x}}\). Cần \(x \ge 0\) và \(2 - \sqrt{x} \ge 0 \Leftrightarrow \sqrt{x} \le 2 \Leftrightarrow x \le 4\). Vậy \(0 \le x \le 4\), miền khoảng đóng \([0, 4]\).

(c) \((f \circ f)(x) = f(\sqrt{x}) = \sqrt[4]{x}\), miền \([0, \infty)\).

(d) \((g \circ g)(x) = g(\sqrt{2 - x}) = \sqrt{2 - \sqrt{2 - x}}\). Cần \(2 - x \ge 0\) và \(2 - \sqrt{2 - x} \ge 0 \Leftrightarrow \sqrt{2 - x} \le 2 \Leftrightarrow 2 - x \le 4 \Leftrightarrow x \ge -2\). Vậy \(-2 \le x \le 2\), miền \([-2, 2]\).

> **Định nghĩa.** Cho \(f\), \(g\), **hàm hợp** \(f \circ g\) xác định bởi
> $$(f \circ g)(x) = f(g(x)).$$

Có thể hợp ba hàm trở lên. Ví dụ \(f \circ g \circ h\): áp dụng \(h\), rồi \(g\), rồi \(f\):
$$(f \circ g \circ h)(x) = f(g(h(x))).$$

### VÍ DỤ 8

Tìm \(f \circ g \circ h\) nếu \(f(x) = \dfrac{x}{x + 1}\), \(g(x) = x^{10}\), \(h(x) = x + 3\).

**Lời giải.**
$$(f \circ g \circ h)(x) = f(g(h(x))) = f(g(x + 3)) = f((x + 3)^{10}) = \frac{(x + 3)^{10}}{(x + 3)^{10} + 1}.$$

Đến nay ta dùng hợp để ghép hàm phức tạp từ hàm đơn giản. Trong giải tích, đôi khi cần **phân tích** hàm phức tạp thành hàm đơn giản hơn.

### VÍ DỤ 9

Cho \(F(x) = \cos^2(x + 9)\), tìm \(f\), \(g\), \(h\) sao cho \(F = f \circ g \circ h\).

**Lời giải.** \(F(x) = [\cos(x + 9)]^2\): cộng 9, lấy cos, rồi bình phương. Đặt \(h(x) = x + 9\), \(g(x) = \cos x\), \(f(x) = x^2\). Khi đó \((f \circ g \circ h)(x) = f(g(h(x))) = f(\cos(x + 9)) = [\cos(x + 9)]^2 = F(x)\).

---

### 1.3 Bài tập

**1.** Cho đồ thị \(f\). Viết phương trình các đồ thị thu được từ đồ thị \(f\) khi:

(a) Dịch lên 3 đơn vị. (b) Dịch xuống 3 đơn vị. (c) Dịch phải 3 đơn vị. (d) Dịch trái 3 đơn vị.

(e) Phản xạ qua \(x\). (f) Phản xạ qua \(y\). (g) Kéo dọc hệ số 3. (h) Co dọc hệ số 3.

**2.** Giải thích mỗi đồ thị thu được thế nào từ \(y = f(x)\).

(a) \(y = f(x) + 8\) (b) \(y = f(x + 8)\) (c) \(y = 8f(x)\) (d) \(y = f(8x)\)

(e) \(y = -2f(x) - 1\) (f) \(y = -8f\!\left(\dfrac{1}{8}x\right)\)

**3.** Cho đồ thị \(y = f(x)\). Khớp mỗi phương trình với đồ thị và giải thích.

(a) \(y = f(x - 4)\) (b) \(y = f(x) + 3\) (c) \(y = \dfrac{1}{3}f(x)\) (d) \(y = -2f(x + 4)\) (e) \(y = -2f(x + 6)\)

**4.** Cho đồ thị \(f\). Vẽ: (a) \(y = f(x) - 3\) (b) \(y = f(x + 1)\) (c) \(y = -\dfrac{1}{2}f(x)\) (d) \(y = -2f(x)\)

**5.** Cho đồ thị \(f\). Dùng nó vẽ: (a) \(y = f(-x)\) (b) \(y = f\!\left(\dfrac{1}{2}x\right)\) (c) \(y = -f(-x)\) (d) \(y = -2f(-x)\)

**6–7.** Cho đồ thị \(y = \sqrt{3x - x^2}\). Dùng biến đổi tạo hàm có đồ thị như hình.

**8.** (a) \(y = 1 + \sqrt{x}\) liên hệ thế nào với \(y = \sqrt{x}\)? Dùng câu trả lời và *Hình 4(a)* phác \(y = 1 + \sqrt{x}\).

(b) \(y = -5\sin x\) liên hệ thế nào với \(y = \sin x\)? Dùng *Hình 6* phác \(y = -5\sin x\).

**9–26.** Vẽ hàm bằng tay (không chấm điểm): bắt đầu từ hàm chuẩn Bảng 1.2.3 rồi biến đổi thích hợp.

9. \(y = 1 + x^2\) 10. \(y = (x + 1)^2\) 11. \(y = |x + 2|\) 12. \(y = -\dfrac{1}{2}x^3\)

13. \(y = \dfrac{1}{x + 2}\) 14. \(y = -2\sqrt{x + 1}\) 15. \(y = \sin 4x\) 16. \(y = 1 + \dfrac{1}{x^2}\)

17. \(y = -2 + \sqrt{x + 1}\) 18. \(y = -2(\sqrt{x + 1})^2 + 3\) 19. \(y = x^2 - 2x + 5\)

20. \(y = (\sqrt{x} + 1)^3 + 2\) 21. \(y = -2 - |x|\) 22. \(y = -2 - 2\cos x\)

23. \(y = -3\sin\!\left(\dfrac{1}{2}x\right) + 1\) 24. \(y = -\dfrac{1}{4}\tan(x - 4)\)

25. \(y = |\cos x|\) 26. \(y = |\sqrt{x} - 1|\)

**27.** New Orleans ở vĩ độ 30°B. Dùng *Hình 9* tìm hàm mô hình số giờ ban ngày theo thời điểm trong năm. Kiểm tra: ngày 31/3 mặt trời mọc 5:51, lặn 18:18.

**28.** Sao biến quang có độ sáng tăng giảm luân phiên. Sao Delta Cephei: chu kỳ sáng tối đa 5,4 ngày, độ sáng trung bình 4,0, biên độ thay đổi \(\pm 0{,}35\) độ sao. Tìm hàm mô hình độ sáng theo thời gian.

**29.** Thủy triều ở Vịnh Fundy (Canada): tại Hopewell Cape độ sâu hồi thủy triều thấp \(\approx 2{,}0\ \mathrm{m}\), cao \(\approx 12{,}0\ \mathrm{m}\), chu kỳ tự nhiên \(\approx 12\) giờ; một ngày thủy triều cao lúc 6:45 sáng. Tìm hàm cosine mô hình độ sâu \(D(t)\) (m), \(t\) là giờ sau nửa đêm.

**30.** Chu kỳ hô hấp bình thường: khí vào–ra khoảng 500 mL; khí dự trữ và tồn dư trong phổi khoảng 2000 mL; một chu kỳ khoảng 4 giây. Mô hình thể tích tổng \(V(t)\) khí trong phổi theo thời gian.

**31.** (a) Đồ thị \(y = f(|x|)\) liên hệ thế nào với đồ thị \(f\)? (b) Vẽ \(y = \sin|x|\). (c) Vẽ \(y = \sqrt{|x|}\).

**32.** Dùng đồ thị \(f\) cho sẵn phác \(y = 1/f(x)\). Đặc điểm nào của \(f\) quan trọng nhất? Giải thích.

**33–34.** Tìm (a) \(f + g\), (b) \(f - g\), (c) \(fg\), (d) \(f/g\) và nêu miền.

33. \(f(x) = \sqrt{25 - x^2}\), \(g(x) = \sqrt{x + 1}\) 34. \(f(x) = \dfrac{x}{x + 1}\), \(g(x) = \dfrac{1}{x^2} - 2\)

**35–40.** Tìm (a) \(f \circ g\), (b) \(g \circ f\), (c) \(f \circ f\), (d) \(g \circ g\) và miền.

35. \(f(x) = x^3 + 5\), \(g(x) = \sqrt[3]{x}\) 36. \(f(x) = \dfrac{1}{x}\), \(g(x) = 2x + 1\)

37. \(f(x) = \sqrt{x}\), \(g(x) = x + 1\) 38. \(f(x) = \sqrt{x + 1}\), \(g(x) = 2x^2 + 1\)

39. \(f(x) = 2^x\), \(g(x) = \sin x\) 40. \(f(x) = \sqrt{5 - x}\), \(g(x) = \sqrt{x^2 + 1}\)

**41–44.** Tìm \(f \circ g \circ h\).

41. \(f(x) = 3x^2 - 2\), \(g(x) = \sin x\), \(h(x) = x^2\)

42. \(f(x) = |x - 4|\), \(g(x) = 2^x\), \(h(x) = \sqrt{x}\)

43. \(f(x) = \sqrt{x^2 + 3}\), \(g(x) = x^2\), \(h(x) = x^3 + 2\)

44. \(f(x) = \tan x\), \(g(x) = x^2 + 1\), \(h(x) = \sqrt[3]{x}\)

**45–50.** Biểu diễn dạng \(f \circ g\).

45. \(F(x) = (2x + x^2)^4\) 46. \(F(x) = \cos^2 x\) 47. \(F(x) = \dfrac{\sqrt[3]{x} + 1}{\sqrt[3]{x}}\)

48. \(G(x) = \sqrt{1 + x}\) 49. \(v(t) = \sec(t^2)\tan(t^2)\) 50. \(H(x) = \sqrt{1 + \sqrt{x}}\)

**51–54.** Biểu diễn dạng \(f \circ g \circ h\).

51. \(R(x) = \sqrt{x^2 + 1}\) 52. \(H(x) = \sqrt{8 - |x|}\) 53. \(S(t) = \sin^2(\cos t)\)

54. \(H(t) = \cos(\sqrt{\tan t + 1})\)

**55–56.** Dùng bảng để tính từng biểu thức.

55. (a) \(f(g(3))\) (b) \(g(f(2))\) (c) \((f \circ g)(5)\) (d) \((g \circ f)(5)\)

56. (a) \(g(g(g(2)))\) (b) \((f + f + f)(1)\) (c) \((f + f + g)(1)\) (d) \((g + f + g)(3)\)

**57.** Dùng đồ thị \(f\), \(g\) cho: tính hoặc giải thích vì sao không xác định. (a) \(f(g(-2))\) (b) \(g(f(0))\) (c) \((f \circ g)(0)\) (d) \((g \circ f)(6)\) (e) \((g \circ g)(-2)\) (f) \((f \circ f)(4)\)

**58.** Dùng đồ thị \(f\), \(g\) ước lượng \(f(g(x))\) với \(x = -5, -4, \ldots, 5\); phác đồ thị \(f \circ g\) sơ bộ.

**59.** Hòn đá thả xuống hồ, gợn sóng lan tốc độ 60 cm/s. (a) Bán kính \(r\) của vòng tròn theo thời gian \(t\) (giây). (b) Nếu \(A\) là diện tích theo bán kính, tìm \(A \circ r\) và giải thích.

**60.** Bóng cầu phồng, bán kính tăng 2 cm/s. (a) \(r\) theo \(t\). (b) Nếu \(V\) là thể tích theo \(r\), tìm \(V \circ r\) và giải thích.

**61.** Tàu chạy 30 km/h song song bờ, cách bờ 6 km, qua ngọn hải đăng lúc trưa. (a) Khoảng cách \(s\) từ hải đăng đến tàu theo \(d\) (km tàu đi từ trưa); tìm \(f\) sao cho \(s = f(d)\). (b) \(d\) theo \(t\) (thời gian từ trưa). (c) Tìm \(f \circ g\). Hàm này biểu thị gì?
