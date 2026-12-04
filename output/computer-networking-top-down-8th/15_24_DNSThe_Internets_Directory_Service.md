Giờ hãy xét đường đi của một thông điệp thư điện tử khi được gửi từ Alice tới Bob. Ta vừa học rằng ở một điểm nào đó trên đường đi, thông điệp thư điện tử cần được gửi vào máy chủ thư của Bob. Việc này có thể được thực hiện đơn giản bằng cách để tác nhân người dùng của Alice gửi thông điệp trực tiếp tới máy chủ thư của Bob. Tuy nhiên, thường thì tác nhân người dùng bên gửi không đối thoại trực tiếp với máy chủ thư bên nhận. Thay vào đó, như Hình 2.16 cho thấy, tác nhân người dùng của Alice dùng SMTP hoặc HTTP để đưa thông điệp thư điện tử vào máy chủ thư của cô, rồi máy chủ thư của Alice dùng SMTP (với vai trò máy khách SMTP) chuyển tiếp thông điệp tới máy chủ thư của Bob. Vì sao cần quy trình hai bước? Chủ yếu vì nếu không chuyển tiếp qua máy chủ thư của Alice, tác nhân người dùng của Alice không có cách nào xử lý khi máy chủ thư đích không tới được. Bằng cách để Alice trước hết gửi thư vào máy chủ thư của chính cô, máy chủ thư đó có thể thử gửi lại thông điệp tới máy chủ thư của Bob nhiều lần — chẳng hạn cứ 30 phút một lần — cho đến khi máy chủ thư của Bob hoạt động trở lại. (Và nếu máy chủ thư của Alice sự cố, thì cô có thể nhờ quản trị hệ thống can thiệp!) Nhưng vẫn còn một mảnh ghép thiếu: người nhận như Bob, chạy tác nhân người dùng trên host cục bộ, lấy các thông điệp đang nằm trên máy chủ thư như thế nào? Lưu ý rằng tác nhân người dùng của Bob không thể dùng SMTP để lấy thông điệp, vì lấy thông điệp là thao tác *kéo* (pull), trong khi SMTP là giao thức *đẩy* (push). Hôm nay có hai cách phổ biến để Bob truy xuất thư từ máy chủ thư. Nếu Bob dùng thư điện tử trên Web hoặc ứng dụng điện thoại thông minh (chẳng hạn Gmail), tác nhân người dùng sẽ dùng HTTP để lấy thư. Trường hợp này đòi hỏi máy chủ thư của Bob có cả giao diện HTTP lẫn giao diện SMTP (để giao tiếp với máy chủ thư của Alice). Cách còn lại, thường dùng với ứng dụng thư như Microsoft Outlook, là dùng Giao thức truy cập thư Internet (Internet Mail Access Protocol — IMAP), được định nghĩa trong RFC 3501. Cả HTTP và IMAP đều cho phép Bob quản lý các thư mục được duy trì trên máy chủ thư của anh: Bob có thể chuyển thông điệp vào thư mục tự tạo, xóa thông điệp, đánh dấu quan trọng, v.v.

![Hình 2.16](images/fig_2_16.png)

*Hình 2.16 ♦ Các giao thức thư điện tử và thực thể giao tiếp của chúng*

Nhãn trên hình: SMTP; Máy chủ thư của Alice; Máy chủ thư của Bob; Tác nhân của Alice; Tác nhân của Bob; SMTP hoặc HTTP; HTTP hoặc IMAP.

# 2.4 DNS — Dịch vụ danh bạ của Internet

Chúng ta con người có thể được nhận diện theo nhiều cách. Ví dụ, ta có thể được nhận diện bằng tên trên giấy khai sinh. Ta có thể được nhận diện bằng số an sinh xã hội. Ta có thể được nhận diện bằng số bằng lái xe. Mỗi loại định danh đều có thể dùng để nhận ra con người, nhưng trong một ngữ cảnh cụ thể, một loại có thể phù hợp hơn loại khác. Ví dụ, máy tính tại IRS (cơ quan thuế nổi tiếng của Hoa Kỳ) thích dùng số an sinh xã hội cố định độ dài hơn là tên trên giấy khai sinh. Ngược lại, người bình thường thích tên trên giấy khai sinh vì dễ nhớ hơn số an sinh xã hội. (Thật vậy, bạn có tưởng tượng được việc nói: “Chào. Tên tôi là 132-67-9875. Xin được giới thiệu chồng tôi, 178-87-1146.” không?) Giống như con người có nhiều cách nhận diện, các host trên Internet cũng vậy. Một định danh của host là **tên host (hostname)**. Các tên host — chẳng hạn www.facebook.com, www.google.com, gaia.cs.umass.edu — dễ nhớ nên được con người ưa chuộng. Tuy nhiên, tên host hầu như không cho biết vị trí của host trong Internet. (Một tên host như www.eurecom.fr, kết thúc bằng mã quốc gia .fr, cho ta biết host có lẽ ở Pháp, nhưng không nói thêm nhiều.) Hơn nữa, vì tên host có thể gồm ký tự chữ–số độ dài biến đổi, chúng khó xử lý bởi router. Vì các lý do này, host còn được nhận diện bằng cái gọi là **địa chỉ IP (IP address)**. Ta sẽ bàn chi tiết địa chỉ IP ở Chương 4, nhưng hữu ích nếu nói vài điều ngắn gọn ngay bây giờ. Một địa chỉ IP gồm bốn byte và có cấu trúc phân cấp cứng. Địa chỉ IP trông như 121.7.106.83, mỗi dấu chấm tách một byte biểu diễn ở hệ thập phân từ 0 đến 255. Địa chỉ IP là phân cấp vì khi quét địa chỉ từ trái sang phải, ta thu được thông tin ngày càng cụ thể về vị trí host trong Internet (tức trong mạng nào, trong mạng các mạng). Tương tự, khi quét một địa chỉ bưu chính từ dưới lên trên, ta thu được thông tin ngày càng cụ thể về vị trí người nhận.

## 2.4.1 Các dịch vụ do DNS cung cấp

Ta vừa thấy có hai cách nhận diện một host — bằng tên host và bằng địa chỉ IP. Con người thích định danh tên host dễ nhớ; router thích địa chỉ IP có độ dài cố định và cấu trúc phân cấp. Để hòa giải hai ưu tiên này, ta cần một dịch vụ danh bạ dịch tên host sang địa chỉ IP. Đây là nhiệm vụ chính của **hệ thống phân giải tên miền (DNS)**. DNS vừa là (1) cơ sở dữ liệu phân tán được triển khai theo hệ phân cấp các máy chủ DNS, vừa là (2) giao thức tầng ứng dụng cho phép host truy vấn cơ sở dữ liệu phân tán đó. Các máy chủ DNS thường là máy UNIX chạy phần mềm Berkeley Internet Name Domain (BIND) [BIND 2020]. Giao thức DNS chạy trên UDP và dùng cổng 53. DNS thường được các giao thức tầng ứng dụng khác, gồm HTTP và SMTP, gọi để dịch tên host do người dùng cung cấp sang địa chỉ IP. Lấy ví dụ, xem điều gì xảy ra khi trình duyệt (tức máy khách HTTP), chạy trên host của một người dùng, yêu cầu URL www.someschool.edu/index.html. Để host người dùng có thể gửi thông điệp yêu cầu HTTP tới máy chủ Web www.someschool.edu, host đó trước hết phải lấy địa chỉ IP của www.someschool.edu. Việc này diễn ra như sau.

1. Cùng máy người dùng chạy phía máy khách của ứng dụng DNS.
2. Trình duyệt trích tên host, www.someschool.edu, từ URL và chuyển tên host cho phía máy khách của ứng dụng DNS.
3. Máy khách DNS gửi truy vấn chứa tên host tới một máy chủ DNS.
4. Máy khách DNS cuối cùng nhận phản hồi, trong đó có địa chỉ IP của tên host.
5. Khi trình duyệt đã nhận địa chỉ IP từ DNS, nó có thể khởi tạo kết nối TCP tới tiến trình máy chủ HTTP ở cổng 80 tại địa chỉ IP đó.

Từ ví dụ này ta thấy DNS làm tăng thêm độ trễ — đôi khi đáng kể — cho các ứng dụng Internet dùng nó. May mắn là, như ta bàn dưới đây, địa chỉ IP mong muốn thường đã được **lưu trong bộ nhớ đệm (cache)** tại một máy chủ DNS “gần”, giúp giảm lưu lượng mạng DNS cũng như độ trễ DNS trung bình. Ngoài dịch tên host sang địa chỉ IP, DNS còn cung cấp vài dịch vụ quan trọng khác:

- **Bí danh host (host aliasing).** Một host có tên host phức tạp có thể có một hoặc nhiều tên bí danh. Ví dụ, tên host relay1.west-coast.enterprise.com có thể có hai bí danh như enterprise.com và www.enterprise.com. Trong trường hợp này, relay1.west-coast.enterprise.com được gọi là **tên host chuẩn (canonical hostname)**. Tên bí danh, nếu có, thường dễ nhớ hơn tên chuẩn. Ứng dụng có thể gọi DNS để lấy tên host chuẩn cho một tên bí danh đã cho cùng địa chỉ IP của host.

- **Bí danh máy chủ thư (mail server aliasing).** Vì lý do hiển nhiên, rất mong muốn địa chỉ thư điện tử dễ nhớ. Ví dụ, nếu Bob có tài khoản Yahoo Mail, địa chỉ thư có thể đơn giản là bob@yahoo.com. Tuy nhiên, tên host của máy chủ thư Yahoo phức tạp và khó nhớ hơn nhiều so với yahoo.com (ví dụ tên chuẩn có thể là relay1.west-coast.yahoo.com). Ứng dụng thư có thể gọi DNS để lấy tên host chuẩn cho tên bí danh cùng địa chỉ IP của host. Thật vậy, **bản ghi MX** (xem bên dưới) cho phép máy chủ thư và máy chủ Web của một công ty dùng cùng tên host bí danh; ví dụ máy chủ Web và máy chủ thư của công ty đều có thể gọi là enterprise.com.

- **Phân phối tải (load distribution).** DNS còn được dùng để phân phối tải giữa các máy chủ nhân bản, chẳng hạn máy chủ Web nhân bản. Các site bận như cnn.com được nhân bản trên nhiều máy chủ, mỗi máy chủ chạy trên một hệ thống đầu cuối khác nhau và mỗi máy có địa chỉ IP khác. Đối với máy chủ Web nhân bản, một tập địa chỉ IP được gắn với một tên host bí danh. Cơ sở dữ liệu DNS chứa tập địa chỉ IP này. Khi máy khách truy vấn DNS cho tên được ánh xạ tới một tập địa chỉ, máy chủ trả lời cả tập địa chỉ IP nhưng **xoay vòng (rotate)** thứ tự địa chỉ trong mỗi phản hồi. Vì máy khách thường gửi thông điệp yêu cầu HTTP tới địa chỉ IP đứng đầu trong tập, việc xoay vòng DNS phân tán lưu lượng giữa các máy chủ nhân bản. Xoay vòng DNS cũng được dùng cho thư điện tử để nhiều máy chủ thư có thể dùng chung một tên bí danh. Các công ty phân phối nội dung như Akamai còn dùng DNS theo cách tinh vi hơn [Dilley 2002] để phân phối nội dung Web (xem Mục 2.6.3).

DNS được quy định trong RFC 1034 và RFC 1035, và được cập nhật trong nhiều RFC bổ sung. Đây là hệ thống phức tạp; ta chỉ chạm tới các khía cạnh then chốt của vận hành ở đây. Người đọc quan tâm có thể xem các RFC này và sách của Albitz và Liu [Albitz 1993]; xem thêm bài hồi tưởng [Mockapetris 1988] mô tả hay về cái gì và vì sao của DNS, và [Mockapetris 2005].

## 2.4.2 Tổng quan về cách DNS hoạt động

Ta trình bày tổng quan mức cao về cách DNS hoạt động, tập trung vào dịch vụ dịch tên host sang địa chỉ IP. Giả sử một ứng dụng nào đó (chẳng hạn trình duyệt Web hoặc ứng dụng thư), chạy trên host người dùng, cần dịch tên host sang địa chỉ IP. Ứng dụng sẽ gọi phía máy khách của DNS, chỉ định tên host cần dịch. (Trên nhiều máy UNIX, `gethostbyname()` là lời gọi hàm mà ứng dụng dùng để thực hiện dịch.) DNS trên host người dùng sau đó tiếp quản việc gửi thông điệp truy vấn vào mạng.

> **DNS: Các chức năng mạng then chốt qua mô hình máy khách–máy chủ**
>
> Giống HTTP, FTP và SMTP, giao thức DNS là giao thức tầng ứng dụng vì nó (1) chạy giữa các hệ thống đầu cuối giao tiếp theo mô hình máy khách–máy chủ và (2) dựa vào giao thức vận chuyển đầu cuối–đầu cuối bên dưới để truyền thông điệp DNS giữa các hệ thống đầu cuối. Tuy nhiên, theo nghĩa khác, vai trò của DNS khác hẳn Web, truyền tệp và thư điện tử. Không giống các ứng dụng đó, DNS không phải ứng dụng người dùng tương tác trực tiếp. Thay vào đó, DNS cung cấp một chức năng lõi của Internet — cụ thể là dịch tên host sang địa chỉ IP tương ứng, phục vụ ứng dụng người dùng và phần mềm khác trên Internet. Ta đã lưu ý ở Mục 1.2 rằng phần lớn độ phức tạp trong kiến trúc Internet nằm ở “biên” mạng. DNS, triển khai quá trình dịch tên–địa chỉ then chốt bằng máy khách và máy chủ ở biên mạng, là một ví dụ nữa của triết lý thiết kế đó.

Mọi thông điệp truy vấn và phản hồi DNS được gửi trong các datagram UDP tới cổng 53. Sau một khoảng trễ, từ vài mili giây đến vài giây, DNS trên host người dùng nhận thông điệp phản hồi DNS cung cấp ánh xạ mong muốn. Ánh xạ này được chuyển cho ứng dụng gọi DNS. Như vậy, từ góc nhìn ứng dụng gọi trên host người dùng, DNS là một hộp đen cung cấp dịch vụ dịch đơn giản, thẳng thắn. Nhưng thực tế, hộp đen triển khai dịch vụ này rất phức tạp, gồm số lượng lớn máy chủ DNS phân bố khắp thế giới cùng giao thức tầng ứng dụng quy định cách máy chủ DNS và host truy vấn giao tiếp.

Một thiết kế DNS đơn giản có thể là một máy chủ DNS duy nhất chứa mọi ánh xạ. Trong thiết kế tập trung này, máy khách chỉ cần chuyển mọi truy vấn tới máy chủ DNS duy nhất đó, và máy chủ DNS trả lời trực tiếp cho máy khách truy vấn. Dù sự đơn giản của thiết kế hấp dẫn, nó không phù hợp với Internet ngày nay với số lượng host khổng lồ (và ngày càng tăng). Các vấn đề của thiết kế tập trung gồm:

- **Điểm lỗi đơn lẻ (single point of failure — SPOF).** Nếu máy chủ DNS sự cố, cả Internet cũng sự cố theo!

- **Khối lượng lưu lượng.** Một máy chủ DNS duy nhất phải xử lý mọi truy vấn DNS (cho mọi yêu cầu HTTP và thông điệp thư từ hàng trăm triệu host).

- **Cơ sở dữ liệu tập trung ở xa.** Một máy chủ DNS duy nhất không thể “gần” mọi máy khách truy vấn. Nếu đặt máy chủ duy nhất ở New York City, mọi truy vấn từ Australia phải đi nửa vòng Trái đất, có thể qua các liên kết chậm và tắc nghẽn, gây trễ đáng kể.

- **Bảo trì.** Máy chủ DNS duy nhất phải giữ bản ghi cho mọi host Internet. Cơ sở dữ liệu tập trung vừa khổng lồ vừa phải cập nhật thường xuyên cho mỗi host mới.

Tóm lại, cơ sở dữ liệu tập trung trên một máy chủ DNS đơn lẻ không mở rộng được. Do đó, DNS được thiết kế phân tán. Thật vậy, DNS là ví dụ điển hình về cách triển khai cơ sở dữ liệu phân tán trên Internet.

### Cơ sở dữ liệu phân cấp, phân tán

Để giải quyết vấn đề quy mô, DNS dùng rất nhiều máy chủ, tổ chức phân cấp và phân bố trên thế giới. Không máy chủ DNS nào có mọi ánh xạ cho mọi host trên Internet. Thay vào đó, các ánh xạ được phân tán trên các máy chủ DNS. Xấp xỉ đầu tiên, có ba lớp máy chủ DNS — **máy chủ DNS gốc (root DNS servers)**, máy chủ DNS miền cấp cao nhất (**top-level domain — TLD**), và **máy chủ DNS có thẩm quyền (authoritative DNS servers)** — tổ chức theo hệ phân cấp như Hình 2.17. Để hiểu ba lớp máy chủ này tương tác thế nào, giả sử máy khách DNS muốn xác định địa chỉ IP cho tên host www.amazon.com. Xấp xỉ đầu tiên, các sự kiện sau sẽ diễn ra. Máy khách trước hết liên hệ một trong các máy chủ gốc; máy chủ gốc trả về địa chỉ IP của các máy chủ TLD cho miền cấp cao com. Máy khách sau đó liên hệ một trong các máy chủ TLD này; máy chủ TLD trả về địa chỉ IP của máy chủ có thẩm quyền cho amazon.com. Cuối cùng, máy khách liên hệ một trong các máy chủ có thẩm quyền cho amazon.com; máy chủ đó trả về địa chỉ IP cho tên host www.amazon.com. Ta sẽ sớm xem chi tiết quá trình tra cứu DNS này. Trước hết, hãy xem kỹ hơn ba lớp máy chủ DNS:

- **Máy chủ DNS gốc.** Có hơn 1000 **thể hiện (instance)** máy chủ gốc rải rác khắp thế giới, như Hình 2.18. Các máy chủ gốc này là bản sao của 13 máy chủ gốc khác nhau, do 12 tổ chức quản lý và phối hợp qua Cơ quan Quản lý Số Internet (Internet Assigned Numbers Authority — IANA) [IANA 2020]. Danh sách đầy đủ máy chủ tên gốc, cùng tổ chức quản lý và địa chỉ IP, có tại [Root Servers 2020]. Máy chủ tên gốc cung cấp địa chỉ IP của các máy chủ TLD.

- **Máy chủ DNS TLD.** Với mỗi miền cấp cao — com, org, net, edu, gov và mọi miền cấp cao theo quốc gia như uk, fr, ca, jp — có một máy chủ TLD (hoặc cụm máy chủ). Công ty Verisign Global Registry Services duy trì máy chủ TLD cho miền com; công ty Educause duy trì máy chủ TLD cho miền edu. Hạ tầng mạng hỗ trợ một TLD có thể lớn và phức tạp; xem [Osterweil 2012] để có tổng quan hay về mạng Verisign. Danh sách mọi miền cấp cao có tại [TLD list 2020]. Máy chủ TLD cung cấp địa chỉ IP của các máy chủ DNS có thẩm quyền.

- **Máy chủ DNS có thẩm quyền.** Mọi tổ chức có host truy cập công khai (như máy chủ Web và máy chủ thư) trên Internet phải cung cấp bản ghi DNS công khai ánh xạ tên các host đó sang địa chỉ IP. Máy chủ DNS có thẩm quyền của tổ chức lưu các bản ghi DNS này. Tổ chức có thể tự triển khai máy chủ có thẩm quyền để giữ bản ghi; hoặc trả phí để lưu bản ghi trên máy chủ có thẩm quyền của nhà cung cấp dịch vụ. Hầu hết trường đại học và công ty lớn triển khai và duy trì máy chủ có thẩm quyền **chính (primary)** và **phụ (secondary)** (dự phòng).

![Hình 2.17](images/fig_2_17.png)

*Hình 2.17 ♦ Một phần hệ phân cấp các máy chủ DNS*

Nhãn trên hình: Máy chủ DNS com; Máy chủ DNS org; Máy chủ DNS edu; Máy chủ DNS nyu.edu; Máy chủ DNS facebook.com; Máy chủ DNS amazon.com; Máy chủ DNS pbs.org; Máy chủ DNS umass.edu; Máy chủ DNS gốc.

Máy chủ gốc, TLD và có thẩm quyền đều thuộc hệ phân cấp máy chủ DNS, như Hình 2.17. Còn một loại máy chủ DNS quan trọng khác gọi là **máy chủ DNS cục bộ (local DNS server)**. Máy chủ DNS cục bộ không thuộc nghiêm ngặt hệ phân cấp nhưng vẫn trung tâm trong kiến trúc DNS. Mỗi ISP — ISP dân cư hoặc ISP tổ chức — có một máy chủ DNS cục bộ (còn gọi là máy chủ tên mặc định). Khi host kết nối tới ISP, ISP cung cấp cho host một hoặc nhiều địa chỉ IP của máy chủ DNS cục bộ (thường qua DHCP, sẽ bàn ở Chương 4). Bạn có thể dễ dàng xác định địa chỉ IP máy chủ DNS cục bộ bằng cửa sổ trạng thái mạng trên Windows hoặc UNIX. Máy chủ DNS cục bộ của host thường “gần” host. Với ISP tổ chức, máy chủ DNS cục bộ có thể cùng LAN với host; với ISP dân cư, thường cách host không quá vài router. Khi host gửi truy vấn DNS, truy vấn được gửi tới máy chủ DNS cục bộ, máy chủ này đóng vai trò ủy quyền, chuyển tiếp truy vấn vào hệ phân cấp máy chủ DNS, như ta sẽ bàn chi tiết hơn bên dưới.

Xem một ví dụ đơn giản. Giả sử host cse.nyu.edu cần địa chỉ IP của gaia.cs.umass.edu. Giả sử máy chủ DNS cục bộ của NYU cho cse.nyu.edu là dns.nyu.edu và một máy chủ DNS có thẩm quyền cho gaia.cs.umass.edu là dns.umass.edu.

![Hình 2.18](images/fig_2_18.png)

*Hình 2.18 ♦ Các máy chủ DNS gốc năm 2020*

Nhãn trên hình: Máy chủ 0; Máy chủ 1–10; Máy chủ 11–20; Máy chủ 21+; Chú thích.

Như Hình 2.19, host cse.nyu.edu trước hết gửi thông điệp truy vấn DNS tới máy chủ DNS cục bộ dns.nyu.edu. Thông điệp truy vấn chứa tên host cần dịch, gaia.cs.umass.edu. Máy chủ DNS cục bộ chuyển tiếp truy vấn tới một máy chủ DNS gốc. Máy chủ gốc ghi nhận hậu tố edu và trả cho máy chủ cục bộ danh sách địa chỉ IP của các máy chủ TLD phụ trách edu. Máy chủ DNS cục bộ gửi lại truy vấn tới một trong các máy chủ TLD. Máy chủ TLD ghi nhận hậu tố umass.edu và phản hồi bằng địa chỉ IP của máy chủ DNS có thẩm quyền cho Đại học Massachusetts, dns.umass.edu. Cuối cùng, máy chủ DNS cục bộ gửi lại truy vấn trực tiếp tới dns.umass.edu; máy chủ này trả về địa chỉ IP của gaia.cs.umass.edu.

![Hình 2.19](images/fig_2_19.png)

*Hình 2.19 ♦ Tương tác giữa các máy chủ DNS*

Nhãn trên hình: Host yêu cầu cse.nyu.edu; Máy chủ DNS cục bộ dns.nyu.edu; Máy chủ DNS TLD; Máy chủ DNS gốc; Máy chủ DNS có thẩm quyền dns.umass.edu; gaia.cs.umass.edu; (các bước 1–8).

Lưu ý trong ví dụ này, để lấy ánh xạ cho một tên host, tám thông điệp DNS đã được gửi: bốn truy vấn và bốn phản hồi! Ta sẽ sớm thấy bộ nhớ đệm DNS giảm lưu lượng truy vấn này thế nào.

Ví dụ trước giả định máy chủ TLD biết máy chủ DNS có thẩm quyền cho tên host. Nói chung, điều này không luôn đúng. Thay vào đó, máy chủ TLD có thể chỉ biết một máy chủ DNS trung gian, rồi máy chủ trung gian đó mới biết máy chủ có thẩm quyền cho tên host. Ví dụ, giả sử Đại học Massachusetts có máy chủ DNS cho trường, dns.umass.edu. Giả sử mỗi khoa có máy chủ DNS riêng và mỗi máy chủ khoa có thẩm quyền cho mọi host trong khoa. Trong trường hợp này, khi máy chủ trung gian dns.umass.edu nhận truy vấn cho host có tên host kết thúc bằng cs.umass.edu, nó trả cho dns.nyu.edu địa chỉ IP của dns.cs.umass.edu — máy chủ có thẩm quyền cho mọi tên host kết thúc bằng cs.umass.edu. Máy chủ DNS cục bộ dns.nyu.edu gửi truy vấn tới máy chủ có thẩm quyền; máy chủ đó trả ánh xạ mong muốn cho máy chủ cục bộ, rồi máy chủ cục bộ trả ánh xạ cho host yêu cầu. Trong trường hợp này, tổng cộng 10 thông điệp DNS được gửi! Ví dụ ở Hình 2.19 dùng cả **truy vấn đệ quy (recursive query)** và **truy vấn lặp (iterative query)**. Truy vấn từ cse.nyu.edu tới dns.nyu.edu là truy vấn đệ quy, vì truy vấn yêu cầu dns.nyu.edu lấy ánh xạ thay mặt host. Ba truy vấn tiếp theo là truy vấn lặp, vì mọi phản hồi được trả trực tiếp cho dns.nyu.edu. Về lý thuyết, mọi truy vấn DNS có thể đệ quy hoặc lặp. Ví dụ, Hình 2.20 cho chuỗi truy vấn DNS mà mọi truy vấn đều đệ quy. Trên thực tế, truy vấn thường theo mẫu Hình 2.19: truy vấn từ host yêu cầu tới máy chủ DNS cục bộ là đệ quy, các truy vấn còn lại là lặp.

### Bộ nhớ đệm DNS

Thảo luận trước đây bỏ qua **bộ nhớ đệm DNS (DNS caching)** — tính năng cực kỳ quan trọng của DNS. Thực tế, DNS khai thác mạnh bộ nhớ đệm để cải thiện độ trễ và giảm số thông điệp DNS nảy qua lại trên Internet. Ý tưởng rất đơn giản: trong chuỗi truy vấn, khi máy chủ DNS nhận phản hồi DNS (chứa ví dụ ánh xạ tên host sang địa chỉ IP), nó có thể **lưu cache** ánh xạ trong bộ nhớ cục bộ. Ví dụ, trong Hình 2.19, mỗi lần máy chủ DNS cục bộ dns.nyu.edu nhận phản hồi từ một máy chủ DNS nào đó, nó có thể cache mọi thông tin trong phản hồi. Nếu cặp tên host/địa chỉ IP được cache trong máy chủ DNS và có truy vấn khác tới cùng tên host, máy chủ có thể cung cấp địa chỉ IP mong muốn dù không có thẩm quyền cho tên host đó. Vì host và ánh xạ giữa tên host và địa chỉ IP không hề bền vững vĩnh viễn, máy chủ DNS loại bỏ thông tin cache sau một khoảng thời gian (thường đặt là hai ngày). Ví dụ, giả sử host apricot.nyu.edu truy vấn dns.nyu.edu lấy địa chỉ IP cho tên host cnn.com. Vài giờ sau, host NYU khác, kiwi.nyu.edu, cũng truy vấn dns.nyu.edu với cùng tên host. Nhờ cache, máy chủ DNS cục bộ có thể trả ngay địa chỉ IP của cnn.com cho host thứ hai mà không cần truy vấn máy chủ DNS khác. Máy chủ DNS cục bộ còn có thể cache địa chỉ IP của các máy chủ TLD, cho phép bỏ qua máy chủ DNS gốc trong chuỗi truy vấn. Thật vậy, nhờ cache, máy chủ gốc chỉ tham gia một phần rất nhỏ các truy vấn DNS.

![Hình 2.20](images/fig_2_20.png)

*Hình 2.20 ♦ Truy vấn đệ quy trong DNS*

Nhãn trên hình: Host yêu cầu cse.nyu.edu; Máy chủ DNS cục bộ dns.nyu.edu; Máy chủ DNS TLD; Máy chủ DNS gốc; Máy chủ DNS có thẩm quyền dns.umass.edu; gaia.cs.umass.edu; (các bước 1–8).

## 2.4.3 Bản ghi và thông điệp DNS

Các máy chủ DNS cùng triển khai cơ sở dữ liệu phân tán DNS lưu **bản ghi tài nguyên (resource record — RR)**, gồm các RR ánh xạ tên host sang địa chỉ IP. Mỗi thông điệp phản hồi DNS mang một hoặc nhiều bản ghi tài nguyên. Ở mục này và mục kế tiếp, ta tổng quan ngắn về bản ghi tài nguyên và thông điệp DNS; chi tiết hơn có trong [Albitz 1993] hoặc các RFC DNS [RFC 1034; RFC 1035].

Một bản ghi tài nguyên là bộ bốn trường sau:

```
(Name, Value, Type, TTL)
```

**TTL** là thời gian sống (*time to live*) của bản ghi tài nguyên; nó quyết định khi nào bản ghi nên bị gỡ khỏi cache. Trong các ví dụ bản ghi dưới đây, ta bỏ qua trường TTL. Ý nghĩa của Name và Value phụ thuộc Type:

- Nếu Type=A, Name là tên host và Value là địa chỉ IP của tên host đó. Bản ghi Type A cung cấp ánh xạ tên host–địa chỉ IP chuẩn. Ví dụ: (relay1.bar.foo.com, 145.37.93.126, A) là bản ghi Type A.

- Nếu Type=NS, Name là một miền (domain, chẳng hạn foo.com) và Value là tên host của máy chủ DNS có thẩm quyền biết cách lấy địa chỉ IP cho host trong miền. Bản ghi này dùng để định tuyến truy vấn DNS tiếp theo dọc chuỗi truy vấn. Ví dụ: (foo.com, dns.foo.com, NS) là bản ghi Type NS.

- Nếu Type=CNAME, Value là tên host chuẩn cho tên host bí danh Name. Bản ghi này cho host truy vấn biết tên chuẩn của một tên host. Ví dụ: (foo.com, relay1.bar.foo.com, CNAME) là bản ghi CNAME.

- Nếu Type=MX, Value là tên chuẩn của máy chủ thư có tên bí danh Name. Ví dụ: (foo.com, mail.bar.foo.com, MX) là bản ghi MX. Bản ghi MX cho phép tên host máy chủ thư có bí danh đơn giản. Nhờ bản ghi MX, một công ty có thể dùng cùng tên bí danh cho máy chủ thư và cho một máy chủ khác (chẳng hạn máy chủ Web). Để lấy tên chuẩn của máy chủ thư, máy khách DNS truy vấn bản ghi MX; để lấy tên chuẩn của máy chủ khác, máy khách truy vấn bản ghi CNAME.

Nếu máy chủ DNS có thẩm quyền cho một tên host cụ thể, máy chủ đó sẽ chứa bản ghi Type A cho tên host. (Dù không có thẩm quyền, máy chủ vẫn có thể chứa bản ghi Type A trong cache.) Nếu máy chủ không có thẩm quyền cho tên host, máy chủ sẽ chứa bản ghi Type NS cho miền chứa tên host đó; đồng thời chứa bản ghi Type A cung cấp địa chỉ IP của máy chủ DNS trong trường Value của bản ghi NS. Ví dụ, giả sử máy chủ TLD edu không có thẩm quyền cho host gaia.cs.umass.edu. Máy chủ này sẽ chứa bản ghi cho miền chứa host, ví dụ (umass.edu, dns.umass.edu, NS). Máy chủ TLD edu cũng chứa bản ghi Type A ánh xạ dns.umass.edu sang địa chỉ IP, ví dụ (dns.umass.edu, 128.119.40.111, A).

### Thông điệp DNS

Trước đó trong mục này, ta đã nhắc tới thông điệp truy vấn và phản hồi DNS. Đó là hai loại thông điệp DNS duy nhất. Hơn nữa, cả truy vấn và phản hồi đều cùng định dạng, như Hình 2.21. Ngữ nghĩa các trường trong thông điệp DNS như sau:

- **12 byte đầu** là phần tiêu đề (header), gồm nhiều trường. Trường đầu là số 16 bit định danh truy vấn. Định danh này được sao vào thông điệp phản hồi, giúp máy khách ghép phản hồi nhận được với truy vấn đã gửi. Trường cờ (flag) có nhiều cờ. Cờ truy vấn/phản hồi 1 bit cho biết thông điệp là truy vấn (0) hay phản hồi (1). Cờ có thẩm quyền 1 bit được đặt trong phản hồi khi máy chủ DNS là máy chủ có thẩm quyền cho tên được truy vấn. Cờ mong muốn đệ quy 1 bit được đặt khi máy khách (host hoặc máy chủ DNS) muốn máy chủ DNS thực hiện đệ quy khi không có bản ghi. Cờ đệ quy khả dụng 1 bit được đặt trong phản hồi nếu máy chủ DNS hỗ trợ đệ quy. Trong tiêu đề còn có bốn trường *number-of* chỉ số lần xuất hiện của bốn loại phần dữ liệu theo sau tiêu đề.

- **Phần câu hỏi (question)** chứa thông tin về truy vấn đang thực hiện, gồm (1) trường name chứa tên đang được truy vấn, và (2) trường type chỉ loại câu hỏi về tên — ví dụ địa chỉ host gắn với tên (Type A) hay máy chủ thư cho tên (Type MX).

![Hình 2.21](images/fig_2_21.png)

*Hình 2.21 ♦ Định dạng thông điệp DNS*

Nhãn trên hình: Identification; Flags; Number of questions; Number of answer RRs; Number of authority RRs; Number of additional RRs; Questions; Answers; Authority; Additional information; Name, type fields for a query; 12 bytes; RRs in response to query; Records for authoritative servers; Additional “helpful” info that may be used.

- Trong phản hồi từ máy chủ DNS, **phần câu trả lời (answer)** chứa các bản ghi tài nguyên cho tên được truy vấn ban đầu. Trong mỗi bản ghi tài nguyên có Type (ví dụ A, NS, CNAME, MX), Value và TTL. Một phản hồi có thể trả nhiều RR trong phần answer, vì một tên host có thể có nhiều địa chỉ IP (ví dụ với máy chủ Web nhân bản, như đã bàn trước đó trong mục này).

- **Phần thẩm quyền (authority)** chứa bản ghi của các máy chủ có thẩm quyền khác.

- **Phần bổ sung (additional)** chứa các bản ghi hữu ích khác. Ví dụ, trường answer trong phản hồi cho truy vấn MX chứa bản ghi tài nguyên cung cấp tên host chuẩn của máy chủ thư. Phần additional chứa bản ghi Type A cung cấp địa chỉ IP cho tên host chuẩn của máy chủ thư.

Bạn có muốn gửi thông điệp truy vấn DNS trực tiếp từ host bạn đang dùng tới một máy chủ DNS nào đó không? Việc này có thể làm dễ dàng với chương trình **nslookup**, có sẵn trên hầu hết nền tảng Windows và UNIX. Ví dụ, từ host Windows, mở Command Prompt và gọi nslookup bằng cách gõ `nslookup`. Sau khi gọi nslookup, bạn có thể gửi truy vấn DNS tới bất kỳ máy chủ DNS nào (gốc, TLD hoặc có thẩm quyền). Sau khi nhận thông điệp phản hồi từ máy chủ DNS, nslookup hiển thị các bản ghi trong phản hồi (ở định dạng đọc được). Thay vì chạy nslookup trên host của bạn, bạn có thể truy cập một trong nhiều trang Web cho phép dùng nslookup từ xa. (Chỉ cần gõ “nslookup” vào công cụ tìm kiếm và bạn sẽ tới một trong các trang đó.) Bài lab Wireshark DNS ở cuối chương này cho phép bạn khám phá DNS chi tiết hơn nhiều.

### Chèn bản ghi vào cơ sở dữ liệu DNS

Thảo luận trên tập trung vào cách lấy bản ghi từ cơ sở dữ liệu DNS. Bạn có thể thắc mắc bản ghi được đưa vào cơ sở dữ liệu ban đầu như thế nào. Hãy xem việc này trong bối cảnh một ví dụ cụ thể. Giả sử bạn vừa thành lập startup mới gọi là Network Utopia. Việc đầu tiên bạn chắc chắn muốn làm là đăng ký tên miền networkutopia.com tại một **nhà đăng ký (registrar)**. Nhà đăng ký là thực thể thương mại xác minh tính duy nhất của tên miền, nhập tên miền vào cơ sở dữ liệu DNS (như bàn dưới đây) và thu một khoản phí nhỏ. Trước năm 1999, một nhà đăng ký duy nhất, Network Solutions, có độc quyền đăng ký tên miền com, net và org. Giờ có nhiều nhà đăng ký cạnh tranh khách hàng, và Tổ chức Internet Corporation for Assigned Names and Numbers (ICANN) cấp chứng nhận cho các nhà đăng ký. Danh sách đầy đủ nhà đăng ký được chứng nhận có tại http://www.internic.net. Khi bạn đăng ký networkutopia.com với một nhà đăng ký, bạn cũng cần cung cấp tên và địa chỉ IP của máy chủ DNS có thẩm quyền chính và phụ. Giả sử tên và địa chỉ IP là dns1.networkutopia.com, dns2.networkutopia.com, 212.2.212.1 và 212.212.212.2. Cho mỗi hai máy chủ DNS có thẩm quyền này,

> **Tập trung vào an ninh: Các lỗ hổng DNS**
>
> Ta đã thấy DNS là thành phần then chốt của hạ tầng Internet; nhiều dịch vụ quan trọng — gồm Web và thư điện tử — hầu như không thể hoạt động nếu không có DNS. Vì vậy ta tự hỏi: DNS có thể bị tấn công như thế nào? DNS có phải mục tiêu dễ bị hạ gục, kéo theo hầu hết ứng dụng Internet không? Loại tấn công đầu tiên người ta nghĩ tới là tấn công tràn **băng thông (bandwidth)** từ chối dịch vụ phân tán (distributed denial-of-service — DDoS) nhắm vào máy chủ DNS. Ví dụ, kẻ tấn công có thể cố gửi tới mỗi máy chủ DNS gốc một lượng lớn gói tin đến mức phần lớn truy vấn DNS hợp lệ không được trả lời. Một cuộc tấn công DDoS quy mô lớn nhắm máy chủ DNS gốc thực sự xảy ra ngày 21 tháng 10 năm 2002. Trong cuộc tấn công, kẻ tấn công lợi dụng botnet gửi hàng loạt thông điệp ICMP ping tới mỗi trong 13 địa chỉ IP gốc DNS. (Thông điệp ICMP được bàn ở Mục 5.6; hiện tại chỉ cần biết gói tin ICMP là loại datagram IP đặc biệt.) May mắn là cuộc tấn công quy mô lớn này gây thiệt hại tối thiểu, hầu như không ảnh hưởng trải nghiệm Internet của người dùng. Kẻ tấn công đã thành công dồn gói tin vào máy chủ gốc. Nhưng nhiều máy chủ DNS gốc được bảo vệ bằng bộ lọc gói tin, cấu hình luôn chặn mọi thông điệp ICMP ping hướng tới máy chủ gốc. Các máy chủ được bảo vệ này vì vậy thoát và hoạt động bình thường. Hơn nữa, hầu hết máy chủ DNS cục bộ cache địa chỉ IP của máy chủ miền cấp cao, cho phép quá trình truy vấn thường bỏ qua máy chủ DNS gốc. Một cuộc tấn công DDoS có thể hiệu quả hơn nhắm DNS là gửi một lượng lớn truy vấn DNS tới máy chủ miền cấp cao, ví dụ máy chủ xử lý miền .com. Gói tin truy vấn hướng tới máy chủ DNS khó lọc hơn; và máy chủ TLD không dễ bỏ qua như máy chủ gốc. Một cuộc tấn công như vậy nhắm nhà cung cấp dịch vụ TLD Dyn xảy ra ngày 21 tháng 10 năm 2016. Cuộc tấn công DDoS này thực hiện qua rất nhiều yêu cầu tra cứu DNS từ botnet gồm khoảng một trăm nghìn thiết bị IoT như máy in, camera IP, cổng residential và baby monitor bị nhiễm malware Mirai. Gần như cả ngày, Amazon, Twitter, Netflix, Github và Spotify bị ảnh hưởng. DNS còn có thể bị tấn công theo cách khác. Trong **tấn công người trung gian (man-in-the-middle attack)**, kẻ tấn công chặn truy vấn từ host và trả phản hồi giả. Trong **tấn công đầu độc DNS (DNS poisoning attack)**, kẻ tấn công gửi phản hồi giả tới máy chủ DNS, lừa máy chủ chấp nhận bản ghi giả vào cache. Một trong hai tấn công có thể được dùng, ví dụ, để chuyển hướng người dùng Web không hay biết tới trang Web của kẻ tấn công. **Phần mở rộng bảo mật DNS (DNS Security Extensions — DNSSEC)** [Gieben 2004; RFC 4033] đã được thiết kế và triển khai để chống các khai thác này. DNSSEC, phiên bản bảo mật của DNS, giải quyết nhiều tấn công có thể xảy ra và đang được chấp nhận rộng rãi trên Internet.