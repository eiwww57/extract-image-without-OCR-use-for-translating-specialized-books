# Chương 3. Vấn đề 70%: Những quy trình có sự hỗ trợ của AI thực sự hiệu quả

Các công cụ lập trình dựa trên AI giỏi đến kinh ngạc ở một số tác vụ nhất định.[^1] Chúng xuất sắc trong việc tạo ra *mã khung lặp lại (boilerplate)*, viết các hàm thường nhật và đưa dự án đi được phần lớn chặng đường tới đích. Thực tế, nhiều lập trình viên nhận thấy một trợ lý AI có thể triển khai giải pháp ban đầu đáp ứng khoảng 70% yêu cầu. Peter Yang đã nắm bắt hoàn hảo những gì tôi quan sát được ngoài thực tế trong một bài đăng trên X:

> Những suy ngẫm chân thật khi lập trình cùng AI với tư cách một người không phải kỹ sư: Nó có thể đưa bạn đi 70% chặng đường, nhưng 30% cuối cùng thực sự gây ức chế. Nó cứ tiến một bước rồi lại lùi hai bước với những lỗi mới, vấn đề mới, v.v. Giá mà tôi hiểu đoạn mã hoạt động ra sao thì có lẽ tôi đã tự sửa được rồi. Nhưng vì không hiểu, tôi bắt đầu tự hỏi liệu mình có thực sự học được nhiều hay không.

Những người không phải kỹ sư khi dùng AI để lập trình thường đụng phải một bức tường đầy ức chế. Họ có thể đi được 70% chặng đường nhanh đến bất ngờ, nhưng 30% cuối cùng lại trở thành bài toán lợi suất giảm dần. “Vấn đề 70%” này phơi bày một sự thật cốt lõi về hiện trạng của phát triển phần mềm có sự hỗ trợ của AI. Tiến độ ban đầu mang lại cảm giác như phép màu: bạn chỉ cần mô tả điều mình muốn, và các công cụ AI như v0 hay Bolt sẽ sinh ra một *bản mẫu (prototype)* chạy được với vẻ ngoài ấn tượng. Nhưng rồi thực tế ập đến.

70% kia thường là phần việc thẳng thớm, đi theo khuôn mẫu — loại mã bám theo những lối mòn quen thuộc hoặc các *framework* phổ biến. Như một bình luận viên trên Hacker News từng nhận xét, AI cực kỳ xuất sắc trong việc xử lý “độ phức tạp ngẫu nhiên” (*accidental complexity*) của phần mềm (những thứ máy móc, lặp đi lặp lại), trong khi “độ phức tạp bản chất” (*essential complexity*) — việc thấu hiểu và quản trị độ phức tạp nội tại của một bài toán — vẫn đặt trên vai con người. Theo thuật ngữ kinh điển của Fred Brooks, AI giải quyết những khó khăn thứ yếu chứ không phải những khó khăn cố hữu của quá trình phát triển phần mềm. Vậy các công cụ này chật vật ở đâu? Các kỹ sư giàu kinh nghiệm đều đồng loạt báo cáo về một khoảng trống ở “chặng cuối” (*last mile*). AI có thể sinh ra một giải pháp nghe có vẻ hợp lý, nhưng 30% cuối cùng — bao quát các *trường hợp biên (edge case)*, tinh chỉnh kiến trúc và đảm bảo khả năng bảo trì — “đòi hỏi chuyên môn nghiêm túc từ con người.” Chẳng hạn, một AI có thể đưa cho bạn một hàm chạy ổn về mặt kỹ thuật cho kịch bản cơ bản, nhưng nó sẽ không tự động tính đến các đầu vào bất thường, *tranh chấp điều kiện (race condition)*, các ràng buộc hiệu năng hay yêu cầu trong tương lai trừ khi được chỉ dẫn tường minh. AI có thể đưa bạn đi gần hết chặng đường, nhưng 30% tối quan trọng còn lại (các trường hợp biên, giữ cho hệ thống dễ bảo trì và một kiến trúc vững chắc) đòi hỏi chuyên môn nghiêm túc từ con người.

Hơn nữa, AI có một xu hướng cố hữu là sinh ra những kết quả đầy sức thuyết phục nhưng lại sai lệch. Nó có thể cài cắm những lỗi tinh vi hoặc “ảo giác” (*hallucinate*) ra những hàm và thư viện không hề tồn tại. Steve Yegge ví von đầy hóm hỉnh các *mô hình ngôn ngữ lớn (LLM)* ngày nay giống như “những lập trình viên mới vào nghề làm việc năng suất đến điên cuồng” — cực kỳ nhanh nhẹn và nhiệt huyết nhưng “có nguy cơ đang phê chất kích thích,” dễ dàng nghĩ ra những hướng tiếp cận điên rồ hoặc bất khả thi. Theo lời Yegge, một LLM có thể tuôn ra đoạn mã thoạt nhìn rất trau chuốt, nhưng nếu một lập trình viên ít kinh nghiệm ngây thơ gật gù “Trông ổn đấy!” rồi đem đi dùng luôn, thì những câu chuyện dở khóc dở cười (hoặc thảm họa) sẽ nối tiếp nhau trong vài tuần sau đó. AI không thực sự hiểu bài toán; nó chỉ chắp vá những mẫu hình thường có vẻ hợp lý. Chỉ con người mới phân biệt được liệu một giải pháp tưởng chừng ổn thỏa có đang giấu kín những quả mìn nổ chậm dài hạn hay không. Simon Willison cũng đồng tình với điều này sau khi chứng kiến một AI đề xuất một thiết kế khéo léo đến mức mê hoặc mà chỉ một kỹ sư cao cấp am hiểu sâu sắc bài toán mới nhận ra nó bị khiếm khuyết. Bài học rút ra là: sự tự tin của AI vượt xa độ tin cậy của nó.

Quan trọng hơn hết, các AI hiện tại không tạo ra được những tầng trừu tượng hay chiến lược mới mẻ về căn bản vượt ra ngoài dữ liệu huấn luyện của chúng. Chúng sẽ không phát minh ra một thuật toán đột phá hay một kiến trúc sáng tạo cho bạn — chúng chỉ phối lại những gì đã biết. Chúng cũng không chịu trách nhiệm cho các quyết định của mình. Như một kỹ sư đã đúc kết: “AI không có ‘ý tưởng hay hơn’ những gì dữ liệu huấn luyện của chúng chứa đựng. Chúng không chịu trách nhiệm cho công việc của mình.” Tất cả những điều đó đồng nghĩa rằng tư duy sáng tạo và phân tích — quyết định xây dựng cái gì, cấu trúc nó ra sao và vì sao — vẫn vững vàng là lãnh địa của con người. Tóm lại, AI là một hệ số nhân sức mạnh cho lập trình viên, gánh vác 70% phần việc lặp lại và mang cho chúng ta một “cú hích tăng áp” về năng suất. Nhưng nó không phải viên đạn bạc có thể thay thế óc phán đoán của con người. 30% còn lại của kỹ nghệ phần mềm — những phần khó nhằn nhất — vẫn đòi hỏi những kỹ năng mà chỉ các lập trình viên được đào tạo bài bản và sâu sắc mới có thể mang lại. Đó là những kỹ năng bền vững cần tập trung trau dồi, và Chương 4 sẽ dành trọn vẹn cho chúng. Như một cuộc thảo luận từng nêu: “AI là một công cụ mạnh mẽ, nhưng nó không phải phép màu.… Óc phán đoán của con người và các thực hành kỹ nghệ phần mềm chuẩn mực vẫn là điều thiết yếu.”

## Cách các lập trình viên thực sự sử dụng AI

Tôi quan sát thấy hai mô thức khác biệt rõ rệt trong cách các đội ngũ đang tận dụng AI cho phát triển phần mềm. Hãy tạm gọi họ là nhóm “khởi dựng” (*bootstrappers*) và nhóm “lặp tiến” (*iterators*). Cả hai đều đang giúp các kỹ sư (và thậm chí cả người dùng không chuyên kỹ thuật) rút ngắn khoảng cách từ ý tưởng đến khâu thực thi — hay *sản phẩm khả dụng tối thiểu (MVP)*.

Thứ nhất là nhóm khởi dựng — những người thường đưa một dự án mới từ con số 0 lên MVP. Các công cụ như Bolt, v0 và AI chuyển ảnh chụp màn hình thành mã nguồn (*screenshot-to-code*) đang cách mạng hóa cách các đội ngũ này dựng nền móng cho dự án mới. Những đội ngũ này thường:

- Bắt đầu từ một bản thiết kế hoặc ý niệm sơ khai
- Dùng AI để sinh ra toàn bộ *cơ sở mã nguồn (codebase)* ban đầu
- Có được một bản mẫu chạy được chỉ trong vài giờ hoặc vài ngày thay vì nhiều tuần
- Tập trung vào việc kiểm chứng và lặp lại thật nhanh

Kết quả thu được có thể rất ấn tượng. Gần đây, tôi chứng kiến một lập trình viên độc lập dùng Bolt để biến một bản thiết kế Figma thành một ứng dụng web chạy được chỉ trong nháy mắt. Nó chưa sẵn sàng cho môi trường thực tế (*production*), nhưng đã đủ tốt để thu thập những phản hồi người dùng đầu tiên.

Phe thứ hai, nhóm lặp tiến, sử dụng các công cụ như Cursor, Cline, Copilot và Windsurf cho quy trình phát triển hằng ngày của họ. Cách này ít hào nhoáng hơn nhưng có tiềm năng tạo ra chuyển biến sâu sắc hơn. Những lập trình viên này:

- Dùng AI để tự động hoàn thành và gợi ý mã nguồn
- Tận dụng AI cho các tác vụ *tái cấu trúc (refactoring)* phức tạp
- Sinh ra các ca kiểm thử và tài liệu kỹ thuật
- Dùng AI như một *người bạn lập trình cặp (pair programmer)* để giải quyết bài toán

Nhưng điểm mấu chốt nằm ở đây: dù cả hai hướng tiếp cận đều có thể tăng tốc quá trình phát triển một cách ngoạn mục, chúng đều đi kèm những chi phí ẩn không lộ diện ngay lập tức.

Khi bạn quan sát một kỹ sư cao cấp làm việc với các công cụ AI như Cursor hay Copilot, trông chẳng khác nào phép thuật. Họ có thể *dựng giàn giáo dự án (scaffold)* cho cả những tính năng hoàn chỉnh chỉ trong vài phút, đầy đủ cả kiểm thử lẫn tài liệu. Nhưng hãy quan sát kỹ, bạn sẽ nhận ra một điều tối quan trọng: họ không chỉ bấm chấp nhận mọi thứ AI gợi ý. Họ liên tục tái cấu trúc đoạn mã được sinh ra thành những mô-đun nhỏ gọn, tập trung. Họ bổ sung cơ chế xử lý lỗi toàn diện và xử lý các trường hợp biên mà AI bỏ sót, gia cố các định nghĩa kiểu (*type*) cùng giao diện (*interface*), và chất vấn các quyết định kiến trúc của AI. Nói cách khác, họ đang vận dụng kinh nghiệm kỹ thuật tích lũy suốt nhiều năm trời để uốn nắn và đặt giới hạn cho đầu ra của AI. AI đang tăng tốc khâu triển khai cho họ, nhưng chính chuyên môn của họ mới là thứ giữ cho mã nguồn có thể bảo trì được.

## Các mô thức thất bại phổ biến

Các lập trình viên mới vào nghề thường bỏ qua những bước thiết yếu này. Họ dễ dàng chấp nhận đầu ra của AI hơn, dẫn đến thứ mà tôi gọi là “mã nguồn nhà làm bằng bài” (*house of cards code*) — trông có vẻ hoàn chỉnh nhưng sụp đổ ngay dưới áp lực thực tế.

### Hai bước lùi

Những gì thường xảy ra tiếp theo đi theo một phản mẫu (*antipattern*) có thể dự đoán trước mà tôi gọi là mô thức “hai bước lùi” (minh họa ở Hình 3-1):

- Bạn cố gắng sửa một lỗi nhỏ.
- AI gợi ý một thay đổi trông có vẻ hợp lý.
- Bản sửa lỗi này lại làm hỏng một chỗ khác.
- Bạn nhờ AI sửa vấn đề mới phát sinh.
- Lần sửa này lại đẻ ra thêm hai vấn đề nữa.
- Cứ thế lặp đi lặp lại.

![Hình 3-1](images/fig_3_1.png)

*Hình 3-1. Phản mẫu “hai bước lùi”.*

Vòng xoáy này đặc biệt đau đớn đối với những người không phải kỹ sư vì họ thiếu các mô hình tư duy (*mental model*) để hiểu chuyện gì đang thực sự trục trặc. Khi một lập trình viên dày dạn kinh nghiệm gặp lỗi, họ có thể suy luận về các nguyên nhân và giải pháp tiềm tàng dựa trên nhiều năm nhận diện mẫu hình. Nếu thiếu nền tảng này, về cơ bản bạn đang chơi trò đập chuột chũi (*whack-a-mole*) với những dòng mã mà chính mình cũng không hiểu tường tận. Đây chính là “nghịch lý tri thức” mà tôi đã nhắc tới ở phần Lời nói đầu của cuốn sách: các kỹ sư và lập trình viên cao cấp dùng AI để tăng tốc những gì họ vốn đã biết cách làm, còn người mới lại cố dùng nó để học xem phải làm gì.

Vòng xoáy này càng đặc biệt khắc nghiệt với những người không phải kỹ sư khi dùng AI theo mô thức “khởi dựng”, bởi họ thiếu các mô hình tư duy cần thiết để xử lý những sự cố này trong lúc xây dựng MVP của mình. Tuy nhiên, ngay cả những người theo trường phái “lặp tiến” dày dạn kinh nghiệm cũng có thể rơi vào cái bẫy đập chuột chũi này nếu quá ỷ lại vào gợi ý của AI mà thiếu bước kiểm chứng sâu sắc.

Còn có một vấn đề sâu xa hơn ở đây: chính điều khiến các công cụ lập trình AI trở nên dễ tiếp cận với người không chuyên — khả năng tự gánh vác độ phức tạp thay cho bạn — thực chất lại có thể cản trở việc học hỏi. Khi mã nguồn cứ thế “hiện ra” mà bạn không hiểu các nguyên lý bên dưới, bạn sẽ không hình thành được kỹ năng gỡ lỗi. Bạn bỏ lỡ việc nắm bắt các mẫu hình nền tảng. Bạn không thể suy luận về các quyết định kiến trúc, và do đó bạn sẽ chật vật khi bảo trì cũng như phát triển hệ thống về sau. Điều này tạo ra một sự lệ thuộc khiến bạn phải liên tục quay lại nhờ mô hình AI sửa lỗi thay vì tự rèn giũa chuyên môn để tự tay xử lý chúng.

Nguy cơ lệ thuộc này bước sang một chiều kích mới với sự trỗi dậy của các tác nhân lập trình AI tự chủ (*autonomous AI coding agents*) — một chủ đề tôi sẽ phân tích sâu ở Chương 10. Khác với các công cụ hiện tại chỉ gợi ý từng đoạn mã, các tác nhân này đại diện cho một bước chuyển dịch căn bản trong cách phần mềm có thể được phát triển. Ngay lúc tôi viết những dòng này, chúng ta đang chứng kiến những đợt triển khai đầu tiên của các hệ thống có khả năng tự lập kế hoạch, thực thi và lặp lại toàn bộ các tác vụ phát triển với sự giám sát tối thiểu từ con người.

Sự tiến hóa từ AI hỗ trợ sang AI tự chủ đặt ra những câu hỏi sâu sắc về năng lực chuyên môn và quyền kiểm soát của lập trình viên. Khi một hệ thống AI có thể đảm đương trọn vẹn quy trình phát triển — từ triển khai ban đầu qua kiểm thử cho tới phát hành — nguy cơ mai một kỹ năng trở nên cực kỳ gay gắt. Những lập trình viên dựa dẫm quá nhiều vào các tác nhân này mà không duy trì kiến thức nền tảng có thể sẽ thấy mình bất lực trong việc kiểm toán, dẫn dắt hoặc can thiệp đúng lúc khi các quyết định của AI đi chệch khỏi mục tiêu dự kiến.

Thách thức càng chồng chất khi ta xét đến cách các hệ thống tự chủ này đưa ra hàng loạt quyết định nối tiếp nhau xuyên suốt một dự án. Từng lựa chọn riêng lẻ thoạt nhìn có vẻ hợp lý khi đứng một mình, nhưng hiệu ứng tích lũy của chúng lại có thể lái hướng phát triển sang những ngả rẽ ngoài ý muốn. Nếu thiếu chuyên môn để nhận diện và hiệu chỉnh sớm những độ lệch quỹ đạo đó, các đội ngũ đối mặt với rủi ro xây dựng những hệ thống ngày càng phức tạp trên một nền móng mà họ không còn hiểu rõ.

Như ta sẽ khảo sát kỹ hơn về sau, sự xuất hiện của các tác nhân lập trình tự chủ không làm suy giảm tầm quan trọng của các kiến thức nền tảng về kỹ nghệ phần mềm — trái lại, nó còn khuếch đại điều đó. Công cụ AI của chúng ta càng mạnh mẽ bao nhiêu, việc chúng ta duy trì chuyên môn để tiếp tục làm kiến trúc sư cho hệ thống thay vì chỉ làm người vận hành máy móc lại càng sống còn bấy nhiêu. Chỉ thông qua sự am hiểu sâu sắc các nguyên lý phần mềm, chúng ta mới có thể đảm bảo những công cụ phi thường này nâng tầm năng lực của mình chứ không làm xói mòn chúng.

### Cái bẫy “chất lượng bản demo”

Điều này đang dần trở thành một khuôn mẫu quen thuộc: các đội ngũ dùng AI để dựng nhanh những bản demo đầy ấn tượng. Luồng thuận lợi (*happy path*) chạy mượt mà đến ngỡ ngàng. Các nhà đầu tư và mạng xã hội trầm trồ thán phục. Nhưng đến khi người dùng thật bắt đầu bấm lung tung thì sao? Đó là lúc mọi thứ vỡ vụn.

Tôi từng tận mắt chứng kiến điều này: những thông báo lỗi vô nghĩa đối với người dùng bình thường, những trường hợp biên làm sập cả ứng dụng, các trạng thái giao diện rối rắm chẳng bao giờ được dọn dẹp, khả năng tiếp cận (*accessibility*) bị phớt lờ hoàn toàn, và các vấn đề hiệu năng trên những thiết bị cấu hình yếu. Đây không phải những lỗi lặt vặt độ ưu tiên thấp — chúng chính là ranh giới giữa thứ phần mềm mà người ta phải cắn răng chịu đựng và thứ phần mềm khiến người ta yêu thích.

Tạo ra một phần mềm thực sự tự phục vụ (*self-serve*) — loại sản phẩm mà người dùng chẳng bao giờ phải liên hệ bộ phận hỗ trợ — đòi hỏi một tư duy hoàn toàn khác, một tư duy xoay quanh nghệ thuật trau chuốt tỉ mỉ đang dần mai một. Bạn cần phải ám ảnh từng câu chữ của thông báo lỗi; kiểm thử trên đường truyền chậm và với những người dùng thật không rành kỹ thuật; làm cho các tính năng dễ dàng được khám phá; và xử lý từng trường hợp biên một cách duyên dáng. Sự chăm chút đến từng chi tiết như vậy (có lẽ) không thể do AI tự sinh ra. Nó bắt nguồn từ sự thấu cảm, kinh nghiệm thực chiến và tấm lòng tận tụy với nghề.

## Điều gì thực sự hiệu quả: Các mô thức quy trình làm việc thực tế

Trước khi đi sâu vào việc viết mã ở Phần II của cuốn sách, chúng ta cần bàn về các thực hành phát triển phần mềm hiện đại và cách lập trình có sự hỗ trợ của AI hòa nhập vào quy trình làm việc của một đội ngũ. Suy cho cùng, phát triển phần mềm không chỉ là viết mã — đó là cả một quy trình tổng thể bao gồm lập kế hoạch, cộng tác, kiểm thử, triển khai và bảo trì. Và *vibe coding* không phải một trò tiêu khiển đứng riêng lẻ — nó có thể được đan cài vào các phương pháp luận *Agile* và các thực hành *DevOps*, giúp nâng cao năng suất của đội ngũ mà vẫn bảo toàn chất lượng lẫn độ tin cậy.

Trong phần này, chúng ta sẽ khám phá cách các thành viên trong nhóm có thể cùng sử dụng các công cụ vibe coding mà không giẫm chân lên nhau, cách cân bằng giữa gợi ý của AI với nhãn quan của con người, và cách các *luồng tích hợp liên tục/triển khai liên tục (CI/CD)* có thể tích hợp AI hoặc thích ứng với mã nguồn do AI sinh ra. Tôi cũng sẽ đề cập đến những cân nhắc quan trọng như các chiến lược quản lý phiên bản.

Sau khi quan sát hàng chục đội ngũ, dưới đây là ba mô thức mà tôi thấy phát huy hiệu quả nhất quán trong cả quy trình làm việc cá nhân lẫn làm việc nhóm:

- **AI đóng vai trò người soạn thảo đầu tiên:** Mô hình AI sinh ra mã nguồn ban đầu, sau đó lập trình viên tinh chỉnh, tái cấu trúc và kiểm thử nó.
- **AI đóng vai trò bạn lập trình cặp:** Lập trình viên và AI đối thoại liên tục, với các vòng phản hồi khép kín, rà soát mã thường xuyên và chỉ cung cấp lượng ngữ cảnh tối thiểu.
- **AI đóng vai trò người thẩm định:** Lập trình viên vẫn tự viết mã ban đầu rồi dùng AI để xác thực, kiểm thử và cải thiện nó (xem Hình 3-2).

![Hình 3-2](images/fig_3_2.png)

*Hình 3-2. Quy trình xác thực bằng AI: lập trình viên viết mã ban đầu; hệ thống AI phân tích lỗi và vấn đề bảo mật, sau đó gợi ý cải tiến; và lập trình viên rà soát rồi áp dụng các thay đổi được khuyến nghị.*

Trong phần này, tôi sẽ dẫn dắt bạn đi qua từng mô thức một, thảo luận về quy trình làm việc và các mẹo để thành công.

### AI đóng vai trò người soạn thảo đầu tiên

Điều quan trọng là phải đảm bảo mọi thành viên trong nhóm đều chung một nhịp trước khi bạn yêu cầu mô hình AI soạn thảo bất kỳ đoạn mã nào. Giao tiếp là chìa khóa để các lập trình viên không yêu cầu trợ lý AI của mình làm những việc trùng lặp hoặc sinh ra các bản triển khai xung đột nhau. Trong các buổi họp đứng hằng ngày (*daily stand-up* — một nghi thức quen thuộc của quy trình Agile), bạn nên trao đổi không chỉ về việc mình đang làm mà còn về việc liệu bạn có dự định dùng AI cho một số tác vụ nhất định hay không. Ví dụ, hai lập trình viên có thể đang làm hai tính năng khác nhau nhưng đều cần đến một hàm tiện ích định dạng ngày tháng. Nếu cả hai cùng yêu cầu AI tạo một hàm hỗ trợ `formatDate`, rất có thể bạn sẽ nhận về hai hàm na ná nhau. Việc phối hợp từ trước (“Tôi sẽ sinh một tiện ích xử lý ngày tháng để cả hai cùng dùng”) có thể ngăn chặn sự trùng lặp.

Các đội ngũ tích hợp thành công công cụ AI thường bắt đầu bằng việc thống nhất về chuẩn viết mã và các thực hành viết *câu lệnh (prompt)*. Chẳng hạn, cả nhóm có thể chốt một phong cách nhất quán (các quy tắc *lint*, quy ước dự án) và thậm chí nạp những hướng dẫn đó vào công cụ AI của mình (một số trợ lý cho phép cung cấp tùy chọn phong cách hoặc mã mẫu để định hướng đầu ra). Như blog của Codacy đã chỉ ra, bằng cách giúp AI làm quen với các chuẩn viết mã của đội ngũ, bạn sẽ nhận được mã nguồn đồng bộ hơn và dễ dàng hơn cho mọi người khi cùng làm việc trên đó. Ở mức độ thực tế, điều này có thể đơn giản là dành một mục trong tệp `README` của dự án cho “Mẹo sử dụng AI” (*AI Usage Tips*), nơi bạn ghi chú những quy tắc như “Chỉ dùng functional component” hoặc “Ưu tiên dùng Fetch API thay vì Axios,” để các lập trình viên ghi nhớ khi viết prompt cho AI.

Một thực hành khác là tận dụng các tính năng cộng tác của công cụ nếu có. Một số IDE có sự hỗ trợ của AI cho phép người dùng chia sẻ phiên làm việc AI hoặc ít nhất là các prompt họ đã dùng. Nếu Lập trình viên A thu được kết quả tuyệt vời nhờ một prompt cho một thành phần phức tạp, việc chia sẻ prompt đó cho Lập trình viên B (chẳng hạn qua trình theo dõi vấn đề — *issue tracker* — hoặc kênh chat của nhóm) có thể tiết kiệm thời gian và đảm bảo tính nhất quán.

Về việc sử dụng quản lý phiên bản (*version control*), các nguyên tắc nền tảng vẫn giữ nguyên — chỉ có một điểm nhấn mới. Sử dụng Git (hoặc một hệ thống quản lý phiên bản khác) là điều không thể thương lượng trong phát triển phần mềm hiện đại, và điều đó không hề thay đổi với vibe coding. Thực tế, quản lý phiên bản thậm chí còn trở nên tối quan trọng hơn khi AI sinh mã với tốc độ chóng mặt. Các bản *commit* đóng vai trò lưới an toàn để hứng lấy những bước sẩy chân của AI; nếu một thay đổi do AI sinh ra làm hỏng hệ thống, bạn có thể hoàn nguyên về một commit trước đó.

Một chiến lược hiệu quả là commit thường xuyên hơn khi dùng sự trợ giúp của AI. Mỗi khi AI tạo ra một khối mã đáng kể (như sinh một tính năng hay thực hiện một đợt tái cấu trúc lớn) mà bạn chấp nhận, hãy cân nhắc tạo ngay một commit với thông điệp rõ ràng. Việc commit thường xuyên đảm bảo rằng nếu bạn cần dùng `git bisect` truy vết lỗi hoặc hoàn tác một phần mã do AI đưa vào, lịch sử thay đổi đủ chi tiết ở mức hạt nhỏ.

Ngoài ra, hãy cố gắng cô lập các thay đổi khác nhau do AI tạo ra. Nếu bạn để AI thực hiện hàng loạt chỉnh sửa trên nhiều khu vực khác nhau rồi commit tất cả vào cùng một chỗ, việc gỡ rối khi có sự cố sẽ khó khăn hơn nhiều. Ví dụ, nếu bạn dùng một tác nhân để tối ưu hiệu năng và nó cũng tiện tay chỉnh sửa một vài dòng chữ trên giao diện, hãy commit riêng chúng ra. (Hai thông điệp commit của bạn có thể là `"Optimize list rendering performance [AI-assisted]"` và `"Update UI copy for workout completion message [AI-assisted]"`). Thông điệp commit giàu tính mô tả rất quan trọng; một số đội ngũ thậm chí gắn thẻ cho các commit có sự tham gia sâu của AI chỉ để phục vụ khả năng truy xuất nguồn gốc. Việc này không nhằm đổ lỗi mà để hiểu xuất xứ của mã nguồn — một commit gắn thẻ `"[AI]"` có thể phát tín hiệu cho người rà soát mã rằng đoạn mã đó cần được kiểm tra kỹ lưỡng hơn đối với các trường hợp biên.

Về bản chất, đội ngũ nên coi việc sử dụng AI như một phần bình thường trong các cuộc trò chuyện phát triển phần mềm: chia sẻ kinh nghiệm, những kỹ thuật hiệu quả và cả những lời cảnh báo về điều nên tránh (như “Copilot hay gợi ý dùng một thư viện lỗi thời cho tác vụ X đấy, cẩn thận nhé”). Rà soát và tinh chỉnh là khâu sống còn trong mô thức này. Lập trình viên phải tự tay rà soát và tái cấu trúc mã nguồn cho đảm bảo tính mô-đun, bổ sung xử lý lỗi toàn diện, viết bộ kiểm thử kỹ lưỡng và ghi chép lại các quyết định then chốt trong quá trình trau chuốt mã. Chương tiếp theo sẽ đi sâu vào chi tiết các quy trình này.

### AI đóng vai trò bạn lập trình cặp

Lập trình cặp truyền thống (*traditional pair programming*) gồm hai lập trình viên cộng tác bên cùng một máy trạm. Với sự xuất hiện của AI, một hướng tiếp cận lai đã nảy sinh: một lập trình viên con người làm việc song hành cùng một trợ lý AI. Cách bố trí này có thể mang lại hiệu quả đặc biệt cao, kết hợp hài hòa giữa trực giác con người và hiệu suất máy móc.

Trong mô hình ghép cặp người–AI, lập trình viên tương tác với AI để sinh các gợi ý mã nguồn đồng thời trực tiếp rà soát và tinh chỉnh đầu ra. Động lực tương tác này cho phép con người tận dụng tốc độ của AI trong việc xử lý các tác vụ lặp lại — như viết mã khung lặp lại hay sinh các ca kiểm thử — trong khi vẫn duy trì quyền giám sát để đảm bảo chất lượng và tính phù hợp của mã nguồn. Chẳng hạn, khi tích hợp một thư viện mới, lập trình viên có thể viết prompt yêu cầu AI phác thảo đoạn mã tích hợp ban đầu. Sau đó, lập trình viên rà soát gợi ý của AI, đối chiếu chéo với tài liệu chính thức để xác minh độ chính xác. Quy trình này không chỉ tăng tốc phát triển mà còn thúc đẩy việc tiếp thu tri thức, vì lập trình viên tương tác sâu với cả đầu ra của AI lẫn những ngóc ngách tinh tế của thư viện đó.

Hãy so sánh mô hình này với lập trình cặp truyền thống giữa người với người:

- **Ghép cặp người–AI** mang lại tốc độ sinh mã nhanh chóng và xử lý hiệu quả các tác vụ đơn điệu. Nó đặc biệt hữu ích cho các lập trình viên độc lập hoặc khi nguồn lực của nhóm còn hạn chế.
- **Ghép cặp người–người** tỏa sáng trong các kịch bản giải quyết bài toán phức tạp, nơi sự thấu hiểu tinh tế và quá trình động não cộng tác là yếu tố thiết yếu. Nó nuôi dưỡng tinh thần đồng sở hữu và khả năng am hiểu mã nguồn chung của cả tập thể.

Cả hai hướng tiếp cận đều có giá trị riêng, và lựa chọn của bạn có thể dựa trên độ phức tạp của dự án, mức độ sẵn có của nguồn lực cũng như các mục tiêu cụ thể của quy trình phát triển.

#### Các thực hành tốt nhất khi lập trình cặp cùng AI

Để tối đa hóa lợi ích từ phát triển phần mềm có sự hỗ trợ của AI, hãy cân nhắc những thực hành sau:

- **Khởi tạo phiên AI mới cho các tác vụ tách biệt:** Điều này giúp giữ ngữ cảnh mạch lạc và đảm bảo các gợi ý của AI bám sát tác vụ cụ thể đang làm.
- **Giữ các prompt tập trung và súc tích:** Việc cung cấp chỉ dẫn rõ ràng và cụ thể sẽ nâng cao chất lượng đầu ra của AI.
- **Rà soát và commit thay đổi thường xuyên:** Việc tích hợp và kiểm thử mã do AI sinh ra một cách đều đặn giúp phát hiện vấn đề sớm và duy trì đà tiến độ cho dự án.
- **Duy trì vòng phản hồi khép kín chặt chẽ:** Liên tục đánh giá các đóng góp của AI, đưa ra chỉnh sửa hoặc tinh chỉnh kịp thời khi cần để định hướng và cải thiện các gợi ý tiếp theo của nó.

### AI đóng vai trò người thẩm định

Vượt ra ngoài phạm vi sinh mã, AI có thể đóng vai trò một người thẩm định (*validator*) đầy giá trị, hỗ trợ đắc lực cho công tác rà soát mã nguồn và đảm bảo chất lượng. Các công cụ AI có thể phân tích mã nguồn để tìm lỗi tiềm ẩn, lỗ hổng bảo mật và mức độ tuân thủ các thực hành chuẩn mực. Chẳng hạn, những nền tảng như DeepCode hay trình kiểm tra mã bằng AI của Snyk có thể phát hiện các vấn đề như thiếu khâu làm sạch dữ liệu đầu vào (*input sanitization*) hoặc cấu hình thiếu an toàn, mang lại những gợi ý hành động thiết thực ngay trong môi trường phát triển.

Những nền tảng như Qodo và TestGPT có thể tự động sinh ra các ca kiểm thử, đảm bảo độ bao phủ rộng hơn và giảm bớt công sức thủ công. Và nhiều công cụ AI còn hỗ trợ giám sát hiệu năng ứng dụng, phát hiện những bất thường có thể báo hiệu vấn đề tiềm ẩn bên dưới. Bằng cách tích hợp các bộ thẩm định AI vào quy trình phát triển, các đội ngũ có thể nâng cao chất lượng mã nguồn, giảm thiểu xác suất phát sinh khiếm khuyết và đảm bảo tuân thủ các tiêu chuẩn bảo mật. Cách tiếp cận thẩm định chủ động này bổ trợ cho sự giám sát của con người, tạo nên phần mềm vững chắc và đáng tin cậy hơn. Những công cụ này nâng cao hiệu suất và tính hiệu quả của quy trình đảm bảo chất lượng (QA) bằng cách gánh vác các tác vụ lặp lại và tốn thời gian, giải phóng cho các kiểm thử viên con người tập trung vào những khía cạnh phức tạp và tinh tế hơn của QA.

Việc đưa AI vào quy trình phát triển, dù ở vai trò bạn lập trình cặp hay người thẩm định, đều mở ra cơ hội nâng cao năng suất và chất lượng mã nguồn. Bằng cách tích hợp khéo léo các công cụ này, lập trình viên có thể khai thác thế mạnh của cả trí tuệ con người lẫn trí tuệ nhân tạo. Để tối đa hóa lợi ích từ năng lực của cả AI và con người trong QA, tôi khuyến nghị một vài thực hành tốt nhất sau:

- Dùng AI cho các đánh giá sơ bộ và quét kiểm tra bước đầu nhằm phát hiện những vấn đề hiển nhiên.
- Ưu tiên sự rà soát của con người đối với các khu vực trọng yếu, chẳng hạn như các chức năng phức tạp, trải nghiệm người dùng và những chỗ AI bộc lộ giới hạn.
- Nuôi dưỡng một môi trường cộng tác liên tục, nơi công cụ AI và kiểm thử viên con người phối hợp nhịp nhàng cùng nhau, với các vòng phản hồi xuyên suốt nhằm cải thiện cả hiệu suất của AI lẫn khả năng ra quyết định của con người.

## Những quy tắc vàng của Vibe Coding

Dù vibe coding mang lại tốc độ và sự tự do sáng tạo chưa từng có trong phát triển phần mềm, chính tính linh hoạt đó lại đòi hỏi một phương pháp tiếp cận có cấu trúc để đảm bảo chất lượng nhất quán và sự gắn kết của đội ngũ. Bản chất nhanh chóng, trực quan của phát triển phần mềm có sự hỗ trợ của AI có thể nhanh chóng dẫn đến hỗn loạn nếu thiếu những nguyên tắc dẫn đường rõ ràng nhằm cân bằng giữa khám phá sáng tạo và kỷ luật kỹ thuật.

Những quy tắc vàng này được đúc kết từ kinh nghiệm tập thể của các đội ngũ đã tích hợp thành công vibe coding vào quy trình làm việc của họ. Chúng đại diện cho những bài học xương máu về nơi AI tỏa sáng, nơi nó vấp ngã, và cách óc phán đoán của con người vẫn giữ vai trò cốt yếu xuyên suốt quy trình. Thay vì trói buộc sự sáng tạo, những nguyên tắc này kiến tạo một khung hành động để các đội ngũ tự tin thử nghiệm mà vẫn duy trì các tiêu chuẩn cần thiết cho phần mềm sẵn sàng vận hành thực tế.

Các quy tắc này giải quyết ba chiều kích tối quan trọng của vibe coding: sự tương tác giữa con người và AI, việc tích hợp mã do AI sinh ra vào các hệ thống hiện hữu, và việc vun đắp các thực hành đội ngũ nhằm hỗ trợ phát triển phần mềm có sự hỗ trợ của AI một cách bền vững. Bằng cách tuân thủ những nguyên tắc hướng dẫn này, các đội ngũ có thể khai thác sức mạnh chuyển đổi của vibe coding đồng thời tránh được những cái bẫy phổ biến dẫn tới *nợ kỹ thuật*, lỗ hổng bảo mật hay những codebase không thể bảo trì nổi:

- **Hãy cụ thể và rõ ràng về điều bạn muốn:** Diễn đạt mạch lạc các yêu cầu, tác vụ và kết quả mong đợi khi tương tác với AI. Prompt chính xác sẽ mang lại kết quả chính xác.
- **Luôn đối chiếu đầu ra của AI với ý định của bạn:** Mã nguồn do AI sinh ra phải luôn được kiểm chứng lại dựa trên mục tiêu ban đầu của bạn. Hãy xác minh chức năng, logic và mức độ phù hợp trước khi chấp nhận.
- **Đối xử với AI như một lập trình viên mới vào nghề (có giám sát):** Hãy xem đầu ra của AI như các bản nháp đòi hỏi sự giám sát cẩn trọng của bạn. Đưa ra phản hồi, tinh chỉnh và đảm bảo chất lượng cũng như tính đúng đắn.
- **Dùng AI để mở rộng năng lực, đừng thay thế tư duy của bạn:** Tận dụng AI để tự động hóa các tác vụ thường nhật hoặc phức tạp, nhưng luôn giữ trạng thái chủ động tham gia vào quá trình giải quyết vấn đề và ra quyết định.
- **Phối hợp từ trước trong đội ngũ trước khi sinh mã:** Thống nhất với nhóm về các tiêu chuẩn sử dụng AI, kỳ vọng về mã nguồn và thực hành chung trước khi bắt tay vào phát triển dựa trên AI.
- **Coi việc sử dụng AI là một phần bình thường của cuộc trao đổi kỹ thuật:** Thường xuyên thảo luận với đội ngũ về các trải nghiệm, kỹ thuật, thành công và cạm bẫy khi dùng AI. Bình thường hóa AI như một công cụ nữa phục vụ sự tiến bộ chung.
- **Cô lập các thay đổi của AI trong Git bằng những commit riêng biệt:** Xác định rõ ràng và tách bạch các thay đổi do AI sinh ra trong hệ thống quản lý phiên bản để đơn giản hóa việc rà soát, hoàn nguyên và theo dõi.
- **Đảm bảo mọi mã nguồn, dù do người hay AI viết, đều phải qua rà soát mã (code review):** Duy trì chuẩn mực nhất quán bằng cách đưa mọi đóng góp qua cùng một quy trình rà soát khắt khe, nâng cao chất lượng mã nguồn và sự thấu hiểu chung của cả nhóm.
- **Đừng hợp nhất (merge) đoạn mã mà bạn không hiểu:** Tuyệt đối không tích hợp mã do AI sinh ra trừ khi bạn hiểu thấu đáo chức năng và các hệ quả của nó. Sự thấu hiểu là yếu tố sống còn đối với khả năng bảo trì và bảo mật.
- **Ưu tiên tài liệu kỹ thuật, chú thích và tài liệu quyết định kiến trúc (ADR):** Ghi chép rõ ràng lý do đằng sau, chức năng và ngữ cảnh của đoạn mã do AI sinh ra. Tài liệu tốt đảm bảo sự sáng rõ dài lâu và giảm thiểu nợ kỹ thuật trong tương lai.
- **Chia sẻ và tái sử dụng các prompt hiệu quả:** Lưu lại những prompt mang lại đầu ra AI chất lượng cao. Duy trì một kho lưu trữ các prompt đã được kiểm chứng để tinh gọn những lần tương tác sau và tăng cường tính nhất quán.
- **Định kỳ nhìn lại và cải tiến:** Rà soát và tinh chỉnh quy trình phát triển cùng AI theo định kỳ. Vận dụng những đúc kết từ kinh nghiệm quá khứ để liên tục nâng cấp cách tiếp cận của đội ngũ.

Bằng cách tuân thủ những quy tắc vàng này, đội ngũ của bạn có thể khai thác AI một cách hiệu quả, gia tăng năng suất mà vẫn giữ trọn sự sáng rõ, chất lượng và quyền kiểm soát.

## Tóm tắt và các bước tiếp theo

Vấn đề 70% định hình thực trạng hiện nay của phát triển phần mềm có sự hỗ trợ của AI: các công cụ này xuất sắc trong việc sinh mã khung lặp lại và các hàm thường nhật, nhưng lại chật vật ở 30% cuối cùng bao gồm các trường hợp biên, quyết định kiến trúc và độ sẵn sàng cho môi trường thực tế. Chúng ta đã nhận diện hai mô thức sử dụng chính — nhóm khởi dựng nhanh chóng xây dựng MVP, và nhóm lặp tiến tích hợp AI vào quy trình làm việc hằng ngày — cùng với các mô thức thất bại phổ biến như phản mẫu “hai bước lùi” và “cái bẫy chất lượng bản demo”, nơi những bản mẫu hào nhoáng đổ sập dưới áp lực thực tế.

Ba mô thức quy trình làm việc đã chứng minh hiệu quả gồm: AI đóng vai trò người soạn thảo đầu tiên (sinh mã rồi tinh chỉnh), AI đóng vai trò bạn lập trình cặp (cộng tác liên tục), và AI đóng vai trò người thẩm định (mã do con người viết kết hợp với phân tích của AI). Những quy tắc vàng của vibe coding cung cấp các rào chắn an toàn thiết yếu, nhấn mạnh giao tiếp rõ ràng, kiểm chứng kỹ lưỡng, phối hợp đội ngũ và yêu cầu không thể thương lượng là phải hiểu mọi dòng mã trước khi merge.

Mỗi lập trình viên nên chọn một mô thức quy trình làm việc để thử nghiệm một cách có hệ thống đồng thời áp dụng các quy tắc vàng vào thực hành hằng ngày. Hãy tập trung phát triển những kỹ năng bền vững được đề cập trong Chương 4: thiết kế hệ thống, gỡ lỗi và kiến trúc — thay vì cạnh tranh với AI trong việc gõ mã. Các đội ngũ cần thiết lập tiêu chuẩn sử dụng AI, xây dựng kho lưu trữ dùng chung cho các prompt hiệu quả, và lồng ghép các cân nhắc về AI vào những thực hành Agile sẵn có. Việc chia sẻ kiến thức đều đặn về những thành công lẫn cạm bẫy sẽ giúp đội ngũ né tránh các cái bẫy quen thuộc trong khi tối đa hóa lợi ích của AI.

Khi các tác nhân lập trình AI tự chủ dần xuất hiện, vai trò của con người sẽ dịch chuyển sang giám sát kiến trúc và ra quyết định chiến lược. Chương tiếp theo sẽ khám phá cách phát huy tối đa sự đóng góp không thể thay thế này của con người, giúp kỹ sư ở mọi cấp độ phát triển rực rỡ với tư cách đối tác của những hệ thống AI ngày càng thiện chiến, thay vì trở thành đối thủ của chúng.

[^1]: Chương này được phát triển từ một bài tiểu luận đăng lần đầu trên bản tin Substack của tôi. Xem Addy Osmani, “The 70% Problem: Hard Truths About AI-Assisted Coding”, *Elevate with Addy Osmani*, ngày 4 tháng 12 năm 2024.
