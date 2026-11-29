# Chương 4. Vượt qua ngưỡng 70%: Tối đa hóa đóng góp của con người

Bạn đã thấy các trợ lý lập trình AI như Cursor, Cline, Copilot và Windsurf thay đổi cách xây dựng phần mềm như thế nào khi gánh vác phần lớn công việc lặp đi lặp lại nhàm chán và *mã khung lặp lại (boilerplate code)* — khoảng 70%.[^1] Thế còn “30%” cuối cùng của công việc, phần tạo nên ranh giới giữa một giải pháp thử nghiệm sơ sài và một hệ thống sẵn sàng chạy trên môi trường sản xuất (*production*) thì sao? Khoảng trống đó bao gồm những phần hóc búa nhất: thấu hiểu các yêu cầu phức tạp, thiết kế kiến trúc cho những hệ thống dễ bảo trì, xử lý các trường hợp biên (*edge case*) và đảm bảo tính đúng đắn của mã nguồn. Nói cách khác, dù AI có thể sinh ra mã nguồn, nó thường chật vật với *công việc kỹ nghệ phần mềm* thực thụ.

Tim O’Reilly, khi chiêm nghiệm về hàng thập kỷ chuyển dịch công nghệ, nhắc nhở chúng ta rằng mỗi bước nhảy vọt về tự động hóa đều làm thay đổi *cách* chúng ta lập trình, chứ không làm thay đổi *lý do* vì sao ta cần những lập trình viên lành nghề. Chúng ta không đối mặt với dấu chấm hết của ngành lập trình, mà đúng hơn là “dấu chấm hết của lối lập trình như ta vẫn biết ngày nay” — nghĩa là vai trò của lập trình viên đang tiến hóa chứ không biến mất. Thách thức đối với các kỹ sư hiện đại là tận dụng AI ở những gì nó làm tốt nhất (70% đầu tiên), đồng thời dồn sức rèn giũa những kỹ năng bền vững và năng lực thấu suốt cần thiết cho 30% còn lại.

Chương này đi sâu vào góc nhìn của các chuyên gia nhằm nhận diện những kỹ năng nào của con người vẫn giữ vai trò then chốt. Chúng ta sẽ khám phá xem các lập trình viên trung cấp và cao cấp nên tiếp tục phát huy điều gì, còn các lập trình viên mới vào nghề phải đầu tư vào đâu để phát triển vững vàng song hành cùng AI. Mục tiêu của chương này là mang đến cho bạn những chỉ dẫn thực tế để tối đa hóa giá trị của 30% không thể thay thế đó, với các bài học hành động cụ thể cho kỹ sư ở mọi cấp bậc.

## Kỹ sư cao cấp và lập trình viên giàu kinh nghiệm: Tận dụng kinh nghiệm cùng AI

Nếu bạn là một kỹ sư cao cấp (*senior engineer*), hãy xem sự xuất hiện của các công cụ lập trình AI là cơ hội để khuếch đại tầm ảnh hưởng của bản thân — miễn là bạn vận dụng kinh nghiệm của mình đúng cách. Các lập trình viên giàu kinh nghiệm thường sở hữu kiến thức chuyên sâu về lĩnh vực nghiệp vụ, trực giác nhạy bén về những chỗ có thể phát sinh sự cố và khả năng đưa ra các quyết định kỹ thuật ở tầm cao. Những thế mạnh ấy chính là phần 30% mà AI không thể tự mình gánh vác. Phần này sẽ xem xét cách những lập trình viên dày dạn kinh nghiệm tối đa hóa giá trị của mình.

### Đóng vai trò Kiến trúc sư và Tổng biên tập

Hãy để AI xử lý bản nháp mã nguồn đầu tiên, còn bạn tập trung vào việc thiết kế kiến trúc giải pháp rồi tinh chỉnh lại đầu ra của AI. Steve Yegge viết rằng tại nhiều tổ chức, chúng ta có thể chứng kiến sự dịch chuyển sang mô hình nơi đội ngũ “chỉ cần các cộng sự cấp cao” — những người “(a) mô tả các tác vụ cần thực hiện; tức là tạo ra các *câu lệnh (prompt)*, và (b) rà soát kết quả tạo ra để đảm bảo độ chính xác và tính đúng đắn.” Hãy đón nhận mô hình đó. Với tư cách một lập trình viên cao cấp, bạn có thể chuyển hóa các yêu cầu phức tạp thành những prompt hoặc bản đặc tả hiệu quả cho trợ lý AI, rồi dùng con mắt phản biện của mình để thẩm định từng dòng mã được sinh ra. Về thực chất, bạn đang lập trình cặp (*pair programming*) cùng AI — nó là người gõ phím siêu tốc, còn bạn là bộ não.

Hãy duy trì tiêu chuẩn khắt khe trong quá trình rà soát mã nguồn (*code review*): đảm bảo mã đáp ứng các chuẩn mực của tổ chức về chất lượng, bảo mật và hiệu năng. Khi đóng vai trò kiến trúc sư và tổng biên tập, bạn sẽ ngăn không cho “gánh nặng rà soát cao” làm mình kiệt sức. (Một lưu ý thận trọng: nếu nhân sự mới vào nghề chỉ đơn thuần ném nguyên xi đầu ra thô của AI sang cho bạn, hãy kiên quyết chấn chỉnh — thiết lập quy trình yêu cầu họ tự xác minh phần mã do AI sinh ra trước, để bạn không trở thành tấm lưới an toàn duy nhất.)

### Dùng AI như hệ số nhân sức mạnh cho các dự án lớn

Các kỹ sư cao cấp thường dẫn dắt những dự án quy mô lớn hoặc giải quyết các đợt tái cấu trúc mã nguồn (*refactoring*) hóc búa mà lập trình viên mới khó lòng tự mình đảm đương. AI có thể tăng tốc mạnh mẽ những nỗ lực này bằng cách gánh vác hàng loạt thay đổi mang tính cơ học hoặc thăm dò các phương án thay thế dưới sự chỉ đạo của bạn. Yegge đã giới thiệu thuật ngữ *lập trình hướng hội thoại (chat-oriented programming – CHOP)* cho phong cách làm việc này — “lập trình thông qua việc tinh chỉnh prompt theo vòng lặp,” với AI đóng vai cộng sự.

Hãy tận dụng CHOP để mạnh dạn hơn với những mục tiêu bạn theo đuổi. Sự hỗ trợ của AI giúp hạ thấp ngưỡng chi phí để quyết định xem một dự án có đáng đầu tư thời gian hay không, bởi những việc từng mất nhiều ngày giờ đây có thể hoàn thành trong vài giờ. Nhờ vậy, các lập trình viên cao cấp có thể bắt tay vào những dự án kiểu “Giá mà có cái này thì hay biết mấy…?” vốn trước đây luôn có vẻ hơi ngoài tầm với. Chìa khóa là vẫn giữ vững vai trò bộ não dẫn đường: bạn quyết định nên theo đuổi công cụ hay hướng tiếp cận nào, và bạn tích hợp các mảnh ghép thành một tổng thể mạch lạc. Kinh nghiệm giúp bạn sàng lọc các gợi ý của AI — chấp nhận những gì phù hợp và loại bỏ những gì không đạt yêu cầu.

### Hướng dẫn đàn em và thiết lập chuẩn mực

Một vai trò thiết yếu khác của kỹ sư cao cấp là dìu dắt các thành viên ít kinh nghiệm hơn về cách sử dụng AI hiệu quả cũng như những thực hành tốt trường tồn theo thời gian. Rất có thể bạn sở hữu vốn hiểu biết đắt giá về những cái bẫy mà người mới thường không nhìn ra, chẳng hạn rò rỉ bộ nhớ (*memory leak*), lỗi lệch một đơn vị (*off-by-one error*) và các rủi ro trong *xử lý đồng thời (concurrency)*. Khi lập trình viên mới giờ đây có khả năng sinh mã qua AI, việc dạy họ cách tự rà soát và kiểm thử đoạn mã đó trở nên vô cùng quan trọng.

Hãy làm gương bằng cách minh họa quy trình kiểm thử kỹ lưỡng các đoạn mã do AI đóng góp, đồng thời nuôi dưỡng văn hóa biết đặt câu hỏi và xác minh đầu ra từ máy móc. Một số tổ chức (thậm chí cả các hãng luật) đã ban hành quy định rằng nếu ai đó dùng AI để tạo mã nguồn hoặc văn bản, họ phải công khai việc đó và tự mình xác minh kết quả — chứ không được mặc nhiên cho rằng đồng nghiệp cấp cao hơn sẽ bắt lỗi hộ. Là một kỹ sư cao cấp, hãy cổ vũ những chuẩn mực như vậy trong nhóm của bạn: AI luôn được chào đón, nhưng sự cẩn trọng là bắt buộc. Bằng cách hướng dẫn đàn em theo lối đó, bạn vừa san sẻ bớt gánh nặng giám sát, vừa giúp họ trưởng thành nhanh hơn để nắm bắt trọn vẹn bộ kỹ năng 30% kia.

### Tiếp tục trau dồi hiểu biết sâu về lĩnh vực và tầm nhìn xa

Kinh nghiệm dày dặn và sự am hiểu bối cảnh của bạn trở nên quan trọng hơn bao giờ hết. Các lập trình viên cao cấp thường nắm giữ tri thức lịch sử về lý do vì sao mọi thứ trong công ty được xây dựng theo một cách nhất định, hay một ngành nghề vận hành ra sao. Sự thông thạo lĩnh vực (*domain mastery*) này giúp bạn phát hiện những bước đi chệch hướng của AI mà người mới khó lòng nhận ra. Hãy tiếp tục đầu tư tìm hiểu sâu sắc miền bài toán của mình. Điều đó có thể đồng nghĩa với việc bám sát nhu cầu kinh doanh, phản hồi người dùng hoặc các quy định pháp lý mới tác động tới phần mềm. AI sẽ không tự động lồng ghép những yếu tố ấy trừ khi bạn nói rõ cho nó biết. Khi kết hợp sự thấu suốt về lĩnh vực của bạn với tốc độ của AI, bạn sẽ đạt được kết quả tối ưu nhất.

Ngoài ra, hãy dùng tầm nhìn xa của bạn để lái AI đi đúng hướng. Chẳng hạn, nếu bạn biết một giải pháp chắp vá nhanh gọn sẽ gây ra nỗi đau bảo trì về sau, bạn có thể chỉ thị cho AI triển khai một giải pháp bền vững hơn. Hãy tin vào trực giác mà bạn đã tôi luyện qua nhiều năm — nếu một đoạn mã trông có vẻ “lấn cấn” hoặc quá tốt đến mức khó tin, hãy đào sâu kiểm tra. Mười lần thì đến chín lần trực giác của bạn đã phát hiện ra điều gì đó mà AI bỏ sót. Khả năng lường trước các hệ quả cấp hai và cấp ba của mã nguồn là dấu ấn của một kỹ sư cao cấp; đừng để sự tiện lợi của AI làm cùn mòn thói quen ấy. Thay vào đó, hãy áp dụng nó lên mọi thứ mà AI tạo ra.

### Mài giũa kỹ năng mềm và năng lực lãnh đạo

Khi AI gánh bớt một phần việc viết mã, các lập trình viên cao cấp có thể dành nhiều tâm sức hơn cho khía cạnh con người của nghề kỹ sư: giao tiếp với các bên liên quan, chủ trì các buổi họp thiết kế và đưa ra những quyết định cân nhắc sắc bén nhằm gắn kết công nghệ với chiến lược kinh doanh. Tim O’Reilly và nhiều chuyên gia khác nhận định rằng khi việc viết mã máy móc trở nên dễ dàng hơn, giá trị sẽ dịch chuyển sang việc quyết định *nên xây dựng cái gì* và *làm thế nào để điều phối các hệ thống phức tạp*. Kỹ sư cao cấp thường chính là những người điều phối và bao quát bức tranh toàn cảnh.

Hãy chủ động bước vào vai trò đó. Xung phong viết lộ trình kiến trúc, đánh giá xem nên áp dụng công cụ nào (AI hay phi AI), hoặc xây dựng bộ quy chuẩn lập trình với AI cho tổ chức của bạn. Đây là những nhiệm vụ AI không thể làm thay — chúng đòi hỏi kinh nghiệm, óc phán đoán của con người và thường xuyên cần sự đồng thuận liên nhóm. Bằng cách nâng cao hiện diện lãnh đạo của mình, bạn đảm bảo rằng bản thân không chỉ là một cỗ máy sinh mã (vốn có thể bị thay thế bởi công cụ khác), mà là một thủ lĩnh kỹ thuật không thể thiếu đang dẫn dắt cả đội ngũ.

Nói ngắn gọn, hãy tiếp tục làm những gì các lập trình viên lão luyện làm tốt nhất: nhìn thấy cả khu rừng thay vì chỉ nhìn từng cái cây. AI sẽ giúp bạn đốn được nhiều cây hơn hẳn, nhưng vẫn phải có người quyết định nên đốn cây nào và dựng nên một ngôi nhà vững chãi từ số gỗ đó ra sao. Óc phán đoán, tư duy chiến lược và vai trò cố vấn của bạn giờ đây thậm chí còn mang tính sống còn hơn trước. Một lập trình viên cao cấp biết khai thác AI hiệu quả có thể đạt năng suất vượt trội hẳn so với người không dùng — nhưng những người thực sự xuất chúng sẽ là những người biết áp dụng thế mạnh con người để khuếch đại đầu ra của AI, chứ không đơn thuần thả mặc cho nó chạy tự do. Như một người dùng Reddit từng nhận xét: “AI là một hệ số nhân sức mạnh trong lập trình” giúp “gia tăng đáng kể năng suất của các lập trình viên cao cấp.” Hiệu ứng khuếch đại là có thật, nhưng thứ đang được nhân lên chính là *chuyên môn của bạn*. Hãy giữ cho chuyên môn ấy luôn sắc bén và đặt nó ở trung tâm của quy trình phát triển.

## Kỹ sư trung cấp: Thích nghi và chuyên môn hóa

Các kỹ sư trung cấp (*midlevel engineer*) có lẽ là nhóm đối mặt với áp lực phải chuyển mình rõ rệt nhất. Nhiều tác vụ vốn trước đây chiếm trọn thời gian của bạn — triển khai tính năng, viết kiểm thử, gỡ lỗi các sự cố thông thường — đang ngày càng dễ tự động hóa. Điều này không có nghĩa là bạn trở nên lỗi thời; nó có nghĩa là bạn cần *nâng tầm*. Trọng tâm đang dịch chuyển từ việc viết mã thuần túy sang xây dựng tri thức chuyên sâu hơn, như các mục dưới đây sẽ phân tích.

### Học cách quản lý tích hợp hệ thống và ranh giới giữa các thành phần

Khi các hệ thống trở nên phức tạp hơn, việc thấu hiểu và quản lý ranh giới giữa các thành phần trở thành yếu tố tối quan trọng. Điều này bao gồm thiết kế API, lược đồ sự kiện (*event schema*) và mô hình dữ liệu (*data model*) — tất cả đều đòi hỏi sự cân nhắc kỹ lưỡng về yêu cầu nghiệp vụ và khả năng linh hoạt trong tương lai. Hãy đào sâu nền tảng khoa học máy tính của bạn, bao gồm việc trang bị hiểu biết nâng cao về các mảng kiến thức như:

- Cấu trúc dữ liệu và giải thuật
- Nguyên lý hệ thống phân tán
- Cấu trúc nội tại của cơ sở dữ liệu và tối ưu hóa truy vấn
- Giao thức mạng và bảo mật

Những kiến thức này giúp bạn hiểu rõ hệ quả của mã nguồn do AI sinh ra và đưa ra những quyết định kiến trúc sáng suốt hơn.

Hãy học cách xử lý các trường hợp biên và sự mơ hồ nữa. Phần mềm trong thế giới thực đầy rẫy những kịch bản oái oăm và các yêu cầu liên tục thay đổi. Theo mặc định, AI có xu hướng giải quyết trường hợp tổng quát. Trách nhiệm của lập trình viên là đặt câu hỏi “Điều gì xảy ra nếu…?” và dò tìm những điểm yếu tiềm ẩn. Kỹ năng bền vững ở đây là tư duy phản biện và tầm nhìn lường trước — liệt kê các trường hợp biên, dự liệu các tình huống lỗi và xử lý chúng ngay trong mã nguồn hoặc thiết kế. Điều này có thể bao gồm việc nghĩ tới đầu vào rỗng (`null`), sự cố gián đoạn mạng, hành động bất thường của người dùng hoặc việc tích hợp với các hệ thống khác.

### Xây dựng chuyên môn theo lĩnh vực

Việc thấu hiểu bối cảnh kinh doanh hoặc môi trường sử dụng của người dùng sẽ làm lộ diện những trường hợp biên mà một AI tổng quát đơn giản là không hề hay biết. Các kỹ sư giàu kinh nghiệm luôn có thói quen xem xét những kịch bản này. Hãy rèn luyện việc kiểm tra ranh giới một cách có hệ thống và chất vấn mọi giả định. Chuyên sâu vào các lĩnh vực phức tạp nơi sự thấu hiểu của con người vẫn giữ vai trò tối quan trọng. Các lĩnh vực chuyên biệt phổ biến bao gồm:

- Hệ thống tài chính với các yêu cầu khắt khe về tuân thủ pháp lý
- Hệ thống y tế với các mối quan ngại về quyền riêng tư
- Hệ thống thời gian thực với các đòi hỏi nghiêm ngặt về hiệu năng
- Hạ tầng học máy (*machine learning infrastructure*)

Các lĩnh vực đặc thù trong kỹ nghệ phần mềm bao gồm phát triển *frontend* và *backend*, phát triển ứng dụng di động, DevOps và kỹ nghệ bảo mật, cùng nhiều mảng khác. Chuyên môn theo lĩnh vực mang lại thứ ngữ cảnh mà các công cụ AI hiện tại còn thiếu, đồng thời giúp bạn đưa ra quyết định chính xác hơn về việc nên áp dụng chúng ở đâu và như thế nào.

### Làm chủ tối ưu hóa hiệu năng và DevOps

Dù các *mô hình ngôn ngữ lớn (LLM)* có thể gợi ý những bước tối ưu cơ bản, việc xác định và giải quyết các vấn đề hiệu năng trên toàn hệ thống đòi hỏi sự am hiểu sâu sắc về toàn bộ ngăn xếp công nghệ (*stack*), từ các mẫu truy vấn cơ sở dữ liệu đến chiến lược kết xuất giao diện (*rendering*) ở frontend. Việc nắm vững cách hệ thống vận hành trên môi trường production ngày càng trở nên giá trị khi khâu sinh mã được tự động hóa nhiều hơn. Hãy tập trung vào các mảng như sau:

- Giám sát và khả năng quan sát hệ thống (*monitoring and observability*)
- Phân tích hồ sơ hiệu năng và tối ưu hóa (*performance profiling and optimization*)
- Thực hành bảo mật và tuân thủ quy chuẩn
- Quản lý và tối ưu hóa chi phí

### Tập trung vào rà soát mã nguồn và đảm bảo chất lượng

Khi AI viết ra hàng loạt mã nguồn, khả năng rà soát và kiểm thử mã một cách chặt chẽ trở nên tối quan trọng hơn bao giờ hết. “Mọi người đều sẽ phải nghiêm túc hơn rất nhiều với việc kiểm thử và rà soát mã nguồn,” Yegge nhấn mạnh. Hãy đối xử với mã do AI sinh ra giống như đầu ra của một lập trình viên mới vào nghề: bạn chính là người rà soát mã chịu trách nhiệm phát hiện lỗi logic, lỗ hổng bảo mật hay những đoạn triển khai cẩu thả. Điều này đồng nghĩa với việc củng cố kỹ năng *kiểm thử đơn vị (unit testing)*, *kiểm thử tích hợp (integration testing)* và gỡ lỗi (*debugging*). Viết kiểm thử tốt là một kỹ năng bền vững buộc bạn phải hiểu rõ bản đặc tả và xác minh tính đúng đắn. Khôn ngoan nhất là mặc định rằng chưa có gì chạy đúng cho đến khi được chứng minh ngược lại.

AI thường cho ra đoạn mã chạy được nhưng chưa tối ưu cho đến khi bạn dẫn dắt nó qua nhiều vòng cải tiến lặp lại. Có nhiều nguyên nhân dẫn đến điều này, bao gồm việc dữ liệu huấn luyện của các mô hình sinh mã không phản ánh đầy đủ trọn vẹn mọi thực hành tốt nhất. Hãy nuôi dưỡng tư duy kiểm thử: xác minh mọi nhánh logic trọng yếu, sử dụng *công cụ phân tích tĩnh (static analysis)* hoặc *trình kiểm tra mã nguồn (linter)*, và đừng ngần ngại viết lại đoạn mã AI đưa cho nếu nó không đạt chuẩn chất lượng của bạn. Ngay cả khi bạn áp dụng mẫu hình “AI làm người xác thực” (*AI as validator*) đã bàn ở chương trước, đảm bảo chất lượng không phải mảng có thể khoán trắng cho AI — đó chính là nơi sự cẩn trọng của con người tỏa sáng.

Khi phần mềm vận hành không như kỳ vọng, bạn cần năng lực giải quyết vấn đề thực thụ để chẩn đoán và sửa chữa. AI có thể hỗ trợ gỡ lỗi (chẳng hạn bằng cách gợi ý các nguyên nhân khả dĩ), nhưng nó thiếu sự thấu hiểu thực sự về bối cảnh cụ thể nơi ứng dụng của bạn đang chạy. Người kiểm thử con người sở hữu kiến thức chuyên biệt về lĩnh vực và sự thấu hiểu kỳ vọng của người dùng — điều mà AI hiện nay chưa có. Sự nhạy bén này có ý nghĩa sống còn khi đánh giá mức độ liên quan và tác động của các sự cố tiềm ẩn. Việc chẩn đoán những lỗi phức tạp thường đòi hỏi tư duy giải quyết vấn đề sáng tạo và khả năng cân nhắc hàng loạt yếu tố đa chiều — những kỹ năng mang bản chất con người sâu sắc. Và việc đánh giá các hệ lụy đạo đức trong hành vi phần mềm, như tính công bằng hay khả năng tiếp cận (*accessibility*), cũng đòi hỏi sự nhạy cảm và óc phán đoán của con người.

Khả năng suy luận xuyên suốt một lỗi phức tạp — tái hiện lỗi, khoanh vùng nguyên nhân, thấu hiểu các hệ thống nền tảng (hệ điều hành, cơ sở dữ liệu, thư viện) — là một kỹ năng kỹ thuật vượt thời gian. Điều này thường đòi hỏi nền tảng vững chắc về các nguyên lý cốt lõi (cách bộ nhớ và trạng thái vận hành, xử lý đồng thời, v.v.) mà lập trình viên mới phải rèn luyện qua thực hành. Hãy dùng AI như một người trợ giúp (nó có thể giải thích thông báo lỗi hoặc gợi ý cách sửa), nhưng đừng ỷ lại vào nó một cách thiếu suy nghĩ. Kỹ năng xử lý sự cố bài bản và áp dụng tư duy nguyên lý gốc (*first principles*) khi gỡ lỗi chính là thứ tách biệt các lập trình viên xuất sắc khỏi phần còn lại. Đây đồng thời cũng là một vòng phản hồi tích cực: việc gỡ lỗi cho mã nguồn do AI viết sẽ dạy bạn cách đặt prompt tốt hơn vào lần sau hoặc tránh những mẫu mã nguồn nhất định.

### Học tư duy hệ thống

Các dự án phần mềm không chỉ là những tác vụ viết mã rời rạc; chúng tồn tại trong một bối cảnh rộng lớn hơn gồm nhu cầu người dùng, tiến độ dự án, mã nguồn kế thừa (*legacy code*) và quy trình đội ngũ. AI không có cảm nhận bẩm sinh về bức tranh lớn, chẳng hạn như lịch sử dự án của bạn hay lý do đằng sau những quyết định nhất định (trừ phi bạn nạp tường minh toàn bộ thông tin đó vào prompt — điều thường bất khả thi trên thực tế). Con người cần nắm giữ bối cảnh ấy. Kỹ năng bền vững ở đây là *tư duy hệ thống* — thấu hiểu cách một thay đổi ở phần này của hệ thống có thể tác động đến phần khác, cách phần mềm phục vụ mục tiêu kinh doanh và cách mọi mảnh ghép chuyển động kết nối với nhau.[^2]

Góc nhìn toàn diện này cho phép bạn sử dụng đầu ra của AI một cách phù hợp. Ví dụ, nếu AI gợi ý một đường tắt khéo léo nhưng lại mâu thuẫn với một quy định pháp lý hoặc quy ước của công ty, bạn sẽ phát hiện ra ngay vì bạn nắm rõ bối cảnh. Hãy tập thói quen tìm hiểu bối cảnh xuất phát của các dự án và đọc các tài liệu thiết kế (*design doc*), nhờ đó bạn rèn luyện được óc phán đoán về những gì phù hợp và những gì không.

### Luôn thích nghi — và không ngừng học hỏi

Cuối cùng là một siêu kỹ năng (*metaskill*): khả năng học công cụ mới và thích nghi với sự thay đổi. Lĩnh vực phát triển phần mềm có sự hỗ trợ của AI đang tiến hóa với tốc độ chóng mặt. Những kỹ sư giữ tâm thế cởi mở và học cách vận dụng hiệu quả các tính năng AI mới sẽ luôn đi trước đón đầu — Tim O’Reilly gợi ý rằng những lập trình viên “ham học hỏi các kỹ năng mới” sẽ gặt hái được mức tăng năng suất lớn nhất từ AI. Hãy đầu tư học sâu các kiến thức nền tảng và duy trì sự tò mò với những kỹ thuật mới. Sự kết hợp này giúp bạn khai thác AI như một công cụ mà không bị lệ thuộc vào nó. Đó là một nghệ thuật giữ cân bằng: dùng AI để tăng tốc quá trình trưởng thành của bản thân, nhưng thỉnh thoảng cũng hãy luyện tập khi không có AI để đảm bảo bạn không bỏ qua việc rèn luyện cốt lõi (một số lập trình viên định kỳ thực hiện “cai AI” — *AI detox* — để giữ kỹ năng viết mã tay luôn sắc bén). Nói ngắn gọn, hãy trở thành người kỹ sư không ngừng học hỏi — đó là kỹ năng bảo chứng cho sự nghiệp trong bất kỳ thời đại nào.

### Thành thạo giao tiếp liên chức năng

Khả năng chuyển dịch qua lại giữa yêu cầu nghiệp vụ và giải pháp kỹ thuật trở nên giá trị hơn khi thời gian triển khai mã nguồn rút ngắn lại. Những kỹ sư có thể giao tiếp hiệu quả với quản lý sản phẩm (*product manager*), nhà thiết kế (*designer*) và các bên liên quan khác sẽ ngày càng được trọng dụng. Các mảng cần tập trung rèn luyện ở đây bao gồm:

- Thu thập và phân tích yêu cầu
- Viết tài liệu kỹ thuật và hướng dẫn sử dụng
- Lập kế hoạch dự án và ước lượng khối lượng công việc
- Dẫn dắt đội ngũ và cố vấn chuyên môn

### Học thiết kế hệ thống và kiến trúc

Thay vì tốn nhiều ngày tự tay triển khai một tính năng mới, kỹ sư trung cấp có thể dành quỹ thời gian đó để thiết kế những hệ thống vững chãi, đủ sức xử lý êm đẹp bài toán mở rộng quy mô và các kịch bản lỗi. Việc này đòi hỏi sự thấu hiểu sâu sắc về nguyên lý hệ thống phân tán, cấu trúc nội tại của cơ sở dữ liệu và hạ tầng đám mây — những lĩnh vực mà hiện tại LLM chỉ mang lại giá trị hạn chế. Hãy thực hành thiết kế các hệ thống giải quyết những bài toán thực tế ở quy mô lớn. Những kỹ năng này giữ nguyên giá trị bất kể mã nguồn được tạo ra bằng cách nào, bởi chúng đòi hỏi phải thấu hiểu yêu cầu nghiệp vụ và các sự đánh đổi kỹ thuật (*engineering trade-off*).

Việc thiết kế một hệ thống mạch lạc đòi hỏi phải hiểu rõ các sự đánh đổi, ràng buộc và “bức tranh lớn” vượt ra ngoài việc viết vài hàm đơn lẻ. AI có thể sinh mã nhưng sẽ không tự động chọn ra kiến trúc tối ưu cho một bài toán phức tạp. Thiết kế tổng thể — cách các thành phần tương tác, cách dữ liệu luân chuyển, cách đảm bảo *khả năng mở rộng (scalability)* và bảo mật — thuộc về phần 30% đòi hỏi tầm nhìn sâu sắc của con người; điều này bao gồm các khía cạnh sau:

- Các chiến lược *cân bằng tải (load balancing)* và *bộ nhớ đệm (caching)*
- *Phân vùng dữ liệu (data partitioning)* và *nhân bản dữ liệu (replication)*
- Các kịch bản lỗi (*failure mode*) và quy trình khôi phục
- Tối ưu hóa chi phí và quản lý tài nguyên

Các lập trình viên cao cấp từ lâu đã tôi luyện kỹ năng này, còn các lập trình viên trung cấp và mới vào nghề nên chủ động bồi đắp nó. Hãy tư duy theo các mẫu thiết kế (*pattern*) và nguyên lý (như phân tách mối quan tâm — *separation of concerns* — và tính mô-đun) — chúng giúp định hướng một giải pháp do AI sinh ra theo hướng dễ bảo trì. Hãy nhớ rằng một kiến trúc vững chắc không tự nhiên mà thành; nó cần bàn tay giàu kinh nghiệm của con người giữ vững tay lái.

### Hãy sử dụng AI!

Hãy nhớ rằng AI cần trở thành một phần gắn bó chặt chẽ trong quy trình làm việc của bạn — chứ không phải thứ để bài xích. Những cách thiết thực để đưa AI vào công việc hằng ngày bao gồm:

- Dựng *giàn giáo dự án (scaffolding)* cho các cấu trúc mã ban đầu
- Tạo nhanh *bản mẫu (prototype)* và *bản thử nghiệm ý tưởng (proof of concept)*
- Lập trình cặp để gỡ lỗi và giải quyết vấn đề nhanh hơn
- Gợi ý các phương án tối ưu hóa và hướng tiếp cận thay thế
- Xử lý các mẫu mã nguồn lặp đi lặp lại trong lúc bạn tập trung vào các quyết định kiến trúc và thiết kế

### Dấn thân vào thiết kế UI và UX

Đang nổi lên một luồng quan điểm cho rằng các kỹ sư phần mềm trung cấp nên “bỏ nghề đi là vừa” — rằng kỹ năng kỹ thuật thuần túy sẽ trở nên lỗi thời khi AI xử lý hết các chi tiết triển khai. Dù kết luận ấy bị thổi phồng quá mức, cuộc thảo luận về tầm quan trọng của các kỹ năng vượt ra ngoài kỹ nghệ thuần túy (như thiết kế) vẫn rất đáng suy ngẫm. Trong một cuộc trao đổi tiêu biểu trên X vào tháng 12 năm 2024, `@fchollet` viết:

> Chúng ta sẽ sớm bước vào một thế giới nơi bạn có thể biến năng lực tính toán lúc suy luận (*test-time compute*) thành năng lực chuyên môn — lần đầu tiên trong lịch sử phần mềm, chi phí biên (*marginal cost*) sẽ trở nên mang tính quyết định.

Và `@garrytan` đã phản hồi:

> UX, thiết kế, và sự tận tâm thực sự với nghề thủ công sẽ bước lên vị trí trung tâm trong thời khắc tiếp theo này. Hãy thực sự tạo ra thứ mà mọi người muốn dùng. Phần mềm và việc viết mã sẽ không còn là nút thắt cổ chai nữa. Chính khả năng trở thành một người đa tài (*polymath*), sắc sảo và hiệu quả trên nhiều lĩnh vực cùng lúc mới là điều kiến tạo nên phần mềm vĩ đại.

Việc tạo ra một phần mềm thành công từ trước đến nay luôn đòi hỏi nhiều hơn là chỉ khả năng viết mã. Điều đang thay đổi không phải là cái chết của ngành kỹ nghệ phần mềm, mà là việc hạ thấp rào cản triển khai thuần túy. Sự dịch chuyển này thực chất khiến óc phán đoán kỹ thuật và tư duy thiết kế trở nên *quan trọng hơn*, chứ không phải kém đi. Hãy thử nghĩ xem điều gì làm nên thành công của những ứng dụng như Figma, Notion hay VSCode. Đó không chỉ là sự xuất sắc về mặt kỹ thuật — mà là sự thấu hiểu sâu sắc về nhu cầu, quy trình làm việc và nỗi đau của người dùng. Sự thấu hiểu này bắt nguồn từ các yếu tố sau:

- Tư duy thiết kế trải nghiệm người dùng (UX)
- Kiến thức chuyên sâu về lĩnh vực
- Sự am hiểu tâm lý và hành vi con người
- Thiết kế hệ thống có cân nhắc đến hiệu năng, độ tin cậy và khả năng mở rộng
- Sự đồng bộ với mô hình kinh doanh

Những kỹ sư giỏi nhất từ trước tới nay luôn không chỉ là những người thợ viết mã. Họ là những người giải quyết vấn đề, thấu hiểu cả các giới hạn kỹ thuật lẫn nhu cầu con người. Khi các công cụ AI giảm bớt lực cản ở khâu triển khai, sự thấu hiểu toàn diện này càng trở nên giá trị hơn.

Tuy nhiên, điều đó không có nghĩa mọi kỹ sư đều phải biến thành một nhà thiết kế UX. Thay vào đó, nó có nghĩa là phát triển năng lực tư duy sản phẩm mạnh mẽ hơn và xây dựng kỹ năng cộng tác tốt hơn với các nhà thiết kế cũng như quản lý sản phẩm. Nó đòi hỏi phải nghĩ nhiều hơn về người dùng, thấu hiểu tâm lý cùng các khuôn mẫu hành vi của họ, và học cách đưa ra các quyết định kỹ thuật phục vụ cho mục tiêu trải nghiệm người dùng. Bạn đang ở ngưỡng đạt được sự tinh tế về mặt kỹ thuật: giờ hãy cân bằng nó bằng sự chú tâm sát sao vào những nhu cầu thực tế của người dùng. Tan viết tiếp trong bài đăng của mình:

> UX, thiết kế, và sự tận tâm thực sự với nghề thủ công sẽ bước lên vị trí trung tâm trong thời khắc tiếp theo này. Hãy thực sự tạo ra thứ mà mọi người muốn dùng. Phần mềm và việc viết mã sẽ không còn là nút thắt cổ chai nữa. Chính khả năng trở thành một người đa tài, sắc sảo và hiệu quả trên nhiều lĩnh vực cùng lúc mới là điều kiến tạo nên phần mềm vĩ đại.

Tương lai thuộc về những kỹ sư biết bắc nhịp cầu nối liền nhu cầu con người với các giải pháp kỹ thuật — cho dù là thông qua việc tự trau dồi nhạy cảm thiết kế tốt hơn hay thông qua việc cộng tác hiệu quả hơn với các nhà thiết kế chuyên trách.

## Lập trình viên mới vào nghề: Phát triển vững vàng song hành cùng AI

Nếu bạn là một lập trình viên mới vào nghề (*junior developer*) hoặc ít kinh nghiệm, hẳn bạn đang mang trong mình cảm giác vừa phấn khích vừa lo âu về AI. Các trợ lý AI có thể viết ra những đoạn mã mà chính bạn chưa biết cách tự viết, mở ra tiềm năng tăng tốc quá trình học hỏi của bạn. Thế nhưng ngoài kia lại xuất hiện đầy rẫy những tiêu đề giật tít về “cái chết của lập trình viên mới vào nghề,” ám chỉ rằng các vị trí lập trình đầu vào đang đứng trước nguy cơ bị xóa sổ.

Trái ngược với những đồn đoán phổ biến, dù AI đang thay đổi đáng kể trải nghiệm giai đoạn đầu sự nghiệp, các lập trình viên mới vào nghề hoàn toàn không trở nên lỗi thời. Bạn cần chủ động phát triển những kỹ năng đảm bảo mình đóng góp được giá trị vượt lên trên những gì AI có thể tuôn ra hàng loạt. Con đường học nghề truyền thống thông qua việc triển khai các ứng dụng CRUD cơ bản và những tính năng đơn giản sẽ thay đổi khi các tác vụ này ngày càng được tự động hóa.

Hãy xét một tác vụ điển hình của lập trình viên mới: triển khai một *điểm cuối API (API endpoint)* mới tuân theo các mẫu có sẵn. Trước đây, việc này có thể mất trọn một ngày viết mã và kiểm thử. Với sự hỗ trợ của AI, thời gian triển khai có thể rút xuống chỉ còn một giờ, nhưng những kỹ năng cốt lõi lúc này trở thành:

- Thấu hiểu kiến trúc hệ thống hiện hữu đủ sâu để đặc tả yêu cầu một cách chính xác
- Rà soát đoạn mã được sinh ra để phát hiện các hệ lụy bảo mật và trường hợp biên
- Đảm bảo phần triển khai duy trì được tính nhất quán với các mẫu thiết kế sẵn có
- Viết các bộ kiểm thử toàn diện nhằm xác minh logic nghiệp vụ

Những kỹ năng này không thể học được chỉ bằng cách làm theo bài hướng dẫn hay đặt prompt cho AI — chúng đòi hỏi trải nghiệm thực tế trên các hệ thống production và sự chỉ dẫn từ các kỹ sư cao cấp.

Sự chuyển biến này mang lại cả thách thức lẫn cơ hội cho những lập trình viên mới bước vào nghề. Tiêu chuẩn đầu vào có thể sẽ cao hơn, đòi hỏi nền tảng kiến thức vững chắc hơn để rà soát và xác thực hiệu quả mã nguồn do AI sinh ra. Tuy nhiên, sự dịch chuyển này cũng đồng nghĩa với việc các kỹ sư mới có thể tiếp cận những bài toán thú vị hơn sớm hơn trong sự nghiệp. Dưới đây là cách đầu tư cho bản thân để làm chủ tốt khoảng trống 30% ấy.

### Học vững kiến thức nền tảng — đừng bỏ qua câu hỏi “Tại sao”

Thật dễ bị cám dỗ bởi việc dựa vào AI cho mọi câu hỏi (“Làm X trong Python thế nào?”) mà chẳng bao giờ thực sự thấm nhuần các khái niệm cốt lõi đằng sau. Hãy cưỡng lại thôi thúc đó. Hãy dùng AI như một người gia sư, chứ không chỉ là một chiếc máy bán câu trả lời tự động. Ví dụ, khi AI đưa cho bạn một đoạn mã, hãy hỏi xem *vì sao* nó lại chọn cách tiếp cận đó, hoặc yêu cầu nó giải thích đoạn mã theo từng dòng. Hãy đảm bảo bạn hiểu rõ các khái niệm như cấu trúc dữ liệu, giải thuật, quản lý bộ nhớ và xử lý đồng thời mà không lúc nào cũng ỷ lại vào AI.

Lý do rất đơn giản: khi đầu ra của AI sai hoặc thiếu sót, bạn cần có mô hình tư duy của riêng mình để nhận ra và sửa chữa nó. Nếu bạn không chủ động nghiền ngẫm vì sao AI lại sinh ra một đoạn mã nào đó, có khi bạn còn học được ít đi, tự kìm hãm đà phát triển của chính mình. Vì vậy, hãy dành thời gian đọc tài liệu chính thức, tự tay viết những chương trình nhỏ từ con số không và củng cố kiến thức lõi. Những nền tảng này mang tính bền vững; chúng sẽ phục vụ bạn ngay cả khi các công cụ xung quanh liên tục đổi thay.

### Thực hành giải quyết vấn đề và gỡ lỗi khi không có lưới an toàn AI

Để xây dựng sự tự tin thực thụ, đôi khi bạn phải tự mình cầm lái. Nhiều lập trình viên ủng hộ việc dành ra một “ngày không AI” (*AI-free day*) hoặc định kỳ giới hạn sự trợ giúp của AI. Điều này đảm bảo bạn vẫn có thể giải quyết bài toán chỉ bằng năng lực tự thân — yếu tố quan trọng để tránh thui chột kỹ năng. Bạn sẽ nhận ra cách làm đó ép mình phải thực sự suy nghĩ thấu đáo logic của vấn đề, và ngược lại giúp bạn sử dụng AI tốt hơn (vì bạn có thể chỉ đạo nó thông minh hơn).

Thêm vào đó, bất cứ khi nào gặp lỗi trong đoạn mã do AI sinh ra, hãy tự mình lao vào gỡ lỗi trước khi nhờ AI sửa giúp. Bạn sẽ học được nhiều hơn hẳn khi tự từng bước chạy trình gỡ lỗi (*debugger*) hoặc chèn các câu lệnh in nhật ký để xem chuyện gì đang trục trặc. Hãy coi các gợi ý của AI như những manh mối, không phải đáp án cuối cùng. Theo thời gian, việc tự mình giải quyết những phần hóc búa cuối cùng của tác vụ sẽ rèn luyện cho bạn đúng những kỹ năng ở vùng mà AI còn yếu — chính là thứ làm nên giá trị của bạn.

### Tập trung vào kiểm thử và xác minh

Là một lập trình viên mới, một trong những thói quen tốt nhất bạn có thể rèn luyện là viết kiểm thử cho mã nguồn của mình. Điều này càng đúng gấp đôi khi bạn dùng AI để sinh mã. Khi nhận được một khối mã từ LLM, đừng mặc định nó đúng — hãy chất vấn nó. Hãy viết kiểm thử đơn vị (hoặc thực hiện kiểm thử thủ công) xem nó có thực sự đáp ứng đầy đủ yêu cầu và các trường hợp biên hay không. Việc này đạt được hai mục đích cùng lúc: nó bắt được lỗi trong đầu ra của AI, và nó rèn cho bạn tư duy về hành vi kỳ vọng trước khi đặt niềm tin vào một đoạn triển khai. Bạn thậm chí có thể nhờ AI hỗ trợ viết kiểm thử, nhưng *chính bạn* phải là người định nghĩa cần kiểm thử những gì.

Lời khuyên của Yegge về việc nghiêm túc với kiểm thử và rà soát mã nguồn áp dụng cho mọi cấp bậc. Nếu bạn xây dựng được uy tín về việc luôn kiểm chứng cẩn thận sản phẩm của mình (dù có AI hỗ trợ hay không), các đồng nghiệp cao cấp sẽ tin tưởng bạn hơn, và bạn sẽ tránh được tình cảnh họ cảm thấy bạn chỉ đang “đẩy” những đoạn mã đáng ngờ sang cho họ gánh. Về mặt thực hành, hãy bắt đầu coi kiểm thử là một phần hữu cơ của quá trình phát triển, chứ không phải việc làm cho có sau cùng. Học cách sử dụng các *framework* kiểm thử, cách thực hiện kiểm thử thăm dò thủ công (*exploratory manual testing*) và cách tái hiện lỗi một cách có hệ thống. Những kỹ năng này không chỉ giúp bạn làm tốt phần việc 30%, mà còn tăng tốc sự thấu hiểu của bạn về cách mã nguồn thực sự vận hành. Hãy nhớ: nếu bạn bắt được một lỗi do AI gây ra, bạn vừa làm được điều mà AI không làm nổi — đó chính là giá trị gia tăng.

### Rèn luyện con mắt nhận diện khả năng bảo trì

Các lập trình viên mới thường chỉ tập trung vào việc “làm cho nó chạy được.” Nhưng trong kỷ nguyên AI, việc có được một phiên bản chạy tạm ở mức cơ bản quá dễ dàng — AI làm được chuyện đó. Phần khó hơn (và là điều bạn nên tập trung) là tạo ra mã nguồn dễ đọc, dễ bảo trì và sạch sẽ. Hãy bắt đầu rèn luyện con mắt thẩm mỹ đối với cấu trúc và phong cách mã nguồn tốt. So sánh đầu ra của AI với các thực hành tốt mà bạn biết; nếu mã của AI lộn xộn hoặc phức tạp quá mức, hãy chủ động tái cấu trúc nó. Chẳng hạn, nếu một LLM đưa cho bạn một hàm dài 50 dòng làm quá nhiều việc cùng lúc, bạn có thể tách nó thành các hàm nhỏ hơn. Nếu tên biến tối nghĩa, hãy đổi tên cho rõ ràng.

Về cơ bản, hãy giả định bạn đang rà soát mã của một đồng nghiệp ngang hàng, và cải thiện mã của AI như thể do đồng nghiệp viết vậy. Thói quen này sẽ giúp bạn thấm nhuần các nguyên lý thiết kế tốt. Theo thời gian, bạn sẽ bắt đầu đặt prompt cho AI theo những cách cho ra mã nguồn sạch sẽ hơn ngay từ đầu (vì bạn biết cách chỉ định rõ phong cách mình muốn). Những người bảo trì phần mềm về sau (thường là vài tháng hoặc vài năm sau đó) sẽ biết ơn bạn, và bạn sẽ chứng minh được rằng mình đang tư duy vượt ra ngoài mục tiêu “chạy là được” — bạn đang tư duy như một kỹ sư thực thụ. Giữ cho hệ thống dễ bảo trì nằm trọn trong phần 30% do con người dẫn dắt, vì thế hãy coi đó là mối quan tâm hàng đầu ngay từ thuở đầu sự nghiệp.

### Phát triển kỹ năng viết prompt và sử dụng công cụ (một cách khôn ngoan)

Không thể phủ nhận rằng *kỹ nghệ chế tác câu lệnh (prompt engineering)* — kỹ năng tương tác hiệu quả với các công cụ AI — rất hữu ích. Là một lập trình viên mới, bạn chắc chắn nên học cách diễn đạt câu hỏi cho AI, cách cung cấp ngữ cảnh phù hợp và cách lặp lại trên các prompt để cải thiện đầu ra (Chương 2 của cuốn sách này là một điểm khởi đầu tốt). Đây là những kỹ năng mới có thể giúp bạn tạo nên sự khác biệt (rất nhiều lập trình viên giàu kinh nghiệm vẫn đang loay hoay tự mày mò mảng này!).

Tuy nhiên, hãy nhớ rằng viết prompt tốt thường phản ánh việc bạn hiểu rõ bài toán đến mức nào. Nếu bạn thấy mình không thể khiến AI làm đúng ý muốn, rất có thể nguyên nhân là bản thân bạn cần làm rõ lại sự hiểu biết của chính mình trước đã. Hãy xem đó như một tín hiệu cảnh báo. Một chiến lược hiệu quả là tự phác thảo giải pháp bằng ngôn ngữ thông thường trước khi yêu cầu AI triển khai. Ngoài ra, hãy thử nghiệm nhiều công cụ AI khác nhau (Copilot, Claude, v.v.) để nhận diện điểm mạnh và điểm yếu của từng công cụ. Bạn càng sử dụng thành thạo các trợ lý này, năng suất của bạn càng cao — nhưng đừng bao giờ xem đầu ra của chúng là chân lý bất khả xâm phạm. Hãy coi AI giống như một phiên bản Stack Overflow được tăng áp: một công cụ trợ giúp, chứ không phải thẩm quyền tối cao. Bạn thậm chí có thể xây dựng các dự án cá nhân nhỏ với AI để thử thách giới hạn của mình (“Liệu mình có thể xây dựng một ứng dụng web đơn giản với sự trợ giúp của AI không?”). Làm như vậy sẽ dạy bạn cách tích hợp AI vào quy trình phát triển — một kỹ năng tuyệt vời để mang vào đội ngũ công ty. Chỉ cần nhớ cân bằng nó với những khoảng thời gian làm việc không có lưới an toàn AI như đã nhắc ở trên.

### Chủ động tìm kiếm phản hồi và sự cố vấn

Cuối cùng, một kỹ năng bền vững sẽ tăng tốc sự trưởng thành của bạn là khả năng chủ động tìm kiếm phản hồi và học hỏi từ người khác. AI sẽ không phật lòng nếu bạn phớt lờ lời khuyên của nó, nhưng các đồng đội và người cố vấn con người lại vô giá đối với sự phát triển của bạn — đặc biệt là ở các khía cạnh kỹ năng mềm, năng lực lãnh đạo, giao tiếp và cách ứng xử linh hoạt trong môi trường công sở. Đừng ngần ngại hỏi một lập trình viên cao cấp xem vì sao họ lại ưu tiên giải pháp này hơn giải pháp kia, nhất là khi nó khác với phương án mà AI gợi ý. Hãy thảo luận về các quyết định thiết kế và sự đánh đổi với những đồng nghiệp giàu kinh nghiệm hơn — những cuộc trò chuyện ấy hé lộ cách các kỹ sư lão luyện tư duy, và đó là kho báu đối với bạn.

Trong các buổi rà soát mã nguồn, hãy đặc biệt cầu thị với những góp ý về phần mã do AI viết của bạn. Nếu người rà soát chỉ ra rằng “hàm này không *an toàn luồng (thread-safe)*” hoặc “cách tiếp cận này sẽ gặp vấn đề khi mở rộng quy mô,” hãy dành thời gian tìm hiểu nguyên nhân gốc rễ. Đó chính xác là những thứ mà AI dễ bỏ sót, và bạn cần học cách tự nhận diện chúng. Theo thời gian, bạn sẽ xây dựng được một danh sách kiểm tra trong đầu về các yếu tố cần cân nhắc. Bên cạnh đó, hãy tìm cơ hội lập trình cặp (kể cả khi làm việc từ xa). Biết đâu bạn có thể “bắt cặp” với một đàn anh có sử dụng AI trong quy trình làm việc — bạn sẽ quan sát được cách họ đặt prompt cho AI và cách họ uốn nắn lại nó. Nhưng quan trọng hơn cả, bạn sẽ thấy cách họ giao tiếp, dẫn dắt thảo luận và xử lý những tình huống tế nhị trong đội ngũ. Việc cởi mở đón nhận phản hồi và chủ động xin chỉ dẫn sẽ giúp bạn trưởng thành từ chỗ chỉ làm những việc mà AI có thể làm, tiến lên đảm nhận những công việc giá trị cao mà chỉ con người mới làm được. Theo một nghĩa nào đó, bạn đang tìm cách tiếp thu sự thông tuệ vốn thường đến từ kinh nghiệm, một cách hiệu quả nhất có thể. Điều đó biến bạn thành một nhân tố vượt xa một người gõ mã thông thường trong căn phòng — nó biến bạn thành kiểu kỹ sư mà mọi đội ngũ đều khao khát giữ chân và cất nhắc.

### Giao tiếp và cộng tác

Xây dựng phần mềm là một môn thể thao đồng đội. AI không tham dự các cuộc họp (ơn trời) — con người vẫn phải trao đổi với con người để làm rõ yêu cầu, thảo luận các sự đánh đổi và điều phối công việc. Kỹ năng giao tiếp mạnh mẽ vẫn giá trị như xưa nay. Hãy rèn luyện cách đặt câu hỏi hay và mô tả vấn đề mạch lạc (cả với đồng nghiệp lẫn với AI). Thú vị ở chỗ, bản thân việc đặt prompt cho AI cũng là một hình thức giao tiếp; nó đòi hỏi bạn phải diễn đạt chính xác điều mình muốn. Điều này giao thoa với một kỹ năng kỹ nghệ cốt lõi: phân tích yêu cầu.[^3] Nếu bạn có thể xây dựng được một prompt hay bản đặc tả rõ ràng, nghĩa là bạn đã suy nghĩ thấu đáo về bài toán.

Thêm vào đó, chia sẻ tri thức, viết tài liệu và rà soát mã nguồn cho người khác là những kỹ năng cộng tác mà AI không thể thay thế. Trong tương lai, khi lập trình viên làm việc “cùng” AI, sự cộng tác giữa người với người trong một đội ngũ — nhằm đảm bảo chúng ta đang giải quyết đúng bài toán — vẫn giữ vai trò sống còn. Một xu hướng đang nổi lên là các lập trình viên có thể tập trung nhiều hơn vào các buổi thảo luận thiết kế ở tầm cao (thường có AI tham gia cùng) và vào việc điều phối công việc, về cơ bản là đảm nhận nhiều hơn vai trò của một *nhạc trưởng*. Kỹ năng giao tiếp và lãnh đạo sẽ phục vụ bạn rất đắc lực trên chiếc bục chỉ huy ấy.

### Chuyển dịch tư duy: Từ tiêu thụ sang kiến tạo

Có một sự chuyển dịch tư duy đáng lưu ý dành cho lập trình viên mới trong kỷ nguyên AI: bạn cần chuyển từ việc chỉ *tiêu thụ giải pháp* sang *kiến tạo sự thấu hiểu*. Trước đây, bạn có thể phải vật lộn qua hàng đống tài liệu mới viết xong được một tính năng; giờ đây AI có thể dâng sẵn giải pháp lên tận tay bạn. Nếu bạn chỉ đơn giản tiêu thụ nó (sao chép, dán rồi đi tiếp), bạn chẳng trưởng thành thêm được bao nhiêu. Thay vào đó, hãy xem mỗi giải pháp do AI cung cấp như một tình huống học tập (*case study*). Hãy mổ xẻ nó, thử nghiệm với nó và suy ngẫm xem bản thân bạn có thể tự đi đến lời giải đó bằng cách nào. Bằng cách đối xử với đầu ra của AI không phải như đáp án đóng lại mọi câu hỏi, mà như học liệu tương tác, bạn đảm bảo rằng chính bạn — con người — đang không ngừng nâng cấp trình độ. Nhờ thế, thay vì triệt tiêu sự phát triển của bạn, AI lại tăng tốc cho nó.

Nhiều chuyên gia tin rằng tuy AI có thể làm giảm nhu cầu đối với những đội ngũ đông đảo gồm các lập trình viên mới chỉ làm việc “cày mã” đơn thuần, nó đồng thời nâng cao chuẩn mực đối với định nghĩa một lập trình viên mới vào nghề. Vai trò này đang dịch chuyển thành một người biết cộng tác hiệu quả với AI và nhanh chóng leo lên nấc thang giá trị cao hơn. Nếu áp dụng những thói quen được bàn trong mục này, bạn sẽ tạo nên dấu ấn khác biệt của một lập trình viên mới không chỉ mang lại thứ mà AI có sẵn (bất kỳ công ty nào cũng mua được điều đó qua một gói đăng ký thuê bao), mà mang lại sự thấu suốt, độ tin cậy và tinh thần cải tiến không ngừng — những phẩm chất của một kỹ sư cao cấp tương lai.

## Tóm tắt và các bước tiếp theo

Để phát triển vững vàng trong một thế giới phát triển phần mềm được AI tăng cường, kỹ sư ở mọi cấp bậc nên dồn sức rèn luyện những kỹ năng và thực hành bền vững mà AI (chưa) thể sao chép được. Những năng lực này sẽ vẫn giữ vai trò cốt yếu bất kể công cụ của chúng ta tiến hóa đến đâu. Cụ thể, hãy tập trung vào những lĩnh vực sau:

- Củng cố chuyên môn về thiết kế hệ thống và kiến trúc
- Thực hành tư duy hệ thống và duy trì sự am hiểu bối cảnh của bức tranh lớn
- Mài giũa kỹ năng tư duy phản biện, giải quyết vấn đề và tầm nhìn lường trước
- Xây dựng chuyên môn sâu trong các lĩnh vực đặc thù
- Rà soát mã nguồn, kiểm thử, gỡ lỗi và đảm bảo chất lượng
- Cải thiện kỹ năng giao tiếp và cộng tác
- Thích nghi với sự thay đổi
- Không ngừng học hỏi, giữ vững kiến thức nền tảng đồng thời tiếp thu kỹ năng mới và cập nhật tri thức
- Sử dụng AI

Những kỹ năng này tạo nên lợi thế con người trong kỹ nghệ phần mềm. Chúng bền vững bởi không bị hết hạn theo chu kỳ thay đổi của framework hay công cụ tiếp theo; trái lại, sự trỗi dậy của AI càng làm nổi bật giá trị của chúng. Simon Willison từng lập luận rằng sự hỗ trợ của AI thực chất làm cho kỹ năng lập trình vững vàng trở nên *giá trị hơn*, chứ không phải kém đi, bởi những người có chuyên môn cao có thể khai thác các công cụ này với hiệu quả lớn hơn gấp bội. Một cỗ máy uy lực nằm trong tay kẻ thiếu kỹ năng có thể gây nguy hiểm hoặc lãng phí, nhưng trong tay người đủ bản lĩnh, nó tạo ra sức mạnh chuyển hóa. Trong kỷ nguyên AI, một kỹ sư giàu kinh nghiệm giống như một cơ trưởng lão luyện được trang bị thêm một cơ phó hiện đại tối tân: hành trình có thể đi nhanh hơn và xa hơn, nhưng người cơ trưởng vẫn phải tự mình điều hướng vượt qua giông bão và đảm bảo một cú hạ cánh an toàn.

Kỹ nghệ phần mềm vốn luôn là một lĩnh vực không ngừng biến đổi — từ hợp ngữ (*assembly*) lên ngôn ngữ lập trình bậc cao, từ máy chủ tại chỗ (*on-premises*) lên điện toán đám mây, và nay từ viết mã thủ công sang phát triển phần mềm có sự hỗ trợ của AI. Mỗi bước nhảy vọt đều tự động hóa một khía cạnh nào đó của việc lập trình, nhưng mỗi lần như vậy, các lập trình viên đều thích nghi và tìm ra nhiều việc hơn nữa để làm. Khi phản hồi lại một ghi chú của Tim O’Reilly, một người bình luận trên Hacker News (HN) nhận xét rằng những đổi mới trong quá khứ “hầu như luôn dẫn tới nhiều công việc hơn, nhiều tăng trưởng hơn, nhiều cơ hội hơn” cho lập trình viên. Sự trỗi dậy của AI cũng không ngoại lệ. Thay vì khiến lập trình viên trở nên thừa thãi, nó đang tái định hình bộ kỹ năng cần thiết để thành công. Phần 70% tẻ nhạt của việc viết mã đang trở nên dễ dàng hơn; phần 30% đầy thách thức trở thành tỷ trọng giá trị lớn hơn nữa trong đóng góp của chúng ta.

Để tối đa hóa 30% của con người, hãy tập trung vào những kỹ năng kỹ nghệ trường tồn: thấu hiểu sâu sắc bài toán, thiết kế các giải pháp tinh gọn, soi xét kỹ lưỡng chất lượng mã nguồn, và cân nhắc thấu đáo người dùng cùng bối cảnh thực tế. Những lập trình viên giàu kinh nghiệm đang thu được nhiều lợi ích hơn từ AI vì họ biết cách dẫn dắt nó và biết phải làm gì khi nó chệch nhịp. Những ai kết hợp được các kỹ năng này với công cụ AI sẽ vượt xa những người chỉ có một trong hai. Thực tế, sự đồng thuận đang hình thành trong giới chuyên gia là AI chính là công cụ dành cho người lành nghề: rằng “các LLM là công cụ hạng nặng dành riêng cho những người dùng thành thạo (*power user*).” Điều này đặt lên vai mỗi chúng ta trách nhiệm tự rèn luyện để trở thành “người dùng thành thạo” ấy — trau dồi thứ chuyên môn cho phép ta vận dụng hiệu quả những công cụ mới này.

Suy cho cùng, nghề thủ công kỹ nghệ phần mềm không chỉ là viết ra những đoạn mã chạy được. Đó là viết ra những đoạn mã *vận hành tốt* — trong môi trường thực tế, bền bỉ qua thời gian và trước những yêu cầu không ngừng biến động. Các mô hình AI ngày nay có thể hỗ trợ viết mã nhưng chưa thể tự đảm bảo mã nguồn vận hành tốt trên mọi phương diện ấy. Đó là công việc của lập trình viên. Bằng cách đầu tư mạnh mẽ vào những kỹ năng vừa nêu, các lập trình viên cao cấp có thể tiếp tục dẫn dắt và đổi mới, các lập trình viên trung cấp có thể đào sâu chuyên môn, còn các lập trình viên mới vào nghề có thể tăng tốc hành trình tiến tới sự tinh thông. AI sẽ đảm nhận ngày càng nhiều công việc thường nhật, nhưng chính sức sáng tạo, trực giác và tư duy kỹ nghệ thấu đáo của bạn sẽ biến đầu ra thô ấy thành một giá trị thực sự đáng kể.

AI là một công cụ đầy uy lực, nhưng tất cả phụ thuộc vào cách chúng ta sử dụng nó. Các thực hành kỹ thuật chuẩn mực, óc phán đoán của con người và tinh thần ham học hỏi sẽ vẫn là những yếu tố thiết yếu. Xét về mặt thực tế, dù bạn đang lập trình cặp với một AI giống như “cậu tân binh hăng hái” viết giúp các hàm cho bạn hay đang rà soát một bản thay đổi (*diff*) đầy ắp mã do AI sinh ra, đừng bao giờ quên nhìn qua lăng kính độc nhất của con người. Hãy tự hỏi: *Liệu đoạn mã này có giải quyết đúng bài toán không? Liệu người khác có thể đọc hiểu và bảo trì nó không? Đâu là những rủi ro và trường hợp biên?* Những câu hỏi đó là trách nhiệm của bạn. Tương lai của nghề lập trình quả thực sẽ bớt đi cảnh gõ từng dấu chấm phẩy bằng tay và thiên nhiều hơn về chỉ đạo và giám tuyển — nhưng nó vẫn đòi hỏi những lập trình viên cầm lái đủ sự thông tuệ để làm cho đúng. Cuối cùng, kỹ nghệ phần mềm vĩ đại từ xưa đến nay luôn là câu chuyện giải quyết vấn đề, chứ không chỉ là ném mã ra cho xong. AI không thay đổi điều đó: nó chỉ thách thức chúng ta nâng tầm năng lực giải quyết vấn đề lên một đẳng cấp mới. Hãy đón nhận thách thức ấy, và bạn sẽ phát triển rực rỡ trong chương mới này của ngành công nghiệp chúng ta.

---

[^1]: Chương này dựa trên hai bài tiểu luận tôi công bố lần đầu trên bản tin Substack của mình: Addy Osmani, “Beyond the 70%: Maximizing the Human 30% of AI-Assisted Coding”, *Elevate with Addy Osmani*, ngày 13 tháng 3 năm 2025; và Addy Osmani, “Future-Proofing Your Software Engineering Career”, *Elevate with Addy Osmani*, ngày 23 tháng 12 năm 2024.
[^2]: Để tìm hiểu thêm về tư duy hệ thống, hãy tham khảo cuốn *Thinking in Systems: A Primer* (tái bản lần thứ 2) của Donella H. Meadows (NXB Rizzoli, 2008); và cuốn *The Fifth Discipline: The Art and Practice of the Learning Organization* của Peter M. Senge (NXB Crown, 2010).
[^3]: Để đọc thêm về chủ đề này, hãy xem cuốn *Fundamentals of Software Architecture* (tái bản lần thứ 2) của Mark Richards và Neal Ford (NXB O’Reilly, 2025); và cuốn *Head First Software Architecture* của Mark Richards, Neal Ford và Raju Gandhi (NXB O’Reilly, 2024).
