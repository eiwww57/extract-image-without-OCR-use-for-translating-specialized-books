Điểm chung của các công nghệ blockchain là gì?

Các blockchain thường bao gồm những khái niệm sau:

1. Kho lưu trữ dữ liệu (cơ sở dữ liệu) dùng để ghi nhận các thay đổi của dữ liệu. Cho đến nay, dữ liệu được lưu trữ phổ biến nhất vẫn là các giao dịch tài chính, nhưng bạn hoàn toàn có thể lưu trữ và ghi lại thay đổi của bất kỳ loại dữ liệu nào trong một blockchain.

2. Sao chép đồng bộ (replication) kho lưu trữ dữ liệu trên nhiều hệ thống theo thời gian thực. Các blockchain “phát quảng bá” (broadcast), chẳng hạn như Bitcoin và Ethereum, bảo đảm mọi dữ liệu đều được gửi tới tất cả các bên tham gia: ai cũng thấy được mọi thứ. Những công nghệ khác lại có tính chọn lọc hơn về nơi dữ liệu được gửi đến.

3. Kiến trúc mạng “ngang hàng” (peer-to-peer) thay vì kiến trúc máy khách – máy chủ (client-server). Dữ liệu có thể được “lan truyền” (gossip) tới các nút lân cận thay vì được phát đi từ một bộ điều phối duy nhất đóng vai trò nguồn dữ liệu chuẩn xác duy nhất (golden source).

4. Các phương pháp mật mã học như chữ ký số (digital signature) để chứng minh quyền sở hữu và tính xác thực, cùng các mã băm (hash) dùng để tham chiếu và đôi khi để quản lý quyền ghi dữ liệu.

Tôi thường mô tả công nghệ blockchain như “Một tập hợp các công nghệ, khá giống một túi gạch Lego”. Bạn có thể lấy những viên gạch khác nhau ra khỏi túi và lắp ghép chúng theo nhiều cách để tạo ra những kết quả khác nhau.

Đôi khi, khi thảo luận về các ứng dụng tiềm năng cụ thể của công nghệ này, chúng ta sẽ nghe thấy đoạn đối thoại sau:

“Nhưng bạn đâu cần đến blockchain để làm việc đó. Bạn chỉ cần dùng công nghệ truyền thống là được rồi!”

“Vậy bạn sẽ làm việc đó bằng cách nào?”

“À, thì một ít lưu trữ dữ liệu, một ít chia sẻ dữ liệu mạng ngang hàng, mật mã học để bảo đảm tính xác thực, các mã băm để bảo đảm mọi hành vi giả mạo dữ liệu đều lộ rõ, vân vân.”

“Nhưng bạn vừa mô tả đúng cách mà blockchain vận hành đấy!”

Vì vậy, bản thân blockchain không phải là một phát minh hoàn toàn mới, mà đúng hơn, chúng kết hợp những công nghệ sẵn có để tạo ra các năng lực mới.

Sự khác biệt giữa blockchain và cơ sở dữ liệu là gì?

Một cơ sở dữ liệu thông thường là hệ thống chỉ đơn thuần lưu trữ và truy xuất dữ liệu. Một nền tảng blockchain còn làm được nhiều hơn thế. Nó lưu trữ và truy xuất dữ liệu hiện có hệt như một cơ sở dữ liệu bình thường. Đồng thời, nó còn kết nối với các nút ngang hàng (peer) khác và lắng nghe dữ liệu mới, xác thực dữ liệu mới theo các quy tắc đã thống nhất từ trước, rồi lưu trữ và phát quảng bá dữ liệu mới đó tới các bên tham gia khác trong mạng để bảo đảm tất cả mọi người đều chia sẻ cùng một dữ liệu đã cập nhật. Và nó thực hiện quy trình này một cách liên tục, không cần sự can thiệp thủ công.

Sự khác biệt giữa cơ sở dữ liệu phân tán (distributed database) và sổ cái phân tán (distributed ledger) là gì?

Cơ sở dữ liệu sao chép (replicated database), nơi dữ liệu được sao chép theo thời gian thực sang nhiều máy để tăng khả năng chống chịu hoặc hiệu năng, không phải là điều mới mẻ. Cơ sở dữ liệu phân mảnh (sharded database), nơi khối lượng công việc và dung lượng lưu trữ được chia nhỏ (sharded), hay phân tán trên nhiều máy, thường nhằm tăng tốc độ và khả năng lưu trữ, cũng chẳng phải điều mới. Tuy nhiên, với sổ cái phân tán hay blockchain, các bên tham gia không cần phải tin tưởng lẫn nhau. Họ không vận hành dựa trên giả định rằng những người tham gia khác đang hành xử trung thực, nên mỗi bên đều tự mình kiểm tra mọi thứ. Richard Brown đã mô tả điều này trên blog202 của ông như một sự khác biệt về ranh giới tin cậy (trust boundary):

![](image/Image12161.png)

Cơ sở dữ liệu phân tán

![](image/Image12172.jpg)

Sổ cái phân tán
