# Lời nói đầu

Chúng ta đang đứng giữa một bước chuyển mình sâu sắc trong cách phần mềm được xây dựng. *Vibe coding* chuyên nghiệp — nghệ thuật cộng tác với AI để kiến tạo phần mềm — đang biến các lập trình viên từ những “thợ rèn mã nguồn” (*code artisans*) thành những người kiến tạo tầm nhìn sản phẩm và điều phối hệ thống.

Vibe coding là việc tận dụng sức mạnh của AI để gánh vác phần việc nặng nhọc của việc viết mã, cho phép lập trình viên tập trung nhiều hơn vào ý tưởng, thiết kế và giải quyết vấn đề ở tầm cao. Như Andrej Karpathy từng ví von một cách dí dỏm, nó giống như việc “quên luôn sự tồn tại của mã nguồn” và chỉ việc xây dựng — mô tả những gì bạn cần và để AI tự điền vào các chi tiết triển khai. Điều này có thể mang lại mức tăng năng suất theo cấp số nhân, biến hình tượng “kỹ sư 10x” vốn mang tính huyền thoại thành hiện thực “kỹ sư 100x”.

## Cuốn sách này dành cho ai

Cuốn sách này được viết cho ba nhóm độc giả chính. Nhóm đầu tiên là các lập trình viên giàu kinh nghiệm và các lãnh đạo kỹ thuật muốn nhân rộng tầm ảnh hưởng của mình. Nếu bạn đã viết mã nhiều năm và cảm thấy mệt mỏi trước gánh nặng của những tác vụ lặp đi lặp lại, cuốn sách này sẽ chỉ cho bạn cách giao phó những việc nhàm chán cho AI, đồng thời nâng tầm vai trò của bạn lên thành kiến trúc sư và nhà chiến lược. Bạn sẽ học cách xây dựng nhanh hơn mà không phải đánh đổi các tiêu chuẩn chất lượng đã tôi luyện suốt sự nghiệp.

Thứ hai, cuốn sách phục vụ các kỹ sư có tư duy sản phẩm (*product-minded engineers*) — những người xem mã nguồn là phương tiện để đạt mục tiêu chứ không phải mục đích tự thân. Nếu bạn từng nản lòng trước khoảng cách giữa việc có một tầm nhìn và việc hiện thực hóa nó, vibe coding có thể rút ngắn đáng kể khoảng cách ấy. Bạn sẽ khám phá cách tạo *bản mẫu (prototype)* nhanh chóng, lặp lại liên tục và đưa sản phẩm ra thị trường chỉ trong thời gian ngắn thay vì mất hàng tháng trời theo lối tiếp cận truyền thống.

Đây là điều ngược đời nhất mà tôi phát hiện về các công cụ AI: chúng giúp ích cho lập trình viên giàu kinh nghiệm nhiều hơn là người mới bắt đầu. Nghe thật nghịch lý — chẳng phải AI sinh ra để dân chủ hóa việc lập trình sao?

Thực tế là AI giống như một lập trình viên mới vào nghề (*junior developer*) cực kỳ hăng hái trong đội ngũ của bạn. Họ có thể viết mã rất nhanh, nhưng lại cần được giám sát và chỉnh sửa liên tục. Bạn càng am hiểu sâu sắc, bạn càng dẫn dắt họ tốt hơn.

Điều này tạo ra thứ mà tôi gọi là *nghịch lý tri thức (knowledge paradox)*: các kỹ sư cấp cao (*senior engineer*) dùng AI để tăng tốc những gì họ vốn đã biết cách làm, trong khi người mới lại cố dùng AI để học xem *cần phải làm gì*, và kết quả thu được khác nhau một trời một vực.

Tôi đã chứng kiến các kỹ sư cấp cao dùng AI để:

- Tạo bản mẫu nhanh cho những ý tưởng mà họ đã nắm vững
- Sinh ra các đoạn triển khai cơ bản để rồi tự tay tinh chỉnh lại
- Khám phá các hướng tiếp cận thay thế cho những bài toán đã quen thuộc
- Tự động hóa các tác vụ lập trình thường nhật

Trong khi đó, người mới thường:

- Chấp nhận các giải pháp sai lệch hoặc lỗi thời
- Bỏ sót những yếu tố sống còn về bảo mật và hiệu năng
- Chật vật khi gỡ lỗi (*debug*) đoạn mã do AI sinh ra
- Xây dựng nên những hệ thống mong manh mà chính họ cũng không hiểu rõ

Thứ ba, cuốn sách hướng tới các quản lý kỹ thuật (*engineering manager*) và Giám đốc Công nghệ (CTO) đang trăn trở trước tác động của AI lên đội ngũ và quy trình làm việc. Bạn sẽ có thêm góc nhìn về cách tổ chức đội ngũ, đánh giá nhân tài và duy trì chất lượng mã nguồn trong kỷ nguyên mà một kỹ sư đơn lẻ có thể tạo ra khối lượng sản phẩm vốn từng đòi hỏi cả một nhóm. Các chiến lược trong sách sẽ giúp bạn điều hướng quá trình chuyển dịch này mà vẫn giữ vững văn hóa kỹ thuật của tổ chức.

Điều bạn *sẽ không* tìm thấy ở đây là một cẩm nang nhập môn lập trình. Dù AI giúp việc viết mã trở nên dễ tiếp cận hơn, việc vận dụng nó hiệu quả vẫn đòi hỏi khả năng phán đoán được đúc kết từ kinh nghiệm. Hãy xem cuốn sách này như một khóa huấn luyện nâng cao dành cho những ai đã sẵn sàng vượt qua lối lập trình truyền thống để bước vào một mô hình kiến tạo phần mềm mới.

## Bạn sẽ nhận được gì từ cuốn sách

Cuốn sách này khám phá quá trình tiến hóa trong vai trò của lập trình viên: từ việc trực tiếp gõ phím viết từng dòng mã sang kỹ nghệ phát triển sản phẩm (*product engineering*). Điều này đồng nghĩa với việc dùng óc phán đoán của con người để dẫn dắt AI, đảm bảo chất lượng, kiến trúc và nhu cầu người dùng đều được đáp ứng. Chính chúng ta vẫn là nguồn cung cấp sự sáng tạo, tư duy hệ thống và sự thấu cảm — những yếu tố biến một chương trình chạy được thành một sản phẩm xuất sắc. AI không thay thế chúng ta; nó khuếch đại năng lực của chúng ta — nếu ta biết cách sử dụng khôn ngoan.

Trong **Phần I**, tôi sẽ chỉ ra những lĩnh vực mà vibe coding tỏa sáng: khởi tạo sản phẩm mới, làm bản mẫu tính năng, tạo nhanh các ứng dụng CRUD tiêu chuẩn hoặc mã tích hợp — tất cả những mảng mà tốc độ và khả năng khớp mẫu (*pattern matching*) quan trọng hơn sự độc đáo thuần túy. Ngược lại, tôi cũng xem xét những nơi ta cần thận trọng khi dựa vào AI: những thuật toán thực sự phức tạp, lập trình cấp thấp (*low-level*) hoặc những bài toán hoàn toàn mới mẻ mà AI dễ vấp ngã. Nhận diện rõ giới hạn hiện tại của AI giúp tránh sự ức chế và thất bại; vẫn còn rất nhiều việc chỉ trí tuệ con người mới làm được.

Yếu tố con người vẫn là chốt chặn quan trọng nhất. Chúng ta đảm bảo kiến trúc vững chắc, xử lý những lỗi hóc búa và đánh giá chất lượng mã nguồn vượt lên trên tiêu chí “chạy được là xong”. Quan trọng hơn cả, chúng ta thổi vào quá trình phát triển tư duy lấy người dùng làm trung tâm — điều mà AI không thể làm thay. Trách nhiệm của chúng ta là đảm bảo phần mềm không chỉ hoạt động, mà phải hoạt động *vì người dùng* một cách thực sự có ý nghĩa. Nói ngắn gọn, lập trình viên trở thành người giám tuyển (*curator*) và biên tập viên cho đầu ra của AI, luôn căn chỉnh chúng theo nhu cầu thực tế và các tiêu chuẩn khắt khe.

**Phần II** đi sâu vào các khía cạnh thực hành của vibe coding. Việc làm quen với các quy trình làm việc mới là điều tối quan trọng. Những kỹ thuật như “tạo lại chứ không sửa” (*roll, not fix*) nhắc nhở ta đừng sa lầy — đôi khi việc yêu cầu AI sinh lại mã còn nhanh hơn là ngồi gỡ lỗi. Kỹ thuật đặt *câu lệnh song song (parallel prompting)* cho phép ta giải quyết bài toán từ nhiều góc độ cùng lúc. Chúng ta phải cân bằng giữa tốc độ lặp nhanh và việc tinh chỉnh về sau, đảm bảo không tích tụ một mớ hỗn độn khó bảo trì. Các thực hành tốt như mô-đun hóa mã AI, kiểm thử kỹ lưỡng và tinh chỉnh theo vòng lặp giúp giữ cho *cơ sở mã nguồn (codebase)* luôn sạch sẽ và vững chắc bất chấp tốc độ phát triển thần tốc.

Khi dự án mở rộng quy mô, chúng ta phải quản lý dòng mã đổ vào ngày một nhanh cùng nguy cơ *nợ kỹ thuật (technical debt)*. AI có thể làm ngập kho lưu trữ (*repo*) của bạn bằng mã nguồn; chỉ có kỷ luật và các thực hành kỹ thuật chuẩn mực (cộng thêm việc tái cấu trúc mã nguồn — *refactoring* — có sự hỗ trợ của AI) mới giữ cho dự án có thể bảo trì được. Về mặt con người, chúng ta sẽ tuyển dụng và đào tạo những kỹ sư thành thạo công cụ AI, đề cao khả năng thích ứng và kỹ năng thiết kế hệ thống. Và chúng ta sẽ biết khi nào cần quay về chế độ truyền thống — chẳng hạn khi gia cố sản phẩm để bảo trì dài hạn hoặc xử lý các hệ thống trọng yếu nơi sự thận trọng quan trọng hơn tốc độ.

**Phần III** bao gồm bảo mật và độ tin cậy, đạo đức, cùng kho vũ khí công cụ giúp vibe coding khả thi ngay hôm nay: các *môi trường phát triển tích hợp (IDE)* có tăng cường AI như Cursor và Windsurf, tích hợp các mô hình từ Anthropic, Google Gemini và OpenAI để thấu hiểu toàn bộ codebase và hỗ trợ ở mọi bước. Biết lựa chọn công cụ và mô hình nào cho từng việc (các biến thể của Claude cho từng tác vụ khác nhau, ChatGPT cho hỏi đáp tổng quát) là một phần trong bộ kỹ năng mới của lập trình viên. Mỗi công cụ đều có thế mạnh riêng: Cursor cho chỉnh sửa tương tác, Windsurf cho các tác vụ nặng về ngữ cảnh, giao diện trò chuyện (*chat*) để động não và khắc phục sự cố, v.v.

Hướng tới tương lai, tôi dự đoán sẽ xuất hiện những cách xây dựng phần mềm ở mức trừu tượng cao hơn nữa (“vibe designing” thông qua giao diện đồ họa GUI và đầu vào bậc cao), giảm dần sự phụ thuộc vào các thư viện phổ thông khi AI có thể tự sinh mã tùy biến theo nhu cầu, và thậm chí là phần mềm tự tiến hóa dựa trên các vòng phản hồi AI. Trong tương lai đó, thành công của phần mềm sẽ phụ thuộc rất lớn vào sức sáng tạo của con người, sự nhạy bén về phân phối sản phẩm và khả năng tận dụng hiệu ứng mạng lưới, bởi rào cản về công sức viết mã thuần túy sẽ trở nên cực kỳ thấp. Những mô hình trải nghiệm người dùng mới cũng có thể ra đời nhờ sự hiện diện khắp nơi của AI — từ giao diện hội thoại cho tới giao diện thích ứng (*adaptive UI*) và xa hơn nữa.

Xuyên suốt tất cả những điều này, một chủ đề nổi bật lên: sự hợp nhất giữa thế mạnh của con người và AI. Không bên nào đứng một mình mà mạnh bằng cả hai kết hợp. AI mang lại tốc độ, bề rộng tri thức và khả năng thực thi không biết mệt mỏi. Con người mang lại định hướng, chiều sâu thấu hiểu và các giá trị cốt lõi. Quy trình làm việc tối ưu của tương lai là một mối quan hệ cộng sinh — hãy hình dung như việc ghép đôi một nghệ nhân bậc thầy với một người học việc siêu năng lực có thể lập tức lấy ra bất kỳ công cụ hay tài liệu tham chiếu nào. Chuyên môn của người nghệ nhân vẫn là yếu tố quyết định để tạo nên một tác phẩm thực sự xuất sắc.

Gửi tới các lập trình viên đang đọc cuốn sách này: đã đến lúc đón nhận những công cụ và mô hình mới ấy. Cuốn sách sẽ khích lệ bạn thử nghiệm một trợ lý lập trình AI trong dự án tiếp theo, rèn luyện cách chia nhỏ bài toán để AI giải quyết từng phần, và trau dồi kỹ năng viết *câu lệnh (prompt)* cũng như chọn lọc kết quả. Nhưng đồng thời, sách cũng thôi thúc bạn đầu tư mạnh mẽ hơn vào những gì làm nên giá trị độc nhất của bản thân — khả năng thiết kế hệ thống, thấu cảm với người dùng và đưa ra những phán đoán gắn phần mềm với thực tế.

## Quy ước trình bày trong sách

Các quy ước trình bày sau đây được sử dụng trong cuốn sách này:

*Chữ in nghiêng (Italic)*
: Biểu thị các thuật ngữ mới, đường dẫn URL, địa chỉ email, tên tệp và phần mở rộng tệp.

`Chữ đơn cách (Constant width)`
: Dùng cho các đoạn mã chương trình, cũng như trong đoạn văn để chỉ các thành phần chương trình như tên biến, tên hàm, cơ sở dữ liệu, kiểu dữ liệu, biến môi trường, câu lệnh và từ khóa.

> **Lưu ý:** Ký hiệu này biểu thị một ghi chú chung.

> **Cảnh báo:** Ký hiệu này biểu thị một lời cảnh báo hoặc lưu ý thận trọng.

## O’Reilly Online Learning

Trong hơn 40 năm qua, O’Reilly Media đã cung cấp các chương trình đào tạo công nghệ và kinh doanh, kiến thức cùng những góc nhìn chuyên sâu giúp các doanh nghiệp thành công.

Mạng lưới chuyên gia và nhà đổi mới độc đáo của chúng tôi chia sẻ tri thức và kinh nghiệm thông qua sách, bài viết và nền tảng học tập trực tuyến. Nền tảng học trực tuyến của O’Reilly mang đến quyền truy cập theo nhu cầu vào các khóa đào tạo trực tiếp, lộ trình học tập chuyên sâu, môi trường lập trình tương tác cùng kho tài liệu văn bản và video đồ sộ từ O’Reilly và hơn 200 nhà xuất bản khác. Để biết thêm thông tin, hãy truy cập https://oreilly.com.

## Thông tin liên hệ

Vui lòng gửi nhận xét và câu hỏi về cuốn sách này tới nhà xuất bản:

O’Reilly Media, Inc.
141 Stony Circle, Suite 195
Santa Rosa, CA 95401
800-889-8969 (tại Hoa Kỳ hoặc Canada)
707-827-7019 (quốc tế hoặc nội hạt)
707-829-0104 (fax)
support@oreilly.com
https://oreilly.com/about/contact.html

Chúng tôi có trang web riêng cho cuốn sách này, nơi cập nhật danh sách đính chính (*errata*) và mọi thông tin bổ sung. Bạn có thể truy cập trang này tại https://oreil.ly/BeyondVibeCoding.

Để xem tin tức và thông tin về sách cũng như các khóa học của chúng tôi, hãy truy cập https://oreilly.com.

Theo dõi chúng tôi trên LinkedIn: https://linkedin.com/company/oreilly-media.

Xem các video của chúng tôi trên YouTube: https://youtube.com/oreillymedia.
