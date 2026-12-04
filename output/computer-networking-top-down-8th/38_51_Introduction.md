## 5.1 Giới thiệu

Hãy nhanh chóng đặt bối cảnh cho việc nghiên cứu mặt phẳng điều khiển (control plane) của mạng bằng cách ôn lại Hình 4.2 và 4.3. Ở đó, chúng ta đã thấy bảng chuyển tiếp (forwarding table) — trong trường hợp chuyển tiếp theo đích (destination-based forwarding) — và bảng luồng (flow table) — trong trường hợp chuyển tiếp tổng quát (generalized forwarding) — là các thành phần chính nối mặt phẳng dữ liệu (data plane) và mặt phẳng điều khiển của tầng mạng. Chúng ta đã biết các bảng này quy định hành vi chuyển tiếp cục bộ ở mặt phẳng dữ liệu của một Router. Chúng ta cũng đã thấy rằng trong chuyển tiếp tổng quát, các hành động có thể không chỉ gồm chuyển tiếp một gói tin (packet) tới cổng ra của Router, mà còn gồm loại bỏ gói tin, nhân bản gói tin và/hoặc ghi lại các trường tiêu đề gói tin (header) ở tầng 2, 3 hoặc 4. Trong chương này, chúng ta sẽ nghiên cứu cách các bảng chuyển tiếp và bảng luồng đó được tính toán, duy trì và cài đặt. Trong phần giới thiệu tầng mạng ở Mục 4.1, chúng ta đã học có hai cách tiếp cận khả thi để làm việc đó.

- **Điều khiển từng router (per-router control).** Hình 5.1 minh họa trường hợp một thuật toán định tuyến (routing algorithm) chạy trong từng Router; cả chức năng chuyển tiếp (forwarding) lẫn định tuyến (routing) đều nằm trong mỗi Router.

![Hình 5.1](images/fig_5_1.png)

*Hình 5.1 ♦ Điều khiển từng router: Các thành phần thuật toán định tuyến riêng lẻ tương tác trong mặt phẳng điều khiển*

Nhãn trên hình: Mặt phẳng điều khiển; Mặt phẳng dữ liệu; Thuật toán định tuyến; Bảng chuyển tiếp.

Mỗi Router có một thành phần định tuyến giao tiếp với các thành phần định tuyến ở Router khác để tính các giá trị cho bảng chuyển tiếp của mình. Cách tiếp cận điều khiển từng router này đã được dùng trên Internet trong nhiều thập kỷ. Hai giao thức OSPF và BGP mà chúng ta sẽ học ở Mục 5.3 và 5.4 dựa trên cách điều khiển theo từng router này.

- **Điều khiển tập trung về mặt logic (logically centralized control).** Hình 5.2 minh họa trường hợp một bộ điều khiển tập trung về mặt logic tính toán và phân phối các bảng chuyển tiếp để mỗi Router sử dụng. Như chúng ta đã thấy ở Mục 4.4 và 4.5, trừu tượng hóa khớp cộng hành động (match-plus-action abstraction) cho phép Router thực hiện không chỉ chuyển tiếp IP truyền thống mà còn một tập chức năng phong phú khác (chia tải — load sharing, tường lửa — firewalling, và NAT) vốn trước đây được hiện thực hóa trong các hộp trung gian (middlebox) tách biệt.

![Hình 5.2](images/fig_5_2.png)

*Hình 5.2 ♦ Điều khiển tập trung về mặt logic: Một bộ điều khiển tách biệt, thường ở xa, tương tác với các tác nhân điều khiển cục bộ (CA)*

Nhãn trên hình: Bộ điều khiển định tuyến tập trung về mặt logic; Mặt phẳng điều khiển; Mặt phẳng dữ liệu; Tác nhân điều khiển (CA).