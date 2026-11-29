Chúng ta nên bắt đầu từ đâu? Có rất nhiều loại tiền mã hóa (cryptocurrency), mỗi loại vận hành theo những quy tắc và cơ chế khác nhau, nên không dễ để đưa ra những nhận định khái quát thật sự chính xác: dù bạn mô tả tiền mã hóa theo cách nào, chắc chắn vẫn sẽ có ngoại lệ. Chẳng hạn, Bitcoin sử dụng một cơ chế gọi là ‘bằng chứng công việc (proof-of-work)’ để đảm bảo rằng bất kỳ ai (ít nhất là về mặt lý thuyết) cũng có thể thêm các khối (block) vào blockchain theo một nhịp độ nhất định mà không cần một tác nhân trung tâm điều phối quyền truy cập hay cấp phép. Bằng chứng công việc (PoW) tạo ra một cuộc cạnh tranh công bằng giữa những người thêm khối để giành quyền thêm khối mới. Cuộc cạnh tranh này tiêu tốn điện năng — rất nhiều điện năng75 — và đó là một lý do khiến một số người cho rằng Bitcoin gây lãng phí. Tuy nhiên, không phải mọi loại tiền mã hóa, và chắc chắn không phải mọi công nghệ blockchain, đều vận hành theo cách này. Vì vậy, việc vơ đũa cả nắm rằng ‘tiền mã hóa’ hay ‘blockchain’ đều ngốn nhiều năng lượng là thiếu chính xác và chẳng giúp ích gì. Chỉ vì Bitcoin hoạt động theo một cách nhất định không có nghĩa là mọi thứ khác cũng vậy.

Dù vậy, với tinh thần đó, chúng ta vẫn sẽ bắt đầu bằng việc xây dựng nền tảng vững chắc về cách Bitcoin vận hành, rồi sau đó mới đi sâu vào một số điểm khác biệt giữa Bitcoin với các loại tiền mã hóa khác cùng những giao thức (protocol) blockchain tương ứng của chúng (tất cả sẽ được giải thích rõ ràng — đừng lo!).

Bitcoin

Mọi người thường gọi Bitcoin là tiền tệ kỹ thuật số (digital currency), tiền ảo (virtual currency) hay tiền mã hóa, nhưng có lẽ sẽ dễ hiểu hơn nếu coi nó là một tài sản điện tử (electronic asset). Từ "tiền tệ" thường khiến người ta bị phân tâm khi cố tìm hiểu về Bitcoin. Họ hay bị mắc kẹt khi cố lý giải những khía cạnh của tiền tệ truyền thống vốn không áp dụng cho Bitcoin, chẳng hạn như cái gì bảo chứng cho nó (chẳng có gì cả) và ai ấn định lãi suất (không có lãi suất). Đôi khi Bitcoin cũng được mô tả là một token kỹ thuật số (digital token), và ở một số khía cạnh thì điều đó đúng; nhưng đáng tiếc là ngày nay thuật ngữ token lại được dùng để chỉ một thứ cụ thể hơn — điều mà chúng ta sẽ đề cập sau — nên tốt nhất là tránh sự mơ hồ của thuật ngữ này.

Bitcoin là gì?

Bitcoin là những tài sản kỹ thuật số (‘đồng xu’ — coin) mà quyền sở hữu được ghi nhận trên một sổ cái (ledger) điện tử, được cập nhật (gần như) đồng thời trên khoảng 10.000 máy tính vận hành độc lập trên khắp thế giới kết nối và truyền tin lẫn nhau76. Sổ cái này được gọi là blockchain của Bitcoin. Các giao dịch ghi nhận việc chuyển quyền sở hữu những đồng coin đó được tạo lập và xác thực theo một giao thức — tức danh sách các quy tắc quy định cách mọi thứ vận hành và qua đó chi phối việc cập nhật sổ cái. Giao thức này được thực thi bằng phần mềm — một ứng dụng — mà những người tham gia chạy trên máy tính của họ. Những máy chạy ứng dụng này được gọi là các ‘nút mạng (node)’ của mạng lưới. Mỗi Node độc lập xác thực tất cả các giao dịch đang chờ xử lý bất kể chúng phát sinh từ đâu, rồi cập nhật bản ghi sổ cái của riêng mình bằng các khối chứa những giao dịch đã được xác nhận và hợp lệ. Những Node chuyên biệt, gọi là thợ đào (miner), gom các giao dịch hợp lệ lại thành từng khối và phân phối các khối đó tới các Node trên khắp mạng lưới.

Bất kỳ ai cũng có thể mua bitcoin, sở hữu chúng và gửi chúng cho người khác. Mọi giao dịch Bitcoin đều được ghi lại và chia sẻ công khai dưới dạng văn bản thuần (plain text) trên blockchain của Bitcoin. Trái với nhiều bài báo trên truyền thông, blockchain của Bitcoin không hề được mã hóa. Theo thiết kế, mọi người đều nhìn thấy toàn bộ chi tiết của tất cả các giao dịch. Về mặt lý thuyết, bất kỳ ai cũng có thể tự tạo ra bitcoin cho riêng mình. Đây là một phần của quá trình tạo khối, gọi là khai thác (mining), và sẽ được mô tả ở phần sau.

Mục đích của Bitcoin là gì?

Mục đích của Bitcoin được trình bày trong sách trắng (whitepaper) của nó — một tài liệu ngắn do một người ẩn danh lấy bút danh Satoshi Nakamoto viết và công bố vào tháng 10 năm 2008. Tài liệu này mô tả lý do Bitcoin ra đời và cách nó nên vận hành. Sách trắng này rất đáng để đọc trọn vẹn. Nó chỉ dài chín trang và có sẵn trực tuyến77. Phần tóm tắt (abstract) viết rằng:

Một phiên bản tiền mặt điện tử hoàn toàn ngang hàng (peer-to-peer) sẽ cho phép các khoản thanh toán trực tuyến được gửi thẳng từ bên này sang bên kia mà không cần đi qua một tổ chức tài chính nào. Chữ ký số (digital signature) giải quyết được một phần bài toán, nhưng những lợi ích cốt lõi sẽ mất đi nếu vẫn cần một bên thứ ba đáng tin cậy để ngăn chặn tình trạng chi tiêu gấp đôi (double-spending). Chúng tôi đề xuất một giải pháp cho bài toán chi tiêu gấp đôi bằng cách sử dụng một mạng ngang hàng (P2P). Mạng lưới đánh dấu thời gian cho các giao dịch bằng cách băm chúng vào một chuỗi liên tục dựa trên bằng chứng công việc (proof-of-work) hàm băm, tạo thành một bản ghi không thể thay đổi nếu không làm lại toàn bộ công việc chứng minh đó. Chuỗi dài nhất không chỉ đóng vai trò bằng chứng cho trình tự các sự kiện đã được chứng kiến, mà còn chứng minh rằng nó đến từ nguồn sức mạnh CPU lớn nhất. Miễn là phần lớn sức mạnh CPU nằm dưới sự kiểm soát của các Node không bắt tay nhau để tấn công mạng lưới, chúng sẽ tạo ra chuỗi dài nhất và vượt mặt những kẻ tấn công. Bản thân mạng lưới chỉ đòi hỏi cấu trúc tối thiểu. Các thông điệp được phát tán theo nguyên tắc nỗ lực tối đa, và các Node có thể rời khỏi rồi gia nhập lại mạng lưới tùy ý, chấp nhận chuỗi bằng chứng công việc dài nhất như bằng chứng cho những gì đã diễn ra trong lúc chúng vắng mặt.

Câu đầu tiên đó đã nói lên tất cả. Nó xác định mục đích của Bitcoin, cũng như cách Bitcoin tạo ra cả giá trị lẫn công dụng. Lần đầu tiên trong lịch sử, chúng ta có một hệ thống có thể gửi giá trị từ A đến B mà không cần di chuyển vật phẩm hữu hình hay sử dụng các bên trung gian thứ ba cụ thể nào. Thật khó để nói quá tầm quan trọng của cột mốc này trong tiến trình phát triển của ngành thanh toán. Tôi vẫn thấy rùng mình mỗi khi nghĩ về Bitcoin theo cách này78. Như nhà bình luận ngành tiền mã hóa Tim Swanson79 từng phổ biến cách gọi, Bitcoin được thiết kế như một loại tiền mặt kỹ thuật số có khả năng chống kiểm duyệt (censorship-resistant).

Hoàn toàn không có bất kỳ từ "blockchain" hay "block chain" nào được nhắc đến trong sách trắng gốc của Bitcoin, mặc dù truyền thông liên tục nhắc đi nhắc lại rằng Bitcoin được xây dựng trên blockchain hoặc blockchain là công nghệ nền tảng của Bitcoin. Một chuỗi các khối không phải là mục đích của Bitcoin; đó chỉ là thiết kế được phát triển để đạt được mục tiêu — lời giải cho bài toán thực tiễn đặt ra.

Bitcoin hoạt động như thế nào?

Blockchain của Bitcoin được quản lý bởi phần mềm chạy trên các máy tính giao tiếp với nhau tạo thành một mạng lưới. Mặc dù tồn tại nhiều bản triển khai phần mềm tương thích với nhau, phần mềm được sử dụng phổ biến nhất có tên là ‘Bitcoin Core’ và mã nguồn của phần mềm này được công bố trên GitHub80. Phần mềm này chứa đầy đủ các chức năng cần thiết để mạng lưới tồn tại. Nó có khả năng thực hiện những tác vụ sau, vốn sẽ được giải thích trong phần này:

- Kết nối với những người tham gia khác trong mạng lưới Bitcoin

- Tải xuống blockchain từ những người tham gia khác

- Lưu trữ blockchain

- Lắng nghe các giao dịch mới

- Xác thực các giao dịch đó

- Lưu trữ các giao dịch đó

- Chuyển tiếp các giao dịch hợp lệ tới các Node khác

- Lắng nghe các khối mới

- Xác thực các khối đó

- Lưu trữ các khối đó như một phần của blockchain của mình

- Chuyển tiếp các khối hợp lệ

- Tạo khối mới

- ‘Đào’ (mine) khối mới

- Quản lý địa chỉ (address)

- Tạo và gửi giao dịch

Tuy nhiên, trên thực tế, phần mềm này thường chỉ được dùng cho chức năng ghi sổ kế toán (bookkeeping) của nó, chức năng sẽ được giải thích cặn kẽ trong phần này.

Để hiểu cách Bitcoin hoạt động và lý do nó hoạt động theo cách đó, điều quan trọng là phải luôn ghi nhớ mục tiêu: tạo ra một hệ thống thanh toán điện tử không thể bị kiểm duyệt, và cho phép bất kỳ ai cũng có thể gửi thanh toán ‘trực tiếp từ bên này sang bên kia mà không cần đi qua một tổ chức tài chính’.

Một hệ thống như vậy không thể có một người quản trị trung tâm quản lý sổ cái, bởi chính người quản trị đó sẽ trở thành tổ chức tài chính mà Bitcoin sinh ra để tránh né. Do đó, hệ thống cần phải có khả năng được vận hành bởi bất kỳ ai, không cần phải khai báo danh tính hay xin phép từ một người gác cổng (gatekeeper). Ngay khoảnh khắc các bên phải khai báo danh tính, họ đánh mất quyền riêng tư và dễ bị can thiệp, cưỡng ép, bỏ tù hoặc tệ hơn nữa. Điều này đúng với cả người quản trị hệ thống lẫn chính người dùng. Vì vậy, từng bộ phận cấu thành giải pháp đều phải vận hành với những ràng buộc này trong tâm trí.

Satoshi đã thiết kế lời giải bằng cách nào? Hãy bắt đầu từ một mô hình tập trung (centralized) cổ điển rồi thử phi tập trung hóa (decentralize) nó từng bước. Bằng cách này, chúng ta có thể dựng lên thiết kế của Bitcoin theo từng bước một.

Mô hình tập trung cổ điển

Hãy bắt đầu với một sổ cái theo dõi số dư, được quản lý bởi một người quản trị. Bạn có thể hình dung nó như một danh sách gồm hai cột: Tài khoản, Số dư81.

Mô hình tập trung cổ điển

Người giữ sổ

Tài khoản

Số dư

000001

$100

000002

$50

000003

$240

Người quản trị cấp số tài khoản cho khách hàng, và khách hàng thực hiện thanh toán bằng cách ra chỉ thị cho người quản trị. Có một quy trình xác thực trong đó khách hàng chứng minh mình là chủ tài khoản trước khi người quản trị thực hiện lệnh thanh toán. Vì thế mỗi khách hàng đều có tên định danh và, để bảo mật, có một mật khẩu gắn với tài khoản của mình.

Ánh xạ tài khoản

Tài khoản

Tên người dùng

Mã PIN/Mật khẩu

000001

Alice

1234

000002

Bob

8888

000003

Charlie

9876

Người quản trị duy trì bản ghi trung tâm về số dư và thực hiện mọi khoản thanh toán. Họ chịu trách nhiệm đảm bảo không ai tiêu số tiền mình không có hoặc tiêu cùng một khoản tiền quá một lần — tức hành vi ‘chi tiêu gấp đôi’.

Nhưng nếu chúng ta muốn chống lại sự kiểm soát và kiểm duyệt, đồng thời cho phép bất kỳ ai cũng có thể giao dịch với bất kỳ ai khác, chúng ta cần loại bỏ người quản trị.

Trước tiên, hãy loại bỏ người quản trị khỏi quy trình mở tài khoản, để bất kỳ ai cũng có thể mở tài khoản mà không cần xin phép người quản trị.

Vấn đề: Tài khoản cần được cấp phép

Ai đó phải thiết lập tài khoản và cấp nó cho bạn. Nhiệm vụ của người quản trị là cấp cho bạn một số tài khoản chưa ai dùng, sau đó thiết lập cho bạn một dạng tên người dùng (có thể là tên thật của bạn) và mật khẩu để khi bạn yêu cầu người quản trị thực hiện thanh toán thay mình, người quản trị biết đó thực sự là bạn đang gửi yêu cầu. Khi thiết lập tài khoản cho bạn, người quản trị đã cấp phép cho bạn mở tài khoản, và hoàn toàn có thể chọn từ chối cấp phép đó. Bất cứ khi nào bạn có một thực thể có thể phê duyệt hoặc từ chối một việc gì đó, bạn đã có một điểm kiểm soát của bên thứ ba. Chúng ta đang cố gắng loại bỏ sự kiểm soát của bên thứ ba.

Liệu có cách nào để bạn mở một tài khoản mà không cần phải xin phép không? Mật mã học (cryptography) mang lại một lời giải.

Giải pháp: Dùng Khóa công khai làm Số tài khoản

Thay vì dùng tên hay số tài khoản cùng mật khẩu, tại sao không dùng khóa công khai (public key) làm số tài khoản, và dùng chữ ký số thay cho mật khẩu?

Bằng cách sử dụng Public Key làm số tài khoản, bất kỳ ai cũng có thể tự tạo tài khoản bằng máy tính của chính mình mà không cần phải xin người quản trị cấp số tài khoản. Hãy nhớ rằng, một Public Key được suy ra từ một khóa riêng tư (private key) — vốn là một con số được chọn ngẫu nhiên. Vì vậy, bạn tạo một tài khoản bằng cách chọn một con số ngẫu nhiên (Private Key của bạn) rồi thực hiện một số phép toán trên đó để thu được Public Key. Trong Bitcoin và hầu hết các loại tiền mã hóa khác, số tài khoản được suy ra về mặt toán học từ Public Key (chứ không phải chính Public Key), và được gọi là các địa chỉ.

Sử dụng địa chỉ do người dùng tự tạo thay cho tài khoản

Người giữ sổ

Địa chỉ (suy ra từ khóa công khai)

Số dư

1mk41QrLLeC9Cwph6UgV4GZ5nRfejQFsS

$100

1Lna1HnAZ5nuGyyTjPWqh34KxERCYLeEM1

$50

1PFZiJCYYaWc1C2FCc2UWXDU197rhyP

$240

Bạn có thể công bố địa chỉ Bitcoin này cho cả thế giới biết để mọi người có thể thanh toán vào đó82. Không ai có thể chi tiêu bất cứ thứ gì từ địa chỉ đó trừ khi họ có Private Key — thứ mà chỉ mình bạn nắm giữ. Bạn cũng có thể tạo bao nhiêu địa chỉ tùy thích và phần mềm ví (wallet) sẽ quản lý tất cả chúng giúp bạn.

Liệu có khả năng ai đó khác đã sử dụng đúng địa chỉ mà bạn chọn ngẫu nhiên không? Có thể, nhưng cực kỳ khó xảy ra. Chúng ta đã thấy ở phần mật mã học rằng cơ chế của Bitcoin sử dụng một số ngẫu nhiên nằm trong khoảng từ 0 đến 115.792.089.237.316.195.423.570.985.008.687.907.853.269.984.665.640.564.039.457.584.007.913.129.639.935 làm Private Key. Có quá nhiều Private Key khả dụng đến mức xác suất bạn tình cờ đụng trúng tài khoản của người khác gần như bằng không. Như một nhà bình luận từng nói: ‘Cứ yên tâm đi ngủ tiếp đi, đừng lo chuyện đó bao giờ xảy ra’. 83

Cặp khóa công khai/riêng tư cũng giải quyết được bài toán xác thực. Bạn không cần phải đăng nhập để chứng minh mình là chủ tài khoản. Khi gửi một chỉ thị thanh toán, bạn ký số giao dịch đó bằng Private Key của mình, và chữ ký này chứng minh với người quản trị rằng chỉ thị thực sự xuất phát từ bạn — chủ tài khoản. Bạn có thể tạo và ký giao dịch ngoại tuyến (offline) mà không cần kết nối với bất kỳ mạng lưới nào. Khi bạn phát tán giao dịch đã ký tới người quản trị, tất cả những gì người quản trị phải làm là kiểm tra xem chữ ký số có hợp lệ đối với số tài khoản tương ứng hay không, thay vì phải duy trì một danh sách tên người dùng và mật khẩu cho bạn cùng toàn bộ các bên giao dịch.

![](image/Image10950.png)

Vấn đề: Một người giữ sổ trung tâm duy nhất

Đến đây chúng ta đã loại bỏ được vai trò của người quản trị bên thứ ba trong khâu tạo tài khoản. Nhưng chúng ta vẫn còn người quản trị bên thứ ba ở vai trò người giữ sổ trung tâm — người điều phối nắm giữ danh sách các giao dịch và số dư, đồng thời vừa xác thực vừa sắp xếp thứ tự các giao dịch bạn yêu cầu theo một số quy tắc nghiệp vụ và kỹ thuật. Điểm kiểm soát duy nhất này sau cùng sẽ quyết định những gì được phản ánh trong tài khoản của bạn, liệu giao dịch của bạn có được thông qua hay không. Vì là một điểm kiểm soát duy nhất, nó được xếp loại là một tổ chức tài chính, phải gánh vác nghĩa vụ pháp lý trong việc định danh bạn cùng mọi khách hàng khác — một quy trình gọi là Hiểu rõ khách hàng (Know Your Customer hay KYC). Nó cũng có thể bị ép buộc phải kiểm duyệt các giao dịch.

Vì vậy, để có một hệ thống tiền mặt kỹ thuật số kháng cự được sự ảnh hưởng của bên thứ ba, bao gồm cả sự kiểm soát và kiểm duyệt, chúng ta cần loại bỏ điểm kiểm soát duy nhất đó84.

![](image/BBB_Diagram4.jpg)

Giải pháp: Sao chép sổ sách

Càng có nhiều người cùng chia sẻ một hệ thống an toàn và thông tin của nó, thông tin đó càng ít dễ bị thao túng. Tuy nhiên, một nhóm ‘những người giữ sổ đáng tin cậy’ chắc chắn sẽ cần một người gác cổng của riêng họ, và thế là chúng ta lại quay về bài toán điểm kiểm soát trung tâm. Giải pháp là bất kỳ ai ở bất kỳ đâu cũng có thể trở thành người giữ sổ mà không cần xin phép bất kỳ ai khác và không có thứ bậc trên dưới. Và tất cả những người giữ sổ, dù họ ở đâu, đều duy trì cùng một bộ sổ sách ghi chép đầy đủ như nhau và là những thành viên ngang hàng có vị thế bình đẳng, với cơ chế kiểm tra và đối trọng sao cho nếu bất kỳ người giữ sổ đơn lẻ nào bị ép buộc tìm cách kiểm duyệt một giao dịch hay thao túng cơ sở dữ liệu, những người khác sẽ phớt lờ hoặc loại bỏ họ.

![](image/BBB_Diagram5.png)

Miễn là tất cả những người giữ sổ duy trì các bản ghi giống hệt nhau về việc giao dịch nào được đưa vào và giao dịch nào bị loại ra, chúng ta có một hệ thống bền bỉ hơn. Nếu bất kỳ người giữ sổ riêng lẻ nào bị buộc phải ngừng hoạt động, những người khác vẫn có thể tiếp tục. Bất kỳ ai cũng có thể gia nhập mạng lưới những người giữ sổ này mà không cần xin phép ai khác. Vì thế mạng lưới có khả năng chống chịu khi có người gia nhập hoặc rời đi bất cứ lúc nào.

Trong Bitcoin, bất kỳ cá nhân nào có một chiếc máy tính, dung lượng lưu trữ phù hợp và đường truyền internet đều có thể tải một phần mềm về (hoặc tự viết lấy), kết nối với vài nút lân cận và trở thành một người giữ sổ.

Các giao dịch mới được phát tán tới tất cả những người giữ sổ thông qua một mạng truyền tin đồn (gossip network), và mỗi người giữ sổ chuyển tiếp các giao dịch mới tới càng nhiều người khác mà họ đang kết nối cùng càng tốt. Điều này đảm bảo các giao dịch cuối cùng sẽ lan truyền tới mọi người giữ sổ.

Vấn đề: Thứ tự giao dịch

Làm thế nào để nhiều người giữ sổ luôn đồng bộ được với nhau? Mỗi người giữ sổ sẽ có một nhận định khác nhau về thứ tự của các giao dịch. Vì có thể có hàng trăm giao dịch được tạo ra ở khắp mọi nơi trên thế giới, và vì cần có thời gian để chúng lan truyền đầy đủ khắp mạng lưới, nên nếu mỗi người giữ sổ tự cố gắng sắp xếp thứ tự các giao dịch này, sẽ xuất hiện nhiều phiên bản mâu thuẫn nhau về thứ tự ‘đúng’ của các giao dịch. Chuyện gì xảy ra nếu một người giữ sổ ở Trung Quốc nhận giao dịch A rồi mới đến giao dịch B, trong khi một người giữ sổ ở Mỹ lại nhận giao dịch B trước, rồi mới đến A?

Địa lý, công nghệ, khả năng kết nối, lưu lượng internet, máy chủ và băng thông đều ảnh hưởng đến tốc độ và thứ tự mà các giao dịch phát sinh ở một nơi nào đó trên thế giới xuất hiện ở mọi nơi khác. Danh sách giao dịch được sắp xếp theo thứ tự của bạn khi ghi nhận ở London chẳng hạn sẽ rất khác với danh sách của người khác, thậm chí ngay nhà bên cạnh, chứ chưa nói đến ở Lagos, New York, Auckland hay Nairobi.

![](image/BBB_Diagram6.jpg)

Làm thế nào để chúng ta đạt được một thứ tự giao dịch được đồng thuận?

Giải pháp: Các khối (Block)

Chúng ta không thể kiểm soát số lượng giao dịch được tạo ra mỗi giây, nhưng chúng ta có thể kiểm soát việc nhập dữ liệu vào các sổ cái. Chúng ta có thể làm điều này bằng cách ghi nhận giao dịch theo từng đợt, từng trang một thay vì từng giao dịch riêng lẻ. Các giao dịch riêng lẻ, sau khi được xác thực là giao dịch ‘đang chờ xử lý’ (pending), có thể được truyền đi khắp mạng lưới, rồi mới được ghi vào sổ sách theo những đợt ít thường xuyên hơn. Chúng ta gọi những đợt này là các khối (block)!

![](image/BBB_Diagram8.jpg)

Các khối được tạo ra thưa hơn nhiều so với các giao dịch, do đó khả năng cao là một khối sẽ đến được tay tất cả những người giữ sổ trong mạng lưới trước khi một khối khác được tạo ra. Điều này có nghĩa là giờ đây một người giữ sổ thực hiện hai chức năng:

1. Xác thực và truyền bá các giao dịch ‘đang chờ xử lý’

2. Xác thực, lưu trữ và truyền bá các khối giao dịch

Bằng cách làm chậm quá trình ‘nhập dữ liệu’ của hệ thống giữ sổ, những người giữ sổ trên khắp thế giới có nhiều thời gian hơn để thống nhất về thứ tự của các khối giao dịch. Vì thế thay vì tất cả những người giữ sổ phải thống nhất thứ tự từng giao dịch, họ chỉ cần thống nhất thứ tự của các khối vốn được tạo ra ít thường xuyên hơn. Nhờ có thêm thời gian để thống nhất thứ tự các khối, sẽ có ít bất đồng quan điểm hơn về thứ tự khối, và nhờ vậy cơ hội đạt được sự đồng thuận (consensus) trên toàn mạng lưới sẽ cao hơn. Phần sau chúng ta sẽ xem mạng lưới xử lý các khối xung đột nhau như thế nào.

Một khi giao dịch của bạn được gom cùng các giao dịch khác vào một khối hợp lệ, và khối đó được truyền đi khắp mạng lưới, giao dịch được xem là đã ‘xác nhận’ với một xác nhận (one confirmation). Khi khối tiếp theo được thêm vào ngay phía trên khối chứa giao dịch của bạn, giao dịch của bạn được xác nhận với hai xác nhận. Khi có thêm các khối mới nối tiếp lên trên khối ban đầu, giao dịch của bạn nằm sâu hơn trong sổ cái và càng trở nên chắc chắn hơn. Điều này rất quan trọng vì có những tình huống mà phần đỉnh của chuỗi — tức các khối mới nhất — có thể bị thay thế bởi các khối khác, hất văng những giao dịch tưởng chừng như đã được xác nhận85. Chúng ta sẽ tìm hiểu ‘quy tắc chuỗi dài nhất’ ở phần sau.

Có một sự đánh đổi giữa mức độ dễ dàng để những người giữ sổ thống nhất thứ tự giao dịch với tốc độ các giao dịch hợp lệ được ghi vào blockchain. Nếu các khối được tạo ra, giả sử mỗi ngày một lần, thì tất cả những người giữ sổ sẽ rất dễ dàng thống nhất thứ tự các khối đó, nhưng thời gian đó lại quá lâu so với mức mọi người muốn chờ để giao dịch của mình được xác nhận.

Trong Bitcoin, các khối được tạo ra trung bình cứ mỗi 10 phút một lần. Các loại tiền mã hóa khác nhau có thời gian mục tiêu tạo khối khác nhau.

Vấn đề: Ai có thể tạo khối, và tần suất bao lâu?

Chúng ta đã thấy rằng việc gom các giao dịch đang chờ xử lý thành các khối rồi truyền đi khắp mạng lưới là hợp lý. Những người giữ sổ thêm các khối đó vào sổ cái của riêng mình. Như chúng ta sẽ thấy ở phần sau, nếu có sự sai khác hoặc có các khối cạnh tranh nhau, họ sử dụng ‘quy tắc chuỗi dài nhất’ để quyết định khối nào thắng.

Trước hết, chúng ta cần quản lý việc tạo lập và tần suất ra đời của các khối. Làm thế nào để thực hiện được điều đó? Nếu một bên gom tất cả các giao dịch đang chờ, xếp chúng vào các khối rồi gửi các khối đó cho tất cả những người giữ sổ thì chúng ta lại quay về một điểm kiểm soát tập trung duy nhất — thứ mà chúng ta đang quyết tâm tránh né.

Vì vậy, bất kỳ ai, không cần xin phép, đều cần có khả năng tạo khối và gửi chúng đi khắp mạng lưới. Nhưng khi đó làm sao chúng ta kiểm soát được tốc độ tạo khối? Làm thế nào để một tập hợp những người tạo khối ẩn danh thay phiên nhau và đảm bảo họ không tạo khối quá nhanh hoặc quá chậm?

Liệu bản thân những người giữ sổ có thể đặt ra quy tắc chỉ chấp nhận khối mới sau tối thiểu mười phút kể từ khối gần nhất mà họ thấy, để khiến việc ai đó cố tạo khối với tần suất dày hơn trở nên vô nghĩa không? Do độ trễ của internet, điều này có thể tạo ra một số lợi thế bất công (chúng ta không biết chính xác thời điểm từng người giữ sổ nhận được khối mới nhất, và chúng ta không thể tin cậy dấu thời gian gắn trên các khối vì chúng có thể dễ dàng bị làm giả), và chúng ta cũng không thể tin tưởng từng người giữ sổ cá nhân vốn có thể sửa đổi quy tắc này, hoặc chỉnh đồng hồ máy tính của họ, để chấp nhận khối của chính họ sớm hơn 10 phút.

Có lẽ chúng ta có thể có một người chỉ huy — một thực thể có nhiệm vụ phân công ngẫu nhiên người tạo khối tiếp theo, và chỉ cho phép tạo khối kế tiếp sau 10 phút kể từ khối trước? Không, cách đó cũng không ổn, vì người chỉ huy đó sẽ là một điểm kiểm soát trung tâm đối với mạng lưới, và chúng ta không muốn có điểm kiểm soát trung tâm.

Vậy có lẽ mỗi người tạo khối có thể được chỉ định ngẫu nhiên, giống như tung một cặp xúc xắc ảo để hễ ai tung được ‘song lục’ (hai mặt sáu) sẽ là người tạo khối tiếp theo? Nhưng cách đó cũng không khả thi — làm sao ai có thể chứng minh họ có gian lận hay không? Ai sẽ là người tung xúc xắc? Làm sao chúng ta ngẫu nhiên hóa người tạo khối tiếp theo và đảm bảo mọi người đều đồng ý rằng đó là một quy trình công bằng?

Giải pháp: Bằng chứng công việc (Proof-of-Work)

Lời giải cho bài toán này vô cùng tinh tế. Giải pháp là tất cả những người tạo khối phải chơi và giành chiến thắng trong một trò chơi may rủi — một trò chơi mà xét trên tổng thể toàn mạng lưới sẽ mất một khoảng thời gian cụ thể để hoàn tất (chẳng hạn trung bình 10 phút).

Trò chơi phải mang lại cho tất cả những người tạo khối cơ hội chiến thắng ngang nhau. Trò chơi không được có rào cản gia nhập, nếu không người gác cổng sẽ trở thành một điểm kiểm soát trung tâm. Trò chơi không được có đường tắt, và trò chơi cần có một bằng chứng có thể trình bày công khai để người thắng chứng minh được mình đã thắng. Trò chơi phải không thể gian lận được.

Phần thưởng là gì? Là quyền được phép tạo khối tiếp theo.

Trò chơi may rủi mà Bitcoin sử dụng được gọi là ‘bằng chứng công việc’ (Proof-of-Work - PoW). Mỗi người tạo khối lấy một tập hợp các giao dịch mà họ biết nhưng chưa được đưa vào bất kỳ khối nào trước đó, rồi dựng thành một khối theo một định dạng cụ thể. Sau đó, người tạo khối tính toán một mã băm mật mã (cryptographic hash) từ dữ liệu của khối86. Hãy nhớ rằng một mã băm thực chất chỉ là một con số. Quy tắc của trò chơi may rủi Proof-of-Work trong Bitcoin quy định rằng: nếu mã băm của khối nhỏ hơn một con số mục tiêu, thì khối này được coi là một khối hợp lệ mà tất cả những người giữ sổ phải chấp nhận87.

Điều gì xảy ra nếu mã băm của khối lớn hơn con số này? Người tạo khối đó có phải rút lui ở lượt này không? Không. Người tạo khối cần thay đổi dữ liệu đầu vào đưa vào hàm băm mật mã (cryptographic hash function) và thử băm lại khối đó lần nữa. Họ có thể làm điều này bằng cách bỏ bớt một giao dịch khỏi khối, thêm một giao dịch mới, hoặc thay đổi thứ tự các giao dịch trong khối, nhưng những cách này không tinh tế và cuối cùng bạn có thể dùng hết mọi hoán vị. Bạn thực sự không muốn xáo trộn các giao dịch bên trong một khối.

Giải pháp trong Bitcoin là trong mọi khối Bitcoin đều có một phần đặc biệt mà người tạo khối có thể điền vào đó một con số tùy ý. Mục đích duy nhất của nó là cho phép người tạo khối điền một con số vào và thay đổi con số đó nếu khối sau khi băm chưa đáp ứng quy tắc ‘mã băm nhỏ hơn một con số mục tiêu’. Vì thế, nếu lần băm đầu tiên không cho ra một mã băm chiến thắng, họ chỉ việc thay đổi con số ở phần này của khối. Con số này được gọi là ‘Nonce’ (viết tắt của *number once* — số dùng một lần) và hoàn toàn tách biệt với các giao dịch tài chính trong khối. Nhiệm vụ duy nhất của nó là làm thay đổi dữ liệu đầu vào cho hàm băm.

![](image/BBB_Diagram9.png)

Vì vậy, mỗi người tạo khối lắp ghép một khối lại, điền một con số vào trường Nonce rồi băm khối đó. Nếu kết quả đáp ứng quy tắc ‘mã băm nhỏ hơn một con số mục tiêu’ dành cho khối hợp lệ, thì họ đã tạo ra được một khối hợp lệ, có thể gửi nó cho những người giữ sổ và bắt tay vào làm khối tiếp theo. Nếu kết quả không đạt quy tắc, họ thay đổi Nonce (ví dụ: cộng thêm 1) rồi băm lại. Họ lặp đi lặp lại việc này cho đến khi tìm thấy một khối hợp lệ. Quá trình này được gọi là khai thác (hay đào).

Điều này được mô tả rất tinh tế như một câu đố thẻ cào (scratch-off puzzle) trong một bài báo của Miller và các cộng sự mang tên “Nonoutsourceable Scratch-Off Puzzles to Discourage Bitcoin Mining Coalitions” (Các câu đố thẻ cào không thể thuê ngoài nhằm ngăn chặn các liên minh khai thác Bitcoin)88. Giống như vé số cào, mỗi thợ đào phải bỏ ra một chút công sức cào lớp phủ của câu đố để xem mình có trúng vé thắng cuộc hay không.

Như vậy, thẩm quyền tạo ra một khối hợp lệ không phải do bên thứ ba ban phát, mà được tự trao bằng cách lặp đi lặp lại một số thuật toán toán học tẻ nhạt — thứ mà mọi máy tính đều có thể làm được89. Hãy lưu ý rằng việc khai thác là một công việc tẻ nhạt và lặp đi lặp lại. Lấy một số giao dịch cùng với Nonce, băm chúng, xem mã băm có nhỏ hơn một con số nhất định hay không, và nếu không, lặp lại với một Nonce khác. Đây không phải là việc ‘giải các bài toán phức tạp’ như truyền thông vẫn thường mô tả rộng rãi. Băm dữ liệu rất dễ nhưng nhàm chán! Nếu đủ kiên nhẫn, bạn thậm chí có thể làm bằng tay với giấy và bút chì, dù bạn khó mà thắng được một khối nếu chỉ dựa vào những công cụ đó. Ken Shiriff từng thực hiện một lượt băm thủ công bằng giấy và bút chì mà không dùng máy tính bỏ túi, và bạn có thể xem ông thực hiện việc đó trên blog của ông90.

Bằng cách này, bất kỳ ai cũng có thể trở thành người tạo khối và tạo ra các khối hợp lệ. Sau đó, họ gửi các khối hợp lệ cho những người giữ sổ. Điều duy nhất mà những người giữ sổ phải làm là lấy khối đó, bao gồm cả Nonce, và băm nó đúng một lần để tự xác minh rằng mã băm của khối nhỏ hơn con số mục tiêu.

Bằng chứng công việc (PoW) cũng giúp ngăn chặn một loại tấn công khác, gọi là tấn công Sybil (Sybil attack). Tấn công Sybil91 là khi một mạng lưới bị áp đảo bởi vô số danh tính giả mạo cùng nằm dưới sự kiểm soát của một tác nhân duy nhất. Hãy nghĩ đến các tài khoản ảo (bot) trên Facebook hay Twitter… hàng tá tên người dùng nhưng tất cả đều do một nhóm nhỏ kẻ xấu điều khiển.

Trong Bitcoin, cơ hội thắng một khối của bạn tỷ lệ thuận với lượng năng lực băm (hashing power) mà bạn kiểm soát. Trong sách trắng Bitcoin, điều này được mô tả là ‘một CPU một phiếu bầu’ (one-CPU-one-vote). Nếu Bitcoin trao cho mỗi Node (mỗi người thêm khối) cơ hội thắng một khối ngang nhau (một Node, một phiếu bầu), thì tấn công Sybil sẽ đơn giản là tạo ra vô số thực thể thêm khối và cố gắng giành lấy tất cả các khối. Việc tạo ra nhiều danh tính rất rẻ đối với kẻ tấn công. Vì thế, PoW đóng vai trò giải pháp hữu hiệu cho kiểu tấn công Sybil này bởi PoW rất tốn kém về mặt tính toán, và điều này kéo theo tốn kém về điện năng và phần cứng (tức là tiền mặt), nghĩa là việc cố gắng áp đảo mạng lưới bằng năng lực băm sẽ rất đắt đỏ, từ đó làm tăng chi phí tấn công đối với kẻ xấu. Theo lý thuyết, nếu bạn đã sở hữu chừng đó năng lực băm trong tay, thà bạn dùng nó để tìm khối và kiếm tiền (chính xác là kiếm bitcoin) còn hơn là tìm cách phá hoại mạng lưới.

Vấn đề: Tạo động lực khuyến khích người tạo khối

Nhưng tất cả công việc băm tẻ nhạt này đều cần đến nguồn lực: máy tính, điện năng, băng thông… và tất cả những thứ đó đều tốn tiền. Tại sao lại có người chịu khó tạo khối? Họ được lợi gì từ việc đó? Làm thế nào chúng ta có thể tạo động lực khuyến khích (incentivize) những người tạo khối tiếp tục tạo khối và duy trì hệ thống vận hành?

Giải pháp: Phí giao dịch

Giải pháp là trả công cho người tạo khối vì thời gian và nguồn lực họ bỏ ra! Nhưng ai sẽ trả cho họ và trả bằng loại tiền tệ nào? Một cơ chế thanh toán hay khuyến khích từ bên ngoài — tức một bên thứ ba trả tiền cho người tạo khối — sẽ tập trung hóa và kiểm soát cổng vào của quy trình, làm hỏng mục tiêu chống kiểm duyệt, nên cách đó sẽ không khả thi. Đô la Mỹ hay bất kỳ loại tiền pháp định (fiat currency) nào cũng không hiệu quả, vì tiền pháp định được giữ trong tài khoản ngân hàng và ngân hàng có thể bị ra lệnh đóng băng tài khoản.

Một cơ chế khuyến khích nội bộ hay nội tại sẽ tránh được sự kiểm soát của bên thứ ba. Cơ chế này được triển khai dưới dạng phí trên từng giao dịch, nhờ đó người tạo khối nhận được một khoản hoa hồng — một lượng giá trị nhỏ — từ mỗi giao dịch. Khoản phí này có thể được quy định dưới dạng tỷ lệ phần trăm hoặc mức phí cố định cho mọi giao dịch và mã hóa thẳng vào quy tắc của hệ thống — hơi giống quy tắc ‘10 phút mỗi khối’. Nhưng rất khó để ấn định mức phí cho đúng. Giải pháp của Bitcoin là cách tiếp cận dựa trên thị trường, trong đó người tạo giao dịch tự nguyện cộng thêm mức phí giao dịch của riêng họ, và người tạo khối có thể ưu tiên những giao dịch trả phí cao hơn so với những giao dịch trả phí thấp hơn.

![](image/BBB_Diagram10.png)

Khi Alice tạo giao dịch Bitcoin của mình, cô ấy có thể tùy chọn cộng thêm một khoản phí để người may mắn đào được giao dịch của cô thu lấy92. Khoản phí này giúp thợ đào ưu tiên giao dịch của cô hơn những giao dịch khác vốn đang cùng chen chân để lọt vào một khối. Các khối bị giới hạn bởi quy tắc mạng lưới về dung lượng dữ liệu tối đa có thể nhồi nhét vào một khối. Trong Bitcoin, giới hạn này về danh nghĩa là 1 MB93. Phí có xu hướng tăng lên vào những thời điểm có nhiều giao dịch xếp hàng chờ được đưa vào khối, và giảm xuống vào những lúc ít giao dịch hơn.

Vấn đề: Làm thế nào để khởi động ban đầu?

Làm thế nào để người tạo khối có động lực khuyến khích (incentive) tiếp tục tạo khối trong những ngày đầu, hoặc ngay cả hiện nay vào những giai đoạn vắng vẻ khi có thể suốt nhiều giờ liền chẳng có giao dịch nào? Công việc băm tiêu tốn điện năng và khiến thợ đào mất tiền.

Giải pháp: Phần thưởng khối

Động lực khuyến khích thứ hai — và hiện tại là lớn hơn nhiều — dành cho người tạo khối là ‘phần thưởng khối (block reward)’. Trên thực tế, người tạo khối có thể tự viết cho mình một tấm séc mỗi khối một lần, với giá trị tối đa lên tới một mức nhất định. Ý tưởng ở đây là phần thưởng khối sẽ giúp hệ thống khởi động trơn tru lúc ban đầu, rồi được giảm dần theo thời gian, để phí giao dịch thay thế vai trò của nó.

![](image/BBB_Diagram11.png)

Giao dịch đầu tiên trong một khối được gọi là giao dịch coinbase94. Giao dịch coinbase này rất đặc biệt vì nó là giao dịch duy nhất tạo ra bitcoin mới. Tất cả các giao dịch khác chỉ luân chuyển bitcoin giữa các địa chỉ. Người tạo khối có thể tạo một giao dịch trả về bất kỳ địa chỉ nào (thường là của chính họ) bất kỳ số lượng bitcoin nào, tối đa bằng giới hạn do giao thức Bitcoin quy định. Giới hạn này là 50 BTC mỗi khối vào năm 2009 và giảm đi một nửa sau mỗi 210.000 khối — với tốc độ 10 phút mỗi khối thì khoảng 4 năm một lần. Hiện tại (giữa năm 2018), phần thưởng khối tối đa là 12,5 BTC, và đợt cắt giảm tiếp theo dự kiến diễn ra ở khối 630.000 vào khoảng tháng 5 năm 202095. Các phần thưởng khối này đã tạo ra khoảng 17 triệu bitcoin tính đến nay, và nhờ việc giảm một nửa (halving) lặp đi lặp lại của phần thưởng khối, tổng số bitcoin tối đa từng được tạo ra sẽ chỉ nhỉnh dưới mức 21 triệu đồng một chút, trong đó những đồng cuối cùng dự kiến được tạo ra ngay trước năm 2140. Trừ phi các quy tắc thay đổi.

Phần thưởng khối này chính là cơ chế giữ cho người tạo khối tiếp tục tạo ra các khối mới. Họ nhận được những đồng BTC giá trị để bù đắp cho việc tiêu tốn nguồn lực thực hiện công việc băm tẻ nhạt nhằm tạo ra khối hợp lệ. Lưu ý rằng người tạo khối không có nghĩa vụ phải đưa bất kỳ giao dịch nào vào khối của mình, nhưng họ vẫn chọn làm vậy bởi bản thân các giao dịch có kèm phí giao dịch và khoản phí này cũng chảy về túi người tạo khối.

Vẻ đẹp của hệ thống này nằm ở chỗ khoản chi trả cho việc tạo khối đến từ chính giao thức chứ không phải từ một bên thứ ba bên ngoài.

Vấn đề: Băm nhiều hơn, khối nhanh hơn, cung tiền lớn hơn

Nếu bất kỳ ai cũng có thể tạo ra khối hợp lệ bằng cách tìm ra Nonce giúp mã băm của khối đạt tiêu chí nhất định và được trả công cho việc đó, thì hẳn là bằng cách tung thêm nhiều máy tính hơn vào việc băm, họ có thể tạo ra khối hợp lệ nhanh hơn và kiếm được nhiều tiền hơn! Bằng cách tăng gấp đôi lượng năng lực băm, về trung bình họ có thể tăng gấp đôi tốc độ tạo ra khối hợp lệ.

Nhưng nếu điều này không được kiểm soát, nó sẽ gây ra hỗn loạn. Khi ngày càng nhiều người dồn thêm năng lực băm (tức máy tính) vào quá trình tạo khối, các khối sẽ được tạo ra ngày càng nhanh hơn. Hãy nhớ rằng chúng ta muốn các khối được tạo ra chậm rãi, để những người giữ sổ có cơ hội cao hơn trong việc duy trì sự đồng thuận. Và BTC cũng sẽ được tạo ra ngày càng nhanh hơn, tạo ra một nguồn cung khổng lồ và có khả năng làm giảm giá trị của mỗi đơn vị.

Giải pháp: Độ khó

Mạng lưới cần tự hiệu chỉnh và chậm lại nếu các khối được tạo ra nhanh hơn mục tiêu một khối mỗi mười phút. Lời giải nằm ở việc thay đổi con số mục tiêu cho phép tính băm. Việc điều chỉnh con số mục tiêu này có thể khiến toàn mạng lưới, xét trên tổng thể, tìm thấy các mã băm nhỏ hơn con số mục tiêu đó dễ hơn hoặc khó hơn. Hãy hình dung một phép so sánh: nếu bạn phải tung hai viên xúc xắc sao cho tổng điểm nhỏ hơn tám thì khá dễ, nhưng nếu phải tung được tổng điểm nhỏ hơn bốn thì bạn sẽ cần nhiều lượt tung hơn. Vì vậy, việc làm cho con số mục tiêu nhỏ đi sẽ làm chậm tốc độ tạo ra các khối hợp lệ.

Trong Bitcoin, con số mục tiêu được tính toán về mặt toán học từ một chỉ số gọi là ‘độ khó (difficulty)’. Độ khó thay đổi sau mỗi 2.016 khối (mất khoảng hai tuần với tốc độ mười phút mỗi khối), theo một công thức sử dụng thời gian thực tế đã trôi qua để đào 2.016 khối trước đó. Nếu 2.016 khối trước đó được tạo ra càng nhanh, độ khó càng tăng lên. Độ khó và con số mục tiêu băm tỷ lệ nghịch với nhau, do đó khi độ khó tăng lên, con số mục tiêu trở nên nhỏ hơn, khiến việc tìm ra khối hợp lệ trở nên khó hơn và chậm hơn.

Mạng lưới tự cân bằng một cách tuyệt đẹp. Nếu có thêm năng lực băm hoặc năng lực đào được bổ sung, các khối sẽ được tạo ra nhanh hơn trong một khoảng thời gian cho đến lần điều chỉnh độ khó kế tiếp, sau đó việc tìm khối hợp lệ trở nên khó hơn, làm chậm tốc độ tạo khối trở lại. Nếu năng lực đào rời khỏi mạng lưới, các khối sẽ mất nhiều thời gian hơn để được tìm thấy, cho tới lần điều chỉnh độ khó tiếp theo, khi đó độ khó giảm xuống và các khối trở nên dễ tìm hơn. Và tất cả những điều này diễn ra mà không cần một người điều phối trung tâm nào.

![](image/BBB_Diagram14-02.jpg)

Vấn đề: Thứ tự các khối

Các giao dịch được gom thành từng khối giống như những trang trong một cuốn sổ cái. Những khối này được truyền đi khắp mạng lưới với tốc độ chậm hơn so với từng giao dịch đang chờ xử lý riêng lẻ. Nhưng làm sao bạn biết các khối phải đi theo thứ tự nào? Trong một cuốn sách, mỗi trang có một số trang duy nhất, và bạn biết các trang nối tiếp nhau theo thứ tự tăng dần. Nếu các trang bị rơi ra ngoài, bạn có thể xếp lại cuốn sách theo đúng thứ tự.

Liệu có thể làm điều tương tự cho các khối bằng cách gán cho mỗi khối một ‘số thứ tự khối’ duy nhất không? Về nguyên tắc là có thể, nhưng hãy nhớ rằng những người tạo khối đang cạnh tranh nhau để đào khối bằng cách băm nội dung của khối và xem mã băm có nhỏ hơn con số mục tiêu do độ khó hiện tại quy định hay không. Hãy tưởng tượng khối 1.000 vừa mới được đào xong và truyền tới tất cả các Node. Các thợ đào bắt đầu đào khối 1.001. Một kẻ cực kỳ láu cá có thể bắt tay vào đào trước khối 1.002 để cố vượt mặt đối thủ, sao cho ngay khi ai đó tìm thấy khối 1.001, kẻ đó có thể nộp ngay khối 1.002 và lĩnh phần thưởng khối. Hãy nhớ rằng, thợ đào không nhất thiết phải nhồi giao dịch vào khối; họ chỉ việc băm một khối 1.002 rỗng có tham chiếu tới khối 1.001 với duy nhất một giao dịch phần thưởng coinbase mà không cần bất kỳ giao dịch nào khác. Hừm, đó hẳn không phải là một ý hay, sẽ nảy sinh đủ thứ trò ma mãnh.

Điều gì ngăn cản các thợ đào để đảm bảo họ chỉ đào đúng khối tiếp theo ngay sau khối hiện tại? Làm thế nào để ngăn chặn hành vi ‘đào trước’?

Giải pháp: Một chuỗi khối (Block Chain)!

Thay vì để mỗi khối có một ‘số thứ tự khối’, mỗi khối sẽ tham chiếu đến khối liền trước bằng mã băm của khối đó. Thợ đào bắt buộc phải đưa mã băm của khối trước đó vào trong khối mà họ đang tạo.

Điều này có nghĩa là để đào khối 1.002, thợ đào cần biết mã băm của khối 1.001. Chừng nào khối 1.001 chưa được đào xong, khối 1.002 không thể được đào. Điều này buộc thợ đào phải tập trung vào khối 1.001 — khối mà đến lượt nó phải chứa mã băm của khối 1.000 — và không thợ đào nào có thể nhảy cóc đi trước. Do đó, một chuỗi các khối được hình thành, gắn kết với nhau không phải bằng số thứ tự khối (thứ có thể đoán trước) mà bằng mã băm của khối (thứ không thể đoán trước). Mỗi khối tham chiếu đến khối trước thông qua mã băm của khối trước đó, chứ không phải bằng một con số tăng dần tuần tự.

Đây chính là chuỗi các khối, hay còn gọi là blockchain.

![](image/Image11029.jpg)

Một chuỗi khối96 trong đó mỗi khối chứa mã băm của khối liền trước, thay vì một số thứ tự khối tuần tự.

Một lợi ích phụ thêm của việc các khối liên kết thông qua mã băm là tính nhất quán nội tại, đôi khi được mô tả là tính bất biến (immutability). Giả sử khối mới nhất vừa được truyền khắp mạng lưới là khối 1.000. Nếu một người giữ sổ bất hảo tìm cách sửa đổi một khối trước đó, chẳng hạn khối 990, và tìm cách công bố lại khối đó cho những người giữ sổ khác, họ chỉ có thể:

1. Công bố khối 990 với dữ liệu mới nhưng vẫn giữ nguyên mã băm cũ; hoặc

2. Công bố khối 990 với dữ liệu mới cùng một mã băm hợp lệ mới (tức là ‘đào lại’ khối đó).

Trong trường hợp đầu tiên, khối đó sẽ bị tất cả những người giữ sổ khác coi là không hợp lệ vì nó mâu thuẫn nội tại (mã băm của khối không khớp với dữ liệu bên trong nó); còn trong trường hợp thứ hai, mã băm của khối 990 sẽ không khớp với tham chiếu nằm trong khối 991. Do đó, rất khó để thoát tội khi sửa đổi bất kỳ bản ghi nào đã nằm trong blockchain — bất kỳ ai mà bạn định qua mặt sẽ lập tức phát hiện ra ngay. Đây là điều mà người ta muốn nói khi mô tả blockchain là bất biến. Dĩ nhiên, không có gì là bất biến tuyệt đối (không thể thay đổi), nhưng blockchain có khả năng phát hiện giả mạo (tamper-evident) — nghĩa là người khác rất dễ dàng nhận biết nếu dữ liệu đã bị sửa đổi, dù vô tình hay cố ý.

Vấn đề: Xung đột khối / Đồng thuận

Vẫn có khả năng hai khối được tạo ra cùng một lúc bởi những người tạo khối khác nhau, do bản chất ngẫu nhiên của quá trình băm. Nếu một người giữ sổ nhận được hai khối hợp lệ từ hai người tạo khối (thợ đào) khác nhau và cả hai đều tham chiếu đến mã băm của cùng một khối liền trước, làm sao người giữ sổ biết nên dùng khối nào và loại bỏ khối nào? Làm thế nào mạng lưới đi đến đồng thuận về việc chọn khối nào để sử dụng? Và nếu một thợ đào nhận được hai khối hợp lệ nhưng cạnh tranh nhau, làm sao họ biết nên xây dựng khối tiếp theo lên trên khối nào?

Giải pháp: Quy tắc chuỗi dài nhất

Có một quy tắc giao thức khác gọi là quy tắc chuỗi dài nhất97. Nếu một thợ đào nhìn thấy hai khối hợp lệ ở cùng một chiều cao khối (block height), họ có thể đào tiếp trên một trong hai khối đó (thường là khối nhìn thấy trước) và tạm ‘ghi nhớ’ khối còn lại. Những người khác cũng sẽ đưa ra lựa chọn của mình và cuối cùng một trong hai khối sẽ có thêm một khối khác được đào nối lên trên nó, rồi thêm một khối nữa, và một khối nữa. Vậy quy tắc là: chuỗi dài nhất chính là chuỗi được công nhận là chuỗi chính thức, còn khối bị loại bỏ được gọi là khối mồ côi (orphan).

Điều gì xảy ra với các giao dịch nằm trong khối mồ côi? Chúng được coi như chưa từng nằm trong một khối hợp lệ và do đó quay lại trạng thái ‘chưa xác nhận’. Chúng sẽ đơn giản được đưa vào các khối sau cùng với những giao dịch chưa xác nhận khác, miễn là chúng không xung đột với các giao dịch đã được xác nhận trong blockchain.

Vấn đề: Chi tiêu gấp đôi

Mặc dù quy tắc chuỗi dài nhất nghe có vẻ hợp lý, nó có thể bị lợi dụng để giở trò trong một vụ chi tiêu gấp đôi có chủ đích. Đây là cách bạn có thể thực hiện điều đó:

1. Tạo hai giao dịch sử dụng cùng một lượng bitcoin: một giao dịch thanh toán cho một nhà bán lẻ trực tuyến, giao dịch còn lại chuyển cho chính bạn (tức tới một địa chỉ khác do bạn kiểm soát).

2. Chỉ phát tán giao dịch thanh toán cho nhà bán lẻ.

3. Khi khoản thanh toán đó được đưa vào một khối ‘trung thực’, nhà bán lẻ nhìn thấy giao dịch và gửi hàng cho bạn.

4. Bí mật tạo ra một chuỗi khối dài hơn nhằm loại bỏ giao dịch thanh toán cho nhà bán lẻ, và thay thế nó bằng giao dịch chuyển cho chính bạn.

5. Công bố chuỗi dài hơn đó. Nếu các Node khác tuân theo ‘quy tắc chuỗi dài nhất’, chúng sẽ tái tổ chức lại blockchain của mình, loại bỏ khối trung thực chứa khoản thanh toán cho nhà bán lẻ và thay bằng chuỗi dài hơn mà bạn vừa công bố. Khối trung thực kia được xem là đã trở thành ‘khối mồ côi’ và xét trên mọi phương diện thì coi như không tồn tại.

6. Khoản thanh toán ban đầu cho nhà bán lẻ sẽ bị các Node trung thực coi là không hợp lệ vì số bitcoin đó đã được chi tiêu trong chuỗi thay thế dài hơn của bạn. Bạn đã nhận được hàng nhưng khoản thanh toán cho nhà bán lẻ sẽ bị mạng lưới bác bỏ.

![](image/Image11038.jpg)

Cách thực hiện chi tiêu gấp đôi.

Giải pháp: Chờ khoảng sáu khối

Do đó, lời khuyên phổ biến dành cho những người nhận bitcoin là hãy chờ cho giao dịch nằm sâu thêm vài khối (tức là có thêm vài khối được đào nối tiếp lên trên nó). Điều này tạo sự yên tâm rằng giao dịch đã được tất toán xong xuôi và không thể dễ dàng bị đảo ngược98. Tại thời điểm đó, khối lượng công việc đào phải thực hiện để tạo ra một chuỗi cạnh tranh dài hơn chuỗi hiện tại là vô cùng khổng lồ,99 nên các thợ đào lý trí sẽ muốn dồn năng lực băm của mình vào việc tạo ra các khối hợp lệ để nhận phần thưởng khối và phí giao dịch, hơn là cố gắng phá hoại mạng lưới.

Nói cách khác, việc tạo ra một khối hợp lệ được thiết kế cố tình để trở nên khó khăn. Do đó, nếu ai đó muốn thay thế các khối, họ phải tạo ra các khối thật nhanh và vượt mặt phần còn lại của mạng lưới (giả định là trung thực). Đây là một lý do nữa khiến mọi người nói rằng blockchain của Bitcoin là bất biến và không thể bị thay đổi. Tuy nhiên, nếu hơn 50% tổng năng lực băm của mạng lưới được sử dụng để viết lại các khối, thì kẻ đó sẽ làm được, bởi họ sẽ tạo ra khối nhanh hơn nửa còn lại vốn yếu hơn. Đây được gọi là cuộc tấn công 51% (51% attack). Những lượng năng lực băm nhỏ hơn cũng có thể được dùng để viết lại blockchain, nhưng với xác suất thành công thấp hơn100. Các cuộc tấn công 51% đã từng được thực hiện thành công trên những đồng tiền ít phổ biến có ít thợ đào.

Những đồng tiền nào?

Trước đó, tôi có dùng cụm từ ‘sử dụng cùng một lượng bitcoin’. Điều này có nghĩa là gì? Với tiền mặt vật lý, mỗi đồng xu hay tờ tiền giấy là một vật thể độc nhất. Bạn không thể trả cùng một đồng xu hay tờ tiền giấy đó cho hai người. Tuy nhiên, tiền kỹ thuật số không hoạt động như vậy. Trong một tài khoản ngân hàng truyền thống, toàn bộ tiền của bạn được trộn lẫn hay gộp chung lại trong một con số ‘tổng số dư’. Thu nhập của bạn chảy vào tài khoản ngân hàng và lập tức hòa lẫn với toàn bộ số tiền khác đang nằm sẵn trong đó, giống như việc đổ thêm nước vào một bồn tắm đang đầy một nửa. Khi bạn thanh toán, tổng số dư của bạn giảm xuống, giống như múc nước ra khỏi bồn. Bạn không thể chỉ đích danh mình đang tiêu đồng đô la nào. Ví dụ, khi bạn trả $8 cho một ly cà phê, bạn không nói: ‘Hãy dùng $8 từ khoản tiền lương của tôi chuyển vào ngày 25 tháng 1’, mà bạn chỉ nói: ‘Hãy dùng $8 từ bể tiền vốn là số dư tài khoản của tôi’. Tính không đặc thù này thúc đẩy tính đồng nhất hay khả năng thay thế ngang giá (fungibility) của tiền kỹ thuật số — tức là một đô la trong tài khoản hoàn toàn giống hệt một đô la khác.

Bitcoin là kỹ thuật số, nhưng nó hoạt động giống tiền mặt vật lý hơn. Với tiền mặt, bạn mở ví ra, lấy chính tờ tiền $10 cụ thể mà bạn nhận được trước đó, trả $8 cho ly cà phê và chờ nhận lại $2 tiền thối. Bitcoin cũng tương tự: với mỗi khoản thanh toán bạn thực hiện, bạn phải chỉ rõ chính xác mình đang tiêu những đồng coin nào — tức những bitcoin cụ thể nào mà bạn đã nhận được trước đó. Bạn tham chiếu đến những bitcoin đã nhận này bằng mã băm giao dịch (transaction hash)101 đã gửi chúng cho bạn. Giống hệt cách các khối xếp nối lên nhau bằng cách tham chiếu tới mã băm của khối liền trước, các giao dịch cũng tham chiếu tới nhau bằng mã băm của giao dịch trước đó. Khi thực hiện một thanh toán Bitcoin, bạn nói: ‘Hãy lấy cục tiền này đã đi vào tài khoản của tôi trong giao dịch này, trả một phần trong đó cho tài khoản kia và trả lại phần tiền thối cho tôi’.

![](image/Image11046.png)

Đây là một giao dịch Bitcoin102. Bạn có thể thấy nó lấy 1,427 bitcoin từ địa chỉ 17tVxts…QM, gửi 0,5999 bitcoin vào địa chỉ 1Ce2Qzz…wK và trả lại 0,827 bitcoin về địa chỉ 17tVxts…QM. Nhưng khoan đã… Tổng hai khoản chi ra lại nhỏ hơn số tiền đem tiêu. 0,5999 + 0,8270 = 1,4269, nhỏ hơn mức 1,427 đã chi. Khoản chênh lệch 0,0001 Bitcoin chính là phí khai thác. Thợ đào có thể cộng 0,0001 đó vào giao dịch coinbase trong khối để tự trả cho mình.

Nếu nhìn vào khối chứa giao dịch đó,103 chúng ta có thể thấy thợ đào đã tự trả cho mình 12,52723951 bitcoin trong giao dịch coinbase, tức là 12,5 BTC phần thưởng khối cộng với tổng phí giao dịch từ các giao dịch nằm trong khối:

![](image/Image11055.png)

Do đó, mọi bitcoin đều có thể truy vết được. Bạn có thể thấy thành phần chính xác của từng cục Bitcoin đi vào tài khoản của mình — nó được cấu thành từ đâu và đến từ đâu — và bạn có thể lần ngược từng phần của số tiền đó qua các tài khoản trước đó, ngược mãi về tận lúc nó được tạo ra lần đầu trong một giao dịch coinbase.

Tôi cố tình dùng chữ từng ‘cục tiền’ thay vì từng ‘Bitcoin’, bởi vì bạn không gửi bitcoin theo từng đồng một, mà chỉ gửi một tổng số lượng. Hãy xem cơ chế này hoạt động ra sao qua một ví dụ.

Hãy bắt đầu với một địa chỉ trống và giả sử bạn quen một thợ đào Bitcoin vừa tạo ra một ‘cục’ 12,5 BTC trong một giao dịch coinbase khi họ đào thành công một khối. Khoản 12,5 BTC này giống như một tờ tiền giấy duy nhất trong ví vật lý và cần phải được tiêu trọn vẹn một lần. Thợ đào thấy thương bạn vì bạn chẳng có đồng bitcoin nào và muốn cho bạn 1 BTC. Thế nên thợ đào tạo ra một giao dịch chi tiêu khoản 12,5 BTC đó cho hai người nhận: 1 BTC cho bạn, và 11,5 BTC trả lại cho chính cô ấy. Giờ đây bạn có một ‘cục’ 1 BTC trong tài khoản của mình.

Giờ là ngày may mắn của bạn và vài người khác lại cho bạn thêm BTC. Trong các giao dịch riêng rẽ tiếp theo, bạn nhận được các ‘cục’ 2 BTC và 3 BTC. Vậy giờ bạn có 6 BTC trong ví, chia làm ba cục: 1 BTC, 2 BTC và 3 BTC.

Nếu bạn muốn tặng 1,5 BTC cho một người bạn khác, bạn sẽ làm thế nào? Bạn có thể làm theo một vài cách khác nhau:

Lựa chọn 1: Tiêu cục 2 BTC
Bạn sẽ tạo một giao dịch trông như thế này:
Chi tiêu: cục 2 BTC
Thanh toán: 1,5 BTC cho bạn của bạn, cục 0,5 BTC làm tiền thối trả lại cho chính bạn

Lựa chọn 2: Tiêu cục 3 BTC
Bạn sẽ tạo một giao dịch trông như thế này:
Chi tiêu: cục 3 BTC
Thanh toán: 1,5 BTC cho bạn của bạn, cục 1,5 BTC làm tiền thối trả lại cho chính bạn

Lựa chọn 3: Tiêu hai cục 1 BTC và 2 BTC
Bạn sẽ tạo một giao dịch trông như thế này:
Chi tiêu: hai cục 1 BTC và 2 BTC
Thanh toán: 1,5 BTC cho bạn của bạn, cục 1,5 BTC làm tiền thối trả lại cho chính bạn

Lựa chọn 4: Tiêu hai cục 1 BTC và 3 BTC
Bạn sẽ tạo một giao dịch trông như thế này:
Chi tiêu: hai cục 1 BTC và 3 BTC
Thanh toán: 1,5 BTC cho bạn của bạn, cục 2,5 BTC làm tiền thối trả lại cho chính bạn

Lựa chọn 5: Tiêu cả ba cục 1 BTC, 2 BTC và 3 BTC
Bạn sẽ tạo một giao dịch trông như thế này:
Chi tiêu: ba cục 1 BTC, 2 BTC và 3 BTC
Thanh toán: 1,5 BTC cho bạn của bạn, cục 4,5 BTC làm tiền thối trả lại cho chính bạn

Mặc dù Lựa chọn 1 có vẻ hiển nhiên nhất và có lẽ là cách bạn sẽ làm nếu đang tiêu tiền giấy trong ví thật, về mặt lý thuyết bạn có thể chọn bất kỳ phương án nào trong số đó. Tất cả đều là những giao dịch khác nhau nhưng cùng đạt được một kết quả giống nhau. Những cục tiền nằm trong tài khoản của bạn được gọi là ‘UTXO’, viết tắt của Đầu ra giao dịch chưa chi tiêu (Unspent Transaction Outputs). Hầu hết mọi người tư duy theo kiểu ‘số dư tài khoản’ (tức tài khoản của tôi tăng lên hoặc giảm xuống), trong khi Bitcoin lại ‘tư duy’ theo giao dịch (giao dịch này chi tiêu khoản tiền này và đặt nó vào chỗ kia). Những cục tiền đó là kết quả hay đầu ra của một giao dịch, và chúng chưa được chi tiêu vì bạn vẫn chưa tiêu đến chúng. Bitcoin sẽ mô tả Lựa chọn 1 như sau:

Lựa chọn 1: Tiêu cục 2 BTC

Đầu vào giao dịch: (đây là số tiền đang được chi tiêu)

1. Cục 2 BTC

Đầu ra giao dịch: (đây là số tiền chưa được chi tiêu)

1. 1,5 BTC cho người bạn của bạn

2. Cục 0,5 BTC làm tiền thối trả lại cho chính bạn

Toàn bộ giao dịch này được băm, tạo cho nó một Mã giao dịch (Transaction ID) để các giao dịch tương lai có thể dùng làm tham chiếu. Nếu sau này bạn muốn tiêu khoản 0,5 BTC đã trả lại cho chính mình, bạn sẽ nói ‘hãy lấy đầu ra (2) từ giao dịch này, và chi tiêu nó như thế này…’

Bây giờ, giả sử bạn đã thực hiện Lựa chọn 1 nêu trên, thì trong tài khoản của bạn còn lại gì? Bạn bắt đầu với các cục 1, 2 và 3 BTC. Bạn đã tiêu cục 2 BTC và nhận lại 0,5 BTC. Vì thế bạn còn lại ba cục: 1 BTC, 3 BTC và cục 0,5 BTC mới. Blockchain ghi nhận rằng cục 0,5 BTC đến từ chính bạn, nên bất kỳ ai cũng có thể truy vết cục 0,5 BTC ngược về cục 2 BTC ban đầu, rồi truy tiếp về tài khoản gốc nơi nó xuất phát.

![](image/BBB_Diagram12.jpg)

Tiếp theo là gì?

Giao dịch được người gửi tạo lập và ký bằng Private Key của họ. Giao dịch đã ký này sau đó được gửi đến một Node (người giữ sổ) để xác thực theo các quy tắc nghiệp vụ (ví dụ: UTXO này có tồn tại không? Nó đã bị chi tiêu trước đó chưa?) và các quy tắc kỹ thuật (ví dụ: Giao dịch chứa bao nhiêu dữ liệu? Chữ ký số có hợp lệ không?); nếu được xác định là hợp lệ, người giữ sổ sẽ giữ giao dịch này trong một vùng chứa các ‘giao dịch chưa xác nhận’ mà họ đã nghe được, gọi là Mempool (Memory Pool — vùng nhớ chờ). Sau đó, họ truyền bá giao dịch này tới các nút lân cận trong mạng lưới. Mỗi nút lân cận đều thực hiện quy trình tương tự. Cuối cùng, một thợ đào hoặc người tạo khối sẽ nhặt giao dịch này lên và quyết định xem có muốn đóng gói nó vào một khối hay không, và nếu có, họ sẽ bắt đầu đào khối đó. Nếu thợ đào đào khối thành công, họ phát tán khối đó tới các thợ đào và người giữ sổ khác, và mỗi Node sẽ ghi nhận giao dịch này là đã được xác nhận trong một khối.

Mạng ngang hàng (Peer-to-Peer)

Khi mọi người nói Bitcoin là ‘ngang hàng (peer-to-peer)’, họ muốn nói đến điều gì?

Thứ nhất, dữ liệu được truyền giữa những người giữ sổ theo cách ngang hàng, tức là truyền trực tiếp chứ không thông qua một máy chủ trung tâm. Các giao dịch và khối được gửi qua lại giữa những người giữ sổ có vị thế ngang bằng nhau — nghĩa là họ là các nút ngang hàng (peer). Họ sử dụng internet để gửi dữ liệu cho nhau, thay vì dùng hạ tầng của bên thứ ba như mạng SWIFT vốn được các ngân hàng lớn sử dụng.

Thứ hai, thanh toán Bitcoin thường được mô tả là ngang hàng (tức không có bên trung gian). Nhưng điều này có hoàn toàn đúng không? Chỉ đúng ở một mức độ nhất định. Một giao dịch tiền mặt vật lý chắc chắn là ngang hàng vì không có tác nhân nào khác ngoài người trả tiền và người nhận tiền. Nhưng Bitcoin vẫn có các bên trung gian như thợ đào và người giữ sổ. Điểm khác biệt giữa thanh toán Bitcoin và thanh toán ngân hàng là ở chỗ, với thanh toán Bitcoin, các bên trung gian là không cố định và có thể thay thế cho nhau, trong khi các ngân hàng truyền thống và dịch vụ thanh toán tập trung lại là những bên trung gian cố định. Chẳng hạn, nếu bạn có tài khoản tại HSBC, bạn không thể chỉ thị cho một ngân hàng khác như Citibank chuyển tiền của bạn, nhưng trong Bitcoin, bất kỳ thợ đào nào cũng có thể đưa giao dịch của bạn vào khối mà họ đang đào.

Các mô hình phân phối dữ liệu ngang hàng giống như một mạng truyền tin đồn, nơi mỗi thành viên ngang hàng chia sẻ các bản cập nhật. Ở nhiều khía cạnh, mạng ngang hàng kém hiệu quả hơn mô hình khách-chủ (client-server), bởi dữ liệu bị sao chép và xác thực nhiều lần — mỗi máy tính làm một lần — và mỗi thay đổi dữ liệu lại tạo ra rất nhiều thông tin trao đổi ồn ào. Tuy nhiên, mỗi thành viên ngang hàng đều độc lập và mạng lưới vẫn có thể tiếp tục vận hành nếu một số Node tạm thời mất kết nối. Và vì không có máy chủ trung tâm nào có thể bị kiểm soát, mạng ngang hàng vững chắc hơn và chống chịu tốt hơn trước nguy cơ bị đánh sập, dù là vô tình hay cố ý.

Trong các mạng ngang hàng ẩn danh, và do đó không có sự tin cậy mặc định, mỗi thành viên ngang hàng cần vận hành dựa trên giả định rằng bất kỳ thành viên nào khác đều có thể là kẻ xấu. Vì vậy, mọi thành viên đều phải tự làm bài tập của mình là tự xác thực các giao dịch và khối, thay vì tin tưởng các thành viên khác. Toàn bộ mạng lưới sẽ hành động trung thực nếu phần lớn thành viên trong đó là các Node trung thực. Tiếp theo, chúng ta sẽ xem xét giới hạn của các hành vi xấu cùng những chi phí và động lực khuyến khích liên quan.

Những kẻ phá hoại

Những kẻ phá hoại có thể làm gì và không thể làm gì?

Tác động của một người giữ sổ ác ý rất hạn chế. Họ có thể giữ lại các giao dịch và từ chối chuyển tiếp chúng cho những người giữ sổ khác, hoặc trình bày một cái nhìn sai lệch về trạng thái của blockchain cho bất kỳ ai hỏi họ. Chỉ cần kiểm tra nhanh với các người giữ sổ khác là sẽ phát hiện ra ngay sự sai lệch.

Thợ đào ác ý có thể gây ra tác động lớn hơn một chút. Họ có thể:

- Cố gắng tạo ra các khối đưa vào hoặc loại trừ một số giao dịch cụ thể theo ý muốn của họ.

- Thực hiện chi tiêu gấp đôi bằng cách cố gắng tạo ra một ‘chuỗi dài hơn’ gồm các khối khiến những khối đã được chấp nhận trước đó trở thành ‘khối mồ côi’ và không còn thuộc chuỗi chính. Trên thực tế, họ chỉ có thể làm được điều này nếu nắm giữ một tỷ lệ đáng kể trong tổng năng lực băm của toàn mạng lưới.

Nhưng họ không thể:

- Đánh cắp bitcoin từ tài khoản của bạn, vì họ không thể làm giả chữ ký số của bạn.

- Tạo ra bitcoin từ hư không, vì không một thợ đào hay người giữ sổ nào khác chấp nhận giao dịch đó.

Do đó, tác động của một thợ đào ác ý thực chất cũng khá hạn chế. Hơn nữa, một thợ đào bị phát hiện tiếp tay cho hành vi chi tiêu gấp đôi có thể nhanh chóng bị phần còn lại của mạng lưới cô lập nếu cộng đồng ngầm đồng thuận hành động. Các thợ đào trung thực có thể thống nhất không xây dựng khối tiếp theo lên trên các khối do thợ đào ác ý đó tạo ra.

Tóm tắt

Các giao dịch là những chỉ thị thanh toán một lượng Bitcoin cụ thể (UTXO) từ một tài khoản (địa chỉ) do người dùng tự tạo sang một tài khoản khác. Các giao dịch được tạo bằng phần mềm ví, xác thực bằng chữ ký số duy nhất, sau đó gửi tới những người giữ sổ (Node) để từng người một xác thực chúng theo các quy tắc nghiệp vụ và kỹ thuật đã biết. Sau đó, những người giữ sổ đưa các giao dịch hợp lệ vào Mempool của mình và phân phối chúng tới các người giữ sổ khác mà họ đang kết nối.

Thợ đào gom các giao dịch riêng lẻ này vào thành các khối và cạnh tranh với nhau để đào khối bằng cách điều chỉnh nội dung khối, cụ thể là trường Nonce, cho đến khi mã băm của khối nhỏ hơn một con số mục tiêu nào đó. Con số mục tiêu này dựa trên thiết lập độ khó tại thời điểm đó, vốn được suy ra từ thời gian đã mất để đào nhóm khối trước đó nhằm đạt tần suất mục tiêu toàn mạng là một khối mới được đào mỗi 10 phút. Thợ đào nhận được động lực tài chính dưới dạng BTC mới và phí giao dịch mà họ có thể tự ghi có cho mình, nhằm bù đắp cho việc tiêu tốn nguồn lực thực hiện công việc băm cạnh tranh, lặp đi lặp lại cần thiết để tạo ra khối hợp lệ.

Các khối liên kết với nhau theo một trình tự duy nhất để tạo thành một sổ cái — blockchain của Bitcoin — được ghi nhận giống hệt nhau gần như đồng thời trên hàng nghìn máy tính khắp thế giới chạy phần mềm Bitcoin. Nếu một giao dịch Bitcoin không được ghi lại trên blockchain này, thì đó không phải là một giao dịch Bitcoin. Nó không tồn tại. Một giao dịch Bitcoin được ghi bên ngoài tệp dữ liệu này không cấu thành một phần của sổ cái.

Không có cơ quan trung ương nào kiểm soát sổ cái hoặc có thể kiểm duyệt những giao dịch cụ thể.

Các nền tảng hoặc hệ thống blockchain khác nhau vận hành theo những cách khác nhau. Nếu bạn nới lỏng hoặc thay đổi các mục tiêu hay ràng buộc, thiết kế của giải pháp cũng có thể thay đổi theo. Giải pháp có thể đơn giản hơn, như chúng ta sẽ thấy ở phần sau với các blockchain riêng tư (private blockchain), nơi khả năng chống kiểm duyệt không phải là yếu tố sống còn.

Hệ sinh thái của Bitcoin

![](image/Image11077.png)

Tổng hợp tất cả lại, chúng ta có thể thấy hệ sinh thái Bitcoin bao gồm các bên thực hiện những vai trò khác nhau. Thợ đào và người giữ sổ tập trung vào việc xây dựng và duy trì chính blockchain. Ví giúp mọi người dễ dàng sử dụng tiền mã hóa. Các sàn giao dịch (exchange) và đơn vị xử lý thanh toán tiền mã hóa đóng vai trò cầu nối giữa thế giới tiền pháp định và thế giới tiền mã hóa.

Bitcoin trong thực tế

Dù trên lý thuyết nghe rất hay, Bitcoin trong thực tế lại không phi tập trung như những gì người ta thường khiến bạn tin. Xét theo một số thước đo, nó không vận hành tốt như cách một số người ủng hộ vẫn tô vẽ.

Các Node giữ sổ

Mặc dù có khoảng 10.000 Node thực hiện nhiệm vụ giữ sổ và chuyển tiếp các giao dịch cùng các khối, phần lớn chúng đều đang chạy cùng một phần mềm được viết — và do đó bị kiểm soát — bởi một nhóm rất nhỏ các lập trình viên. Họ được gọi là các nhà phát triển ‘Bitcoin Core’ và phần mềm đó được gọi là ‘Bitcoin Core’.

![](image/Image11092.jpg)

Nguồn: coin.dance104

Các phiên bản, hay các bản triển khai khác không phải Bitcoin Core đều có những quy tắc hơi khác một chút nhưng không quá khác biệt đến mức gây ra sự không tương thích. Một số bản, chẳng hạn, có thể gắn thêm các cờ báo hiệu (flag) để thông báo rằng những người giữ sổ sẵn sàng áp dụng một thay đổi quy tắc nếu có đủ số người tham gia khác cũng phát đi tín hiệu tương tự.

Hoạt động khai thác (Mining)

Mặc dù bất kỳ ai cũng có thể đào, quy trình này đã trở nên khốc liệt đến mức những phần cứng và con chip mới được chế tạo riêng để đạt hiệu suất cực cao khi thực hiện phép băm SHA-256. Chip ASIC (Application Specific Integrated Chips — vi mạch tích hợp chuyên dụng) đã trở thành chuẩn mực cho việc đào Bitcoin từ năm 2014 và vượt xa mọi dạng phần cứng khác về hiệu quả sử dụng năng lượng cho hoạt động khai thác Bitcoin. Dave Hudson đã phân tích tác động của chip ASIC trong blog xuất sắc của ông mang tên Hashing It105. Trên truyền thông đại chúng, năng lực tính toán của những con chip thiết kế riêng này thường được so sánh với năng lực tính toán của các siêu máy tính, nhưng chip ASIC không thể vận hành như máy tính đa dụng, nên mọi sự so sánh với siêu máy tính đều vô nghĩa. Chỉ có rất ít thực thể có thể đào có lãi, thường sử dụng các ‘trang trại đào’ (mining farm) chuyên dụng tập trung ở những khu vực có giá điện rẻ. Biểu đồ dưới đây cho thấy các thợ đào và tỷ lệ khối họ đã đào được gần đây. Tỷ lệ khối mà họ đào được gần tương đương với tỷ trọng năng lực băm của họ trên tổng năng lực băm của toàn mạng lưới.

![](image/Image11100.png)

Khai thác Bitcoin không hề phi tập trung đến thế! Nguồn: blockchain.info106

Một số trong đó là các thực thể khai thác đơn lẻ. Số khác là các hội nhóm (syndicate) mà bất kỳ ai cũng có thể tham gia, đóng góp năng lực băm và nhận phần thưởng tỷ lệ thuận với mức đóng góp của mình. Theo ước tính, khoảng 80% năng lực băm nằm dưới sự kiểm soát của các thực thể Trung Quốc. BTC.com, Antpool, BTC.TOP, F2Pool, viaBTC đều là các nhóm của Trung Quốc107, và một công ty tên là Bitmain sở hữu cả BTC.com lẫn Antpool. Do đó, chỉ cần ba hội thợ đào (mining pool) hàng đầu bắt tay nhau, họ có thể tái tổ chức các khối và dàn xếp các vụ chi tiêu gấp đôi, và chẳng ai ngăn nổi họ vì họ đại diện cho hơn 50% tổng năng lực băm. Vậy nên đây không phải là một hệ thống được phi tập trung tốt.

Người ta thường lập luận rằng thợ đào sẽ không làm vậy vì hành động đó sẽ gây mất niềm tin vào Bitcoin, khiến giá lao dốc, và lượng bitcoin họ đang nắm giữ sẽ mất giá. Tuy nhiên, một nhóm thợ đào tinh ranh thực hiện phi vụ này hoàn toàn có thể mở một vị thế bán khống (short trading position) tạm thời quy mô lớn ngay trước khi thực hiện chi tiêu gấp đôi và kiếm lời từ cú sụt giảm giá của BTC.

Phần cứng khai thác

Như đã thảo luận, thợ đào sử dụng các con chip chuyên dụng gọi là ASIC, được thiết kế và chế tạo riêng nhằm tối ưu hiệu suất băm SHA256. Các nhà sản xuất chip thương mại vốn chậm chân trong việc thiết kế những con chip tối ưu cho phép băm SHA256, nên nhu cầu thị trường đã tạo ra một ngành công nghiệp chuyên biệt thay thế chuyên cung cấp ASIC Bitcoin. Nhà cung cấp chính trong mảng này là Bitmain — cũng chính là công ty Trung Quốc đang kiểm soát hai hội thợ đào lớn nhất. Ước tính Bitmain sản xuất phần cứng dùng để đào 70–80% tổng số khối trong Bitcoin108. Hoạt động sản xuất phần cứng Bitcoin cũng không được phi tập trung tốt.

Quyền sở hữu BTC

Quyền sở hữu BTC cũng cho thấy sự tập trung vào tay một số ít người:

![](image/Image11109.jpg)

Nguồn: bitinfocharts.com109

Theo phân tích này, gần 90% giá trị nằm dưới sự sở hữu của chưa đầy 0,7% số địa chỉ. Tất nhiên, chúng ta phải nhìn nhận dạng phân tích này một cách thận trọng. Một số ví lớn do các sàn giao dịch kiểm soát, nơi họ lưu ký coin thay mặt cho rất nhiều người dùng. Vì thế bảng số liệu này có thể đang phóng đại mức độ tập trung quyền sở hữu Bitcoin. Ở chiều ngược lại, một số người có thể chia nhỏ số bitcoin của họ ra nhiều ví khác nhau để tránh gây chú ý. Điều này rất dễ làm. Do đó, bảng số liệu cũng có thể đang đánh giá thấp mức độ tập trung quyền sở hữu Bitcoin. Tuy nhiên, khả năng rất cao là, cũng giống như trong thế giới phi tiền mã hóa, một số rất ít người nắm giữ phần lớn giá trị. Thật bất ngờ làm sao!

Nâng cấp giao thức Bitcoin

Việc nâng cấp mạng lưới và giao thức Bitcoin cũng khá tập trung. Các thay đổi được đề xuất thông qua ‘Đề xuất Cải tiến Bitcoin’ (Bitcoin Improvement Proposals - BIP). Đây là những tài liệu mà bất kỳ ai cũng có thể viết, nhưng tất cả đều đổ về một trang web duy nhất: https://github.com/bitcoin/bips. Nếu đề xuất đó được viết vào phần mềm Bitcoin Core trên GitHub tại https://github.com/bitcoin/Bitcoin, nó sẽ trở thành một phần của bản nâng cấp — phiên bản kế tiếp của ‘Bitcoin Core’, vốn là phần mềm được sử dụng rộng rãi nhất, hay còn gọi là ‘bản triển khai tham chiếu’ (reference implementation) của giao thức. Như chúng ta đã thấy, phần mềm này được đại đa số người tham gia vận hành.

Phí giao dịch

![](image/Image11117.png)

Về lý thuyết, phí giao dịch thu được trên mỗi khối nhằm bù đắp cho sự sụt giảm của phần thưởng khối khi mạng lưới ngày càng phổ biến theo thời gian. Thực tế cho thấy điều này dường như không diễn ra suôn sẻ như vậy.

![](image/Image11126.png)

Nguồn: tradeblock.com110

Biểu đồ cho thấy ngoại trừ một đợt tăng vọt ngắn ngủi vào cuối năm 2017, tổng phí giao dịch vẫn ì ạch ở mức thấp quanh khoảng 200 BTC mỗi tuần. Hãy so sánh con số này với 12.600 BTC mới được tạo ra từ phần thưởng coinbase mỗi tuần (12,5 BTC mỗi khối × 6 khối/giờ × 24 giờ/ngày × 7 ngày/tuần = 12.600 BTC — con số đã giảm một nửa vào năm 2016 và dự kiến giảm một nửa lần nữa vào năm 2020). Nếu không có sự gia tăng đáng kể về phí giao dịch để bù đắp, rõ ràng kinh tế học của hoạt động khai thác Bitcoin sẽ thay đổi.

Những tiền thân của Bitcoin

Bitcoin, giống như hầu hết các phát kiến đột phá, không tự nhiên xuất hiện từ khoảng không. Bitcoin được xây dựng bằng cách kế thừa các kinh nghiệm trước đó và lắp ghép nhiều ý tưởng đã được kiểm chứng theo một cách sáng tạo để tạo ra những đặc tính mới cho tiền mặt kỹ thuật số phi tập trung.

Dưới đây là một số công nghệ và ý tưởng có thể đã truyền cảm hứng trực tiếp hoặc gián tiếp cho Bitcoin:

Digicash

Thật khó để đánh giá hết tầm ảnh hưởng của David Chaum đối với phong trào tiến tới tiền mặt điện tử — theo cách hiểu của ông là một tài sản kỹ thuật số bảo vệ quyền riêng tư có thể dùng để thanh toán các nghĩa vụ tài chính. Chaum, một nhà hoạt động cypherpunk (nhà hoạt động bảo mật mật mã) đời đầu, đã mô tả khái niệm này vào năm 1983 trong bài báo nhan đề ‘Blind signatures for untraceable payments’ (Chữ ký mù cho các khoản thanh toán không thể truy vết) trên tạp chí Advances in Cryptology Proceedings. Ông muốn một ngân hàng có thể tạo ra các cục tiền mặt kỹ thuật số được ký số cho khách hàng của mình. Khách hàng có thể tiêu tiền mặt kỹ thuật số đó tại các cửa hàng, và các cửa hàng sau đó sẽ đổi tiền mặt kỹ thuật số lấy tiền thật tại ngân hàng. Khi người bán đổi tiền mặt kỹ thuật số, ngân hàng sẽ thấy đồng tiền đó hợp lệ, nhưng không biết ban đầu đồng tiền đó đã được cấp cho khách hàng nào của mình. Do đó, các giao dịch cá nhân hoàn toàn ẩn danh đối với ngân hàng. Digicash là công ty đặt trụ sở tại Amsterdam được thành lập để thương mại hóa công nghệ này. Hệ thống được gọi là eCash, đôi khi là Chaumian eCash, với các token mang tên CyberBucks. Mặc dù một vài ngân hàng đã thử nghiệm CyberBucks, Digicash vẫn phải nộp đơn xin phá sản vào năm 1998 vì không thể ký được thỏa thuận nào để duy trì hoạt động.

b-money

Vào tháng 11 năm 1998, Wei Dai, một nhà nghiên cứu mật mã học và cypherpunk được đào tạo tại Mỹ, đã công bố một bài viết ngắn111 mô tả b-money dưới hai giao thức. b-money sẽ vận hành trên một mạng lưới không thể truy vết, nơi người gửi và người nhận chỉ được định danh bằng các bút danh kỹ thuật số (tức Public Key). Mọi thông điệp đều được người gửi ký và mã hóa cho người nhận. Các giao dịch sẽ được phát tán tới một mạng lưới máy chủ chịu trách nhiệm theo dõi số dư tài khoản và cập nhật chúng khi nhận được thông điệp giao dịch đã ký. Việc tạo tiền sẽ được những người tham gia thống nhất trong một cuộc đấu giá định kỳ.

Hashcash

Năm 1992, Cynthia Dwork và Moni Naor đã mô tả một kỹ thuật giảm thư rác (email rác) trong bài báo112 ‘Pricing via Processing or Combatting Junk Mail’ (Định giá qua xử lý hay Chống thư rác), bằng cách tạo ra một rào cản mà người gửi email phải vượt qua trước khi gửi thư. Người gửi email phải đính kèm một dạng bằng chứng hoặc biên lai vào email gửi đi để chứng minh họ đã phải chịu một ‘chi phí’ rất nhỏ. Người nhận sẽ từ chối các email gửi đến nếu thiếu biên lai này. ‘Chi phí’ mà người gửi phải gánh chịu rất nhỏ bé ở lưu lượng email thông thường, nhưng sẽ cộng dồn lên và làm nản lòng những kẻ phát tán thư rác gửi đi hàng triệu email. ‘Chi phí’ này không phải khoản tiền trả cho bên thứ ba, mà phát sinh dưới dạng ‘công việc’ thông qua các phép tính lặp đi lặp lại bắt buộc phải thực hiện để đảm bảo email được chấp nhận. Do đó, biên lai chính là một ‘bằng chứng’ cho thấy các phép tính lặp lại, hay ‘công việc’, đã được hoàn thành — dẫn đến cụm từ ‘bằng chứng công việc’ (proof-of-work).

Năm 1997, Adam Back đề xuất một ý tưởng tương tự113 và mô tả một ‘cơ chế tem bưu chính dựa trên va chạm băm một phần’ mà ông đặt tên là ‘Hashcash’. Hoạt động khai thác Bitcoin sử dụng khái niệm buộc ai đó phải làm một phần việc và chứng minh họ đã làm xong trước khi cho phép họ tiếp cận một tài nguyên. Ông tiếp nối vào năm 2002 với bài báo114 ‘Hashcash—A Denial of Service Counter-Measure’ (Hashcash — Một biện pháp đối phó tấn công từ chối dịch vụ), mô tả những cải tiến và ứng dụng của bằng chứng công việc, bao gồm việc dùng hashcash làm cơ chế đúc tiền cho đề xuất tiền mặt điện tử b-money của Wei Dai.

e-gold

E-gold là một trang web ra mắt năm 1996, do Gold & Silver Reserve Inc. (G&SR) vận hành dưới tên ‘e-gold Ltd’, cho phép khách hàng mở tài khoản và giao dịch các đơn vị vàng với nhau. Các đơn vị kỹ thuật số này được bảo chứng bằng vàng cất giữ trong két an toàn ngân hàng tại Florida, Mỹ. E-gold không yêu cầu người dùng chứng minh danh tính, và điều này khiến nó trở nên hấp dẫn đối với thế giới ngầm. Nó đã trở nên vô cùng thành công. Theo báo cáo, hệ thống này có tới 3,5 triệu tài khoản tại 165 quốc gia vào năm 2005 với 1.000 tài khoản mới được mở mỗi ngày115, nhưng trang web cuối cùng đã bị đóng cửa do gian lận và các cáo buộc tiếp tay cho tội phạm116. Khác với Bitcoin, nó sử dụng một sổ cái tập trung.

Liberty Reserve

Giống như e-gold, Liberty Reserve, đặt trụ sở tại Costa Rica, cho phép khách hàng mở tài khoản chỉ với vài thông tin cá nhân sơ sài, chẳng có gì ngoài tên, địa chỉ email và ngày sinh. Liberty Reserve chẳng hề cố gắng xác minh những thông tin này, ngay cả với những tài khoản giả mạo lộ liễu mang tên ‘Mickey Mouse’ vân vân. Trong một cuộc điều tra117, một đặc vụ Mỹ đã mở thành công một tài khoản hoạt động bình thường với tên người dùng ‘ToStealEverything’ dưới tên ‘Joe Bogus’, sống tại ‘123 Fake Main Street’ ở thành phố ‘Completely Made Up City, New York’ và ghi rõ mục đích sử dụng là cho ‘những chuyện mờ ám’. Do kiểm soát lỏng lẻo, Liberty Reserve bị sử dụng rộng rãi cho hoạt động rửa tiền và các nguồn thu bất hợp pháp khác, với hơn $6 tỷ theo ABC News118. Nó phục vụ hơn 1 triệu khách hàng trước khi bị Chính phủ Mỹ đóng cửa vào năm 2013 theo Đạo luật Yêu nước (Patriot Act).

Napster

Napster là một hệ thống chia sẻ tệp ngang hàng hoạt động từ năm 1999 đến năm 2001. Do Shawn Fanning và Sean Parker sáng lập, hệ thống này rất được ưa chuộng bởi những người thích chia sẻ nhạc, đặc biệt ở định dạng mp3, mà không muốn trả tiền mua. Ý tưởng của nó là cho phép bất kỳ ai sao chép và chia sẻ nội dung lưu trên ổ cứng của người dùng khác. Ở thời kỳ đỉnh cao, dịch vụ này có khoảng 80 triệu người dùng đăng ký. Cuối cùng nó bị đóng cửa vì cách tiếp cận dễ dãi đối với việc chia sẻ tài liệu có bản quyền không được lòng những bên nắm giữ quyền lợi đối với các tài liệu đó.

Điểm yếu kỹ thuật của Napster là nó vẫn có các máy chủ trung tâm. Khi một người dùng tìm kiếm một bài hát, máy tính của họ gửi yêu cầu tìm kiếm tới máy chủ trung tâm của Napster, máy chủ này trả về danh sách các máy tính đang lưu bài hát đó và cho phép người dùng kết nối tới một trong số chúng (đây là phần ngang hàng) để tải bài hát về. Mặc dù bản thân Napster không lưu trữ nội dung, nó giúp người dùng dễ dàng tìm thấy những người khác đang lưu trữ. Các dịch vụ tập trung và những thực thể vận hành chúng rất dễ bị đánh sập, và đúng là như vậy, để rồi vai trò của nó được thay thế bởi BitTorrent — một hệ thống chia sẻ tệp ngang hàng phi tập trung.

Mojo Nation

Theo CEO Jim McCoy, Mojo Nation là một dự án mã nguồn mở lai giữa Napster và eBay. Ra mắt vào khoảng năm 2000119, dự án kết hợp việc chia sẻ tệp với các giao dịch vi mô bằng một token tên là Mojo, để những người chia sẻ tệp được trả công cho việc chia sẻ nội dung. Hệ thống chia nhỏ các tệp thành từng mảnh đã mã hóa và phân tán chúng sao cho không một máy tính đơn lẻ nào lưu giữ toàn bộ một tệp. Mojo Nation không tạo được sức hút, nhưng Zooko Wilcox-O’Hearn, người từng làm việc cho Mojo Nation, sau này đã sáng lập Zcash — một loại tiền mã hóa tập trung vào quyền riêng tư giao dịch.

BitTorrent

BitTorrent là một giao thức chia sẻ tệp ngang hàng thành công vẫn được sử dụng rộng rãi cho đến ngày nay. Nó được phát triển bởi BitTorrent Inc, một công ty do Bram Cohen — người từng làm việc tại Mojo Nation — đồng sáng lập. BitTorrent rất phổ biến với những người chia sẻ nhạc và phim, những người có lẽ từng dùng Napster trước đây. Giao thức này mang tính phi tập trung: mỗi yêu cầu tìm kiếm được gửi từ người dùng này sang người dùng khác thay vì qua một máy chủ tìm kiếm trung tâm. Vì không có điểm quản trị trung tâm, nó rất khó bị kiểm duyệt và đánh sập.

Xét như một quy luật xuyên suốt, dù chúng ta xem xét tiền tệ (e-Gold, Liberty Reserve, Bitcoin, v.v.) hay dữ liệu (Napster, BitTorrent, v.v.), bằng chứng đều cho thấy các giao thức phi tập trung có sức chống chịu trước việc bị đóng cửa cao hơn hẳn các dịch vụ có một điểm kiểm soát hoặc điểm lỗi duy nhất. Tôi kỳ vọng xu hướng phi tập trung hóa sẽ còn tiếp tục trong tương lai, một phần xuất phát từ nỗi lo ngại rằng nhà chức trách đang vươn tay quá sâu vào các vấn đề xã hội riêng tư.

Lịch sử sơ khai của Bitcoin

Lịch sử của Bitcoin rất phong phú và đầy màu sắc, rực rỡ hơn nhiều so với những gì một số quan niệm truyền miệng vẫn kể. Một số người ủng hộ Bitcoin thường nói ‘Bitcoin (tức giao thức) chưa từng bị hack bao giờ’, nhưng họ đã nhầm. Bitcoin từng bị hack rồi. Dưới đây là tuyển tập các sự kiện từ historyofBitcoin.org120 và Bitcoin Wiki121 kèm theo bình luận cá nhân của tôi về những sự kiện này.

2007

Một người ẩn danh lấy bút danh Satoshi Nakamoto bắt đầu phát triển Bitcoin.

18 tháng 8 năm 2008

Trang web bitcoin.org được đăng ký thông qua anonymousspeech.com, một đơn vị môi giới chuyên đăng ký tên miền thay cho những khách hàng muốn giữ ẩn danh. Điều này cho thấy quyền riêng tư quan trọng đến mức nào đối với cá nhân hoặc nhóm người đứng sau Bitcoin.

31 tháng 10 năm 2008

Sách trắng Bitcoin, được viết dưới bút danh Satoshi Nakamoto, được phát hành trên một danh sách gửi thư (mailing list) ít người biết nhưng đầy thú vị là metzdowd.com — nơi rất được giới cypherpunk yêu thích. Wikipedia viết về cypherpunk như sau:

Cypherpunk là bất kỳ nhà hoạt động nào ủng hộ việc sử dụng rộng rãi mật mã học mạnh và các công nghệ tăng cường quyền riêng tư như một con đường dẫn tới thay đổi xã hội và chính trị. Ban đầu liên lạc qua danh sách gửi thư điện tử cypherpunks, các nhóm không chính thức này hướng tới việc đạt được quyền riêng tư và bảo mật thông qua việc chủ động sử dụng mật mã học. Giới cypherpunk đã tham gia vào một phong trào sôi nổi từ cuối thập niên 1980.

Bản sách trắng ngắn ngủi này được những người tin tưởng Bitcoin xem như một thứ kinh thánh.

3 tháng 1 năm 2009

Khối khởi thủy (genesis block — khối đầu tiên) được đào thành công. Tại khoảnh khắc đó, 50 đồng bitcoin đầu tiên được tạo ra từ hư không và ghi nhận trên blockchain của Bitcoin trong khối đầu tiên — khối số 0. Giao dịch chứa phần thưởng khai thác, tức giao dịch được gọi là ‘coinbase’, có nhúng dòng chữ:

‘The Times 03/Jan/2009 Chancellor on brink of second bailout for banks’ (Thời báo The Times ngày 03/01/2009: Bộ trưởng Tài chính bên bờ vực gói cứu trợ ngân hàng lần hai)

Dòng chữ này dẫn lại tiêu đề của tờ báo Anh The Times. Đây được coi là bằng chứng cho thấy khối này không thể nào được đào sớm hơn ngày hôm đó một cách đáng kể, và dòng tiêu đề có lẽ được chọn một cách có chủ ý vì hàm ý của nó: Khi ngân hàng sụp đổ, thua lỗ của họ được xã hội hóa; còn đây là Bitcoin — nó không cần đến ngân hàng.

![](image/Image11134.png)

Nguồn: thrivemovement.com122

Vì thế hãy cảnh giác với những người khoe rằng họ đã ‘tham gia Bitcoin’ từ trước năm 2009! Tôi từng ngồi trên một số tọa đàm nơi các diễn giả khác cố tạo uy tín bằng cách kể mình đã gắn bó với Bitcoin sớm đến mức nào. Đôi khi, vì quá hăng say, họ cố thuyết phục những khán giả háo hức rằng họ đã có mặt từ trước năm 2009…

Một chi tiết thú vị bên lề: 50 BTC được đào trong khối đầu tiên không thể chi tiêu được. Chúng nằm yên tại địa chỉ 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa, nhưng chủ tài khoản — giả định là Satoshi, dù người đó là ông ấy, bà ấy hay một nhóm người — cũng không thể chuyển chúng cho ai khác do một lỗi kỳ quặc trong mã nguồn.

9 tháng 1 năm 2009

Phiên bản 0.1 của phần mềm Bitcoin được Satoshi Nakamoto phát hành kèm theo mã nguồn. Điều này cho phép mọi người xem xét mã nguồn, tải về và chạy phần mềm, trở thành cả người giữ sổ lẫn thợ đào. Nhờ vậy Bitcoin trở nên dễ tiếp cận với bất kỳ ai muốn tải xuống và sử dụng. Các nhà phát triển có thể kiểm tra kỹ lưỡng mã nguồn và phát triển thêm trên nền tảng đó nếu muốn đóng góp.

12 tháng 1 năm 2009

Khoản thanh toán Bitcoin đầu tiên được thực hiện từ địa chỉ của Satoshi tới địa chỉ của Hal Finney trong khối 170123 — lần dịch chuyển bitcoin đầu tiên được ghi nhận. Hal Finney là một nhà mật mã học, cypherpunk và lập trình viên, và một số người tin rằng ông là một phần đứng sau bút danh Satoshi.

6 tháng 2 năm 2010

Sàn giao dịch Bitcoin đầu tiên, ‘The Bitcoin Market’, được tạo ra bởi người dùng diễn đàn bitcointalk.org có biệt danh ‘dwdollar’124.

![](image/Image11143.png)

Trước đó, mọi người vẫn giao dịch bitcoin nhưng theo cách khá tự phát trong các phòng trò chuyện và bảng tin trực tuyến. Một sàn giao dịch là bước đầu tiên giúp mọi người mua bán bitcoin dễ dàng hơn và tăng tính minh bạch về giá.

22 tháng 5 năm 2010

Ngày Pizza (Pizza Day)! Đây là lần đầu tiên được ghi nhận bitcoin được dùng để thanh toán cho một thứ gì đó trong thế giới thực. Laszlo Hanyecz, một lập trình viên ở Florida, Mỹ, đã đề nghị trả 10.000 BTC cho một chiếc pizza trên diễn đàn bitcointalk125.

![](image/Image11151.png)

Một lập trình viên khác là Jeremy Sturdivant (‘jercos’) đã nhận lời đề nghị đó và gọi cho Domino’s Pizza (không phải Papa Johns như báo chí thường đưa tin nhầm) để đặt giao hai chiếc pizza tới nhà Laszlo. Anh nhận được 10.000 BTC126 từ Laszlo.

![](image/Image11160.jpg)

Đây là giao dịch đó127:

![](image/Image11170.png)

Laszlo vẫn giữ lời đề nghị đó và trong suốt tháng tiếp theo đã nhận thêm nhiều chiếc pizza với giá 10.000 BTC mỗi lần, trước khi hủy bỏ đề nghị này:

![](image/Image11185.jpg)

Đây là giao dịch đầu tiên mà bitcoin được sử dụng cho một hoạt động kinh tế thực sự ngoài việc mua đi bán lại thuần túy.

17 tháng 7 năm 2010

Jed McCaleb (người gần đây hơn đã sáng lập Stellar, một nền tảng tiền mã hóa phát triển dựa trên Ripple) đã chuyển đổi sàn giao dịch thẻ bài của mình thành một sàn giao dịch Bitcoin. ‘Mt Gox’, thường được phát âm là ‘mount gox’, là viết tắt của ‘Magic: The Gathering Online eXchange’. Magic: The Gathering là một trò chơi thẻ bài sưu tầm, và trang web ban đầu được dùng để giao dịch thẻ bài trước khi chuyển sang làm sàn giao dịch Bitcoin. Ban đầu, bạn có thể nạp tiền vào tài khoản Mt Gox bằng PayPal, nhưng đến tháng 10 họ chuyển sang dùng Liberty Reserve. Mt Gox cuối cùng đã sụp đổ vào giai đoạn tháng 11 năm 2013 – tháng 2 năm 2014, nhưng ở thời kỳ hoàng kim, nó từng là sàn giao dịch lớn nhất, nổi tiếng nhất và được sử dụng nhiều nhất.

15 tháng 8 năm 2010

Giao thức của Bitcoin bị hack. Đừng vội tin câu chuyện phổ biến rằng ‘Bản thân Bitcoin chưa từng bị hack’. Một lỗ hổng tiềm tàng đã được phát hiện, và ai đó đã khai thác lỗ hổng này tại khối 74.638 để tự tạo ra 184 tỷ bitcoin cho riêng mình. Giao dịch kỳ quặc này nhanh chóng bị phát hiện và, với sự đồng thuận của đa số cộng đồng, toàn bộ blockchain đã bị ‘phân nhánh’ (fork), đưa nó quay ngược về trạng thái trước đó (chúng ta sẽ thảo luận về phân nhánh ở phần sau).

Vậy là rõ về cái gọi là tính bất biến của blockchain Bitcoin: luôn luôn có những ngoại lệ.

Lỗi này sau đó đã được vá. Bruno Skvorc đã viết một bài giải thích rất hay về cách sự việc xảy ra trên blog bitfalls.com của mình128, và diễn đàn bitcointalk cũng có một chủ đề thảo luận129 nơi các nhà phát triển chủ chốt bàn về lỗi này.

![](image/Image11200.png)

Nếu có ai bảo Bitcoin chưa từng bị hack, hãy hỏi lại họ: ‘Thế còn lỗi tràn số nguyên (integer overflow) hồi tháng 8 năm 2010 khi ai đó tự gửi cho mình 184 tỷ bitcoin thì sao?’

18 tháng 9 năm 2010

Hội thợ đào đầu tiên, Slush’s pool, đã đào được khối đầu tiên của mình. Hội thợ đào là một tổ chức nơi nhiều người tham gia gộp chung năng lực băm của họ lại để có cơ hội thắng khối cao hơn. Những người tham gia chia sẻ phần thưởng với nhau theo tỷ lệ tương ứng với năng lực băm mà họ đóng góp, hơi giống một nhóm chung tiền mua vé số. Các hội thợ đào ngày càng trở nên quan trọng theo thời gian.

7 tháng 1 năm 2011

12 BTC được đổi lấy $300.000.000.000.000. Đây có lẽ là tỷ giá hối đoái cao nhất mà Bitcoin từng đạt được. Tuy nhiên, đồng đô la được nhắc đến ở đây là đô la Zimbabwe. Đồng đô la Zimbabwe là một ví dụ điển hình cho thấy mọi thứ có thể đi chệch hướng đến mức nào trong một nền kinh tế thất bại, và là lời nhắc nhở rằng tiền pháp định cần phải được quản lý tốt.

9 tháng 2 năm 2011

Trên sàn giao dịch Bitcoin Mt Gox, Bitcoin đạt ngưỡng ngang giá với đồng đô la Mỹ (1 BTC = 1 USD).

6 tháng 3 năm 2011

Jed McCaleb bán lại trang web và sàn giao dịch Mt Gox cho một doanh nhân người Pháp là Mark Karpeles đang sinh sống tại Tokyo. Jed bán đi với kỳ vọng rằng Mark sẽ làm tốt hơn trong việc mở rộng sàn giao dịch này. Đáng tiếc là Mark đã không đáp ứng được kỳ vọng đó. Mt Gox nộp đơn xin phá sản vào năm 2014 và Mark cuối cùng phải ngồi tù.

27 tháng 4 năm 2011

VirWoX, một trang web cho phép khách hàng chuyển đổi giữa tiền pháp định và Linden Dollars (loại tiền ảo dùng trong trò chơi máy tính Second Life), đã tích hợp Bitcoin. Giờ đây mọi người có thể trao đổi trực tiếp giữa bitcoin và Linden Dollars. Đây có lẽ là sàn giao dịch chuyển đổi từ tiền ảo sang tiền ảo đầu tiên.

1 tháng 6 năm 2011

Tạp chí WIRED xuất bản một bài báo nổi tiếng, ‘Underground website lets you buy any drug imaginable’ (Trang web ngầm cho phép bạn mua mọi loại ma túy có thể tưởng tượng)130, do Adrian Chen viết. Bài báo mô tả một trang web có tên The Silk Road, ra mắt vào tháng 2 năm 2011 và được điều hành bởi chàng trai 27 tuổi Ross William Ulbricht dưới biệt danh ‘Dread Pirate Roberts’131. The Silk Road được ví như một dạng ‘eBay cho ma túy’ — một khu chợ trên mạng tối (darknet), chỉ có thể truy cập thông qua trình duyệt đặc biệt Tor132, chuyên kết nối người mua và người bán ma túy cùng các món hàng bất hợp pháp hoặc đáng ngờ khác. Bitcoin được sử dụng làm phương thức thanh toán.

![](image/Image11208.jpg)

Nguồn: stopad.io133.

Đây là cách bài báo đó mô tả về Bitcoin:

Về mặt giao dịch, Silk Road không chấp nhận thẻ tín dụng, PayPal hay bất kỳ hình thức thanh toán nào có thể bị truy vết hoặc chặn đứng. Thứ tiền duy nhất có giá trị ở đây là Bitcoin.

Bitcoin được gọi là một ‘tiền mã hóa’, phiên bản trực tuyến tương đương với một túi giấy nâu đựng đầy tiền mặt. Bitcoin là một loại tiền tệ ngang hàng, không do ngân hàng hay chính phủ phát hành, mà được tạo ra và điều tiết bởi một mạng lưới máy tính của những người nắm giữ Bitcoin khác. (Cái tên ‘Bitcoin’ bắt nguồn từ công nghệ chia sẻ tệp tiên phong BitTorrent.) Chúng được cho là không thể truy vết và được tung hô bởi giới cyberpunk, những người theo chủ nghĩa tự do cá nhân (libertarian) và chủ nghĩa vô chính phủ — những người mơ về một nền kinh tế kỹ thuật số phân tán nằm ngoài vòng pháp luật, nơi tiền chảy xuyên biên giới tự do như những bit dữ liệu.

Để mua thứ gì đó trên Silk Road, trước tiên bạn cần mua một ít bitcoin bằng một dịch vụ như Sàn giao dịch Bitcoin Mt. Gox. Sau đó, tạo một tài khoản trên Silk Road, nạp bitcoin vào và bắt đầu mua ma túy. Một Bitcoin có giá khoảng $8,67, dù tỷ giá biến động dữ dội mỗi ngày.

Đây là lần đầu tiên Bitcoin thu hút sự chú ý của đông đảo công chúng. The Silk Road cuối cùng đã bị nhà chức trách Mỹ đánh sập vào tháng 10 năm 2013, dù rất nhiều bản sao ăn theo đã mọc lên thay thế.

14 tháng 6 năm 2011

Wikileaks và các tổ chức khác bắt đầu chấp nhận quyên góp bằng bitcoin. Bitcoin hấp dẫn các tổ chức này nhờ khả năng chống kiểm duyệt (censorship resistance) của nó. Trong khi chính phủ khá dễ dàng gây sức ép lên các hệ thống thanh toán truyền thống (ngân hàng, PayPal, v.v.) để giám sát giao dịch, phong tỏa tài sản và đóng băng tài khoản, thì tiền mã hóa mang lại một cơ chế gây quỹ thay thế. Việc điều này là tốt hay xấu, tất nhiên, tùy thuộc vào quan điểm mỗi người…

20 tháng 6 năm 2011

Có lẽ đây là bằng chứng được ghi nhận đầu tiên134 về một cửa hàng bán lẻ vật lý ngoài đời thực chấp nhận Bitcoin làm phương tiện thanh toán. Room 77, một nhà hàng đặt tại Berlin, Đức đã bán đồ ăn nhanh để đổi lấy bitcoin.

![](image/Image11218.png)

2 tháng 9 năm 2011

Mike Caldwell bắt đầu chế tác những đồng bitcoin vật lý mà ông gọi là tiền xu Casacius (Casacius coins). Chúng là những đĩa kim loại vật lý, mỗi đĩa có gắn một Private Key duy nhất nằm ẩn phía sau một miếng tem ảnh ba chiều (hologram). Private Key của mỗi đồng xu được liên kết với một địa chỉ chứa sẵn một lượng bitcoin nhất định, đúng như mệnh giá khắc trên đồng xu.

![](image/Image11226.png)

Nguồn: Bitcoin wiki135.

Những đồng xu Casascius này chính là hình ảnh đại diện vật lý xuất hiện trong vô số ảnh minh họa cho các bài báo về bitcoin. Chúng cũng được săn đón như những món đồ sưu tầm và có giá cao hơn nhiều so với giá trị lượng bitcoin chứa bên trong, đặc biệt là phiên bản đầu tiên vốn còn dính một lỗi chính tả.

8 tháng 5 năm 2012

Satoshi Dice là một trang web cờ bạc ra mắt vào ngày 24 tháng 4 năm 2012. Người dùng có thể gửi bitcoin tới những địa chỉ cụ thể với cơ hội thắng gấp tới 64.000 lần số tiền đặt cược ban đầu. Mỗi địa chỉ có một tỷ lệ trả thưởng và xác suất thắng khác nhau. Vào ngày 8 tháng 5, trang web này chiếm tới hơn một nửa tổng khối lượng giao dịch trên blockchain của Bitcoin. Satoshi Dice do Erik Voorhees — một người theo chủ nghĩa tự do cá nhân — tạo ra và cực kỳ ăn khách. Những người tiếp cận sớm dường như có niềm đam mê cờ bạc, vả lại khi đó họ cũng chẳng có nhiều việc khác để làm với số bitcoin của mình.

![](image/Image11237.jpg)

Đó là một hệ thống cờ bạc thú vị. Không giống các sòng bạc trực tuyến khác nơi người chơi phải tin rằng nhà cái không gian lận, Satoshi Dice có thể chứng minh tính công bằng (provably fair) bằng cách sử dụng các mã băm mật mã tất định làm bộ tạo số ngẫu nhiên. Tất nhiên, nhà cái vẫn có lợi thế riêng, nhưng lợi thế đó nhỏ, được công bố rõ ràng (1,9%) và có thể kiểm chứng là được tuân thủ nghiêm ngặt.

Sự kiện này đã châm ngòi cho cuộc tranh luận về việc thế nào là ‘xả rác’ (spam) giao dịch lên mạng lưới khi không hề có điều khoản dịch vụ. Nó cũng khiến cộng đồng bắt đầu suy nghĩ về mức phí giao dịch thế nào là hợp lý.

28 tháng 11 năm 2012

Ngày sự kiện giảm một nửa (halving) phần thưởng khối đầu tiên của Bitcoin: tại khối 210.000, phần thưởng khối giảm một nửa từ 50 BTC xuống còn 25 BTC, làm chậm lại tốc độ sản sinh bitcoin mới. Phí giao dịch khi đó còn rất không đáng kể, nên ngày Halving này đã cắt giảm một nửa phần thưởng tài chính của mỗi khối đối với thợ đào.

2 tháng 5 năm 2013

Máy ATM Bitcoin hai chiều đầu tiên được ra mắt tại San Diego, California. Đây là chiếc máy cho phép bạn mua bitcoin hoặc bán bitcoin để lấy tiền mặt. Sự kiện này châm ngòi cho một làn sóng lắp đặt máy bán bitcoin một chiều (nạp tiền mặt, nhận BTC) và máy ATM Bitcoin hai chiều trên khắp thế giới. Nhiều máy về sau bị phát hiện là thua lỗ vì nhu cầu không đạt như kỳ vọng. Từng có thời điểm tại Singapore có hơn hai mươi chiếc máy như vậy, nhưng ngày nay chỉ còn lại rất ít.

Tháng 7 năm 2013

Đề xuất Quỹ hoán đổi danh mục (Exchange Traded Fund - ETF) Bitcoin đầu tiên được nộp lên Ủy ban Giao dịch và Chứng khoán Hoa Kỳ (SEC). Tyler và Cameron Winklevoss — cặp song sinh nổi tiếng qua bộ phim The Social Network về Facebook — là những người đứng sau hồ sơ này. Một quỹ ETF có thể giúp công chúng tiếp cận đầu tư vào Bitcoin dễ dàng hơn, vì nhiều quỹ đầu tư được phép mua ETF nhưng không được phép mua trực tiếp bitcoin. Hàng loạt quỹ ETF Bitcoin khác cũng đã nộp đơn xin phê duyệt, nhưng tính đến giữa năm 2018, tôi chưa ghi nhận bất kỳ quỹ ETF Bitcoin nào được thông qua ở bất cứ đâu trên thế giới136. Tuy nhiên, vẫn có những công cụ tài chính khác giao dịch trên các sàn tài chính truyền thống cho phép nhà đầu tư tiếp cận biến động giá của Bitcoin.

6 tháng 8 năm 2013

Bitcoin được một thẩm phán ở Texas, Mỹ phân loại là một loại tiền tệ. Đây chỉ là một trong rất nhiều cuộc tranh cãi và phán quyết xoay quanh câu hỏi Bitcoin là gì: Tiền tệ? Tài sản (property)? Chứng khoán (security)? Một dạng tài sản tài chính nào khác? Hay một thứ hoàn toàn mới? Hiện vẫn chưa có định nghĩa thống nhất trên toàn cầu, và có lẽ sẽ chẳng bao giờ có một định nghĩa đồng nhất toàn cầu.

Cách phân loại Bitcoin kéo theo những hệ quả về thuế và các quy định khác nhau tùy theo từng khu vực tài phán. Việc xếp loại bitcoin và tiền mã hóa có thể tạo ra khác biệt giữa mức thuế suất bằng không và mức thuế trừng phạt trong bất kỳ chế độ thuế nào, và do đó có thể tác động đến khả năng được chấp nhận và sử dụng rộng rãi của nó (xem bên dưới, mục ngày 20 tháng 8 năm 2013).

9 tháng 8 năm 2013

Giá Bitcoin bắt đầu có thể tra cứu được thông qua phần mềm Bloomberg — công cụ rất phổ biến với các nhà giao dịch trên thị trường tài chính truyền thống. Bloomberg sử dụng mã ‘XBT’ để đại diện cho Bitcoin, tuân thủ tiêu chuẩn mã tiền tệ ISO. Với các mã tiền tệ ISO (ví dụ: USD, GBP, v.v.), hai chữ cái đầu biểu thị quốc gia và chữ cái thứ ba biểu thị đơn vị tiền tệ. Ký hiệu ‘BTC’, nếu được áp dụng theo chuẩn này, sẽ chỉ một loại tiền tệ của Bhutan137. Các kim loại quý như vàng (XAU), bạc (XAG), paladi (XPD) và bạch kim (XPT) cũng được coi là một dạng ‘tiền tệ’ nhưng bắt đầu bằng chữ X vì chúng không gắn với quốc gia nào. Bitcoin tuân theo tiêu chuẩn mã tiền tệ dành cho kim loại quý.

20 tháng 8 năm 2013

Tại Đức, bitcoin được phán quyết là tiền tư nhân (private money)138, được miễn thuế nếu nắm giữ trên một năm. Chính sách thuế đối với bitcoin và tiền mã hóa là một điểm gây tranh cãi lớn, đặc biệt tại Mỹ, nơi việc mua bán bitcoin phải chịu thuế lợi nhuận vốn (capital gains). Nếu bạn mua một Bitcoin với giá $100, rồi sau khi giá tăng lên chẳng hạn $1.000, bạn đem đổi nó lấy Ether — một loại tiền mã hóa khác — thì bạn sẽ phải ghi nhận đó là một khoản lợi nhuận vốn $900 và đóng thuế trên khoản lợi nhuận đó, ngay cả khi tài sản của bạn vẫn nằm dưới dạng tiền mã hóa và bạn chưa hề hiện thực hóa khoản lãi đó ra USD. Vì vậy, tùy vào khu vực tài phán, cơ quan thuế hoàn toàn có thể coi việc hoán đổi giữa các loại tiền mã hóa là hành vi bán và mua bằng tiền pháp định, và đòi đánh thuế các giao dịch đó.

22 tháng 11 năm 2013

Richard Branson, chủ sở hữu Virgin Galactic, tuyên bố sẽ chấp nhận thanh toán bằng bitcoin cho chuyến bay vào vũ trụ. Bitcoin và du hành vũ trụ — thật là một thời đại tuyệt vời để sống!

28 tháng 2 năm 2014

Sau một chuỗi dài các vụ tấn công mạng, trục trặc kỹ thuật, thực hành quản lý yếu kém, thất thoát coin, tạm ngừng rút tiền, giao dịch ngân hàng thất bại và hàng loạt sự bất tài khác, Mt Gox cuối cùng đã nộp đơn xin bảo hộ phá sản tại Nhật Bản vào tháng 2 năm 2014. Công ty cho biết họ đã đánh mất gần 750.000 bitcoin của khách hàng cùng khoảng 100.000 bitcoin của chính mình, tổng trị giá khoảng $473 triệu vào thời điểm nộp đơn. Có vô số giả thuyết về những gì đã xảy ra, trong đó giả thuyết thuyết phục nhất là sự kết hợp giữa việc tin tặc rút cạn các ví nóng (hot wallet) của Mt Gox và sự yếu kém của ban quản trị. Toàn bộ bê bối, bao gồm cả thủ tục phá sản, hỗn loạn đến mức ngay cả toàn bộ danh sách chủ nợ (chứa đầy đủ họ tên và số tiền yêu cầu bồi thường) cũng bị rò rỉ. Câu chuyện về Mt Gox xứng đáng có hẳn một cuốn sách riêng, nhưng để tóm lược thì bạn rất nên đọc mục từ trên Wikipedia139 về câu chuyện đáng buồn này.

Sau cú sụp đổ của Mt Gox, Bitfinex trở thành sàn giao dịch lớn nhất thế giới trong một thời gian.

Các chủ nợ của khối tài sản phá sản vẫn chưa được bồi thường, và nếu sau này họ có được bồi thường thì cũng sẽ trả bằng đồng yên Nhật theo mức quy đổi đại khái tương đương $400 cho mỗi Bitcoin — chưa bằng một phần mười giá trị của Bitcoin tại thời điểm tôi viết cuốn sách này.

Giá của Bitcoin

Giống như vàng, dầu mỏ hay bất kỳ tài sản nào khác, bitcoin có giá trị có thể được định giá bằng USD hoặc bất kỳ loại tiền tệ nào khác. Điều này có nghĩa là có những người sẵn sàng trao đổi BTC lấy USD, thường thông qua các sàn giao dịch tiền mã hóa — những thị trường thu hút người mua và người bán. Trên các sàn giao dịch, bạn có thể nhìn thấy các chỉ dấu về cung và cầu (supply and demand) đối với tiền mã hóa ở mọi mức giá (sẽ nói kỹ hơn ở phần sau). Bạn cũng có thể mua bán bitcoin với bất kỳ ai trên thế giới, trực tiếp ngoài đường phố hoặc qua internet, hoặc thông qua các nhà môi giới (broker) đứng ra trung gian giữa người mua và người bán, hoặc tự giao dịch bằng tài khoản của chính họ. Để giao dịch BTC, bạn chỉ cần có khả năng gửi hoặc nhận BTC và khả năng nhận hoặc gửi tài sản đối ứng, thường là tiền tệ địa phương.

Giống như bất kỳ tài sản nào được giao dịch trên thị trường, giá Bitcoin biến động theo cung và cầu. Tại bất kỳ thời điểm nào, mọi người giao dịch ở mức giá mà họ cảm thấy thoải mái khi mua hoặc bán. Nếu áp lực mua lớn hơn và mọi người muốn mua nhiều bitcoin hơn, giá sẽ tăng. Nếu có áp lực bán và mọi người muốn bán nhiều bitcoin hơn để lấy tiền pháp định, thì mức giá mà bitcoin đổi chủ sẽ giảm xuống. Ở phần sau chúng ta sẽ đi sâu hơn vào cách định giá tiền mã hóa và token, còn ở đây chúng ta sẽ xem xét cụ thể lịch sử giá của Bitcoin.

Lịch sử giá của Bitcoin

Giá của Bitcoin là một chuyến tàu lượn siêu tốc đầy hoang dã. Đợt tăng giá gần đây lên gần $20.000 USD cho mỗi Bitcoin rồi lao dốc về vùng $6.000 đã thu hút sự chú ý của toàn bộ giới truyền thông:

![](image/Image11245.png)

Năm 2018: $20.000 cho mỗi Bitcoin và một cú sập 60%? Thật điên rồ!

Nhưng đây không phải lần đầu tiên Bitcoin biến động dữ dội đến vậy. Bitcoin dường như biến động theo chu kỳ, với mỗi chu kỳ đều chóng mặt không kém chu kỳ trước.

Dưới đây là bức tranh chi tiết về bong bóng năm 2013/14:

![](image/Image11254.jpg)

Năm 2013/14: $1.200 cho mỗi Bitcoin và một cú sập 80%? Cũng điên rồ không kém!

Mức giá đỉnh trên Mt Gox đạt gần $1.200 mỗi Bitcoin, rồi sụp đổ xuống dưới $200, hồi phục nhẹ rồi trượt dốc dần về vùng $200–300 trong suốt ‘mùa đông Bitcoin’ năm 2014. Đó là quãng thời gian đầy đau đớn với những người nắm giữ Bitcoin, dù lại là thời điểm tốt cho những người mua có tầm nhìn xa. Có nhiều giả thuyết khác nhau lý giải nguyên nhân của bong bóng này, bao gồm hoạt động của các bot giao dịch — những chương trình tự động mua và bán — cùng thực tế là người dùng không thể rút tiền pháp định ra khỏi Mt Gox. Bất kỳ ai muốn rút giá trị ra khỏi Mt Gox đều buộc phải mua bitcoin (đẩy giá lên cao) rồi rút bitcoin ra. Sau đó Chính phủ Trung Quốc tuyên bố sẽ cấm giao dịch Bitcoin và giá liền sụp đổ.

Nhưng đây tuyệt nhiên không phải bong bóng đầu tiên. Dưới đây là cận cảnh đợt đầu năm 2013, khi vào tháng 4 giá tăng từ $15 lên đỉnh $266 trước khi lao dốc về quanh $50:

![](image/Image11262.png)

Đầu năm 2013: $266 cho mỗi Bitcoin và một cú sập 80%? Lại điên rồ nữa rồi!

Một giả thuyết phổ biến về đợt này là người dân tại Síp (Cyprus) đang đổ xô mua bitcoin. Thời điểm đó, Síp đang chìm trong hỗn loạn tài chính. Một số tài khoản ngân hàng bị đóng băng, một số cây ATM cạn tiền, và thuế một lần được áp lên các tài khoản ngân hàng có số dư lớn. Một giả thuyết khác cho rằng một số quỹ đầu tư tổ chức lớn đang mua bitcoin để tích lũy vị thế, gom sạch nguồn cung hiện có. Tôi không chắc những giả thuyết này thực sự tác động trực tiếp đến giá đến mức nào, nhưng để làm thị trường dịch chuyển, đôi khi chỉ cần người ta tin vào những câu chuyện như vậy là đủ.

Bong bóng này nghe có vẻ nhỏ bé đáng yêu vì các con số nhỏ hơn nhiều so với vùng giá chúng ta quen thấy ngày nay, nhưng một cú giảm 80% vẫn là một cú giảm 80% — căng thẳng hồi đó cũng chẳng khác gì ngày nay.

Lùi xa hơn nữa về quá khứ, chúng ta có bong bóng tháng 6 năm 2011:

![](image/Image11271.jpg)

Năm 2011: $31 cho mỗi Bitcoin và một cú sập 80%? Càng điên rồ hơn!

Các bài báo đăng trên những tạp chí công nghệ trực tuyến như WIRED và Gawker đã giúp khơi dậy sự quan tâm tới Bitcoin, đẩy giá từ khoảng $3 lên mức đỉnh khoảng $31. Trong 6 tháng tiếp theo, giá từ từ rơi xuống dưới $5, giảm hơn 80%.

Và đây là bong bóng đầu tiên vào tháng 7 năm 2010:

![](image/Image11281.jpg)

Năm 2010: $0,09 cho mỗi Bitcoin và một cú sập 40%? Ngay cả thế cũng điên rồ!

Một bài viết về phiên bản mới của phần mềm Bitcoin được đăng trên tạp chí kỹ thuật nổi tiếng Slashdot140 đã tạo ra làn sóng quan tâm, đẩy giá trên sàn The Bitcoin Market từ dưới 1 xu mỗi Bitcoin lên gần 10 xu. Giá sau đó giảm 40% và đi ngang quanh mức 6 xu mỗi Bitcoin trong vài tháng trước khi tăng trở lại.

Lưu trữ Bitcoin

Bạn có thể từng nghe nói rằng bitcoin được lưu trữ trong ví (wallet). Nếu điều đó là đúng, thì khi bạn sao chép chiếc ví của mình, bạn sẽ sở hữu số bitcoin gấp đôi. Rõ ràng bạn không thể có một loại tiền kỹ thuật số vận hành theo cách như vậy. Vậy nên không, bitcoin không hề được lưu trữ trong ví.

Vậy bitcoin được lưu trữ ở đâu? Quyền sở hữu bitcoin được ghi nhận trên blockchain của Bitcoin — chính là cơ sở dữ liệu được sao chép trên hơn 10.000 máy tính khắp thế giới, lưu giữ mọi giao dịch Bitcoin từ trước đến nay. Vì thế bạn có thể tra cứu cơ sở dữ liệu đó và thấy rằng tại thời điểm hiện tại, một địa chỉ cụ thể đang gắn với một số lượng bitcoin cụ thể. Ví dụ, blockchain sẽ lưu thông tin rằng địa chỉ 1Jco97X5FbCkev7ksVDpRtjNNi4zX6Wy4r từng được gửi 0,5 BTC vào đó, và 0,5 BTC đó vẫn chưa được gửi đi nơi khác. Blockchain của Bitcoin không lưu trữ số dư của các tài khoản (nó không phải là một danh sách số tài khoản kèm số dư BTC tương ứng), mà nó lưu trữ các giao dịch. Do đó, để biết số dư hiện tại của bất kỳ tài khoản nào, bạn cần xem xét tất cả các giao dịch đi vào và đi ra qua tài khoản đó.

Ví Bitcoin lưu trữ các Private Key (chứ không phải bitcoin!), và phần mềm của ví giúp người dùng dễ dàng xem mình đang kiểm soát bao nhiêu coin cũng như thực hiện các khoản thanh toán. Nếu bạn nhân bản chiếc ví của mình, thứ bạn nhân bản là các Private Key, chứ không phải nhân đôi số bitcoin của bạn.

Ví phần mềm (Software Wallets)

Ví Bitcoin là những ứng dụng tối thiểu có thể làm được các việc sau:

- Tạo các địa chỉ Bitcoin mới và lưu trữ các Private Key tương ứng

- Hiển thị địa chỉ của bạn cho người muốn gửi thanh toán cho bạn

- Hiển thị số lượng bitcoin đang có trong các địa chỉ của bạn

- Thực hiện thanh toán Bitcoin

Hãy cùng tìm hiểu từng tính năng này.

Tạo địa chỉ

Việc tạo địa chỉ Bitcoin mới là một thao tác ngoại tuyến và bao gồm việc tạo ra một cặp Public Key và Private Key. Nếu thích, bạn có thể làm việc này bằng xúc xắc141. Điều này khác hẳn mọi quy trình tạo tài khoản nào khác, nơi bạn phải nhờ một bên thứ ba tạo tài khoản cho mình, ví dụ như yêu cầu ngân hàng hoặc Facebook cấp cho bạn một tài khoản.

- Bước 1: Tạo ra một chút tính ngẫu nhiên và dùng nó để chọn một con số từ 1 đến $2^{256}-1$. Đây là Private Key của bạn.

- Bước 2: Thực hiện một số phép toán trên con số đó để tạo ra một Public Key.

- Bước 3: Băm Public Key của bạn hai lần để tạo ra địa chỉ Bitcoin của bạn.

- Bước 4: Lưu lại Private Key và địa chỉ tương ứng của nó.142

Như vậy bạn tự cấp cho mình một địa chỉ mà không cần hỏi hay kiểm tra với bất kỳ ai xem nó đã có người dùng chưa. Nghe thật đáng sợ. Nhỡ có ai khác đã chọn đúng Private Key của bạn rồi thì sao? Câu trả lời ngắn gọn là điều đó cực kỳ khó xảy ra. $2^{256}$ là một con số khổng lồ, dài tới 78 chữ số, và bạn có thể chọn bất kỳ số nào lên tới ngưỡng đó. Cơ hội trúng xổ số tại Anh của bạn là 1 trên 13.983.816 — con số mới chỉ có tám chữ số. Một con số có bảy mươi tám chữ số lớn đến mức thiên văn. Về lý thuyết, ai đó có thể cố tình tạo ra hàng triệu hoặc hàng tỷ tài khoản mỗi giây rồi kiểm tra xem có đồng coin nào để trộm không, nhưng số lượng tài khoản hợp lệ lớn khủng khiếp đến nỗi họ có làm mãi muôn đời cũng chưa chắc tìm thấy dù chỉ một tài khoản từng được sử dụng trước đó. Tuy nhiên, trên thực tế vẫn có thể tồn tại điểm yếu, và chúng dựa vào việc khai thác các lỗ hổng trong quá trình tạo số ngẫu nhiên cho Private Key. Nếu có một khiếm khuyết về tính ngẫu nhiên khi tạo Private Key của bạn, lỗ hổng này có thể bị khai thác để thu hẹp không gian tìm kiếm cho kẻ trộm143.

Hiển thị địa chỉ

Khi ai đó muốn gửi bitcoin cho bạn, bạn cần cho họ biết địa chỉ của mình — giống như đọc số tài khoản ngân hàng cho ai đó để họ chuyển tiền cho bạn. Có vài cách để làm điều này. Một cách phổ biến là hiển thị nó dưới dạng mã QR.

Ví dụ về địa chỉ Bitcoin: 1LfSBaySpe6UBw4NoH9VLSGmnPvujmhFXV

Mã QR tương ứng:

![](image/Image11293.jpg)

Mã QR chẳng có phép màu gì cả. Chúng chỉ là văn bản được mã hóa theo cách trực quan giúp máy quét mã QR dễ dàng đọc mã và chuyển đổi ngược lại thành văn bản.

Một cách khác chỉ đơn giản là sao chép và dán chính địa chỉ đó:

![](image/Image11307.png)

Số dư tài khoản

Ví cần truy cập một phiên bản cập nhật mới nhất của blockchain để nắm được tất cả các giao dịch ra vào các địa chỉ mà nó đang theo dõi. Phần mềm ví có thể làm điều này bằng cách lưu trữ toàn bộ blockchain và liên tục cập nhật nó (đây gọi là ví Full Node) hoặc kết nối tới một Node ở nơi khác đảm nhận phần việc nặng nhọc này (đây gọi là ví nhẹ — lightweight wallet).

Một ví Full Node sẽ chứa hơn một trăm gigabyte dữ liệu và cần phải kết nối liên tục qua internet với các Node Bitcoin khác. Vì vậy trong nhiều trường hợp, đặc biệt là trên điện thoại di động, điều này không khả thi nên phần mềm ví sẽ ở dạng ví nhẹ và kết nối tới một máy chủ đang lưu trữ blockchain. Phần mềm ví trên điện thoại sẽ hỏi máy chủ: ‘Số dư của địa chỉ x là bao nhiêu?’ và ‘Vui lòng gửi cho tôi tất cả giao dịch liên quan đến địa chỉ y’.

Thanh toán Bitcoin

Ngoài việc đọc số dư tài khoản, ví còn cần có khả năng thực hiện thanh toán. Để thực hiện một thanh toán Bitcoin, ví tạo ra một gói dữ liệu gọi là ‘giao dịch’, bao gồm các tham chiếu tới những đồng coin sắp được chi tiêu (các đầu vào giao dịch gồm những đầu ra chưa chi tiêu của các giao dịch trước đó) và những tài khoản mà số coin đó sẽ được gửi tới (các đầu ra mới). Chúng ta đã thấy cơ chế này ở một phần trước. Giao dịch này sau đó được ký số bằng các Private Key tương ứng của những địa chỉ đang nắm giữ số coin đó. Một khi đã ký, giao dịch được gửi tới các Node lân cận — thông qua Node máy chủ của nó nếu là ví nhẹ, hoặc gửi trực tiếp tới các nút ngang hàng khác nếu là ví Full Node. Cuối cùng các giao dịch sẽ tìm đường đến tay thợ đào để được đưa vào các khối.

Các tính năng khác

Phần mềm ví tốt còn có nhiều tính năng hơn thế, bao gồm khả năng sao lưu Private Key (được mã hóa bằng một cụm mật khẩu — passphrase) vào ổ cứng của người dùng hoặc lên một máy chủ lưu trữ đám mây nào đó, tạo các địa chỉ dùng một lần để bảo vệ quyền riêng tư, và lưu giữ địa chỉ cùng Private Key cho nhiều loại tiền mã hóa khác nhau. Một số ví thậm chí còn tích hợp sẵn với các sàn giao dịch để cho phép người dùng chuyển đổi qua lại giữa các loại tiền mã hóa ngay bên trong phần mềm ví.

Thường thì các ví cũng cho phép bạn chia tách khóa hoặc thiết lập những địa chỉ đòi hỏi nhiều chữ ký số mới có thể chi tiêu được.

Bạn có thể chia tách một Private Key thành nhiều phần sao cho cần phải có đủ một số lượng phần nhất định mới khôi phục lại được Private Key ban đầu. Đây là quy trình được gọi là ‘phân mảnh’ (sharding) hay ‘chia tách’ (splitting) Private Key, và một ví dụ phổ biến là phân mảnh 2-trong-3 (2-of-3), trong đó một Private Key được chia làm 3 phần và chỉ cần ghép bất kỳ 2 phần nào lại là tái tạo được khóa gốc. Tương tự, bạn có thể thiết lập kiểu 2-trong-4, 3-trong-4 hay bất kỳ tổ hợp số phần cần thiết và tổng số mảnh nào, tổng quát là m-trong-n (m-of-n). Một thuật toán để làm việc này là sử dụng sơ đồ chia sẻ bí mật Shamir (Shamir’s secret sharing)144. Cách này cho phép bạn tách một khóa ra và cất giữ các phần ở những nơi riêng biệt, nhưng vẫn có độ dự phòng nhất định: lỡ bạn làm mất một hay vài mảnh thì hậu quả cũng không đến mức thảm họa.

Bạn cũng có thể tạo các địa chỉ đòi hỏi nhiều chữ ký số để thực hiện thanh toán từ đó. Chúng được gọi là các địa chỉ ‘đa chữ ký’ (multi-sig)145. Tương tự, bạn có thể thiết lập 1-trong-3, 2-trong-3, 3-trong-3, hoặc tổng quát là m-trong-n. Cách này mang lại hiệu quả tương tự việc phân mảnh một Private Key duy nhất, nhưng có các đặc tính bảo mật nhỉnh hơn đôi chút. Nó cho phép bạn tạo một giao dịch, ký vào đó, gửi nó qua internet ở dạng công khai, rồi để một người khác ký tiếp trước khi giao dịch đó được công nhận là hợp lệ (trong khi việc chia tách khóa chỉ cho ra duy nhất một chữ ký). Những địa chỉ dạng này giúp bạn xây dựng các hệ thống mà nhiều người phải cùng ký hoặc phê duyệt một giao dịch, giống như một số tờ séc doanh nghiệp đòi hỏi hai chữ ký.

Ví dụ về ví phần mềm

Một số ví dụ về ví phần mềm Bitcoin phổ biến:

- Blockchain.info

- Electrum

- Jaxx

- Breadwallet

Lưu ý rằng tôi không chứng thực cho những cái tên này, và vẫn còn nhiều lựa chọn khác. Chúng có thể tồn tại lỗi phần mềm, và bạn bắt buộc phải tự tìm hiểu kỹ trước khi chọn dùng một chiếc ví nào đó. Hầu hết phần mềm ví đều là mã nguồn mở, nên bạn có thể tự kiểm tra mã nguồn để chắc chắn không có cửa hậu (backdoor) hay lỗ hổng nào trước khi sử dụng.

Ví phần cứng (Hardware Wallets)

Đôi khi ví Bitcoin có thể bao gồm một thành phần phần cứng. Các Private Key được lưu trữ trong những con chip bên trong các thiết bị cầm tay nhỏ gọn. Hai loại ví phần cứng phổ biến có tên là ‘Trezor’ và ‘Ledger Nano’, ngoài ra còn có nhiều loại khác.

![](image/Image11636.png)

Một chiếc Trezor

![](image/Image11646.jpg)

Một chiếc Ledger Nano

Những thiết bị này được thiết kế chuyên biệt để lưu giữ Private Key một cách an toàn và chỉ phản hồi một số yêu cầu được lập trình sẵn nhất định, chẳng hạn ‘Hãy ký giao dịch này’, chứ không bao giờ đáp ứng yêu cầu ‘Hãy hiển thị Private Key mà bạn đang lưu’. Vì Private Key được cất trong phần cứng không kết nối internet và chỉ có thể giao tiếp với thế giới bên ngoài thông qua một tập hợp hạn chế các giao diện được lập trình sẵn, tin tặc sẽ khó lòng tiếp cận được Private Key.

Phần mềm giao diện người dùng chạy trên một máy tính trực tuyến. Khi đến khâu quan trọng nhất của giao dịch (khâu ký), giao dịch chưa ký được gửi vào ví phần cứng, và ví phần cứng sẽ trả về giao dịch đã ký mà không hề để lộ Private Key ra ngoài.

Ví phần cứng an toàn hơn các ví chỉ thuần phần mềm, nhưng không có gì là bất khả xâm phạm tuyệt đối.

Lưu trữ lạnh (Cold Storage)

Cụm từ ‘giữ coin trong kho lạnh’ (keeping coins in cold storage) từng rất phổ biến trong giai đoạn 2013–2017 trước khi ví phần cứng trở nên đại trà. Hãy nhớ rằng, bạn không lưu trữ bitcoin, bạn lưu trữ Private Key. ‘Lưu trữ lạnh’ là việc giữ bản ghi của những Private Key đó trên các phương tiện ngoại tuyến, chẳng hạn một mảnh giấy hoặc một máy tính không kết nối internet. Vì Private Key chỉ là những chuỗi ký tự trông như thế này:

![](image/basic-238.png)

Có rất nhiều cách để cất giữ chúng. Bạn có thể học thuộc lòng các khóa nếu có trí nhớ tốt, bạn có thể in chúng ra giấy, thậm chí bạn có thể khắc chúng lên một chiếc nhẫn đeo trên tay như cách Charlie Shrem từng làm theo tường thuật của tạp chí WIRED146. Bạn có thể lưu chúng trên một máy tính ngoại tuyến — để tăng cường bảo mật thì máy đó không nên gắn modem hay card mạng. Bạn có thể viết chúng ra rồi bỏ vào hộp ký gửi có khóa trong ngân hàng. Tất cả những cách này đều là phương pháp lưu trữ Private Key ngoại tuyến.

Nếu bạn giữ Private Key trên một thiết bị hoặc bản in giấy, hẳn bạn sẽ không muốn ai khác nhìn thấy nó và dùng nó để đánh cắp bitcoin của bạn. Vì vậy, một cách tăng cường bảo mật là trước hết hãy mã hóa Private Key bằng một cụm mật khẩu dễ nhớ đối với bạn, rồi mới lưu trữ hoặc in kết quả đã mã hóa đó ra. Cụm mật khẩu dễ nhớ hơn Private Key rất nhiều! Điều này có nghĩa là ngay cả khi ai đó lấy được thiết bị hay tờ giấy in, họ vẫn phải giải mã nó bằng cụm mật khẩu của bạn thì Private Key mới lộ diện. Bạn có thể chia tách khóa hoặc sử dụng địa chỉ multi-sig để bảo mật hơn nữa. Như vậy, nếu một phần bị kẻ trộm tìm thấy, nó hoàn toàn vô dụng nếu thiếu phần còn lại; đồng thời nếu lỡ làm mất một phần, hai phần kia vẫn hoạt động bình thường. Hãy nhớ rằng, bạn đang cố gắng phòng ngừa đồng thời hai rủi ro: Mất khóa và bị đánh cắp khóa.

Ví nóng (Hot Wallets)

Ví nóng là loại ví có thể ký và phát tán giao dịch mà không cần sự can thiệp thủ công. Các sàn giao dịch, nơi kiểm soát lượng lớn bitcoin, cần xử lý rất nhiều giao dịch thanh toán Bitcoin như chúng ta sẽ thấy sau đây. Họ thường có một ‘ví nóng’ kiểm soát một tỷ lệ nhỏ trong tổng số bitcoin của họ. Khách hàng của sàn giao dịch thích rút bitcoin khỏi sàn chỉ bằng một cú nhấp chuột, kích hoạt một quy trình tự động chạy để tạo và ký giao dịch Bitcoin chuyển tiền từ ví nóng của sàn sang ví cá nhân của người dùng. Điều này có nghĩa là ở đâu đó, một Private Key thuộc về sàn giao dịch bắt buộc phải được lưu trên một chiếc máy ‘nóng’ có kết nối internet. Ở đây tồn tại sự đánh đổi giữa bảo mật và sự tiện lợi. Máy tính trực tuyến dễ bị tin tặc tấn công hơn máy ngoại tuyến, nhưng lại có thể tự động hóa quy trình tạo và phát tán giao dịch Bitcoin. Do sự đánh đổi này, các sàn giao dịch chỉ giữ một phần nhỏ BTC trong ví nóng, vừa đủ để đáp ứng nhu cầu rút tiền của khách hàng — tương tự như các ngân hàng chỉ giữ một lượng tiền mặt nhỏ tại quầy giao dịch của từng chi nhánh.

Mua và bán Bitcoin

Bạn có thể mua bitcoin từ bất kỳ ai đang có chúng. Tương tự, bạn có thể bán bitcoin cho bất kỳ ai muốn mua. May mắn thay, có nhiều nơi bạn dễ dàng tìm thấy một nhóm người sẵn sàng giao dịch ở những mức giá cạnh tranh — đó là các sàn giao dịch.

Các sàn giao dịch (Exchanges)

Cũng giống như sàn giao dịch chứng khoán, các sàn giao dịch Bitcoin hay tiền mã hóa là những địa điểm (thường là trang web) thu hút các nhà giao dịch. Tuy nhiên, bạn không mua bitcoin từ chính sàn giao dịch đó. Cũng giống như sàn chứng khoán nơi bạn mua cổ phiếu từ một người dùng khác của sàn chứ không phải mua từ bản thân sàn, một sàn giao dịch tiền mã hóa là trang web cho phép mọi người mua và bán với nhau. Bản thân sàn chỉ là địa điểm kết nối người mua và người bán, và mọi người tìm đến đó vì biết họ nhiều khả năng sẽ nhận được mức giá tốt nhất.

Theo thuật ngữ ngành dịch vụ tài chính, sàn giao dịch là một bộ khớp lệnh (order matching engine). Nó khớp lệnh giữa người mua và người bán. Nó cũng đóng vai trò là đối tác thanh toán bù trừ trung tâm (central clearing counterparty). Mọi giao dịch đã khớp đều hiển thị như thể được thực hiện trực tiếp với sàn thay vì giữa các khách hàng với nhau, qua đó đảm bảo tính ẩn danh cho khách hàng. Cuối cùng, sàn giao dịch là đơn vị lưu ký tiền mặt và tài sản (cash and asset custodian). Nó nắm giữ tiền pháp định của khách hàng trong tài khoản ngân hàng của mình và nắm giữ tiền mã hóa trong ví của mình.

Sàn giao dịch tiền mã hóa hoạt động như thế nào?

Các sàn giao dịch đặt trụ sở ở nhiều quốc gia khác nhau, hỗ trợ các loại tiền pháp định khác nhau và các loại tiền mã hóa khác nhau. Tất cả đều vận hành đại khái theo cùng một cách với bốn bước giống nhau:

1. Tạo tài khoản

2. Nạp tiền

3. Giao dịch

4. Rút tiền

Tạo tài khoản

Để sử dụng một sàn giao dịch, cũng giống như ngân hàng, bạn cần mở một tài khoản. Các sàn giao dịch đang chịu sự giám sát pháp lý ngày càng chặt chẽ do thực tế họ xử lý những dòng tiền khổng lồ. Những sàn giao dịch tiền mã hóa hàng đầu khớp lệnh mua và bán lên tới hàng tỷ đô la mỗi ngày. Hầu hết các sàn hợp pháp đều áp dụng quy trình mở tài khoản tương tự ngân hàng, trong đó khách hàng mới phải nộp thông tin cá nhân và bằng chứng định danh, chẳng hạn hộ chiếu và hóa đơn tiện ích147. Hồ sơ giấy tờ được yêu cầu có thể khắt khe hơn tỷ lệ thuận với giá trị tiền pháp định hoặc tiền mã hóa mà bạn dự định giao dịch, theo cách tiếp cận dựa trên rủi ro lũy tiến. Các sàn giao dịch ngày nay là những doanh nghiệp lớn và thực hiện các quy trình này rất nghiêm túc.

Một khi sàn giao dịch đã hài lòng, tài khoản của bạn sẽ được tạo. Sau đó bạn có thể đăng nhập và chuyển sang bước tiếp theo là nạp tiền.

Nạp tiền

Trước khi có thể thử mua hoặc bán bất cứ thứ gì trên sàn, bạn cần nạp tiền vào tài khoản của mình. Việc này giống như nạp tiền vào tài khoản tại một công ty môi giới chứng khoán truyền thống trước khi được phép mua các tài sản tài chính truyền thống.

Các sàn giao dịch có tài khoản ngân hàng và ví tiền mã hóa riêng. Để nạp tiền vào tài khoản, bạn nhấp vào ‘Nạp tiền’ (Deposit), rồi làm theo hướng dẫn. Nếu bạn nạp bằng tiền pháp định (có lẽ để mua tiền mã hóa), sàn sẽ hiển thị một tài khoản ngân hàng để bạn chuyển khoản tiền pháp định vào đó. Nếu bạn nạp bằng tiền mã hóa (có lẽ để bán lấy tiền pháp định hoặc đổi sang loại tiền mã hóa khác), sàn sẽ hiển thị một địa chỉ tiền mã hóa để bạn chuyển tiền mã hóa vào đó.

Một khi sàn giao dịch phát hiện khoản chuyển tiền tới tài khoản ngân hàng hoặc địa chỉ tiền mã hóa của họ, số dư sẽ được hiển thị trong ‘số dư tài khoản’ của bạn trên trang web của sàn, và bạn đã sẵn sàng giao dịch.

Giao dịch

Giờ bạn có thể giao dịch tối đa trong phạm vi số tiền bạn đã nạp. Ví dụ, nếu bạn đã nạp USD 10.000, bạn có thể mua lượng tiền mã hóa trị giá tối đa $10.000. Nếu bạn đã nạp 3 BTC, bạn có thể bán tối đa 3 BTC để lấy tiền pháp định hoặc loại tiền mã hóa khác có sẵn trên sàn đó.

Giá cả được thể hiện theo cặp trông giống như thế này: BTC/USD hoặc BTCUSD kèm theo một con số chẳng hạn 8.000. Cách đọc là: ‘Một đơn vị BTC có giá 8.000 USD’. Không phải cặp tiền tệ nào cũng có thể giao dịch trực tiếp với nhau — việc mở cặp nào hoàn toàn tùy thuộc vào sàn giao dịch. Chẳng hạn, bạn có thể thấy các cặp giao dịch BTCUSD và BTCEUR, nghĩa là bạn có thể giao dịch BTC với USD và giao dịch BTC với EUR, nhưng bạn có thể không giao dịch trực tiếp được USD với EUR nếu không thấy cặp EURUSD. Trong trường hợp đó, để đổi USD sang EUR, bạn sẽ phải bán USD để mua BTC rồi dùng BTC đó để mua EUR.

Bạn sẽ thấy một màn hình hiển thị các lệnh đặt mua (bid) và đặt bán (offer) của những người khác. Đây là những mức giá mà họ sẵn sàng giao dịch, cùng số lượng họ sẵn sàng giao dịch ở mức giá đó. Bạn có thể chọn khớp ngay theo mức giá của họ — dẫn đến một giao dịch khớp lệnh — hoặc gửi lệnh của riêng bạn để lệnh nằm chờ trong sổ lệnh (order book) cho đến khi có người khớp với mức giá của bạn (nếu có).

Đây là một thị trường tài chính — điều đó có nghĩa là bạn muốn mua hoặc bán với số lượng càng lớn thì mức giá nhận được sẽ càng kém thuận lợi. Điều này khác với siêu thị, nơi bạn được giảm giá khi mua sỉ. Ban đầu điều này dễ gây bối rối cho một số người, nhưng rất dễ giải thích. Khi bạn mua thứ gì đó trên sàn, sàn giao dịch đương nhiên sẽ khớp bạn với người đang bán ở mức giá rẻ nhất. Khi bạn đã mua hết toàn bộ lượng họ chào bán, bạn phải tìm đến mức giá tốt tiếp theo, vốn sẽ cao hơn một chút. Việc bán cũng vận hành theo logic tương tự: khi bạn bán thứ gì đó, sàn sẽ khớp bạn với người sẵn sàng trả giá cao nhất cho nó. Khi bạn đã bán hết lượng mà họ muốn mua, bạn sẽ phải chuyển xuống mức giá cao tiếp theo, vốn sẽ thấp hơn một chút.

Dưới đây là ảnh chụp màn hình ví dụ của Bitfinex, một sàn giao dịch điển hình:

![](image/Image11657.png)

Ở phía bên trái là thông tin về số dư của bạn theo từng loại tiền tệ (không hiển thị ở đây vì đây là tài khoản minh họa). Phần chính của màn hình hiển thị biểu đồ giá và khối lượng — giá của Bitcoin và số lượng bitcoin đã được giao dịch. Còn phần một phần ba phía dưới hiển thị các lệnh mở của bạn, tức những lệnh chưa được khớp, cùng toàn bộ sổ lệnh, tức toàn bộ lệnh đặt mua và đặt bán bitcoin của mọi người kèm số lượng và các mức giá. Một bảng chạy giá (ticker) hiển thị ở góc dưới bên phải, truyền trực tiếp giá và khối lượng của các giao dịch vừa khớp theo thời gian thực.

Rút tiền

Cuối cùng, bạn sẽ muốn rút tiền pháp định hoặc tiền mã hóa ra. Để làm vậy, bạn phải chỉ thị cho sàn biết bạn muốn tiền đi đâu. Nếu rút tiền pháp định, bạn cần cung cấp cho sàn thông tin chi tiết tài khoản ngân hàng của mình để họ chuyển khoản cho bạn. Nếu rút tiền mã hóa, bạn cần cung cấp cho sàn địa chỉ tiền mã hóa của mình để họ thực hiện giao dịch chuyển tiền mã hóa. Thông thường, việc rút tiền mã hóa được sàn xử lý nhanh hơn rút tiền pháp định vì hầu hết các sàn đều có ‘ví nóng’ như đã mô tả trước đó, giúp tự động hóa quy trình gửi các khoản tiền mã hóa nhỏ về cho người dùng.

Sàn giao dịch kiếm tiền bằng cách nào?

Các sàn giao dịch kiếm tiền bằng cách thu phí, hệt như công ty môi giới chứng khoán của bạn. Các sàn khác nhau thu các loại phí khác nhau theo những cách khác nhau. Một số sàn thu phí rút tiền (ví dụ: nếu bạn rút $10.000, họ có thể chỉ gửi cho bạn $9.950, và thực tế bạn còn nhận được ít hơn thế vì phí ngân hàng). Một số sàn khác thu phí bằng cách trích một phần nhỏ trên mỗi giao dịch bạn thực hiện, thường bằng cách trừ bớt vào số lượng tài sản bạn nhận về. Chẳng hạn, nếu bạn có $8.000 trong tài khoản trên sàn và dùng nó để mua BTC ở mức giá $8.000 mỗi BTC, bạn sẽ nhận về ít hơn 1 BTC một chút, chẳng hạn 0,995 BTC. Phí giao dịch thường được xác định dựa trên khối lượng bạn giao dịch, nên nếu bạn giao dịch càng nhiều, mức tỷ lệ phí càng giảm theo biểu phí đã công bố.

Định giá trên các sàn giao dịch khác nhau

Giá của bất kỳ tài sản nào trên một sàn giao dịch tiền mã hóa đều phụ thuộc vào những người tham gia sử dụng sàn đó. Các sàn khác nhau có thể có mức giá khác nhau cho cùng một loại tiền mã hóa, bởi thành phần người tham gia khác nhau và mức cung – cầu trên mỗi sàn là khác nhau. Thông thường mức giá giữa các sàn chênh nhau trong phạm vi vài phần trăm. Nếu giá lệch nhau quá xa, các nhà kinh doanh chênh lệch giá (arbitrageur) sẽ nhập cuộc: họ mua bitcoin ở sàn có giá rẻ và bán lại ở sàn đang giao dịch với mức giá cao hơn.

Mức độ mà các nhà kinh doanh chênh lệch giá có thể duy trì hoạt động này một cách có lãi sẽ quyết định giá giữa các sàn tiệm cận nhau đến mức nào. Để khép kín một vòng kinh doanh chênh lệch giá (arbitrage) thành công, bạn cần luân chuyển tiền pháp định, và đôi khi việc này phát sinh chi phí cũng như độ trễ thời gian. Để mua bitcoin trên sàn giá rẻ, bạn cần chuyển tiền pháp định tới đó, mua bitcoin, rút bitcoin ra và gửi sang sàn giá đắt hơn, rồi bán chúng đi, rút tiền pháp định về và lặp lại chu trình. Mỗi bước đều tốn chi phí tài chính và có thể không diễn ra tức thời. Một số quốc gia áp dụng kiểm soát tiền tệ, gây cản trở hoạt động kinh doanh chênh lệch giá xuyên biên giới. Đó là lý do chênh lệch giá giữa các sàn có thể kéo dài trong một khoảng thời gian.

Vào cuối năm 2013–2014, sàn Mt Gox giao dịch ở mức giá cao hơn hẳn so với đối thủ Bitstamp, bởi người dùng nhận ra họ không thể rút tiền pháp định ra khỏi Mt Gox, nên thay vào đó họ buộc phải mua bitcoin rồi rút bitcoin ra. Điều này tạo ra lực cầu giả tạo đối với bitcoin trên Mt Gox, và chiến lược kinh doanh chênh lệch giá kiểu mua bitcoin giá rẻ trên Bitstamp rồi bán trên Mt Gox không thể vận hành được vì bạn không thể rút tiền pháp định ra khỏi Mt Gox!

Quy định pháp lý

Các sàn giao dịch tiền mã hóa thực hiện những hoạt động có thể chịu sự điều chỉnh của pháp luật tại khu vực tài phán nơi họ vận hành. Việc các công cụ được giao dịch là tiền mã hóa không đồng nghĩa với việc các sàn giao dịch đương nhiên thoát khỏi các yêu cầu công bố thông tin giao dịch và nghĩa vụ thuế tại địa phương. Tuy nhiên, tùy thuộc vào cách văn bản luật được soạn thảo, và do sự bất định về mặt pháp lý trong việc phân loại tiền mã hóa, các sàn giao dịch hiện đang hoạt động trong một vùng xám pháp lý, đặc biệt là các sàn thuần crypto chỉ cho phép giao dịch giữa các loại tiền mã hóa với nhau chứ không đụng tới tiền pháp định.

Nhà môi giới phi tập trung (Over the Counter - OTC)

Khi mua trên sàn giao dịch, bạn đang mua từ một khách hàng khác của sàn với số lượng và mức giá được thỏa thuận giữa bạn và khách hàng đó. Sàn giao dịch chỉ tham gia vào thương vụ ở vai trò đại lý ký quỹ (escrow agent), tạm giữ tiền của bạn và bitcoin của người kia cho đến khi chúng trở thành bitcoin của bạn và tiền của người kia. Mọi giao dịch đều được công khai cho toàn bộ những người tham gia khác, và sổ lệnh dịch chuyển theo thời gian thực để phản ứng lại hoạt động giao dịch. Một đặc điểm của giao dịch trên sàn mà một nhà giao dịch lớn có thể muốn né tránh chính là sự minh bạch đó. Đôi khi bạn muốn giao dịch khối lượng lớn mà không để các nhà giao dịch khác biết, hoặc không làm thị trường biến động mạnh.

Đó là lúc các nhà môi giới bước vào. Họ là những cá nhân hoặc công ty mà bạn thiết lập mối quan hệ làm ăn trực tiếp. Thay vì hiển thị một sổ lệnh minh bạch gồm các lệnh của khách hàng (như các sàn giao dịch vẫn làm), các nhà môi giới sẽ mua và bán trực tiếp với bạn, thương lượng một mức giá cho toàn bộ khối lượng bạn muốn giao dịch, trong các thương vụ gọi là ‘giao dịch thỏa thuận lô lớn’ (block trade). Chi tiết giao dịch không được công bố ra công chúng. Đây là những giao dịch riêng tư với quy mô lớn và chẳng có gì bất hợp pháp trong việc này — điều tương tự cũng diễn ra trên các thị trường tài chính truyền thống. Các nhà môi giới hợp pháp cũng áp dụng quy trình KYC để xác minh danh tính của bạn và có thể bị ràng buộc bởi các yêu cầu báo cáo tại địa phương.

Khi giao dịch với một nhà môi giới, có hai phương thức: nhà môi giới có thể đóng vai trò bên tự doanh chính (principal) hoặc bên đại lý trung gian (agent) của giao dịch.

Khi nhà môi giới đóng vai trò là bên tự doanh chính, thỏa thuận diễn ra chỉ giữa bạn và nhà môi giới. Họ là đối tác trực tiếp trong giao dịch của bạn. Bạn nói với họ bạn muốn làm gì (mua hay bán) và với số lượng bao nhiêu, họ sẽ báo cho bạn mức giá tốt nhất của họ và bạn có thể đồng ý hoặc từ chối. Việc này giống như một thương vụ bán buôn cỡ lớn, và nhà môi giới cần phải có sẵn đủ tiền hoặc tiền mã hóa để hoàn tất thương vụ. Theo thuật ngữ kế toán, giao dịch này nằm trên bảng cân đối kế toán (balance sheet) của nhà môi giới bởi chính nhà môi giới đang giao dịch với bạn. Đây là trường hợp xảy ra, chẳng hạn, khi bạn mua ngoại tệ tại một quầy đổi tiền ở sân bay.

Khi nhà môi giới đóng vai trò là bên đại lý trung gian, thỏa thuận diễn ra giữa bạn và một người khác mà nhà môi giới có liên hệ. Nhà môi giới đóng vai trò trung gian giúp đảm bảo tính ẩn danh cho cả hai bên. Theo thuật ngữ kế toán, giao dịch này nằm ngoài bảng cân đối kế toán của nhà môi giới — đó không phải là tiền của họ, họ chỉ kết nối người mua và người bán. Thông thường, cách thức vận hành là bạn liên hệ với nhà môi giới và nói bạn muốn làm gì, sau đó nhà môi giới sẽ đi tìm một khách hàng khác muốn làm điều ngược lại với bạn (phía đối ứng của giao dịch). Nhà môi giới sẽ truyền đạt thông tin về giá cả và khối lượng cho cả hai bên cho đến khi thương vụ được chốt. Nhà môi giới thu phí từ một hoặc cả hai khách hàng cho việc cung cấp dịch vụ này.

Do chi phí vận hành thủ công lớn và biên lợi nhuận mỏng, các nhà môi giới thường đặt ra quy mô giao dịch tối thiểu — dưới mức đó họ sẽ không buồn nhấc máy. Mức này có thể dao động từ $10.000 đến $100.000 mỗi giao dịch và dường như đang tăng dần lên khi thị trường trưởng thành hơn.

Localbitcoins

Còn nếu bạn không muốn lên sàn giao dịch, không muốn qua nhà môi giới và cũng không muốn cung cấp bất kỳ loại giấy tờ định danh nào thì sao? Có một trang web tên là localbitcoins.com hoạt động hơi giống eBay dành cho những người muốn mua và bán tiền mã hóa. Mọi người đăng lên mức giá mà họ sẵn sàng mua hoặc bán bitcoin. Bạn có thể duyệt danh sách để tìm ai đó ở gần mình, rồi hai bên thỏa thuận gửi tiền cho nhau để đổi lấy bitcoin, bằng cách gặp mặt trực tiếp trao tay xấp tiền mặt hoặc chuyển khoản ngân hàng vào tài khoản của họ. Nó hơi giống một bảng rao vặt hoặc eBay, và có hệ thống uy tín kèm điểm đánh giá cùng bình luận phản hồi. Trang này cũng có chức năng ký quỹ để tạm giữ tiền mã hóa.

Satoshi Nakamoto là ai?

Giờ chúng ta đi tới câu hỏi: Satoshi Nakamoto là ai và tại sao điều đó lại quan trọng?

Satoshi là tác giả của sách trắng Bitcoin và từng hoạt động tích cực trên các danh sách gửi thư của giới cypherpunk, nơi những người có cùng chí hướng bàn luận về các phương thức giành lại quyền riêng tư cá nhân trong kỷ nguyên điện tử. Sau khi công bố sách trắng gốc, Satoshi tiếp tục tham gia trên các diễn đàn Bitcoin cho tới tháng 12 năm 2013, rồi biến mất.

Satoshi cũng sở hữu hoặc kiểm soát một lượng bitcoin khổng lồ, được chuyên gia tư vấn bảo mật tiền mã hóa Sergio Lerner148 ước tính vào năm 2013 là khoảng 1 triệu bitcoin. Con số này chiếm gần 5% tổng số 21 triệu bitcoin tối đa từng được tạo ra, nếu các quy tắc giao thức không thay đổi. Ở mức giá năm 2018 vào khoảng $10.000 mỗi Bitcoin, điều này đưa giá trị danh nghĩa lượng bitcoin do Satoshi kiểm soát lên tới $10 tỷ. Nếu Satoshi từng dịch chuyển bất kỳ đồng bitcoin nào được cho là gắn với ông/bà ta, cộng đồng sẽ lập tức phát hiện ra. Các giao dịch đó sẽ hiện rõ trên blockchain và những địa chỉ bị nghi thuộc về Satoshi đều đang bị theo dõi sát sao. Điều đó gần như chắc chắn sẽ tác động mạnh tới giá Bitcoin149.

Danh tính ngoài đời thực của Satoshi rất quan trọng bởi vì, nếu cá nhân hoặc nhóm người thực sự đứng sau được phát hiện, quan điểm và tiếng nói của họ có thể chi phối tương lai của Bitcoin. Tuy nhiên, sự tập trung hóa này chính là điều họ đang cố gắng tránh. Họ cũng sẽ đối mặt với rủi ro an ninh cá nhân cực kỳ cao. Việc để người khác biết (hoặc thậm chí chỉ tin) rằng bạn đang nắm giữ khối tài sản khổng lồ — đặc biệt là bằng tiền mã hóa — chưa bao giờ là một ý hay.

Chúng ta đã chứng kiến một số nhân vật sở hữu lượng lớn tiền mã hóa nổi tiếng tuyên bố công khai rằng họ đã bán sạch số tiền mã hóa của mình. Tháng 1 năm 2018, Charlie Lee, nhà sáng lập Litecoin (LTC), công khai tuyên bố ông đã bán hoặc quyên tặng toàn bộ số LTC của mình150. Trong cùng tháng đó, Steve Wozniak, đồng sáng lập Apple, cũng tuyên bố đã bán toàn bộ số Bitcoin của mình151. Dù họ có những lý do riêng, tôi ngờ rằng rủi ro cá nhân rất cao khi bị biết đến là người sở hữu lượng tiền mã hóa giá trị lớn cũng góp phần vào quyết định này. Tôi từng trò chuyện với một vài chủ sở hữu Bitcoin may mắn vốn giấu kín tài sản tiền mã hóa của mình vì đúng lý do đó.

Đã có nhiều nỗ lực đình đám nhằm phanh phui danh tính của Satoshi. Trong ngành, những hành động này được gọi là ‘vạch trần danh tính’ (doxxing): việc công khai danh tính thật ngoài đời của một biệt danh trên internet. Tuy nhiên, khả năng rất cao là sự thật về danh tính của Satoshi không nằm trong số các vụ vạch trần này.

Vào ngày 14 tháng 3 năm 2014, một bài viết trang bìa trên tạp chí Newsweek khẳng định Satoshi là một quý ông người Nhật 64 tuổi tên là Dorian Nakamoto (tên khai sinh là Satoshi Nakamoto) đang sống tại California.

![](image/Image11666.png)

Bài báo in rõ khu ngoại ô nơi Dorian sinh sống kèm theo một bức ảnh chụp ngôi nhà của ông. Điều này khiến Dorian và gia đình liên tục bị quấy rối trong suốt nhiều tuần sau đó. Dĩ nhiên, Dorian không phải là Satoshi. Nghĩ rằng người sáng tạo ưa chuộng quyền riêng tư thuộc phong trào cypherpunk của một đồng tiền kỹ thuật số ẩn danh, mang tính cách mạng và không thể ngăn chặn lại đi dùng chính tên thật của mình làm bút danh thì thật viển vông đến mức nực cười. Còn việc chỉ đích danh địa chỉ nhà riêng của ông là hành động phi đạo đức. Tuy vậy, bất chấp mọi tác động từ bài viết của nhà báo kia, các câu chuyện truyền miệng cho thấy sau một thời gian vô cùng khốn khổ, giờ đây Dorian đang tận hưởng — và tôi hy vọng là kiếm được tiền từ — sự nổi tiếng bất đắc dĩ với tư cách "Satoshi giả mà như thật".

Vào tháng 12 năm 2015, một bài viết trên tạp chí WIRED152 gợi ý rằng Tiến sĩ Craig Wright, một nhà khoa học máy tính người Úc, có thể là bộ óc đứng sau Bitcoin. Đến tháng 3 năm 2016, trong các cuộc phỏng vấn với tạp chí GQ153, đài BBC154 và tờ báo The Economist155, Craig tự nhận mình là người đứng đầu nhóm Satoshi. Ông thậm chí còn đăng tải một bài viết trên blog cá nhân — hiện đã bị gỡ xuống — đưa ra những tuyên bố này. Craig nói rằng ông không muốn tự vạch trần danh tính, và có thể đã có những sức ép từ bên ngoài buộc ông phải làm vậy. Vào tháng 6 năm 2016, tạp chí London Review of Books đăng một bài phóng sự dài156 trong đó nhà báo Andrew O’Hagan đã có dịp dành rất nhiều thời gian trò chuyện cùng Craig Wright. Bài viết này rất đáng đọc trọn vẹn, và đoạn tôi thích nhất là:

Vài tuần sau, tôi đang ngồi trong bếp của ngôi nhà mà Wright thuê ở London uống trà cùng ông ta thì chợt để ý thấy trên mặt bàn có một cuốn sách nhan đề Visions of Virtue in Tokugawa Japan (Những viễn kiến về đức hạnh thời Tokugawa ở Nhật Bản). Lúc đó tôi đã tìm hiểu sơ qua và rất háo hức làm rõ chuyện cái tên.

‘Vậy đó là nơi ông bảo mình lấy cái tên Nakamoto ư?’ tôi hỏi. ‘Từ nhà tư tưởng bài trừ thần tượng thế kỷ XVIII từng chỉ trích mọi tín điều của thời đại mình?’

‘Đúng vậy’.

‘Thế còn Satoshi thì sao?’

‘Nó có nghĩa là “Tro tàn” (Ash),’ ông ta nói. ‘Triết lý của Nakamoto là con đường trung dung trung lập trong thương mại. Hệ thống hiện tại của chúng ta cần phải bị thiêu rụi và tái thiết lại. Đó chính là điều tiền mã hóa làm — nó là phượng hoàng…’

‘Vậy Satoshi là đống tro tàn mà từ đó phượng hoàng…’

‘Phải. Và Ash cũng là tên của một nhân vật Pokémon ngớ ngẩn. Cái cậu đi cùng Pikachu ấy’. Wright mỉm cười. ‘Ở Nhật, tên của Ash là Satoshi,’ ông ta nói.

‘Vậy về cơ bản, ông đặt tên cho cha đẻ của Bitcoin theo tên thằng bạn của Pikachu à?’

‘Đúng thế,’ ông ta đáp. ‘Chuyện đó sẽ chọc tức khối kẻ phát điên lên đấy’. Đây là câu ông ta thường hay nói, cứ như thể làm người khác bực mình là cả một nghệ thuật vậy.

Đáng tiếc là những bằng chứng mật mã và các màn trình diễn mà Tiến sĩ Wright thực hiện cả trước lẫn sau ống kính đều không thật sự kín kẽ, và cộng đồng vẫn chưa thể ngã ngũ về tính xác thực trong các tuyên bố của ông.

Một vài nghi phạm Satoshi khác bao gồm Hal Finney — nhà hoạt động cypherpunk và nhà phát triển PGP, Nick Szabo — cha đẻ của khái niệm hợp đồng thông minh (smart contract) và Bit gold, Wei Dai — nhà mật mã học và tác giả của b-money, Jed McCaleb — người sáng lập e-donkey, Mt Gox và Stellar, cùng với Dave Kleiman. Coindesk có một danh sách đầy đủ hơn157 về những người từng bị nghi là Satoshi.

Theo phán đoán của tôi, Satoshi Nakamoto không phải một cá nhân mà là bút danh chung của một nhóm người có cùng quan điểm chính trị và muốn giữ ẩn danh. Craig Wright có thể từng là một thành viên trong nhóm đó. Các thành viên trong nhóm thậm chí có thể không biết danh tính ngoài đời thật của nhau. Một vài người trong số họ có thể đã qua đời kể từ khi Bitcoin trở nên phổ biến. Chúng ta có thể sẽ có thêm một manh mối vào năm 2020 khi khoảng 1 triệu BTC bị khóa trong quỹ tín thác Tulip Trust có thể được tiếp cận trở lại. Tulip Trust là một quỹ tín thác được cho là do Dave Kleiman, một cộng sự của Satoshi, lập ra. Nó chứa lượng bitcoin đời đầu có khả năng thuộc sở hữu của Satoshi.

Nếu bạn quyết định tự mình điều tra lần dấu, có vài điều cần nhớ mà mọi người dường như hay quên: Một chữ ký số chứng minh việc nắm giữ và sử dụng một Private Key, nhưng Private Key có thể được chia sẻ cho nhiều người dùng chung. Vì vậy, bạn không thể khẳng định chắc chắn mối liên kết một-một giữa một Private Key với một cá nhân duy nhất. Private Key cũng có thể bị đánh mất. Một địa chỉ email có thể được dùng chung. Một bản sách trắng có thể được nhiều người cùng chắp bút, nên các manh mối về văn phong hay ngữ pháp nhiều khi chỉ phản ánh thói quen của người biên tập chứ không hẳn là của tác giả gốc. Rất khó để gắn chặt danh tính của một cá nhân cụ thể với tác giả của một tài liệu.

Mặt khác, có lẽ cứ để Satoshi mãi mãi không bị tìm thấy thì lại hay hơn.

