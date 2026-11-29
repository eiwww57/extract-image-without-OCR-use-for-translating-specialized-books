# Chương 9. Những hàm ý đạo đức của Vibe Coding

Khi phát triển phần mềm có sự hỗ trợ của AI ngày càng trở nên phổ biến, việc giải quyết các hàm ý đạo đức và xã hội của mô hình mới này là điều tối quan trọng. Chương này tạm lùi lại khỏi các chi tiết kỹ thuật để nhìn nhận *vibe coding* qua lăng kính đạo đức: những phương pháp phát triển mới mẻ này có thể rất hiệu quả, nhưng chúng cũng cần được triển khai một cách có trách nhiệm để mang lại lợi ích cho từng cá nhân và toàn xã hội.

Tôi bắt đầu bằng những câu hỏi về *sở hữu trí tuệ (intellectual property - IP)*. Ai là người sở hữu mã nguồn do AI sinh ra, và liệu việc sử dụng các đầu ra AI có thể bắt nguồn từ mã nguồn mở mà không ghi công có được phép hay không? Từ đó, tôi xem xét đến vấn đề thiên kiến và sự công bằng. Tính minh bạch là một trọng tâm khác: liệu lập trình viên có nên công khai những phần nào trong *cơ sở mã nguồn (codebase)* được tạo ra bởi AI, và các đội ngũ có thể đảm bảo trách nhiệm giải trình đối với chất lượng mã nguồn cũng như lỗi phát sinh bằng cách nào? Tôi phác thảo các thực hành phát triển có trách nhiệm khi sử dụng AI, từ việc thiết lập tính minh bạch và trách nhiệm giải trình, tránh đưa dữ liệu nhạy cảm vào *câu lệnh (prompt)*, cho đến việc đảm bảo khả năng tiếp cận và tính hòa nhập. Chương sách khép lại bằng một bộ hướng dẫn sử dụng các công cụ AI một cách có trách nhiệm.

> **Tuyên bố miễn trừ trách nhiệm pháp lý (Legal Disclaimer):** Phần sau đây đề cập đến những vấn đề pháp lý phức tạp, đặc biệt liên quan đến luật bản quyền và sở hữu trí tuệ, chủ yếu dưới góc nhìn pháp luật Hoa Kỳ. Các hệ thống pháp lý và cách diễn giải luật trên toàn thế giới vẫn đang tiếp tục biến đổi, nhất là đối với trí tuệ nhân tạo. Thông tin này chỉ nhằm mục đích giáo dục, tham khảo và không cấu thành lời khuyên pháp lý. Bạn nên tham vấn một luật sư chuyên ngành sở hữu trí tuệ đủ thẩm quyền trước khi đưa ra bất kỳ quyết định nào dựa trên thông tin này, đặc biệt nếu bạn có lo ngại về quyền sở hữu hoặc cấp phép đối với mã nguồn do bạn hoặc một công cụ AI tạo ra.

## Những cân nhắc về Sở hữu trí tuệ

Ai là chủ sở hữu mã nguồn do AI sinh ra? Và việc sử dụng nó có tôn trọng giấy phép cũng như bản quyền của tài liệu nguồn nơi AI được huấn luyện hay không? Các mô hình AI như GPT đã được huấn luyện trên khối lượng mã nguồn khổng lồ từ internet, bao gồm các kho lưu trữ *mã nguồn mở (open source)* với nhiều loại giấy phép khác nhau (MIT, GPL, Apache, v.v.). Nếu AI sinh ra một đoạn mã rất giống (hoặc y hệt) đoạn mã từ một dự án mang giấy phép GPL, việc đưa đoạn mã đó vào một codebase độc quyền có thể vô tình vi phạm giấy phép GPL — vốn thường yêu cầu phải chia sẻ mã phái sinh.

Theo các chuẩn mực mã nguồn mở và nguyên tắc bản quyền chung, những đoạn mã nhỏ chỉ vài dòng có thể không đủ điều kiện bảo hộ bản quyền nếu chúng thiếu tính nguyên bản cần thiết để được xem là một tác phẩm sáng tạo độc lập, hoặc việc sử dụng chúng có khả năng được coi là *de minimis* (quá nhỏ nhặt để cấu thành mối quan ngại pháp lý). Tuy nhiên, bất kỳ phần mã nào có quy mô đáng kể hoặc thể hiện một lựa chọn sáng tạo độc đáo đều có khả năng cao được bảo hộ bởi luật bản quyền. Điều cốt yếu cần hiểu là “mã nguồn mở” không đồng nghĩa với “phạm vi công cộng” (*public domain*). Theo mặc định, mọi tác phẩm sáng tạo — bao gồm cả mã nguồn — đều thuộc bản quyền độc quyền của tác giả. Các giấy phép mã nguồn mở chỉ trao một số quyền hạn tường minh mà nếu thiếu chúng, luật bản quyền sẽ nghiêm cấm.

Nếu bạn muốn tìm hiểu thêm về các chuẩn mực mã nguồn mở, những điểm khởi đầu tốt bao gồm:

*The Open Source Initiative (OSI)*
: OSI định nghĩa và thúc đẩy phần mềm mã nguồn mở, duy trì Định nghĩa Mã nguồn mở (*Open Source Definition*), đồng thời phê duyệt các giấy phép đáp ứng tiêu chí của tổ chức.

*The Free Software Foundation (FSF)*
: FSF vận động cho “phần mềm tự do” (*free software* — có sự giao thoa mạnh mẽ với các nguyên tắc mã nguồn mở) và là đơn vị quản lý các giấy phép như GNU General Public License (GPL).

*Tài liệu riêng của từng dự án*
: Các dự án mã nguồn mở riêng lẻ thường đi kèm tệp `LICENSE`, tệp `README` và hướng dẫn `CONTRIBUTING` nêu chi tiết các điều khoản sử dụng và đóng góp cho dự án cụ thể đó.

*Tài nguyên cộng đồng và pháp lý*
: Các trang web như GitHub cung cấp kho tài liệu phong phú cùng nhiều thảo luận về thực hành mã nguồn mở. Các tổ chức như Linux Foundation và những trang thông tin pháp lý cũng cung cấp tài nguyên giá trị về tuân thủ mã nguồn mở và các khía cạnh pháp lý liên quan.

Câu hỏi liệu việc sử dụng các đoạn mã nhỏ có chồng lấn với học thuyết *sử dụng hợp lý (fair use)* (tại Hoa Kỳ; gọi là *fair dealing* tại nhiều khu vực tài phán khác) hay không rất phức tạp và phụ thuộc nặng nề vào tình tiết thực tế. Học thuyết sử dụng hợp lý cho phép dùng có giới hạn tài liệu có bản quyền mà không cần xin phép cho các mục đích như phê bình, bình luận, đưa tin báo chí, giảng dạy, học thuật hoặc nghiên cứu. Tòa án Hoa Kỳ thường xem xét bốn yếu tố để xác định tính hợp lý:

- Mục đích và tính chất của việc sử dụng (thương mại so với phi lợi nhuận, chuyển hóa so với sao chép nguyên bản)
- Bản chất của tác phẩm được bảo hộ bản quyền (mang tính sáng tạo cao so với thông tin thuần túy)
- Khối lượng và mức độ đáng kể của phần được sử dụng so với toàn bộ tác phẩm được bảo hộ
- Tác động của việc sử dụng đối với thị trường tiềm năng hoặc giá trị của tác phẩm được bảo hộ

Dù một số người có thể lập luận rằng việc sao chép những đoạn mã chức năng rất nhỏ để đảm bảo khả năng tương tác hoặc tiếp cận các ý tưởng không thuộc phạm vi bản quyền có thể nằm trong diện sử dụng hợp lý — nhất là khi việc sử dụng mang tính chuyển hóa — nhưng đây vẫn chưa phải là vùng pháp lý ngã ngũ đối với mã nguồn, và không có một con số dòng mã thống nhất nào chắc chắn được xem là “sử dụng hợp lý” hay *de minimis*. Hướng đi an toàn nhất thường là xin phép hoặc hiểu rõ ý tưởng cốt lõi rồi tự viết lại mã theo cách của riêng bạn.

Án lệ của Tòa án Tối cao Hoa Kỳ *Google LLC v. Oracle America, Inc.* từng giải quyết vấn đề sử dụng hợp lý trong bối cảnh các API phần mềm, phán quyết rằng việc Google tái triển khai mã khai báo Java API là sử dụng hợp lý; tuy nhiên, đây là một phán quyết đặc thù và phức tạp chỉ tập trung vào phần khai báo API chứ không áp dụng cho mọi loại mã nguồn. Nhìn chung, người ta hiểu rằng luật bản quyền bảo hộ *cách thức biểu đạt cụ thể* của một ý tưởng, chứ không bảo hộ chính ý tưởng, quy trình hay phương thức vận hành đó.

Thông thường, lập trình viên sử dụng AI được xem là “tác giả” theo nghĩa AI là một công cụ, tương tự như trình biên dịch hay phần mềm soạn thảo văn bản. Do đó, nếu mã nguồn được sinh ra trong bối cảnh công việc, công ty của lập trình viên nhiều khả năng sẽ sở hữu đoạn mã do lập trình viên tạo ra bằng công cụ đó, tùy thuộc vào điều khoản dịch vụ của công cụ AI và các vấn đề IP tiềm ẩn. Tuy nhiên, điều khoản dịch vụ (*terms of service - ToS*) của các công cụ AI giữ vai trò then chốt. Hầu hết các ToS đều trao cho người dùng quyền đối với đầu ra mà họ tạo ra. Chẳng hạn, ToS của OpenAI tuyên bố: “Bạn sở hữu các đầu ra mà bạn tạo ra với GPT-4, bao gồm cả mã nguồn.” Dẫu vậy, “quyền sở hữu” này cần được cân nhắc thấu đáo. Nó nhìn chung có nghĩa là nhà cung cấp AI không tuyên bố quyền sở hữu đối với những gì bạn tạo ra bằng công cụ của họ. Nhưng điều này giả định rằng bạn có quyền đối với dữ liệu đầu vào bạn cung cấp, và nó không tự động đồng nghĩa rằng bản thân đầu ra đó đủ điều kiện được bảo hộ bản quyền hay hoàn toàn miễn nhiễm trước các khiếu nại sở hữu trí tuệ từ bên thứ ba.

Nếu bạn đưa mã nguồn gốc của chính mình vào công cụ để chỉnh sửa hoặc mở rộng, đầu ra nhiều khả năng thuộc về bạn (hoặc chủ lao động của bạn), một lần nữa vẫn phụ thuộc vào cách AI xử lý nó và những gì nó tích hợp từ dữ liệu huấn luyện. Nhưng nếu bạn đưa mã nguồn có bản quyền của người khác vào để sửa lỗi hoặc chuyển đổi, đầu ra có thể bị xem là một *tác phẩm phái sinh (derivative work)* của mã nguồn bên thứ ba đó. Tại Hoa Kỳ và nhiều hệ thống pháp lý khác, việc liệu đầu ra do AI sinh ra vốn tương đồng đáng kể với dữ liệu huấn luyện, hay đầu ra dựa trên đầu vào có bản quyền, có cấu thành tác phẩm phái sinh hay không vẫn là chủ đề tranh luận pháp lý tiếp diễn và chưa có sự rõ ràng tuyệt đối. Đừng nạp những khối lớn mã nguồn có bản quyền không thuộc về bạn (hoặc chưa được cấp phép phù hợp) vào một công cụ AI, bởi đầu ra có thể bị coi là tác phẩm phái sinh và do đó chịu sự ràng buộc bởi giấy phép của mã nguồn có bản quyền gốc kia. Trước những bất định này, để an toàn, hãy đối xử với mã nguồn do AI sinh ra như thể nó đang nằm dưới một giấy phép mơ hồ, và chỉ sử dụng nó nếu bạn chắc chắn rằng nó không xâm phạm bản quyền hiện hữu cũng như bạn có thể tuân thủ mọi nghĩa vụ giấy phép mã nguồn mở tiềm tàng.

Về tình trạng bản quyền của chính đầu ra AI, Văn phòng Bản quyền Hoa Kỳ (*US Copyright Office*) đã tuyên bố rằng các tác phẩm được tạo ra hoàn toàn bởi AI mà không có sự đóng góp tác quyền đủ lớn từ con người thì không được bảo hộ bản quyền. Nếu con người chỉnh sửa hoặc sắp xếp tài liệu do AI tạo ra một cách sáng tạo và đáng kể, phần đóng góp của con người đó có thể được bảo hộ bản quyền, nhưng các yếu tố do AI tạo ra đứng riêng lẻ thì không. Vì thế, sẽ khôn ngoan hơn nếu giả định rằng các đầu ra thuần túy do AI tạo ra có thể không thuộc bản quyền của bất kỳ ai, hoặc bản quyền chỉ mở rộng tới phần đóng góp sáng tạo của con người.

Đây không phải là một nỗi lo giả định. Trên thực tế, các cuộc tranh luận pháp lý vẫn đang diễn ra sôi nổi. Một vụ kiện tập thể đình đám, *Doe v. GitHub, Inc.*, đã được đệ đơn chống lại GitHub, Microsoft và OpenAI với cáo buộc GitHub Copilot tạo ra mã nguồn quá giống với mã nguồn mở có giấy phép mà không ghi công đúng cách hay tuân thủ các điều khoản giấy phép. Dù một số yêu cầu khởi kiện trong vụ án này đã bị bác bỏ hoặc đang trong quá trình kháng cáo (tính đến giữa năm 2025, vụ việc vẫn còn các thủ tục tố tụng tiếp diễn, bao gồm đơn kháng cáo lên Tòa Phúc thẩm Khu vực Chín liên quan đến các khiếu nại theo Đạo luật Bản quyền Thiên niên kỷ Kỹ thuật số — DMCA — và các khiếu nại vi phạm hợp đồng còn lại), nó làm nổi bật một mối lo có thật: AI có thể — và đôi khi thực sự — nhả lại nguyên si hoặc diễn giải gần sát với mã nguồn có bản quyền từ dữ liệu huấn luyện của nó.[^1]

Một nghiên cứu cũ hơn (nhưng vẫn còn nguyên giá trị và sau này đã được củng cố) do chính GitHub thực hiện cũng ghi nhận rằng trong một số trường hợp, đầu ra của Copilot bao gồm các gợi ý khớp với dữ liệu huấn luyện, thậm chí có những trường hợp hiếm hoi trùng khớp nguyên văn các đoạn mã dài. Dù phần lớn công cụ AI được thiết kế để tránh sao chép trực tiếp, trên diện rộng các đoạn mã có thể định danh trừ khi được yêu cầu cụ thể bằng prompt hoặc khi xử lý các thuật toán rất tiêu chuẩn, rủi ro vẫn luôn hiện hữu.

Hơn nữa, mối lo không chỉ giới hạn ở mã nguồn mở; hàng loạt vụ kiện đã được các tác giả, nghệ sĩ và công ty truyền thông đệ trình, cáo buộc rằng tài sản trí tuệ thuộc sở hữu tư nhân và được bảo hộ bản quyền đầy đủ của họ đã bị sử dụng mà không có sự cho phép hay đền bù để huấn luyện các *mô hình ngôn ngữ lớn (LLM)* cùng những hệ thống AI tạo sinh khác. Thách thức với mã nguồn độc quyền nằm ở chỗ: không giống như mã nguồn mở, nó thường không hiển thị công khai, khiến người dùng cuối khó xác minh liệu đầu ra của AI có vô tình giống với mã nguồn riêng tư đó hay không. Tuy vậy, thực hành đạo đức và thận trọng là hãy hành xử như thể mọi đoạn mã bạn chấp nhận từ công cụ AI đều thuộc trách nhiệm của chính bạn. Hãy rà soát, kiểm thử và hiểu thấu đáo bất kỳ đoạn mã do AI sinh ra nào trước khi tích hợp vào dự án của bạn, đồng thời đảm bảo việc sử dụng nó tuân thủ mọi giấy phép và luật bản quyền hiện hành.

### Phải làm gì khi nhận được đầu ra đáng ngờ

Nếu đầu ra của AI có vẻ giống một bản sao nguyên văn hoặc gần như nguyên văn của mã nguồn đã biết (đặc biệt nếu nó chứa các chú thích đặc trưng hoặc tên tác giả), hãy xử lý hết sức cẩn trọng. Cân nhắc chạy kiểm tra mức độ tương đồng bằng công cụ phát hiện đạo văn, hoặc tìm kiếm trên web các chuỗi ký tự độc nhất để xem có kết quả trùng khớp nào cho thấy sự sao chép hay không. Một nguyên tắc khác cần tuân theo là *When in doubt, leave it out* (Khi còn nghi ngờ, hãy loại bỏ). Hoặc tránh sử dụng đầu ra đó, hoặc đảm bảo nó nằm dưới một giấy phép tương thích và ghi công đầy đủ nếu được yêu cầu.

Chẳng hạn, nếu Copilot đưa ra phần triển khai một thuật toán nổi tiếng mà bạn nhận ra từ Stack Overflow hoặc một dự án mã nguồn mở, hãy trích dẫn nguồn hoặc tự viết lại theo cách của bạn, dùng câu trả lời của AI làm chỉ dẫn tham khảo chứ không sao chép nguyên văn. Nếu bạn nghi ngờ đầu ra khớp với giải pháp của một thư viện sẵn có, hãy cân nhắc đưa thẳng thư viện đó vào dự án (kèm giấy phép phù hợp). Bạn cũng có thể viết prompt yêu cầu AI: *Vui lòng cung cấp một phần triển khai nguyên bản thay vì sao chép từ thư viện*. Khi đó nó có thể tổng hợp ra một giải pháp độc đáo hơn. (Không có gì đảm bảo nó sẽ hoàn toàn không chịu ảnh hưởng từ mã huấn luyện, nhưng ít nhất nó sẽ cố gắng không sao chép thẳng thừng.)

Khía cạnh đạo đức ở đây còn chạm tới việc không dùng AI để cố tình xóa bỏ ghi công. Ví dụ, thật vô đạo đức nếu bạn sao chép mã từ Stack Overflow thông qua AI mà không ghi công nhằm lách quy định phải dẫn nguồn câu trả lời. Điều đó làm xói mòn niềm tin trong hệ sinh thái tri thức mở. Tốt hơn hết là tích hợp tài liệu với sự ghi công chuẩn mực. Tùy vào hoàn cảnh, điều đó có thể bao gồm:

- Nếu AI viết ra một dòng chú thích mã từ nguồn nào đó có tên tác giả (chẳng hạn sao chép một đoạn mã có dòng chú thích “John Doe 2018”), bạn nên giữ nguyên chú thích đó hoặc chuyển nó sang một mục ghi công phù hợp kèm trích dẫn đầy đủ thay vì xóa đi. Điều đó thể hiện sự tôn trọng công lao của tác giả gốc.
- Nếu AI cung cấp một giải pháp mà bạn biết bắt nguồn từ một thuật toán hoặc đoạn mã danh tiếng, hãy trích dẫn nguồn đó hệt như cách bạn vẫn làm nếu tự mình tra cứu.
- Nếu công cụ AI tạo ra thứ gì đó có tính sáng tạo rõ rệt (như một cách tiếp cận độc đáo hoặc văn bản tài liệu), hãy ghi nhận đóng góp của nó. Dù AI không có quyền tác giả, đây là câu chuyện về sự minh bạch (và có lẽ là một cái gật đầu ghi nhận công nghệ).

Một số giấy phép mã nguồn mở (như MIT) đủ thông thoáng để việc đưa mã sao chép vào kèm ghi công đã đáp ứng điều khoản giấy phép. Những giấy phép khác, như GPL hoặc AGPL, sẽ “lây lan” sang toàn bộ codebase của bạn nếu bạn nhúng đoạn mã đó vào — điều hoàn toàn không mong muốn đối với các dự án đóng. Nói ngắn gọn: nếu bạn nghi ngờ AI đã đưa cho bạn thứ có thể gây rắc rối về IP, hãy tránh sử dụng nó hoặc chuyển hóa nó đủ sâu để đảm bảo bạn tuân thủ mọi giấy phép khả dĩ.

### Những vùng xám pháp lý

Ngay cả khi tôi đang viết những dòng này, các công cụ AI vẫn tiếp tục làm nảy sinh những câu hỏi mới về IP, bản quyền và đạo đức. Chẳng hạn:

- Nếu quá trình vibe coding của bạn bao gồm việc dùng AI để sinh ra các tài nguyên phi mã nguồn như văn bản tài liệu, tệp cấu hình hoặc hình ảnh, những câu hỏi IP tương tự cũng xuất hiện. Ví dụ, nếu bạn tạo một hình biểu tượng (*icon*) thông qua công cụ AI được huấn luyện trên các hình ảnh có bản quyền, ai sẽ là chủ sở hữu hình ảnh mới đó?
- Nếu AI viết một phần đáng kể trong sản phẩm phần mềm, liệu các tác giả gốc của những đoạn mã mà AI từng học có nên được ghi công hay không?
- Liệu có ai đó có thể khiếu nại rằng mã nguồn do AI sinh ra của bạn xâm phạm bản quyền của họ vì trông nó giống mã của họ không? Nếu những phân đoạn có độ dài đáng kể có khả năng trùng khớp y hệt, đây chính là lúc cần đến việc kiểm tra tương đồng.

Đang nổi lên một quan điểm rằng các công ty AI có thể cần triển khai bộ lọc tôn trọng giấy phép hoặc cho phép các đội ngũ từ chối (*opt out*) việc mã nguồn của họ bị đưa vào dữ liệu huấn luyện AI. Mọi thứ vẫn đang tiến hóa, nhưng các lập trình viên trực tiếp làm việc ngoài thực tế nên hành động thận trọng để không xâm phạm quyền lợi của người khác.

Sẽ cần thời gian để tòa án phân xử rạch ròi mọi vấn đề pháp lý, nhưng trong lúc chờ đợi, sự trung thực trí tuệ và lòng tôn trọng phải là kim chỉ nam cho chúng ta. Nếu AI sử dụng một thuật toán đã biết từ một bài báo khoa học được công bố, hãy trích dẫn bài báo đó trong phần chú thích. Nếu nó dùng một đoạn mã hỗ trợ mã nguồn mở phổ biến, hãy ghi công dự án ấy. Đây là chuyện tôn trọng quyền tác giả. Nếu bạn nhận ra nguồn gốc của một thứ gì đó, hãy nghiêng về phía chủ động ghi công. Đó là một thực hành tốt giúp nuôi dưỡng sự minh bạch.

Hãy nhớ rằng bên dưới bề mặt, tri thức của AI đến từ hàng nghìn lập trình viên đã công khai chia sẻ mã nguồn của mình. Về mặt đạo đức, ngành công nghiệp phần mềm nợ cộng đồng đó sự tôn trọng trong việc gìn giữ các giấy phép và chuẩn mực mã nguồn mở. Hãy trao ghi công xứng đáng cho đúng người và đừng lạm dụng công sức của người khác dưới vỏ bọc “AI viết đấy, đâu phải tôi”.

## Tính minh bạch và Ghi công

*Tính minh bạch (transparency)* đề cập đến việc cởi mở về sự hiện diện của AI trong quy trình phát triển và đầu ra của bạn, còn *ghi công (attribution)* đề cập đến việc trao sự công nhận xứng đáng khi mã nguồn bắt nguồn từ AI xuất phát từ những nguồn có thể định danh.

Tính minh bạch rất quan trọng vì mục tiêu trách nhiệm giải trình. Ví dụ, nếu mã nguồn do AI sinh ra làm phát sinh một lỗi phần mềm hay lỗ hổng bảo mật, việc minh bạch rằng “đoạn mã này do AI gợi ý” có thể giúp bạn phân tích nguyên nhân gốc rễ — có lẽ một prompt mơ hồ cần được viết lại. Trong chú thích mã nguồn, tệp `README` của dự án hoặc tài liệu kỹ thuật, bạn có thể nêu tổng quát rằng “dự án này được xây dựng với sự hỗ trợ từ các công cụ AI như ChatGPT.” Hoặc cụ thể hơn: “Đã thêm hàm phân tích cú pháp CSV (sinh ra với sự trợ giúp của ChatGPT, sau đó được chỉnh sửa).” Việc này phần nào giống như việc ghi nhận bạn đã sử dụng các framework hay thư viện nào.

Tính minh bạch cũng là chìa khóa cho niềm tin: các bên liên quan (đội ngũ của bạn, khách hàng, người dùng cuối hoặc cơ quan quản lý ngành) có thể muốn biết phần mềm của bạn được phát triển và xác thực ra sao. Nếu có sự tham gia của AI trong quá trình sinh mã, một số bên liên quan có thể tin tưởng nó quá mức hoặc lại quá dè chừng một cách sai lầm. Sự minh bạch mở ra cuộc đối thoại về độ tin cậy: “Đúng, chúng tôi có dùng AI, nhưng chúng tôi đã kiểm thử kỹ lưỡng” hoặc “Phần này khá lắt léo — chúng tôi để AI sinh đoạn mã khởi đầu, nhưng sau đó đã tự mình xác minh lại.”

Việc ghi công cũng được kỳ vọng hoặc bắt buộc tại nhiều diễn đàn học thuật. Một số dự án mã nguồn mở hạn chế hoặc thậm chí nghiêm cấm đóng góp từ AI vì lo ngại vấn đề IP, vì vậy hãy kiểm tra hướng dẫn đóng góp (*contributor guidelines*) trước khi dùng AI. Minh bạch với các người bảo trì dự án (*maintainer*) nếu một bản vá (*patch*) được sinh bởi AI sẽ giúp họ đánh giá nó tốt hơn, nhất là khi vấn đề giấy phép là mối bận tâm.

Trên thực tế, một số ngành chịu sự quản lý nghiêm ngặt yêu cầu nhà cung cấp phần mềm phải công khai mọi hoạt động sử dụng AI phục vụ mục đích kiểm toán. Đạo luật AI của Liên minh Châu Âu (*EU AI Act*) bắt buộc phải minh bạch đối với các hệ thống ra quyết định tự động có tác động tới cá nhân (như các thuật toán chấm điểm tín dụng). Nếu vibe coding dẫn tới những hệ thống như vậy, việc thông báo cho người dùng rằng “các khuyến nghị được tạo ra tự động và có thể phản ánh các mẫu hình trong dữ liệu” trở thành một yêu cầu tất yếu cả về pháp lý lẫn đạo đức. Tương tự, nếu sản phẩm của bạn nạp dữ liệu người dùng hoặc dữ liệu độc quyền — như các đoạn mã mẫu do người dùng cung cấp — vào một mô hình AI để tinh chỉnh (*fine-tune*) nó và phục vụ quá trình phân tích, bạn có thể cần nêu rõ trong chính sách quyền riêng tư rằng dữ liệu người dùng có thể được sử dụng khi có sự cho phép nhằm cải thiện các mô hình AI (và như thường lệ, hãy tham vấn luật sư cho các vấn đề pháp lý). Tính minh bạch giao thoa với quyền riêng tư chính tại điểm này.

Nhìn chung, việc thừa nhận các công cụ và nguồn tài nguyên bạn sử dụng cũng là điều hợp đạo đức. Nếu 30% mã nguồn của bạn do Copilot sinh ra, việc đề cập điều đó trong tài liệu hoặc trao đổi nội bộ là hoàn toàn công bằng — không phải để hạ thấp vai trò của bản thân mà để trung thực về quy trình làm việc.

Một số lập trình viên có thể e ngại khi thừa nhận AI đã giúp sức, lo lắng điều đó sẽ làm giảm giá trị đóng góp hay năng lực nhìn nhận về họ, hoặc bị coi là “gian lận”. Khi vibe coding trở nên bình thường hóa hơn, định kiến này hẳn sẽ phai nhạt dần; rốt cuộc, bạn thậm chí có thể bị coi là lạc hậu nếu không tận dụng những công cụ AI sẵn có trong tầm tay. Chúng ta cần bình thường hóa AI như một công cụ — nó chẳng “gian lận” hơn việc dùng Stack Overflow hay một IDE là bao.

Ở chiều ngược lại, việc đưa ra quá nhiều lời rào trước đón sau có thể gây lo lắng không cần thiết. Nếu bạn nói với khách hàng: “Chúng tôi đã dùng AI để viết mã sản phẩm này,” họ có thể nghi ngại tính an toàn của nó (ngay cả khi điều đó xuất phát từ những hiểu lầm). Cách bạn diễn đạt rất quan trọng. Hãy nhấn mạnh các biện pháp kiểm soát chất lượng trong cùng một hơi thở: “Chúng tôi đã sử dụng các trợ lý lập trình tiên tiến để đẩy nhanh tiến độ phát triển, và toàn bộ mã nguồn do AI sinh ra đều được rà soát và kiểm thử gắt gao nhằm đáp ứng các tiêu chuẩn chất lượng của chúng tôi.”

Tóm lại, tính minh bạch và ghi công nuôi dưỡng niềm tin và các giá trị cộng đồng. Chúng đảm bảo công lao được trả về đúng các nhà sáng tạo con người và chúng ta luôn trung thực về cách phần mềm của mình được kiến tạo. Điều đó tựa như một người nghệ sĩ liệt kê công cụ hoặc nguồn cảm hứng của họ; nó không làm giảm giá trị tác phẩm nghệ thuật mà đặt tác phẩm vào đúng bối cảnh. Nếu bạn cũng như tôi, mong muốn vibe coding được chấp nhận rộng rãi, thì việc cởi mở về cách sử dụng AI và cách bạn giảm thiểu rủi ro của nó là vô cùng quan trọng.

## Thiên kiến và Công bằng

Như bạn đã biết rõ đến thời điểm này của cuốn sách, đầu ra của các mô hình AI phản ánh chính dữ liệu mà chúng được huấn luyện. Nếu dữ liệu đó chứa đựng thiên kiến (*bias*) hoặc các khuôn mẫu mang tính loại trừ, mô hình có thể tạo ra những đầu ra thiên lệch hoặc bất công. Bạn có thể thắc mắc: “Làm sao mã nguồn lại có thiên kiến được? Đâu phải một LLM đang đưa ra quyết định tuyển dụng hay gì đâu?” Nhưng thiên kiến có thể len lỏi vào quá trình viết mã của bạn theo những cách hết sức tinh vi:

- Mã nguồn thường phản ánh các giả định ngầm từ người tạo ra nó. Văn bản hiển thị cho người dùng hoặc nội dung do AI sinh ra có thể phản ánh thiên kiến văn hóa hoặc ngôn ngữ thiếu nhạy cảm tồn tại trong dữ liệu huấn luyện. Chẳng hạn, Tay của Microsoft — một chatbot đời đầu vào năm 2016 — từng tai tiếng vì học vẹt theo những lời lẽ phân biệt chủng tộc và miệt thị phụ nữ từ tương tác trên Twitter chỉ trong vòng vài giờ sau khi ra mắt.
- Các giả định cũng có thể thiên lệch về một chuẩn mực văn hóa cụ thể, chẳng hạn lối sống trung lưu Bắc Mỹ (như mặc định ai cũng sở hữu ô tô hoặc tiếp cận phổ cập các công nghệ nhất định). Một ví dụ điển hình về việc các giả định thiếu kiểm chứng dẫn đến sản phẩm mang tính loại trừ là phiên bản phát hành đầu tiên năm 2014 của ứng dụng Health trên Apple, vốn thiếu hẳn tính năng theo dõi chu kỳ kinh nguyệt — một thiếu sót nghiêm trọng nhiều khả năng bắt nguồn từ sự thiếu đa dạng về góc nhìn trong đội ngũ thiết kế. Ngay cả trong mã ví dụ, chú thích hay dữ liệu tổng hợp, mô hình có thể luôn dùng đại từ nam giới (*he*/*him*), vô tình củng cố thiên kiến giới.
- Ai cũng biết rằng các kho lưu trữ mã nguồn và bối cảnh phát triển phần mềm nói chung chủ yếu phản ánh góc nhìn phương Tây và cộng đồng nói tiếng Anh. Hệ quả là một AI được huấn luyện trên các kho mã này có thể bỏ sót những khía cạnh quốc tế hóa (*internationalization*) tối quan trọng, như hỗ trợ chuẩn xác Unicode và ký tự đa byte (thiết yếu cho các ngôn ngữ như tiếng Trung, tiếng Nhật, tiếng Hàn, tiếng Ả Rập, tiếng Hindi và nhiều ngôn ngữ khác dùng hệ chữ phi Latinh hoặc chữ âm tiết), hoặc nó có thể mặc định dùng các ví dụ xoay quanh tiếng Anh cho những thứ như tên kiểu dữ liệu. Lập trình viên phải chủ động mang nhận thức đó vào quá trình thiết kế và viết mã cho quốc tế hóa, ngay cả khi AI không tự giác làm điều đó.
- Khi viết thuật toán, hãy cảnh giác với một số biến nhạy cảm như chủng tộc, giới tính, độ tuổi, v.v. AI có thể không tự động đưa chúng vào trừ khi được yêu cầu, nhưng nếu nó tự bịa ra (*ảo giác - hallucination*) một số tiêu chí nào đó hoặc nếu bạn đang dùng một công cụ AI như Code Assistant trên một tập dữ liệu, hãy áp dụng các ràng buộc về công bằng (*fairness constraints*); bản thân AI sẽ không tự hiểu bối cảnh đạo đức hay pháp lý.

Vượt ra ngoài phạm vi viết mã thuần túy, các mô hình có thể phản chiếu thiên kiến dữ liệu trong chính lĩnh vực nội dung của chúng: những thiên kiến lịch sử hiện diện trong dữ liệu huấn luyện. Ví dụ, hãy xét một AI được giao viết mã cho thuật toán chấm điểm tín dụng phục vụ phê duyệt khoản vay. Tại Hoa Kỳ, các hệ thống chấm điểm tín dụng có một lịch sử được ghi nhận rõ ràng về việc phản ánh và duy trì thiên kiến chủng tộc. Những thiên kiến này bắt nguồn từ các thực hành trong quá khứ như *khoanh vùng từ chối tín dụng (redlining)* và các hình thức phân biệt đối xử có hệ thống khác, để lại hệ lụy tài chính kéo dài, đặc biệt đối với cộng đồng người Da đen và các nhóm yếu thế khác. (Xem cuốn *The Color of Law* của Richard Rothstein [Economic Policy Institute, 2017] để nắm toàn diện lịch sử các chính sách chính phủ đã phân tách cư trú tại Mỹ như thế nào.) Nếu dữ liệu huấn luyện phản ánh những thiên kiến lịch sử đó, AI có thể đưa vào các biến số mang tính phân biệt đối xử, chẳng hạn sử dụng mã bưu chính (*zip code* — vốn có thể đóng vai trò biến đại diện cho nhân khẩu học chủng tộc do sự phân tách khu dân cư) hoặc các điểm dữ liệu tưởng chừng trung tính khác nhưng lại tương quan với những đặc điểm được pháp luật bảo vệ. Nếu không được dẫn dắt đúng đắn, AI có thể tạo ra đoạn mã khiến các ngân hàng đưa ra quyết định cho vay bất công, qua đó tiếp nối những bất bình đẳng lịch sử và ảnh hưởng trực tiếp đến cuộc sống của con người thật. Những vấn đề tương tự cũng nảy sinh trong các lĩnh vực như thuật toán cảnh sát dự đoán (*predictive policing*), nơi dữ liệu bắt giữ trong lịch sử (vốn tự thân đã tiềm ẩn thiên kiến) có thể dẫn tới các hệ thống AI nhắm mục tiêu mất cân đối vào một số cộng đồng nhất định.

Tương tự, nếu bạn đang dùng các mô hình chuyên biệt (như một trợ lý lập trình AI được tinh chỉnh riêng cho phần mềm y tế chẳng hạn), hãy đảm bảo mô hình không bị khóa chặt vào những thiên kiến từ dữ liệu của lĩnh vực đó. Ví dụ, trong lịch sử, một số phác đồ y khoa từng bị thiên lệch bởi các nghiên cứu chủ yếu sử dụng đối tượng nam giới, dẫn tới chẩn đoán sai hoặc phác đồ điều trị kém hiệu quả hơn cho các giới tính khác. Nếu AI đang đề xuất mã nguồn hoặc giải pháp cho chẩn đoán y khoa, bạn cần kiểm tra chéo kỹ lưỡng để chắc chắn nó không vô tình mã hóa những thiên kiến đó vào phần mềm.

Hiện đã có các công cụ mới nổi giúp phát hiện thiên kiến trong đầu ra của AI, dù chúng phổ biến hơn ở các mô hình GPT dùng để tạo nội dung, và bản thân các nhà cung cấp AI cũng nỗ lực lọc bỏ những đầu ra thiên lệch lộ liễu hoặc độc hại. Các AI chuyên về mã nguồn hiếm khi tự phát sinh ngôn từ thù ghét, nhưng việc chúng có bộ lọc nội dung cho điều đó là rất tốt. Việc tích hợp sẵn các ràng buộc đạo đức trong nhiều công cụ AI đồng nghĩa rằng nếu người dùng cố yêu cầu AI tạo phần mềm độc hại (*malware*) hoặc thuật toán phân biệt đối xử, công cụ sẽ từ chối. Đừng cố phá vỡ những bộ lọc đó để lấy đầu ra phi đạo đức.

Dẫu vậy, có rất nhiều cách khác để nhận diện và giảm thiểu thiên kiến ở các giai đoạn khác nhau của quy trình phát triển. Chúng bao gồm:

*Kiểm thử với các ví dụ đa dạng*
: Nếu AI của bạn tạo ra các thành phần hướng tới người dùng hoặc phần logic xử lý dữ liệu liên quan đến con người, hãy kiểm thử nó với các đầu vào đa dạng. Ví dụ, nếu một đoạn mã kiểm tra biểu mẫu do AI sinh ra yêu cầu “First Name” (Tên) và “Last Name” (Họ), liệu nó có cho phép tên đơn — vốn phổ biến ở một số nền văn hóa — hay không? Nếu không, đó là một thiên kiến trong giả định. Nếu nó tạo ra tên người dùng mẫu, liệu tất cả đều có kiểu như “JohnDoe” không? Nếu có, hãy cân nhắc bổ sung thêm sự đa dạng trong các ví dụ.

*Đặt câu lệnh hướng tới tính hòa nhập*
: Bạn có thể chỉ thị tường minh cho AI giữ thái độ trung tính hoặc hòa nhập: “Hãy tạo các ví dụ sử dụng đa dạng tên gọi từ nhiều nền văn hóa khác nhau.” Nếu nó luôn nhắc tới người dùng bằng đại từ “anh ấy” (*he*), bạn có thể viết prompt: *Tránh ngôn ngữ phân biệt giới trong chú thích mã này; hãy dùng cách diễn đạt trung tính hoặc đại từ they/them.* Ngoài ra, hãy cảnh giác với các câu đùa hay ví dụ mà AI có thể tạo ra mang tính thiếu nhạy cảm về văn hóa; bạn có thể yêu cầu nó dùng giọng văn chuyên nghiệp để tránh điều đó. AI thường sẽ tuân thủ. Nó không có ý đồ riêng nào cả; nó chỉ xuất ra những gì có vẻ “bình thường” đối với nó, trừ phi được dặn khác đi. Chính chúng ta là người định hình cái “bình thường” ấy.

*Xây dựng đội ngũ đa dạng*
: Việc có một đội ngũ đa dạng cùng rà soát đầu ra có thể giúp phát hiện vấn đề. Chẳng hạn, ai đó có thể lên tiếng: “Này, AI của chúng ta lúc nào cũng chọn tên biến kiểu `foo`/`bar` thì không sao, nhưng trong tài liệu hướng dẫn, tất cả nhân vật mẫu đều là nam giới.” Khi đó bạn có thể chấn chỉnh một cách có hệ thống. Nếu toàn bộ lập trình viên đều xuất thân từ những nền tảng tương đồng, họ có thể bỏ qua một thiên kiến tinh tế nào đó. Nếu có thể, hãy mời sự tham gia của những người thuộc các nhóm ít được đại diện — hoặc ít nhất là cân nhắc góc nhìn của họ — khi rà soát các hướng dẫn sử dụng AI.

Tóm lại, thiên kiến và công bằng xoay quanh việc dùng các công cụ vibe coding để tạo ra mã nguồn công bằng với người dùng ở mọi xuất thân, không phản ánh — hay tệ hơn là kéo dài — sự phân biệt đối xử trong lịch sử. Cách chúng ta sử dụng những công cụ này trong đội ngũ cũng phải công bằng với các lập trình viên và đồng nghiệp thuộc mọi cấp bậc và nền tảng khác nhau. Hãy xem Chương 4 để đọc phần thảo luận về những hàm ý đạo đức của việc các công cụ AI đang làm thay đổi môi trường làm việc như thế nào, đặc biệt đối với các lập trình viên mới vào nghề (*junior developer*).

## Các quy tắc vàng để sử dụng AI có trách nhiệm

Tổng hợp lại phần lớn những gì chúng ta đã đề cập, rất đáng để đúc kết một bộ thực hành có trách nhiệm dành cho vibe coding:

### 1. Luôn giữ con người trong vòng lặp giám sát

Một lần nữa: đừng bao giờ để AI hoạt động không có sự giám sát. Phát triển phần mềm có sự hỗ trợ của AI một cách có trách nhiệm nghĩa là chính bạn — người lập trình viên — rà soát từng dòng mã và đưa ra quyết định, chứ không triển khai nguyên si đầu ra của AI khi chưa có sự kiểm chứng *có con người giám sát (human-in-the-loop)*.

### 2. Chịu trách nhiệm về mã nguồn của bạn

Nếu có sự cố xảy ra, đó không phải lỗi của AI — đó là trách nhiệm của đội ngũ phát triển. Duy trì tư duy ấy giúp tránh sự chủ quan tự mãn. Hãy luôn sẵn sàng giải trình cho mã nguồn của mình, bất kể bạn tự viết từ đầu hay chấp nhận mã của AI. Nếu ai đó hỏi bạn: “Tại sao đoạn mã này lại làm thế?”, đừng trả lời: “Tôi không biết; Copilot viết thế đấy.” Đó là lý do một trong những quy tắc vàng ở Chương 3 là “Không bao giờ commit đoạn mã mà bạn chưa hiểu trọn vẹn.” Đó mới là làm kỹ thuật có trách nhiệm.

### 3. Bảo vệ quyền riêng tư của người dùng và xin sự đồng thuận của họ

Về mặt đạo đức, bạn có trách nhiệm với người dùng và công ty mình trong việc giữ bí mật cho những dữ liệu bí mật của họ. Khi sử dụng các công cụ AI, đặc biệt là các công cụ trên nền tảng đám mây, hãy cẩn thận không làm lộ dữ liệu nhạy cảm trong các prompt hay cuộc hội thoại của bạn. Ví dụ, nếu bạn đang gỡ lỗi một sự cố với cơ sở dữ liệu người dùng, đừng nạp bản ghi người dùng thật vào ChatGPT. Thay vào đó, hãy dùng dữ liệu đã làm sạch hoặc dữ liệu tổng hợp. Nhiều công cụ hiện nay cho phép người dùng (hoặc ít nhất là người dùng doanh nghiệp) từ chối (*opt out*) việc dùng dữ liệu đầu vào của họ cho mục đích huấn luyện. Nếu bạn là người dùng doanh nghiệp, hãy kích hoạt các thiết lập đó hoặc sử dụng giải pháp triển khai tại chỗ (*on-premises*) cho các mã nguồn nhạy cảm. Nếu bạn có nạp bất kỳ dữ liệu người dùng nào vào một mô hình, hoặc nếu bất kỳ tính năng AI nào tiếp xúc trực tiếp với người dùng (như một chatbot trong ứng dụng của bạn sử dụng LLM), hãy xin sự đồng thuận của người dùng và cho phép họ từ chối nếu phù hợp. Một lời cảnh báo như “Tính năng này sử dụng dịch vụ AI; dữ liệu bạn nhập sẽ được gửi tới dịch vụ đó để xử lý” thể hiện sự minh bạch và giúp những người dùng quan tâm đến quyền riêng tư tự quyết định.

### 4. Tuân thủ pháp luật và các quy định

Hãy theo sát các yêu cầu pháp lý xoay quanh AI, vốn đang thay đổi không ngừng. Chẳng hạn, các đạo luật bảo vệ dữ liệu như Quy định Chung về Bảo vệ Dữ liệu (GDPR) và Đạo luật AI của Liên minh Châu Âu coi một số đầu ra AI là dữ liệu cá nhân nếu chúng chứa bất kỳ thông tin cá nhân nào. Việc huấn luyện một mô hình trên dữ liệu người dùng có thể đòi hỏi sự chấp thuận của chính những người dùng đó. Các cơ quan quản lý có thể phân loại hoạt động sinh mã nguồn là “AI đa dụng” (*general AI*) và áp đặt các nghĩa vụ minh bạch hoặc quản trị rủi ro. Hãy cập nhật thông tin và phối hợp chặt chẽ với đội ngũ pháp chế cũng như tuân thủ (*compliance*) để tránh vi phạm bất kỳ quy định nào.

Dù là điều hiển nhiên, tuyệt đối không sử dụng AI để tạo mã độc (*malware*), mã khai thác lỗ hổng mà không có lý do đạo đức chính đáng, hay tự động hóa các hành vi phi đạo đức hoặc bất hợp pháp.[^2] Dù AI có thể viết ra một email lừa đảo (*phishing*) hay một đoạn tấn công chèn mã (*code injection*) cực kỳ hiệu quả, việc sử dụng nó cho mục đích đó vi phạm đạo đức, luật pháp của hầu hết các quốc gia, và nhiều khả năng vi phạm cả điều khoản dịch vụ của chính AI. Hãy tập trung vào những ứng dụng mang tính xây dựng.

### 5. Nuôi dưỡng văn hóa AI có trách nhiệm trong tổ chức

Nếu đội ngũ của bạn áp dụng vibe coding, hãy khuyến khích các cuộc thảo luận về đạo đức và tổ chức đào tạo đạo đức liên quan. Cân nhắc việc để lập trình viên và người rà soát mã sử dụng một danh sách kiểm tra ngắn gọn như trong Hình 9-1.

![Hình 9-1](images/fig_9_1.png)

*Hình 9-1. Danh sách kiểm tra phát triển AI có trách nhiệm: các bước xác thực thiết yếu bao gồm rà soát sở hữu trí tuệ, đánh giá thiên kiến và kiểm toán bảo mật trước khi tích hợp mã nguồn do AI sinh ra vào các hệ thống production.*

Mọi người đều cần cảm thấy có trách nhiệm đối với việc sử dụng AI có đạo đức; đó là nỗ lực tập thể, không phải gánh nặng của riêng cá nhân đang cầm công cụ tại một thời điểm bất kỳ nào. Để thể chế hóa điều này, hãy cân nhắc chỉ định một “người tiên phong về đạo đức” (*ethics champion*) hoặc một tiểu ban đạo đức trong đội ngũ hay tổ chức của bạn. Cá nhân hoặc nhóm này không phải người chịu trách nhiệm độc quyền về đạo đức (vì trách nhiệm đó vẫn được chia sẻ chung), nhưng họ sẽ dẫn dắt các hoạt động:

- Theo sát những bước tiến mới nhất về đạo đức AI, các thực hành tốt đang nổi lên và bối cảnh pháp lý mới
- Điều phối các cuộc thảo luận về những cân nhắc đạo đức trong từng dự án cụ thể
- Thúc đẩy việc tích hợp các nguyên tắc đạo đức vào *vòng đời phát triển phần mềm (SDLC)*
- Hỗ trợ chọn lọc và phổ biến các tài liệu tham khảo, học liệu đào tạo phù hợp tới rộng rãi đội ngũ
- Đóng vai trò đầu mối liên hệ cho các thành viên có câu hỏi hoặc băn khoăn về mặt đạo đức

Vì lĩnh vực này chuyển động cực kỳ nhanh, điều cốt yếu là phải phối hợp như một tập thể để liên tục cập nhật các phiên bản công cụ AI mới cùng năng lực, giới hạn và các thực hành tốt đang tiến hóa cho việc sử dụng có trách nhiệm. Do lĩnh vực này phát triển nhanh chóng, hãy làm việc theo nhóm để bám sát các phiên bản công cụ AI mới và các thực hành chuẩn mực.

Một khái niệm quan trọng cần tích hợp vào quy trình làm việc của bạn là việc sử dụng *thẻ mô hình (model card)*. Về bản chất, thẻ mô hình là các tài liệu chuẩn hóa cung cấp tính minh bạch về một mô hình học máy. Hãy hình dung chúng giống như nhãn thông tin dinh dưỡng dành cho các mô hình AI. Chúng thường bao gồm các chi tiết về:

- Mô hình đó là gì, phiên bản nào và được phát triển khi nào
- Các trường hợp sử dụng cụ thể mà mô hình được thiết kế và kiểm thử
- Những kịch bản không nên sử dụng mô hình, do giới hạn kỹ thuật hoặc nguy cơ gây hại
- Mức độ hiệu quả của mô hình trên các bộ tiêu chuẩn đánh giá (*benchmark*) khác nhau, bao gồm cả đánh giá về tính công bằng và thiên kiến qua các nhóm nhân khẩu học khác nhau
- Thông tin về các tập dữ liệu dùng để huấn luyện mô hình, bao gồm mọi giới hạn hoặc thiên kiến đã biết trong dữ liệu
- Các rủi ro tiềm ẩn, hệ lụy xã hội và mọi chiến lược giảm thiểu rủi ro đã được áp dụng

Bất cứ khi nào bạn sử dụng một mô hình huấn luyện sẵn (*pretrained model*) hoặc đánh giá một mô hình để đưa vào sử dụng, hãy tìm đọc thẻ mô hình của nó. Nếu bạn đang tinh chỉnh hoặc tự phát triển mô hình, tự tạo thẻ mô hình riêng là một thực hành tốt hàng đầu.

### 6. Tạo lập các rào chắn và lưới an toàn

Thực hành thiết kế có trách nhiệm đồng nghĩa với việc các hệ thống có sự tham gia sinh mã của AI phải có lưới an toàn. Ví dụ, nếu AI gợi ý một cách sửa lỗi chỉ số vượt biên (*out-of-bounds index*) nhưng lại vô tình che giấu một vấn đề tiềm ẩn bên dưới, thà để hệ thống dừng lỗi một cách an toàn (*fail safely*) còn hơn gây ra lỗi âm thầm. Nếu một hệ thống gợi ý do AI tạo ra có thể đưa ra kết quả sai, việc cung cấp cách thức để người dùng hiệu chỉnh hoặc ghi đè lên nó thể hiện sự tôn trọng đối với quyền tự chủ của con người. Hãy nỗ lực xây dựng những hệ thống có khả năng *giáng cấp duyên dáng (degrade gracefully)* — tức thu hẹp tính năng một cách an toàn thay vì sụp đổ hoàn toàn — nếu các thành phần AI hành xử sai lệch.

### 7. Ghi chép các quyết định sử dụng AI trong nội bộ đội ngũ

Hãy duy trì một nhật ký nội bộ ghi lại lý do vì sao bạn sử dụng (hoặc không sử dụng) một số gợi ý nhất định từ AI: “Chúng tôi đã thử dùng AI cho mô-đun X, nhưng nó có xu hướng sinh ra quá nhiều mã trùng lặp nên chúng tôi đã tự viết phần đó bằng tay.” Việc này giúp bạn tinh chỉnh quy trình, cung cấp ngữ cảnh cho thành viên mới về vai trò của AI trong lịch sử codebase, và bồi đắp trí nhớ tập thể của đội ngũ. Nó cũng rất hữu ích trong các đợt kiểm toán.

### 8. Chủ động hành động để phòng tránh thiên kiến, phân biệt đối xử và bất công

Hãy luôn cảnh giác trước những dấu hiệu cho thấy việc dùng AI của bạn có thể dẫn đến phân biệt đối xử, và chủ động ngăn chặn những tình huống đó trước khi chúng xảy ra. Chẳng hạn, nếu ứng dụng của bạn phục vụ toàn cầu, AI của bạn có hỗ trợ đa ngôn ngữ hay đang thiên vị những người nói tiếng Anh? Liệu tất cả thành viên trong đội ngũ của bạn có quyền tiếp cận bình đẳng với các công cụ và chương trình đào tạo AI hay không?

> **Danh sách kiểm tra AI có trách nhiệm (Responsible AI Checklist)**
>
> **1. Viết prompt và sinh mã (lập trình viên)**
>
> - Xác nhận rằng các prompt của bạn không chứa dữ liệu bảo mật hay nhạy cảm như thông tin khách hàng, *thông tin định danh cá nhân (PII)* hoặc các khóa bí mật (*secrets*).
> - Kiểm tra giấy phép cho toàn bộ đầu ra và xác nhận nó không bao gồm mã độc quyền hay mã GPL, trừ khi được phép. Sử dụng các công cụ quét như FOSSA để kiểm tra.
> - Kiểm thử đầu ra về mặt thiên kiến để đảm bảo mã nguồn và chú thích không củng cố định kiến hay sự phân biệt đối xử.
> - Đảm bảo vệ sinh bảo mật bằng cách đặt prompt yêu cầu các giá trị mặc định an toàn. Xác nhận mã nguồn tránh các mẫu thiếu an toàn (`eval`, đầu vào chưa được làm sạch).
> - Nêu rõ mọi ràng buộc trong prompt, bao gồm phong cách viết mã, framework, yêu cầu hiệu năng và hướng dẫn tương thích.
>
> **2. Kiểm tra khi rà soát mã nguồn (lập trình viên và người rà soát mã)**
>
> - Xác minh rằng không có tài liệu có bản quyền nào được nhúng vào trong mã nguồn trừ phi đã được cấp phép.
> - Xác nhận việc ghi công và trích dẫn nguồn đã được thực hiện đầy đủ khi cần thiết.
> - Kiểm toán phần logic, ngôn ngữ và cách đặt tên để phát hiện thiên kiến và đảm bảo công bằng — đặc biệt ở các tầng tiếp xúc trực tiếp với người dùng / giao diện (UI).
> - Đảm bảo mã nguồn không tiếp tay cho hành vi gây hại, lạm dụng, thao túng hoặc phân biệt đối xử.
> - Xác thực các cơ chế làm sạch dữ liệu đầu vào, xử lý dữ liệu và ghi nhật ký (*logging*), đồng thời kiểm tra nguy cơ rò rỉ thông tin bí mật.
> - Xác nhận chức năng và tính đúng đắn của mã nguồn thông qua kiểm thử đơn vị (*unit test*), các trường hợp biên (*edge case*), xử lý lỗi và độ bao phủ kiểm thử (*test coverage*).
> - Kiểm tra các mẫu triển khai kém hiệu quả hoặc tiêu tốn quá nhiều tài nguyên tính toán/năng lượng.
> - Kiểm tra các thư viện phụ thuộc để đảm bảo chúng không chứa thư viện chưa qua thẩm định hoặc rủi ro giấy phép tiềm ẩn.
> - Kiểm tra khả năng đọc hiểu và bảo trì: mã nguồn phải tuân thủ hướng dẫn phong cách (*style guide*) và sử dụng quy ước đặt tên rõ ràng.
> - Kiểm tra xem mọi đoạn mã thừa không sử dụng đã được gỡ bỏ hay chưa.
> - Xác nhận rằng các chú thích mã giải thích rõ ý đồ của đoạn mã, đặc biệt đối với phần logic do AI sinh ra.
> - Đảm bảo phản hồi trong quá trình rà soát mã nguồn mang tính tôn trọng, cụ thể và thấu cảm.
>
> **3. Quản trị và quy trình (tổ chức)**
>
> - Xác nhận đã triển khai đồng bộ các trình quét giấy phép tích hợp, nhật ký kiểm toán (*audit log*) và hệ thống truy xuất nguồn gốc mã (*provenance tracking*).
> - Tổ chức đào tạo về đạo đức và lập trình có sự hỗ trợ của AI, đồng thời chia sẻ các cập nhật thường xuyên.
> - Duy trì danh sách các công cụ AI đã được thẩm định; nghiêm cấm các công cụ chưa được phê duyệt hoặc có rủi ro cao.
> - Thiết lập quy trình xử lý sự cố với các kênh báo cáo lên cấp trên và cơ chế bảo vệ người tố giác (*whistleblower*) cho bất kỳ ai phát hiện mã nguồn phi đạo đức.
> - Theo dõi các chỉ số AI có trách nhiệm, chẳng hạn như sự cố thiên kiến, phát hiện bảo mật và vi phạm giấy phép. Duy trì danh sách kiểm tra các chỉ số này và rà soát định kỳ.
> - Chủ động lắng nghe và tiếp thu phản hồi từ cộng đồng. Đưa vào nhiều góc nhìn đa dạng thông qua các buổi họp rút kinh nghiệm (*retrospective*) hoặc các cuộc kiểm toán độc lập bên ngoài.
>
> **Cách sử dụng danh sách kiểm tra này**
>
> - Tùy biến danh sách này để bổ sung các câu hỏi đặc thù cho tổ chức và lĩnh vực kinh doanh của bạn, cũng như công nghệ, khẩu vị rủi ro và các giá trị cốt lõi của đội ngũ.
> - Bắt đầu từ quy mô nhỏ: khởi đầu với những câu hỏi then chốt như “Chúng ta đã tránh đưa dữ liệu nhạy cảm chưa?” và “Chúng ta đã quét kiểm tra giấy phép chưa?”
> - Tích hợp các bước kiểm tra và danh sách kiểm tra này vào quy trình làm việc thông qua mẫu *Pull Request (PR)*, đường ống *tích hợp liên tục (CI pipeline)* và các công cụ rà soát mã nguồn.
> - Lên lịch rà soát lại danh sách kiểm tra này mỗi quý hoặc sau các sự cố nghiêm trọng. Tận dụng các đợt rà soát này để cải tiến danh sách theo vòng lặp, bổ sung hạng mục mới hoặc lược bỏ những mục không còn cần thiết.
> - Đừng coi danh sách kiểm tra này như một bộ quy tắc cứng nhắc, mà hãy xem nó như một điểm khởi đầu cho cuộc đối thoại — hệt như cách các phi công và bác sĩ phẫu thuật sử dụng danh sách kiểm tra của họ.

Khi bức tranh AI tiếp tục biến đổi và phát triển, ngành công nghiệp phần mềm nhiều khả năng sẽ giới thiệu các tiêu chuẩn hoặc chứng nhận về AI. Dù còn sớm, công ty của bạn thậm chí có thể góp phần định hình những hướng dẫn đó bằng cách tham gia vào các nỗ lực chuẩn hóa, chẳng hạn như các nhóm công tác của IEEE hoặc ISO về kỹ nghệ phần mềm AI. Về mặt đạo đức, việc cộng đồng lập trình chủ động tham gia thiết lập luật chơi vẫn tốt hơn là phó mặc hoàn toàn cho các cơ quan quản lý nhà nước hay tòa án.

## Tóm tắt và các bước tiếp theo

Vibe coding có trách nhiệm đồng nghĩa với việc tích hợp AI vào vòng đời phát triển phần mềm theo cách tôn trọng mọi bên liên quan: các tác giả gốc (bằng cách tôn trọng IP của họ), đồng nghiệp (thông qua tính minh bạch và công bằng), người dùng (thông qua quyền riêng tư, bảo mật và sự công bằng trong kết quả), và xã hội (bằng cách không để việc lạm dụng gây ra tổn hại). Đó là sự kết hợp giữa việc khai thác thế mạnh của AI trong khi vẫn cảnh giác cần mẫn trước những điểm yếu của nó. Tôi vẫn thường nói rằng vibe coding không phải cái cớ cho những sản phẩm kém chất lượng. Nó cũng không phải cái cớ cho những bước đi tắt về mặt đạo đức. Với tư cách là những con người nắm quyền kiểm soát, các lập trình viên phải đảm bảo rằng tốc độ không bao giờ đánh đổi các giá trị cốt lõi.

Tiếp theo, Chương 10 sẽ nhìn vào một công nghệ mới đang thay đổi cách chúng ta làm việc với các mô hình AI: các *tác nhân lập trình tự chủ (autonomous coding agents)*.

---

[^1]: Thông tin vụ án thường có thể được tìm thấy trên hồ sơ thụ lý của tòa án (*court dockets*), chẳng hạn như hồ sơ của Tòa án Quận Hoa Kỳ khu vực Bắc California và Tòa Phúc thẩm Khu vực Chín (*Ninth Circuit Court of Appeals*), hoặc thông qua các trang tin tức pháp lý và công cụ theo dõi vụ kiện.
[^2]: Có một số ngoại lệ chính đáng về mặt đạo đức. Các chuyên gia kiểm thử xâm nhập (*penetration tester*) và nhà nghiên cứu bảo mật có thể sử dụng AI một cách hợp đạo đức để tìm ra những lỗ hổng cần được khắc phục, miễn là họ tuân thủ các quy trình công bố có trách nhiệm (*responsible disclosure*).
