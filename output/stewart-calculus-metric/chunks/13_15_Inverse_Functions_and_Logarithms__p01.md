# 1.5 Hàm nghịch đảo và logarit (Inverse Functions and Logarithms)

# CHƯƠNG 1    Hàm số và mô hình

## Hàm nghịch đảo (Inverse Functions)

Bảng 1 cho dữ liệu thí nghiệm: nhà sinh học nuôi cấy vi khuẩn với 100 vi khuẩn trong môi trường dinh dưỡng hạn chế; quy mô quần thể được ghi theo từng giờ. Số vi khuẩn \(N\) là hàm số của thời gian \(t\): \(N = f(t)\). Giả sử nhà sinh học đổi góc nhìn và quan tâm đến **thời gian** cần để quần thể đạt các mức khác nhau — tức coi \(t\) là hàm số của \(N\). Hàm này gọi là **hàm nghịch đảo (inverse function)** của \(f\), ký hiệu \(f^{-1}\), đọc là “\(f\) nghịch đảo”. Ở đây \(t = f^{-1}(N)\) là thời gian để mức quần thể đạt \(N\). Các giá trị \(f^{-1}\) có thể đọc Bảng 1 từ phải sang trái hoặc tra Bảng 2. Ví dụ \(f^{-1}(550) = 6\) vì \(f(6) = 550\).

*Bảng 1. \(N\) là hàm số của \(t\)*

| \(t\) (giờ) | \(N = f(t)\) — quần thể tại thời điểm \(t\) |
| :---: | ---: |
| 0 | 100 |
| 1 | 112 |
| 2 | 125 |
| 3 | 141 |
| 4 | 159 |
| 5 | 180 |
| 6 | 550 |
| 7 | 229 |
| 8 | 259 |
| 9 | 293 |
| 10 | 331 |
| 11 | 375 |
| 12 | 425 |
| 13 | 482 |
| 14 | 547 |
| 15 | 621 |
| 16 | 705 |
| 17 | 800 |
| 18 | 908 |
| 19 | 1030 |
| 20 | 1167 |
| 21 | 1327 |
| 22 | 1504 |
| 23 | 1702 |
| 24 | 1927 |

*Bảng 2. \(t\) là hàm số của \(N\)*

| \(N\) | \(t = f^{-1}(N)\) — thời gian để đạt \(N\) vi khuẩn |
| :---: | :---: |
| 100 | 0 |
| 112 | 1 |
| … | … |
| 550 | 6 |
| … | … |

(Khi in sách gốc, Bảng 2 là hoán vị đầy đủ của Bảng 1; ví dụ \(f^{-1}(550)=6\) khi \(f(6)=550\).)

Không phải mọi hàm đều có hàm nghịch đảo. So sánh \(f\) và \(t\) với sơ đồ mũi tên ở *Hình 1*: \(f\) không nhận cùng một giá trị hai lần (hai đầu vào khác nhau trong \(A\) cho hai đầu ra khác nhau), còn \(t\) có nhận cùng giá trị (cả \(2\) và \(3\) đều ra \(4\)). Ký hiệu: \(t(2) = t(3)\) nhưng \(f(x_1) \neq f(x_2)\) khi \(x_1 \neq x_2\). Hàm có tính chất như \(f\) gọi là hàm **một-một (one-to-one)**.

![Hình 1](../images/13_15_Inverse_Functions_and_Logarithms/fig_1.png)

*Hình 1.*

Nếu một đường ngang cắt đồ thị của \(f\) hơn một điểm thì từ *Hình 2* có \(x_1\), \(x_2\) sao cho \(f(x_1) = f(x_2)\), tức \(f\) không một-một. Vì vậy ta có **cách hình học** để kiểm tra một-một.

![Hình 2](../images/13_15_Inverse_Functions_and_Logarithms/fig_2.png)

*Hình 2.*

> **Kiểm tra đường ngang (Horizontal Line Test).** Hàm là một-một khi và chỉ khi không có đường ngang nào cắt đồ thị của nó quá một lần.

Theo ngôn ngữ đầu vào–đầu ra, Định nghĩa 1 nói \(f\) một-một khi mỗi đầu ra tương ứng đúng một đầu vào.

> **Định nghĩa 1.** Hàm \(f\) gọi là **một-một** nếu không nhận cùng một giá trị hai lần; tức \(f(x_1) \neq f(x_2)\) khi \(x_1 \neq x_2\).

### VÍ DỤ 1

Hàm \(f(x) = x^3\) có một-một không?

**Lời giải 1.** Nếu \(x_1 \neq x_2\) thì \(x_1^3 \neq x_2^3\) (hai số khác nhau không có cùng lập phương). Theo Định nghĩa 1, \(f(x)=x^3\) là một-một.

**Lời giải 2.** Từ *Hình 3*, không đường ngang nào cắt đồ thị \(f(x)=x^3\) quá một lần. Theo Kiểm tra đường ngang, \(f\) một-một. ■

![Hình 3](../images/13_15_Inverse_Functions_and_Logarithms/fig_3.png)

*Hình 3.*

### VÍ DỤ 2

Hàm \(t(x) = x^2\) có một-một không?

**Lời giải 1.** Không, vì ví dụ \(t(1)=1=t(-1)\) nên \(1\) và \(-1\) cùng đầu ra.

**Lời giải 2.** Từ *Hình 4* có đường ngang cắt đồ thị \(t\) quá một lần. Theo Kiểm tra đường ngang, \(t\) không một-một. ■

![Hình 4](../images/13_15_Inverse_Functions_and_Logarithms/fig_4.png)

*Hình 4.*

Hàm một-một quan trọng vì đúng những hàm đó có hàm nghịch đảo theo định nghĩa sau.

> **Định nghĩa 2.** Cho \(f\) một-một, miền xác định \(A\), miền giá trị \(B\). Hàm nghịch đảo \(f^{-1}\) có miền xác định \(B\), miền giá trị \(A\), được định nghĩa bởi
> $$f^{-1}(y) = x \quad \Leftrightarrow \quad f(x) = y$$
> với mọi \(y \in B\).

Định nghĩa này nói: nếu \(f\) ánh \(x\) vào \(y\) thì \(f^{-1}\) ánh \(y\) trở lại \(x\). (Nếu \(f\) không một-một thì \(f^{-1}\) không được xác định duy nhất.) Sơ đồ mũi tên *Hình 5* cho thấy \(f^{-1}\) “đảo” tác dụng của \(f\). Lưu ý:

![Hình 5](../images/13_15_Inverse_Functions_and_Logarithms/fig_5.png)

*Hình 5.*

- miền xác định của \(f^{-1}\) = miền giá trị của \(f\)
- miền giá trị của \(f^{-1}\) = miền xác định của \(f\)

Ví dụ, hàm nghịch đảo của \(f(x)=x^3\) là \(f^{-1}(x)=\sqrt[3]{x}\) vì nếu \(y=x^3\) thì \(f^{-1}(y)=f^{-1}(x^3)=\sqrt[3]{x^3}=x\).

> **CẢNH BÁO.** Đừng nhầm chỉ số \(^{-1}\) trong \(f^{-1}\) với lũy thừa. \(f^{-1}(x)\) **không** có nghĩa là \([f(x)]^{-1}\). Nghịch đảo đại số \(\dfrac{1}{f(x)}\) có thể viết \((f(x))^{-1}\).

### VÍ DỤ 3

Nếu \(f\) một-một và \(f(1)=5\), \(f(3)=7\), \(f(8)=-10\), tìm \(f^{-1}(7)\), \(f^{-1}(5)\), \(f^{-1}(-10)\).

**Lời giải.** Theo định nghĩa \(f^{-1}\):

- \(f^{-1}(7)=3\) vì \(f(3)=7\)
- \(f^{-1}(5)=1\) vì \(f(1)=5\)
- \(f^{-1}(-10)=8\) vì \(f(8)=-10\)

*Hình 6* minh họa \(f^{-1}\) đảo vai trò đầu vào–đầu ra. ■

![Hình 6](../images/13_15_Inverse_Functions_and_Logarithms/fig_6.png)

*Hình 6.*

Ký tự \(x\) thường là biến độc lập; khi tập trung vào \(f^{-1}\) hơn \(f\), ta thường đổi vai \(x\), \(y\) trong Định nghĩa 2:

$$f^{-1}(x) = y \quad \Leftrightarrow \quad f(y) = x$$

Thế \(y\) vào Định nghĩa 2 và \(x\) vào (3), ta có **các đẳng thức hủy (cancellation equations)**:

$$f^{-1}(f(x)) = x \quad \text{với mọi } x \in A$$
$$f(f^{-1}(x)) = x \quad \text{với mọi } x \in B$$

Đẳng thức hủy thứ nhất: bắt đầu từ \(x\), áp \(f\) rồi \(f^{-1}\) ta trở lại \(x\) (*Hình 7*). \(f^{-1}\) “hoàn tác” \(f\). Đẳng thức thứ hai: \(f\) hoàn tác \(f^{-1}\).

![Hình 7](../images/13_15_Inverse_Functions_and_Logarithms/fig_7.png)

*Hình 7.*

Ví dụ \(f(x)=x^3\), \(f^{-1}(x)=\sqrt[3]{x}\):

$$f^{-1}(f(x)) = \sqrt[3]{x^3} = x, \qquad f(f^{-1}(x)) = (\sqrt[3]{x})^3 = x$$

— hàm lập phương và căn bậc ba hủy lẫn nhau khi áp liên tiếp.

**Cách tìm hàm nghịch đảo.** Nếu \(y=f(x)\) và giải được phương trình này theo \(x\) theo \(y\), theo Định nghĩa 2 ta có \(x=f^{-1}(y)\). Muốn biến độc lập là \(x\), hoán \(x\) và \(y\) được \(y=f^{-1}(x)\).

> **Cách tìm hàm nghịch đảo của hàm một-một \(f\)**
>
> **BƯỚC 1.** Viết \(y=f(x)\).
>
> **BƯỚC 2.** Giải phương trình theo \(x\) theo \(y\) (nếu được).
>
> **BƯỚC 3.** Để viết \(f^{-1}\) theo \(x\), hoán \(x\) và \(y\). Kết quả là \(y=f^{-1}(x)\).

### VÍ DỤ 4

Tìm hàm nghịch đảo của \(f(x)=x^3+2\).

**Lời giải.** Viết \(y=x^3+2\). Giải theo \(x\): \(x^3=y-2\), \(x=\sqrt[3]{y-2}\). Hoán \(x\), \(y\): \(y=\sqrt[3]{x-2}\). Vậy

$$f^{-1}(x)=\sqrt[3]{x-2}.$$

Trong Ví dụ 4, \(f^{-1}\) đảo tác dụng \(f\): \(f\) là “lập phương rồi cộng 2”; \(f^{-1}\) là “trừ 2 rồi lấy căn bậc ba”. ■

Hoán \(x\), \(y\) cũng cho cách vẽ đồ thị \(f^{-1}\) từ đồ thị \(f\). Vì \(f(a)=b\) khi và chỉ khi \(f^{-1}(b)=a\), điểm \((a,b)\) thuộc đồ thị \(f\) khi và chỉ khi \((b,a)\) thuộc đồ thị \(f^{-1}\) — lấy đối xứng qua đường \(y=x\) (*Hình 8*).

![Hình 8](../images/13_15_Inverse_Functions_and_Logarithms/fig_8.png)

*Hình 8.*

> Đồ thị \(f^{-1}\) thu được bằng cách phản xạ đồ thị \(f\) qua đường \(y=x\) (*Hình 9*).

![Hình 9](../images/13_15_Inverse_Functions_and_Logarithms/fig_9.png)

*Hình 9.*

### VÍ DỤ 5

Vẽ \(f(x)=\sqrt{1-2x}\) và hàm nghịch đảo trên cùng hệ trục.

**Lời giải.** Vẽ \(y=\sqrt{1-2x}\) (nửa trên parabol \(y^2=1-2x\), hay \(x=-2y^2+1\)), phản xạ qua \(y=x\) để có \(f^{-1}\) (*Hình 10*). Kiểm tra: \(f^{-1}(x)=-2x^2+1\), \(x>0\) — nửa phải parabol \(y=-2x^2+1\), hợp lý trên hình. ■

![Hình 10](../images/13_15_Inverse_Functions_and_Logarithms/fig_10.png)

*Hình 10.*

## Hàm logarit (Logarithmic Functions)

Nếu \(b>0\) và \(b\neq 1\), hàm mũ \(f(x)=b^x\) tăng hoặc giảm nên một-một theo Kiểm tra đường ngang. Vì vậy có hàm nghịch đảo \(f^{-1}\), gọi là **hàm logarit (logarithm)** cơ số \(b\), ký hiệu \(\log_b\). Theo (3):

$$f^{-1}(x)=y \quad \Leftrightarrow \quad f(y)=x$$

tức

$$\log_b x = y \quad \Leftrightarrow \quad b^y = x.$$

Với \(x>0\), \(\log_b x\) là **số mũ** mà phải nâng \(b\) lên để được \(x\). Ví dụ \(\log_{10}0{,}001=-3\) vì \(10^{-3}=0{,}001\).

Các đẳng thức hủy (4) với \(f(x)=b^x\), \(f^{-1}(x)=\log_b x\):

$$\log_b(b^x)=x \quad \forall x \in \mathbb{R}, \qquad b^{\log_b x}=x \quad \forall x>0.$$

Hàm \(\log_b\) có miền xác định \((0,\infty)\), miền giá trị \(\mathbb{R}\). Đồ thị là phản xạ \(y=b^x\) qua \(y=x\). *Hình 11* minh họa \(b>1\). Với \(x>0\), \(b^x\) tăng rất nhanh nên \(\log_b x\) tăng rất chậm khi \(x>1\). *Hình 12* cho các \(\log_b x\) với \(b>1\). Vì \(\log_b 1=0\), mọi đồ thị logarit đều qua \((1,0)\).

![Hình 11](../images/13_15_Inverse_Functions_and_Logarithms/fig_11.png)

*Hình 11.*

![Hình 12](../images/13_15_Inverse_Functions_and_Logarithms/fig_12.png)

*Hình 12.*

Các tính chất logarit suy từ hàm mũ (Mục 1.4):

> **Quy tắc logarit (Laws of Logarithms).** Nếu \(x\), \(y\) dương thì
>
> 1. \(\log_b(xy)=\log_b x + \log_b y\)
> 2. \(\log_b\!\left(\dfrac{x}{y}\right)=\log_b x - \log_b y\)
> 3. \(\log_b(x^r)=r\log_b x\) (\(r\) thực)

### VÍ DỤ 6

Dùng quy tắc logarit tính \(\log_2 80 - \log_2 5\).

**Lời giải.** Theo quy tắc 2: \(\log_2 80 - \log_2 5 = \log_2(16)=4\) vì \(2^4=16\). ■

## Logarit tự nhiên (Natural Logarithms)

Trong các cơ số \(b\), ở Chương 3 ta thấy \(e\) tiện nhất (Mục 1.4). Logarit cơ số \(e\) gọi là **logarit tự nhiên (natural logarithm)**, ký hiệu đặc biệt: \(\ln x\) thay cho \(\log_e x\). Đặt \(b=e\) và thay trong (6), (7):

$$\ln x = y \quad \Leftrightarrow \quad e^y = x$$
$$\ln(e^x)=x,\; x\in\mathbb{R}; \qquad e^{\ln x}=x,\; x>0.$$

Đặc biệt \(x=1\) cho \(\ln e = 1\). Kết hợp tính chất 9 với quy tắc 3:

$$x^r = e^{\ln(x^r)} = e^{r\ln x}, \quad x>0.$$

Lũy thừa của \(x\) viết được dạng mũ tương đương — hữu ích ở các chương sau.

### VÍ DỤ 7

Tìm \(x\) nếu \(\ln x = 5\).

**Lời giải 1.** Từ (8): \(\ln x=5\) nghĩa là \(e^5=x\), vậy \(x=e^5\).

**Lời giải 2.** Lấy mũ \(e\) hai vế: \(e^{\ln x}=e^5\); vì \(e^{\ln x}=x\) nên \(x=e^5\). ■

**Ký hiệu logarit.** Sách giải tích và máy tính thường dùng \(\ln x\) cho logarit tự nhiên, \(\log x\) cho **logarit thập phân (common logarithm)** \(\log_{10}x\). Tài liệu toán cao cấp và nhiều ngôn ngữ lập trình dùng \(\log x\) cho logarit tự nhiên.

### VÍ DỤ 8

Giải \(e^{5-3x}=10\).

**Lời giải.** Lấy \(\ln\) hai vế, dùng (9):

$$\ln(e^{5-3x})=\ln 10 \Rightarrow 5-3x=\ln 10 \Rightarrow x=\tfrac{1}{3}(5-\ln 10).$$

Máy tính: \(x \approx 0{,}8991\) (bốn chữ số thập phân). ■

Quy tắc logarit cho phép **khai triển** logarit của tích, thương thành tổng, hiệu và **gộp** tổng, hiệu thành một logarit — minh họa Ví dụ 9 và 10.

### VÍ DỤ 9

Khai triển \(\ln\dfrac{x^2\sqrt{x^2+2}}{3x+1}\).

**Lời giải.**

$$\ln\frac{x^2\sqrt{x^2+2}}{3x+1}
= \ln x^2 + \ln\sqrt{x^2+2} - \ln(3x+1)
= 2\ln x + \tfrac{1}{2}\ln(x^2+2) - \ln(3x+1). \quad ■$$

### VÍ DỤ 10

Viết \(\ln a + \tfrac{1}{2}\ln b\) thành một logarit.

**Lời giải.**

$$\ln a + \tfrac{1}{2}\ln b = \ln a + \ln(b^{1/2}) = \ln(a\sqrt{b}). \quad ■$$

> **Công thức đổi cơ số (Change of Base Formula, (11)).** Với \(b>0\), \(b\neq 1\):
> $$\log_b x = \frac{\ln x}{\ln b}.$$

*Chứng minh.* Đặt \(y=\log_b x\), từ (6) có \(b^y=x\). Lấy \(\ln\) hai vế: \(y\ln b = \ln x\), suy ra \(y=\dfrac{\ln x}{\ln b}\). ■

Công thức (11) cho phép máy tính tính logarit bất kỳ cơ số (Ví dụ 11) và vẽ đồ thị \(\log_b x\) (Bài tập 49, 50).

### VÍ DỤ 11

Tính \(\log_8 5\) chính xác đến sáu chữ số thập phân.

**Lời giải.** \(\log_8 5 = \dfrac{\ln 5}{\ln 8} \approx 0{,}773976\). ■

## Đồ thị và tăng trưởng của \(\ln x\)

Đồ thị \(y=e^x\) và nghịch đảo \(\ln x\) ở *Hình 13*. Giống mọi logarit cơ số \(>1\), \(\ln\) tăng trên \((0,\infty)\); trục \(y\) là **tiệm cận đứng (vertical asymptote)** (\(\ln x \to -\infty\) khi \(x\to 0^+\)).

![Hình 13](../images/13_15_Inverse_Functions_and_Logarithms/fig_13.png)

*Hình 13.*

### VÍ DỤ 12

Vẽ \(y=\ln(x-2)-1\).

**Lời giải.** Bắt đầu từ \(y=\ln x\) (*Hình 13*), dịch 2 đơn vị phải được \(y=\ln(x-2)\), rồi dịch xuống 1 đơn vị (*Hình 14*). ■

![Hình 14](../images/13_15_Inverse_Functions_and_Logarithms/fig_14.png)

*Hình 14.*

Dù \(\ln x\) tăng, khi \(x>1\) nó tăng **rất chậm** — chậm hơn mọi lũy thừa dương của \(x\). Vẽ \(y=\ln x\) và \(y=x^{1/2}=\sqrt{x}\) (*Hình 15*, *Hình 16*): ban đầu tăng tương đương, sau đó \(\sqrt{x}\) vượt xa.

![Hình 15](../images/13_15_Inverse_Functions_and_Logarithms/fig_15.png)

*Hình 15.*

![Hình 16](../images/13_15_Inverse_Functions_and_Logarithms/fig_16.png)

*Hình 16.*

## Hàm lượng giác nghịch đảo (Inverse Trigonometric Functions)

Hàm lượng giác không một-một nên không có nghịch đảo trực tiếp. Ta **hạn chế miền xác định** để chúng thành một-một.

Từ *Hình 17*, \(y=\sin x\) không một-một (Kiểm tra đường ngang). Hạn chế miền đến \(\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]\) thì một-một và đạt hết miền giá trị (*Hình 18*). Hàm nghịch đảo ký hiệu \(\sin^{-1}\) hoặc \(\arcsin\) — **hàm arc sin**.

![Hình 17](../images/13_15_Inverse_Functions_and_Logarithms/fig_17.png)

*Hình 17.*

![Hình 18](../images/13_15_Inverse_Functions_and_Logarithms/fig_18.png)

*Hình 18.*

Vì \(f^{-1}(x)=y \Leftrightarrow f(y)=x\):

$$\sin^{-1}x = y \quad \Leftrightarrow \quad \sin y = x, \quad -\tfrac{\pi}{2}<y<\tfrac{\pi}{2}.$$

Với \(-1<x<1\), \(\sin^{-1}x\) là số giữa \(-\dfrac{\pi}{2}\) và \(\dfrac{\pi}{2}\) có sin bằng \(x\).

### VÍ DỤ 13

(a) Tính \(\sin^{-1}\!\left(\tfrac{1}{2}\right)\). (b) Tính \(\tan(\arcsin\tfrac{1}{3})\).

**Lời giải.** (a) \(\sin^{-1}\!\left(\tfrac{1}{2}\right)=\dfrac{\pi}{6}\) vì \(\sin\dfrac{\pi}{6}=\tfrac{1}{2}\) và \(\dfrac{\pi}{6}\in\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)\).

(b) Đặt \(\theta=\arcsin\tfrac{1}{3}\), \(\sin\theta=\tfrac{1}{3}\). Vẽ tam giác vuông (*Hình 19*), cạnh còn lại \(\sqrt{1-\tfrac{1}{9}}=\dfrac{2\sqrt{2}}{3}\), nên \(\tan(\arcsin\tfrac{1}{3})=\tan\theta=\dfrac{2\sqrt{2}}{1}\) (tùy hướng góc). ■

![Hình 19](../images/13_15_Inverse_Functions_and_Logarithms/fig_19.png)

*Hình 19.*

Đẳng thức hủy:

$$\sin^{-1}(\sin x)=x,\quad -\tfrac{\pi}{2}\le x\le\tfrac{\pi}{2}; \qquad \sin(\sin^{-1}x)=x,\quad -1\le x\le 1.$$

\(\sin^{-1}\) (hay \(\arcsin\)) có miền \([-1,1]\), miền giá trị \(\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]\); đồ thị phản xạ hàm sin hạn chế qua \(y=x\) (*Hình 20*).

![Hình 20](../images/13_15_Inverse_Functions_and_Logarithms/fig_20.png)

*Hình 20.*

Hàm **arc cos** xử lý tương tự: \(\cos x\) hạn chế \(0\le x\le\pi\) là một-một (*Hình 21*), nghịch đảo \(\cos^{-1}\) hoặc \(\arccos\):

![Hình 21](../images/13_15_Inverse_Functions_and_Logarithms/fig_21.png)

*Hình 21.*

$$\cos^{-1}x = y \quad \Leftrightarrow \quad \cos y = x,\quad 0\le y\le\pi.$$

Hủy: \(\cos^{-1}(\cos x)=x\), \(0\le x\le\pi\); \(\cos(\cos^{-1}x)=x\), \(-1\le x\le 1\). \(\cos^{-1}\) có miền \([-1,1]\), miền giá trị \([0,\pi]\) (*Hình 22*).

![Hình 22](../images/13_15_Inverse_Functions_and_Logarithms/fig_22.png)

*Hình 22.*

Hàm **tangens** một-một trên \(\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)\). **Arc tangens** \(\tan^{-1}\) hoặc \(\arctan\):

$$\tan^{-1}x = y \quad \Leftrightarrow \quad \tan y = x,\quad -\tfrac{\pi}{2}<y<\tfrac{\pi}{2}.$$

### VÍ DỤ 14

Rút gọn \(\cos(\tan^{-1}x)\).

**Lời giải 1.** Đặt \(y=\tan^{-1}x\), \(\tan y=x\), \(-\dfrac{\pi}{2}<y<\dfrac{\pi}{2}\). Dùng \(\sec^2 y=1+\tan^2 y=1+x^2\), \(\sec y=\sqrt{1+x^2}\) (\(\sec y>0\) trên khoảng), nên \(\cos(\tan^{-1}x)=\cos y=\dfrac{1}{\sec y}=\dfrac{1}{\sqrt{1+x^2}}\).

**Lời giải 2.** Tam giác *Hình 24* cho cùng kết quả. ■

![Hình 24](../images/13_15_Inverse_Functions_and_Logarithms/fig_24.png)

*Hình 24.*

\(\tan^{-1}\) (\(\arctan\)) có miền \(\mathbb{R}\), miền giá trị \(\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)\) (*Hình 25*).

![Hình 25](../images/13_15_Inverse_Functions_and_Logarithms/fig_25.png)

*Hình 25.*

Đường \(x=\pm\dfrac{\pi}{2}\) là tiệm cận đứng của \(\tan\); phản xạ qua \(y=x\) cho \(y=\dfrac{\pi}{2}\), \(y=-\dfrac{\pi}{2}\) là **tiệm cận ngang (horizontal asymptotes)** của \(\tan^{-1}\).

Các hàm lượng giác nghịch đảo còn lại ít dùng hơn, tóm tắt (12):

- \(y=\csc^{-1}x\) (\(|x|>1\)) \(\Leftrightarrow\) \(\csc y=x\), \(y\in\left[0,\dfrac{\pi}{2}\right)\cup\left(\pi,\dfrac{3\pi}{2}\right]\)
- \(y=\sec^{-1}x\) (\(|x|>1\)) \(\Leftrightarrow\) \(\sec y=x\), \(y\in\left[0,\dfrac{\pi}{2}\right)\cup\left(\pi,\dfrac{3\pi}{2}\right)\)
- \(y=\cot^{-1}x\) (\(x\in\mathbb{R}\)) \(\Leftrightarrow\) \(\cot y=x\), \(y\in(0,\pi)\)

Khoảng \(y\) cho \(\csc^{-1}\), \(\sec^{-1}\) không thống nhất trong mọi sách (*Hình 26*).

![Hình 26](../images/13_15_Inverse_Functions_and_Logarithms/fig_26.png)

*Hình 26.*

---

## 1.5 Bài tập

1. (a) Hàm một-một là gì?

   (b) Nhìn đồ thị, làm sao biết hàm có một-một?

2. (a) Cho \(f\) một-một, miền \(A\), miền giá trị \(B\). Hàm nghịch đảo \(f^{-1}\) định nghĩa thế nào? Miền xác định và miền giá trị của \(f^{-1}\)?

   (b) Cho công thức \(f\), cách tìm \(f^{-1}\)?

   (c) Cho đồ thị \(f\), cách tìm đồ thị \(f^{-1}\)?

**3–16** Cho bảng, đồ thị, công thức hoặc mô tả — xác định có một-một không.

3. \(f(x)\): 1.5, 2.0, 3.6, 5.3, 2.8, 2.0

4. \(f(x)\): 1.0, 1.9, 2.8, 3.5, 3.1, 2.9

5–8. (Đồ thị trong sách.)

9. \(f(x)=2x^2-3\)

10. \(f(x)=x^4-16\)

11. \(r(t)=t^3+4\)

12. \(t(x)=\sqrt[3]{x}\)

13. \(t(x)=\tfrac{1}{2}\sin x\)

14. \(f(x)=x^4-1\), \(0\le x\le 10\)

15. \(f(t)\) là độ cao bóng đá \(t\) giây sau khi phát bóng.

16. \(f(t)\) là chiều cao của bạn ở tuổi \(t\).

17. Giả sử \(f\) một-một. (a) Nếu \(f(6)=17\), \(f^{-1}(17)\)? (b) Nếu \(f^{-1}(3)=2\), \(f(2)\)?

18. \(f(x)=x^5+x^3+x\) — tìm \(f^{-1}(3)\) và \(f(f^{-1}(2))\).

19. \(t(x)=3+x+e^x\) — tìm \(t^{-1}(4)\).

20. Cho đồ thị \(f\). (a) Vì sao \(f\) một-một? (b) Miền xác định, miền giá trị của \(f^{-1}\)? (c) \(f^{-1}(2)\)? (d) Ước lượng \(f^{-1}(0)\).

21. \(C=\dfrac{5}{9}(F-32)\), \(F\ge -459.67\), biểu diễn nhiệt độ Celsius theo Fahrenheit. Tìm công thức hàm nghịch đảo và diễn giải. Miền xác định của hàm nghịch đảo?
