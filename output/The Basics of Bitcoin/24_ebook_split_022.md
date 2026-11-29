Mật mã học

Đã đến lúc hít một hơi thật sâu. Để thực sự hiểu về Bitcoin và các loại tiền mã hóa (cryptocurrencies) ở mức độ sâu sắc hơn những câu chuyện xã giao hời hợt tại các buổi tiệc, bạn sẽ cần nắm vững một vài khái niệm từ một nhánh của toán học gọi là mật mã học (cryptography). Phần viết về tiền mã hóa sẽ mặc định rằng bạn đã quen thuộc với những khái niệm được trình bày tại đây.

Đừng bỏ qua chương này—nó sẽ rất thú vị đấy. Bên cạnh nhiều ứng dụng khác, mật mã học là nghệ thuật gửi những thông điệp bí mật sao cho chỉ người nhận dự định mới có thể đọc được. Đây chính là thứ mà các điệp viên thường sử dụng. Chúng ta sẽ lần lượt tìm hiểu về mã hóa (encryption) và giải mã (decryption) (tức việc chuyển đổi và giải đọc thông điệp), băm dữ liệu (hashing) (biến đổi dữ liệu thành các bản tóm tắt dạng dấu vân tay), và chữ ký số (digital signatures) (bằng chứng xác nhận bạn là người đã tạo hoặc phê duyệt một thông điệp).

Tuy nhiên, mật mã học không chỉ dành riêng cho điệp viên, tội phạm hay những kẻ khủng bố. Ngày nay, nó được sử dụng rộng rãi để bảo vệ dữ liệu truyền tải trên internet. Chữ ‘s’ trong ‘https’ viết tắt cho *secure* (bảo mật). Điều này có nghĩa là mật mã học đang được dùng để đảm bảo rằng trang web mà bạn nghĩ mình đang truy cập thực sự là trang web chính chủ. Nó cũng đồng nghĩa với việc dữ liệu đang lưu chuyển giữa bạn và trang web đó đã được mã hóa hoặc xáo trộn, khiến những kẻ nghe lén không thể dễ dàng đọc trộm thông tin trao đổi giữa thiết bị của bạn và trang web bạn đang truy cập.

Mã hóa và Giải mã

Mặc dù mật mã học được dùng cho nhiều mục đích hơn hẳn việc chỉ mã hóa và giải mã các thông điệp bí mật, mã hóa vẫn là ứng dụng nổi tiếng nhất của lĩnh vực này, vì vậy hãy bắt đầu từ đây. Các blockchain nhìn chung không được mã hóa, nhưng việc hiểu rõ về mã hóa sẽ cung cấp cho bạn nền tảng vững chắc về mật mã học—thứ được ứng dụng sâu rộng trong các blockchain.

Mã hóa là quá trình chuyển đổi một thông điệp dễ đọc của con người ở dạng bản rõ (plaintext) thành bản mã (cyphertext) (một chuỗi ký tự lộn xộn, vô nghĩa), để nếu thông điệp đã mã hóa bị chặn giữa đường, kẻ nghe lén cũng không thể hiểu được. Giải mã là quá trình chuyển ngược bản mã vô nghĩa đó trở lại thành bản rõ dễ đọc. Việc ‘phá’ bản mã (breaking the cyphertext) có nghĩa là tìm ra cách giải mã bản mã mà không được cung cấp ‘khóa’ (key) (xem bên dưới).

Giả sử Alice muốn gửi một thông điệp cho Bob sao cho chỉ có Bob đọc được (trong mật mã học người ta luôn lấy ví dụ là Alice và Bob, và chúng ta sẽ thấy lý do sau). Trước tiên, Alice và Bob thống nhất với nhau một quy tắc. Hãy dùng một quy tắc rất đơn giản: họ mã hóa văn bản bằng cách dịch chuyển mỗi chữ cái tiến về phía sau một số vị trí cố định trong bảng chữ cái. Họ thỏa thuận dùng ‘+1’ làm ‘khóa’, nghĩa là mỗi chữ cái được dịch sang phải một vị trí trong bảng chữ cái. Vậy A thành B, B thành C, C thành D, v.v. Quy tắc này được gọi là mật mã Caesar (Caesar cipher).

Alice viết một mẩu tin nhắn ở dạng bản rõ: ‘Let’s meet, Bob’.

Alice mã hóa nó bằng cách dịch chuyển mỗi chữ cái sang phải một vị trí: ‘Mfu’t nffu, Cpc’.

Alice gửi bản mã này cho Bob.

Bob giải mã bản mã bằng cách dịch ngược mỗi chữ cái lùi lại một vị trí và thu được bản rõ ban đầu: ‘Let’s meet, Bob’.

Loại mã hóa này thuộc một nhóm gọi là mã hóa đối xứng (symmetric encryption), bởi vì cùng một khóa (trong trường hợp này là +1) được sử dụng cho cả hai giai đoạn mã hóa và giải mã.

Ngày nay, phương pháp mã hóa này không còn được dùng trong thực tế nữa. Thứ nhất, vì nó quá dễ bị phát hiện và phá giải bằng các kỹ thuật như phân tích tần suất chữ cái (letter frequency analysis). Thứ hai, và quan trọng hơn, Alice và Bob trước hết phải liên lạc với nhau để thống nhất sẽ dùng khóa nào cho quy tắc đó. Ngay từ đầu, họ đã phải thỏa thuận về con số ‘+1’. Làm sao họ biết chắc không có ai đang nghe lén khi họ bàn bạc chuyện đó?

Có thể Alice và Bob đã gặp mặt trực tiếp từ trước để thống nhất con số ‘+1’, nhưng nếu ở bất kỳ thời điểm nào họ nghi ngờ có kẻ nghe lén đã làm lộ bí mật của mình—dù là trong buổi gặp đó hay trong suốt quá trình trao đổi—thì làm thế nào họ có thể thống nhất một khóa mới mà không để kẻ nghe lén biết được nội dung trao đổi mới đó?

Trong một thế giới mà thiết bị của chúng ta liên tục thiết lập kết nối với các trang web mới, bất kỳ bước ‘bắt tay’ (handshake) ban đầu nào dùng để thỏa thuận và chia sẻ một khóa đối xứng (symmetric key) giữa thiết bị của bạn và trang web đều là một điểm yếu; bất kỳ kẻ nghe trộm nào rình mò được cuộc trao đổi ban đầu đó đều có thể giải mã toàn bộ các thông điệp bí mật trong phần còn lại của phiên giao tiếp. Vì vậy, lát nữa chúng ta sẽ khám phá mật mã hóa bất đối xứng (asymmetric cryptography), một hình thức mã hóa được sử dụng phổ biến hơn nhiều.

Vậy mã hóa có liên quan thế nào đến blockchain? Thực ra là không liên quan nhiều lắm. Nhiều nhà báo và chuyên gia tư vấn quản trị thường nói về “các blockchain được mã hóa”, nhưng họ đang nhầm lẫn giữa dữ liệu được mã hóa—thứ không được dùng trong các blockchain thế hệ đầu tiên66—với mật mã học, vốn được sử dụng rộng rãi trong blockchain cho việc băm dữ liệu và chữ ký số, như chúng ta sẽ thấy sau đây. Mặc định, không có gì trên mạng lưới Bitcoin được mã hóa cả. Mục đích cốt lõi của nó là dữ liệu giao dịch ở dạng bản rõ được sao chép đồng bộ trên toàn mạng lưới để bất kỳ ai cũng có thể đọc và xác thực được.

Tuy nhiên, các cơ chế mật mã khác như cơ chế khóa công khai (Public Key)—sẽ được thảo luận ngay sau đây—lại được sử dụng rất rộng rãi trong Bitcoin, tương tự như các giá trị băm mật mã (cryptographic hash).

Mật mã hóa Khóa công khai

Mật mã Caesar vừa mô tả ở trên được gọi là một mật mã đối xứng (symmetric cypher) vì cùng một khóa được dùng để mã hóa và giải mã thông điệp. Trong mật mã hóa Public Key, khóa dùng để giải mã thông điệp khác với (nhưng có mối liên hệ toán học chặt chẽ với) khóa dùng để mã hóa thông điệp. Mật mã hóa Public Key được mô tả là một cơ chế bất đối xứng (asymmetric scheme), bởi vì khóa dùng để giải mã thông điệp không giống với khóa dùng để mã hóa nó. Điều này giúp nó bảo mật hơn nhiều.

Khi sử dụng mật mã hóa bất đối xứng, nếu muốn nhận các thông điệp được mã hóa, bạn sẽ tạo ra hai khóa có liên hệ toán học với nhau: một Public Key và một khóa riêng tư (Private Key). Hai khóa này hợp lại được gọi là một cặp khóa (key pair). Bạn có thể chia sẻ Public Key của mình với cả thế giới, và bất kỳ ai cũng có thể dùng nó để mã hóa thông điệp gửi cho bạn. Sau đó, bạn dùng Private Key—chỉ mình bạn biết—để giải mã những thông điệp đó. Bất kỳ ai gửi thông điệp đã mã hóa cho bạn bằng Public Key của bạn đều biết chắc rằng chỉ có duy nhất bạn mới có thể giải mã được chúng.
