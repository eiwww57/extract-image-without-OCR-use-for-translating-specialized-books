# 2.2 Giới hạn của một hàm số (The Limit of a Function)

## Mục 2.2 Giới hạn của một hàm số

Sau khi thấy giới hạn xuất hiện khi tìm tiếp tuyến hoặc vận tốc, ta chuyển sang **giới hạn (limit)** nói chung và các phương pháp số học, đồ họa để tính.

## Tìm giới hạn bằng số và đồ thị (Finding Limits Numerically and Graphically)

Xét hành vi của hàm \(f\) được cho bởi

$$f(x) = \frac{x^2 - 1}{x - 1}$$

với các giá trị \(x\) gần \(1\). Bảng sau cho giá trị \(f(x)\) khi \(x\) gần \(1\) nhưng khác \(1\):

| \(x < 1\) | \(f(x)\) | \(x > 1\) | \(f(x)\) |
| --- | --- | --- | --- |
| 0.5 | 1.500000 | 1.5 | 2.500000 |
| 0.9 | 1.900000 | 1.1 | 2.100000 |
| 0.99 | 1.990000 | 1.01 | 2.010000 |
| 0.999 | 1.999000 | 1.001 | 2.001000 |
| 0.9999 | 1.999900 | 1.0001 | 2.000100 |
| 0.99999 | 1.999990 | 1.00001 | 2.000010 |

Từ bảng và đồ thị *Hình 1*, \(x\) càng gần \(1\) (hai phía) thì \(f(x)\) càng gần \(2\). Thật vậy, ta có thể đưa \(f(x)\) tùy ý gần \(2\) bằng cách chọn \(x\) đủ gần \(1\). Ta diễn đạt điều này bằng cách nói: “**Giới hạn** của hàm số \(f(x) = \dfrac{x^2 - 1}{x - 1}\) khi \(x\) **tiến tới (approaches)** \(1\) bằng \(2\).” Ký hiệu:

![Hình 1](../images/16_22_The_Limit_of_a_Function/fig_1.png)

*Hình 1.*

$$\lim_{x \to 1} \frac{x^2 - 1}{x - 1} = 2$$

Nói chung ta dùng ký hiệu

$$\lim_{x \to a} f(x) = L$$

và nói “giới hạn của \(f(x)\) khi \(x\) tiến tới \(a\) bằng \(L\)” nếu có thể đưa \(f(x)\) tùy ý gần \(L\) bằng cách hạn chế \(x\) đủ gần \(a\) (hai phía) nhưng \(x \neq a\). Nói súc tích: giá trị \(f(x)\) tiến về \(L\) khi \(x\) tiến về \(a\) — các giá trị \(f(x)\) ngày càng gần \(L\) khi \(x\) ngày càng gần \(a\) (hai phía) nhưng \(x \neq a\). (Định nghĩa chính xác hơn ở Mục 2.4.)

### Định nghĩa trực giác giới hạn (Intuitive Definition of a Limit)

Giả sử \(f(x)\) **xác định** khi \(x\) gần số \(a\). (Nghĩa là \(f\) xác định trên một khoảng mở chứa \(a\), có thể trừ \(a\).) Khi đó ta viết \(\displaystyle \lim_{x \to a} f(x) = L\) như trên.

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

Ký hiệu thay thế: \(f(x) \to L\) khi \(x \to a\), thường đọc “\(f(x)\) tiến tới \(L\) khi \(x\) tiến tới \(a\).”

Chú ý cụm “nhưng \(x\) không bằng \(a\)” trong định nghĩa: khi tìm \(\displaystyle \lim_{x \to a} f(x)\) ta **không** xét \(x = a\). Thậm chí \(f(x)\) có thể không xác định tại \(a\); chỉ cần biết \(f\) xác định **gần** \(a\).

*Hình 2* là đồ thị ba hàm. Ở (b), \(f(a)\) không xác định; ở (c), \(f(a) \neq L\). Dù chuyện gì xảy ra tại \(a\), vẫn có \(\displaystyle \lim_{x \to a} f(x) = L\).

![Hình 2](../images/16_22_The_Limit_of_a_Function/fig_2.png)

*Hình 2.*

**VÍ DỤ 1** Ước lượng \(\displaystyle \lim_{t \to 0} \frac{\sqrt{t^2 + 9} - 3}{t}\).

**LỜI GIẢI.** Bảng liệt kê giá trị hàm với \(t\) gần \(0\):

| \(t\) | \(\dfrac{\sqrt{t^2 + 9} - 3}{t}\) |
| --- | --- |
| \(\pm 1.0\) | 0.162277… |
| \(\pm 0.5\) | 0.165525… |
| \(\pm 0.1\) | 0.166620… |
| \(\pm 0.05\) | 0.166655… |
| \(\pm 0.01\) | 0.166666… |

Khi \(t \to 0\), giá trị hàm có vẻ tiến \(0.166666\ldots\); ta đoán

$$\lim_{t \to 0} \frac{\sqrt{t^2 + 9} - 3}{t} = \frac{1}{6} \qquad \blacksquare$$

Nếu lấy \(t\) còn nhỏ hơn? Bảng lề từ máy tính:

| \(t\) | Giá trị |
| --- | --- |
| \(\pm 0.001\) | 0.166667 |
| \(\pm 0.0001\) | 0.166670 |
| \(\pm 0.00001\) | 0.167000 |
| \(\pm 0.000001\) | 0.000000 |

Có điều kỳ: máy có thể cho \(0\) nếu \(t\) đủ nhỏ — **không** có nghĩa giới hạn là \(0\) thay vì \(\dfrac{1}{6}\); giới hạn vẫn là \(\dfrac{1}{6}\) (chứng minh mục sau). Máy sai vì \(\sqrt{t^2 + 9}\) rất gần \(3\) khi \(t\) nhỏ (khi \(t\) đủ nhỏ, máy có thể cho \(\sqrt{t^2 + 9} = 3.000\ldots\) trong số chữ số nó hiển thị).

Tương tự khi vẽ \(f(t) = \dfrac{\sqrt{t^2 + 9} - 3}{t}\) trên máy vẽ đồ thị. *Hình 3*(a)(b) khá chính xác; dò theo đường cong ước lượng giới hạn khoảng \(\dfrac{1}{6}\). Phóng to quá mức (c)(d) đồ thị sai do làm tròn số.

![Hình 3](../images/16_22_The_Limit_of_a_Function/fig_3.png)

*Hình 3.*

**VÍ DỤ 2** Đoán \(\displaystyle \lim_{x \to 0} \frac{\sin x}{x}\).

**LỜI GIẢI.** \(f(x) = \dfrac{\sin x}{x}\) không xác định tại \(x = 0\). Dùng máy tính (với \(x \in \mathbb{R}\), \(\sin x\) là sin của góc có đo radian \(x\)), lập bảng tám chữ số:

| \(x\) | \(\sin x / x\) |
| --- | --- |
| \(\pm 1.0\) | 0.84147098 |
| \(\pm 0.5\) | 0.95885108 |
| \(\pm 0.4\) | 0.97354586 |
| \(\pm 0.3\) | 0.98506736 |
| \(\pm 0.2\) | 0.99334665 |
| \(\pm 0.1\) | 0.99833417 |
| \(\pm 0.05\) | 0.99958339 |
| \(\pm 0.01\) | 0.99998333 |
| \(\pm 0.005\) | 0.99999583 |
| \(\pm 0.001\) | 0.99999983 |

Từ bảng và *Hình 4*, đoán \(\displaystyle \lim_{x \to 0} \frac{\sin x}{x} = 1\) — đúng, chứng minh Chương 3 bằng hình học. \(\blacksquare\)

![Hình 4](../images/16_22_The_Limit_of_a_Function/fig_4.png)

*Hình 4.*

*Tại www.StewartCalculus.com, mục “Lies My Calculator and Computer Told Me”, đặc biệt “The Perils of Subtraction”, giải thích vì sao máy đôi khi cho giá trị sai.*

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

**VÍ DỤ 3** Tìm \(\displaystyle \lim_{x \to 0} \left[x^3 + \frac{\cos 5x}{10{,}000}\right]\).

**LỜI GIẢI.** Lập bảng. Bảng đầu gợi ý giới hạn có thể là \(0\):

| \(x\) | Giá trị |
| --- | --- |
| \(\pm 1.0\) | 1.000028 |
| \(\pm 0.5\) | 0.124920 |
| \(\pm 0.1\) | 0.000222 |
| \(\pm 0.05\) | 0.000101 |
| \(\pm 0.01\) | — |

Nếu kiên trì với \(x\) nhỏ hơn, bảng thứ hai gợi ý giới hạn gần \(0.0001\) hơn:

| \(x\) | Giá trị |
| --- | --- |
| \(\pm 0.01\) | 0.00010009 |
| \(\pm 0.005\) | 0.00010000 |
| \(\pm 0.001\) | — |

Ở Mục 2.5 ta chứng minh \(\displaystyle \lim_{x \to 0} \cos 5x = 1\), suy ra

$$\lim_{x \to 0} \left[x^3 + \frac{\cos 5x}{10{,}000}\right] = \frac{1}{10{,}000} = 0.0001 \qquad \blacksquare$$

## Giới hạn một phía (One-Sided Limits)

**Hàm Heaviside** \(H\) định nghĩa bởi

$$H(t) = \begin{cases} 0 & \text{nếu } t < 0 \\ 1 & \text{nếu } t > 0 \end{cases}$$

(Hàm mang tên kỹ sư điện Oliver Heaviside [1850–1925], mô tả dòng điện bật tại \(t = 0\).) Đồ thị *Hình 5*. Không có số duy nhất mà \(H(t)\) tiến tới khi \(t \to 0\), nên \(\displaystyle \lim_{t \to 0} H(t)\) **không tồn tại**. Tuy nhiên, khi \(t \to 0\) **từ trái**, \(H(t) \to 0\); từ **phải**, \(H(t) \to 1\). Ta viết

![Hình 5](../images/16_22_The_Limit_of_a_Function/fig_5.png)

*Hình 5.*

$$\lim_{t \to 0^-} H(t) = 0 \qquad \text{và} \qquad \lim_{t \to 0^+} H(t) = 1$$

và gọi đây là **giới hạn một phía (one-sided limits)**. Ký hiệu \(t \to 0^-\): chỉ xét \(t < 0\); \(t \to 0^+\): chỉ xét \(t > 0\).

Ta viết

$$\lim_{x \to a^-} f(x) = L$$

và nói **giới hạn trái** của \(f(x)\) khi \(x \to a\) (hay giới hạn khi \(x\) tiến tới \(a\) **từ trái**) bằng \(L\) nếu có thể đưa \(f(x)\) tùy ý gần \(L\) bằng cách hạn chế \(x\) đủ gần \(a\) với \(x < a\).

Ta viết

$$\lim_{x \to a^+} f(x) = L$$

và nói **giới hạn phải** khi \(x\) tiến tới \(a\) **từ phải** bằng \(L\) nếu có thể đưa \(f(x)\) tùy ý gần \(L\) với \(x > a\).

Ví dụ: \(x \to 5^-\) nghĩa là chỉ xét \(x < 5\); \(x \to 5^+\) chỉ xét \(x > 5\).

### Định nghĩa trực giác giới hạn một phía

Như trên; so với định nghĩa giới hạn hai phía, chỉ khác yêu cầu \(x < a\) hoặc \(x > a\).

*Hình 6* minh họa.

![Hình 6](../images/16_22_The_Limit_of_a_Function/fig_6.png)

*Hình 6.*

So sánh định nghĩa cho thấy:

**3.** \(\displaystyle \lim_{x \to a} f(x) = L\) **nếu và chỉ nếu** \(\displaystyle \lim_{x \to a^-} f(x) = L\) và \(\displaystyle \lim_{x \to a^+} f(x) = L\).

**VÍ DỤ 4** Đồ thị hàm \(g\) ở *Hình 7*. Dùng đồ thị nêu giá trị (nếu có) của:

![Hình 7](../images/16_22_The_Limit_of_a_Function/fig_7.png)

*Hình 7.*

(a) \(\displaystyle \lim_{x \to 2^-} g(x)\) (b) \(\displaystyle \lim_{x \to 2^+} g(x)\) (c) \(\displaystyle \lim_{x \to 2} g(x)\)

(d) \(\displaystyle \lim_{x \to 5^-} g(x)\) (e) \(\displaystyle \lim_{x \to 5^+} g(x)\) (f) \(\displaystyle \lim_{x \to 5} g(x)\)

**LỜI GIẢI.** Giá trị \(g(x)\) tiến \(3\) khi \(x \to 2\) từ trái, tiến \(1\) từ phải. Vậy (a) \(\displaystyle \lim_{x \to 2^-} g(x) = 3\); (b) \(\displaystyle \lim_{x \to 2^+} g(x) = 1\). (c) Giới hạn trái và phải khác nhau, theo (3) \(\displaystyle \lim_{x \to 2} g(x)\) **không tồn tại**. Đồ thị còn cho (d) \(\displaystyle \lim_{x \to 5^-} g(x) = 2\); (e) \(\displaystyle \lim_{x \to 5^+} g(x) = 2\); (f) hai phía bằng nhau nên \(\displaystyle \lim_{x \to 5} g(x) = 2\), dù \(g(5) \neq 2\). \(\blacksquare\)

## Mục 2.2 (tiếp)

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

## Khi nào giới hạn không tồn tại?

Giới hạn không tồn tại tại \(a\) nếu giới hạn trái và phải khác nhau (như Ví dụ 4). Hai ví dụ sau cho cách khác.

**VÍ DỤ 5** Khảo sát \(\displaystyle \lim_{x \to 0} \sin\frac{\pi}{x}\).

**LỜI GIẢI.** \(f(x) = \sin(\pi/x)\) không xác định tại \(0\). Tính vài giá trị nhỏ:

\(f(1) = \sin\pi = 0\); \(f(\tfrac{1}{2}) = \sin 2\pi = 0\); \(f(\tfrac{1}{3}) = 0\); …; \(f(0.1) = \sin 10\pi = 0\); tương tự \(f(0.01)\), \(f(0.001)\), …

Có thể đoán giới hạn \(0\), nhưng lần này sai: dù \(f(1/n) = 0\) với mọi \(n\) nguyên, vẫn có vô số \(x \to 0\) với \(f(x) = 1\) (ví dụ \(x = 2/5\), \(2/101\), …). *Hình 8*: \(y = \sin(\pi/x)\) dao động giữa \(1\) và \(-1\) vô hạn lần khi \(x \to 0\). Vì \(f(x)\) không tiến một số cố định,

![Hình 8](../images/16_22_The_Limit_of_a_Function/fig_8.png)

*Hình 8.*

$$\lim_{x \to 0} \sin\frac{\pi}{x} \text{ không tồn tại} \qquad \blacksquare$$

Ví dụ 3 và 5 minh họa bẫy khi đoán giới hạn: dễ đoán sai nếu chọn \(x\) không thích hợp, khó biết khi nào dừng tính; như sau Ví dụ 1, máy đôi khi sai. Mục sau ta xây phương pháp tính giới hạn chắc chắn hơn.

Giới hạn còn **không tồn tại** khi \(|f(x)|\) tăng vô hạn khi \(x \to a\).

### Giới hạn và công nghệ

Một số phần mềm, kể cả **hệ đại số máy tính (computer algebra system, CAS)**, tính được giới hạn. Để tránh bẫy như Ví dụ 1, 3, 5, chúng không chỉ thử số mà dùng kỹ thuật tinh vi hơn (ví dụ chuỗi vô hạn). Bạn nên dùng các công cụ này kiểm tra ví dụ trong mục và bài tập chương.

**VÍ DỤ 6** Tìm \(\displaystyle \lim_{x \to 0} \frac{1}{x^2}\) nếu có.

**LỜI GIẢI.** Khi \(x \to 0\), \(x^2 \to 0\) và \(1/x^2\) rất lớn:

| \(x\) | \(1/x^2\) |
| --- | --- |
| \(\pm 0.5\) | 4 |
| \(\pm 0.2\) | 25 |
| \(\pm 0.1\) | 100 |
| \(\pm 0.05\) | 400 |
| \(\pm 0.01\) | 10 000 |
| \(\pm 0.001\) | 1 000 000 |

*Hình 9*: có thể làm \(f(x) = 1/x^2\) tùy ý lớn bằng cách lấy \(x\) đủ gần \(0\). Giá trị không tiến một số, nên \(\displaystyle \lim_{x \to 0} \frac{1}{x^2}\) không tồn tại. \(\blacksquare\)

![Hình 9](../images/16_22_The_Limit_of_a_Function/fig_9.png)

*Hình 9.*

## Giới hạn vô cùng; đường tiệm cận dọc (Infinite Limits; Vertical Asymptotes)

Để diễn tả kiểu hành vi Ví dụ 6, ta viết

$$\lim_{x \to 0} \frac{1}{x^2} = +\infty$$

Điều này **không** có nghĩa coi \(\infty\) là số, cũng không có nghĩa giới hạn “tồn tại”; nó mô tả **cách** giới hạn không tồn tại: \(1/x^2\) có thể lớn tùy ý khi \(x\) đủ gần \(0\).

Nói chung ta viết

$$\lim_{x \to a} f(x) = +\infty$$

để chỉ \(f(x)\) ngày càng lớn khi \(x\) tiến gần \(a\).

**Định nghĩa (trực giác).** \(\displaystyle \lim_{x \to a} f(x) = +\infty\) nghĩa là có thể làm \(|f(x)|\) tùy ý lớn (lớn bao nhiêu cũng được) bằng cách lấy \(x\) đủ gần \(a\) nhưng \(x \neq a\).

Ký hiệu khác: \(f(x) \to +\infty\) khi \(x \to a\). \(\infty\) không phải số; người ta vẫn đọc “giới hạn của \(f(x)\) khi \(x \to a\) là **vô cùng (infinity)**” hoặc “\(f(x)\) trở nên vô cùng khi \(x \to a\)” hay “\(f(x)\) tăng không bị chặn khi \(x \to a\).” *Hình 10* minh họa.

![Hình 10](../images/16_22_The_Limit_of_a_Function/fig_10.png)

*Hình 10.*

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

Tương tự cho hàm âm lớn khi \(x \to a\) (**Định nghĩa 5**, *Hình 11*): \(\displaystyle \lim_{x \to a} f(x) = -\infty\) nghĩa có thể làm \(f(x)\) âm tùy ý lớn bằng cách lấy \(x\) đủ gần \(a\), \(x \neq a\). Ví dụ: \(\displaystyle \lim_{x \to 0}\left(\frac{2}{x^2} - 1\right) = -\infty\) (trong bản gốc: biểu thức liên quan \(2/x^2\)).

![Hình 11](../images/16_22_The_Limit_of_a_Function/fig_11.png)

*Hình 11.*

Có định nghĩa tương ứng cho giới hạn vô cùng **một phía**:

$$\lim_{x \to a^-} f(x) = \pm\infty, \qquad \lim_{x \to a^+} f(x) = \pm\infty$$

(với \(x \to a^-\) chỉ \(x < a\), \(x \to a^+\) chỉ \(x > a\)). *Hình 12* minh họa bốn trường hợp.

![Hình 12](../images/16_22_The_Limit_of_a_Function/fig_12.png)

*Hình 12.*

Ví dụ: trục \(y\) là **đường tiệm cận dọc (vertical asymptote)** của \(y = 1/x^2\) vì \(\displaystyle \lim_{x \to 0} \frac{1}{x^2} = +\infty\). Ở *Hình 12*, đường \(x = a\) là tiệm cận dọc trong mỗi trường hợp. Biết tiệm cận dọc rất hữu ích khi phác đồ thị.

Khi nói số “âm lớn”, ta hiểu số âm nhưng độ lớn (trị tuyệt đối) lớn.

**Định nghĩa 6.** Đường thẳng \(x = a\) là **đường tiệm cận dọc** của \(y = f(x)\) nếu ít nhất một trong các điều kiện sau đúng:

$$\lim_{x \to a^-} f(x) = \pm\infty, \quad \lim_{x \to a^+} f(x) = \pm\infty, \quad \lim_{x \to a} f(x) = \pm\infty$$

**VÍ DỤ 7** Đường cong \(y = \dfrac{2x}{x - 3}\) có tiệm cận dọc không?

**LỜI GIẢI.** Mẫu bằng \(0\) tại \(x = 3\) — tiềm năng tiệm cận dọc; xét giới hạn một phía. Nếu \(x\) gần \(3\) nhưng \(> 3\), mẫu \(x - 3\) dương nhỏ, \(2x\) gần \(6\), thương dương lớn. (Ví dụ \(x = 3.01\): \(\dfrac{6.02}{0.01} = 602\).) Vậy trực giác \(\displaystyle \lim_{x \to 3^+} \frac{2x}{x - 3} = +\infty\). Nếu \(x\) gần \(3\) nhưng \(< 3\), mẫu âm nhỏ, \(2x\) vẫn dương, thương âm lớn về độ lớn: \(\displaystyle \lim_{x \to 3^-} \frac{2x}{x - 3} = -\infty\). Đồ thị *Hình 13*; theo Định nghĩa 6, \(x = 3\) là tiệm cận dọc. \(\blacksquare\)

![Hình 13](../images/16_22_The_Limit_of_a_Function/fig_13.png)

*Hình 13.*

**CHÚ Ý.** Giới hạn Ví dụ 6 và 7 không “tồn tại” theo nghĩa hữu hạn; ở Ví dụ 6 ta vẫn viết \(\displaystyle \lim_{x \to 0} \frac{1}{x^2} = +\infty\) vì \(f(x) \to +\infty\) khi \(x \to 0\) hai phía. Ví dụ 7: \(f(x) \to +\infty\) từ phải, \(f(x) \to -\infty\) từ trái — chỉ nói \(\displaystyle \lim_{x \to 3} f(x)\) không tồn tại.

**VÍ DỤ 8** Tìm tiệm cận dọc của \(f(x) = \tan x\).

**LỜI GIẢI.** \(\tan x = \dfrac{\sin x}{\cos x}\); tiềm năng tiệm cận khi \(\cos x = 0\). Gần \(\pi/2\): \(\cos x \to 0^+\) khi \(x \to (\pi/2)^-\) và \(\cos x \to 0^-\) khi \(x \to (\pi/2)^+\), trong khi \(\sin x > 0\) gần \(\pi/2\), nên \(\displaystyle \lim_{x \to (\pi/2)^-} \tan x = +\infty\) và \(\displaystyle \lim_{x \to (\pi/2)^+} \tan x = -\infty\). Đường \(x = \pi/2\) là tiệm cận dọc. Tương tự các đường \(x = \pi/2 + n\pi\), \(n\) nguyên. *Hình 14* xác nhận. \(\blacksquare\)

![Hình 14](../images/16_22_The_Limit_of_a_Function/fig_14.png)

*Hình 14.*

Ví dụ khác: \(y = \ln x\). Từ *Hình 15*, \(\displaystyle \lim_{x \to 0^+} \ln x = -\infty\), nên \(x = 0\) (trục \(y\)) là tiệm cận dọc. Cũng đúng với \(y = \log_b x\) khi \(b > 1\) (xem Hình 1.5.11, 1.5.12 trong sách gốc).

![Hình 15](../images/16_22_The_Limit_of_a_Function/fig_15.png)

*Hình 15.*

# Chương 2 Giới hạn và đạo hàm (Limits and Derivatives)

## Bài tập 2.2

**1.** Giải thích bằng lời nghĩa của \(\displaystyle \lim_{x \to 2} f(x) = 5\). Có thể đúng mà \(f(2) = 3\) không? Giải thích.

**2.** Giải thích nghĩa của \(\displaystyle \lim_{x \to 1^-} f(x) = 3\) và \(\displaystyle \lim_{x \to 1^+} f(x) = 7\). Trong tình huống này \(\displaystyle \lim_{x \to 1} f(x)\) có thể tồn tại không? Giải thích.

**3.** Giải thích nghĩa từng biểu thức: (a) \(\displaystyle \lim_{x \to 3^-} f(x) = +\infty\) (b) \(\displaystyle \lim_{x \to 4^+} f(x) = -\infty\)

**4.** Dùng đồ thị \(f\) cho sẵn, nêu giá trị từng đại lượng nếu có; nếu không, giải thích: (a) \(\displaystyle \lim_{x \to 2^-} f(x)\) (b) \(\displaystyle \lim_{x \to 2^+} f(x)\) (c) \(\displaystyle \lim_{x \to 2} f(x)\) (d) \(f(2)\) (e) \(\displaystyle \lim_{x \to 4} f(x)\) (f) \(f(4)\)

**5.** Với đồ thị \(f\) cho sẵn: (a) \(\displaystyle \lim_{x \to 1} f(x)\) (b) \(\displaystyle \lim_{x \to 3^-} f(x)\) (c) \(\displaystyle \lim_{x \to 3^+} f(x)\) (d) \(\displaystyle \lim_{x \to 3} f(x)\) (e) \(f(3)\)

**6.** Với đồ thị \(h\) cho sẵn: (a) \(\displaystyle \lim_{x \to -3^-} h(x)\) (b) \(\displaystyle \lim_{x \to -3^+} h(x)\) (c) \(\displaystyle \lim_{x \to -3} h(x)\) (d) \(h(-3)\) (e) \(\displaystyle \lim_{x \to 0^-} h(x)\) (f) \(\displaystyle \lim_{x \to 0^+} h(x)\) (g) \(\displaystyle \lim_{x \to 0} h(x)\) (h) \(h(0)\) (i) \(\displaystyle \lim_{x \to 2} h(x)\) (j) \(h(2)\) (k) \(\displaystyle \lim_{x \to 5^+} h(x)\) (l) \(\displaystyle \lim_{x \to 5^-} h(x)\)

**7.** Với đồ thị \(g\): tìm số \(a\) thỏa mô tả: (a) \(\displaystyle \lim_{x \to a} g(x)\) không tồn tại nhưng \(g(a)\) xác định; (b) \(\displaystyle \lim_{x \to a} g(x)\) tồn tại nhưng \(g(a)\) không xác định; (c) \(\displaystyle \lim_{x \to a^-} g(x)\) và \(\displaystyle \lim_{x \to a^+} g(x)\) đều tồn tại nhưng \(\displaystyle \lim_{x \to a} g(x)\) không; (d) \(\displaystyle \lim_{x \to a^+} g(x) = g(a)\) nhưng \(\displaystyle \lim_{x \to a^-} g(x) \neq g(a)\).

**8.** Với đồ thị \(A\): (a) \(\displaystyle \lim_{x \to -3^+} A(x)\) (b) \(\displaystyle \lim_{x \to -2^-} A(x)\) (c) \(\displaystyle \lim_{x \to -1^-} A(x)\) (d) \(\displaystyle \lim_{x \to -1^+} A(x)\) (e) Phương trình các tiệm cận dọc.

**9.** Với đồ thị \(f\): (a) \(\displaystyle \lim_{x \to -7} f(x)\) (b) \(\displaystyle \lim_{x \to -3} f(x)\) (c) \(\displaystyle \lim_{x \to 0} f(x)\) (d) \(\displaystyle \lim_{x \to 6^-} f(x)\) (e) \(\displaystyle \lim_{x \to 6^+} f(x)\)

(Bài **17–18** trong bản gốc — đọc giới hạn từ đồ thị:) \(\displaystyle \lim_{x \to -1^-} f(x) = 0\), \(\displaystyle \lim_{x \to -1^+} f(x) = 1\), \(\displaystyle \lim_{x \to 2} f(x) = 3\), \(f(-1) = 2\), \(f(2) = 1\); \(\displaystyle \lim_{x \to -3^-} f(x) = 3\), \(\displaystyle \lim_{x \to -3^+} f(x) = 2\), \(\displaystyle \lim_{x \to 3^-} f(x) = -1\), \(\displaystyle \lim_{x \to 3^+} f(x) = 2\), \(f(-3) = 2\), \(f(3) = 0\).

**10.** Bệnh nhân tiêm \(150\) mg thuốc mỗi \(4\) giờ. Đồ thị cho \(f(t)\) — lượng thuốc trong máu sau \(t\) giờ. Tìm \(\displaystyle \lim_{t \to 2^-} f(t)\) và \(\displaystyle \lim_{t \to 2^+} f(t)\); giải thích ý nghĩa.

**11–12.** Phác đồ thị và xác định các \(a\) mà \(\displaystyle \lim_{x \to a} f(x)\) tồn tại.

**11.** \(f(x) = \begin{cases} e^x & x < 0 \\ x^2 + \ln x & 0 < x < 1 \\ x & x > 1 \end{cases}\)

**12.** \(f(x) = \begin{cases} \sqrt[3]{x} & x < -1 \\ (x - 1)^2 & -1 < x < 2 \\ x & x > 2 \end{cases}\)

**13–14.** Dùng đồ thị \(f\) nêu từng giới hạn; nếu không tồn tại thì giải thích: (a) \(\displaystyle \lim_{x \to 0^-} f(x)\) (b) \(\displaystyle \lim_{x \to 0^+} f(x)\) (c) \(\displaystyle \lim_{x \to 0} f(x)\)

**13.** \(f(x) = x / (1 + x^2)\) **14.** \(f(x) = e^{1/x^2} - e^{1/x} + 1\)

**15–16.** Phác đồ thị ví dụ hàm \(f\) thỏa điều kiện.

**15.** \(\displaystyle \lim_{x \to 1^-} f(x) = 3\), \(\displaystyle \lim_{x \to 1^+} f(x) = 0\), \(f(1) = 2\)

**16.** \(\displaystyle \lim_{x \to 0} f(x) = 4\), \(\displaystyle \lim_{x \to 8^-} f(x) = 1\), \(\displaystyle \lim_{x \to 8^+} f(x) = -3\), \(f(0) = 6\), \(f(8) = -1\)

**17–18.** (Xem khối ở trên trong phần đồ thị.)

**19–22.** Đoán giới hạn (nếu có) bằng cách tính hàm tại các số cho (sáu chữ số thập phân).

**19.** \(\displaystyle \lim_{x \to 3} \frac{x^2 - 3x}{x^2 - 9}\), với \(x = 3.1,\, 3.05,\, 3.01,\, 3.001,\, 3.0001,\, 2.9,\, 2.95,\, 2.99,\, 2.999,\, 2.9999\)

**20.** \(\displaystyle \lim_{x \to -3} \frac{x^2 + 3x}{x^2 - 9}\), với \(x = -2.5,\, -2.9,\, -2.95,\, -2.99,\, -2.999,\, -2.9999,\, -3.5,\, -3.1,\, -3.05,\, -3.01,\, -3.001,\, -3.0001\)

**21.** \(\displaystyle \lim_{t \to 0} \frac{e^{5t} - 1}{t}\), \(t = \pm 0.5,\, \pm 0.1,\, \pm 0.01,\, \pm 0.001,\, \pm 0.0001\)

**22.** \(\displaystyle \lim_{h \to 0} \frac{(2 + h)^5 - 32}{h}\), \(h = \pm 0.5,\, \pm 0.1,\, \pm 0.01,\, \pm 0.001,\, \pm 0.0001\)

**23–28.** Lập bảng ước lượng giới hạn; nếu có máy vẽ, xác nhận bằng đồ thị.

**23.** \(\displaystyle \lim_{x \to 4} \frac{\ln x - \ln 4}{x - 4}\)

**24.** \(\displaystyle \lim_{p \to 1} \frac{1 - p^{-9}}{1 - p^{-15}}\)

**25.** \(\displaystyle \lim_{\theta \to 0} \frac{\sin 3\theta}{\tan 2\theta}\)

**26.** \(\displaystyle \lim_{t \to 0} \frac{5^t - 1}{t}\)

**27.** \(\displaystyle \lim_{x \to 0^+} x^x\)

**28.** \(\displaystyle \lim_{x \to 0^+} x^2 \ln x\)

**29–40.** Xác định giới hạn vô cùng (nếu có).

**29.** \(\displaystyle \lim_{x \to 5^-} \frac{x + 1}{x - 5}\) **30.** \(\displaystyle \lim_{x \to 5^+} \frac{x + 1}{x - 5}\)

**31.** \(\displaystyle \lim_{x \to 1} \frac{x^2}{(x - 2)^2}\) **32.** \(\displaystyle \lim_{x \to 3^-} \frac{\sqrt{x}}{(x - 3)^5}\)

**33.** \(\displaystyle \lim_{x \to 1^+} \ln(\sqrt{x - 1})\) **34.** \(\displaystyle \lim_{x \to 0^+} \ln(\sin x)\)

**35.** \(\displaystyle \lim_{x \to (\pi/2)^-} (1 + x \sec x)\) **36.** \(\displaystyle \lim_{x \to \pi/2} x \cot x\)

**37.** \(\displaystyle \lim_{x \to 1} \frac{x^2 + 1}{x^2 - 2x + 1}\) **38.** \(\displaystyle \lim_{x \to 1} \frac{x^2 + 4x}{x^2 - 2x - 3}\)

**39.** \(\displaystyle \lim_{x \to 0} (\ln x^2 - x^{-2})\) **40.** \(\displaystyle \lim_{x \to 0^+} (x^2 - \ln x)\)
