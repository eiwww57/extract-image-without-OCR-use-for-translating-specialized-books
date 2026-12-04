## 8.4 Xác thực điểm cuối

**Bảng 8.4** ♦ Một số trường đã chọn trong khóa công khai theo X.509 và RFC 1422

| Tên trường | Mô tả |
| :--- | :--- |
| Version | Số phiên bản đặc tả X.509 |
| Serial number | Mã định danh duy nhất do CA cấp cho một chứng chỉ |
| Signature | Chỉ rõ thuật toán CA dùng để ký chứng chỉ này |
| Issuer name | Danh tính của CA cấp chứng chỉ này, ở dạng tên phân biệt (DN) [RFC 4514] |
| Validity period | Thời điểm bắt đầu và kết thúc kỳ hiệu lực của chứng chỉ |
| Subject name | Danh tính thực thể có khóa công khai gắn với chứng chỉ này, ở dạng DN |
| Subject public key | Khóa công khai của chủ thể cùng chỉ báo thuật toán khóa công khai (và tham số thuật toán) sẽ dùng với khóa này |

![Hình 8.14](images/fig_8_14.png)

*Hình 8.14 ♦ Bob được cơ quan chứng thực chứng nhận khóa công khai của mình*

Nhãn trên hình: Chứng chỉ đã được CA ký của Bob, chứa khóa công khai $K_B^+$ của anh; Cơ quan chứng thực (CA) ($K_B^+$, B); Khóa riêng của CA, $K_{CA}^-$; Thuật toán mã hóa.

Xác thực điểm cuối (*end-point authentication*) là quá trình một thực thể chứng minh danh tính của mình với một thực thể khác qua mạng máy tính — ví dụ người dùng chứng minh danh tính với máy chủ thư điện tử. Là con người, chúng ta xác thực nhau bằng nhiều cách: nhận ra khuôn mặt khi gặp mặt, nhận ra giọng nói qua điện thoại, hoặc được nhân viên hải quan xác thực khi đối chiếu với ảnh trên hộ chiếu.

Trong mục này, chúng ta xem xét cách một bên có thể xác thực bên kia khi hai bên giao tiếp qua mạng. Ở đây ta tập trung vào việc xác thực một bên «sống» — tại đúng thời điểm giao tiếp đang diễn ra. Ví dụ cụ thể là người dùng tự xác thực với máy chủ thư điện tử. Đây là bài toán tinh tế khác với việc chứng minh một thông điệp nhận được trong quá khứ thực sự đến từ người gửi được cho là, như đã nghiên cứu ở Mục 8.3. Khi thực hiện xác thực qua mạng, các bên giao tiếp không thể dựa vào thông tin sinh trắc học như ngoại hình hay vân giọng. Ta sẽ thấy trong các case study sau rằng thường là các phần tử mạng như bộ định tuyến và tiến trình client/máy chủ phải xác thực lẫn nhau. Ở đây, xác thực chỉ có thể dựa trên thông điệp và dữ liệu trao đổi trong giao thức xác thực. Thông thường, giao thức xác thực chạy trước khi hai bên chạy giao thức khác (ví dụ giao thức truyền dữ liệu tin cậy, giao thức trao đổi thông tin định tuyến, hoặc giao thức thư điện tử). Giao thức xác thực trước hết thiết lập danh tính các bên cho đến khi cả hai hài lòng; chỉ sau khi xác thực các bên mới bắt tay vào công việc chính. Như khi phát triển giao thức truyền dữ liệu tin cậy (rdt) ở Chương 3, ở đây việc xây dựng lần lượt các phiên bản giao thức xác thực — ta gọi là *ap* (*authentication protocol*) — và chỉ ra lỗ hổng từng phiên bản sẽ rất hữu ích. (Nếu bạn thích cách tiến hóa thiết kế từng bước này, có thể xem thêm [Bryant 1988], kể một câu chuyện hư cấu giữa các nhà thiết kế hệ thống xác thực mạng mở và khám phá của họ về vô số vấn đề tinh tế.)

Giả sử Alice cần xác thực với Bob. Giao thức xác thực đơn giản nhất ta có thể tưởng tượng là Alice chỉ gửi cho Bob thông điệp nói cô là Alice. Giao thức này được minh họa ở Hình 8.15. Lỗ hổng ở đây rõ ràng — Bob không có cách nào biết chắc người gửi thông điệp «Tôi là Alice» thực sự là Alice. Ví dụ Trudy (kẻ xâm nhập) cũng có thể gửi thông điệp như vậy.

![Hình 8.15](images/fig_8_15.png)

*Hình 8.15 ♦ Giao thức ap1.0 và kịch bản thất bại*

Nhãn trên hình: Tôi là Alice; Alice; Bob; Trudy; Tôi là Alice.

### Giao thức xác thực ap2.0

Nếu Alice có địa chỉ mạng nổi tiếng (ví dụ địa chỉ IP) mà cô luôn dùng để giao tiếp, Bob có thể cố xác thực Alice bằng cách kiểm tra địa chỉ nguồn trên datagram IP mang thông điệp xác thực có khớp địa chỉ quen thuộc của Alice hay không. Trong trường hợp đó Alice được xác thực. Cách này có thể chặn kẻ xâm nhập rất kém hiểu mạng mạo danh Alice, nhưng không chặn được sinh viên quyết tâm đang học cuốn sách này — hay nhiều người khác! Từ phần mạng và tầng liên kết dữ liệu ta biết không khó lắm (ví dụ nếu có quyền truy cập mã nguồn hệ điều hành và tự dựng nhân hệ điều hành, như với Linux và một số hệ điều hành miễn phí khác) để tạo datagram IP, đặt bất kỳ địa chỉ nguồn IP nào ta muốn (ví dụ địa chỉ IP quen thuộc của Alice) vào datagram, rồi gửi datagram qua giao thức tầng liên kết tới bộ định tuyến nhảy đầu tiên. Từ đó, datagram có địa chỉ nguồn sai sẽ được chuyển tiếp đến Bob. Cách làm này, như Hình 8.16, là dạng **giả mạo IP** (*IP spoofing*). Giả mạo IP có thể tránh được nếu bộ định tuyến nhảy đầu của Trudy được cấu hình chỉ chuyển tiếp các datagram có địa chỉ nguồn IP của Trudy [RFC 2827]. Tuy nhiên, khả năng này không được triển khai hoặc thực thi ở khắp nơi. Vì vậy Bob sẽ ngốc nghếch nếu cho rằng quản trị mạng của Trudy (có thể chính là Trudy) đã cấu hình bộ định tuyến nhảy đầu của Trudy chỉ chuyển tiếp datagram có địa chỉ nguồn phù hợp.

![Hình 8.16](images/fig_8_16.png)

*Hình 8.16 ♦ Giao thức ap2.0 và kịch bản thất bại*

Nhãn trên hình: Tôi là Alice; Địa chỉ IP của Alice; Alice; Bob; Trudy; Tôi là Alice; Địa chỉ IP của Alice; Bob; Trudy.

### Giao thức xác thực ap3.0

Một cách xác thực kinh điển là dùng **mật khẩu bí mật** (*secret password*). Mật khẩu là bí mật dùng chung giữa bên xác thực và người được xác thực. Gmail, Facebook, telnet, FTP và nhiều dịch vụ khác dùng xác thực bằng mật khẩu. Trong giao thức ap3.0, Alice gửi mật khẩu bí mật của cô cho Bob, như Hình 8.17.

![Hình 8.17](images/fig_8_17.png)

*Hình 8.17 ♦ Giao thức ap3.0 và kịch bản thất bại*

Nhãn trên hình: Tôi là Alice, mật khẩu OK; Alice; Bob; Trudy; Tôi là Alice, mật khẩu OK; Bob; Trudy; Máy ghi; Khóa.

Vì mật khẩu được dùng rộng rãi, ta có thể nghĩ giao thức ap3.0 khá an toàn. Nếu vậy thì ta nhầm! Lỗ hổng an ninh ở đây rõ ràng. Nếu Trudy nghe lén giao tiếp của Alice, cô có thể học được mật khẩu của Alice. Đừng nghĩ điều này khó xảy ra: khi bạn Telnet tới máy khác và đăng nhập, mật khẩu đăng nhập được gửi không mã hóa tới máy chủ Telnet. Ai đó nối vào LAN của client hoặc máy chủ Telnet có thể **sniff** (đọc và lưu) mọi gói tin trên LAN và đánh cắp mật khẩu đăng nhập. Thật ra đây là cách nổi tiếng để đánh cắp mật khẩu (xem ví dụ [Jimenez 1997]). Mối đe dọa này rất thực, nên ap3.0 rõ ràng không đủ.

### Giao thức xác thực ap3.1

Ý tưởng tiếp theo để sửa ap3.0 tự nhiên là mã hóa mật khẩu. Nhờ mã hóa mật khẩu, ta có thể ngăn Trudy học mật khẩu của Alice. Nếu giả sử Alice và Bob chia sẻ khóa bí mật đối xứng $K_{A\text{-}B}$, Alice có thể mã hóa mật khẩu và gửi thông điệp nhận dạng «Tôi là Alice» cùng mật khẩu đã mã hóa cho Bob. Bob giải mã mật khẩu và, nếu mật khẩu đúng, xác thực Alice. Bob yên tâm khi xác thực Alice vì Alice không chỉ biết mật khẩu mà còn biết giá trị khóa bí mật dùng chung cần để mã hóa mật khẩu. Ta gọi giao thức này là ap3.1. Dù ap3.1 ngăn Trudy học mật khẩu của Alice, việc dùng mật mã ở đây không giải quyết bài toán xác thực. Bob chịu

tấn công phát lại (*playback attack*): Trudy chỉ cần nghe lén giao tiếp của Alice, ghi lại phiên bản mật khẩu đã mã hóa, rồi phát lại phiên bản đó cho Bob để giả làm Alice. Việc dùng mật khẩu mã hóa trong ap3.1 không khác biệt rõ rệt so với giao thức ap3.0 ở Hình 8.17.

### Giao thức xác thực ap4.0

Kịch bản thất bại ở Hình 8.17 xuất phát từ việc Bob không phân biệt được giữa lần xác thực gốc của Alice và lần phát lại sau đó của xác thực gốc đó. Nghĩa là Bob không biết Alice có đang «sống» (thực sự ở đầu kia kết nối ngay lúc đó) hay các thông điệp anh nhận chỉ là bản ghi phát lại của một lần xác thực trước của Alice. Người đọc (rất) tinh ý sẽ nhớ giao thức bắt tay TCP ba bước phải giải cùng bài toán — phía máy chủ của kết nối TCP không muốn chấp nhận kết nối nếu phân đoạn SYN nhận được là bản sao cũ (truyền lại) của phân đoạn SYN từ kết nối trước. Phía máy chủ TCP đã giải bài toán biết client có thực sự sống bằng cách nào? Nó chọn số thứ tự ban đầu chưa dùng trong thời gian rất dài, gửi số đó cho client, rồi chờ client trả lời bằng phân đoạn ACK chứa số đó. Ta có thể áp dụng cùng ý tưởng cho xác thực. **Nonce** là số mà giao thức chỉ dùng một lần trong đời — tức một khi đã dùng nonce đó, giao thức sẽ không bao giờ dùng lại số đó. Giao thức ap4.0 dùng nonce như sau:

1. Alice gửi thông điệp «Tôi là Alice» cho Bob.
2. Bob chọn một nonce $R$ và gửi cho Alice.
3. Alice mã hóa nonce bằng khóa bí mật đối xứng $K_{A\text{-}B}$ của Alice và Bob, rồi gửi nonce đã mã hóa $K_{A\text{-}B}(R)$ cho Bob. Như trong ap3.1, chính việc Alice biết $K_{A\text{-}B}$ và dùng nó để mã hóa một giá trị khiến Bob biết thông điệp nhận được do Alice tạo. Nonce đảm bảo Alice đang sống.
4. Bob giải mã thông điệp nhận được. Nếu nonce sau giải mã bằng nonce anh đã gửi cho Alice thì Alice được xác thực.

Giao thức ap4.0 được minh họa ở Hình 8.18. Nhờ dùng giá trị chỉ-dùng-một-lần $R$ rồi kiểm tra giá trị trả về $K_{A\text{-}B}(R)$, Bob có thể chắc Alice vừa đúng là người cô nói (vì cô biết giá trị khóa bí mật cần để mã hóa $R$) vừa đang sống (vì cô đã mã hóa nonce $R$ mà Bob vừa tạo). Việc dùng nonce và mật mã khóa đối xứng là nền tảng của ap4.0. Một câu hỏi tự nhiên: liệu ta có thể dùng nonce và mật mã khóa công khai (thay vì khóa đối xứng) để giải bài toán xác thực không? Vấn đề này được khám phá trong các bài tập cuối chương.

![Hình 8.18](images/fig_8_18.png)

*Hình 8.18 ♦ Giao thức ap4.0*

Nhãn trên hình: Alice; Bob; $R$; $K_{A\text{-}B}(R)$.