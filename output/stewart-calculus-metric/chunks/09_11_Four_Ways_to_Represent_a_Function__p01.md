# 1.1 Bốn cách biểu diễn một hàm số (Four Ways to Represent a Function)

# CHƯƠNG 1    Hàm số và mô hình

Hàm số (Functions) xuất hiện khi một đại lượng phụ thuộc vào đại lượng khác. Xét bốn tình huống sau.

**A.** Diện tích \(A\) của một hình tròn phụ thuộc bán kính \(r\). Quy tắc nối \(r\) với \(A\) là \(A = \pi r^2\). Với mỗi số dương \(r\) có đúng một giá trị \(A\); ta nói \(A\) là hàm số của \(r\).

**B.** Dân số thế giới \(P\) phụ thuộc thời gian \(t\). Bảng 1 cho ước lượng \(P\) theo \(t\) ở một số năm — ví dụ \(P \approx 2{,}560{,}000{,}000\) khi \(t = 1950\). Mỗi \(t\) tương ứng một \(P\); \(P\) là hàm số của \(t\).

**C.** Chi phí \(C\) gửi thư phụ thuộc khối lượng \(w\). Không có công thức đơn giản nối \(w\) và \(C\), nhưng bưu điện có quy tắc xác định \(C\) khi biết \(w\).

**D.** Gia tốc dọc \(a\) của mặt đất (đo bằng máy địa chấn) trong động đất là hàm số của thời gian \(t\). *Hình 1* là đồ thị từ hoạt động địa chấn trong trận động đất Northridge (Los Angeles, 1994). Với mỗi \(t\), đồ thị cho một giá trị \(a\) tương ứng.

![Hình 1](../images/09_11_Four_Ways_to_Represent_a_Function/fig_1.png)

*Hình 1.*

Mỗi ví dụ mô tả một **quy tắc**: cho một số (ví dụ \(r\) trong A) thì gán một số khác (ví dụ \(A\)). Ta nói số thứ hai là **hàm số (function)** của số thứ nhất. Nếu \(f\) là quy tắc nối \(A\) với \(r\) trong A, ký hiệu hàm là \(A = f(r)\).

> **Định nghĩa.** Một **hàm số** \(f\) là quy tắc gán với mỗi phần tử \(x\) trong tập \(D\) đúng một phần tử, gọi là \(f(x)\), trong tập \(E\).

Thường \(D\), \(E\) là tập số thực. \(D\) là **miền xác định (domain)**; \(f(x)\) là **giá trị** của \(f\) tại \(x\) (“\(f\) của \(x\)”). **Miền giá trị (range)** là tập mọi giá trị \(f(x)\) khi \(x\) chạy trong \(D\).

*Bảng 1. Dân số thế giới*

| Năm | Dân số (triệu) |
| :--- | ---: |
| 1900 | 1650 |
| 1910 | 1750 |
| 1920 | 1860 |
| 1930 | 2070 |
| 1940 | 2300 |
| 1950 | 2560 |
| 1960 | 3040 |
| 1970 | 3710 |
| 1980 | 4450 |
| 1990 | 5280 |
| 2000 | 6080 |
| 2010 | 6870 |

Ký hiệu đại diện cho một số tùy ý trong miền xác định là **biến độc lập (independent variable)**; ký hiệu trong miền giá trị là **biến phụ thuộc (dependent variable)**. Trong A, \(r\) độc lập, \(A\) phụ thuộc.

Có thể hình dung hàm như một “máy” (*Hình 2*): nếu \(x \in D\), máy nhận \(x\) làm **đầu vào** và trả **đầu ra** \(f(x)\). Miền xác định là tập đầu vào, miền giá trị là tập đầu ra. Các hàm sẵn trong máy tính là ví dụ tốt.

![Hình 2](../images/09_11_Four_Ways_to_Represent_a_Function/fig_2.png)

*Hình 2.*

Cách khác là **sơ đồ mũi tên** (*Hình 3*): mỗi mũi tên nối phần tử \(D\) với phần tử \(E\), chỉ \(f(x)\) gắn với \(x\), \(f(a)\) gắn với \(a\), v.v.

![Hình 3](../images/09_11_Four_Ways_to_Represent_a_Function/fig_3.png)

*Hình 3.*

Thường hữu ích nhất là **đồ thị**. Nếu \(f\) có miền \(D\), đồ thị là tập các cặp có thứ tự \(\{(x, f(x)) \mid x \in D\}\) — các cặp vào–ra. Đồ thị là tập điểm \((x,y)\) trong mặt phẳng với \(y = f(x)\), \(x \in D\). Đồ thị cho “tiểu sử” hành vi của hàm: với điểm \((x,y)\) trên đồ thị, \(f(x)\) là độ cao của đồ thị trên \(x\) (*Hình 4*). Đồ thị cũng thể hiện miền trên trục \(x\) và miền giá trị trên trục \(y\) (*Hình 5*).

![Hình 4](../images/09_11_Four_Ways_to_Represent_a_Function/fig_4.png)

*Hình 4.*

![Hình 5](../images/09_11_Four_Ways_to_Represent_a_Function/fig_5.png)

*Hình 5.*

### VÍ DỤ 1

Đồ thị hàm \(f\) cho ở *Hình 6*.

![Hình 6](../images/09_11_Four_Ways_to_Represent_a_Function/fig_6.png)

*Hình 6.*

(a) Tìm \(f(1)\) và \(f(5)\).

(b) Miền xác định và miền giá trị của \(f\)?

**Lời giải.** (a) Điểm \((1,3)\) trên đồ thị nên \(f(1)=3\). Khi \(x=5\), đồ thị dưới trục \(x\) khoảng \(0{,}7\) đơn vị; ước lượng \(f(5) \approx -0{,}7\).

(b) \(f(x)\) xác định khi \(0 \le x \le 7\), miền xác định là khoảng đóng \([0,7]\). \(f\) nhận mọi giá trị từ \(-2\) đến \(4\), miền giá trị là \(\{y \mid -2 \le y \le 4\} = [-2,4]\).

Ghi chú khoảng xem Phụ lục A.

Trong giải tích, cách định nghĩa hàm phổ biến nhất là **phương trình đại số**. Ví dụ \(y = 2x + 1\) định nghĩa \(y\) là hàm của \(x\); ký hiệu hàm: \(f(x) = 2x + 1\).

### VÍ DỤ 2

Vẽ đồ thị và tìm miền xác định, miền giá trị.

(a) \(f(x) = 2x + 1\)

(b) \(t(x) = x^2\)

**Lời giải.** (a) \(y = 2x + 1\) là đường thẳng hệ số góc \(2\), tung độ gốc \(1\) (dạng \(y = mx + b\), Phụ lục B). Vẽ một phần đồ thị (*Hình 7*). Biểu thức xác định với mọi số thực; miền xác định là \(\mathbb{R}\), miền giá trị cũng \(\mathbb{R}\).

![Hình 7](../images/09_11_Four_Ways_to_Represent_a_Function/fig_7.png)

*Hình 7.*

(b) \(t(2)=4\), \(t(-1)=1\); nối các điểm được đồ thị (*Hình 8*), \(y = x^2\) — parabol (Phụ lục C). Miền xác định \(\mathbb{R}\). Miền giá trị là mọi \(x^2 \ge 0\); mọi \(y>0\) đều là bình phương nên miền giá trị \(\{y \mid y \ge 0\} = [0,\infty)\).

![Hình 8](../images/09_11_Four_Ways_to_Represent_a_Function/fig_8.png)

*Hình 8.*

### VÍ DỤ 3

\(f(x) = 2x^2 + 5x + 1\), \(h \ne 0\). Tính \(\dfrac{f(a+h)-f(a)}{h}\).

**Lời giải.** \(f(a+h) = 2(a+h)^2 + 5(a+h) + 1 = 2a^2 + 4ah + 2h^2 + 5a + 5h + 1\). Thay vào và rút gọn:

$$\frac{f(a+h)-f(a)}{h} = \frac{4ah + 2h^2 + 5h}{h} = 4a + 2h + 5$$

Biểu thức \(\dfrac{f(a+h)-f(a)}{h}\) gọi là **thương hiệu (difference quotient)**, hay gặp trong giải tích; ở Chương 2 nó là **tốc độ thay đổi trung bình (average rate of change)** của \(f(x)\) giữa \(x=a\) và \(x=a+h\).

### Bốn cách biểu diễn

Ta xét bốn cách biểu diễn một hàm:

- bằng **lời** (mô tả);
- bằng **số** (bảng giá trị);
- bằng **hình** (đồ thị);
- bằng **đại số** (công thức tường minh).

Nếu cùng một hàm có thể diễn tả bằng cả bốn cách, chuyển đổi giữa các cách thường giúp hiểu sâu hơn (Ví dụ 2: từ công thức đến đồ thị). Một số hàm tự nhiên hơn với một cách nhất định. Ta xem lại bốn tình huống đầu chương.

**A.** Diện tích hình tròn theo bán kính: công thức \(A = \pi r^2\) hoặc \(A(r)=\pi r^2\); có thể lập bảng hoặc vẽ đồ thị (nửa parabol). Bán kính dương nên miền xác định \((0,\infty)\), miền giá trị \((0,\infty)\).

**B.** Mô tả bằng lời: \(P(t)\) là dân số thế giới tại thời điểm \(t\); cho \(t=0\) là năm 1900. *Bảng 2* và đồ thị các điểm (scatter plot, *Hình 9*) là biểu diễn tiện. Công thức chính xác mọi \(t\) là không thể, nhưng có thể **xấp xỉ**; theo Mục 1.4:

![Hình 9](../images/09_11_Four_Ways_to_Represent_a_Function/fig_9.png)

*Hình 9.*

$$P(t) \approx f(t) = (1{,}43653 \times 10^9) \cdot (1{,}01395)^t$$

*Hình 10* cho thấy khớp khá tốt. \(f\) là **mô hình toán học (mathematical model)** cho tăng dân số — hàm có công thức xấp xỉ hành vi đã cho. Ý tưởng giải tích vẫn áp dụng được cho **bảng giá trị** kể cả khi không có công thức tường minh.

![Hình 10](../images/09_11_Four_Ways_to_Represent_a_Function/fig_10.png)

*Hình 10.*

**C.** \(C(w)\): chi phí gửi phong bì lớn khối lượng \(w\). Quy tắc USPS (2019): 1 USD đến 25 g, thêm 15 cent mỗi gram (hoặc phần gram) đến 350 g. **Bảng** thuận tiện nhất (*Bảng 3*, có thể vẽ đồ thị — Ví dụ 10).

**D.** Đồ thị *Hình 1* là biểu diễn tự nhiên nhất cho \(a(t)\). Có thể lập bảng hoặc công thức xấp xỉ, nhưng địa chất học cần biên độ và mẫu — thấy rõ trên đồ thị (tương tự điện tâm đồ, máy đo nói dối).

*Bảng 2. Dân số thế giới*

| \(t\) (năm kể từ 1900) | Dân số (triệu) |
| ---: | ---: |
| 0 | 1650 |
| 10 | 1750 |
| 20 | 1860 |
| 30 | 2070 |
| 40 | 2300 |
| 50 | 2560 |
| 60 | 3040 |
| 70 | 3710 |
| 80 | 4450 |
| 90 | 5280 |
| 100 | 6080 |
| 110 | 6870 |

Hàm cho bằng bảng gọi là **hàm bảng (tabular function)**.

*Bảng 3. Chi phí gửi thư*

| \(w\) (gam) | \(C(w)\) (USD) |
| :--- | ---: |
| \(0 < w < 25\) | 1,00 |
| \(25 < w < 50\) | 1,15 |
| \(50 < w < 75\) | 1,30 |
| \(75 < w < 100\) | 1,45 |
| \(100 < w < 125\) | 1,60 |
| \(\vdots\) | \(\vdots\) |

### VÍ DỤ 4

Bật vòi nước nóng nối bình chứa: nhiệt độ \(T\) phụ thuộc thời gian \(t\) kể từ khi mở vòi. Vẽ đồ thị sơ bộ \(T(t)\).

**Lời giải.** Ban đầu gần nhiệt độ phòng (nước trong ống). Khi nước nóng từ bình chảy ra, \(T\) tăng nhanh. Sau đó \(T\) ổn định ở nhiệt độ bình. Khi bình cạn, \(T\) giảm về nhiệt độ nguồn cấp. Đồ thị sơ bộ *Hình 11*.

![Hình 11](../images/09_11_Four_Ways_to_Represent_a_Function/fig_11.png)

*Hình 11.*

### VÍ DỤ 5

Thùng hình chữ nhật mở nắp, thể tích \(10\ \mathrm{m^{3}}\), chiều dài đáy gấp đôi chiều rộng. Vật liệu đáy 10 USD/m², thành 6 USD/m². Biểu diễn chi phí vật liệu theo chiều rộng \(w\).

**Lời giải.** Gọi \(w\), \(2w\) là rộng và dài đáy, \(h\) cao (*Hình 12*). Diện tích đáy \(2w^{2}\), chi phí đáy \(10(2w^{2})\). Hai mặt diện tích \(wh\), hai mặt \(2wh\), chi phí thành \(6(2wh + 4wh)\). Tổng:

![Hình 12](../images/09_11_Four_Ways_to_Represent_a_Function/fig_12.png)

*Hình 12.*

$$C = 10(2w^{2}) + 6(2wh + 4wh) = 20w^{2} + 36wh$$

Thể tích \(w(2w)h = 10\) nên \(h = \dfrac{5}{w^{2}}\). Thay vào:

$$C(w) = 20w^{2} + \frac{180}{w},\quad w > 0$$

### VÍ DỤ 6

Tìm miền xác định.

(a) \(f(x) = \sqrt{x+2}\)

(b) \(t(x) = \dfrac{x^2}{x^2-x}\)

**Lời giải.** (a) Căn bậc hai số thực chỉ xác định khi \(x+2 \ge 0\), tức \(x \ge -2\): miền \([-2,\infty)\).

(b) \(t(x) = \dfrac{x}{x-1}\) (\(x \ne 0\)). Không xác định khi \(x=0\) hoặc \(x=1\). Miền: \((-\infty,0) \cup (0,1) \cup (1,\infty)\).

### Quy tắc nào định nghĩa hàm?

Không phải mọi phương trình đều định nghĩa hàm. \(y = x^{2}\) cho **đúng một** \(y\) với mỗi \(x\). Nhưng \(y^{2} = x\): \(x=4\) cho \(y=2\) và \(y=-2\) — không phải hàm. Bảng 3 định nghĩa \(C(w)\) (mỗi \(w\) một chi phí); *Bảng 4* không định nghĩa \(y\) theo \(x\) vì \(x=5\) cho \(y=7\) và \(y=8\).

*Bảng 4*

| \(x\) | 2 | 4 | 5 | 5 | 6 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| \(y\) | 3 | 6 | 7 | 8 | 9 |

**Thử nghiệm đường thẳng đứng (Vertical Line Test).** Đường cong trong mặt phẳng \(xy\) là đồ thị hàm theo \(x\) **khi và chỉ khi** không có đường thẳng đứng cắt đường cong quá một lần (*Hình 13*).

![Hình 13](../images/09_11_Four_Ways_to_Represent_a_Function/fig_13.png)

*Hình 13.*

Ví dụ parabol \(x = y^{2} + 2\) (*Hình 14a*) không là đồ thị hàm theo \(x\). Từ \(x = y^{2} + 2\) có \(y = \pm\sqrt{x-2}\); nửa trên là \(f(x)=\sqrt{x-2}\), nửa dưới \(t(x)=-\sqrt{x-2}\) (*Hình 14b,c*). Đổi vai trò \(x,y\): \(x = h(y) = y^{2} + 2\) định nghĩa \(x\) là hàm của \(y\).

### Hàm từng khúc (Piecewise defined functions)

**Ví dụ 7.**
$$
f(x) = \begin{cases}
1 - x & \text{nếu } x \le 1 \\
x^{2} & \text{nếu } x > 1
\end{cases}
$$
Tính \(f(-2)\), \(f(1)\), \(f(0)\) và vẽ đồ thị.

**Lời giải.** \(f(-2)=1-(-2)=3\); \(f(1)=1-1=0\); \(f(0)=0^{2}=0\). Với \(x \le 1\) theo \(y=1-x\); với \(x>1\) theo \(y=x^{2}\) (*Hình 15*). Chấm đặc: \((1,0)\) thuộc đồ thị.

![Hình 15](../images/09_11_Four_Ways_to_Represent_a_Function/fig_15.png)

*Hình 15.*

**Ví dụ 8.** \(f(x)=|x|\). \(|x| = x\) nếu \(x\ge 0\), \(|x|=-x\) nếu \(x<0\) (*Hình 16*).

![Hình 16](../images/09_11_Four_Ways_to_Represent_a_Function/fig_16.png)

*Hình 16.*

**Ví dụ 9.** Từ *Hình 17*, trên \([0,1]\): \(f(x)=x\); trên \((1,2]\): \(f(x)=2-x\); với \(x>2\): \(f(x)=0\).

![Hình 17](../images/09_11_Four_Ways_to_Represent_a_Function/fig_17.png)

*Hình 17.*

**Ví dụ 10.** Chi phí bưu chính (Ví dụ C), từ *Bảng 3*:

$$
C(w) = \begin{cases}
1{,}00 & 0 < w < 25 \\
1{,}15 & 25 < w < 50 \\
1{,}30 & 50 < w < 75 \\
1{,}45 & 75 < w < 100 \\
\vdots & \vdots
\end{cases}
$$

Đồ thị *Hình 18*.

![Hình 18](../images/09_11_Four_Ways_to_Represent_a_Function/fig_18.png)

*Hình 18.*
