Mật mã đối xứng (Symmetric cryptography)

![](image/Image10795.jpg)

Mật mã bất đối xứng (Asymmetric cryptography)

![](image/Image10809.jpg)

Nguồn: Blog của Sachi Mani67

Như chúng ta đã thấy, một trong những vấn đề lớn nhất của mật mã đối xứng là làm thế nào để chia sẻ khóa ngay từ đầu khi mọi hình thức liên lạc đều bị nghe lén. Thật khó để chắc chắn rằng bạn có thể chia sẻ khóa giải mã (decryption key) với bạn mình mà không để những kẻ nghe lén cũng lấy được khóa đó. Với mật mã khóa công khai (public key cryptography), bạn phát tán khóa công khai (public key) của mình cho tất cả mọi người, chẳng cần bận tâm liệu những kẻ nghe lén có nhìn thấy nó hay không. Sau đó, bạn của bạn sẽ mã hóa thông điệp và gửi cho bạn. Chỉ mình bạn mới có thể giải mã được nó vì chỉ mình bạn nắm giữ khóa riêng tư (private key). Nếu một kẻ nghe lén chặn được thông điệp đã mã hóa, họ cũng không thể giải mã vì họ không có private key của bạn. Đây là một hệ thống tuyệt đẹp và là một bước cải tiến vượt bậc so với các cơ chế đối xứng, bởi bạn không bao giờ cần phải truyền đạt một khóa dùng chung hay khóa đồng nhất nào.

Vậy các khóa trông như thế nào? Có một số cơ chế khác nhau. PGP (Pretty Good Privacy) là một cơ chế ban đầu được phát triển vào thập niên 1990 dùng để mã hóa, giải mã và ký số (digitally signing) các thông điệp như email. Cơ chế này mạnh mẽ đến mức Chính phủ Hoa Kỳ không ưa nó và đã xếp nó vào danh mục Vũ khí (Munitions), tức một loại “Thiết bị Quân sự Phụ trợ” (Auxiliary Military Equipment), đồng nghĩa với việc bất kỳ ai bị phát hiện xuất khẩu nó ra khỏi nước Mỹ sẽ gặp rắc rối lớn. Phil Zimmermann, cha đẻ của PGP, đã tìm ra cách lách quy định này bằng việc xuất bản mã nguồn dưới dạng một cuốn sách bìa cứng, dựa trên quyền bảo hộ của Tu chính án Thứ nhất đối với việc xuất khẩu sách68. Sự kiện này đánh dấu đỉnh điểm căng thẳng giữa Chính phủ Hoa Kỳ và những cá nhân — hoàn toàn chính đáng — luôn tâm huyết với quyền riêng tư. Để tìm hiểu sâu hơn về câu chuyện này, tôi khuyên bạn nên đọc cuốn sách *Crypto* của Steven Levy, tác phẩm ghi lại lịch sử của PGP và cuộc cách mạng mật mã học.

Quay trở lại với public key và private key. Tôi đã tải xuống GPG Suite69, một bộ công cụ mã nguồn mở và miễn phí tuân thủ các chuẩn OpenPGP, rồi tự tạo một cặp khóa (keypair) mới. Dưới đây là hình dáng của public key và private key:

![](image/basic-127.png)

![](image/basic-128.png)

![](image/basic-129.png)

![](image/basic-130.png)

![](image/basic-131.png)

![](image/basic-132.png)

![](image/basic-133.png)

Tất nhiên, cặp khóa cụ thể này giờ đây đã trở nên vô dụng, vì tôi đã công khai cả hai khóa cho mọi người cùng thấy.

Đó là câu chuyện về PGP. Bitcoin sử dụng một cơ chế khác gọi là “ECDSA” — Thuật toán Chữ ký số Đường cong Elliptic (Elliptic Curve Digital Signature Algorithm). Cơ chế này hoạt động như sau:

• Chọn một số ngẫu nhiên nằm giữa 0 và $2^{256} - 1$ (viết đầy đủ ra sẽ có bảy mươi tám chữ số: 115, 792, 089, 237, 316, 195, 423, 570, 985, 008, 687, 907, 853, 269, 984, 665, 640, 564, 039, 457, 584, 007, 913, 129, 639, 935). Đây chính là private key của bạn.

• Thực hiện một vài phép toán ECDSA trên con số đó để tạo ra một public key. Các thuật toán ECDSA vốn rất phổ biến và có vô số công cụ hỗ trợ thực hiện những phép tính này.

Chỉ vậy thôi! Giờ bạn đã có một private key được chọn ngẫu nhiên và một public key được tạo ra bằng toán học từ khóa đó. Từ public key của mình, bạn có thể tạo ra địa chỉ Bitcoin (Bitcoin address) để công bố với cả thế giới, nhưng hãy đảm bảo rằng bạn không tiết lộ private key cho bất kỳ ai. Dù bạn có thể dễ dàng chuyển đổi private key thành public key bằng vài phép toán ECDSA, nhưng về mặt toán học, người khác hoàn toàn không thể “tính ngược” để suy ra private key từ public key của bạn.

Để xem một ví dụ thực tế, hãy truy cập trang www.bitaddress.org và di chuột qua lại một chút để tạo ra tính ngẫu nhiên. Tôi đã thử làm vậy và thu được kết quả sau:

![](image/Image10825.png)

Địa chỉ Bitcoin được suy xuất từ public key. Bằng cách dán private key vào mục “Wallet Details” (Chi tiết ví) trên trang web đó, bạn có thể xem toàn bộ các thông số chi tiết nhất, bao gồm cả public key và private key ở nhiều định dạng khác nhau:

![](image/Image10833.png)

Một lần nữa, tất nhiên cặp khóa này giờ đây đã vô dụng và tôi không khuyến khích bạn gửi bất kỳ đồng bitcoin nào vào đó đâu!

Vậy là bạn đã nắm được nguyên lý rồi đấy. Các địa chỉ Bitcoin (tài khoản) là sản phẩm suy xuất từ public key, và khi bạn thực hiện một giao dịch Bitcoin, bạn dùng private key của mình để ký, hay phê duyệt, giao dịch chuyển bitcoin từ tài khoản của bạn sang tài khoản của người khác. Hầu hết các hệ thống blockchain đều vận hành theo cách này. Các tài sản số (digital assets) được lưu giữ trong những tài khoản tạo nên từ public key, còn các private key tương ứng được dùng để ký những giao dịch chuyển đi.
