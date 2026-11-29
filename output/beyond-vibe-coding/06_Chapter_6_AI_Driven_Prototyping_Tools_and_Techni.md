# Chương 6. Tạo nguyên mẫu bằng AI: Công cụ và Kỹ thuật

Chương này khám phá cách *vibe coding* có sự hỗ trợ của AI tăng tốc giai đoạn tạo nguyên mẫu (*prototyping*) trong phát triển phần mềm. Tạo nguyên mẫu là quá trình nhanh chóng biến một ý tưởng thành một mô hình hoạt động được. Với các trợ lý AI, lập trình viên có thể hoàn thành trong vài giờ những việc thường mất nhiều ngày, đồng thời nhanh chóng lặp lại và thử nghiệm các ý tưởng mới. Tôi sẽ thảo luận các kỹ thuật đi từ ý tưởng đến nguyên mẫu (*prototype*) bằng AI, so sánh những công cụ tạo nguyên mẫu AI phổ biến (bao gồm Vercel v0 và các tiện ích chuyển ảnh chụp màn hình thành mã nguồn), và xem xét cách tinh chỉnh nguyên mẫu theo vòng lặp dưới sự dẫn dắt của AI. Tôi cũng sẽ đề cập đến bước chuyển giao tối quan trọng: biến một nguyên mẫu thô sơ do AI sinh ra thành mã nguồn đạt chuẩn triển khai thực tế (*production-quality code*). Xuyên suốt chương, tôi sẽ điểm qua những tình huống thực tế nơi việc tạo nguyên mẫu bằng AI mang lại kết quả thành công, qua đó cho thấy cả tiềm năng lẫn những cạm bẫy của cách tiếp cận này.

## Tạo nguyên mẫu nhanh với Trợ lý AI

Hoạt động tạo nguyên mẫu hưởng lợi rất lớn từ tốc độ sinh mã của AI. Mục tiêu của giai đoạn tạo nguyên mẫu không phải là mã nguồn trau chuốt, sẵn sàng chạy trên môi trường thực tế (*production*), mà là một bằng chứng khái niệm (*proof of concept*) để bạn có thể đánh giá và tinh chỉnh. Các trợ lý lập trình AI tỏa sáng ở điểm này khi nhanh chóng tạo ra mã nguồn chạy được chỉ từ lượng thông tin đầu vào tối thiểu. Ví dụ, thay vì tự tay viết mã cho một bản phác thảo giao diện người dùng (UI), lập trình viên có thể mô tả giao diện mong muốn bằng ngôn ngữ tự nhiên rồi để AI sinh ra mã HTML/CSS hoặc các thành phần React. Điều này giúp rút ngắn chu trình từ ý tưởng đến triển khai xuống cực nhanh.

Một kỹ sư trải nghiệm người dùng (UX) mô tả cách một công cụ AI tạo sinh đã thay đổi hoàn toàn quy trình làm việc của anh như thế nào: “Tốc độ tôi có thể tạo ra các nguyên mẫu hoạt động được bằng AI tạo sinh thật đáng kinh ngạc. Tôi dựng được những nguyên mẫu chỉ trong vài giờ, trong khi bình thường phải mất nhiều ngày.” AI tự động xử lý phần mã khung lặp lại (*boilerplate*) và những mẫu mã nhàm chán, giải phóng anh để tập trung vào các quyết định thiết kế ở tầm cao hơn. Trong quá trình tạo nguyên mẫu, điều này đồng nghĩa với việc bạn có thể thử nghiệm nhiều ý tưởng hơn trong cùng một khoảng thời gian.

Một lợi ích nữa là AI có thể lấp đầy những phần tẻ nhạt của nguyên mẫu (các thành phần UI cơ bản, xử lý biểu mẫu, dữ liệu mẫu) gần như tức thì, giúp lập trình viên con người tập trung vào ý tưởng cốt lõi hoặc tính năng độc đáo đang cần kiểm chứng. Tuy nhiên, điều quan trọng cần nhớ là mã nguồn của nguyên mẫu thường là mã dùng một lần (*throwaway code*). AI có thể tạo ra một giải pháp chạy được rất nhanh, nhưng đoạn mã đó có thể chưa được cấu trúc để dễ bảo trì hay mở rộng quy mô. Điều này hoàn toàn chấp nhận được đối với nguyên mẫu — nơi tốc độ và khả năng thử nghiệm quan trọng hơn sự trau chuốt — miễn là bạn có kế hoạch tái cấu trúc (*refactor*) hoặc viết lại những phần trọng yếu khi đưa vào vận hành thực tế (tôi sẽ bàn kỹ về quy trình này ở phần sau của chương). Như Chương 3 và Chương 4 đã phân tích, AI có thể tự tin đảm nhận khoảng 70% khối lượng viết mã cho một nguyên mẫu, trong khi bạn giữ vai trò dẫn dắt kiến trúc tổng thể và khắc phục các sai sót nghiêm trọng.

Lập trình theo ý định (*programming with intent*), một khái niệm được giới thiệu ở Chương 1, đóng vai trò thiết yếu tại đây. Bạn đưa ra các chỉ dẫn ở mức cao (ý định về việc nguyên mẫu cần làm gì hoặc trông như thế nào) và để AI tự lo phần triển khai chi tiết. Để minh họa, hãy cùng đi qua một ví dụ tạo nguyên mẫu rất đơn giản bằng trợ lý AI. Giả sử bạn có ý tưởng về một trang đăng ký cho một dịch vụ mới. Bạn muốn tạo nhanh nguyên mẫu cho giao diện frontend, nên bạn bắt đầu với câu lệnh (*prompt*) của lập trình viên như sau:

> Tạo một trang HTML đơn giản cho biểu mẫu đăng ký gồm các trường Name, Email và Password, cùng một nút Submit. Hãy trình bày cho gọn đẹp với phần định kiểu cơ bản.

Một trợ lý lập trình hiện đại như Cline có thể đưa ra một ví dụ HTML/CSS hoàn chỉnh như sau:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Sign Up</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 400px; margin: 2em auto; }
    form { display: flex; flex-direction: column; }
    label { margin-top: 1em; }
    input, button { padding: 0.5em; font-size: 1em; }
    button { margin-top: 1em; background: #4CAF50; color: #fff; border: none; }
  </style>
</head>
<body>
  <h2>Sign Up</h2>
  <form>
    <label>Name: <input type="text" name="name" required></label>
    <label>Email: <input type="email" name="email" required></label>
    <label>Password: <input type="password" name="password" required></label>
    <button type="submit">Create Account</button>
  </form>
</body>
</html>
```

Đoạn mã do AI sinh ra này là một điểm khởi đầu khá ổn cho nguyên mẫu biểu mẫu đăng ký. Nó đã có sẵn bố cục cơ bản và một ít CSS nội tuyến để định kiểu. Với tư cách lập trình viên, bạn không hề phải tự tay gõ bất kỳ dòng HTML/CSS nào — bạn chỉ việc mô tả kết quả mong muốn, và AI cung cấp phần triển khai. Ví dụ này minh họa rõ cho lập trình theo ý định: bạn tập trung vào việc giao diện nên làm gì, còn AI tự tìm cách thực hiện điều đó.

Tất nhiên, đây chỉ là một ví dụ rất nhỏ. Trong thực tế, các nguyên mẫu có thể phức tạp hơn nhiều và liên quan đến nhiều tệp tin, nhiều *framework* hoặc dữ liệu phức tạp hơn. Nhưng nguyên lý vẫn không đổi: bạn dùng AI để tạo nhanh bản nháp đầu tiên. Sau đó bạn có thể mở nguyên mẫu này trên trình duyệt, xem giao diện hiển thị ra sao, rồi tiếp tục tinh chỉnh thêm. Điều đó dẫn tôi tới chủ đề tiếp theo: sử dụng các công cụ tạo nguyên mẫu AI chuyên biệt, vượt ra ngoài những prompt bằng ngôn ngữ thuần túy.

## Các công cụ tạo nguyên mẫu AI

Mặc dù các trợ lý đa năng như Gemini, ChatGPT và Claude đều có thể sinh mã nguyên mẫu từ prompt, hệ sinh thái các công cụ tạo nguyên mẫu chuyên biệt có sự hỗ trợ của AI vẫn đang phát triển với tốc độ chóng mặt. Tại thời điểm tôi viết cuốn sách này, các công cụ sẵn có mang đến những cách tiếp cận khác nhau cho bài toán đánh đổi căn bản giữa độ trung thực (*fidelity*) và quyền kiểm soát (*control*) trong nguyên mẫu do AI tạo ra.

Hệ sinh thái này đã trưởng thành để phục vụ những nhu cầu tạo nguyên mẫu riêng biệt. Một số công cụ đặc biệt xuất sắc trong việc chuyển đổi thiết kế trực quan thành mã nguồn, cho phép nhà thiết kế tải lên ảnh chụp màn hình hoặc bản phác thảo và nhận về mã HTML, CSS hoặc thành phần React chạy được chỉ sau vài giây. Khả năng chuyển ảnh chụp màn hình thành mã nguồn (*screenshot-to-code*) này tăng tốc đáng kể quy trình từ thiết kế đến mã lệnh, đặc biệt giá trị khi bạn có sẵn bản vẽ tay hoặc thiết kế Figma cần hiện thực hóa gấp. Những công cụ như Vercel v0 là ví dụ tiêu biểu cho hướng tiếp cận này, mang lại độ trung thực cao so với bản thiết kế gốc trong khi chấp nhận đánh đổi bớt một phần quyền kiểm soát đối với cấu trúc mã nguồn.

Các nền tảng khác lại tập trung vào việc tạo ra toàn bộ ứng dụng thông qua giao diện hội thoại. Chúng cho phép người dùng mô tả chức năng bằng ngôn ngữ tự nhiên và nhận về bản triển khai toàn ngăn xếp (*full-stack*). Chẳng hạn, một nhà thiết kế muốn có nhanh một ứng dụng mà không cần viết mã có thể dùng các công cụ như Lovable hoặc Bolt.new — những nền tảng cung cấp giao diện prompt bậc cao có khả năng dựng giàn giáo dự án (*scaffolding*) cho toàn bộ ứng dụng. Một số nhà thiết kế cho biết họ xây dựng được những nguyên mẫu chạy tốt chỉ trong vài giờ thay vì mất nhiều ngày như cách truyền thống, nhờ AI tự động xử lý các thành phần và mẫu mã tẻ nhạt.

Nhóm thứ ba tích hợp AI trực tiếp vào môi trường phát triển, đóng vai trò như những lập trình viên đồng hành (*pair programmer*) thông minh trong suốt giai đoạn tạo nguyên mẫu. Các môi trường phát triển tích hợp (IDE) có AI hỗ trợ như Cursor, Windsurf và Cline cho phép lập trình viên duy trì quyền kiểm soát cao hơn đối với quá trình sinh mã trong khi vẫn tận dụng được tốc độ tăng cường từ AI. Sự khác biệt thường nằm ở triết lý quy trình làm việc: một số công cụ ưu tiên tự động áp dụng thay đổi để thử nghiệm thật nhanh, trong khi số khác yêu cầu người dùng phê duyệt từng chỉnh sửa để lặp lại một cách cẩn trọng hơn.

Điểm chung xuyên suốt mọi cách tiếp cận này là khả năng nén gọn hành trình từ ý tưởng đến nguyên mẫu hoạt động được. Tuy nhiên, chúng khác nhau rõ rệt ở hai chiều kích cốt lõi quyết định mức độ hữu ích đối với từng đối tượng người dùng và tình huống sử dụng:

- **Độ trung thực (Fidelity)** chỉ mức độ đầu ra được sinh ra khớp sát với dữ liệu đầu vào hoặc ý định của bạn đến đâu. Các công cụ *screenshot-to-code* thường cho độ trung thực rất cao về mặt thiết kế thị giác, nhưng có thể sinh ra mã nguồn không phù hợp với sở thích kiến trúc của bạn. Ngược lại, các công cụ hội thoại có thể diễn giải yêu cầu của bạn thoáng hơn, tạo ra phần triển khai chạy được nhưng mang tính chung chung và cần tinh chỉnh thêm.
- **Quyền kiểm soát (Control)** bao hàm khả năng bạn dẫn dắt và chỉnh sửa quá trình sinh mã. Một số công cụ vận hành như chiếc hộp đen cho ra ngay sản phẩm hoàn chỉnh, trong khi số khác cho phép tinh chỉnh theo vòng lặp qua hội thoại nối tiếp hoặc sửa trực tiếp trong mã nguồn. Chiều kích này trở nên tối quan trọng khi bạn cần những mẫu kiến trúc đặc thù, tối ưu hiệu năng hoặc tích hợp vào cơ sở mã nguồn (*codebase*) sẵn có.

Hiểu rõ sự đánh đổi này sẽ giúp bạn chọn đúng công cụ cho nhu cầu tạo nguyên mẫu của mình. Một nhà thiết kế đang kiểm chứng một mẫu tương tác mới có thể ưu tiên độ trung thực và tốc độ, chấp nhận ít kiểm soát hơn đối với chi tiết triển khai. Một lập trình viên đang thăm dò tính khả thi kỹ thuật lại có thể coi trọng quyền kiểm soát và tính minh bạch, ngay cả khi điều đó đòi hỏi can thiệp thủ công nhiều hơn trong quá trình sinh mã.

Không một công cụ nào kể trên tạo ra được mã nguồn đạt chuẩn triển khai thực tế nếu thiếu sự giám sát của con người. Chúng thường mang lại thứ mà tôi gọi là “nguyên mẫu 80%” — đủ hoàn thiện để kiểm chứng ý tưởng và trình diễn cho các bên liên quan, nhưng vẫn cần thêm công sức trước khi đưa vào vận hành thực tế. 20% còn lại thường bao gồm gia cố bảo mật, tối ưu hiệu năng, xử lý lỗi và hoàn thiện kiến trúc.

Ngay cả trong giai đoạn tạo nguyên mẫu nhanh, việc rà soát mã nguồn sơ bộ vẫn rất cần thiết. Dù bạn chưa cần trau chuốt mọi tiểu tiết trong một nguyên mẫu, việc quét nhanh các lỗi lộ liễu như lộ khóa API hay xử lý dữ liệu kém an toàn sẽ ngăn không cho vấn đề lan sang các giai đoạn phát triển sau. Phần lớn công cụ hiện đại đều hiển thị minh bạch mã nguồn được sinh ra, cho phép bạn kiểm tra và hiểu rõ những gì đang được tạo lập.

Khi bức tranh công cụ tạo nguyên mẫu AI tiếp tục chuyển dịch, những cái tên cụ thể chắc chắn sẽ thay đổi, nhưng hai yếu tố nền tảng — sự cân bằng giữa độ trung thực và quyền kiểm soát, cùng nhu cầu giám sát của con người — sẽ luôn còn nguyên giá trị. Chìa khóa nằm ở việc hiểu rõ mục tiêu tạo nguyên mẫu của bạn và lựa chọn hướng tiếp cận phù hợp với nhu cầu cụ thể, dù đó là hiện thực hóa giao diện nhanh chóng, trình diễn tính năng hay thăm dò giải pháp kỹ thuật.

## Từ ý tưởng đến nguyên mẫu: Tinh chỉnh lặp

Một trong những thế mạnh lớn nhất của tạo nguyên mẫu bằng AI là vòng lặp tinh chỉnh: bạn có thể tạo ra phiên bản đầu tiên rồi chỉnh sửa dần bằng cách tương tác với AI. Thay vì tự tay sửa mã, bạn chỉ cần nói với AI những gì mình muốn thay đổi (xem Hình 6-1). Dù tôi ủng hộ một cách tiếp cận có trách nhiệm hơn so với kiểu *vibe coding* “làm tới đâu hay tới đó” thuần túy, vòng phản hồi nhanh chắc chắn là lợi thế nên tận dụng triệt để khi làm nguyên mẫu.

![Hình 6-1](images/fig_6_1.png)

*Hình 6-1. Quy trình tinh chỉnh nguyên mẫu lặp: các prompt ban đầu tạo ra nguyên mẫu cơ sở, còn phản hồi của lập trình viên thúc đẩy những cải tiến liên tiếp, tạo nên các giải pháp ngày càng hoàn thiện thông qua sự cộng tác cùng AI.*

Phần lớn công cụ tạo nguyên mẫu AI đều lưu giữ lịch sử hoặc ngữ cảnh các yêu cầu của bạn, điều này cực kỳ hữu ích. Nó có nghĩa là AI nhớ mục đích ứng dụng của bạn và các chỉ dẫn trước đó, nên bạn không phải giải thích lại mọi thứ từ đầu ở mỗi lượt. Khả năng duy trì ngữ cảnh liên tục này là một dấu ấn đặc trưng của các môi trường *vibe coding*: cuộc trò chuyện với AI trở thành nhật ký phát triển của chính dự án.

Một quy trình tinh chỉnh lặp điển hình thường diễn ra như sau:

**Bước 1: Tạo phiên bản ban đầu**
Bạn đưa ra một prompt hoặc dữ liệu đầu vào để tạo nguyên mẫu:

> Tạo một ứng dụng theo dõi chi tiêu cơ bản gồm biểu mẫu thêm khoản chi và một bảng liệt kê chúng.

**Bước 2: Xem xét và chạy thử mã nguồn**
Bạn nhận đoạn mã được sinh ra và chạy thử. Có thể nó hoạt động được, nhưng bạn nhận ra vài điểm cần cải thiện. Chẳng hạn, giao diện chạy tốt nhưng hơi đơn điệu, hoặc bảng chưa hỗ trợ sắp xếp các khoản chi.

**Bước 3: Tinh chỉnh prompt của bạn**
Bạn quay lại trao đổi với AI và cung cấp thêm chỉ dẫn. Ví dụ:

> Làm cho danh sách chi tiêu có thể sắp xếp theo số tiền hoặc ngày tháng.

AI có thể sửa lại mã để bổ sung logic sắp xếp hoặc dùng một thư viện hỗ trợ bảng sắp xếp được:

> Thêm chút màu sắc trang trí, có thể dùng một CSS framework hiện đại.

AI có thể tích hợp một thư viện CSS (như Tailwind hoặc Bootstrap) hoặc đơn giản là viết thêm CSS tùy chỉnh để giao diện bắt mắt hơn:

> Kiểm tra hợp lệ cho biểu mẫu để người dùng không thể thêm khoản chi nếu thiếu tên hoặc số tiền.

AI có thể thêm phần kiểm tra hợp lệ cơ bản ở phía frontend. Mỗi prompt như vậy đều trực tiếp chỉnh sửa nguyên mẫu. Nhờ hiểu ngữ cảnh (các công cụ như Cursor và những khung chat liên tục đều giữ lại trạng thái mã nguồn), AI thường đặt các thay đổi vào đúng vị trí — chẳng hạn chèn mã kiểm tra hợp lệ vào biểu mẫu hoặc viết lại phần hiển thị bảng để bổ sung các cột cho phép sắp xếp.

**Bước 4: Lặp lại quy trình**
Sau mỗi lần tinh chỉnh, bạn kiểm tra kết quả. Nếu AI vô tình gây ra vấn đề mới hoặc chưa làm đúng hẳn ý bạn, hãy làm rõ hoặc yêu cầu sửa qua prompt:

- Thứ tự sắp xếp đang bị ngược — vui lòng mặc định sắp xếp tăng dần.
- Bảng màu mới trông ổn đấy, nhưng hãy đổi phần tiêu đề đầu trang sang màu xanh dương đậm thay vì màu đen.

Mỗi vòng lặp như vậy diễn ra rất nhanh — thường chỉ mất vài giây xử lý — nghĩa là bạn có thể đi qua cả chục vòng cải tiến chỉ trong một giờ. So với việc tự tay viết mã và kiểm tra từng thay đổi đó, cách làm cùng AI nhanh hơn đáng kể. Điều này đặc biệt đúng đối với những thay đổi diện rộng như thay đổi toàn bộ giao diện hay thêm mới một tính năng.

Điều quan trọng là việc lặp lại cùng AI đòi hỏi khả năng giao tiếp rõ ràng. Đây chính là lúc kỹ năng viết prompt (*prompt engineering*) của bạn phát huy tác dụng. Bạn càng diễn đạt rõ ràng và tường minh về thay đổi mình muốn, AI càng có khả năng thực hiện chuẩn xác ngay. Chẳng hạn, nói “Làm cho nó đẹp hơn” là quá mơ hồ. Một prompt cụ thể hơn sẽ cho trợ lý AI hướng đi rành mạch:

> Áp dụng giao diện nền sáng với phần đầu trang màu xanh dương và tăng cỡ chữ để dễ đọc hơn.

Nếu bạn dùng một công cụ như Vercel v0 hoặc Lovable, bạn thậm chí có thể trỏ thẳng vào một vùng trên giao diện bằng công cụ chọn trên màn hình của nó rồi bảo: “Đổi phần này thành X.”

Hãy cùng xem một chuỗi hội thoại tinh chỉnh ngắn giữa lập trình viên và trợ lý lập trình AI:

> Tạo một thành phần React cho danh sách việc cần làm (to-do list). Nó cần hiển thị danh sách các đầu việc và một ô nhập liệu để thêm việc mới.

AI tạo ra một thành phần React có quản lý trạng thái (*state*) cho các đầu việc, đồng thời hiển thị danh sách, ô nhập liệu và nút thêm việc:

> Tuyệt. Giờ hãy làm cho mỗi đầu việc có thể chỉnh sửa được và thêm một ô đánh dấu (checkbox) để đánh dấu hoàn thành.

AI cập nhật mã nguồn, hiển thị mỗi đầu việc kèm một ô đánh dấu và hàm chỉnh sửa, đồng thời điều chỉnh trạng thái tương ứng. Lập trình viên chạy thử ứng dụng và thấy chức năng chỉnh sửa hoạt động ổn, nhưng lại thiếu nút xóa:

> Thêm một nút xóa cho mỗi đầu việc.

AI bổ sung tính năng xóa vào mã nguồn:

> Bố cục hơi chật chội. Thêm một ít CSS cơ bản để giãn khoảng cách giữa các mục trong danh sách và làm cỡ chữ lớn hơn một chút.

AI xuất ra phần định kiểu CSS, có thể dưới dạng thẻ `<style>` trong thành phần hoặc một đoạn mã CSS riêng biệt:

> Trông ổn hơn nhiều rồi!

Kiểu trao đổi qua lại này có thể tiếp tục cho tới khi nguyên mẫu khớp với hình dung ban đầu. Cuối cùng, lập trình viên thu được một nguyên mẫu ứng dụng danh sách việc cần làm chạy hoàn chỉnh với đủ các chức năng tạo, sửa, đánh dấu hoàn thành và xóa — tất cả đều được xây dựng thông qua yêu cầu bằng ngôn ngữ tự nhiên và những lượt sinh mã chớp nhoáng của AI.

Trong suốt quá trình này, hãy nhớ rằng lập trình viên vẫn là người đạo diễn mọi thứ diễn ra. AI có thể đề xuất một cách triển khai tính năng, nhưng bạn mới là người quyết định giải pháp đó có phù hợp với nhu cầu của mình hay không. Đôi khi cách làm của AI chạy đúng nhưng không như bạn kỳ vọng (chẳng hạn nó chọn một hướng tiếp cận UI khác với ý đồ của bạn). Bạn có thể chấp nhận nó (nếu không ảnh hưởng tới mục tiêu của nguyên mẫu) hoặc yêu cầu AI đổi sang phương án bạn ưu tiên.

## Phát triển nguyên mẫu thành sản phẩm hoàn chỉnh

Một nguyên mẫu sinh ra để làm bằng chứng khái niệm và là công cụ giúp bạn học hỏi xem điều gì hiệu quả. Một khi nó đã hoàn thành sứ mệnh đó — chẳng hạn bạn đã kiểm chứng được thiết kế với người dùng hoặc chứng minh được một tính năng nào đó khả thi về mặt kỹ thuật — bước tiếp theo thường là biến nó thành một ứng dụng vận hành thực tế (*production*). Quá trình chuyển đổi này là một ngã rẽ tối quan trọng. AI vẫn có thể hỗ trợ, nhưng lập trình viên con người phải trực tiếp mài giũa những góc cạnh thô ráp của nguyên mẫu. Phần này xem xét một số điểm cân nhắc trọng yếu khi đi từ mã nguyên mẫu sang mã nguồn chuẩn *production*.

Trước hết, hãy rà soát kỹ lưỡng kiến trúc và cấu trúc mã nguồn. Bên dưới bề mặt, các nguyên mẫu có thể khá lộn xộn. Có thể toàn bộ mã của bạn bị dồn vào chung một tệp, hoặc bạn đã bỏ qua nhiều thực hành chuẩn mực để ưu tiên tốc độ. Giờ là lúc thiết lập một cấu trúc bài bản. Chẳng hạn, nếu nguyên mẫu vốn là một kịch bản chạy trên một trang đơn, bạn có thể tách nó thành nhiều mô-đun; với giao diện web, bạn có thể dựng một cấu trúc thành phần (*component*) chuẩn chỉnh; với backend, bạn có thể thiết lập mô hình kiến trúc Model–View–Controller (MVC) chính quy. Dù AI đã viết phần lớn nguyên mẫu, chính bạn — với tư cách lập trình viên — mới là người thấu hiểu mục tiêu kiến trúc rõ nhất. Bạn thậm chí có thể khởi tạo một dự án mới tinh và dùng nguyên mẫu làm tài liệu tham khảo hoặc làm giàn giáo dự án (*scaffolding*), tái sử dụng một phần mã nguồn nếu phù hợp nhưng nhìn chung vẫn xem nguyên mẫu là mã dùng một lần. Những người khác lại chọn cách tái cấu trúc dần mã nguồn của nguyên mẫu cho vào khuôn khổ, nhờ AI gợi ý phương án tái cấu trúc hoặc viết kiểm thử để đảm bảo không làm hỏng tính năng sẵn có trong lúc dọn dẹp.

Tiếp theo, hãy bổ sung xử lý lỗi và các trường hợp biên. Mã nguyên mẫu thường chỉ tập trung vào kịch bản thuận lợi (*sunny-day scenario*), nhưng điều gì xảy ra nếu lời gọi API thất bại? Nếu dữ liệu đầu vào bị rỗng thì sao? Hãy rà soát từng tính năng một cách có hệ thống và cân nhắc mọi tình huống có thể phát sinh sự cố. AI có thể giúp bạn lên danh sách các trường hợp biên bằng một prompt như sau:

> Những trường hợp lỗi nào có thể xảy ra với tính năng này và cách xử lý chúng ra sao?

Trợ lý AI nhiều khả năng sẽ liệt kê ra một loạt tình huống (lỗi mạng, dữ liệu đầu vào sai định dạng, vấn đề xử lý đồng thời) để bạn triển khai cơ chế xử lý (hoặc nhờ AI hỗ trợ viết phần xử lý đó). Đảm bảo tính vững vàng (*robustness*) của mã nguồn là một phần bắt buộc để ứng dụng sẵn sàng cho môi trường thực tế.

Mã nguyên mẫu của bạn gần như chắc chắn chưa được tối ưu, vì thế hãy kiểm tra xem có đoạn nào kém hiệu quả hoặc có nguy cơ gây ra vấn đề bảo mật hay không. Ví dụ, rất có thể AI khi viết nguyên mẫu đã dùng một thuật toán ngây thơ, chạy ổn trên tập dữ liệu thử nghiệm nhỏ nhưng sẽ chậm rì khi gặp dữ liệu thật. Hãy phát hiện những điểm nghẽn đó và tối ưu chúng. (Tôi sẽ đi sâu vào các lỗi phổ biến của mã do AI sinh ra ở Chương 8.) Một chiến lược hay là chạy kiểm thử hiệu năng hoặc dùng công cụ phân tích hiệu năng (*profiler*) trên nguyên mẫu để tìm nút thắt cổ chai, sau đó nhờ AI hỗ trợ tối ưu hàm đó.

Chắc chắn bạn cũng phải kiểm tra kỹ các tính năng bảo mật như xác thực (*authentication*) và xử lý dữ liệu — không hiếm trường hợp nguyên mẫu AI dùng câu truy vấn SQL mà không tham số hóa đúng cách (tiềm ẩn nguy cơ tấn công chèn mã SQL — *SQL injection*) hoặc để lọt thông tin nhạy cảm. Những lỗi này bắt buộc phải được khắc phục. Một nghiên cứu năm 2021 chỉ ra rằng khoảng 40% mã nguồn do AI sinh ra có chứa lỗ hổng bảo mật tiềm ẩn. Vì vậy, một phần không thể thiếu của quá trình chuẩn hóa lên *production* là giữ sự cảnh giác cao độ. Hãy tự chạy công cụ phân tích tĩnh (*static analysis*) và/hoặc kiểm thử bảo mật trên mã nguồn, hoặc yêu cầu AI “quét mã nguồn này để tìm các vấn đề bảo mật”.

Các nguyên mẫu thường thiếu tài liệu hướng dẫn, thứ bạn sẽ cần bổ sung khi chuẩn hóa mã nguồn: một phần giải thích rõ ràng, đã qua con người kiểm duyệt cho từng mô-đun sẽ giúp ích cho các thành viên tương lai trong nhóm, cũng như cho chính bạn khi quay lại đọc mã nhiều tháng sau. Sau khi đã dọn dẹp mã nguồn sạch sẽ, bạn có thể yêu cầu một công cụ AI xuất ra tài liệu API dạng Markdown hoặc tệp README dựa trên mã nguồn hiện tại để mô tả cách hệ thống vận hành. Chương 1 đã bàn về việc AI có thể tạo ra phần giải thích mã nguồn; đây chính là lúc tuyệt vời để tận dụng khả năng đó.

Kiểm thử kỹ lưỡng nguyên mẫu của bạn là điều tối quan trọng, như bạn đã học ở Chương 5. Bạn có thể viết kiểm thử đơn vị (*unit test*) cho các logic cốt lõi, kiểm thử tích hợp (*integration test*) cho các luồng nghiệp vụ chính, v.v. Bạn có thể tăng tốc công đoạn này bằng cách yêu cầu AI sinh các ca kiểm thử:

> Viết các bài kiểm thử Jest cho thành phần danh sách việc cần làm, bao phủ các thao tác thêm, sửa, đánh dấu hoàn thành và xóa đầu việc.

Sau đó hãy chạy thử và điều chỉnh lại các bài kiểm thử mà AI tạo ra. Có một bộ kiểm thử tốt sẽ mang lại cho bạn sự tự tin khi tái cấu trúc mã nguyên mẫu. Đôi khi bạn sẽ quyết định thay thế hoàn toàn một số phân đoạn mã — chẳng hạn khi nguyên mẫu sử dụng một thư viện chắp vá tạm thời hoặc một mẹo xử lý ngắn hạn không phù hợp về lâu dài. AI cũng có thể đẩy nhanh bước này. Giả sử mã nguyên mẫu đang lưu dữ liệu bằng mảng cục bộ, nhưng nay bạn cần tích hợp một cơ sở dữ liệu thực thụ. Prompt của bạn có thể như sau:

> Tích hợp cơ sở dữ liệu SQLite để lưu trữ các đầu việc thay cho mảng lưu trong bộ nhớ.

AI có thể cung cấp điểm khởi đầu cho quá trình tích hợp này, và sau đó bạn cần tinh chỉnh lại cho chuẩn xác.

Khi thực hiện những thay đổi này, bạn nên chuyển tâm thế từ “chế độ tạo nguyên mẫu nhanh” sang một cách tiếp cận kỹ nghệ kỷ luật hơn. Lúc này AI đóng vai trò là trợ lý giúp bạn nâng cao chất lượng mã nguồn — chứ không còn chỉ là cỗ máy phun ra thật nhanh các tính năng nữa. Động lực làm việc cũng có chút khác biệt: bạn sẽ đánh giá từng gợi ý của AI một cách khắt khe hơn khi tính ổn định và chất lượng đã trở thành ưu tiên hàng đầu. Như tôi từng nhắc ở Chương 4, các lập trình viên dày dạn kinh nghiệm (*senior*) có thể thu về lợi ích khổng lồ từ AI vì họ biết rõ điểm nào nên giữ và điểm nào phải sửa. Ở giai đoạn này, bạn sẽ phải vận dụng triệt để tư duy của một kỹ sư *senior*: bạn nắm trong tay bức tranh toàn cảnh về hệ thống cuối cùng, nên bạn giao cho AI thực hiện các cải tiến hoặc phần triển khai cụ thể.

Để cụ thể hóa cuộc thảo luận này, hãy xem xét một ví dụ ngắn. Hình dung một lập trình viên độc lập tên là Jane muốn xây dựng một ứng dụng web nhỏ giúp chuyển đổi dữ liệu từ tệp CSV thành biểu đồ. Cô dùng một trợ lý AI để dựng nhanh nguyên mẫu chỉ trong một dịp cuối tuần: một kịch bản Node.js cơ bản có API, cộng thêm một giao diện frontend đơn giản để tải tệp CSV lên và vẽ biểu đồ bằng một thư viện biểu đồ JavaScript. Cô trình diễn nguyên mẫu này cho một vài người dùng tiềm năng và nhận được phản hồi tích cực, thế là Jane quyết định biến nó thành một sản phẩm thực thụ (một dịch vụ web). Đây là cách cô thực hiện quá trình chuyển đổi:

### Gia cố phần Backend

API Node.js của nguyên mẫu ban đầu không có cơ chế xác thực (ai cũng có thể tải dữ liệu lên). Để đưa vào vận hành thực tế, cô cần tài khoản người dùng và hệ thống xác thực. Cô dùng AI để tích hợp một hệ thống xác thực (có thể dựa trên JWT). AI cung cấp phần giàn giáo dự án ban đầu, nhưng cô rà soát kỹ lưỡng để đảm bảo mật khẩu được băm (*hash*) đúng cách và các mã thông báo (*token*) được bảo mật an toàn. Cô cũng bổ sung bước kiểm tra tính hợp lệ của dữ liệu đầu vào tại điểm cuối (*endpoint*) tải tệp lên (điều mà AI trước đó đã bỏ qua), kết hợp giữa mã do AI gợi ý và những tinh chỉnh riêng của mình.

### Tái cấu trúc phần Frontend

Giao diện frontend ban đầu chỉ là một tệp HTML duy nhất với các thẻ `<script>` trỏ tới mạng phân phối nội dung (CDN) để lấy thư viện phụ thuộc. Jane quyết định tái cấu trúc thành một ứng dụng React có tổ chức bài bản nhằm dễ bảo trì. Trước tiên, cô yêu cầu AI tái cấu trúc dự án để sẵn sàng hơn cho môi trường *production* bằng cách dùng hệ thống đóng gói (*build system*) và `npm` thay cho các thẻ `<script>`. Sau đó, cô nhờ AI hỗ trợ tích hợp chúng dưới dạng các thành phần React. Chẳng hạn, nó chuyển đoạn mã vẽ biểu đồ từ nguyên mẫu thành một thành phần `<Chart>`. Jane tận dụng AI để tăng tốc viết các thành phần này, nhưng tự mình đảm bảo việc quản lý trạng thái và hệ thống phân cấp thành phần tuân thủ các thực hành tốt nhất (điều mà nguyên mẫu trước đó chưa cân nhắc sâu).

### Kiểm thử và kiểm tra hiệu năng

Jane viết các bài kiểm thử đơn vị cho những hàm trọng yếu (phân tích cú pháp CSV, chuyển đổi dữ liệu). Khi không chắc mình đã bao quát hết các trường hợp biên chưa, cô hỏi AI:

> Tôi nên kiểm thử những trường hợp biên nào cho việc phân tích cú pháp CSV?

AI gợi ý các tình huống như ô dữ liệu trống và các hàng có số cột không đồng đều, và cô lập tức đưa chúng vào bộ kiểm thử của mình. Cô cũng nhận ra rằng nguyên mẫu trước đó nạp toàn bộ tệp CSV vào bộ nhớ; với các tệp lớn, việc này có thể làm sập ứng dụng. Cô sửa lại mã để xử lý theo luồng (*stream*) và dùng AI để kiểm tra chéo lại logic *stream* của mình. Giờ đây ứng dụng có thể xử lý những tệp lớn hơn một cách đáng tin cậy.

### Trau chuốt giao diện người dùng (UI)

Giao diện nguyên mẫu ban đầu chỉ dừng ở mức dùng tạm được. Để làm sản phẩm thật, Jane đầu tư thêm thời gian cho trải nghiệm người dùng. Cô nhờ AI đề xuất một bố cục thích ứng đa màn hình (*responsive*) và có thể tích hợp thêm một CSS framework. AI thêm Bootstrap vào dự án, rồi cô dựa trên đó cải thiện diện mạo (biểu mẫu, nút bấm, bố cục). Sau đó cô tự tay tinh chỉnh thêm một số chi tiết CSS. Giai đoạn trau chuốt này không nặng về viết mã phức tạp mà thiên về các lựa chọn thiết kế, nhưng AI vẫn trợ giúp đắc lực bằng cách cung cấp nhanh mã nguồn cho các mẫu giao diện tiêu chuẩn (như thanh điều hướng và biểu tượng xoay báo đang tải).

Sau những nỗ lực đó, nguyên mẫu thô sơ thuở nào đã trở thành một ứng dụng gọn gàng, bảo mật và có khả năng mở rộng vượt trội, sẵn sàng phục vụ người dùng thực tế. Jane triển khai sản phẩm lên môi trường chạy thật với tâm thế tự tin vì cô đã bổ sung kiểm thử và rà soát kỹ lưỡng mã nguồn do AI sinh ra. Quá trình từ nguyên mẫu đến sản phẩm hoàn chỉnh này có thể chỉ tiêu tốn của cô vài tuần, trong khi tự viết toàn bộ sản phẩm từ con số không sẽ mất nhiều thời gian hơn gấp bội. AI đã tăng tốc cho nguyên mẫu ban đầu và tiếp tục hỗ trợ trong giai đoạn chuyển tiếp, nhưng sự giám sát và tái cấu trúc của con người — chính Jane — là yếu tố không thể thay thế để chạm tới chất lượng chuẩn *production*.

## Giải quyết các thách thức khi tạo nguyên mẫu bằng AI

Dù việc tạo nguyên mẫu bằng AI rất mạnh mẽ, nó không phải không có thách thức. Là một lập trình viên, bạn cần nhận thức rõ những vấn đề này và biết cách giảm thiểu chúng. Hai khía cạnh đặc biệt đáng lưu tâm là tình trạng phình phạm vi (*scope creep*) và bài toán tích hợp.

Vì việc thêm tính năng bằng AI quá dễ dàng, bạn có thể bị cám dỗ làm tới làm lui, liên tục thêm “chỉ một thứ nữa thôi” vào nguyên mẫu — hiện tượng được gọi là phình phạm vi. Điều này dễ dẫn đến một nguyên mẫu phình to không ngừng và cố gắng đóng vai sản phẩm cuối cùng. Hãy ghi nhớ mục đích của một nguyên mẫu: tập trung vào câu hỏi then chốt bạn cần giải đáp hoặc trải nghiệm cốt lõi cần chứng minh. Nếu bạn thấy mình đang loay hoay xây dựng hệ thống đăng nhập, cổng thanh toán, v.v., hãy tự hỏi liệu những thứ đó có thực sự cần thiết ở giai đoạn nguyên mẫu hay không. Có lẽ tốt hơn hết là tạo bản giả lập (*stub*) cho chúng (AI có thể sinh ra một luồng đăng nhập giả chỉ để mô phỏng, chứ không kết nối thật). Giữ nguyên mẫu gọn nhẹ và đúng trọng tâm sẽ tiết kiệm thời gian cho bạn, đồng thời giúp việc vứt bỏ hoặc làm lại về sau trở nên nhẹ nhàng hơn nhiều.

> **Giữ vững trọng tâm**
>
> Hãy viết ra mục tiêu của nguyên mẫu (“Chứng minh người dùng có thể tải lên tệp CSV và nhận được biểu đồ để kiểm chứng tính khả thi”) và lấy câu đó làm kim chỉ nam. Hãy tận dụng AI để đi tới mục tiêu thật nhanh, và cưỡng lại cám dỗ trau chuốt quá mức (*gold-plating*) cho nguyên mẫu.

Thách thức thứ hai là bài toán tích hợp với các hệ thống thực tế. Nguyên mẫu thường sử dụng dữ liệu giả lập (*mock data*) hoặc các hệ thống con giản lược. Nếu nguyên mẫu AI của bạn dùng dữ liệu giả hoặc một tệp lưu cục bộ, việc tích hợp nó với cơ sở dữ liệu hay dịch vụ thật trong môi trường *production* có thể không hề đơn giản. Khi tạo nguyên mẫu, hãy luôn ý thức rằng một số lối tắt đã được sử dụng. Chẳng hạn, có thể nguyên mẫu không thực sự gửi email mà chỉ ghi nhật ký ra *console*. Khi lên *production*, bạn sẽ cần một dịch vụ gửi email thực sự. AI có thể hỗ trợ tích hợp những thành phần đó về sau, nhưng bạn nên ghi chép theo dõi cẩn thận: hãy duy trì một danh sách “những việc cần giải quyết nếu dự án đi tiếp” ngay trong lúc làm nguyên mẫu. Nhờ vậy bạn sẽ không quên phần nào chỉ là giải pháp tạm thời. Nếu làm việc theo nhóm, hãy trao đổi rõ ràng những điểm này. Ví dụ, bạn có thể để lại một dòng chú thích ngay trong mã nguồn: `// TODO: integrate real email service here`. Thực tế là nhiều công cụ AI cũng tự động chèn sẵn các chú thích `TODO` như vậy khi chúng tạo ra một giải pháp rút gọn, điều này khá hữu ích.

Bằng cách lường trước những thách thức này, bạn có thể sử dụng AI tạo nguyên mẫu một cách hiệu quả mà không rơi vào các cái bẫy của nó. Khi được vận dụng một cách thấu đáo, thành quả bạn nhận được sẽ là một nguyên mẫu vững chắc được phát triển trong thời gian kỷ lục, sẵn sàng để chuyển hóa thành sản phẩm hoàn chỉnh hoặc gác lại sau khi đã rút ra được những bài học giá trị.

## Tóm tắt và Bước tiếp theo

Trong chương này, bạn đã thấy cách *vibe coding* có sự hỗ trợ của AI tăng tốc vượt bậc cho quy trình tạo nguyên mẫu. Bằng cách để AI gánh vác phần nặng nhọc của việc sinh mã, lập trình viên có thể đi từ ý tưởng đến mô hình chạy được với tốc độ chưa từng có. Tôi đã giới thiệu các công cụ như Vercel v0 để tạo giao diện UI, Lovable để dựng nguyên mẫu *full-stack*, cùng các IDE tích hợp AI như Cursor và Windsurf — mỗi công cụ phục vụ những khía cạnh khác nhau của việc tạo nguyên mẫu nhanh. Tôi cũng nhấn mạnh bản chất lặp lại của quá trình tạo nguyên mẫu bằng AI: sinh mã, chạy thử và tinh chỉnh theo các chu kỳ ngắn, với những prompt bằng ngôn ngữ tự nhiên dẫn dắt từng thay đổi.

Dù việc tạo nguyên mẫu bằng AI có thể cho ra một bản trình diễn hoạt động được chỉ trong vài giờ, chúng ta cũng đã thảo luận về bước chuyển giao cốt tử sang môi trường *production*. Thông điệp rất rõ ràng: một nguyên mẫu không phải là sản phẩm cuối cùng. Nó mới chỉ là bản nháp đầu tiên. Lập trình viên con người phải trực tiếp tái cấu trúc và gia cố mã nguồn, trong khi AI tiếp tục đồng hành hỗ trợ trên chặng đường đó (gợi ý cải tiến, sinh bài kiểm thử, v.v.). Những ví dụ thực tế về các cá nhân và đội ngũ áp dụng các kỹ thuật này cho thấy mức tăng năng suất rõ rệt — nguyên mẫu được hoàn thành trong vài ngày thay vì vài tuần, giúp thu nhận phản hồi từ người dùng và đưa ra quyết định kinh doanh nhanh hơn.

Đến lúc này, hẳn bạn đã cảm nhận được cách *vibe coding* biến việc tạo nguyên mẫu trở nên giống một phiên động não cùng trợ lý hơn là cặm cụi gõ mã khung lặp lại. Đó là một cảm giác hoàn toàn khác: mang tính đối thoại nhiều hơn, ở tầm khái quát cao hơn và nhanh hơn rất nhiều. Tuy nhiên, bạn cũng đã thấy tầm quan trọng của việc duy trì ý thức về chất lượng mã nguồn ngay cả trong một nguyên mẫu làm vội — và đặc biệt là khi phát triển nó vượt ra khỏi giai đoạn nguyên mẫu.

Sang Chương 7, tôi sẽ chuyển trọng tâm từ tạo nguyên mẫu nhanh sang phát triển ứng dụng web toàn diện với sự hỗ trợ của AI. Trong khi tạo nguyên mẫu là hành trình khám phá các khả năng, thì phát triển ở quy mô đầy đủ đòi hỏi những phương pháp tiếp cận có hệ thống đối với kiến trúc, triển khai và đưa ứng dụng vào vận hành.
