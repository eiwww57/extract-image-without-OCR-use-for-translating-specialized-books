Chữ ký số

Chữ ký số (digital signatures) được sử dụng rộng rãi trong Bitcoin và blockchain để tạo ra các giao dịch hợp lệ — tức là ‘ký’ lên thông điệp giao dịch nhằm chuyển coin từ tài khoản của bạn sang tài khoản của người khác.

Vậy xét về mặt mật mã học, chữ ký số là gì? À, ở đây chúng ta có thể cho phép mình tỉ mỉ, câu chữ một chút. Chữ ký số là một tập hợp con của chữ ký điện tử (electronic signatures), vốn có thể tồn tại dưới nhiều hình thức khác nhau.

![](image/BBB_Diagram3.png)

Một dạng chữ ký điện tử đơn giản chỉ là gõ tên bạn vào một ô trống:

![](image/basic-141.png)

Đây là chữ ký điện tử, nhưng không phải chữ ký số.

Một dạng chữ ký điện tử khác là hình ảnh trông giống chữ ký mực ướt (wet-ink signature) được chèn vào tài liệu:

![](image/Image10905.jpg)

Đây cũng là một chữ ký điện tử, nhưng không phải chữ ký số.

Vậy chữ ký số trông như thế nào? Tôi đã tạo một thông điệp ngắn chứa nội dung ‘Here is a message I want to sign’ [Đây là thông điệp tôi muốn ký] và ký nó bằng khóa PGP riêng tư (Private Key) mà tôi đã tạo trước đó. Đây là hình dạng của chữ ký đó:

![](image/basic-142.png)

Đó chính là một chữ ký số. Trông chẳng khác nào một chuỗi ký tự vô nghĩa. Vậy nó có gì đặc biệt? Và nó chứng minh được điều gì?

Chữ ký số được tạo ra bằng cách lấy thông điệp bạn muốn ký rồi áp dụng một công thức toán học cùng với Private Key của bạn. Bất kỳ ai biết khóa công khai (Public Key) của bạn đều có thể xác minh về mặt toán học rằng chữ ký này thực sự được tạo ra bởi người nắm giữ Private Key tương ứng (mà không cần biết bản thân Private Key đó).

Như vậy, bất kỳ ai cũng có thể xác thực độc lập rằng khối dữ liệu này đã được ký bởi người nắm giữ Private Key tương ứng với Public Key này.

Về bản chất:

![](image/basic-143.png)

Cách này ưu việt hơn chữ ký mực ướt trên giấy ở điểm nào? Vấn đề của chữ ký mực ướt là nó độc lập với dữ liệu được ký, và điều này dẫn đến hai rắc rối:

1. Không có cách nào biết được liệu tài liệu có bị chỉnh sửa trái phép sau khi bạn đã đặt chữ ký ở phía dưới hay không.

2. Chữ ký của bạn có thể dễ dàng bị sao chép và tái sử dụng cho các tài liệu khác mà bạn không hề hay biết.

Chữ ký mực ướt trên giấy của bạn là cố định và không thay đổi tùy theo nội dung được ký: khi bạn ký một tấm séc, một bức thư hay một văn bản, cốt lõi nằm ở chỗ chữ ký của bạn phải trông giống hệt nhau. Điều này khiến người khác cực kỳ dễ bắt chước! Xét về bảo mật thì đây thực sự là một cơ chế tệ hại!

Ngược lại, một chữ ký số chỉ có hiệu lực đối với đúng khối dữ liệu đó, nên không thể sao chép rồi dán xuống dưới một dữ liệu khác, và người khác cũng không thể tái sử dụng nó cho mục đích riêng của họ. Bất kỳ sự can thiệp, sửa đổi nào đối với thông điệp đều sẽ khiến chữ ký trở nên vô hiệu. Chữ ký số là một ‘bằng chứng’ dùng một lần cho thấy người nắm giữ Private Key thực sự đã phê duyệt chính xác thông điệp đó. Không một ai khác trên thế giới có thể tạo ra chữ ký số ấy ngoại trừ bạn, trừ khi họ có được Private Key của bạn.

Bây giờ, để giải thích sâu hơn một bước: quá trình toán học ‘ký’ lên một thông điệp bằng Private Key thực chất là một quá trình mã hóa (encryption). Bạn còn nhớ việc bạn mã hóa dữ liệu bằng Public Key rồi giải mã (decrypt) nó bằng Private Key chứ? Với một số lược đồ mật mã, bạn cũng có thể làm theo chiều ngược lại: mã hóa dữ liệu bằng Private Key và giải mã bằng Public Key. Do đó, quá trình xác thực thực chất là lấy chữ ký số rồi giải mã nó bằng Public Key đã được công bố rộng rãi, và kiểm tra xem kết quả giải mã có khớp với thông điệp được ký hay không.

Nhưng nếu thông điệp cần ký cực kỳ lớn, chẳng hạn hàng gigabyte dữ liệu thì sao? Tất nhiên bạn sẽ không muốn có một chữ ký số dài lê thê, vì làm vậy sẽ rất kém hiệu quả. Vì thế trong hầu hết các lược đồ ký số, thứ thực sự được ký bằng Private Key chính là giá trị băm (hash — giống như dấu vân tay) của thông điệp, nhằm tạo ra một chữ ký số có kích thước nhỏ gọn bất kể dữ liệu được ký lớn đến đâu.

Trang web Technet của Microsoft72 có một bản tóm tắt rất hay về điều này:

![](image/Image10916.jpg)

Như vậy, chữ ký số có thể được dùng để xác thực (authenticate) một giao dịch hoặc thông điệp, đồng thời đảm bảo tính toàn vẹn dữ liệu (data integrity) của thông điệp đó. Ngoài ra, trừ khi Private Key bị sao chép, về sau không thể nào chối cãi rằng ‘không phải tôi làm’ — thuộc tính này được gọi là ‘tính chống chối bỏ’ (non-repudiation) và mang lại sự an tâm cho cả hai bên tham gia giao dịch.

Chữ ký số được sử dụng trong các giao dịch blockchain vì chúng chứng minh quyền sở hữu tài khoản, và tính hợp lệ của một chữ ký số có thể được chứng minh bằng toán học ngay cả khi ngoại tuyến (offline), mà không cần hỏi ý kiến bất kỳ bên nào khác. Hãy so sánh điều này với ngân hàng truyền thống: khi bạn chỉ thị cho ngân hàng thực hiện một khoản thanh toán, trước tiên bạn phải xác thực danh tính bằng cách đăng nhập vào trang web của ngân hàng hoặc xuất trình giấy tờ tùy thân trực tiếp cho giao dịch viên. Nếu ngân hàng tin rằng bạn là chủ tài khoản, họ sẽ thay mặt bạn thực hiện chỉ thị đó. Trong một hệ thống blockchain — nơi được thiết kế có chủ đích để không có bất kỳ tổ chức nào đứng ra cung cấp hay duy trì tài khoản cho bạn — chữ ký số chính là bằng chứng then chốt trao cho bạn quyền thực hiện giao dịch.

Tại sao lại là Alice và Bob?

Trong mật mã học, hai cái tên xuất hiện gần như mọi lúc luôn là Alice và Bob. Tại sao vậy? Đây là hai nhân vật được Ron Rivest, Adi Shamir và Leonard Adleman sử dụng lần đầu tiên trong bài báo khoa học năm 1978 mang tên ‘A method for obtaining digital signatures and public key cryptosystems’ [Một phương pháp tạo chữ ký số và các hệ mật mã khóa công khai]73 để thay cho hai ký hiệu ‘A’ và ‘B’ khô khan. Kể từ đó, giới chuyên môn vẫn dùng những nhân vật này như một lời tri ân gửi tới các tác giả phát minh.

Nhưng khoan đã, vẫn còn nữa… Wikipedia74 có hẳn một danh sách các nhân vật thường dùng, và dưới đây là một vài cái tên mà tôi rất thích:

• Craig — kẻ bẻ khóa mật khẩu

• Eve — kẻ nghe lén

• Grace — chính phủ (thường được khắc họa với vai trò phản đối mật mã học)

• Mallory — kẻ tấn công xen giữa (man-in-the-middle) đầy ác ý

• Sybil — kẻ tấn công sử dụng hàng loạt bí danh (pseudonyms) để áp đảo Alice và Bob

Đấy, giờ thì bạn đã biết vì sao lúc nào cũng là Alice và Bob rồi nhé.
