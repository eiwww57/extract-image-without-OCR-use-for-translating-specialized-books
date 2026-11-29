![](image/basic-94.png)

 

Vấn đề ngân hàng đại lý (correspondent banking).

Và điều đó cũng rất tốn kém, vì bạn cần duy trì số dư dương tại mỗi ngân hàng này để sẵn sàng cho các lệnh thanh toán, và như chúng ta đều biết, tiền nằm trong tài khoản thanh toán (current account) không sinh nhiều lãi. Bạn hẳn sẽ muốn dùng nguồn vốn đó để đầu tư sinh lời ở nơi khác. Hơn nữa, cách này cũng tiềm ẩn rủi ro! Điều gì sẽ xảy ra nếu một trong các ngân hàng đại lý của bạn phá sản? Bạn sẽ mất sạch tiền.

Tài khoản tại ngân hàng trung ương (central bank) mang lại một phương thức hiệu quả hơn.

Tài khoản tại Ngân hàng Trung ương

Một trong những vai trò của ngân hàng trung ương là giúp các ngân hàng thuộc phạm vi quản lý của mình thanh toán điện tử cho nhau mà không cần từng ngân hàng phải duy trì tài khoản tại tất cả các ngân hàng khác. Ý tưởng ở đây là ngân hàng trung ương đóng vai trò như một ngân hàng dành cho các ngân hàng trong khu vực đồng tiền của mình. Điều này cho phép thực hiện các khoản thanh toán giữa bất kỳ ngân hàng nào thuộc phạm vi quản lý đó, khi mỗi ngân hàng chỉ cần duy trì duy nhất một tài khoản tại ngân hàng trung ương thay vì mở tài khoản tại mọi ngân hàng khác. Tiền nắm giữ tại ngân hàng trung ương được gọi là tiền dự trữ (reserves).

![](image/basic-95.png)

 

Mỗi ngân hàng nắm giữ một tài khoản tại ngân hàng trung ương.

Các ngân hàng có thể mở nhiều tài khoản tại ngân hàng trung ương, mỗi tài khoản phục vụ một mục đích khác nhau, giống hệt như cách bạn có thể chia nhiều hũ tiết kiệm — một khoản đặt cọc cho ngôi nhà bạn mong muốn mua, một chuyến du lịch, một chiếc xe mới, một đám cưới, khoản dự phòng cho những ngày khó khăn, v.v. Ở đây, chúng ta quan tâm đến những tài khoản dùng cho thanh toán liên ngân hàng (interbank payments).

Chúng ta gọi các hệ thống quản lý những bản ghi này là hệ thống thanh toán liên ngân hàng (interbank settlement systems). Nhìn chung có hai loại:

•Hệ thống thanh toán bù trừ ròng trả chậm (DNS)

•Hệ thống thanh toán tổng thời gian thực (RTGS)

Các hệ thống DNS

Hệ thống DNS là các hệ thống xếp hàng chờ các khoản thanh toán đến hạn giữa các ngân hàng, sau đó chỉ thực hiện một khoản thanh toán duy nhất vào cuối một khoảng thời gian nhất định, chẳng hạn như cuối mỗi ngày. Các khoản thanh toán theo cả hai chiều được “bù trừ ròng” (netted off), và chỉ một khoản thanh toán duy nhất cho số dư còn lại — theo bất kỳ chiều nào còn nợ — sẽ được thực hiện vào cuối kỳ. Ví dụ, trong suốt cả ngày, Bank A sẽ tích lũy các khoản cần thanh toán cho Bank B, và Bank B cũng tích lũy các khoản cần thanh toán cho Bank A. Vào cuối mỗi ngày, các khoản thanh toán này được cộng dồn để đối trừ lẫn nhau và chỉ có một khoản thanh toán duy nhất được thực hiện nhằm đại diện cho tổng số tiền nợ ròng, từ Bank A trả cho Bank B hoặc từ Bank B trả cho Bank A, tùy thuộc vào các giao dịch trong ngày.

Các hệ thống DNS sử dụng vốn rất hiệu quả. Các ngân hàng chỉ cần trích lập dự phòng cho lượng tiền ra ròng dự báo trong một khoảng thời gian nhất định, sau khi đã tính đến lượng tiền vào kỳ vọng. Bạn cũng làm điều tương tự khi để dành tiền cho các khoản chi tiêu tháng tới nhưng đã “bù trừ ròng” với thu nhập dự kiến (chẳng hạn như tiền lương) của mình trong kỳ đó.

Tuy nhiên, có một rủi ro tín dụng (credit risk) tích tụ dần trong mỗi kỳ — đó là rủi ro khoản tiền vào dự báo không về kịp hoặc, trong trường hợp xấu nhất, một ngân hàng bị phá sản giữa kỳ. Rủi ro này có thể gây ra tác động mang tính hệ thống (systemic impact), vì một nghĩa vụ thanh toán bị đổ vỡ có thể ảnh hưởng đến khả năng thực hiện các khoản thanh toán của bên nhận. Do đó, cần có một cơ chế để đảm bảo sự gián đoạn là ít nhất đối với các thành viên còn lại.

Các hệ thống RTGS

Với các hệ thống RTGS, các điều chỉnh -10/+10 trên sổ sách của ngân hàng trung ương được thực hiện theo “thời gian thực” ngay trong ngày ngay khi khách hàng đưa ra lệnh thanh toán. Mỗi lệnh thanh toán được quyết toán độc lập, không bị gom nhóm, xử lý theo lô hay bù trừ ròng với bất kỳ lệnh nào khác. Đây được gọi là “thanh toán tổng” (gross settlement), trái ngược với “thanh toán ròng” (net settlement).

Các hệ thống DNS từng rất phổ biến, nhưng ngày nay hầu hết các ngân hàng trung ương cũng vận hành một loại hệ thống RTGS nào đó để quyết toán các lệnh thanh toán tức thời, và khách hàng ngày càng kỳ vọng các khoản thanh toán phải được thực hiện theo thời gian thực. Các hệ thống RTGS này hoạt động tối thiểu trong giờ hành chính, và nhiều hệ thống hiện vận hành 24x7, ít nhất là đối với các giao dịch nhỏ. Sự đánh đổi là các ngân hàng phải trích lập nhiều vốn hơn để đảm bảo mọi khoản thanh toán đều có thể được thực hiện ngay lập tức.

Vậy, quay trở lại ví dụ của chúng ta. Alice trả tiền cho Bob bằng cách nào nếu cả hai ngân hàng của họ đều tham gia một hệ thống RTGS?

Vì cả Bank A và Bank B đều nằm trên hệ thống RTGS của ngân hàng trung ương, ngân hàng trung ương sẽ thực hiện bút toán -$10/+$10 để trừ tiền khỏi tài khoản của Bank A và cộng vào tài khoản của Bank B. Đây chính là quá trình quyết toán (settlement) giữa hai ngân hàng, và theo thuật ngữ trong ngành, người ta nói rằng ngân hàng trung ương “thanh toán bù trừ” (clears) giao dịch đó. Tài khoản mà mỗi ngân hàng nắm giữ tại ngân hàng trung ương cho mục đích này đôi khi được gọi là tài khoản thanh toán bù trừ (clearing account) của họ.
