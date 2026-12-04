Bộ điều khiển tương tác với một tác nhân điều khiển (control agent — CA) trong mỗi Router qua một giao thức được định nghĩa rõ ràng để cấu hình và quản lý bảng luồng (flow table) của Router đó. Thông thường, CA có chức năng tối thiểu; nhiệm vụ của nó là giao tiếp với bộ điều khiển và làm theo các lệnh của bộ điều khiển. Không giống các thuật toán định tuyến ở Hình 5.1, các CA không tương tác trực tiếp với nhau và cũng không chủ động tham gia tính toán bảng chuyển tiếp (forwarding table). Đây là điểm khác biệt then chốt giữa điều khiển từng router (per-router control) và điều khiển tập trung về mặt logic (logically centralized control). Với điều khiển “tập trung về mặt logic” [Levin 2012], chúng ta hiểu rằng dịch vụ điều khiển định tuyến được truy cập như thể đó là một điểm dịch vụ trung tâm duy nhất, dù dịch vụ có thể được triển khai bằng nhiều máy chủ vì lý do chịu lỗi (fault-tolerance) và khả năng mở rộng hiệu năng (performance scalability). Như chúng ta sẽ thấy ở Mục 5.5, SDN áp dụng quan niệm bộ điều khiển tập trung về mặt logic này — một hướng tiếp cận ngày càng được dùng trong triển khai thực tế. Google dùng SDN để điều khiển các Router trong mạng diện rộng toàn cầu B4 nội bộ, nối các trung tâm dữ liệu của họ [Jain 2013]. SWAN [Hong 2013] của Microsoft Research dùng bộ điều khiển tập trung về mặt logic để quản lý định tuyến và chuyển tiếp giữa mạng diện rộng và mạng trung tâm dữ liệu. Các triển khai ISP lớn, gồm ActiveCore của COMCAST và Access 4.0 của Deutsche Telecom, đang tích hợp tích cực SDN vào mạng của họ. Và như chúng ta sẽ thấy ở Chương 8, điều khiển SDN cũng trung tâm với mạng di động 4G/5G. [AT&T 2019] ghi nhận, “… SDN không phải tầm nhìn, mục tiêu hay lời hứa. Đó là hiện thực. Đến cuối năm tới, 75% chức năng mạng của chúng tôi sẽ được ảo hóa hoàn toàn và điều khiển bằng phần mềm.” China Telecom và China Unicom đang dùng SDN cả trong trung tâm dữ liệu lẫn giữa các trung tâm dữ liệu [Li 2015].

## 5.2 Thuật toán định tuyến

Trong mục này, chúng ta sẽ nghiên cứu các thuật toán định tuyến (routing algorithm), với mục tiêu xác định các đường đi tốt (tương đương với các tuyến — routes) từ nơi gửi tới nơi nhận qua mạng các Router. Thông thường, một đường đi “tốt” là đường có chi phí nhỏ nhất. Chúng ta sẽ thấy rằng trên thực tế, các mối quan tâm như vấn đề chính sách (policy) (ví dụ quy tắc “router x thuộc tổ chức Y không được chuyển tiếp bất kỳ gói tin (packet) nào xuất phát từ mạng do tổ chức Z sở hữu”) cũng được đưa vào. Chúng ta lưu ý rằng dù mặt phẳng điều khiển mạng theo cách điều khiển từng router hay tập trung về mặt logic, luôn phải có một chuỗi Router được xác định rõ mà gói tin sẽ đi qua khi từ máy chủ gửi tới máy chủ nhận. Do đó, các thuật toán định tuyến tính toán các đường đi này có tầm quan trọng căn bản và là ứng cử viên khác cho danh sách mười khái niệm mạng quan trọng nhất của chúng ta.

Một đồ thị (graph) được dùng để phát biểu các bài toán định tuyến. Nhắc lại, một đồ thị $G = (N, E)$ là tập $N$ các nút (node) và tập hợp $E$ các cạnh (edge), mỗi cạnh là một cặp nút thuộc $N$. Trong bối cảnh định tuyến tầng mạng, các nút trong đồ thị biểu diễn các Router — các điểm mà quyết định chuyển tiếp gói tin được đưa ra — và các cạnh nối các nút này biểu diễn các liên kết vật lý giữa các Router. Một trừu tượng hóa đồ thị như vậy của mạng máy tính được minh họa ở Hình 5.3. Khi nghiên cứu giao thức định tuyến liên miền BGP, chúng ta sẽ thấy các nút biểu diễn các mạng, và cạnh nối hai nút như vậy biểu diễn kết nối có hướng (gọi là peering) giữa hai mạng. Để xem một số đồ thị biểu diễn bản đồ mạng thực, xem [CAIDA 2020]; về mức độ các mô hình dựa trên đồ thị mô phỏng Internet, xem [Zegura 1997, Faloutsos 1999, Li 2004].

![Hình 5.3](images/fig_5_3.png)

*Hình 5.3 ♦ Mô hình đồ thị trừu tượng của một mạng máy tính*

Nhãn trên hình: Các nút u, v, x, y, z, w; các cạnh có nhãn chi phí (1, 2, 3, 5).

Như Hình 5.3 cho thấy, một cạnh cũng mang giá trị biểu diễn chi phí của nó. Thông thường, chi phí cạnh có thể phản ánh độ dài vật lý của liên kết tương ứng (ví dụ liên kết xuyên đại dương có thể có chi phí cao hơn liên kết mặt đất đường ngắn), tốc độ liên kết hoặc chi phí tiền tệ gắn với liên kết. Với mục đích của chúng ta, ta coi chi phí cạnh là đã cho và không đi sâu cách chúng được xác định. Với mọi cạnh $(x, y)$ thuộc $E$, ta ký hiệu $c(x, y)$ là chi phí cạnh giữa nút $x$ và $y$. Nếu cặp $(x, y)$ không thuộc $E$, ta đặt $c(x, y) = \infty$. Ngoài ra, trong thảo luận ở đây ta chỉ xét đồ thị vô hướng (undirected graph) — tức các cạnh không có hướng — nên cạnh $(x, y)$ giống cạnh $(y, x)$ và $c(x, y) = c(y, x)$; tuy nhiên, các thuật toán ta sẽ học có thể mở rộng dễ dàng cho trường hợp liên kết có hướng với chi phí khác nhau theo từng chiều. Một nút $y$ được gọi là láng giềng (neighbor) của nút $x$ nếu $(x, y)$ thuộc $E$.

Khi đã gán chi phí cho các cạnh trong trừu tượng hóa đồ thị, mục tiêu tự nhiên của thuật toán định tuyến là xác định các đường chi phí nhỏ nhất (least-cost path) giữa nguồn và đích. Để làm bài toán này chính xác hơn, nhắc lại rằng một đường đi (path) trong đồ thị $G = (N, E)$ là dãy các nút $(x_1, x_2, \ldots, x_p)$ sao cho mỗi cặp $(x_1, x_2)$, $(x_2, x_3)$, $\ldots$, $(x_{p-1}, x_p)$ là các cạnh thuộc $E$. Chi phí của đường đi $(x_1, x_2, \ldots, x_p)$ đơn giản là tổng mọi chi phí cạnh dọc đường đi, tức $c(x_1, x_2) + c(x_2, x_3) + \cdots + c(x_{p-1}, x_p)$. Với hai nút $x$ và $y$ bất kỳ, thường có nhiều đường đi giữa hai nút, mỗi đường có một chi phí. Một hoặc nhiều trong các đường đi đó là đường chi phí nhỏ nhất. Vậy bài toán chi phí nhỏ nhất là: tìm một đường đi giữa nguồn và đích có chi phí nhỏ nhất. Trong Hình 5.3, ví dụ, đường chi phí nhỏ nhất giữa nút nguồn $u$ và nút đích $w$ là $(u, x, y, w)$ với chi phí đường đi bằng 3. Lưu ý rằng nếu mọi cạnh trong đồ thị có cùng chi phí, đường chi phí nhỏ nhất cũng là đường đi ngắn nhất (shortest path) — tức đường có số liên kết nhỏ nhất giữa nguồn và đích. Như một bài tập đơn giản, hãy thử tìm đường chi phí nhỏ nhất từ nút $u$ tới $z$ trong Hình 5.3 và suy ngẫm một chốc cách bạn tính đường đi đó. Nếu bạn giống hầu hết mọi người, bạn tìm đường từ $u$ tới $z$ bằng cách xem Hình 5.3, lần theo vài tuyến từ $u$ tới $z$, và bằng cách nào đó thuyết phục bản thân đường bạn chọn có chi phí nhỏ nhất trong mọi đường có thể. (Bạn đã kiểm tra cả 17 đường đi có thể giữa $u$ và $z$ chưa? Có lẽ là chưa!) Phép tính như vậy là ví dụ của thuật toán định tuyến tập trung (centralized routing algorithm) — thuật toán định tuyến chạy tại một nơi, bộ não của bạn, với thông tin đầy đủ về mạng. Nói rộng hơn, một cách phân loại thuật toán định tuyến là theo tính tập trung hay phân tán.

- Một thuật toán định tuyến **tập trung** tính đường chi phí nhỏ nhất giữa nguồn và đích bằng tri thức toàn cục, đầy đủ về mạng. Tức thuật toán lấy kết nối giữa mọi nút và mọi chi phí liên kết làm đầu vào. Điều này đòi hỏi thuật toán phải có được thông tin đó trước khi thực sự tính toán. Phép tính có thể chạy tại một site (ví dụ bộ điều khiển tập trung về mặt logic như Hình 5.2) hoặc được nhân bản trong thành phần định tuyến của từng Router (ví dụ như Hình 5.1). Điểm phân biệt then chốt ở đây tuy nhiên là thuật toán có thông tin đầy đủ về kết nối và chi phí liên kết. Các thuật toán có trạng thái toàn cục thường được gọi là thuật toán **trạng thái liên kết** (link-state — LS), vì thuật toán phải biết chi phí từng liên kết trong mạng. Chúng ta sẽ học thuật toán LS ở Mục 5.2.1.

- Trong thuật toán định tuyến **phân tán** (decentralized routing algorithm), việc tính đường chi phí nhỏ nhất được thực hiện theo cách lặp, phân tán bởi các Router. Không nút nào có thông tin đầy đủ về chi phí mọi liên kết mạng. Thay vào đó, mỗi nút bắt đầu chỉ biết chi phí các liên kết gắn trực tiếp với nó. Sau đó, qua quá trình lặp tính toán và trao đổi thông tin với các nút láng giềng, một nút dần tính được đường chi phí nhỏ nhất tới một đích hoặc tập đích. Thuật toán định tuyến phân tán ta sẽ học ở Mục 5.2.2 được gọi là thuật toán **vectơ khoảng cách** (distance-vector — DV), vì mỗi nút duy trì một vectơ ước lượng chi phí (khoảng cách) tới mọi nút khác trong mạng. Các thuật toán phân tán như vậy, với trao đổi thông điệp tương tác giữa các Router láng giềng, có lẽ phù hợp tự nhiên hơn với các mặt phẳng điều khiển mà các Router tương tác trực tiếp với nhau, như Hình 5.1.

Cách phân loại thứ hai cho thuật toán định tuyến là theo **tĩnh** hay **động**. Trong thuật toán định tuyến tĩnh (static routing algorithm), tuyến đổi rất chậm theo thời gian, thường do con người can thiệp (ví dụ người chỉnh tay chi phí liên kết). Thuật toán định tuyến động (dynamic routing algorithm) thay đổi đường định tuyến khi tải lưu lượng mạng hoặc topology thay đổi. Thuật toán động có thể chạy định kỳ hoặc trực tiếp đáp ứng thay đổi topology hoặc chi phí liên kết. Dù thuật toán động phản ứng nhạy hơn với thay đổi mạng, chúng cũng dễ gặp vấn đề như vòng định tuyến (routing loop) và dao động tuyến (route oscillation). Cách phân loại thứ ba là theo **nhạy tải** (load-sensitive) hay **không nhạy tải** (load-insensitive). Trong thuật toán nhạy tải, chi phí liên kết thay đổi động để phản ánh mức tắc nghẽn hiện tại trên liên kết. Nếu chi phí cao gắn với liên kết đang tắc nghẽn, thuật toán định tuyến có xu hướng chọn tuyến vòng quanh liên kết tắc nghẽn đó. Dù các thuật toán định tuyến ARPAnet đầu tiên là nhạy tải [McQuillan 1980], một số khó khăn đã gặp phải [Huitema 1998]. Các thuật toán định tuyến Internet ngày nay (như RIP, OSPF và BGP) không nhạy tải, vì chi phí liên kết không phản ánh một cách tường minh mức tắc nghẽn hiện tại (hoặc gần đây) của nó.

### 5.2.1 Thuật toán định tuyến trạng thái liên kết (LS)

Nhắc lại rằng trong thuật toán trạng thái liên kết, topology mạng và mọi chi phí liên kết đều đã biết, tức có sẵn làm đầu vào cho thuật toán LS. Trên thực tế, điều này đạt được nhờ mỗi nút phát sóng (broadcast) các gói trạng thái liên kết (link-state packet) tới mọi nút khác trong mạng; mỗi gói trạng thái liên kết chứa danh tính và chi phí các liên kết gắn với nút đó. Trên thực tế (ví dụ với giao thức định tuyến OSPF của Internet, thảo luận ở Mục 5.3), điều này thường được thực hiện bằng thuật toán broadcast trạng thái liên kết [Perlman 1999]. Kết quả của việc phát sóng từ các nút là mọi nút có cùng một và đầy đủ quan điểm về mạng. Mỗi nút sau đó có thể chạy thuật toán LS và tính cùng một tập đường chi phí nhỏ nhất như mọi nút khác.

Thuật toán định tuyến trạng thái liên kết trình bày dưới đây được gọi là **thuật toán Dijkstra**, theo tên người phát minh. Một thuật toán liên quan chặt chẽ là thuật toán Prim; xem [Cormen 2001] để thảo luận chung về thuật toán đồ thị. Thuật toán Dijkstra tính đường chi phí nhỏ nhất từ một nút (nguồn, ta gọi là $u$) tới mọi nút khác trong mạng. Thuật toán Dijkstra là lặp và có tính chất sau lần lặp thứ $k$, các đường chi phí nhỏ nhất đã biết tới $k$ nút đích, và trong số các đường chi phí nhỏ nhất tới mọi nút đích, $k$ đường này sẽ có $k$ chi phí nhỏ nhất. Ta định nghĩa ký hiệu sau:

- $D(v)$: chi phí đường chi phí nhỏ nhất từ nút nguồn tới đích $v$ tại lần lặp thuật toán này.

- $p(v)$: nút trước đó (láng giềng của $v$) dọc đường chi phí nhỏ nhất hiện tại từ nguồn tới $v$.

- $N'$: tập con các nút; $v$ thuộc $N'$ nếu đường chi phí nhỏ nhất từ nguồn tới $v$ đã được xác định chắc chắn.

Thuật toán định tuyến tập trung gồm bước khởi tạo rồi một vòng lặp. Số lần vòng lặp chạy bằng số nút trong mạng. Khi kết thúc, thuật toán đã tính các đường đi ngắn nhất từ nút nguồn $u$ tới mọi nút khác trong mạng.

**Thuật toán trạng thái liên kết (LS) cho nút nguồn $u$**

```
1  Khởi tạo:
2      N' = {u}
3      với mọi nút v
4          nếu v là láng giềng của u
5              thì D(v) = c(u,v)
6              ngược lại D(v) = ∞
7
8  Lặp
9      tìm w không thuộc N' sao cho D(w) là nhỏ nhất
10     thêm w vào N'
11     cập nhật D(v) cho mỗi láng giềng v của w và chưa thuộc N':
12         D(v) = min(D(v), D(w) + c(w,v))
13     /* chi phí mới tới v là chi phí cũ tới v hoặc chi phí đường
14        nhỏ nhất đã biết tới w cộng chi phí từ w tới v */
15 cho đến khi N' = N
```

Ví dụ, hãy xét mạng ở Hình 5.3 và tính các đường chi phí nhỏ nhất từ $u$ tới mọi đích có thể. Tóm tắt dạng bảng của phép tính thuật toán được cho ở Bảng 5.1; mỗi dòng trong bảng cho giá trị các biến của thuật toán cuối lần lặp. Hãy xem vài bước đầu chi tiết.

- Ở bước khởi tạo, các đường chi phí nhỏ nhất hiện biết từ $u$ tới các láng giềng gắn trực tiếp $v$, $x$ và $w$ được khởi tạo lần lượt là 2, 1 và 5. Đặc biệt lưu ý chi phí tới $w$ được đặt 5 (dù ta sẽ sớm thấy có đường chi phí nhỏ hơn) vì đây là chi phí liên kết trực tiếp (một bước nhảy) từ $u$ tới $w$. Chi phí tới $y$ và $z$ được đặt vô cực vì chúng không nối trực tiếp với $u$.

- Ở lần lặp đầu, ta nhìn trong các nút chưa thêm vào $N'$ và tìm nút có chi phí nhỏ nhất cuối lần lặp trước. Nút đó là $x$, chi phí 1, nên $x$ được thêm vào $N'$. Dòng 12 của thuật toán LS được thực hiện để cập nhật $D(v)$ cho mọi nút $v$, cho kết quả dòng thứ hai (Bước 1) trong Bảng 5.1. Chi phí đường tới $v$ không đổi. Chi phí đường tới $w$ (là 5 cuối khởi tạo) qua nút $x$ có chi phí 4. Vì vậy đường chi phí thấp hơn được chọn và tiền nhiệm của $w$ dọc đường ngắn nhất từ $u$ được đặt là $x$. Tương tự, chi phí tới $y$ (qua $x$) được tính là 2 và bảng được cập nhật tương ứng.

- Ở lần lặp thứ hai, các nút $v$ và $y$ có đường chi phí nhỏ nhất (2); ta hòa tùy ý và thêm $y$ vào $N'$ sao cho $N'$ giờ gồm $u$, $x$ và $y$. Chi phí tới các nút còn lại chưa thuộc $N'$, tức $v$, $w$ và $z$, được cập nhật qua dòng 12 của thuật toán LS, cho kết quả dòng thứ ba trong Bảng 5.1.

- Và cứ thế…

Khi thuật toán LS kết thúc, với mỗi nút ta có tiền nhiệm của nó dọc đường chi phí nhỏ nhất từ nút nguồn. Với mỗi tiền nhiệm, ta cũng có tiền nhiệm của nó, và theo cách này ta dựng được toàn bộ đường đi từ nguồn tới mọi đích. Bảng chuyển tiếp trong một nút, ví dụ nút $u$, có thể được dựng từ thông tin này bằng cách lưu, với mỗi đích, nút next-hop trên đường chi phí nhỏ nhất từ $u$ tới đích. Hình 5.4 cho thấy các đường chi phí nhỏ nhất kết quả và bảng chuyển tiếp tại $u$ cho mạng Hình 5.3.

**Bảng 5.1 ♦ Chạy thuật toán trạng thái liên kết trên mạng Hình 5.3**

| Bước | $N'$ | $D(v), p(v)$ | $D(w), p(w)$ | $D(x), p(x)$ | $D(y), p(y)$ | $D(z), p(z)$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | $u$ | 2, $u$ | 5, $u$ | 1, $u$ | $\infty$ | $\infty$ |
| 1 | $ux$ | 2, $u$ | 4, $x$ | | 2, $x$ | $\infty$ |
| 2 | $uxy$ | 2, $u$ | 3, $y$ | | | 4, $y$ |
| 3 | $uxyv$ | | 3, $y$ | | | 4, $y$ |
| 4 | $uxyvw$ | | | | | 4, $y$ |
| 5 | $uxyvwz$ | | | | | |

![Hình 5.4](images/fig_5_4.png)

*Hình 5.4 ♦ Đường chi phí nhỏ nhất và bảng chuyển tiếp cho nút $u$*

Nhãn trên hình: Đích — v, w, x, y, z; Liên kết — $(u,v)$, $(u,x)$, …; next-hop $x$ hoặc $y$; đồ thị mạng với các đường đã tô.

Độ phức tạp tính toán của thuật toán này là gì? Tức với $n$ nút (không kể nguồn), trong trường hợp xấu nhất phải tính bao nhiêu để tìm đường chi phí nhỏ nhất từ nguồn tới mọi đích? Ở lần lặp đầu, ta phải tìm qua cả $n$ nút để xác định nút $w$ không thuộc $N'$ có chi phí nhỏ nhất. Ở lần lặp thứ hai, phải kiểm tra $n - 1$ nút; lần thứ ba $n - 2$ nút, v.v. Tổng thể, tổng số nút phải tìm qua mọi lần lặp là $n(n + 1)/2$, nên ta nói hiện thực LS trước đây có độ phức tạp trường hợp xấu nhất bậc $n$ bình phương: $O(n^2)$. (Hiện thực tinh hơn, dùng cấu trúc dữ liệu heap, có thể tìm min ở dòng 9 trong thời gian logarit thay vì tuyến tính, từ đó giảm độ phức tạp.)

Trước khi kết thúc thảo luận về thuật toán LS, hãy xét một bệnh lý có thể phát sinh. Hình 5.5 cho thấy topology mạng đơn giản với chi phí liên kết bằng tải mang trên liên kết, ví dụ phản ánh độ trễ gặp phải. Trong ví dụ này, chi phí liên kết không đối xứng; tức $c(u,v)$ bằng $c(v,u)$ chỉ khi tải mang theo hai chiều trên liên kết $(u,v)$ giống nhau. Trong ví dụ, nút $z$ phát sinh một đơn vị lưu lượng đích $w$, nút $x$ cũng phát sinh một đơn vị đích $w$, và nút $y$ đưa vào lượng lưu lượng bằng $\varepsilon$, cũng đích $w$. Định tuyến ban đầu được cho ở Hình 5.5(a) với chi phí liên kết tương ứng lượng lưu lượng mang. Khi thuật toán LS chạy lần sau, nút $y$ xác định (dựa trên chi phí Hình 5.5(a)) rằng đường theo chiều kim đồng hồ tới $w$ có chi phí 1, còn đường ngược chiều kim đồng hồ tới $w$ (mà $y$ đang dùng) có chi phí $1 + \varepsilon$. Vì vậy đường chi phí nhỏ nhất của $y$ tới $w$ giờ là theo chiều kim đồng hồ. Tương tự, $x$ xác định đường chi phí nhỏ nhất mới tới $w$ cũng theo chiều kim đồng hồ, cho chi phí như Hình 5.5(b). Khi LS chạy tiếp, các nút $x$, $y$ và $z$ đều phát hiện đường chi phí không tới $w$ theo chiều ngược kim đồng hồ, và đều định tuyến lưu lượng theo các tuyến ngược kim đồng hồ. Lần LS sau, $x$, $y$ và $z$ lại định tuyến lưu lượng theo tuyến kim đồng hồ. Làm gì để tránh dao động như vậy (có thể xảy ra với mọi thuật toán, không chỉ LS, dùng metric liên kết dựa trên tắc nghẽn hoặc trễ)? Một giải pháp là bắt buộc chi phí liên kết không phụ thuộc lượng lưu lượng mang — giải pháp không chấp nhận được vì một mục tiêu của định tuyến là tránh liên kết tắc nghẽn cao (ví dụ trễ cao). Giải pháp khác là đảm bảo không phải mọi Router chạy thuật toán LS cùng lúc. Điều này có vẻ hợp lý hơn, vì ta hy vọng dù các Router chạy LS cùng chu kỳ, thời điểm thực thi thuật toán không trùng tại mọi nút. Thú vị là các nhà nghiên cứu phát hiện các Router trên Internet có thể tự đồng bộ với nhau [Floyd Synchronization 1994]. Tức dù ban đầu chạy thuật toán cùng chu kỳ nhưng ở thời điểm khác nhau, thời điểm thực thi thuật toán cuối cùng có thể trở thành và duy trì đồng bộ tại các Router. Một cách tránh tự đồng bộ là mỗi Router ngẫu nhiên hóa thời điểm gửi quảng bá liên kết (link advertisement).

![Hình 5.5](images/fig_5_5.png)

*Hình 5.5 ♦ Dao động với định tuyến nhạy tắc nghẽn*

Nhãn trên hình: a. Định tuyến ban đầu; b. $x$, $y$ phát hiện đường tốt hơn tới $w$, theo chiều kim đồng hồ; c. $x$, $y$, $z$ phát hiện đường tốt hơn ngược kim đồng hồ; d. $x$, $y$, $z$ phát hiện đường tốt hơn theo chiều kim đồng hồ.

Đã học thuật toán LS, hãy xét thuật toán định tuyến chính khác được dùng rộng rãi hôm nay — thuật toán định tuyến vectơ khoảng cách.

### 5.2.2 Thuật toán định tuyến vectơ khoảng cách (DV)

Trong khi thuật toán LS dùng thông tin toàn cục, thuật toán vectơ khoảng cách (DV) là lặp, bất đồng bộ và phân tán. Nó **phân tán** vì mỗi nút nhận thông tin từ một hoặc nhiều láng giềng gắn trực tiếp, thực hiện phép tính, rồi phân phối kết quả trở lại các láng giềng. Nó **lặp** vì quá trình tiếp tục cho đến khi không còn trao đổi thông tin giữa các láng giềng. (Thú vị là thuật toán cũng **tự kết thúc** — không có tín hiệu báo phép tính phải dừng; nó chỉ dừng.) Thuật toán **bất đồng bộ** vì không yêu cầu mọi nút vận hành đồng bộ với nhau. Ta sẽ thấy thuật toán bất đồng bộ, lặp, tự kết thúc, phân tán thú vị và hấp dẫn hơn nhiều so với thuật toán tập trung!

Trước khi trình bày thuật toán DV, hữu ích khi thảo luận mối quan hệ quan trọng giữa chi phí các đường chi phí nhỏ nhất. Gọi $d_x(y)$ là chi phí đường chi phí nhỏ nhất từ nút $x$ tới nút $y$. Khi đó các chi phí nhỏ nhất liên quan bởi **phương trình Bellman-Ford** nổi tiếng:

$$d_x(y) = \min_v \bigl\{ c(x, v) + d_v(y) \bigr\} \tag{5.1}$$

trong đó $\min_v$ trong phương trình lấy trên mọi láng giềng $v$ của $x$. Phương trình Bellman-Ford khá trực giác. Quả thật, sau khi đi từ $x$ tới $v$, nếu ta đi tiếp đường chi phí nhỏ nhất từ $v$ tới $y$, chi phí đường sẽ là $c(x, v) + d_v(y)$. Vì ta phải bắt đầu bằng đi tới một láng giềng $v$ nào đó, chi phí nhỏ nhất từ $x$ tới $y$ là min của $c(x, v) + d_v(y)$ trên mọi láng giềng $v$. Nhưng với ai nghi ngờ tính đúng của phương trình, hãy kiểm tra với nút nguồn $u$ và đích $z$ trong Hình 5.3. Nút nguồn $u$ có ba láng giềng: $v$, $x$ và $w$. Đi dọc các đường trong đồ thị, dễ thấy $d_v(z) = 5$, $d_x(z) = 3$, $d_w(z) = 3$. Thay các giá trị này vào Phương trình 5.1, cùng $c(u, v) = 2$, $c(u, x) = 1$, $c(u, w) = 5$, cho $d_u(z) = \min\{2 + 5,\, 5 + 3,\, 1 + 3\} = 4$, điều hiển nhiên đúng và đúng bằng kết quả thuật toán Dijkstra cho cùng mạng. Kiểm tra nhanh này giúp bạn bớt nghi ngờ.

Phương trình Bellman-Ford không chỉ là tò mò trí tuệ. Nó có tầm quan trọng thực tiễn lớn: nghiệm phương trình Bellman-Ford cung cấp các mục trong bảng chuyển tiếp của nút $x$. Để thấy điều này, gọi $v^*$ là bất kỳ láng giềng đạt min trong Phương trình 5.1. Khi đó, nếu nút $x$ muốn gửi gói tin tới $y$ theo đường chi phí nhỏ nhất, nó phải chuyển tiếp gói tin tới $v^*$ trước. Vì vậy bảng chuyển tiếp của $x$ sẽ chỉ định $v^*$ là Router next-hop cho đích cuối $y$. Đóng góp thực tiễn quan trọng khác của phương trình Bellman-Ford là nó gợi ý dạng giao tiếp láng giềng-tới-láng giềng sẽ diễn ra trong thuật toán DV. Ý tưởng cơ bản như sau. Mỗi nút $x$ bắt đầu với $D_x(y)$, ước lượng chi phí đường chi phí nhỏ nhất từ chính nó tới nút $y$ với mọi $y$ trong $N$. Gọi $D_x = [D_x(y) : y \in N]$ là **vectơ khoảng cách** (distance vector) của nút $x$, tức vectơ ước lượng chi phí từ $x$ tới mọi nút $y$ trong $N$. Với thuật toán DV, mỗi nút $x$ duy trì thông tin định tuyến sau:

- Với mỗi láng giềng $v$, chi phí $c(x,v)$ từ $x$ tới láng giềng gắn trực tiếp $v$.

- Vectơ khoảng cách của nút $x$, tức $D_x = [D_x(y) : y \in N]$, chứa ước lượng chi phí của $x$ tới mọi đích $y$ trong $N$.

- Vectơ khoảng cách của mỗi láng giềng, tức $D_v = [D_v(y) : y \in N]$ cho mỗi láng giềng $v$ của $x$.

Trong thuật toán bất đồng bộ, phân tán, đôi khi mỗi nút gửi một bản sao vectơ khoảng cách của mình tới mỗi láng giềng. Khi nút $x$ nhận vectơ khoảng cách mới từ láng giềng $w$, nó lưu vectơ khoảng cách của $w$, rồi dùng phương trình Bellman-Ford cập nhật vectơ khoảng cách của mình như sau:

$$D_x(y) = \min_v \bigl\{ c(x, v) + D_v(y) \bigr\} \quad \text{với mọi } y \in N$$

Nếu vectơ khoảng cách của $x$ đổi do bước cập nhật này, nút $x$ sẽ gửi vectơ khoảng cách cập nhật tới mỗi láng giềng, các láng giềng có thể cập nhật vectơ của mình. Kỳ lạ là, miễn mọi nút tiếp tục trao đổi vectơ khoảng cách theo cách bất đồng bộ, mỗi ước lượng chi phí $D_x(y)$ hội tụ tới $d_x(y)$, chi phí thực của đường chi phí nhỏ nhất từ $x$ tới $y$ [Bertsekas 1991]!

**Thuật toán vectơ khoảng cách (DV) — tại mỗi nút $x$:**

```
1  Khởi tạo:
2      với mọi đích y trong N:
3          D_x(y) = c(x,y)   /* nếu y không láng giềng thì c(x,y) = ∞ */
4      với mỗi láng giềng w:
5          D_w(y) = ? với mọi đích y trong N
6      với mỗi láng giềng w:
7          gửi vectơ khoảng cách D_x = [D_x(y): y trong N] tới w
8
9  Vòng lặp:
10     chờ (đến khi thấy chi phí liên kết đổi tới láng giềng w
11          hoặc đến khi nhận vectơ khoảng cách từ láng giềng w)
12
13     với mỗi y trong N:
14         D_x(y) = min_v { c(x,v) + D_v(y) }
15
16     nếu D_x(y) đổi với bất kỳ đích y
17         gửi vectơ khoảng cách D_x = [D_x(y): y trong N] tới mọi láng giềng
18
19     mãi mãi
```

Trong thuật toán DV, nút $x$ cập nhật ước lượng vectơ khoảng cách khi hoặc thấy đổi chi phí trên một liên kết gắn trực tiếp, hoặc nhận cập nhật vectơ khoảng cách từ láng giềng. Nhưng để cập nhật bảng chuyển tiếp cho đích $y$, điều nút $x$ thực sự cần không phải khoảng cách đường ngắn nhất tới $y$ mà là nút láng giềng $v^*(y)$ là Router next-hop dọc đường ngắn nhất tới $y$. Như bạn dự đoán, Router next-hop $v^*(y)$ là láng giềng $v$ đạt min ở Dòng 14 của thuật toán DV. (Nếu nhiều láng giềng $v$ cùng đạt min, $v^*(y)$ có thể là bất kỳ láng giềng nào trong các láng giềng đạt min.) Vì vậy, ở Dòng 13–14, với mỗi đích $y$, nút $x$ còn xác định $v^*(y)$ và cập nhật bảng chuyển tiếp cho đích $y$.

Nhắc lại thuật toán LS là thuật toán tập trung theo nghĩa mỗi nút phải trước hết có bản đồ đầy đủ mạng rồi mới chạy thuật toán Dijkstra. Thuật toán DV phân tán và không dùng thông tin toàn cục như vậy. Thực tế, thông tin duy nhất một nút có là chi phí liên kết tới láng giềng gắn trực tiếp và thông tin nhận từ các láng giềng đó. Mỗi nút chờ cập nhật từ bất kỳ láng giềng nào (Dòng 10–11), tính vectơ khoảng cách mới khi nhận cập nhật (Dòng 14), và phân phối vectơ khoảng cách mới tới láng giềng (Dòng 16–17). Các thuật toán kiểu DV được dùng trong nhiều giao thức định tuyến thực tế, gồm RIP và BGP của Internet, ISO IDRP, Novell IPX và ARPAnet gốc.

Hình 5.6 minh họa vận hành thuật toán DV cho mạng ba nút đơn giản ở đầu hình. Vận hành thuật toán được minh họa theo cách đồng bộ: mọi nút đồng thời nhận vectơ khoảng cách từ láng giềng, tính vectơ khoảng cách mới, và báo láng giềng nếu vectơ đổi. Sau khi xem ví dụ này, bạn nên thuyết phục bản thân rằng thuật toán cũng chạy đúng bất đồng bộ, với tính toán tại nút và sinh/nhận cập nhật diễn ra bất kỳ lúc nào. Cột ngoài cùng bên trái của hình cho ba bảng định tuyến ban đầu cho ba nút. Ví dụ bảng góc trên trái là bảng định tuyến ban đầu của nút $x$. Trong một bảng định tuyến cụ thể, mỗi hàng là một vectơ khoảng cách — cụ thể, bảng định tuyến mỗi nút gồm vectơ khoảng cách của chính nó và của mỗi láng giềng. Vì vậy hàng đầu trong bảng ban đầu của $x$ là $D_x = [D_x(x), D_x(y), D_x(z)] = [0, 2, 7]$. Hàng thứ hai và ba trong bảng này là vectơ khoảng cách mới nhất nhận từ $y$ và $z$. Vì lúc khởi tạo $x$ chưa nhận gì từ $y$ hoặc $z$, các mục hàng hai và ba được khởi tạo vô cực. Sau khởi tạo, mỗi nút gửi vectơ khoảng cách của mình tới hai láng giềng, như Hình 5.6 minh họa bằng mũi tên từ cột bảng thứ nhất sang cột thứ hai. Ví dụ $x$ gửi $D_x = [0, 2, 7]$ tới cả $y$ và $z$. Sau khi nhận cập nhật, mỗi nút tính lại vectơ khoảng cách của mình. Ví dụ $x$ tính:

$$D_x(x) = 0$$
$$D_x(y) = \min\bigl\{ c(x,y) + D_y(y),\, c(x,z) + D_z(y) \bigr\} = \min\{2 + 0,\, 7 + 1\} = 2$$
$$D_x(z) = \min\bigl\{ c(x,y) + D_y(z),\, c(x,z) + D_z(z) \bigr\} = \min\{2 + 1,\, 7 + 0\} = 3$$

Cột thứ hai vì vậy cho, với mỗi nút, vectơ khoảng cách mới của nút cùng vectơ khoảng cách vừa nhận từ láng giềng. Lưu ý, ví dụ, ước lượng chi phí nhỏ nhất của $x$ tới $z$, $D_x(z)$, đã đổi từ 7 xuống 3. Cũng lưu ý với $x$, láng giềng $y$ đạt min ở dòng 14 của thuật toán DV; tại giai đoạn này ta có tại $x$ $v^*(y) = y$ và $v^*(z) = y$. Sau khi các nút tính lại vectơ khoảng cách, chúng lại gửi vectơ cập nhật tới láng giềng (nếu có thay đổi), như Hình 5.6 minh họa bằng mũi tên từ cột thứ hai sang cột thứ ba. Lưu ý chỉ $x$ và $z$ gửi cập nhật: vectơ khoảng cách của $y$ không đổi nên $y$ không gửi cập nhật. Sau khi nhận cập nhật, các nút tính lại vectơ khoảng cách và cập nhật bảng định tuyến, như cột thứ ba. Quá trình nhận vectơ khoảng cách cập nhật từ láng giềng, tính lại mục bảng định tuyến, và báo láng giềng chi phí đường chi phí nhỏ nhất tới đích đổi tiếp tục cho đến khi không còn thông điệp cập nhật. Lúc đó, vì không còn thông điệp cập nhật, không còn phép tính bảng định tuyến nào xảy ra và thuật toán vào trạng thái nghỉ (quiescent); tức mọi nút thực hiện chờ ở Dòng 10–11 của thuật toán DV. Thuật toán ở trạng thái nghỉ cho đến khi chi phí liên kết đổi, như thảo luận tiếp theo.

![Hình 5.6](images/fig_5_6.png)

*Hình 5.6 ♦ Thuật toán vectơ khoảng cách (DV) đang vận hành*

Nhãn trên hình: Bảng nút $x$, $y$, $z$ theo thời gian; mũi tên trao đổi vectơ khoảng cách; «cost to» x, y, z.

#### Thuật toán vectơ khoảng cách: thay đổi chi phí liên kết và lỗi liên kết

Khi nút chạy thuật toán DV phát hiện đổi chi phí liên kết tới một láng giềng (Dòng 10–11), nó cập nhật vectơ khoảng cách (Dòng 13–14) và, nếu chi phí đường chi phí nhỏ nhất đổi, báo láng giềng (Dòng 16–17) vectơ khoảng cách mới. Hình 5.7(a) minh họa kịch bản chi phí liên kết từ $y$ tới $x$ đổi từ 4 xuống 1. Ta chỉ tập trung vào mục bảng khoảng cách của $y$ và $z$ tới đích $x$. Thuật toán DV gây chuỗi sự kiện sau:

- Tại thời điểm $t_0$, $y$ phát hiện đổi chi phí liên kết (chi phí đổi từ 4 xuống 1), cập nhật vectơ khoảng cách, và báo láng giềng vì vectơ khoảng cách đã đổi.

- Tại $t_1$, $z$ nhận cập nhật từ $y$ và cập nhật bảng. $z$ tính chi phí nhỏ nhất mới tới $x$ (giảm từ 5 xuống 2) và gửi vectơ khoảng cách mới tới láng giềng.

- Tại $t_2$, $y$ nhận cập nhật từ $z$ và cập nhật bảng khoảng cách. Chi phí nhỏ nhất của $y$ không đổi nên $y$ không gửi thông điệp tới $z$. Thuật toán vào trạng thái nghỉ.

Chỉ hai lần lặp là thuật toán DV đạt trạng thái nghỉ. Tin tốt về chi phí giảm giữa $x$ và $y$ lan nhanh qua mạng.

Hãy xét điều có thể xảy ra khi chi phí liên kết tăng. Giả sử chi phí liên kết giữa $x$ và $y$ tăng từ 4 lên 60, như Hình 5.7(b).

1. Trước khi chi phí liên kết đổi, $D_y(x) = 4$, $D_y(z) = 1$, $D_z(y) = 1$, và $D_z(x) = 5$. Tại $t_0$, $y$ phát hiện đổi chi phí liên kết (chi phí đổi từ 4 lên 60). $y$ tính đường chi phí nhỏ nhất mới tới $x$ có chi phí $D_y(x) = \min\{ c(y,x) + D_x(x),\, c(y,z) + D_z(x) \} = \min\{60 + 0,\, 1 + 5\} = 6$. Tất nhiên, với quan điểm toàn cục về mạng, ta thấy chi phí mới qua $z$ là sai. Nhưng thông tin duy nhất $y$ có là chi phí trực tiếp tới $x$ là 60 và $z$ lần trước báo $y$ rằng $z$ có thể tới $x$ với chi phí 5. Để tới $x$, $y$ giờ sẽ định tuyến qua $z$, hoàn toàn kỳ vọng $z$ có thể tới $x$ với chi phí 5. Tới $t_1$ ta có **vòng định tuyến** — để tới $x$, $y$ định tuyến qua $z$, và $z$ định tuyến qua $y$. Vòng định tuyến giống **hố đen** (black hole) — gói tin đích $x$ tới $y$ hoặc $z$ từ $t_1$ sẽ nảy qua lại giữa hai nút mãi mãi (hoặc cho đến khi bảng chuyển tiếp đổi).

2. Vì $y$ đã tính chi phí nhỏ nhất mới tới $x$, $y$ báo $z$ vectơ khoảng cách mới tại $t_1$.

3. Sau $t_1$, $z$ nhận vectơ khoảng cách mới của $y$, cho thấy chi phí nhỏ nhất của $y$ tới $x$ là 6. $z$ biết có thể tới $y$ với chi phí 1 nên tính chi phí nhỏ nhất mới tới $x$ là $D_z(x) = \min\{50 + 0,\, 1 + 6\} = 7$. Vì chi phí nhỏ nhất của $z$ tới $x$ tăng, $z$ báo $y$ vectơ khoảng cách mới tại $t_2$.

4. Tương tự, sau khi nhận vectơ khoảng cách mới của $z$, $y$ xác định $D_y(x) = 8$ và gửi $z$ vectơ khoảng cách. $z$ rồi xác định $D_z(x) = 9$ và gửi $y$ vectơ khoảng cách, v.v.

Quá trình kéo dài bao lâu? Bạn nên thuyết phục bản thân vòng lặp kéo dài 44 lần lặp (trao đổi thông điệp giữa $y$ và $z$) — cho đến khi $z$ cuối cùng tính chi phí đường qua $y$ tới $x$ lớn hơn 50. Lúc đó $z$ (cuối cùng!) xác định đường chi phí nhỏ nhất tới $x$ là qua kết nối trực tiếp $(z, x)$. $y$ sau đó định tuyến tới $x$ qua $z$. Kết quả là tin xấu về tăng chi phí liên kết thực sự lan chậm! Điều gì xảy ra nếu chi phí $c(y, x)$ đổi từ 4 lên 10.000 và $c(z, x)$ là 9.999? Vì các kịch bản như vậy, vấn đề ta vừa thấy đôi khi được gọi là **bài toán đếm tới vô cực** (count-to-infinity problem).

![Hình 5.7](images/fig_5_7.png)

*Hình 5.7 ♦ Thay đổi chi phí liên kết*

Nhãn trên hình: a. Chi phí liên kết $y$–$x$ giảm; b. Chi phí liên kết $x$–$y$ tăng (vòng định tuyến).

#### Thuật toán vectơ khoảng cách: thêm poisoned reverse

Kịch bản vòng lặp cụ thể vừa mô tả có thể tránh bằng kỹ thuật **poisoned reverse** (đảo ngược độc). Ý tưởng đơn giản — nếu $z$ định tuyến qua $y$ để tới đích $x$, thì $z$ quảng bá với $y$ rằng khoảng cách của nó tới $x$ là vô cực, tức $z$ quảng bá với $y$ $D_z(x) = \infty$ (dù thực tế $z$ biết $D_z(x) = 5$). $z$ tiếp tục “nói dối trắng” nhỏ này với $y$ miễn là vẫn định tuyến tới $x$ qua $y$. Vì $y$ tin $z$ không có đường tới $x$, $y$ sẽ không bao giờ cố định tuyến tới $x$ qua $z$, miễn là $z$ tiếp tục định tuyến tới $x$ qua $y$ (và nói dối về điều đó).

Hãy xem poisoned reverse giải quyết vòng lặp cụ thể ta gặp trước đó trong Hình 5.5(b). Nhờ poisoned reverse, bảng khoảng cách của $y$ cho $D_z(x) = \infty$. Khi chi phí liên kết $(x, y)$ đổi từ 4 lên 60 tại $t_0$, $y$ cập nhật bảng và tiếp tục định tuyến trực tiếp tới $x$, dù với chi phí cao hơn 60, và báo $z$ chi phí mới tới $x$, tức $D_y(x) = 60$. Sau khi nhận cập nhật tại $t_1$, $z$ lập tức chuyển tuyến tới $x$ sang liên kết trực tiếp $(z, x)$ với chi phí 50. Vì đây là đường chi phí nhỏ nhất mới tới $x$ và đường không còn đi qua $y$, $z$ báo $y$ $D_z(x) = 50$ tại $t_2$. Sau khi nhận cập nhật từ $z$, $y$ cập nhật bảng khoảng cách với $D_y(x) = 51$. Vì $z$ giờ nằm trên đường chi phí nhỏ nhất của $y$ tới $x$, $y$ “độc” đường ngược từ $z$ tới $x$ bằng cách báo $z$ tại $t_3$ $D_y(x) = \infty$ (dù $y$ biết $D_y(x) = 51$).

Poisoned reverse có giải quyết bài toán đếm tới vô cực tổng quát không? Không. Bạn nên thuyết phục bản thân các vòng gồm ba nút trở lên (thay vì chỉ hai nút láng giềng ngay) sẽ không bị phát hiện bởi poisoned reverse.

#### So sánh thuật toán định tuyến LS và DV

Các thuật toán DV và LS theo hướng bổ sung khi tính định tuyến. Trong thuật toán DV, mỗi nút chỉ nói chuyện với láng giềng gắn trực tiếp, nhưng cung cấp cho láng giềng các ước lượng chi phí nhỏ nhất từ chính nó tới mọi nút (mà nó biết) trong mạng. Thuật toán LS cần thông tin toàn cục. Do đó, khi hiện thực trong từng Router, ví dụ như Hình 4.2 và 5.1, mỗi nút cần giao tiếp với mọi nút khác (qua broadcast), nhưng chỉ báo cho họ chi phí các liên kết gắn trực tiếp. Hãy kết thúc nghiên cứu thuật toán LS và DV bằng so sánh nhanh một số thuộc tính. Nhắc lại $N$ là tập nút (Router) và $E$ là tập cạnh (liên kết).

- **Độ phức tạp thông điệp (message complexity).** Ta đã thấy LS yêu cầu mỗi nút biết chi phí từng liên kết trong mạng. Điều này đòi hỏi $O(|N| \cdot |E|)$ thông điệp được gửi.