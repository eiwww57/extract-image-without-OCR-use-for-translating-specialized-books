# 1.2 Mô hình toán học: Danh mục các hàm số cơ bản (Mathematical Models: A Catalog of Essential Functions)

$$\sin(x + 2\pi) = \sin x, \qquad \cos(x + 2\pi) = \cos x$$

Tính tuần hoàn khiến chúng thích hợp mô hình hiện tượng lặp lại như thủy triều, lò xo dao động và sóng âm. Ví dụ Ví dụ 1.3.4 cho mô hình số giờ có ánh sáng ban ngày ở Philadelphia sau \(t\) ngày kể từ 1 tháng 1:

$$L(t) = 12 + 2{,}8 \sin\!\left(\frac{2\pi}{365}(t - 80)\right)$$

Các Trang tra cứu nằm ở đầu và cuối sách.

---

**MỤC 1.2** Mô hình toán học: Danh mục các hàm số cơ bản

### VÍ DỤ 5

Tìm miền xác định của \(f(x) = \dfrac{1}{1 - 2\cos x}\).

**Lời giải.** Hàm xác định với mọi \(x\) trừ khi mẫu bằng 0. Điều kiện \(1 - 2\cos x = 0\) tương đương \(\cos x = \dfrac{1}{2}\), tức \(x = \dfrac{\pi}{3} + 2\pi n\) hoặc \(x = \dfrac{5\pi}{3} + 2\pi n\) với \(n \in \mathbb{Z}\) (vì hàm cos có chu kỳ \(2\pi\)). Miền xác định là tập mọi số thực trừ các điểm trên.

Hàm **tang (tangent)** liên hệ sin và cos: \(\tan x = \sin x / \cos x\); đồ thị *Hình 20*. Không xác định khi \(\cos x = 0\), tức \(x = \pi/2 + n\pi\), \(n \in \mathbb{Z}\). Miền giá trị là \((-\infty, \infty)\). Tang có chu kỳ \(\pi\): \(\tan(x + \pi) = \tan x\) với mọi \(x\).

![Hình 20](../images/10_12_Mathematical_Models_A_Catalog_of_Essential_Fu/fig_20.png)

*Hình 20.*

Ba hàm lượng giác còn lại (cosec, sec, cot) là mặt định của sin, cos, tan; đồ thị ở Phụ lục D.

---

### Hàm mũ (Exponential Functions)

**Hàm mũ (exponential function)** có dạng \(f(x) = b^x\) với cơ số \(b > 0\). Đồ thị \(y = 2^x\) và \(y = (0{,}5)^x\) ở *Hình 21*. Cả hai: miền xác định \((-\infty, \infty)\), miền giá trị \((0, \infty)\). Hàm mũ được nghiên cứu chi tiết ở Mục 1.4, hữu ích mô hình nhiều hiện tượng — dân số tăng (nếu \(b > 1\)) hoặc giảm (nếu \(b < 1\)).

![Hình 21](../images/10_12_Mathematical_Models_A_Catalog_of_Essential_Fu/fig_21.png)

*Hình 21.*

### Hàm logarit (Logarithmic Functions)

**Hàm logarit (logarithmic function)** \(f(x) = \log_b x\) với \(b > 0\) là **hàm nghịch đảo (inverse function)** của hàm mũ cùng cơ số; nghiên cứu ở Mục 1.5. *Hình 22* cho bốn hàm logarit với các cơ số khác nhau. Mỗi trường hợp: miền \((0, \infty)\), miền giá trị \((-\infty, \infty)\), hàm tăng chậm khi \(x > 1\).

![Hình 22](../images/10_12_Mathematical_Models_A_Catalog_of_Essential_Fu/fig_22.png)

*Hình 22.*

### VÍ DỤ 6

Phân loại các hàm sau theo các loại đã thảo luận.

(a) \(f(x) = 5^x\)  
(b) \(g(x) = x^5\)  
(c) \(h(x) = \dfrac{1}{1 + x + 2\sqrt{x}}\)  
(d) \(u(t) = 1 - t + 5t^4\)

**Lời giải.** (a) \(f(x) = 5^x\) là hàm mũ (\(x\) ở số mũ). (b) \(g(x) = x^5\) là hàm lũy thừa (\(x\) ở cơ số); cũng có thể coi là đa thức bậc 5. (c) \(h(x)\) là hàm đại số (không hữu tỉ vì mẫu không phải đa thức). (d) \(u(t)\) là đa thức bậc 4.

---

# CHƯƠNG 1    Hàm số và mô hình

*Bảng 3. Các họ hàm số cơ bản và đồ thị*

| Loại hàm | Công thức | Đồ thị minh họa (sách gốc) |
| :--- | :--- | :--- |
| **Hàm tuyến tính (Linear Functions)** | \(f(x) = mx + b\) | \(f = mx + b\) |
| **Hàm lũy thừa (Power Functions)** | \(f(x) = x^n\) | \(f = x^2\), \(f = x^3\), \(f = x^4\), \(f = x^5\) |
| **Hàm căn (Root Functions)** | \(f(x) = \sqrt[n]{x}\) | \(f = \sqrt{x}\), \(f = \sqrt[3]{x}\), \(f = \sqrt[4]{x}\), \(f = \sqrt[5]{x}\) |
| **Hàm mặt định (Reciprocal Functions)** | \(f(x) = \dfrac{1}{x^n}\) | \(f = 1/x^2\), \(f = 1/x^3\), \(f = 1/x^4\), \(f = 1/x\) |
| **Hàm mũ và logarit** | \(f(x) = b^x\), \(f(x) = \log_b x\) | \(f = b^x\) (\(b>1\)), \(f = b^x\) (\(b<1\)), \(f = \log_b x\) (\(b>1\)) |
| **Hàm lượng giác** | \(f(x) = \sin x\), \(\cos x\), \(\tan x\) | \(f = \sin x\), \(f = \cos x\), \(f = \tan x\) |

*Bảng 3* tóm tắt các họ hàm số thường dùng trong suốt sách (kèm hình vẽ \(f = b^y\) và các đồ thị mẫu trong bản in).

---

**MỤC 1.2** Mô hình toán học: Danh mục các hàm số cơ bản

## Bài tập 1.2

**1–2.** Phân loại mỗi hàm: hàm lũy thừa, hàm căn, đa thức (nêu bậc), hàm hữu tỉ, hàm đại số, hàm lượng giác, hàm mũ hoặc hàm logarit.

**1.** (a) \(f(x) = x^3 + 3x^2\)  
 (b) \(g(t) = \cos^2 t - \sin t\)  
 (c) \(r(t) = \sqrt[3]{t}\)  
 (d) \(v(t) = 8^t\)  
 (e) \(y = \dfrac{\sqrt{x}}{x^2 + 1}\)  
 (f) \(t(u) = \log_{10} u\)

**2.** (a) \(f(t) = 3t^2 + 2^t\)  
 (b) \(h(r) = 2.3^r\)  
 (c) \(s(t) = \sqrt{t + 4}\)  
 (d) \(y = x^4 + 5\)  
 (e) \(t(x) = \sqrt[3]{x}\)  
 (f) \(y = \dfrac{1}{x^2}\)

**3–4.** Khớp mỗi phương trình với đồ thị. Giải thích (không dùng máy tính).

**3.** (a) \(y = x^2\)  
 (b) \(y = x^5\)  
 (c) \(y = x^8\)  
 Đồ thị: \(f\), \(g\), \(h\).

**4.** (a) \(y = 3^x\)  
 (b) \(y = 3x\)  
 (c) \(y = x^3\)  
 (d) \(y = \sqrt[3]{x}\)  
 Đồ thị: \(G\), \(f\), \(g\), \(F\).

**5–6.** Tìm miền xác định.

**5.** \(f(x) = \dfrac{\cos x}{1 + 2\sin x}\)

**6.** \(g(x) = \dfrac{1}{2 - \tan x}\)

**7.** (a) Tìm phương trình họ các hàm tuyến tính có hệ số góc 2 và phác họa vài thành viên.

(b) Tìm phương trình họ các hàm tuyến tính sao cho \(f(2) = 1\). Phác họa vài thành viên.

(c) Hàm nào thuộc cả hai họ?

**8.** Các hàm trong họ \(f(x) = 1 + m(x + 3)\) có điểm chung gì? Phác họa vài thành viên.

**9.** Các hàm trong họ \(f(x) = c - x\) có điểm chung gì? Phác họa vài thành viên.

**10.** Phác họa vài thành viên họ đa thức \(P(x) = x^3 - c x^2\). Đồ thị thay đổi thế nào khi \(c\) đổi?

**11–12.** Tìm công thức hàm bậc hai có đồ thị cho.

**11.** Điểm \((4, 2)\) trên đồ thị \(f\).

**12.** Điểm \((0, 1)\), \((1, -2{,}5)\), \((-2, 2)\) trên đồ thị \(g\).

**13.** Tìm công thức hàm bậc ba \(f\) nếu \(f(1) = 6\) và \(f(-1) = f(0) = f(2) = 0\).

**14.** Các nghiên cứu gần đây cho thấy nhiệt độ bề mặt Trái Đất tăng đều. Một số nhà khoa học mô hình hóa bằng hàm tuyến tính \(T = 0{,}02t + 8{,}50\), với \(T\) (°C) và \(t\) là số năm từ 1900.

(a) Hệ số góc và giao với trục \(T\) biểu thị gì?

(b) Dùng phương trình dự đoán nhiệt độ bề mặt Trái Đất trung bình năm 2100.

**15.** Nếu liều người lớn khuyến cáo của một thuốc là \(D\) (mg), liều trẻ em tuổi \(a\) được dược sĩ tính bằng \(c = 0{,}0417 D (a + 1)\). Giả sử liều người lớn 200 mg.

(a) Tìm hệ số góc đồ thị \(c\). Nó biểu thị gì?

(b) Liều cho trẻ sơ sinh?

**16.** Người quản lý chợ phiên cuối tuần biết từ kinh nghiệm: nếu thu \(x\) đô-la cho một gian hàng, số gian \(y\) cho thuê là \(y = 200 - 4x\).

(a) Phác họa đồ thị hàm tuyến tính (phí thuê và số gian không âm).

(b) Hệ số góc, giao trục \(y\) và giao trục \(x\) biểu thị gì?

**17.** Quan hệ giữa thang Fahrenheit \(F\) và Celsius \(C\): \(F = \dfrac{9}{5}C + 32\).

(a) Vẽ đồ thị.

(b) Hệ số góc biểu thị gì? Giao với trục \(F\) biểu thị gì?

**18.** Jade và bạn cùng phòng Jari đi làm mỗi sáng, đi về tây trên I-10. Một sáng Jade rời nhà lúc 6:50, Jari muộn hơn 10 phút. Cả hai chạy không đổi. Đồ thị cho quãng đường (km) mỗi người đã đi trên I-10, \(t\) phút sau 7:00 sáng.

(a) Dùng đồ thị xem ai nhanh hơn.

(b) Tốc độ (km/h) mỗi người.

(c) Tìm hàm tuyến tính \(f\), \(g\) mô hình quãng đường của Jade và Jari theo \(t\) (phút).

Điểm trên đồ thị: Jade \((6, 25)\), Jari \((6, 11)\). Trục: quãng đường (km), thời gian từ 7:00 sáng (phút).

**19.** Quản lý xưởng nội thất: chi phí sản xuất 100 ghế trong một ngày là 2200 đô-la, 300 ghế là 4800 đô-la.

(a) Biểu diễn chi phí như hàm số của số ghế, giả sử tuyến tính; vẽ đồ thị.

(b) Hệ số góc và ý nghĩa.

(c) Giao trục \(y\) và ý nghĩa.

**20.** Chi phí tháng lái xe phụ thuộc số km. Tháng 5 Lynn mất 380 đô-la cho 770 km; tháng 6 mất 460 đô-la cho 1290 km.

(a) Biểu diễn chi phí tháng \(C\) như hàm quãng đường \(d\), giả sử tuyến tính.

(b) Dự đoán chi phí 2400 km/tháng.

(c) Vẽ đồ thị. Hệ số góc biểu thị gì?

(d) Giao với trục \(C\) biểu thị gì?

(e) Vì sao hàm tuyến tính phù hợp?

**21.** Ở mặt biển, áp suất nước bằng áp suất không khí phía trên, 1,05 kg/cm². Dưới mặt nước, áp suất tăng 0,3 kg/cm² mỗi 3 m hạ độ sâu.

(a) Áp suất nước như hàm độ sâu dưới mặt biển.

(b) Ở độ sâu nào áp suất 7 kg/cm²?

**22.** Điện trở \(R\) của dây chiều dài cố định liên hệ đường kính \(x\) theo luật bình phương nghịch: \(R(x) = k/x^2\).

(a) Dây đường kính 0,005 m có \(R = 140\) ohm. Tìm \(k\).

(b) Tìm \(R\) của dây cùng vật liệu, cùng chiều dài, đường kính 0,008 m.

**23.** Độ sáng vật do nguồn sáng tỉ lệ nghịch bình phương khoảng cách. Tối bạn ngồi phòng một đèn, đọc sách không đủ sáng; kéo ghế lại giữa đường tới đèn. Ánh sáng sáng hơn bao nhiêu lần?

**24.** Áp suất \(P\) của mẫu khí oxy nén ở nhiệt độ không đổi liên hệ thể tích \(V\) bằng hàm dạng \(P = k/V\).

(a) Mẫu chiếm 0,671 m³ có \(P = 39\) kPa ở 293 K. Tìm \(k\).

(b) Mẫu giãn ra 0,916 m³; tìm \(P\) mới.

**25.** Công suất tuabin gió phụ thuộc nhiều yếu tố; có thể chứng minh công suất \(P\) mô hình hóa bằng \(P = k A v^3\), với \(v\) tốc độ gió, \(A\) diện tích quét của cánh, \(k\) hằng số phụ thuộc mật độ không khí, hiệu suất và thiết kế cánh.

(a) Chỉ tăng gấ đôi tốc độ gió thì công suất tăng bao nhiêu lần?

(b) Chỉ tăng gấ đôi chiều dài cánh thì công suất tăng bao nhiêu lần?

(c) Tuabin có cánh dài 30 m, \(k = 0{,}214\) kg/m³. Tìm công suất (W) khi \(v = 10\), 15, 25 m/s (\(W = \mathrm{m}^2 \cdot \mathrm{kg}/\mathrm{s}^3\)).

**26.** Thiên văn suy ra **cường độ bức xạ (radiant exitance)** của sao bằng **định luật Stefan–Boltzmann**: \(E(T) = (5{,}67 \times 10^{-8}) T^4\), với \(E\) năng lượng bức xạ trên đơn vị diện tích (W) và \(T\) nhiệt độ tuyệt đối (K).

(a) Vẽ đồ thị \(E\) với \(100 \leq T \leq 300\) K.

(b) Mô tả thay đổi \(E\) khi \(T\) tăng.

**27–28.** Với mỗi đồ thị phân tán, chọn loại hàm có thể làm mô hình. Giải thích.

**27.** (a) \(y\); (b) \(y\).

**28.** (a) \(y\); (b) \(y\).

**29.** Bảng cho tỉ lệ loét dạ dày (trên 100 dân) theo thu nhập gia đình (Khảo sát Sức khỏe Quốc gia).

(a) Vẽ đồ thị phân tán; mô hình tuyến tính có phù hợp?

(b) Tìm và vẽ mô hình tuyến tính qua điểm đầu và cuối.

(c) Tìm và vẽ đường hồi quy.

(d) Dùng mô hình (c) ước lượng tỉ lệ loét với thu nhập 25.000 đô-la.

(e) Theo mô hình, khả năng loét với thu nhập 80.000 đô-la?

(f) Có hợp lý áp mô hình cho thu nhập 200.000 đô-la?

| Thu nhập | Tỉ lệ loét (/100) |
| :--- | ---: |
| $4.000 | 14,1 |
| $6.000 | 13,0 |
| $8.000 | 13,4 |
| $12.000 | 12,5 |
| $16.000 | 12,0 |
| $20.000 | 12,4 |
| $30.000 | 10,5 |
| $45.000 | 9,4 |
| $60.000 | 8,2 |

**30.** Khi chuột phòng thí nghiệm tiếp xúc sợi amiăng, một số phát triển khối u phổi. Bảng cho kết quả thí nghiệm của nhiều nhóm khoa học.

(a) Tìm đường hồi quy.

(b) Vẽ đồ thị phân tán và đường hồi quy. Đường hồi quy có phù hợp?

(c) Giao trục \(y\) của đường hồi quy biểu thị gì?

*Bảng tiếp xúc amiăng (sợi/mL) và phần trăm chuột phát triển khối u phổi — dữ liệu sách gốc.*

# CHƯƠNG 1    Hàm số và mô hình

**31.** Nhân chủng học dùng mô hình tuyến tính nối chiều dài xương đùi với chiều cao, giúp suy ra chiều cao khi chỉ tìm được xương đùi. Tìm mô hình từ dữ liệu tám nam trong bảng.

(a) Vẽ đồ thị phân tán.

(b) Tìm và vẽ đường hồi quy.

(c) Tìm được xương đùi dài 53 cm. Người đó cao bao nhiêu?

| Chiều dài xương đùi (cm) | Chiều cao (cm) |
| :--- | ---: |
| 50,1 | 178,5 |
| 48,3 | 173,6 |
| 45,2 | 164,8 |
| 44,7 | 163,7 |
| 44,5 | 168,3 |
| 42,7 | 165,0 |
| 39,5 | 155,4 |
| 38,0 | 155,8 |

**32.** Bảng cho giá điện bán lẻ trung bình tại Mỹ (hộ gia đình) 2000–2016 (xu/kWh).

(a) Vẽ đồ thị phân tán. Mô hình tuyến tính có phù hợp?

(b) Tìm và vẽ đường hồi quy.

(c) Dùng mô hình (b) ước lượng giá trung bình năm 2005 và 2017.

| Năm từ 2000 | Xu/kWh | Năm từ 2000 | Xu/kWh |
| :--- | ---: | :--- | ---: |
| 0 | 8,24 | 8 | 11,54 |
| 2 | 8,44 | 10 | 11,88 |
| 4 | 8,95 | 12 | 12,52 |
| 6 | 10,40 | 14 | 12,90 |
| | | 16 | 11,26 |

*Nguồn: US Energy Information Administration*
