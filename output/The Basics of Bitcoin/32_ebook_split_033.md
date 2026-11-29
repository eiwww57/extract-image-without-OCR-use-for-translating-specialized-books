Phân nhánh (Forks)

Phân nhánh tiền mã hóa (cryptocurrency fork) là gì? Khi mọi người nhắc đến từ *fork* (phân nhánh), họ có thể muốn nói đến hai khái niệm khác nhau nhưng có liên hệ mật thiết với nhau:

1. Phân nhánh mã nguồn (fork of a codebase)

2. Phân nhánh một chuỗi khối đang vận hành (tách chuỗi — chainsplit)

Sự khác biệt nằm ở việc bạn tạo ra một sổ cái (ledger) hoàn toàn mới — bằng cách phân nhánh mã nguồn (phần mã nền tảng của phần mềm nút mạng (Node)) — hay tạo ra một đồng tiền mới có chung lịch sử với một đồng tiền hiện có bằng cách phân nhánh chuỗi khối (blockchain). Hãy cùng tìm hiểu cả hai hình thức này.

Phân nhánh mã nguồn

Nói chung, phân nhánh mã nguồn là việc bạn sao chép mã nguồn của một chương trình cụ thể để có thể đóng góp cho nó hoặc điều chỉnh lại cho phù hợp. Điều này được khuyến khích trong phần mềm mã nguồn mở (open source software), nơi mã nguồn được chia sẻ có chủ đích để bất kỳ ai cũng có thể mày mò, tùy biến.

Trong lĩnh vực tiền mã hóa, điều này có nghĩa là bạn sao chép mã nguồn của một phần mềm Node tiền mã hóa phổ biến (ví dụ: Bitcoin Core), có thể tinh chỉnh nó và thay đổi một vài thông số, rồi chạy đoạn mã đó để tạo ra một blockchain hoàn toàn mới, bắt đầu từ một sổ cái trống. Khi ấy, người ta sẽ nói bạn đã phân nhánh mã nguồn của Bitcoin để tạo ra một đồng tiền mới. Đây chính là cách nhiều đồng alt-coin (alternative coin — tiền mã hóa thay thế) ra đời trong giai đoạn 2013–2014. Chẳng hạn, Litecoin được tạo ra bằng cách sử dụng bản sao mã nguồn của Bitcoin với một số thông số được thay đổi, bao gồm tốc độ tạo khối và loại phép tính mà các thợ đào (miner) phải thực hiện trong bài toán bằng chứng công việc (proof-of-work).

Điểm mấu chốt ở đây là khi chạy mã nguồn mới, bạn sẽ tạo ra một sổ cái blockchain “trống” mới từ đầu — với một khối khởi nguyên (Genesis block) hoàn toàn mới.

Trên GitHub — nền tảng chia sẻ mã nguồn mở phổ biến — bạn có thể dễ dàng fork (sao chép) mã nguồn của một dự án chỉ với vài cú nhấp chuột. Sau đó, bạn sẽ có bản sao của riêng mình để chỉnh sửa. Những lần phân nhánh mã nguồn như vậy rất phổ biến và được khuyến khích trong quá trình phát triển công nghệ mã nguồn mở vì chúng thúc đẩy sự đổi mới.

Phân nhánh một chuỗi khối đang vận hành: Tách chuỗi (Chainsplit)

Phân nhánh một blockchain đang vận hành — hay được mô tả chính xác hơn là tách chuỗi (chainsplit) — là trường hợp thú vị hơn. Tách chuỗi có thể xảy ra ngoài ý muốn hoặc có chủ đích.

Tách chuỗi ngoài ý muốn xảy ra khi có một bản nâng cấp phần mềm blockchain không gây tranh cãi nhưng một bộ phận mạng lưới bỏ sót hoặc quên nâng cấp phần mềm của mình, dẫn đến việc họ tạo ra một số khối không tương thích với phần còn lại của mạng lưới. Theo nghiên cứu của BitMEX188, tình huống này đã xảy ra vài lần trong lịch sử Bitcoin, với ba lần tách chuỗi được ghi nhận kéo dài khoảng 51, 24 và 6 khối lần lượt vào các năm 2010, 2013 và 2015. Như vậy, các đợt phân nhánh vẫn có thể xuất hiện ngay cả khi không có bất đồng nào về việc thay đổi quy tắc, gây ra sự nhầm lẫn tạm thời về trạng thái “thực” của blockchain trong khoảng thời gian tồn tại nhiều hơn một chuỗi khối ứng viên.

Các vụ tách chuỗi ngoài ý muốn thường được giải quyết nhanh chóng khi nhóm nhỏ người tham gia tiến hành nâng cấp phần mềm và loại bỏ những khối không tương thích.

Tách chuỗi có chủ đích xảy ra khi một nhóm người tham gia trong mạng lưới đang vận hành cho rằng mọi thứ cần được thực hiện theo cách khác với phần còn lại, nên họ chạy một phần mềm mới có điều chỉnh các quy tắc giao thức (protocol rules) để tạo ra một đồng tiền mới có chung lịch sử với đồng tiền cũ. Quá trình này chủ động chia tách chuỗi tại một khối cụ thể theo một kế hoạch được thông báo rõ ràng từ trước. Một đợt tách chuỗi có chủ đích có thể thành công — khi cả hai tài sản đều tiếp tục tồn tại và phát triển — hoặc thất bại, khi không thu hút đủ sự quan tâm tham gia, giá trị của token tụt về 0 và không còn ai khai thác nữa.

Để thực hiện thành công một đợt tách chuỗi có chủ đích, bạn cần công khai vận động và thuyết phục được một nhóm thợ đào, đơn vị ghi sổ kế toán, sàn giao dịch và nhà cung cấp ví rằng các quy tắc mới của bạn tốt hơn quy tắc hiện tại. Họ phải đồng ý hỗ trợ đồng tiền mới của bạn, qua đó hình thành một cộng đồng ủng hộ để mọi người có thể mua bán, lưu trữ và sử dụng đồng tiền đó. Khi chuỗi tách ra, bạn đã tạo nên một đồng tiền mới với các quy tắc giao thức khác biệt nhưng vẫn chia sẻ chung lịch sử với đồng tiền gốc. Bất kỳ ai có số dư trên blockchain trước thời điểm tách chuỗi đều sẽ sở hữu số dư ở cả hai đồng tiền khác nhau sau khi tách.

Vì vậy, việc xác định một sự kiện là nâng cấp giao thức, phân nhánh thất bại hay phân nhánh thành công thực chất phụ thuộc vào việc những ai lựa chọn áp dụng các quy tắc mới:

• Nếu các quy tắc giao thức mới được đại đa số cộng đồng chấp nhận, sự kiện đó được gọi là nâng cấp giao thức; những người không nâng cấp có thể lựa chọn tiếp tục duy trì quy tắc cũ như một nỗ lực phân nhánh hoặc gia nhập theo số đông.

• Nếu các quy tắc giao thức mới chỉ được rất ít người tham gia chấp nhận, bạn sẽ có một phân nhánh thiếu khả thi và cuối cùng có thể thất bại.

• Nếu các quy tắc giao thức mới được đủ số người tham gia chấp nhận để duy trì cộng đồng và sự quan tâm, thì đó là một phân nhánh thành công.

Kết quả của một đợt phân nhánh có chủ đích thành công là gì?

Kết quả là bất kỳ ai từng sở hữu một lượng tiền mã hóa gốc đều tiếp tục nắm giữ số tiền mã hóa gốc đó, cộng thêm một lượng token tương ứng của đồng tiền mã hóa mới được phân nhánh.

Một ví dụ so sánh nhanh: Hãy tưởng tượng bạn thường xuyên bay cùng một hãng hàng không tên là CryptoAir và được tích lũy điểm khách hàng thân thiết; giả sử bạn đã tích lũy được 500 điểm. Giờ hãy hình dung một số nhân viên của CryptoAir bất mãn, tách ra thành lập hãng hàng không riêng mang tên NewCryptoAir. Họ mang theo bản sao danh sách khách hàng, bao gồm cả dữ liệu ghi nhận số điểm tích lũy của từng khách hàng. Lúc này, bạn có 500 điểm tại CryptoAir và 500 điểm tại NewCryptoAir. Tuy nhiên, bạn không thể dùng điểm của NewCryptoAir để chi tiêu tại CryptoAir và ngược lại — chúng không tương thích với nhau. Nếu bạn sử dụng điểm ở hãng này, số điểm của bạn ở hãng kia hoàn toàn không bị ảnh hưởng. Số điểm CryptoAir cũ của bạn vẫn giữ nguyên giá trị vốn có, trong khi số điểm NewCryptoAir mới sẽ phải tự khẳng định giá trị riêng trên thị trường. Đây chưa phải một phép so sánh hoàn hảo nhưng tôi nghĩ nó rất hữu ích.

Nếu người nắm giữ tiền có 100 token trước một đợt phân nhánh tiền mã hóa thành công, liệu họ có “nhân đôi số tiền của mình” không? Theo một nghĩa nào đó thì đúng là họ đã nhân đôi số lượng token đang nắm giữ, vì giờ đây họ có 100 đơn vị đồng tiền cũ và 100 đơn vị đồng tiền mới, và họ có thể chi tiêu hai khoản này độc lập với nhau. Nhưng trên thực tế, họ không hề nhân đôi số tiền của mình, bởi hai đồng tiền (đồng gốc và đồng mới) có giá trị quy đổi sang tiền pháp định (fiat currency) khác nhau. Trong thực tiễn, đồng tiền cũ có xu hướng duy trì giá trị tiền pháp định của nó, còn đồng tiền mới phải thả nổi trên các sàn giao dịch với một mã giao dịch (ticker symbol) mới và thường bắt đầu giao dịch ở mức giá thấp hơn.

Một đợt tách chuỗi có chủ đích diễn ra như thế nào?

Những người tham gia thực hiện phân nhánh sẽ sửa đổi các quy tắc giao thức và quảng bá triết lý của họ tới đông đảo thợ đào, nhà cung cấp phần mềm ví, sàn giao dịch, đơn vị chấp nhận thanh toán (merchant) và người dùng. Sau đó, họ phối hợp chuyển sang bộ quy tắc mới vào một thời điểm đã định sẵn, được xác định bằng một số thứ tự khối cụ thể gọi là chiều cao khối (block height).

Vào thời điểm đã định đó, hai khối không tương thích với nhau được đào lên: một khối hợp lệ đối với nhóm người tham gia theo quy tắc cũ và khối còn lại hợp lệ đối với nhóm người tham gia nổi dậy. Chuỗi khối tách làm đôi, bởi những gì được chấp nhận trên blockchain này lại không được chấp nhận trên blockchain kia. Hãy xét giao dịch đầu tiên được tạo ra vi phạm quy tắc cũ nhưng tuân thủ quy tắc mới. Giao dịch “nổi dậy” này sẽ bị nhóm theo quy tắc cũ từ chối — họ sẽ không lan truyền, không đào, cũng không đưa nó vào các khối của mình. Ngược lại, nó sẽ được các Node xác thực thuộc phe nổi dậy coi là hợp lệ, được một thợ đào phe nổi dậy khai thác, và khối nổi dậy đó sẽ được nối vào chuỗi khối của những người tham gia phe nổi dậy.

Như vậy, lúc này tồn tại hai chuỗi khối ghi nhận giao dịch của hai đồng tiền khác nhau nhưng có chung một lịch sử tính đến thời điểm tách chuỗi. Hai đồng tiền sẽ mang ký hiệu và tên gọi khác nhau để phân biệt; các ví cần được cấu hình để hỗ trợ đồng tiền mới; các sàn giao dịch cần niêm yết đồng tiền mới để tạo lập thị trường; và các đơn vị chấp nhận thanh toán cùng những bên tham gia khác cũng cần chấp nhận đồng tiền mới đó.

Cách truyền thông mô tả

Các đợt phân nhánh — hay cụ thể hơn là tách chuỗi — thường được giới truyền thông ví như một vụ “chia tách cổ phiếu” (stock split). Đây là một phép so sánh thiếu chính xác, bởi khi chia tách cổ phiếu, nhiều cổ phần hơn được tạo ra và phân bổ cho cổ đông, nhưng cổ phiếu cũ và cổ phiếu mới đều đại diện cho cùng một thực thể. Điều này không đúng với một đợt tách chuỗi tiền mã hóa. Một vụ “tách công ty con” (spinoff) là phép ví von chuẩn xác hơn, vì khi tách công ty con, cổ đông của công ty cũ sẽ nhận được cổ phiếu mới của một công ty mới. Điều này tương đồng với một đợt phân nhánh, nơi người nắm giữ đồng tiền gốc cũng nhận được đồng tiền mới vận hành theo những quy tắc khác biệt so với đồng tiền cũ.

Hard Fork và Soft Fork

Đôi khi người ta sử dụng các thuật ngữ *Hard Fork* và *Soft Fork*. Các thuật ngữ này đề cập đến những thay đổi trong quy tắc xác định thế nào là một giao dịch và một khối hợp lệ.

Soft Fork là một sự thay đổi quy tắc có tính tương thích ngược (backwards compatible), nghĩa là các khối được tạo ra theo bộ quy tắc mới vẫn được những người tham gia chưa nâng cấp coi là hợp lệ.

Hard Fork là một sự thay đổi quy tắc không có tính tương thích ngược, do đó nếu một số người tham gia không nâng cấp, hiện tượng tách chuỗi sẽ xảy ra.

Trên thực tế, nếu các thay đổi đối với quy tắc giao thức được siết chặt hoặc thu hẹp hơn, kết quả sẽ là một Soft Fork; ngược lại, nếu các quy tắc đồng thuận (consensus rules) được nới lỏng, đó sẽ là một Hard Fork.

Nghiên cứu tình huống 1: Bitcoin Cash

Bitcoin Cash189 là một đợt phân nhánh (hiện tại) thành công của Bitcoin, được tạo ra dưới dạng một Hard Fork. Bitcoin Cash và Bitcoin (đôi khi được gọi là Bitcoin Core để tránh nhầm lẫn) có chung lịch sử cho đến khối 478.558, thời điểm chuỗi tách ra.

Triết lý của Bitcoin Cash là phản ánh chính xác hơn tầm nhìn trong sách trắng (whitepaper) gốc của Satoshi về một loại tiền mặt kỹ thuật số nhanh chóng, chi phí rẻ, phi tập trung (decentralised) và có khả năng chống kiểm duyệt (censorship-resistant); những người ủng hộ tin rằng Bitcoin Core đã không tiến triển theo đúng tầm nhìn này.

Cho đến nay, Bitcoin Cash được đánh giá là thành công vì nó được các phần mềm ví phổ biến hỗ trợ, được nhiều đơn vị kinh doanh chấp nhận thanh toán và đang được giao dịch trên các sàn tiền mã hóa lớn dưới mã giao dịch BCH.

Nghiên cứu tình huống 2: Ethereum Classic

Ethereum Classic là một đợt phân nhánh (hiện tại) thành công của Ethereum. Như chúng ta đã thấy ở phần trước, đồng tiền này ra đời sau khi The DAO bị tấn công tin tặc và bị rút cạn hơn $50 triệu ETH. Khi đó, cộng đồng Ethereum đã thảo luận xem nên xử lý ra sao và đa số quyết định thực hiện Hard Fork tại khối 1.920.000 để hoàn trả lượng ETH bị đánh cắp về cho những người nắm giữ ban đầu.

Tuy nhiên, một nhóm thiểu số trong cộng đồng coi hành động khôi phục này là mang tính xét lại và phi đạo đức nên đã từ chối Hard Fork, tiếp tục duy trì chuỗi khối gốc bất chấp vụ đánh cắp. Vì thế, xét ở một khía cạnh nào đó, chính Ethereum mới là nhánh tách ra vì nó có thêm đoạn mã nhằm vô hiệu hóa vụ tấn công The DAO, còn Ethereum Classic mới là Ethereum nguyên bản. Nhưng vì phe Classic chiếm thiểu số nên nó thường được xem là bản phân nhánh.

Ethereum Classic được giao dịch trên các sàn tiền mã hóa với mã giao dịch ETC và được đông đảo các loại ví hỗ trợ.

Các đợt phân nhánh khác

Phân nhánh đang là một xu hướng. Việc lấy một thứ đã được chứng minh là vận hành trơn tru sẽ dễ dàng hơn nhiều so với việc xây dựng mọi thứ từ con số không. Và vì các đồng tiền mã hóa thường mang tính mã nguồn mở, việc sao chép mã, tinh chỉnh và chạy lại là hoàn toàn hợp pháp. Việc xây dựng cộng đồng với một chuỗi phân nhánh cũng dễ hơn so với việc gây dựng một blockchain mới. Bất kỳ ai có số dư trên chuỗi gốc đều sẽ có số dư trên chuỗi mới, vì vậy họ có xu hướng ủng hộ một đợt phân nhánh nơi mình sẵn có số dư hơn là ủng hộ một chuỗi khối trống hoàn toàn mới.

Mọi người chứng kiến Bitcoin Cash phân nhánh thành công và giữ được một phần giá trị tiền tệ, điều này đã thôi thúc nhiều dự án sao chép làm theo cách tương tự. Tuy nhiên, nguồn lực và sự chú ý trong không gian tiền mã hóa chỉ có giới hạn, và dường như đang xuất hiện tình trạng “mệt mỏi vì phân nhánh” (fork fatigue). Một số nhà bình luận dự đoán rằng nhiều đợt phân nhánh trong tương lai sẽ thất bại.

Nghiên cứu của BitMEX190 cung cấp danh sách các đợt phân nhánh đã diễn ra kể từ sau đợt phân nhánh Bitcoin Cash:

![](image/Image12015.png)
