# Chương 2. Nghệ thuật viết Prompt: Giao tiếp hiệu quả với AI

Trong *vibe coding*, câu lệnh (*prompt*) chính là mã nguồn mới.

Cách bạn truyền đạt ý định cho AI tác động trực tiếp đến chất lượng mã nguồn mà nó sinh ra. Viết một *prompt* hay vừa là một nghệ thuật vừa là một môn khoa học, thường được gọi là *kỹ nghệ chế tác câu lệnh (prompt engineering)*. Chương này sẽ trang bị cho bạn những kỹ thuật để khai thác tối đa sức mạnh từ trợ lý lập trình AI. Chúng ta sẽ bắt đầu với những nguyên lý nền tảng giải thích vì sao prompt lại quan trọng, sau đó đi sâu vào bộ công cụ các kỹ thuật viết prompt từ cơ bản đến nâng cao. Bằng cách học cách tạo ra những prompt hiệu quả và tinh chỉnh chúng theo vòng lặp (Hình 2-1), bạn sẽ có thể đồng sáng tạo cùng AI một cách nhanh chóng và chính xác hơn.

![Hình 2-1](images/fig_2_1.png)

*Hình 2-1. Minh họa một chatbot hỗ trợ lập trình. Lập trình viên và AI tham gia vào một cuộc đối thoại: lập trình viên đưa ra chỉ dẫn hoặc câu hỏi (prompt), còn AI phản hồi bằng mã nguồn hoặc câu trả lời. Giao tiếp hiệu quả với AI thông qua các prompt được trau chuốt kỹ là chìa khóa để nhận được mã nguồn chính xác và hữu ích.*

## Nền tảng của Kỹ nghệ viết Prompt

Nếu vibe coding là cuộc trò chuyện giữa bạn và một mô hình AI, thì *prompt engineering* chính là kỹ năng nói đúng “ngôn ngữ” của AI để đạt kết quả tốt nhất. Một prompt được trau chuốt tốt có thể tạo nên ranh giới giữa một gợi ý mã nguồn lạc đề, đầy lỗi với một giải pháp hoàn hảo. Làm chủ prompt engineering nghĩa là hiểu cách dẫn dắt AI hiệu quả, cách cung cấp ngữ cảnh và cách lặp lại cùng AI khi câu trả lời đầu tiên chưa thực sự ưng ý.

Khi lập trình cùng AI, về bản chất bạn đang lập trình *thông qua* AI bằng ngôn ngữ tự nhiên. Prompt bạn đưa ra giống như một ngôn ngữ lập trình bậc cao mà trình thông dịch AI sẽ chuyển hóa thành mã nguồn thực thụ. Cũng như đầu ra của trình biên dịch chỉ tốt tương đương mã nguồn đầu vào, đầu ra của AI cũng chỉ tốt tương đương với prompt của bạn.

Vì sao prompt lại quan trọng đến vậy? Các *mô hình ngôn ngữ lớn (LLM)*, dù tinh vi đến đâu, cũng không biết đọc suy nghĩ. Chúng chỉ phản hồi dựa trên đầu vào được cung cấp. Những prompt mơ hồ hoặc diễn đạt kém có thể dẫn đến mã nguồn lạc đề hoặc sai lệch, trong khi một prompt rõ ràng và cụ thể có thể mang lại giải pháp trúng đích ngay từ lần thử đầu tiên. Trong lập trình truyền thống, bạn dành thời gian suy nghĩ về thuật toán và viết mã; trong vibe coding, bạn dành thời gian suy nghĩ về cách truyền đạt yêu cầu của mình cho AI. Đó là sự chuyển dịch trong khái niệm “viết mã”: bạn có thể viết một đoạn văn thay cho một hàm, nhưng bạn vẫn phải rành mạch và logic.

Hãy hình dung việc viết prompt giống như viết tài liệu kỹ thuật hoặc *user story* cho một lập trình viên mới vào nghề cực kỳ máy móc và câu nệ từng chữ — một người sẽ làm chính xác (và chỉ làm) những gì tài liệu ghi, có rất nhiều kiến thức nhưng lại không có lẽ thường (*common sense*) ngoài những mẫu từng thấy. Nếu chỉ dẫn (prompt) của bạn còn kẽ hở cho sự suy diễn, AI có thể tự lấp khoảng trống theo cách bạn không hề mong muốn. Do đó, học cách giao tiếp với AI giờ đây quan trọng chẳng kém gì việc học cú pháp của một ngôn ngữ lập trình trước kia.

Một lý do nữa khiến prompt trở nên thiết yếu là tính tái lập và khả năng tái sử dụng lâu dài. Nếu bạn tìm ra một prompt luôn sinh ra mã nguồn tốt cho một mẫu hoặc tác vụ nào đó, prompt ấy trở thành một mảnh tri thức quý giá (gần giống một đoạn mã mẫu hay *template*). Bạn có thể lưu lại hoặc dùng lại trong các ngữ cảnh tương tự. Trong đội ngũ, lập trình viên có thể chia sẻ cho nhau những mẫu prompt hiệu quả, tương tự như cách họ chia sẻ các thực hành viết mã chuẩn mực.

Cuối cùng, khi các mô hình ngày càng thông minh và tích hợp sâu hơn, chúng cho phép những tương tác phức tạp hơn. Thành thạo viết prompt sẽ giúp bạn khai thác các năng lực mới một cách nhanh chóng. Chẳng hạn, một số hệ thống tiên tiến cho phép bạn đính kèm các chỉ dẫn dài hoặc cung cấp cả tài liệu tham khảo làm ngữ cảnh cho mô hình. Biết cách cấu trúc đầu vào đó là chìa khóa để tận dụng trọn vẹn sức mạnh này.

Vì vậy, hãy coi việc viết prompt như một kỹ năng thiết yếu mới. Ở nhiều khía cạnh, viết prompt chính là lập trình. Điểm khác biệt chính là bạn viết bằng một ngôn ngữ tự nhiên (như tiếng Anh) để AI chuyển hóa thành mã nguồn. Nhưng bạn vẫn phải rõ ràng, logic và lường trước các trường hợp biên ngay trong phần mô tả của mình.

## Tính cụ thể và rõ ràng: Viết những Prompt mang lại kết quả

Một trong những nguyên tắc vàng của viết prompt (mà tôi sẽ trình bày đầy đủ hơn ở Chương 3) là phải cụ thể và rõ ràng về điều bạn muốn. Khác với đồng nghiệp con người, AI không thực sự hiểu mục tiêu của bạn vượt ra ngoài những từ ngữ bạn cung cấp. Một sai lầm phổ biến là đưa cho AI một prompt quá chung chung như “Làm cho tôi một trang web” rồi ngồi chờ phép màu. AI hoạt động hiệu quả hơn nhiều khi có chi tiết cụ thể.

Hãy luôn giả định rằng nó không biết gì về dự án của bạn ngoài những gì bạn cung cấp. Hãy đưa vào các chi tiết liên quan như ngôn ngữ lập trình, framework và thư viện, cũng như hàm hoặc đoạn mã cụ thể đang xét. Nếu có lỗi, hãy cung cấp nguyên văn thông báo lỗi và mô tả hàm đó đáng lẽ phải làm gì. Bất kỳ sự mập mờ hoặc khoảng trống suy diễn nào cũng có thể dẫn đến đầu ra ngoài ý muốn.

Ví dụ, thay vì viết “Viết một hàm sắp xếp,” bạn có thể nói:

> Viết một hàm Python `sort_by_lastname(customers)` nhận vào một danh sách bản ghi khách hàng (mỗi bản ghi có trường `first_name` và `last_name`) và trả về danh sách được sắp xếp theo `last_name` theo thứ tự bảng chữ cái. Kèm theo một chuỗi tài liệu (*docstring*) ngắn gọn và xử lý trường hợp thiếu họ bằng cách coi như chuỗi rỗng.

Prompt này đặt ra kỳ vọng rõ ràng về ngôn ngữ (Python), tên hàm và mục đích, cấu trúc đầu vào, khóa sắp xếp, yêu cầu bổ sung (docstring) và một trường hợp biên. Nó có khả năng cao sẽ tạo ra chính xác thứ bạn cần hoặc rất sát với mong muốn. Về bản chất, hãy tư duy như một người viết đặc tả: bạn càng đặc tả tác vụ chính xác bao nhiêu, AI càng ít phải đoán mò và bạn càng tốn ít vòng chỉnh sửa bấy nhiêu.

Các chiến lược giúp tăng tính cụ thể bao gồm:

*Nêu rõ ngôn ngữ hoặc môi trường*
: Nếu bạn muốn giải pháp bằng JavaScript, hãy nói rõ: “Viết một hàm JavaScript...” thay vì chỉ “Viết một hàm...”. Nếu muốn dùng cho một framework hoặc phiên bản cụ thể, hãy ghi rõ (“Dùng React Hooks...” hoặc “trong Python 3...”).

*Xác định phạm vi đầu ra*
: Bạn chỉ muốn một hàm đơn lẻ? Một tệp hay mô-đun hoàn chỉnh? Có kèm kiểm thử không? Ví dụ, “Chỉ cung cấp phần triển khai hàm” và “Cung cấp một kịch bản hoàn chỉnh có thể chạy ngay” sẽ cho ra hai phản hồi rất khác nhau.

*Đưa vào các yêu cầu và ràng buộc*
: Trong ví dụ đăng nhập ở chương trước, ta đã chỉ rõ độ dài mật khẩu và số lần thử tối đa. Hãy nghĩ đến các trường hợp biên hoặc ràng buộc và đưa chúng vào prompt. Nếu bạn cần mã tối ưu hiệu năng hoặc dùng một thuật toán nhất định, hãy nói rõ: “dùng độ phức tạp thời gian O(n) và không gian O(1)” hoặc “dùng phương pháp tìm kiếm nhị phân.”

*Tránh các đại từ tham chiếu mơ hồ*
: Đừng dùng những từ như *nó* khi không có tiền ngữ rõ ràng. Thay vì “Xử lý nó và trả về kết quả,” hãy viết “Xử lý mảng này và trả về mảng kết quả.”

*Chỉ định định dạng đầu ra mong muốn*
: Nếu bạn muốn AI chỉ xuất mã nguồn, hoặc xuất mã kèm chú thích hay giải thích, hãy ra lệnh rõ: “Chỉ đưa ra mã nguồn, không giải thích” hoặc “Cung cấp mã nguồn kèm một dòng chú thích ngắn cho mỗi bước.”

Một prompt rõ ràng sẽ đặt AI vào thế sẵn sàng thành công. Nếu bạn thấy câu trả lời của AI thường xuyên phải chỉnh sửa nhiều lần, hãy kiểm tra lại xem prompt của mình có đang bị thiếu chi tiết đặc tả hay không.

Sau đây là những điều *không* nên làm:

*Đừng viết cả một cuốn tiểu thuyết*
: Những prompt dài dòng lê thê chứa thông tin thừa có thể làm mô hình rối trí hoặc tập trung nhầm chỗ. Hãy súc tích nhưng đầy đủ trong phần mô tả. Chẳng hạn, bạn thường không cần rào trước bằng câu “Bạn là một lập trình viên đẳng cấp thế giới...” trong ngữ cảnh viết mã (một số người làm vậy khi dùng ChatGPT nói chung, nhưng với tác vụ lập trình thì thường không cần thiết và dễ gây nhiễu).

*Đừng mặc định AI sẽ tự điền đúng mọi chi tiết*
: Nếu một yếu tố nào đó là quan trọng (như an toàn luồng — *thread safety*, xử lý ký tự đặc biệt, v.v.), hãy nhắc đến nó. Nếu không được nhắc tới, hãy mặc định rằng AI có thể sẽ không xử lý nó.

*Tránh prompt mở mang tính “sáng tạo” khi bạn cần đầu ra tất định*
: Ví dụ, nói “Viết vài đoạn mã để phân tích dữ liệu” có thể khiến AI tự đoán xem bạn muốn phân tích kiểu gì. Thay vào đó, hãy chỉ rõ:

> Tính giá trị trung bình và độ lệch chuẩn của một danh sách các số.

Tóm lại, hãy *nói chính xác điều bạn muốn*. AI càng “biết” rõ bạn thực sự cần gì, nó càng đáp ứng tốt hơn. Nếu bạn thấy mình phải sửa lưng AI nhiều lần, hãy tự hỏi: liệu prompt ban đầu của mình đã đủ rõ ràng chưa?

## Tinh chỉnh lặp: Vòng phản hồi với AI

Ngay cả với những prompt rõ ràng, không phải lúc nào bạn cũng có được câu trả lời hoàn hảo ngay từ lần thử đầu tiên. Hãy xem việc tương tác với AI như một cuộc hội thoại hoặc một quy trình phát triển lặp. Đây chính là vòng phản hồi (*feedback loop*) mà tôi đã đề cập ở Chương 1.

Khi AI đưa ra mã nguồn, hãy rà soát nó một cách phản biện, hệt như với mã do con người viết. Nó có đáp ứng các yêu cầu không? Nếu chưa, hãy xác định điểm nào còn thiếu hoặc sai. Sau đó đưa ra phản hồi hoặc một prompt tinh chỉnh. Bạn có thể làm việc này trong giao diện AI hội thoại bằng cách tiếp tục cuộc trò chuyện, hoặc ngay trong trình soạn thảo bằng cách viết thêm một dòng chú thích để AI phản hồi.

Bằng cách cung cấp phản hồi cho AI, bạn đang lái nó tiến sát hơn tới kết quả mong muốn. Theo một nghĩa nào đó, bạn đang “huấn luyện” nó ngay tại chỗ cho bài toán riêng của mình. Kỹ nghệ viết prompt nâng cao giống như vòng lặp trong Hình 2-2: Prompt → Đầu ra của AI → Rà soát → Tinh chỉnh prompt → Đầu ra của AI → ... cho đến khi hài lòng. Giữ cho thay đổi ở mỗi vòng lặp thật nhỏ gọn là một mẹo hay; nếu bạn đập đi viết lại toàn bộ prompt quá nhiều, bạn có thể làm mất đi những phần tốt ở đầu ra trước đó.

![Hình 2-2](images/fig_2_2.png)

*Hình 2-2. Vòng lặp kỹ nghệ viết prompt nâng cao.*

Ví dụ, bạn có thể viết prompt:

> Viết một hàm nhận vào một danh sách số nguyên và trả về tổng của chúng.

AI trả về một hàm, nhưng đoạn mã mặc định danh sách không rỗng và không xử lý tốt danh sách rỗng. Khi đó bạn có thể trả lời:

> Trông ổn rồi. Tuy nhiên, hãy sửa lại để trả về 0 nếu danh sách rỗng.

AI sẽ cập nhật lại hàm tương ứng. Bằng cách này, bạn không phải viết lại prompt từ đầu; bạn chỉ yêu cầu AI điều chỉnh một điểm. AI vốn đã giữ ngữ cảnh của đoạn mã trước đó mà nó vừa đưa ra.

Nếu bạn đang dùng trợ lý nội tuyến (*inline assistant*), việc tinh chỉnh có thể là sửa trực tiếp mã và viết một chú thích như `# TODO: handle empty list` rồi xem AI gợi ý bản sửa cho dòng đó.

Một cách tinh chỉnh khác là đặt lại prompt với nhiều thông tin hơn nếu đầu ra đầu tiên chưa đúng. Giả sử bạn bảo “Sắp xếp một danh sách tên,” và nó viết mã sắp xếp phân biệt chữ hoa/thường trong khi bạn muốn không phân biệt hoa/thường. Bạn có thể diễn đạt lại:

> Sắp xếp một danh sách tên không phân biệt chữ hoa/thường.

Hoặc thậm chí:

> Đoạn mã trước sắp xếp có phân biệt hoa/thường. Hãy sửa lại để không phân biệt hoa/thường.

Khi gỡ lỗi, với những lỗi logic phức tạp hơn (nơi không có thông báo lỗi rõ ràng nào hiện ra nhưng kết quả lại sai), bạn có thể yêu cầu AI đi qua từng bước thực thi của mã. Ví dụ:

> Đi qua hàm này từng dòng một và theo dõi giá trị của `total` ở mỗi bước. Nó đang cộng dồn không đúng — logic bị sai ở đâu?

Đây là ví dụ về một prompt gỡ lỗi kiểu “vịt cao su” (*rubber duck debugging*): về cơ bản bạn đang yêu cầu AI mô phỏng lại quy trình gỡ lỗi mà con người hay làm bằng lệnh in hoặc trình gỡ lỗi.

Những prompt như vậy thường làm lộ ra các lỗi tinh vi như biến không được đặt lại giá trị hay điều kiện rẽ nhánh sai, bởi AI sẽ phải diễn giải trạng thái ở từng bước. Nếu bạn nghi ngờ một phần cụ thể của mã nguồn, bạn có thể phóng to vào chỗ đó:

> Giải thích xem lời gọi `filter` ở đây đang làm gì và liệu nó có đang loại bỏ nhiều phần tử hơn mức cần thiết không.

Đặt AI vào vai trò giải thích thường giúp làm lộ diện lỗi ngay trong quá trình nó tự giải thích.

Sau phần giải thích, cách hiệu quả tiếp theo là hỏi thẳng điều bạn cần:

> Nguyên nhân nào có thể gây ra lỗi này, và tôi có thể sửa nó bằng cách nào?

Điều này mời gọi AI vừa chẩn đoán vừa đề xuất giải pháp. Nếu câu trả lời đầu tiên của AI chưa rõ hoặc mới giúp được một phần, đừng ngại hỏi tiếp:

> Giải thích đó hợp lý đấy. Bạn có thể chỉ cho tôi cách sửa mã không? Vui lòng cung cấp đoạn mã đã sửa.

Trong môi trường chat, AI có sẵn lịch sử hội thoại nên có thể xuất thẳng đoạn mã đã chỉnh sửa. Nếu bạn đang dùng công cụ nội tuyến như Copilot trong VSCode hay Cursor mà không mở khung chat, bạn có thể viết một dòng chú thích ngay phía trên đoạn mã:

> `// BUG: returns NaN, fix this function and see how it autocompletes`

Tuy nhiên, nhìn chung thì khung chat tương tác vẫn cho lời giải thích thấu đáo hơn.

Một mẫu câu hỏi nối tiếp khác: nếu AI đưa ra bản sửa nhưng bạn chưa hiểu tại sao, hãy hỏi:

> Bạn có thể giải thích vì sao thay đổi đó giải quyết được vấn đề không?

Nhờ vậy, bạn rút kinh nghiệm được cho lần sau và kiểm tra chéo được xem lập luận của AI có vững chắc hay không.

Các LLM phát huy cực tốt với ví dụ và chỉ điểm sai sót. Nếu bạn chỉ ra chỗ sai hoặc đưa một ví dụ nhanh, AI có thể tiếp thu ngay:

> Nếu đầu vào là `[]`, nó phải trả về `0`, nhưng hiện tại đang báo lỗi.

Quá trình lặp lại này là hoàn toàn bình thường. Thực tế, cố nhồi nhét mọi chi tiết vào một prompt duy nhất đôi khi kém hiệu quả hơn so với vài lượt trao đổi qua lại. Hãy tận dụng điều đó làm lợi thế cho mình.

Hãy kiên nhẫn và cụ thể khi phản hồi. Thay vì nói “Không, sai rồi,” hãy nói rõ sai ở đâu hoặc cần gì:

> Đoạn mã này chưa xử lý đúng số âm. Nó cần coi các số âm là 0 khi tính tổng.

Ngoài ra, nếu AI đi chệch hướng, bạn có thể lái nó quay lại: đôi khi xóa đi làm lại hoặc diễn đạt lại từ đầu còn dễ hơn là cố cứu vãn một nỗ lực sai quá xa. Hãy dùng óc phán đoán của bạn. Nếu đầu ra của AI cho thấy nó đang hiểu sai hoàn toàn ý bạn, hãy làm rõ prompt lại từ đầu.

Trong quá trình tinh chỉnh, bạn cũng sẽ học được cách AI diễn giải prompt của mình. Điều này giúp cải thiện cách bạn viết prompt về sau. Bạn có thể nhận ra: “À, nó hiểu ‘hệ thống đăng nhập’ là làm cả giao diện UI luôn. Lần sau mình sẽ ghi rõ chỉ làm backend thôi.”

Hãy nghĩ việc này giống như gỡ lỗi mã nguồn: nếu đầu ra của AI bị sai, rất có thể “lỗi” nằm ở prompt của bạn chứ không phải ở bộ xử lý của AI. Cũng như bạn kiểm tra và sửa mã khi chương trình cho kết quả sai, bạn cần tinh chỉnh prompt khi AI sinh ra kết quả bất ngờ hoặc không chính xác. Cuộc hội thoại giữa bạn và AI giống như một phiên gỡ lỗi mà mỗi lượt trao đổi giúp bạn khoanh vùng và khắc phục vấn đề.

## So sánh hai Prompt

Hãy tưởng tượng bạn có một hàm Node.js đơn giản dùng để chuyển danh sách các đối tượng người dùng thành một bảng tra cứu theo ID người dùng. Tuy nhiên, nó đang ném ra lỗi. Đây là đoạn mã bị lỗi:

```javascript
// Hàm bị lỗi: chuyển đổi mảng người dùng thành bản đồ tra cứu theo ID
function mapUsersById(users) {
  const userMap = {};
  for (let i = 0; i <= users.length; i++) {
    // Lưu ý: dùng <= sẽ vượt quá giới hạn mảng ở vòng lặp cuối
    const user = users[i];
    userMap[user.id] = user;
  }
  return userMap;
}

// Ví dụ sử dụng:
const result = mapUsersById([{ id: 1, name: "Alice" }]);
```

Đoạn mã này đáng lẽ phải duyệt qua mảng `users` và dựng một đối tượng với các khóa là ID người dùng. Tuy nhiên, có một lỗi ở đây: vòng lặp dùng `i <= users.length` thay vì `i < users.length`. Điều này khiến `users[i]` bị `undefined` ở lượt lặp cuối cùng, dẫn đến lỗi thực thi (như cố truy cập thuộc tính `id` của `undefined`). Hãy xem một trợ lý AI có thể phản hồi ra sao trước hai prompt khác nhau về cùng vấn đề này (xem Hình 2-3).

![Hình 2-3](images/fig_2_3.png)

*Hình 2-3. So sánh tác động của chất lượng prompt: các prompt mơ hồ sinh ra mã chung chung hoặc sai lệch, trong khi các prompt cụ thể, có cấu trúc tốt tạo ra giải pháp chính xác và phù hợp ngữ cảnh.*

### Prompt kém

Đây là ví dụ về một prompt kém:

> Tại sao hàm `mapUsersById` của tôi không chạy?

Phản hồi của AI cho prompt kém (mô phỏng):

> Rất khó nói nếu không có thêm thông tin. Bạn có chắc hàm đang được gọi với một mảng người dùng hợp lệ không? Có thể vấn đề là `users` bị rỗng hoặc không phải mảng, khiến vòng lặp không chạy đúng. Cũng có thể có lỗi khi gán thuộc tính lên `userMap`. Hãy đảm bảo mỗi người dùng đều có thuộc tính `id`. Nếu `users` là `undefined` hoặc `null`, điều đó cũng khiến hàm không hoạt động.

Câu trả lời này khá mơ hồ. Prompt không đưa ra chi tiết nào ngoài tên hàm, nên AI phải đoán mò các nguyên nhân chung chung (“Có thể mảng bị rỗng hoặc không phải mảng,” “Đảm bảo mỗi người dùng có ID”). Nó đã không phát hiện ra lỗi thực sự.

Đây là kiểu phản hồi bạn nhận được khi câu hỏi thiếu thông tin đặc tả — mô hình chỉ có thể lặp lại các mẹo gỡ lỗi phổ thông. Nếu bạn là lập trình viên, câu trả lời này chẳng giúp ích gì mấy vì nó không chạm tới sai sót thật sự. Sự thiếu hụt ngữ cảnh và tính cụ thể trong prompt dẫn tới câu trả lời chung chung: về cơ bản là phiên bản AI của câu “Bạn đã thử tắt đi bật lại chưa?”. Điều này hoàn toàn trùng khớp với kinh nghiệm cộng đồng rằng prompt mơ hồ chỉ dẫn tới câu trả lời lạc đề hoặc sáo rỗng.

### Prompt cải tiến

Hãy thử lại lần nữa:

> Tôi có một hàm JavaScript `mapUsersById` dùng để chuyển đổi một mảng đối tượng người dùng thành một bảng tra cứu (object) với khóa là ID người dùng. Tuy nhiên, nó báo lỗi khi chạy. Ví dụ, khi tôi truyền `[ {id: 1, name: "Alice"} ]`, tôi nhận được `TypeError: Cannot read property 'id' of undefined`. Đây là mã nguồn của hàm:
>
> ```javascript
> function mapUsersById(users) {
>   const userMap = {};
>   for (let i = 0; i <= users.length; i++) {
>     const user = users[i];
>     userMap[user.id] = user;
>   }
>   return userMap;
> }
> ```
>
> Nó đáng lẽ phải trả về `{ "1": {id: 1, name: "Alice"} }`. Lỗi ở đâu và tôi có thể sửa như thế nào?

Phản hồi của AI cho prompt cải tiến (mô phỏng):

> Lỗi `Cannot read property 'id' of undefined` cho thấy tại một thời điểm nào đó, `user` bị `undefined`, và sau đó bạn cố truy cập `user.id`. Nhìn vào vòng lặp của bạn, vấn đề nằm ở cận của vòng lặp. Bạn đang dùng `i <= users.length`. Nếu `users.length` bằng 1 (cho một người dùng trong mảng), vòng lặp sẽ chạy với `i = 0` và `i = 1`. Khi `i` bằng 1, `users[1]` là `undefined` (vì chỉ số duy nhất trong mảng là 0). Do đó `user` trở thành `undefined` ở lượt lặp đó, và `user.id` ném ra lỗi `TypeError`. Cách sửa là đổi điều kiện vòng lặp thành `i < users.length` để `i` chạy từ `0` đến `users.length - 1`. Ví dụ:
>
> ```javascript
> for (let i = 0; i < users.length; i++) {
>   const user = users[i];
>   userMap[user.id] = user;
> }
> ```
>
> Bằng cách này, `i` sẽ là 0 cho phần tử đầu tiên (và duy nhất), rồi vòng lặp dừng lại. Với thay đổi đó, hàm của bạn sẽ không còn chạm phải `user` bị `undefined` nữa và sẽ chạy đúng như kỳ vọng, trả về `{"1": {id: 1, name: "Alice"}}` với đầu vào đã cho.

Phản hồi này chỉ thẳng đúng lỗi (dùng `<=` trong vòng lặp) và giải thích vì sao nó khiến `user` bị `undefined`. Sau đó nó cung cấp giải pháp mã đúng (`i < users.length`) và xác nhận kết quả kỳ vọng. Prompt cải tiến đã thành công vì tuân thủ các nguyên tắc của chúng ta: nó nêu rõ ngôn ngữ (JavaScript), mô tả mục đích của hàm, đính kèm nguyên văn thông báo lỗi cùng đầu vào mẫu, và cung cấp cả đoạn mã đang xét.

Hãy để ý cách AI dùng thông báo lỗi làm manh mối để tập trung vào cận vòng lặp — một prompt trúng đích đã giúp AI thực sự giải quyết vấn đề, mô phỏng hiệu quả cách một người gỡ lỗi tư duy: “`undefined` có thể xuất phát từ đâu? Rất có thể từ chỉ số vòng lặp.” Đây là minh chứng cụ thể cho lợi ích của những prompt chi tiết.

## Các kỹ thuật viết Prompt: Hộp đồ nghề giao tiếp hiệu quả

Giờ hãy đi vào các kỹ thuật cụ thể có thể nâng tầm kỹ năng viết prompt của bạn. Chúng giống như những mẫu thiết kế hay công thức bạn có thể dùng khi một chỉ dẫn thẳng thừng chưa đủ hoặc khi bạn muốn dẫn dắt AI theo một hướng nhất định.

Bằng cách làm chủ các kỹ thuật này, bạn có thể xử lý hàng loạt tình huống: ra lệnh cho AI bằng tiếng Anh đời thường, đưa ví dụ cho nó, buộc nó giải thích hoặc định hình cấu trúc đầu ra, hay đặt nó vào các tâm thế và vai trò khác nhau. Tất cả đều giúp bạn dẫn dắt AI tạo ra chính xác thứ bạn cần.

Các kỹ thuật viết prompt không loại trừ lẫn nhau; bạn sẽ thường xuyên kết hợp nhiều kỹ thuật cùng lúc để đạt kết quả tốt nhất, nhất là với những tác vụ phức tạp.

> **Một lưu ý về văn phong:** Khi áp dụng các kỹ thuật này, hãy điều chỉnh giọng điệu cho phù hợp với mô hình. Nhiều mô hình phản hồi tốt với các chỉ dẫn lịch sự hoặc trung tính. Bạn không cần dùng ngôn ngữ cổ điển hay quá trang trọng. Trực diện nhưng lịch sự thường rất hiệu quả: “Vui lòng làm X” hoặc “Hãy làm Y”. Ví dụ, với kỹ thuật chuỗi tư duy (*chain-of-thought - CoT*), một cụm từ phổ biến là “Hãy suy nghĩ từng bước một” (*Let’s think step-by-step*). Các mô hình như GPT-4 nhận diện đây là tín hiệu để trình bày lập luận.

### Prompt không ví dụ (Zero-Shot Prompting)

*Zero-shot prompting* đơn giản là yêu cầu mô hình làm một việc mà không cung cấp bất kỳ ví dụ hay hướng dẫn bổ sung nào ngoài câu lệnh chính. Về cơ bản, mô hình giải quyết tác vụ từ “không” (*zero*) ví dụ mẫu.

*Khi nào nên dùng:* Đây là kịch bản phổ biến nhất: bạn chỉ việc yêu cầu thứ bạn muốn bằng ngôn ngữ tự nhiên. Nếu tác vụ mang tính tiêu chuẩn và prompt rõ ràng, cách này thường đã đủ.

*Ví dụ:*

> Viết một hàm Python kiểm tra xem một số có phải số nguyên tố hay không.

Đây là zero-shot. AI nhiều khả năng sẽ tạo ra một hàm kiểm tra số nguyên tố bằng vòng lặp hoặc phép chia thử.

*Ưu điểm:* Nhanh gọn và tận dụng trực tiếp tri thức đã học của mô hình. Các mô hình hiện đại xử lý phản hồi zero-shot tốt đáng ngạc nhiên cho rất nhiều tác vụ lập trình, đặc biệt nếu chúng phổ biến (như kiểm tra số nguyên tố, sắp xếp hay xử lý chuỗi).

*Nhược điểm:* Nếu tác vụ khác thường hoặc định dạng đầu ra có yêu cầu riêng, zero-shot có thể cho ra kết quả chưa khớp hẳn nhu cầu ngay lần đầu, bởi mô hình có nhiều cách hiểu khác nhau.

Thông thường, thử zero-shot trước cho các việc đơn giản là ý hay. Nếu kết quả lệch hướng, bạn có thể chuyển sang tinh chỉnh hoặc dùng các kỹ thuật khác.

### Prompt một ví dụ và vài ví dụ (One-Shot và Few-Shot Prompting)

*One-shot prompting* nghĩa là bạn cung cấp đúng một ví dụ về điều bạn muốn (đầu vào và đầu ra mong muốn) ngay trong prompt; *few-shot prompting* nghĩa là cung cấp vài ví dụ (thường từ hai đến năm ví dụ) trước khi yêu cầu mô hình thực hiện tác vụ trên một đầu vào mới.

Cách này giống như chỉ cho mô hình thấy: “Đây là cách tôi giải quyết một trường hợp. Giờ hãy làm trường hợp tiếp theo tương tự như vậy.”

*Khi nào nên dùng:* Kiểu prompt này hữu ích khi mô hình có thể chưa biết chính xác định dạng hay phong cách bạn cần, hoặc khi tác vụ hơi đặc thù. Bằng cách đưa ví dụ, bạn giảm thiểu sự mơ hồ.

*Ví dụ (one-shot):* Giả sử bạn đang dùng một ngôn ngữ hoặc phong cách mã giả mà mô hình ít gặp. Chẳng hạn bạn muốn mã giả theo một định dạng riêng. Prompt của bạn có thể là:

```text
Chuyển đổi các chỉ dẫn tiếng Anh sau sang mã giả kiểu Python.

Chỉ dẫn mẫu: "Tính giai thừa của n":
Mã giả mẫu:
function factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n-1)

Chỉ dẫn: "Tìm số lớn nhất trong một danh sách"
Mã giả:
```

Bạn đã cung cấp một ví dụ (tính giai thừa) kèm định dạng mong muốn. Giờ đây mô hình nhiều khả năng sẽ tạo ra mã giả cho chỉ dẫn “số lớn nhất” theo định dạng tương tự (có hàm, có `if`/`else` hoặc vòng lặp khi cần).

*Ví dụ (few-shot):* Giả sử bạn muốn AI dùng một thuật toán cụ thể. Bạn có thể đưa cho nó một ví dụ nhỏ hơn của thuật toán đó đang chạy như một gợi ý. Hoặc nếu bài toán có nhiều đáp án đúng nhưng bạn chuộng một cách cụ thể, ví dụ mẫu sẽ đẩy mô hình đi theo hướng đó.

Few-shot prompting cực kỳ mạnh trong việc ép định dạng; chẳng hạn:

```text
Chuyển đổi các câu tiếng Anh sau thành truy vấn SQL.
1. "Lấy tất cả nhân viên được tuyển sau năm 2020" -> SELECT * FROM Employees WHERE Hire_Date > '2020-01-01';
2. "Liệt kê tên khách hàng đã mua hàng trong tháng trước" -> SELECT Name FROM Customers JOIN Purchases ON ... WHERE Purchase_Date > ...;
3. "Đếm số sản phẩm đã hết hàng" ->
```

Ở đây, một khi bạn đã đưa hai ví dụ chuyển từ tiếng Anh sang SQL, AI rất có khả năng sẽ trả lời đúng truy vấn thứ ba bằng cách bám theo khuôn mẫu. Ví dụ few-shot cũng áp dụng được cho viết mã: cho AI xem phong cách bạn muốn qua một mẫu nhỏ rồi yêu cầu thêm. Nó giống như đưa cho AI một tập dữ liệu huấn luyện thu nhỏ ngay bên trong prompt.

*Ưu điểm:* Bạn có thể đạt được đầu ra theo phong cách cực kỳ đặc thù. Kỹ thuật này cũng giúp mô hình xử lý tốt các tác vụ đòi hỏi tuân theo mẫu hoặc áp dụng lặp lại một khái niệm.

> **Cửa sổ ngữ cảnh (Context Window):** Thuật ngữ *cửa sổ ngữ cảnh* chỉ lượng văn bản tối đa (tính bằng *token*) mà một mô hình ngôn ngữ có thể xử lý trong một lượt tương tác duy nhất, bao gồm cả prompt đầu vào lẫn phản hồi được sinh ra. Đây là một giới hạn của các mô hình AI hiện nay — một khi chạm ngưỡng này, mô hình không thể xử lý thêm thông tin. Khi soạn prompt, mọi thứ bạn đưa vào (chỉ dẫn, ví dụ, dữ liệu và khoảng trống cần cho câu trả lời) đều phải nằm gọn trong dung lượng cố định này.

*Nhược điểm:* Đặc biệt với few-shot prompting, prompt sẽ dài ra (ngốn nhiều dung lượng cửa sổ ngữ cảnh). Với các ví dụ quá lớn hoặc phức tạp, nó có thể “ăn” hết đáng kể sức chứa của mô hình. Nhưng thường thì một hai ví dụ nhỏ là vừa đẹp.

*Mẹo:* Nếu bạn muốn mô hình tuân thủ nghiêm ngặt một cấu trúc đầu ra nhất định, việc đưa ví dụ gần như bảo đảm nó khớp đúng cấu trúc đó thay vì trả về một đoạn văn tự do khiến bạn phải mất công tách lọc.

### Prompt Chuỗi tư duy (Chain-of-Thought Prompting)

*Chain-of-thought (CoT)* prompting là kỹ thuật yêu cầu mô hình suy nghĩ từng bước một hoặc trình bày lập luận trước khi đưa ra đáp án cuối cùng. Nói cách khác, bạn khuyến khích mô hình phân rã bài toán.

*Khi nào nên dùng:* Hữu ích cho những bài toán phức tạp đòi hỏi suy luận và tính toán nhiều bước, hoặc khi bạn nghi ngờ mô hình dễ mắc sai lầm nếu nhảy thẳng tới kết quả. Nó cũng rất có ích nếu bạn muốn có phần giải thích trong đầu ra.

> **Toán tổ hợp (Combinatorial Math):** Toán tổ hợp xử lý việc đếm, sắp xếp và chọn lựa đối tượng theo các quy tắc hoặc ràng buộc cụ thể. Các bài toán phổ biến gồm tính chỉnh hợp/hoán vị (sắp xếp có xét thứ tự), tổ hợp (chọn lựa không xét thứ tự) và các nguyên lý đếm khác. Ký hiệu then chốt gồm “tổ hợp chập $k$ của $n$” (viết là $C(n,k)$ hoặc ${}_nC_k$), biểu thị số cách chọn $k$ phần tử từ tổng số $n$ phần tử, tính theo công thức $n! / (k!(n-k)!)$. Các phép tính này xuất hiện thường xuyên trong xác suất, thống kê và toán rời rạc.

*Ví dụ:* Thay vì chỉ hỏi một bài toán tổ hợp như “12 chọn 4 bằng bao nhiêu?” rồi nhận một con số, bạn có thể nói:

> Hãy giải bài toán 12 chọn 4 từng bước một.

Khi đó mô hình có thể phác ra:

> 12 chọn 4 = 12!/(4!*8!) = ... = 495

Trong lập trình, CoT rất hữu dụng cho các tác vụ thuật toán hóc búa. Bạn có thể thử prompt sau:

> Giải thích từng bước cách trộn hai danh sách đã sắp xếp, sau đó cung cấp mã Python.

Mô hình trước hết sẽ phác thảo đại ý như:

> Chúng ta sẽ dùng hai con trỏ bắt đầu từ đầu mỗi danh sách, so sánh các phần tử, nối phần tử nhỏ hơn vào danh sách kết quả và dịch chuyển con trỏ đó, cứ thế tiếp tục…

Sau đó nó mới đưa ra mã nguồn. Cách này đảm bảo nó đã cấu trúc đúng giải pháp trước khi bắt tay vào viết mã.

Một công dụng khác là gỡ lỗi hoặc hiểu đầu ra:

> Đi qua từng bước logic để xác định xem số 19 có phải số nguyên tố hay không, rồi đưa ra kết quả.

Mô hình có thể liệt kê các phép chia cho số nguyên tố, rồi kết luận:

> 19 là số nguyên tố.

*Ưu điểm:* Cải thiện độ chính xác trên các tác vụ đòi hỏi suy luận. Có nhiều bằng chứng nghiên cứu cho thấy việc yêu cầu mô hình “nói thành tiếng quá trình nghĩ” mang lại kết quả tốt hơn hẳn ở các bài toán toán học và logic. Nó cũng cho bạn cái nhìn vào quy trình xử lý của mô hình, vừa có tính hướng dẫn vừa giúp bạn tin tưởng câu trả lời hơn.

*Nhược điểm:* Đầu ra dài hơn (có thể không phải thứ bạn muốn trong mã nguồn cuối cùng). Ngoài ra, một số giao diện (như trình tự động hoàn thành mã thông thường) không được thiết kế để hiển thị phần lập luận tách biệt với mã. Kỹ thuật này phổ biến hơn trong kịch bản hỏi đáp hoặc chat. Tuy nhiên, bạn có thể ra lệnh cho mô hình đưa phần lập luận vào dưới dạng chú thích trong mã — một mẹo rất hay để có được đoạn mã được chú thích cặn kẽ.

### Prompt phân vai (Role Prompting)

*Role prompting* nghĩa là bạn yêu cầu AI đảm nhận một danh tính hoặc vai trò nhất định có thể ảnh hưởng đến cách nó phản hồi.

*Khi nào nên dùng:* Hữu ích khi bạn muốn định hướng văn phong hoặc mức độ chi tiết của câu trả lời, hay muốn có một góc nhìn chuyên biệt. Chẳng hạn, AI vào vai “chuyên gia” có thể đưa ra giải pháp nâng cao hoặc giải thích sâu hơn, còn vai “người mới” có thể khiến nó giải thích các khái niệm cơ bản dễ hiểu hơn.

*Ví dụ:*

- Bạn là một giảng viên Python. Hãy giải thích đoạn mã sau rồi chỉnh sửa lại cho chuẩn phong cách Python (*Pythonic*) hơn.
- Hãy đóng vai một chuyên viên phân tích bảo mật. Đây là một đoạn mã. Hãy chỉ ra mọi lỗ hổng bảo mật nếu có.
- Hãy giả làm một công cụ kiểm tra mã (*linter*) để soi các vấn đề về phong cách viết mã.

Điều này có thể tác động đáng kể tới phản hồi. Giao cho AI vai chuyên viên bảo mật có thể khiến nó tập trung vào những thứ bình thường nó bỏ qua (như xác thực đầu vào, thực hành viết mã an toàn hay lỗ hổng tiềm ẩn). Vai giảng viên có thể khiến nó giải thích rành mạch hơn và không mặc định người nghe đã biết sẵn kiến thức nền.

Khi viết mã, trước lúc yêu cầu sinh mã bạn có thể nói:

> Bạn là một lập trình viên C++ lão luyện am hiểu sâu về tối ưu hóa, đang hướng dẫn cho một lập trình viên mới vào nghề.

Kết quả nhiều khả năng sẽ dùng các tính năng C++ nâng cao hơn và giải thích vì sao lại chọn hướng đó, cân bằng giữa độ tinh xảo kỹ thuật và sự rõ ràng mang tính sư phạm.

*Ưu điểm:* Kỹ thuật này điều hướng được giọng điệu và độ sâu của câu trả lời. Nó giúp may đo giải pháp theo mức độ phức tạp hoặc kỹ lưỡng mong muốn. Rất tiện nếu bạn cần một giải pháp thật đơn giản (bảo nó đóng vai người mới để tránh các mẹo phức tạp) hoặc một giải pháp tối ưu triệt để (bảo nó đóng vai bậc thầy hiệu năng).

*Nhược điểm:* Đôi khi mô hình quá sa đà vào nhân vật (một “giảng viên” có thể bắt đầu giảng giải lại những thứ bạn đã biết thừa). Ngoài ra, một số hệ thống an toàn AI khá nhạy cảm với một vài mô tả vai trò — đặc biệt là những vai gợi ý sự lừa dối, giả mạo thẩm quyền hay hành vi gây hại tiềm ẩn — dù các vai trò kỹ thuật và nghề nghiệp thông thường như “chuyên viên phân tích dữ liệu” hay “kỹ sư phần mềm” hầu như luôn hoạt động trơn tru.

### Prompt theo ngữ cảnh (Contextual Prompting)

*Contextual prompting* nghĩa là cung cấp cho AI thêm ngữ cảnh hoặc thông tin bổ sung vượt ra ngoài mô tả tác vụ trực tiếp. Các mô hình AI không có trí nhớ dài hạn về toàn bộ dự án của bạn trừ khi bạn đưa vào trong prompt (hoặc qua cửa sổ ngữ cảnh tích hợp trong các IDE tiên tiến). Vì thế, nếu muốn AI viết mã ăn khớp với codebase hiện có, hãy trao cho nó ngữ cảnh đó. Về cơ bản, bạn cung cấp dữ liệu hoặc bối cảnh liên quan như một phần của prompt.

*Khi nào nên dùng:* Dùng khi việc giải quyết bài toán đòi hỏi phải biết một số dữ liệu hoặc định nghĩa mà mô hình có thể không biết hoặc không nhớ chính xác từ lúc huấn luyện. Hoặc dùng khi bạn muốn đảm bảo tính nhất quán với một thông tin bên ngoài nào đó (như đặc tả API hay phần hội thoại trước đó).

*Ví dụ:*

Nếu bạn có một cấu trúc dữ liệu và muốn đoạn mã làm việc đúng với nó, bạn có thể dán định nghĩa lớp đó vào:

```python
Cho lớp dưới đây, hãy triển khai hàm X.

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# Bây giờ hãy viết hàm đếm số nút trong một danh sách liên kết bắt đầu từ head.
```

Bằng cách đính kèm định nghĩa lớp, bạn giúp AI chắc chắn dùng đúng `Node.value` và `Node.next` trong mã của nó.

Nếu muốn dùng một API cụ thể, hãy đính kèm một đoạn tài liệu vào prompt:

> Dùng thư viện `requests`, hãy lấy dữ liệu từ API. (API trả về JSON có định dạng: `{...}`)

Chỉ cần đưa vào một ví dụ ngắn về cách dùng API từ tài liệu, AI có thể bắt chước theo ngay.

Để khử nhập nhằng:

> Dùng thuật ngữ *student* để chỉ học sinh trung học phổ thông, hãy viết một hàm…

Nếu từ *student* có thể gây hiểu nhầm trong ngữ cảnh, bạn đã làm rõ nó ngay từ đầu.

*Ưu điểm:* Bạn neo giữ AI vào đúng ngữ cảnh mình quan tâm. Nó ít có nguy cơ đoán sai khi bạn đã cung cấp sẵn sự thật. Điều này cực kỳ hữu ích nếu AI vốn không thể nhớ hoặc biết các chi tiết đặc thù trong trường hợp của bạn.

*Nhược điểm:* Kỹ thuật này làm prompt dài hơn. Ngoài ra, đôi khi mô hình có thể lặp lại nguyên văn ngữ cảnh đã cung cấp vào câu trả lời (như chép lại các dòng từ đoạn tài liệu vào mã nếu không để ý). Nhưng thông thường nó sử dụng khá hợp lý.

*Mẹo:* Nếu bạn có một ngữ cảnh lớn (như một lược đồ lớn hoặc rất nhiều dòng mã), đôi khi tóm tắt các yếu tố cốt lõi cho mô hình sẽ tốt hơn là nhét nguyên văn mọi thứ. Cách này giúp bạn nằm gọn trong giới hạn ngữ cảnh mà vẫn đảm bảo mô hình nhận được thông tin quan trọng nhất. Tuy nhiên, nếu nội dung đủ nhỏ, cứ đưa nguyên bản vào.

Việc nêu các ràng buộc cũng rất hữu ích: ràng buộc hiệu năng (“Tối ưu đạt O(n log n) hoặc tốt hơn”), ràng buộc tương thích (“Phải chạy được trên Python 3.8”), hoặc lựa chọn thư viện (“Chỉ dùng thư viện chuẩn, không dùng gói phụ thuộc ngoài”). Những điều này đóng vai trò như rào chắn an toàn giúp AI không đề xuất thứ gì vượt khỏi giới hạn cho phép.

### Siêu câu lệnh (Metaprompting)

*Metaprompting* là việc đưa ra các chỉ dẫn về chính *đầu ra*, chứ không chỉ nói giải pháp phải làm gì. Nó giống như dặn AI cách định dạng hoặc cách tiếp cận giải pháp.

*Khi nào nên dùng:* Hữu ích khi bạn cần câu trả lời theo một định dạng hoặc phong cách cụ thể, hoặc khi bạn muốn kiểm soát cách AI xử lý bài toán.

*Ví dụ:*

> Trước hết, giải thích hướng tiếp cận trong hai câu, sau đó cung cấp mã nguồn.

Cách này đảm bảo AI không nhảy bổ ngay vào viết mã:

> Không sử dụng bất kỳ thư viện nào trong giải pháp.

Câu này đặt một ràng buộc lên giải pháp:

> Định dạng đầu ra dưới dạng JSON.

Hữu ích nếu bạn dùng AI để tạo dữ liệu chứ không phải mã nguồn:

> Chỉ cung cấp phần thân hàm, không kèm dòng định nghĩa hàm.

Rất tiện nếu bạn muốn chèn phần thân vào mã sẵn có:

> Nếu đầu vào không hợp lệ, thay vì báo lỗi, hãy trả về `None`.

Đây không hẳn là định dạng đầu ra, nhưng nó chỉ dẫn AI cách hành xử trong những tình huống cụ thể.

*Ưu điểm:* Bạn nhận được chính xác thứ mình cần, theo đúng cách mình cần, không phải chỉnh sửa lặt vặt thêm. Điều này tối quan trọng cho một số kịch bản. Nếu bạn dự định đưa đầu ra của AI vào một *pipeline* tự động, bạn thực sự cần định dạng nhất quán tuyệt đối.

*Nhược điểm:* Nếu chỉ dẫn xung đột với phong cách mặc định của mô hình, đôi khi nó chỉ tuân thủ một nửa hoặc bạn phải nhấn mạnh lại. Chẳng hạn, dù bạn nói “chỉ mã nguồn, không giải thích,” thỉnh thoảng mô hình vẫn chèn thêm một dòng chú thích nhỏ. Thường thì diễn đạt dưới dạng mệnh lệnh trực tiếp sẽ hiệu quả hơn:

> Không kèm theo bất kỳ giải thích nào; chỉ xuất mã nguồn bên trong một khối mã duy nhất.

Các mô hình như GPT tuân theo chỉ dẫn kiểu này khá tốt.

### Tự nhất quán: Nhiều đầu ra và Bỏ phiếu đa số (Self-Consistency)

*Self-consistency* là một chiến lược hơn là một kiểu viết prompt. Ý tưởng là lấy nhiều đầu ra cho cùng một prompt rồi chọn ra phương án tốt nhất hoặc xuất hiện nhiều nhất. Như Sander Schulhoff của Learn Prompting lưu ý, tính tự nhất quán dựa trên nguyên lý rằng nếu bạn hỏi mô hình nhiều lần (với chút độ ngẫu nhiên) và nhiều câu trả lời trùng khớp nhau, thì sự đồng thuận đó nhiều khả năng là đúng.

*Khi nào nên dùng:* Hữu ích cho những bài toán phức tạp mà bạn không chắc câu trả lời đầu tiên của mô hình đã đúng chưa, đặc biệt khi bạn khó tự mình kiểm chứng nhanh, hoặc muốn kiểm tra độ tự tin của AI xem nó có trả về cùng một kết quả lặp đi lặp lại không.

*Cách dùng thủ công:* Trên một số nền tảng (như ChatGPT), bạn có thể bấm “Regenerate answer” (Tạo lại câu trả lời). Hoặc bạn có thể sao chép prompt sang một phiên trò chuyện mới xem nó có ra cùng kết quả không. Nếu bạn lấy ba câu trả lời mà hai câu giống nhau và một câu khác, bạn có thể tin vào hai câu giống nhau đó (giả sử bài toán chỉ có một đáp án đúng).

Trong ngữ cảnh lập trình, nếu đang sinh mã cho một việc mang tính tất định, thường nó sẽ cho ra mã rất giống nhau qua mỗi lần chạy (chỉ khác chút ít ở tên biến hoặc phong cách). Nhưng nếu đó là một câu hỏi thuật toán (như “Đoạn mã này xuất ra gì?”), bạn có thể kiểm tra qua nhiều lần chạy.

Kỹ thuật này mạnh hơn trong các tác vụ phi lập trình (như câu đố logic) nhưng vẫn rất đáng lưu tâm.

*Một góc nhìn khác — prompt tổ hợp (ensemble prompting):* Bạn thực sự có thể yêu cầu mô hình ngay trong một prompt cân nhắc nhiều khả năng khác nhau:

> Hãy đưa ra hai giải pháp khác nhau cho bài toán này.

Sau đó bạn có thể xem mình thích cách nào hơn hoặc kiểm thử cả hai. Điều này giống như tự nhất quán trong một lượt vì bạn nhận được nhiều phương án cùng lúc.

*Ưu điểm:* Kỹ thuật này giúp tăng độ tin cậy của giải pháp nếu nhiều lần thử hội tụ về cùng một kết quả. Ngoài ra, bạn còn có được sự đa dạng (rất tốt nếu muốn chọn giải pháp thanh lịch nhất trong nhiều cách).

*Nhược điểm:* Tốn thời gian gọi nhiều lần và so sánh các đầu ra.

Trên thực tế, nếu không chắc chắn về một câu trả lời, tôi thường đặt lại câu hỏi theo cách diễn đạt khác xem có nhận được cùng đáp án không. Nếu có, tôi tự tin hơn rằng nó đúng.

### Prompt ReAct (Suy luận + Hành động)

*ReAct (Reason + Act)* là một kỹ thuật viết prompt nâng cao kết hợp giữa suy luận và hành động. Nó khiến mô hình không chỉ suy nghĩ như CoT, mà còn thực hiện các hành động như tính toán, gọi API hoặc dùng công cụ. (Xem *ReAct Prompt Engineering Guide* để tìm hiểu thêm). Trong thực tế hiện nay, kỹ thuật này thường được dùng cùng các framework như LangChain, nơi AI có thể xuất ra một định dạng đặc biệt mà chương trình diễn giải thành hành động (như một lệnh cần thực thi hoặc một truy vấn cần chạy), rồi nạp kết quả trở lại cho AI.

Trong phạm vi của chúng ta (khi không có môi trường thực thi nằm sẵn trong vòng lặp), bạn vẫn có thể áp dụng một dạng ReAct bằng cách yêu cầu AI phác thảo kế hoạch trước rồi mới xuất kết quả. Nó tương tự CoT nhưng hướng cụ thể tới việc dùng công cụ hoặc thực hiện các tác vụ con.

*Ví dụ:*

> Dùng Python, hãy xác định thời tiết hiện tại ở Paris và in ra màn hình.

Nếu không có khả năng duyệt web, AI không thể thực sự biết thời tiết hiện tại. Một hướng tiếp cận ReAct sẽ khiến AI suy luận qua bài toán bằng cách phát biểu trước:

> Tôi cần truy cập dữ liệu thời tiết hiện tại cho Paris, việc này đòi hỏi gọi một API thời tiết.

Sau đó AI sẽ thử dùng một công cụ sẵn có để thực hiện lời gọi API đó. Nếu thành công, nó nhận được dữ liệu thời tiết thật; nếu không có công cụ nào, nó có thể thừa nhận giới hạn hoặc làm việc với dữ liệu giả định. Cuối cùng, AI sẽ viết mã Python hiển thị thông tin thời tiết, lồng ghép bất kỳ dữ liệu nào nó thu thập được qua quá trình suy luận và hành động này.

Khi không có quyền truy cập công cụ bên ngoài, ReAct có thể không quá thiết thực cho các tác vụ viết prompt đơn giản. Tuy nhiên, khi đánh giá các công cụ AI cho tổ chức của bạn, việc xác định xem chúng có thể truy cập thông tin mới nhất từ internet hay không là một tiêu chí năng lực sống còn. Nhiều mô hình AI hoạt động với *mốc ngắt tri thức (knowledge cutoff)*, nghĩa là dữ liệu huấn luyện của chúng chỉ kéo dài tới một ngày cụ thể, dẫn đến thông tin lỗi thời đối với những chủ đề biến đổi nhanh.

Nếu bạn đang dùng một môi trường mà AI có thể thực thi mã (như tích hợp Jupyter hoặc các nền tảng tương tự), bạn có thể triển khai ReAct bằng cách ra lệnh cho hệ thống:

> Đầu tiên hãy viết một bài kiểm thử cho hàm này, chạy nó, sau đó điều chỉnh mã nguồn tương ứng.

Điều này minh họa mẫu ReAct qua một bước suy luận (viết kiểm thử), tiếp nối bằng một hành động (chạy kiểm thử), rồi điều chỉnh mã dựa trên kết quả. Tuy nhiên, việc điều phối các quy trình như vậy thuần túy qua prompt đòi hỏi kỹ thuật viết prompt nâng cao và hạ tầng kỹ thuật phù hợp.

*Cách dùng đơn giản hơn:* Bạn có thể mô phỏng một phiên hỏi đáp nơi AI có các bước trung gian bắt chước hành động:

> Hãy suy nghĩ từng bước và nếu cần, hãy thực hiện các phép tính.

Nó thực chất là CoT nhưng với giọng điệu mệnh lệnh hơn.

*Ưu điểm:* Khi khả dụng, nó giải quyết được những bài toán cần thông tin bên ngoài hoặc thử-sai lặp lại (như việc AI tự sửa lỗi bằng cách chạy thử mã thật). Trong ngữ cảnh gỡ lỗi, một AI biết tự chạy mã để kiểm tra thực sự rất tuyệt vời.

*Nhược điểm:* Kỹ thuật này không dễ tiếp cận rộng rãi nếu thiếu công cụ chuyên biệt. Và nếu bạn chỉ viết prompt kiểu đó trong ChatGPT thông thường, nó sẽ hoặc tự tưởng tượng ra hành động, hoặc chỉ làm mỗi bước CoT.

Đối với mục đích viết prompt của chúng ta, hãy nhớ rằng một số hệ thống (như các tác nhân dùng công cụ của OpenAI hoặc hãng khác) có tồn tại, nhưng trong lối viết prompt thông thường ta chủ yếu dùng CoT, còn chính ta tự đảm nhận các hành động như chạy mã hoặc chạy kiểm thử.

## Kỹ thuật viết Prompt nâng cao: Kết hợp kỹ thuật và xử lý độ phức tạp

Các kỹ thuật viết prompt hoàn toàn có thể kết hợp với nhau. Ví dụ, bạn có thể viết một prompt few-shot mà bên trong các ví dụ mẫu cũng minh họa sẵn CoT. Hoặc bạn có thể kết hợp phân vai với CoT:

> Với tư cách là một kỹ sư cao cấp, hãy suy nghĩ từng bước qua bài toán này, rồi đưa ra mã nguồn.

Giờ chúng ta đã điểm qua các kỹ thuật viết prompt khác nhau, hãy xem chúng phối hợp ngoài thực tế qua một hai kịch bản, trước khi bàn cách rà soát và tinh chỉnh đầu ra của AI (nội dung sẽ dẫn sang chương tiếp theo về việc thấu hiểu và làm chủ mã nguồn được sinh ra).

Giả sử bạn có một hàm đang chạy sai. Bạn có thể kết hợp prompt phân vai và CoT:

> Bạn là một trình gỡ lỗi Python. Hãy suy nghĩ từng bước một để tìm ra lỗi trong đoạn mã sau.

Ngay sau đó là đoạn mã. AI có thể phản hồi bằng phân tích từng dòng và chỉ trúng tim đen chỗ sai.

Hoặc giả sử bạn muốn sinh mã cho một thuật toán hơi phức tạp, đảm bảo nó được chú thích kỹ và có luôn các ca kiểm thử. Một prompt kết hợp có thể trông như thế này:

> Bạn là một lập trình viên Python chuyên nghiệp. Hãy giải bài toán này từng bước một. Chúng ta cần hàm `merge_sorted_lists(list1, list2)` trộn hai danh sách đã sắp xếp thành một danh sách đã sắp xếp. Đầu tiên, giải thích hướng tiếp cận, sau đó cung cấp mã Python có kèm chú thích. Tiếp theo, đưa ra 2–3 kiểm thử mẫu bằng mã nguồn để chứng minh nó chạy đúng.

Chỉ một prompt duy nhất này khá toàn diện. Câu đầu tiên thiết lập vai trò. Câu thứ hai yêu cầu suy luận từng bước. Câu thứ ba giao nhiệm vụ chính. Câu thứ tư yêu cầu mã kèm chú thích giải thích, và câu thứ năm đòi hỏi luôn cả kiểm thử.

Khi đó AI có thể xuất ra phần giải thích, tiếp theo là mã nguồn với chú thích nội tuyến, rồi một vài ca kiểm thử ở cuối. Đây là cách dùng nâng cao, nhưng nó cho thấy bạn có thể điều hướng AI tạo ra một phản hồi đa diện đến mức nào.

### Biết rõ giới hạn của mô hình

Kỹ nghệ viết prompt cũng bao gồm việc biết những gì *không* nên hỏi và cách né tránh các cạm bẫy. Nếu một prompt trở nên quá dài hoặc nhồi nhét quá nhiều chỉ dẫn, mô hình có thể bị rối hoặc cắt xén bớt đầu ra. Nếu thấy nó bắt đầu phớt lờ vài phần trong prompt của bạn, có lẽ bạn cần đơn giản hóa hoặc chia nhỏ ra làm nhiều lượt. Nếu một mô hình AI đôi khi bịa ra thông tin hoặc mã sai (*ảo giác*), bạn học cách kiểm tra chéo và không coi nó là nguồn chân lý tuyệt đối. Nếu thấy nó hay viết mã quá dài dòng, bạn có thể chặn trước bằng câu “Làm giải pháp súc tích nhất có thể.” Nếu thỉnh thoảng nó dùng những hàm không tồn tại, bạn có thể ra lệnh “Chỉ sử dụng các hàm API được liệt kê dưới đây” rồi liệt kê ra. Bạn càng hiểu rõ thói quen của AI, bạn càng dễ uốn nắn prompt để lách qua các điểm yếu của nó.

Nếu một tác vụ quá phức tạp, bạn cũng có thể chia nó thành các tác vụ con cho AI. Ví dụ, đầu tiên bạn có thể viết prompt:

> Liệt kê các bước để triển khai một trình biên dịch cơ bản cho một ngôn ngữ biểu thức số học đơn giản.

Sau khi AI đưa ra các bước, bạn xử lý từng bước bằng những prompt riêng biệt, thậm chí ở các tệp hoặc phiên làm việc riêng:

> Bây giờ hãy triển khai bước 1: tách từ tố (tokenization).

Cách này giống như cùng AI thiết kế hệ thống: bạn phác khung rồi tinh chỉnh từng mảnh ghép. Nó tận dụng khả năng hỗ trợ lập kế hoạch của AI (chứ không chỉ viết mã).

### Hội thoại có trạng thái so với Prompt một lượt

Trong môi trường chat, bạn có một lịch sử hội thoại, gọi là *trạng thái (state)*. Bạn có thể bồi đắp ngữ cảnh dần dần bằng cách thảo luận với AI. Trong môi trường tự động hoàn thành của IDE, ngữ cảnh chủ yếu là nội dung tệp và các dòng chú thích của bạn. Cả hai đều cho phép tích lũy ngữ cảnh theo những cách khác nhau. Hãy dùng hội thoại khi bạn cần AI nhớ những gì đã nói (như khi tinh chỉnh một câu trả lời). Hãy dùng prompt mới tinh hoặc ngữ cảnh tệp khi muốn đảm bảo nó chỉ tập trung vào những gì liên quan ngay lúc này. Đôi khi xóa sạch ngữ cảnh lại giúp ngăn mô hình bám víu vào một giả định sai lầm từ trước đó.

Bằng cách thực hành các kỹ thuật này trên nhiều ví dụ khác nhau, bạn sẽ trở nên lão luyện trong việc biết khi nào nên dùng cách nào:

- Nếu định dạng đầu ra quan trọng, hãy đưa ví dụ (few-shot) hoặc chỉ dẫn định dạng tường minh.
- Nếu logic lắt léo, hãy dùng CoT hoặc yêu cầu giải thích từng bước.
- Nếu chất lượng giải pháp có thể dao động, hãy gán một vai trò (như “kỹ sư dày dạn kinh nghiệm”) để có phong cách chuẩn mực hơn.
- Nếu mô hình không tuân thủ, hãy thử chia nhỏ prompt thành từng phần, đơn giản hóa câu chữ hoặc dùng từ ngữ mạnh mẽ hơn cho các ràng buộc.

## Các phản mẫu Prompt phổ biến và cách phòng tránh

Không phải mọi prompt sinh ra đều bình đẳng. Đến đây, ta đã xem nhiều ví dụ về các prompt hiệu quả, nhưng việc nhận diện các *phản mẫu (antipattern)* — những sai lầm phổ biến dẫn tới phản hồi AI kém chất lượng — cũng mang lại bài học tương đương. Mục này điểm qua một số lỗi viết prompt thường gặp và cách khắc phục chúng.

### Prompt mơ hồ

Đây là kinh điển kiểu “Nó không chạy, sửa giúp tôi” hoặc “Viết cái gì đó làm X” mà thiếu hẳn chi tiết. Câu hỏi “Tại sao hàm của tôi không chạy?” thường chỉ nhận về một câu trả lời vô thưởng vô phạt. Prompt mơ hồ buộc AI phải tự đoán ngữ cảnh và thường dẫn tới lời khuyên chung chung hoặc mã nguồn lạc đề.

Cách sửa rất thẳng thắn: bổ sung ngữ cảnh và chi tiết cụ thể. Nếu bạn thấy mình hỏi một câu mà câu trả lời nghe cứ như quả cầu tiên tri Magic 8-Ball (“Bạn đã thử kiểm tra X chưa?”), hãy dừng lại và diễn đạt lại câu hỏi kèm nhiều chi tiết hơn (thông báo lỗi, đoạn mã trích dẫn, kết quả kỳ vọng so với thực tế, v.v.). Một thói quen tốt là đọc lại prompt của mình và tự hỏi: “Câu hỏi này có thể áp dụng cho hàng tá kịch bản khác nhau không?” Nếu câu trả lời là có, nó quá mơ hồ. Hãy viết cụ thể đến mức nó chỉ có thể áp dụng cho đúng kịch bản của bạn.

### Prompt quá tải

Đây là thái cực ngược lại: bắt AI làm quá nhiều thứ cùng một lúc. Chẳng hạn:

> Sinh ra một ứng dụng Node.js hoàn chỉnh có xác thực, một frontend bằng React và các kịch bản triển khai.

Hoặc thậm chí ở quy mô nhỏ hơn:

> Sửa 5 lỗi này và thêm luôn 3 tính năng này trong một lượt.

AI có thể vẫn cố làm, nhưng nhiều khả năng bạn sẽ nhận về một kết quả lộn xộn hoặc dang dở, hoặc nó sẽ bỏ quên vài phần trong yêu cầu. Ngay cả khi nó xử lý hết, phản hồi cũng sẽ rất dài và khó kiểm chứng.

Phương thuốc khắc phục là chia nhỏ tác vụ. Đặt thứ tự ưu tiên: làm từng việc một, như ta đã nhấn mạnh trước đó. Điều này giúp dễ bắt lỗi hơn và giữ cho mô hình tập trung. Nếu bạn bắt gặp mình đang viết một đoạn văn dùng chữ “và” lặp đi lặp lại nhiều lần trong phần chỉ dẫn, hãy cân nhắc tách nó thành các prompt riêng hoặc các bước tuần tự.

### Thiếu câu hỏi rõ ràng

Đôi khi người dùng đưa ra rất nhiều thông tin nhưng lại không bao giờ hỏi rõ ràng hoặc nêu cụ thể mình cần gì, chẳng hạn ném vào một đoạn mã dài rồi chỉ nói “Đây là mã của tôi.” Điều này làm AI bối rối — nó không biết bạn muốn gì.

Hãy luôn kèm theo một yêu cầu rõ ràng:

- Hãy xác định mọi lỗi có trong đoạn mã trên.
- Hãy giải thích đoạn mã này làm gì.
- Hãy hoàn thiện các phần `TODO` trong đoạn mã.

Một prompt phải có mục đích. Nếu bạn chỉ ném văn bản vào mà không có câu hỏi hay chỉ dẫn, AI có thể đoán sai ý đồ (như tóm tắt đoạn mã thay vì sửa lỗi cho nó, v.v.). Hãy chắc chắn AI biết vì sao bạn đưa cho nó đoạn mã đó. Chỉ cần thêm một câu đơn giản như “Đoạn mã này sai ở đâu?” hay “Vui lòng viết tiếp hàm này” là đủ để định hướng cho nó.

### Tiêu chí thành công mơ hồ

Đây là một lỗi khá tinh tế. Đôi khi bạn yêu cầu tối ưu hóa hoặc cải thiện, nhưng lại không định nghĩa thế nào là thành công — ví dụ: “Làm cho hàm này chạy nhanh hơn.” Nhanh hơn theo thước đo nào? Nếu AI không biết ràng buộc hiệu năng của bạn, nó có thể vi tối ưu hóa (*micro-optimize*) một chỗ chẳng đáng kể hoặc dùng cách tiếp cận nhanh trên lý thuyết nhưng thực tế không khác biệt. Hoặc “Làm cho mã này sạch hơn”: chữ “sạch” mang tính chủ quan. Ta giải quyết việc này bằng cách nêu rõ mục tiêu như “giảm trùng lặp mã” hoặc “đặt tên biến dễ hiểu hơn,” v.v.

Cách sửa: định lượng hoặc định tính cụ thể sự cải thiện:

- Tối ưu hóa hàm này để chạy trong thời gian tuyến tính (phiên bản hiện tại đang là bậc hai).
- Tái cấu trúc đoạn này để bỏ biến toàn cục và dùng một lớp (*class*) thay thế.

Về cơ bản, hãy nói rõ bài toán bạn đang muốn giải quyết bằng việc tái cấu trúc hay thêm tính năng. Nếu bạn để ngỏ quá rộng, AI có thể đi giải một bài toán khác với thứ bạn quan tâm.

### Phớt lờ câu hỏi làm rõ hoặc đầu ra của AI

Đôi khi AI có thể phản hồi bằng một câu hỏi làm rõ hoặc một giả định:

- Bạn đang dùng React class component hay functional component?
- Tôi giả định đầu vào là một chuỗi — vui lòng xác nhận.

Nếu bạn phớt lờ những câu này và chỉ lặp lại yêu cầu cũ, bạn đang bỏ lỡ cơ hội cải thiện prompt. AI đang phát tín hiệu rằng nó cần thêm thông tin. Hãy luôn trả lời câu hỏi của nó hoặc tinh chỉnh prompt để đưa các chi tiết đó vào.

Ngoài ra, nếu đầu ra của AI lệch hẳn (như thể nó hiểu nhầm câu hỏi), đừng chỉ bấm gửi lại nguyên văn prompt cũ. Hãy dành một chút thời gian điều chỉnh cách diễn đạt. Biết đâu prompt của bạn có cụm từ tối nghĩa hoặc bỏ sót chi tiết thiết yếu. Hãy coi nó như một cuộc hội thoại: nếu một người hiểu nhầm, bạn sẽ giải thích theo cách khác; hãy làm tương tự với AI.

### Thiếu nhất quán

Nếu bạn liên tục thay đổi cách hỏi hoặc trộn lẫn các định dạng khác nhau trong cùng một lượt, mô hình rất dễ bị rối. Hai ví dụ điển hình là nhảy qua lại giữa ngôi thứ nhất và ngôi thứ ba trong chỉ dẫn, hoặc trộn lẫn mã giả với mã thật một cách khó hiểu.

Hãy cố duy trì một phong cách nhất quán trong phạm vi một prompt. Nếu bạn cung cấp ví dụ, hãy đảm bảo chúng được phân tách rõ ràng (dùng ba dấu huyền ```` ``` ```` của Markdown cho mã nguồn, dấu ngoặc kép cho ví dụ đầu vào/đầu ra, v.v.). Sự nhất quán giúp mô hình phân tích đúng ý định của bạn. Ngoài ra, nếu bạn có một phong cách ưa thích (chẳng hạn cú pháp ES6 so với ES5), hãy nhắc tới nó một cách nhất quán; nếu không, mô hình có thể gợi ý một kiểu ở prompt này rồi kiểu khác ở prompt sau.

### Tham chiếu mơ hồ như “đoạn mã ở trên”

Khi dùng chat, nếu bạn nói “hàm ở trên” hoặc “đầu ra trước đó,” hãy chắc chắn rằng tham chiếu đó rõ ràng. Nếu cuộc trò chuyện đã kéo dài và bạn bảo “Tái cấu trúc đoạn mã ở trên,” AI có thể mất dấu hoặc chọn nhầm đoạn mã để sửa.

An toàn hơn cả là trích dẫn lại đoạn mã đó hoặc gọi đích danh tên hàm bạn muốn tái cấu trúc. Các mô hình có cửa sổ chú ý giới hạn, và dù nhiều LLM có thể tham chiếu lại các phần trước của cuộc hội thoại, việc cung cấp lại ngữ cảnh tường minh luôn giúp tránh nhầm lẫn. Điều này đặc biệt đúng nếu đã trôi qua một lúc (hoặc nhiều tin nhắn) kể từ khi đoạn mã đó được nhắc tới.

## Tóm tắt và các bước tiếp theo

Nghệ thuật viết prompt mang tính lặp lại và sáng tạo. Khi các mô hình tiến hóa, các thực hành chuẩn về viết prompt có thể thay đổi (chẳng hạn, các mô hình tương lai có thể hiểu ý định tốt hơn với ít từ ngữ hơn). Nhưng nguyên lý cốt lõi vẫn giữ nguyên: giao tiếp hiệu quả, và AI sẽ phục vụ bạn tốt hơn.

Về bản chất, làm chủ kỹ nghệ viết prompt giống như làm chủ một ngôn ngữ lập trình mới — ngôn ngữ của những chỉ dẫn dành cho AI. Nó là sự pha trộn giữa viết tài liệu kỹ thuật, tầm nhìn lường trước và kỹ năng gỡ lỗi tương tác cho chính câu lệnh. Nhưng một khi đã thành thạo, AI thực sự bắt đầu giống như phần nối dài tâm trí bạn, bởi bạn có thể trích xuất một cách tin cậy những giải pháp mình hình dung (hoặc thậm chí những giải pháp bạn chưa hình dung trọn vẹn nhưng có thể dẫn dắt AI khám phá ra) với ma sát tối thiểu. Kỹ năng này nhiều khả năng sẽ trở nên căn bản chẳng kém gì việc biết tìm kiếm trên Google hay biết dùng trình gỡ lỗi — nó là một phần trong bộ kỹ năng của lập trình viên hiện đại trong kỷ nguyên vibe coding.

Nếu AI có thể giải quyết khoảng 70% bài toán, bạn nên tiếp cận nó như một cộng sự lập trình theo cách nào? Chương 3 sẽ nhìn vào cách các lập trình viên *thực sự* đang sử dụng AI và đề ra những “quy tắc vàng” cho vibe coding.
