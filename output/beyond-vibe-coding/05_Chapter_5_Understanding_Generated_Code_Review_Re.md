# Chương 5. Hiểu mã nguồn do AI sinh ra: Rà soát, Tinh chỉnh, Làm chủ

Bạn đã học cách viết câu lệnh (*prompt*) để yêu cầu AI sinh mã nguồn, và hẳn đến lúc này bạn cũng đã tạo ra được một lượng mã nhất định bằng những kỹ thuật đó. Giờ là lúc bước vào một giai đoạn tối quan trọng: đảm bảo đoạn mã ấy đúng đắn, an toàn và dễ bảo trì. Là một lập trình viên, bạn không thể cứ thế lấy đầu ra của AI rồi vô tư đưa lên sản phẩm (*ship*). Bạn cần rà soát, kiểm thử, có thể phải cải thiện nó và tích hợp nó với phần còn lại của *cơ sở mã nguồn (codebase)*. Chương này tập trung vào cách đọc hiểu những gì AI đưa cho bạn, chỉnh sửa và gỡ lỗi theo vòng lặp, đồng thời hoàn toàn làm chủ đoạn mã đó như một phần trong dự án của mình.

Chương này bao gồm các nội dung:

- Diễn giải mã nguồn của AI dựa trên ý định ban đầu của bạn
- Hiện tượng “giải pháp số đông” (*majority solution*), hay lý do vì sao mã do AI sinh ra thường trông giống một giải pháp phổ thông
- Các kỹ thuật rà soát mã nguồn để đảm bảo độ rõ ràng và phát hiện vấn đề tiềm ẩn
- Gỡ lỗi (*debugging*) mã do AI viết khi nó không chạy đúng như kỳ vọng
- Tái cấu trúc (*refactoring*) mã nguồn để hợp phong cách hoặc tối ưu hiệu năng
- Viết kiểm thử (*tests*) để xác thực hành vi của mã nguồn

Bằng cách làm chủ những kỹ năng này, bạn sẽ có thể tự tin tích hợp các đóng góp của AI vào dự án của mình.

## Từ ý định đến triển khai: Hiểu cách AI diễn giải

Khi nhận được mã nguồn từ AI, bước đầu tiên của bạn là đối chiếu nó với ý định ban đầu (câu lệnh — *prompt* — mà bạn đã đưa ra). Đoạn mã có đáp ứng đầy đủ các yêu cầu bạn đặt ra không? Đôi khi AI có thể hiểu hơi sai hoặc chỉ triển khai được một phần những gì bạn yêu cầu. Hãy đọc kỹ toàn bộ đoạn mã và chạy thử từng bước trong đầu hoặc trên giấy:

- Lần theo những gì nó thực hiện với một đầu vào điển hình.
- Nếu prompt của bạn có nhiều phần (“làm X và Y”), hãy xác minh rằng AI đã thực hiện đầy đủ cả hai.
- Đảm bảo AI không tự ý thêm chức năng bạn không yêu cầu — đôi khi nó sẽ chèn thêm một tính năng phụ mà nó “nghĩ” là hữu ích, chẳng hạn thêm ghi nhật ký (*logging*) hoặc một tham số nào đó; điều này có thể ổn hoặc không.

Cũng như khi đọc mã của một đồng nghiệp, nếu thấy điểm nào chưa rõ, hãy ghi chú lại. Nếu bạn thử tìm một lý do hợp lý giải thích vì sao nó xuất hiện ở đó, có thể bạn sẽ thấy lý do thật; nếu không, hãy đặt câu hỏi lại hoặc cân nhắc xóa nó đi. Chẳng hạn, nếu bạn yêu cầu viết một hàm kiểm tra số nguyên tố mà mã AI sinh ra lại in thêm dòng kiểu `"Checking 7..."` cho mỗi con số, đó có thể là hệ quả từ cách bạn viết prompt hoặc một khuôn mẫu sót lại từ dữ liệu huấn luyện của nó (một số mã hướng dẫn học tập thường in tiến trình ra màn hình). Nếu bạn không muốn điều đó, hãy lên kế hoạch xóa bỏ hoặc yêu cầu AI bỏ phần đó đi.

Ngoài ra, hãy chắc chắn rằng các *trường hợp biên (edge cases)* được xử lý đúng như bạn mong đợi. Nếu bạn dự định hàm phải xử lý được đầu vào rỗng, nó có làm thế không? Nếu đầu vào có thể là `None` hoặc số âm, AI có tính đến trường hợp đó chưa? Nếu một chi tiết nào đó trong prompt của bạn còn mơ hồ khiến AI phải tự chọn một cách hiểu, hãy xác định xem chỗ đó nằm ở đâu. Có thể bạn chưa chỉ định định dạng đầu ra, nên nó chọn cách in kết quả ra màn hình thay vì trả về (`return`) giá trị. Giờ bạn phải quyết định xem mình muốn chấp nhận cách đó hay sửa lại mã.

Giai đoạn đọc hiểu này cực kỳ quan trọng; đừng bỏ qua nó. Ngay cả khi bạn định viết kiểm thử cho đoạn mã, việc hiểu nó qua khâu đọc mã vẫn rất cần thiết vì kiểm thử có thể không bao phủ hết mọi thứ (và việc đọc thẳng thường nhanh hơn nhiều đối với những lỗi hiển nhiên).

Cuối cùng, hãy xem xét các giả định của AI. AI thường nghiêng về cách hiểu theo “số đông” hoặc phổ biến nhất (điều này dẫn chúng ta sang phần tiếp theo).

## Bài toán “Giải pháp số đông”: Phổ biến nhất chưa chắc đã phù hợp nhất

Các mô hình AI được huấn luyện trên khối lượng lớn mã nguồn thường tạo ra giải pháp xuất hiện nhiều nhất trong tập dữ liệu huấn luyện đó (hoặc giải pháp đơn giản nhất vừa vặn với yêu cầu). Tôi gọi đây là hiệu ứng *giải pháp số đông (majority solution effect)*. Nó đúng trong các trường hợp tổng quát, nhưng có thể không phải lựa chọn tối ưu cho tình huống cụ thể của bạn.

Ví dụ, nếu bạn yêu cầu viết một thuật toán tìm kiếm mà không kèm thêm ngữ cảnh, AI có thể xuất ra một hàm *tìm kiếm tuyến tính (linear search)* cơ bản, vì đó là cách trực diện và phổ biến nhất. Có thể thực chất bạn đang cần *tìm kiếm nhị phân (binary search)*, nhưng AI không biết hiệu năng là yếu tố sống còn vì bạn chưa nói điều đó. Tìm kiếm tuyến tính chạy ổn cho nhiều trường hợp vừa phải, nhưng sẽ thất bại nếu hiệu năng là then chốt. Tương tự, AI có thể dùng một *biến toàn cục (global variable)* vì nhiều ví dụ đơn giản ngoài kia làm vậy, nhưng trong dự án của bạn, đó lại là điều tối kỵ.

Hãy lưu tâm rằng giải pháp của AI có thể được tối ưu cho một kịch bản chung chung. Là lập trình viên con người, bạn nắm giữ hiểu biết về ngữ cảnh mà AI không có. Để xử lý vấn đề này:

- Xác định các giả định ẩn trong mã. Nếu đoạn mã mặc định một danh sách đã được sắp xếp sẵn hoặc đầu vào luôn hợp lệ, giả định đó có ổn không? Bạn có chỉ định điều đó không? Nếu không, lẽ ra nó phải có bước kiểm tra.
- Cân nhắc các phương án thay thế: Nếu bạn biết nhiều cách để giải bài toán (chẳng hạn các thuật toán khác nhau), AI đã chọn cách nào? Đó có phải cách bạn muốn không? Nếu không, bạn có thể viết prompt yêu cầu phương án thay thế hoặc tự sửa lại.

Nếu mã của AI chạy đúng cho trường hợp “thông thường” nhưng lại vấp phải các điều kiện biên quan trọng với bạn, đó là chỗ bạn cần sửa. Chẳng hạn, có thể nó chưa xét đến lỗi *tràn số nguyên (integer overflow)* trong một phép toán nào đó. Ở nhiều ví dụ huấn luyện, vấn đề đó thường bị bỏ qua, nhưng trong bối cảnh của bạn nó lại có thể rất hệ trọng. Việc hiểu rằng AI luôn có xu hướng đưa ra giải pháp đại trà sẽ giúp bạn rà soát mã của nó sắc bén hơn. Nó không phải phép màu hay hàng “may đo”; nó chỉ là một phỏng đoán có cơ sở rất tốt cho một giải pháp. Phần “may đo” cho vừa vặn là việc của bạn.

## Khả năng đọc và cấu trúc mã nguồn: Các khuôn mẫu và vấn đề tiềm ẩn

Mã do AI sinh ra thường mang một số dấu hiệu nhận biết khá rõ. Nó có thể:

- Chứa nhiều chú thích (*comments*) hơn bình thường hoặc các chú thích diễn đạt hơi lạ (vì nó học từ mã hướng dẫn giảng dạy vốn hay chú thích dày đặc)
- Dùng đi dùng lại một số tên biến nhất định (như `i`, `j`, `k` cho vòng lặp)
- Bố cục mã theo kiểu hơi dài dòng (để bao quát các trường hợp tổng quát)

Hãy kiểm tra những dấu hiệu này và cân nhắc xem chúng có hợp với phong cách dự án của bạn không. Đoạn mã có thể chạy đúng về mặt chức năng nhưng vẫn cần một lượt tinh chỉnh cho dễ đọc. Trong lượt rà soát đó, bạn nên:

- Đổi tên biến sao cho giàu tính mô tả hơn hoặc nhất quán với codebase của mình.
- Xóa bớt hoặc gọt giũa chú thích. Nếu AI thêm một chú thích như `# check if number is prime` (kiểm tra xem có phải số nguyên tố không) ngay trên một câu lệnh `if` đã tự giải thích rõ ràng, bạn có thể xóa nó đi. Nhưng nếu nó có chú thích giải thích một đoạn logic phức tạp, điều đó rất tốt — hãy giữ lại hoặc trau chuốt thêm.
- Đảm bảo định dạng nhất quán bằng cách chạy mã qua một *trình kiểm tra quy chuẩn mã (linter)* hoặc *trình định dạng mã (formatter)* (như Black cho Python hoặc `gofmt` cho Go) để khớp với quy tắc khoảng trắng và dấu ngoặc bạn mong muốn.

Cũng hãy để mắt tới những cấu trúc bất thường. Liệu AI có định nghĩa nhiều lớp (*class*) hoặc hàm khi bạn chỉ kỳ vọng một hàm duy nhất không? Đôi khi nó tách bài toán thành nhiều hàm nhỏ chỉ vì một ví dụ trong tập huấn luyện làm như vậy. Nếu việc đó là quá mức cần thiết, bạn có thể *gộp nội tuyến (inline)* chúng lại (hoặc ngược lại). Đoạn mã có quá “khôn lỏi” hay quá ngây ngô không? AI đôi khi tạo ra một giải pháp rất thẳng tuột, hoặc thỉnh thoảng lại viết một dòng lệnh đơn (*one-liner*) hoa mỹ. Lối viết đó có hợp gu đội ngũ của bạn không? Nếu không, hãy điều chỉnh lại.

Các vấn đề tiềm ẩn khác cần chú ý bao gồm:

*Lỗi lệch một đơn vị (Off-by-one errors)*
: Đúng vậy, AI cũng mắc lỗi này. Ví dụ, các biên của vòng lặp rất dễ gây nhầm lẫn. Nếu có thời gian, hãy chạy nhẩm một trường hợp đơn giản qua vòng lặp để kiểm chứng.

*Ngoại lệ chưa được xử lý (Unhandled exceptions)*
: Đoạn mã có đang ngầm giả định rằng tệp tin luôn mở thành công hoặc mọi dữ liệu đầu vào đều đúng định dạng không? Hãy bổ sung bước xử lý lỗi nếu cần thiết.

*Bẫy hiệu năng (Performance pitfalls)*
: Có thể AI đang dùng một vòng lặp lồng nhau trên tập dữ liệu lớn chỉ để kiểm tra sự tồn tại của phần tử, trong khi có cách tốt hơn nhiều là dùng tập hợp (`set`). Giải pháp của AI có thể đúng kết quả nhưng không tối ưu.

*Cách sử dụng thư viện*
: Nếu đoạn mã dùng một thư viện nào đó, hãy đảm bảo đó là thư viện bạn muốn dùng (và nó sẵn có trong môi trường của bạn). Đôi khi AI có thể lôi cả `numpy` vào chỉ để tính một phép tổng đơn giản (vì nó thấy điều đó trong dữ liệu huấn luyện). Nếu việc kéo thêm thư viện phụ thuộc đó không đáng, bạn có thể chuyển sang Python thuần hoặc thư viện bạn dự định dùng.

*Sự thiếu nhất quán*
: Thỉnh thoảng mã do AI viết có thể vướng những điểm bất nhất nhỏ, chẳng hạn *chuỗi tài liệu (docstring)* của hàm mô tả một đằng nhưng mã bên trong lại làm một nẻo (ví dụ khi nó sửa lại logic nhưng quên sửa chú thích). Hãy khắc phục những chỗ đó.

*Lỗi cú pháp nhỏ*
: Điều này hiếm gặp ở các mô hình đã được kiểm thử kỹ, nhưng không phải là bất khả thi ở những ngôn ngữ mà mô hình dễ nhầm lẫn.

*Sử dụng API lỗi thời*
: Chẳng hạn, AI có thể gọi một phiên bản cũ của hàm trong thư viện mà nay đã thay đổi. Nếu bắt gặp một lời gọi hàm lạ mắt, hãy kiểm tra nhanh tài liệu của thư viện để chắc chắn nó còn đúng với phiên bản bạn đang dùng.

*Phần giữ chỗ (Placeholders)*
: Nếu đầu ra của AI vẫn còn sót các chuỗi giữ chỗ kiểu `"Your code here"` (hiếm khi xảy ra, nhưng vẫn có thể gặp trong các mẫu chung chung), hãy điền đầy đủ vào đó.

Tóm lại, hãy đối xử với mã do AI sinh ra như thể một thực tập sinh vừa viết xong rồi hết giờ làm và đi về. Bạn cần rà soát chất lượng và tích hợp nó vào hệ thống một cách chỉn chu.

## Chiến lược gỡ lỗi: Tìm và sửa lỗi

Giả sử bạn chạy đoạn mã (hoặc viết kiểm thử cho nó, phần mà ta sẽ nói ngay sau đây) và phát hiện có chỗ không hoạt động. Việc gỡ lỗi mã do AI sinh ra cũng không khác gì gỡ lỗi mã của chính bạn hay của người khác — ngoại trừ việc bạn không phải người viết ra nó nên có thể ít quen thuộc hơn. Nhưng nhờ bạn đã đọc kỹ nó từ trước, bạn đang ở một vị thế rất thuận lợi (xem Hình 5-1).

![Hình 5-1](images/fig_5_1.png)

*Hình 5-1. Chu trình gỡ lỗi mã nguồn do AI sinh ra: thực thi mã AI tạo ra, thu thập lỗi, cung cấp ngữ cảnh lỗi ngược lại cho AI phân tích, triển khai các bản sửa được đề xuất và lặp lại cho đến khi giải quyết xong.*

Sau đây là quy trình sáu bước để gỡ lỗi:

1. **Tái hiện lỗi.** Chạy hàm hoặc đoạn mã với các đầu vào gây lỗi. Quan sát kết quả đầu ra hoặc thông báo lỗi.
2. **Xác định vị trí nguồn lỗi.** Dùng các kỹ thuật gỡ lỗi quen thuộc như chèn câu lệnh in (`print`), hoặc dùng trình gỡ lỗi (*debugger*) để chạy từng bước. Nếu đó là lỗi logic (ra sai kết quả), hãy lần theo luồng xử lý bằng tay hoặc bằng lệnh in để xem nó bắt đầu đi chệch kỳ vọng của bạn ở đoạn nào.
3. **Đối chiếu lại prompt với mã nguồn.** Đôi khi lỗi chỉ đơn giản là đoạn mã chưa triển khai đầy đủ yêu cầu, ví dụ bạn bảo sắp xếp một thứ gì đó nhưng nó lại sắp xếp không chuẩn. Điều đó có thể đồng nghĩa logic của AI bị hổng hoặc một trường hợp biên (như danh sách rỗng) đã bị bỏ sót.
4. **Tận dụng chính AI để gỡ lỗi!** Bạn hoàn toàn có thể đưa ngược đoạn mã đang lỗi vào AI và nói: “Đoạn mã này đang cho ra kết quả sai với đầu vào X. Bạn giúp tôi tìm lỗi được không?” Thường thì nó sẽ phân tích đoạn mã (giống như một buổi rà soát mã nguồn — *code review*) và chỉ ra vấn đề. Chẳng hạn, nó có thể nhận ra vòng lặp đáng lẽ phải chạy tới `len(arr)` nhưng lại chỉ chạy tới `len(arr)-1`. Nó có thể bắt được lỗi đó nhanh hơn. (Nhưng hãy nhớ đừng tin tưởng nó tuyệt đối — hãy coi như bạn đang nhờ một đồng nghiệp cùng gỡ lỗi giúp.)
5. **Sửa mã.** Lúc này bạn có hai lựa chọn: tự sửa thủ công hoặc viết prompt yêu cầu AI đưa ra phiên bản đã sửa. Nếu chỗ cần sửa đã quá rõ ràng, bạn cứ tự tay sửa luôn. Nếu chưa rõ, bạn có thể thử nhắc: “Hàm trên bị lỗi với đầu vào X (kỳ vọng Y, nhưng thực tế trả về Z). Vui lòng sửa lại.” AI sẽ điều chỉnh đoạn mã theo phản hồi đó.
6. **Kiểm thử lại.** Đảm bảo lỗi đã được giải quyết dứt điểm và không phát sinh thêm vấn đề mới. Tôi khuyên bạn nên áp dụng cách gỡ lỗi hướng kiểm thử (*test-driven debugging*). Nếu có thể, hãy viết vài ca kiểm thử cho các hàm quan trọng (tôi sẽ bàn sâu hơn ở phần kiểm thử cuối chương này). Bất kỳ ca kiểm thử nào thất bại sẽ chỉ thẳng vào chỗ sai. Cách này thường nhanh hơn kiểm tra thủ công cho hầu hết các hàm, trừ những hàm cực kỳ đơn giản.

Cuối cùng, khi gỡ lỗi, hãy nhớ hỏi *tại sao* chứ đừng chỉ hỏi *cái gì*. Hãy cố hiểu vì sao AI lại mắc sai lầm đó. Có phải do prompt đã chưa rõ ràng ở điểm ấy không? Điều này sẽ định hình cách bạn viết prompt ở lần sau hoặc nhắc bạn luôn phải kiểm tra chéo khía cạnh đó trong đầu ra của AI. Ví dụ, nếu bạn để ý thấy AI thường bỏ qua đầu vào rỗng trừ khi được dặn trước, bạn sẽ tập thói quen luôn ghi rõ yêu cầu này trong prompt và chủ động rà soát nó.

## Tái cấu trúc để dễ bảo trì: Biến mã của AI thành mã của bạn

Một khi đoạn mã đã chạy đúng về mặt chức năng, hãy cân nhắc tái cấu trúc (*refactor*) để nó đồng bộ với tiêu chuẩn dự án và dễ làm việc hơn về lâu dài. Nhiệm vụ của AI là mang lại cho bạn đoạn mã thật nhanh; nhiệm vụ của bạn là trau chuốt nó.

Sau đây là một quy trình sáu bước khác, lần này dành cho việc tái cấu trúc:

1. **Căn chỉnh theo quy chuẩn phong cách viết mã (*style guidelines*).** Chạy đoạn mã qua formatter hoặc linter của dự án. Xử lý hết các cảnh báo như “Tên biến phải viết thường” hay “Dòng quá dài.” Việc này ngay lập tức giúp đoạn mã hòa nhập với phần còn lại của codebase. Nhiều công cụ AI làm khá tốt phần định dạng, nhưng những điều chỉnh nhỏ thường vẫn cần thiết.
2. **Cải thiện cách đặt tên và cấu trúc.** Nếu AI đặt tên các hàm trong một lớp là `_helper1` và `_helper2`, trong khi bạn muốn những cái tên giàu ý nghĩa hơn, hãy đổi tên chúng. Nếu nó tạo ra hàng loạt hàm nhỏ mà mỗi hàm chỉ được gọi đúng một lần, bạn có thể gộp nội tuyến chúng lại, trừ phi việc tách hàm giúp mã rõ ràng hơn.
3. **Loại bỏ những phần thừa thãi.** Chẳng hạn, có thể AI đã tự thêm vào đầu ra một khối `main` hoặc đoạn mã thử nghiệm mà bạn không hề yêu cầu. Nếu không cần, hãy xóa bỏ. Ngược lại, nếu nó dồn tất cả vào một hàm duy nhất nhưng bạn muốn chia nhỏ để dễ đọc hơn, hãy thực hiện việc tách hàm ngay lúc này.
4. **Bổ sung tài liệu.** Nếu đoạn mã này sẽ nằm trong một thư viện hoặc mô-đun mà người khác sử dụng, hãy thêm docstring hoặc chú thích ở những chỗ thích hợp. AI có thể đã viết sẵn vài chú thích, nhưng bạn cần đảm bảo chúng đạt chuẩn dự án. Ví dụ, dự án của bạn có thể yêu cầu một định dạng docstring cụ thể có mô tả đầy đủ tham số và giá trị trả về.
5. **Tối ưu nếu cần thiết.** Giờ khi mã đã chạy đúng, liệu nó đã đủ hiệu quả chưa? Nếu đoạn mã này có thể bị gọi trong một vòng lặp dày đặc hoặc trên tập dữ liệu lớn, hãy kiểm tra độ phức tạp của nó. AI có thể chưa dùng cách tiếp cận tối ưu nhất (một lần nữa, “giải pháp số đông” thường chỉ là một vòng lặp đơn giản thay vì hướng giải tối ưu hơn). Nếu hiệu năng là mối bận tâm, hãy tái cấu trúc sang một thuật toán tốt hơn. Bạn lại có thể huy động AI hỗ trợ: *Tối ưu đoạn mã này để chạy nhanh hơn bằng cách dùng `set` thay cho `list` khi tra cứu.* Tuy nhiên, với tư cách là lập trình viên, thường chính bạn là người nắm rõ khuôn mẫu mình cần, nên bạn có thể tự mình thực hiện thay đổi đó luôn.
6. **Đơn giản hóa nếu cần.** Đôi khi mã do AI viết bị rườm rà thái quá. Ví dụ, nó có thể dùng cấu trúc `if-else` với nhiều câu lệnh `return` trong khi chỉ một câu lệnh `return` kèm điều kiện là đã đủ. Dù viết tường minh không hẳn là xấu, bạn vẫn có thể rút gọn thành ít dòng hơn để tăng tính dễ đọc mà không làm mất đi sự rõ ràng.

Mục tiêu của việc tái cấu trúc là để khi một lập trình viên khác mở đoạn mã này lên sau này, họ không thể nhận ra ngay rằng “đây là mã do AI viết.” Nó đơn giản phải trông như một đoạn mã tốt. Điều đó thường đồng nghĩa với việc thổi vào nó những nét tinh tế của con người để mã nguồn trở nên sạch đẹp. Khi tái cấu trúc, bạn cần xác minh rằng mình không vô tình làm hỏng chức năng nào cả. Vậy nên hãy cùng chuyển sang phần kiểm thử.

## Tầm quan trọng của kiểm thử: Kiểm thử đơn vị, kiểm thử tích hợp và kiểm thử đầu-cuối

Kiểm thử luôn quan trọng, nhưng với mã do AI sinh ra thì nó lại càng đặc biệt quan trọng vì hai lý do. Thứ nhất, vì bạn không tự tay viết nó từ con số không, bạn cần sự bảo đảm rằng nó sẽ hoạt động đúng trong mọi tình huống. Thứ hai, nếu sau này bạn yêu cầu AI chỉnh sửa thêm hoặc tích hợp thêm mã AI mới, bộ kiểm thử sẽ giúp bạn chắc chắn rằng các thay đổi mới không phá vỡ chức năng hiện có.

Hãy điểm qua nhanh các loại kiểm thử khác nhau:

*Kiểm thử đơn vị (Unit tests)*
: Viết bài kiểm thử cho từng hàm hoặc mô-đun nhận được từ AI, đặc biệt phải bao phủ các trường hợp biên. Với ví dụ kiểm tra số nguyên tố của chúng ta, bạn có thể thử với một số nguyên tố, một hợp số, số `1` (một trường hợp biên), số `0` hoặc số âm (để xác định rõ hành vi kỳ vọng), một số nguyên tố lớn, v.v. Nếu đoạn mã vượt qua tất cả các bài kiểm thử đó, nhiều khả năng nó đã đúng. Bạn thậm chí có thể nhờ AI tự sinh ra các bài kiểm thử này: *Viết các unit test bằng PyTest cho hàm trên, bao phủ các trường hợp biên.* AI thường làm việc này khá ổn. Tuy nhiên, vẫn phải rà soát lại để chắc chắn chúng hợp lệ và bao quát đúng những gì bạn thấy cần thiết.

*Kiểm thử tích hợp (Integration tests)*
: Nếu mã của AI tương tác với các phần khác trong codebase, chẳng hạn một hàm làm việc với cơ sở dữ liệu, hãy viết bài kiểm thử gọi nó trong đúng ngữ cảnh thực tế. Nó có thực sự lưu vào cơ sở dữ liệu đúng dữ liệu cần lưu không? Nếu đầu ra của nó được một hàm khác tiêu thụ, hãy nối chuỗi chúng lại trong một bài kiểm thử.

*Kiểm thử đầu-cuối (End-to-end tests)*
: Nếu đoạn mã là một phần của quy trình nghiệp vụ lớn hơn, hãy chạy thử toàn bộ kịch bản từ đầu đến cuối. Ví dụ, nếu mã AI viết nằm trong một tuyến xử lý web (*web route*), hãy gửi một yêu cầu thử nghiệm (*test request*) tới tuyến đó trong môi trường kiểm thử và xem định dạng phản hồi, xử lý lỗi cùng mọi thứ khác có đứng vững không.

Mức độ kiểm thử bạn cần làm phụ thuộc vào tầm quan trọng và độ phức tạp của đoạn mã. Nhưng ngay cả một lượt chạy thử nhanh bằng tay hay vài câu lệnh `assert` đơn giản trong một kịch bản nhỏ cũng còn hơn không có gì để xác minh.

Hãy nhớ rằng kiểm thử không chỉ để tìm lỗi; nó còn dùng để khóa chặt hành vi hệ thống. Nếu sau này bạn (hoặc AI) thay đổi điều gì đó, kiểm thử giúp bạn đảm bảo chức năng của mã không bị *thoái lui (regress)*. Kiểm thử cũng là một cách tuyệt vời để khẳng định quyền làm chủ. Một khi bạn đã kiểm thử và khắc phục hết các vấn đề, bạn có thể hoàn toàn tin tưởng vào đoạn mã đó. Đến lúc này, có thể nói công bằng rằng đoạn mã đã thực sự “là của bạn”, hệt như bất kỳ dòng mã nào khác trong codebase. Bạn hiểu nó, bạn tin tưởng nó và bạn có các bài kiểm thử bảo vệ nó.

### Một lưu ý về AI và kiểm thử

Một số công cụ lập trình AI đang bắt đầu tích hợp sẵn tính năng gợi ý kiểm thử. Ví dụ, CodeWhisperer đôi khi sẽ đề xuất một lệnh `assert` ngay sau một đoạn mã. Hãy dùng những gợi ý đó làm điểm khởi đầu, nhưng đừng mặc định rằng chúng đã bao phủ 100% toàn diện. Hãy nghĩ ra những trường hợp biên mang tính sáng tạo — đó là một trong những nơi mà trực giác của con người vẫn mang lại giá trị rất lớn.

## Tóm tắt và các bước tiếp theo

Chúng ta vừa đi trọn quy trình từ sinh mã, đọc hiểu, gỡ lỗi cho đến tái cấu trúc mã nguồn. Vòng lặp này có thể diễn ra rất nhanh (chỉ trong vài phút cho một hàm nhỏ) hoặc kéo dài hơn (qua nhiều giờ hay nhiều ngày cho một mô-đun phức tạp, với sự hỗ trợ xen kẽ của AI). Điều cốt yếu cần thừa nhận là chính bạn, người lập trình viên, mới là người chịu trách nhiệm cuối cùng cho đoạn mã thành phẩm. AI là công cụ giúp tăng tốc quá trình tạo mã, nhưng nó sẽ không đứng ra chịu trách nhiệm nếu có sự cố xảy ra.

Ngoài ra còn có rủi ro về giấy phép hoặc bản quyền: một số nhà cung cấp AI cho biết các đầu ra vượt quá một độ dài nhất định về mặt thống kê có khả năng chứa nội dung sao chép từ nguồn có sẵn. Điều này khá hiếm gặp và các nhà cung cấp cũng đã giảm thiểu vấn đề rất nhiều, nhưng cũng giống như khi bạn lướt qua các câu trả lời trên Stack Overflow để xem có đoạn văn bản gắn bản quyền hay yêu cầu ghi công (*attribution*) nào lộ liễu không, hãy kiểm tra lướt qua — nhất là khi đầu ra quá dài hoặc trông “sạch sẽ” bất thường. Ví dụ, nếu bạn viết prompt “triển khai thuật toán quicksort” và AI đưa ra 20 dòng mã hoàn hảo, điều đó có lẽ hoàn toàn bình thường và thuộc tri thức phổ thông. Nhưng nếu bạn hỏi một thứ ít phổ biến mà lại nhận được một khối mã lớn, hãy thử tìm kiếm một chuỗi ký tự đặc trưng trong đó trên mạng xem nó có bị trích nguyên văn từ đâu không. Vấn đề này ngày càng lộ rõ gần đây, với nhiều trường hợp được ghi nhận về việc các hệ thống AI tái tạo nguyên văn nội dung từ bài báo khoa học và các nguồn có bản quyền khác. Là một phần của việc làm chủ mã nguồn có trách nhiệm, lập trình viên cần xác minh nguồn gốc của bất kỳ nội dung do AI sinh ra nào có dấu hiệu vượt ra ngoài các khuôn mẫu phổ thông hoặc mang nét đặc thù bất thường của một nguồn cụ thể.

Cuối cùng, hãy tích hợp đoạn mã vào dự án của bạn: đưa nó vào *hệ thống quản lý phiên bản (version control system)*, có thể ghi chú thêm trong thông điệp xác nhận thay đổi (*commit message*) rằng AI đã hỗ trợ. Không có quy định nào bắt buộc làm vậy, nhưng một số đội ngũ thích theo dõi thông tin này. Theo thời gian, bạn chắc chắn sẽ phải chỉnh sửa đoạn mã do AI sinh ra này khi yêu cầu thay đổi. Hãy đối xử với nó như bất kỳ đoạn mã nào khác: đừng nghĩ rằng “Ồ, đó là mã của AI; để mình bảo AI sửa.” Bạn có thể làm vậy nếu muốn, nhưng bạn cũng hoàn toàn có quyền tự tay chỉnh sửa nó. Hãy làm bất cứ điều gì mang lại hiệu quả cao nhất và dễ bảo trì nhất.

Thông qua việc rà soát và kiểm thử cẩn thận, mã do AI sinh ra sẽ trở thành một phần bình thường như bao mã nguồn khác trong dự án của bạn. Đến lúc đó, việc AI hay chính bạn đã viết dòng thứ 10 không còn quan trọng nữa — điều duy nhất có ý nghĩa là nó đáp ứng được nhu cầu và tiêu chuẩn của dự án. Bằng cách tuân theo những thực hành này, bạn vừa khai thác được tốc độ của việc lập trình cùng AI, vừa đảm bảo được chất lượng. Bạn tránh được cái bẫy tin tưởng mù quáng vào đầu ra của AI, và thay vào đó đưa nó vào một quy trình phát triển phần mềm chuyên nghiệp.

Tiếp theo, Chương 6 sẽ khảo sát cách các công cụ AI có thể thay đổi tận gốc giai đoạn tạo nguyên mẫu (*prototyping*) trong phát triển phần mềm. Tôi sẽ khám phá các kỹ thuật thực tế nhằm tận dụng trợ lý AI để rút ngắn hành trình từ ý tưởng ban đầu đến một nguyên mẫu chạy được, thường giảm thời gian phát triển từ nhiều ngày xuống chỉ còn vài giờ. Phần thảo luận sẽ bao gồm các công cụ tạo nguyên mẫu dùng AI cụ thể, như Vercel v0 và các tiện ích chuyển ảnh chụp màn hình thành mã (*screenshot-to-code*), cùng những chiến lược tinh chỉnh lặp dưới sự dẫn dắt của AI.

Tôi cũng sẽ đề cập đến quá trình chuyển tiếp then chốt từ nguyên mẫu do AI sinh ra sang mã nguồn sẵn sàng cho môi trường thực tế (*production-ready code*), xem xét cả cơ hội lẫn thách thức tiềm ẩn nảy sinh khi AI trở thành trụ cột trung tâm của quy trình phát triển. Thông qua các nghiên cứu tình huống thực tế (*case studies*), tôi sẽ minh họa cách các lập trình viên đang ứng dụng AI thành công để kiểm chứng ý tưởng thần tốc mà vẫn duy trì chất lượng mã nguồn — đồng thời tránh được những cạm bẫy phổ biến có thể xuất hiện khi đi quá nhanh từ ý niệm đến triển khai.
