# Chương 7. Xây dựng Ứng dụng Web cùng AI

Chương này chuyển trọng tâm từ việc đặt câu lệnh (*prompt*) cho các bản mẫu nhanh sang phát triển hoàn chỉnh các ứng dụng web với sự hỗ trợ của AI. Một ứng dụng web điển hình bao gồm phần giao diện người dùng (*frontend*, thường được viết bằng các framework như React, Angular hoặc Vue), phần máy chủ xử lý (*backend*, gồm các API, cơ sở dữ liệu, máy chủ) và phần mã kết nối tất cả lại với nhau. *Vibe coding* có thể tăng tốc từng tầng trong số đó. Tôi sẽ dẫn bạn đi qua một quy trình đầu-cuối (*end-to-end*) để xây dựng ứng dụng web cùng một người bạn lập trình cặp AI (*AI pair programmer*), bao gồm:

- Thiết lập dự án và phần giàn giáo dự án (*scaffolding*)
- Viết mã giao diện người dùng (frontend UI)
- Triển khai logic xử lý ở backend
- Tích hợp với cơ sở dữ liệu
- Kiểm thử và xác thực toàn bộ hệ thống (*full stack*)

Xuyên suốt quá trình này, tôi sẽ làm nổi bật các mô thức phát triển cùng AI cho frontend (chẳng hạn nhờ AI sinh các thành phần React hoặc Vue từ phần mô tả) và backend (viết các *tuyến xử lý — route*, logic nghiệp vụ và truy vấn cơ sở dữ liệu thông qua các câu lệnh ngôn ngữ tự nhiên). Tôi cũng sẽ đề cập cách tối ưu sự cộng tác giữa con người và AI trong một dự án full stack, bảo đảm mỗi bên phát huy phần việc mạnh nhất của mình. Đến cuối chương này, bạn sẽ có một lộ trình rõ ràng để sử dụng AI không chỉ cho các tác vụ lập trình rời rạc, mà còn để điều phối toàn bộ quy trình phát triển web một cách hiệu quả và năng suất.

## Thiết lập dự án: Dựng giàn giáo dự án với AI

Mỗi ứng dụng web đều bắt đầu bằng một phần giàn giáo dự án (*scaffolding*) — tức khâu thiết lập ban đầu cho công cụ đóng gói (*build tool*), cấu trúc thư mục, các thư viện phụ thuộc (*dependency*), v.v. AI có thể tự động hóa việc tạo ra phần lớn mã khung lặp lại (*boilerplate*). Các framework web hiện đại thường đi kèm công cụ giao diện dòng lệnh (*CLI*) để sinh dự án nền, nhưng bạn vẫn có thể cần cấu hình thêm một số thứ hoặc tích hợp các thư viện bổ sung. Một trợ lý AI có thể giúp bạn bằng cách hướng dẫn dùng các công cụ CLI đó hoặc thiết lập cấu trúc dự án tùy chỉnh theo yêu cầu.

Ví dụ, giả sử bạn muốn khởi tạo một dự án ứng dụng mới dùng React cho frontend và Express cho backend. Một quy trình trước thời AI cho tác vụ này thường diễn ra như sau:

1. Chạy một công cụ CLI hoặc Vite để thiết lập dự án React.
2. Khởi tạo ứng dụng Express (chẳng hạn bằng `npm init` rồi cài đặt Express).
3. Thiết lập proxy cho môi trường phát triển hoặc cấu hình *Chia sẻ tài nguyên khác nguồn (Cross-Origin Resource Sharing - CORS)* để frontend React có thể giao tiếp với backend Express.
4. Có thể tích hợp một cơ sở dữ liệu như MongoDB hoặc thiết lập một tệp SQLite cho nhu cầu đơn giản.

Khi sử dụng một môi trường lập trình AI như Cursor hoặc Cline, thay vào đó bạn có thể mô tả cấu hình mong muốn chỉ trong một lượt:

> Thiết lập một dự án mới với frontend React (dùng Vite) và backend Express. Backend cần cung cấp một REST API cho danh sách việc cần làm (to-do list) và tạm dùng mảng trong bộ nhớ ở bước đầu. Cấu hình frontend để chuyển tiếp (proxy) các yêu cầu API sang backend trong môi trường phát triển.

Một IDE tích hợp AI tiên tiến có thể tiếp nhận chỉ dẫn này và thực hiện những việc sau:

- Tạo hai thư mục (`frontend` và `backend`).
- Chạy lệnh `npm create vite@latest` (nếu có quyền truy cập shell) hoặc dựng sẵn khung mẫu cho một ứng dụng React cơ bản.
- Khởi tạo tệp máy chủ Express cơ bản trong `backend`, với một điểm cuối (*endpoint*) như `/api/todos` (trả về một số dữ liệu mẫu).
- Đưa vào tệp `package.json` ở mỗi thư mục cùng các kịch bản (*script*) phù hợp (như khởi chạy đồng thời cả hai).
- Thiết lập giao tiếp giữa frontend và backend bằng cách cấu hình proxy trong máy chủ phát triển React hoặc cung cấp hướng dẫn triển khai các tiêu đề (*header*) CORS.

Chỉ trong vài phút, bạn sẽ có ngay bộ khung của một ứng dụng web full stack. Ngay cả khi AI không tự động làm mọi thứ, nó cũng có thể trình bày mã nguồn cùng các bước hướng dẫn để bạn hoàn tất (ví dụ: “Thêm cấu hình proxy này vào tệp `package.json` của React”). Điều này giúp tiết kiệm rất nhiều thời gian thiết lập máy móc và cho phép bạn tập trung ngay vào các tính năng.

Nếu không dùng IDE tích hợp AI, bạn vẫn có thể sử dụng ChatGPT hoặc một trợ lý khác từng bước một trong quá trình làm việc; chẳng hạn:

> Tôi muốn tạo một ứng dụng React mới. Tôi cần chạy những lệnh nào?

AI có thể hướng dẫn bạn từng bước hoặc gợi ý các lựa chọn mới hơn như Vite hay Next.js:

> Giờ hãy thiết lập một máy chủ Express với route `/api/to-dos`.

Nó có thể sinh ra mã nguồn cho máy chủ Express để bạn sao chép vào tệp:

> Làm thế nào để kết nối ứng dụng React của tôi với API này trong quá trình phát triển?

Nó có thể gợi ý cấu hình proxy hoặc chỉ cho bạn cách gọi API (bao gồm cả URL đầy đủ, nếu không dùng proxy). Nhờ vậy, ngay cả việc lắp đặt phần “đường ống” cơ bản cũng trở thành một cuộc hội thoại thay vì cuộc săn lùng mệt mỏi qua hàng loạt tài liệu kỹ thuật.

Như đã đề cập ở các chương trước, lập trình theo ý định nghĩa là bạn nói cho AI biết kết quả mình muốn, còn nó sẽ tự tìm ra các bước thực hiện. Khởi tạo dự án chính là kịch bản lý tưởng cho lối tiếp cận đó. Ở giai đoạn này, điều quan trọng là bạn phải khẳng định các quyết định kiến trúc của mình. AI sẽ đi theo sự dẫn dắt của bạn. Con người giữ vai trò thiết yếu đối với các quyết định kiến trúc và định hướng ở tầm cao, vì vậy hãy tự mình quyết định bộ công nghệ (*stack*) và các mẫu thiết kế chính: Bạn muốn mô hình *monorepo* hay tách riêng kho lưu trữ cho frontend và backend? Bạn sẽ dùng REST hay GraphQL? Cơ sở dữ liệu nào? Một khi đã định hình xong, bạn có thể ra lệnh cho AI tương ứng:

> Đồng thời thiết lập một lược đồ (schema) Prisma cơ bản cho cơ sở dữ liệu SQLite.

Hoặc:

> Tích hợp máy chủ GraphQL thay vì REST.

AI có thể chưa thực thi hoàn hảo các thiết lập phức tạp, nhưng nó sẽ hoàn thành phần lớn khối lượng công việc, và bạn chỉ việc tinh chỉnh từ đó. Nhiều lập trình viên giàu kinh nghiệm vốn đưa các bước này vào mẫu dự án sẵn hoặc dùng công cụ sinh mã khung lặp lại, nhưng AI mang lại một hướng tiếp cận linh hoạt hơn: bạn có thể tùy biến ngay tại chỗ bằng ngôn ngữ tự nhiên. Điều đó có nghĩa là nếu dự án của bạn hơi khác thường (chẳng hạn cần ba dịch vụ thay vì mô hình hai tầng quen thuộc, hoặc muốn cấu hình sẵn một thư viện cụ thể như Tailwind CSS), bạn chỉ cần yêu cầu AI đưa vào những gì mình muốn.

## Các mô thức phát triển Frontend cùng AI

Khi phần giàn giáo dự án đã sẵn sàng, phát triển phần giao diện frontend của ứng dụng web là một mảng công việc lớn. Mục này sẽ khám phá cách bạn có thể tận dụng bạn lập trình cặp AI cho phần mã frontend của mình.

### Triển khai các thành phần từ mô tả

Bạn có thể yêu cầu AI tạo các thành phần (*component*) bằng cách mô tả chức năng và diện mạo của chúng; chẳng hạn:

> Tạo một component React tên là `TodoList` nhận vào một danh sách các mục việc cần làm và hiển thị chúng. Mỗi mục cần hiển thị tiêu đề và một ô đánh dấu (checkbox) để đánh dấu hoàn thành.

AI sẽ tạo ra đoạn mã dưới dạng một *functional component*, kèm theo các `props` và `state` khi cần:

> Tạo một component Vue cho biểu mẫu đăng nhập gồm các ô nhập tên người dùng và mật khẩu, đồng thời phát ra một sự kiện kèm dữ liệu biểu mẫu khi gửi (submit).

Nhiều khả năng AI sẽ xuất ra đầy đủ các phần `<template>`, `<script>` và `<style>` tương ứng. Là lập trình viên, bạn bỏ qua được khâu viết mã khung lặp lại và có ngay cấu trúc mình cần. Sau đó rất dễ tinh chỉnh thêm nếu muốn. Thường thì AI thậm chí còn tự thêm phần kiểm tra tính hợp lệ cơ bản hoặc quản lý trạng thái, nếu prompt của bạn ngụ ý rằng chúng cần thiết.

Ở giai đoạn này, việc bảo đảm tính nhất quán là rất quan trọng. Nếu bạn sinh nhiều component một cách rời rạc, bạn có thể phải điều chỉnh để chúng khớp được với nhau. Chẳng hạn, nếu `TodoList` kỳ vọng danh sách mục truyền vào theo một cấu trúc `prop` nhất định, hãy chắc chắn mọi component sử dụng `TodoList` đều truyền đúng cấu trúc đó. Bạn có thể sinh các component trong cùng một prompt (để AI nắm được toàn bộ ngữ cảnh) hoặc tự kết nối chúng rồi nhờ AI sửa mọi điểm không khớp.

### Định kiểu và bố cục

CSS và việc căn chỉnh giao diện có thể rất tẻ nhạt. Hãy mô tả diện mạo bạn mong muốn và để AI lo các chi tiết CSS:

- Định kiểu cho component danh sách việc cần làm: dùng bố cục `flex column` cho danh sách, thêm một chút khoảng cách giãn dòng, và đổi màu chữ của các mục đã hoàn thành sang màu xám kèm gạch ngang chữ.
- Với component biểu mẫu đăng nhập, căn giữa nó trên trang và làm các ô nhập liệu lớn hơn với viền bo tròn.

Trợ lý AI có thể xuất ra CSS-in-JS, CSS thuần hoặc kiểu nội tuyến (*inline style*) tùy theo ngữ cảnh. Nếu đang dùng một framework như Tailwind CSS, bạn thậm chí có thể yêu cầu nó xuất ra các lớp (*class*) tương ứng (dù cần lưu ý rằng không phải mô hình nào cũng nắm vững Tailwind tường tận). Điểm cốt lõi là: bạn có thể tinh chỉnh thiết kế qua nhiều vòng lặp mà không cần tự tay dò từng thông số CSS. Điều này giữ sự tập trung của bạn ở mức trừu tượng cao hơn — chỉ định xem thế nào là đẹp thay vì ngồi gõ từng giá trị căn lề và mã màu.

### Tích hợp API và quản lý trạng thái

Frontend web thường cần lấy dữ liệu từ backend và quản lý trạng thái bằng một công cụ như Redux, Context hay state nội bộ đơn giản của component. AI có thể giúp viết các đoạn mã tích hợp này; ví dụ:

- Thêm mã để lấy danh sách việc cần làm từ `/api/to-dos` khi component `TodoList` được gắn vào giao diện (*mount*), và lưu nó vào state.
- Triển khai một hàm trong `TodoList` sao cho khi một checkbox được bật/tắt, hàm sẽ gửi yêu cầu `POST` tới `/api/to-dos/{id}/complete` rồi cập nhật lại state tương ứng.

AI có thể sinh ra hook `useEffect` trong React để thực hiện việc lấy dữ liệu hoặc hook `mounted()` trong Vue. Nó cũng có thể dựng sẵn phần khung cho các lời gọi HTTP (dùng `fetch` hoặc Axios, v.v.). Bạn sẽ cần xác nhận rằng các endpoint API và *tải trọng dữ liệu (payload)* khớp với những gì backend của bạn mong đợi (nếu bạn đã xây backend hoặc đã có đặc tả cho nó). Nếu chưa dựng backend, bạn có thể dùng AI để tạo song song cả hai phía — chúng ta sẽ sớm đi sâu vào phần đó. Tuy vậy, bạn hoàn toàn có thể phát triển frontend và backend song song với sự trợ giúp của AI, bởi mỗi phía đều có thể được đặc tả và sinh mã tương đối độc lập, miễn là bạn kiểm soát chặt chẽ giao diện kết nối giữa chúng.

### Xử lý độ phức tạp dưới sự dẫn dắt của AI

Nếu frontend của bạn có logic phức tạp, như quy tắc kiểm tra biểu mẫu động, hiển thị có điều kiện (*conditional rendering*) hoặc các tương tác người dùng tinh vi, bạn có thể triển khai từng bước một cùng AI. Một thói quen tốt là chia nhỏ bài toán ra:

> Thêm một tính năng: khi người dùng tích vào ô “hoàn thành” của một việc cần làm, làm mờ dần mục đó (dùng CSS transition), rồi xóa nó khỏi danh sách sau 1 giây.

AI có thể tạo ra mã để gắn một lớp CSS khi ô được chọn và dùng bộ đếm thời gian (`timeout`) để xóa mục đó, bao gồm cả phần CSS cần thiết cho hiệu ứng mờ dần:

> Biểu mẫu có một trường tùy chọn cho ‘ghi chú’ (notes). Chỉ hiển thị vùng nhập văn bản ghi chú nếu ô đánh dấu ‘Thêm ghi chú’ (Add notes) được chọn.

AI có thể chỉnh sửa state của component và mã JSX để hiển thị có điều kiện trường ghi chú. Mỗi yêu cầu như vậy có thể là một prompt lặp nối tiếp nhau. Về cơ bản, bạn mô tả hành vi trải nghiệm người dùng (UX) và AI viết mã. Hãy luôn kiểm thử sau mỗi lần bổ sung để bảo đảm tính năng hoạt động đúng như kỳ vọng.

### Mẹo theo từng framework

Mỗi framework lại có những quy ước đặc trưng riêng:

- Trong React, AI có thể sử dụng các hook (như `useState`, `useEffect`). Hãy kiểm tra kỹ xem nó có tuân thủ các thực hành tốt nhất hay không (chẳng hạn mảng phụ thuộc — *dependencies array* — trong `useEffect` đã chính xác chưa).
- Trong Vue, AI có thể xuất mã theo phong cách Options API hoặc Composition API tùy vào dữ liệu nó từng thấy. Nếu bạn chuộng một phong cách nhất định, hãy chỉ định rõ (ví dụ: “Dùng Vue 3 Composition API”).
- Trong Angular, AI có thể sinh các component, nhưng Angular có đường cong học tập dốc hơn. AI có thể tạo ra phần template, một lớp TypeScript và phần chèn dịch vụ (*service injection*) cơ bản khi được yêu cầu, nhưng nhiều khả năng bạn vẫn cần tự làm thủ công nhiều hơn hoặc dùng Angular CLI để dựng cấu trúc, rồi mới nhờ AI điền các phần cụ thể (như logic kiểm tra hợp lệ của biểu mẫu).

## Các mô thức phát triển Backend/API cùng AI

Giờ hãy chuyển sang phần backend. Dùng AI để xây dựng phía máy chủ của một ứng dụng web cũng đi theo mô thức tương tự: bạn mô tả các endpoint, mô hình dữ liệu và logic bạn muốn, còn AI sẽ sinh mã. Các thành phần backend phổ biến gồm trình xử lý route (*route handler*), logic nghiệp vụ, tương tác cơ sở dữ liệu và khâu kiểm tra tính hợp lệ dữ liệu. AI đều có thể hỗ trợ tất cả các khâu này.

### Triển khai các endpoint API

Giả sử bạn đang xây dựng một RESTful API cho ứng dụng danh sách việc cần làm của mình. Bạn có thể có các endpoint như `GET /to-dos`, `POST /to-dos`, `PUT /to-dos/:id`, `DELETE /to-dos/:id`. Bạn có thể đi lần lượt từng endpoint một:

- Trong ứng dụng Express, thêm route `GET /api/to-dos` trả về danh sách việc cần làm (tạm thời dùng một mảng lưu trong bộ nhớ).
- Thêm route `POST /api/to-dos` nhận phần thân JSON và thêm một việc cần làm mới vào danh sách. Trả về việc cần làm vừa tạo kèm một ID.

AI sẽ viết các trình xử lý route của Express tương ứng, nhiều khả năng dùng cấu trúc như `app.get('/api/to-dos', ...)`. Nếu bạn đã chỉ rõ mình dùng Express với JSON, nó có thể thêm luôn phần *middleware* cần thiết nếu chưa có: `app.use(express.json())`.

Khi backend lớn dần, bạn có thể yêu cầu AI tái cấu trúc (*refactor*):

> Tái cấu trúc các route của Express sang một mô-đun router riêng biệt.

Nó có thể tách các route ra một tệp riêng — đây là một thực hành tốt giúp dễ bảo trì về sau.

### Tích hợp cơ sở dữ liệu

Bạn có thể dùng dữ liệu lưu trong bộ nhớ cho một bản mẫu, nhưng với một ứng dụng hoàn chỉnh hơn, bạn sẽ cần một cơ sở dữ liệu thực thụ. Giả sử bạn chọn MongoDB hoặc PostgreSQL. Bạn có thể ra câu lệnh:

> Tích hợp MongoDB vào ứng dụng Express bằng Mongoose. Tạo một mô hình to-do với các trường: `title` (string), `completed` (boolean). Sửa đổi các route GET/POST để dùng cơ sở dữ liệu thay cho mảng trong bộ nhớ.

AI có thể xuất ra định nghĩa mô hình Mongoose và điều chỉnh các trình xử lý route để truy vấn cơ sở dữ liệu (như `Todo.find()` cho GET và `Todo.create()` cho POST). Tương tự, với SQL, bạn có thể yêu cầu nó thiết lập một bộ *ánh xạ quan hệ đối tượng (object-relational mapping - ORM)* như Prisma hoặc Sequelize. Hãy lưu ý rằng bạn có thể phải tự cung cấp các chi tiết cấu hình (như chuỗi kết nối — *connection string*). AI không thể biết URI cơ sở dữ liệu của bạn; bạn sẽ phải tự điền phần đó vào. Nhưng nó sẽ xử lý toàn bộ phần mã khung chung.

### Logic nghiệp vụ và kiểm tra tính hợp lệ

Nếu backend của bạn có những quy tắc riêng (chẳng hạn người dùng không được xóa một việc cần làm đã đánh dấu quan trọng, hoặc tiêu đề danh sách phải là duy nhất), bạn có thể mã hóa các quy tắc đó thông qua AI:

> Thêm kiểm tra tính hợp lệ cho route `POST /api/to-dos`: từ chối nếu tiêu đề bị bỏ trống hoặc dài quá 100 ký tự, và trả về mã trạng thái 400.

AI sẽ chèn thêm các bước kiểm tra và gửi phản hồi HTTP phù hợp.

> Thêm logic: khi một việc cần làm được đánh dấu hoàn thành (chẳng hạn qua `PUT /api/to-dos/:id`), nếu tất cả các việc cần làm đều đã hoàn thành, ghi log thông báo ‘All done!’.

Nó có thể chèn logic đó vào trình xử lý PUT. Bạn chỉ cần mô tả các yêu cầu này bằng ngôn ngữ thông thường, và AI sẽ sửa mã tương ứng. Dĩ nhiên bạn vẫn phải kiểm thử xem đoạn mã có chạy đúng như kỳ vọng hay không.

### Sử dụng các framework hoặc bộ khung lặp lại

Nhiều backend web dùng các framework vượt ra ngoài Express thuần (như NestJS cho Node hoặc Django cho Python). AI cũng làm việc được với chúng, dù bạn có thể phải chia nhỏ các tác vụ phức tạp hơn:

- Với Django (Python), bạn có thể viết prompt: *Tạo một mô hình Django cho to-do với các trường X, và các view tương ứng để liệt kê và tạo mới.*
- AI có thể xuất ra mã mô hình cùng một view tổng quát hoặc serializer/viewset của DRF (Django REST Framework) nếu nó nắm được ngữ cảnh đó.
- Với Ruby on Rails, bạn có thể nhận hỗ trợ sinh các mô hình và controller. (Ở điểm này, bạn có thể chỉ cần dùng công cụ *scaffolding* sẵn có của Rails, nhưng AI có thể bổ trợ bằng cách thêm các bước kiểm tra hợp lệ hoặc tinh chỉnh route).

Các mô hình AI thể hiện mức độ thành thạo khác nhau giữa các ngôn ngữ lập trình và bộ công nghệ, phần lớn phụ thuộc vào mức độ phổ biến của những công nghệ đó trong dữ liệu huấn luyện của chúng. Dù các mô hình có thể làm việc với bất kỳ ngôn ngữ nào chúng từng bắt gặp khi huấn luyện, hiệu quả thực tế chênh lệch khá rõ. Những ngôn ngữ phổ biến như JavaScript, Python và Java thường được hỗ trợ mạnh hơn nhờ hiện diện dày đặc trong các kho mã nguồn mở, tài liệu kỹ thuật và học liệu cấu thành tập dữ liệu huấn luyện.

Việc xác định mức độ thành thạo của một mô hình với bộ công nghệ bạn chọn đòi hỏi phải đánh giá qua thực hành. Hãy bắt đầu bằng cách thử nghiệm mô hình với các tác vụ cơ bản bằng ngôn ngữ mục tiêu, rồi tăng dần độ phức tạp để đo lường năng lực của nó. Hãy để ý xem mô hình có sinh ra mã tự nhiên theo đúng chuẩn mực đặc trưng của ngôn ngữ (*idiomatic code*) hay không, có nhận diện được các framework và thư viện phổ biến mà không cần giải thích dài dòng hay không, và có đề xuất được các mẫu thiết kế phù hợp với hệ sinh thái đó hay không. Mức độ thành thạo cao thể hiện qua những gợi ý hợp ngữ cảnh, trong khi sự hỗ trợ yếu thường dẫn đến các mẫu mã chung chung hoặc lỗi thời.

Nhiều nhà cung cấp AI có công bố tài liệu về năng lực của các mô hình, nhưng hiếm khi kèm theo bộ tiêu chuẩn đánh giá chi tiết cho từng ngôn ngữ lập trình. Cách đáng tin cậy nhất là tự chạy các thử nghiệm nhỏ trên chính bộ công nghệ thực tế của bạn. Chẳng hạn, nếu đang làm việc với Ruby on Rails, hãy thử xem mô hình có hiểu các quy ước của Rails như mẫu ActiveRecord hay có thể sinh các bài kiểm thử RSpec chuẩn chỉnh không. Tương tự, với những framework mới hơn hoặc ngôn ngữ ít phổ biến hơn, hãy chuẩn bị tinh thần cho kết quả thiếu ổn định hơn, và sẵn sàng cung cấp thêm ngữ cảnh trong prompt để bù đắp những khoảng trống tiềm ẩn trong quá trình huấn luyện của mô hình.

### Điều phối các tác vụ nhiều bước

Một số endpoint có thể bao gồm nhiều bước nối tiếp, như tạo bản ghi ở một bảng rồi sang bảng khác, hoặc gọi một API bên ngoài. Bạn có thể phác thảo trình tự đó và để AI viết nháp:

> Khi có người dùng mới đăng ký (`POST /api/users`), tạo một bản ghi người dùng và đồng thời gửi email chào mừng qua SendGrid API.

AI có thể viết mã lưu người dùng (có thể dùng một ORM) rồi thực hiện yêu cầu HTTP tới API của SendGrid với payload thích hợp. Bạn sẽ tự điền khóa API (*API key*) thật hoặc chỉnh lại nội dung email, nhưng phần lớn mã khung lặp lại đã xong xuôi:

> Triển khai một giao dịch (transaction): khi chuyển tiền (`POST /api/transfer`), khấu trừ từ tài khoản A và cộng vào tài khoản B, bảo đảm tính nguyên tử (atomic — tất cả thành công hoặc cùng hủy bỏ).

Nếu bạn đang dùng một ORM hoặc cơ sở dữ liệu hỗ trợ giao dịch (*transaction*), AI có thể tận dụng các tính năng đó (như một khối transaction SQL hoặc phương thức transaction của ORM). Hãy rà soát loại mã này hết sức thận trọng về mặt tính đúng đắn — riêng logic transaction có thể rất lắt léo. Tuy vậy, AI có thể biết các cái bẫy phổ biến và chèn sẵn bước kiểm tra. Chẳng hạn, khi được yêu cầu xử lý một endpoint chuyển tiền, một AI đã sinh ra cấu trúc mã sau:

```javascript
async function transferMoney(fromAccountId, toAccountId, amount) {
  const session = await db.startSession();

  try {
    await session.startTransaction();

    // Khấu trừ từ tài khoản nguồn
    const sourceAccount = await Account.findByIdAndUpdate(
      fromAccountId,
      { $inc: { balance: -amount } },
      { session, new: true }
    );

    if (sourceAccount.balance < 0) {
      throw new Error('Insufficient funds');
    }

    // Cộng vào tài khoản đích
    await Account.findByIdAndUpdate(
      toAccountId,
      { $inc: { balance: amount } },
      { session }
    );

    await session.commitTransaction();
    return { success: true };
  } catch (error) {
    await session.abortTransaction();
    throw error;
  } finally {
    session.endSession();
  }
}
```

AI đã bọc chính xác cả hai thao tác cơ sở dữ liệu vào trong một transaction, đưa vào bước kiểm tra số dư không đủ, và xử lý *hoàn tác (rollback)* đúng chuẩn khi có bất kỳ lỗi nào phát sinh. Dù bạn vẫn cần rà soát các trường hợp biên và bổ sung ghi log phù hợp, cấu trúc transaction nền tảng này cho thấy mô hình hiểu rõ các thao tác nguyên tử.

### Tài liệu API và kiểm thử

Khi xây dựng API, bạn cũng có thể nhờ AI tạo tài liệu. Chẳng hạn: “Viết tài liệu ngắn gọn cho các endpoint `/api/to-dos`.” Nó có thể sinh ra nội dung như sau:

> `GET /api/to-dos` - trả về danh sách các việc cần làm.  
> `POST /api/to-dos` - tạo một việc cần làm mới. Kỳ vọng JSON: `{title: string}`. Trả về mục việc cần làm vừa tạo.  
> ...

Phần này rất tiện để tra cứu nhanh và cũng hữu ích để chia sẻ với các lập trình viên frontend (nếu bạn làm việc theo nhóm). Ngoài ra, bạn có thể dùng AI viết bài kiểm thử cho các endpoint API của mình, bằng một framework kiểm thử như Jest hay Mocha cho Node, hoặc PyTest cho API Python. Với một prompt kiểu như “Sinh các bài kiểm thử cho API to-dos (một bài kiểm thử liệt kê, một bài tạo mới, một bài bắt lỗi kiểm tra tính hợp lệ),” AI sẽ xuất ra mã kiểm thử để bạn chạy và xác minh.

## Thiết kế và Tích hợp Cơ sở dữ liệu

Hiểu biết của con người về lĩnh vực nghiệp vụ (*business domain*) đóng vai trò quyết định khi thiết kế lược đồ cơ sở dữ liệu (*database schema*), nhưng AI có thể hỗ trợ chuyển hóa thiết kế đó thành mã nguồn (như các kịch bản di chuyển dữ liệu — *migration script* — hoặc các mô hình ORM). Ngoài ra, nếu bạn chưa chắc chắn về lược đồ của mình, bạn có thể động não cùng AI. Ví dụ, giả sử ứng dụng của bạn đang mở rộng vượt ra khỏi danh sách việc cần làm đơn thuần để trở thành một công cụ quản lý dự án đầy đủ. Bạn cần thiết kế nhiều bảng: `Projects`, `Tasks`, `Users`, v.v. Bạn có thể hỏi: “Tôi cần những mô hình dữ liệu nào cho một ứng dụng quản lý dự án đơn giản có người dùng, dự án và tác vụ? Kèm theo các mối quan hệ giữa chúng.” AI có thể phản hồi như sau:

- `User` (`id`, `name`, `email`, v.v.)
- `Project` (`id`, `name`, `owner_id` tham chiếu tới `User`)
- `Task` (`id`, `description`, `project_id`, `assigned_to` (`User`), `status`, v.v.)

Có thể nó chưa khớp 100% với ý bạn, nhưng nó cho bạn một điểm khởi đầu. Bạn xác nhận hoặc điều chỉnh các ý tưởng thiết kế này, rồi mới bắt tay vào triển khai.

### Sử dụng một ORM

Nếu bạn dùng một ORM như Prisma, Entity Framework hoặc SQLAlchemy, bạn có thể nhờ AI sinh ra các lớp mô hình hoặc định nghĩa lược đồ:

> Dùng Sequelize (cho Node), định nghĩa các mô hình cho `User`, `Project`, `Task` kèm các mối quan hệ: Một `User` có nhiều `Project`, `Project` thuộc về `User`; `Project` có nhiều `Task`, `Task` thuộc về `Project`; `Task` có thể được giao cho một `User` (nhiều-một).

AI khi đó sẽ viết mã JS/TS để định nghĩa các mô hình Sequelize cùng các liên kết đó, và bạn có thể tích hợp ngay vào codebase của mình. Nó thậm chí có thể gợi ý các khóa ngoại (*foreign key*) hoặc quy tắc xóa dây chuyền nếu quen thuộc với chúng.

Nếu không dùng ORM mà viết các tệp migration SQL thuần, bạn vẫn có thể nhờ AI soạn nháp các kịch bản migration:

> Viết một kịch bản SQL để tạo các bảng cho `users`, `projects`, `tasks` với các khóa ngoại phù hợp.

Nó sẽ xuất ra một kịch bản SQL DDL để bạn rà soát tính đúng đắn trước khi chạy.

### Truy vấn cơ sở dữ liệu

Khi tích hợp cơ sở dữ liệu vào mã nguồn, bạn có thể cần những truy vấn phức tạp hơn các thao tác CRUD đơn giản. Giả sử bạn muốn lấy toàn bộ các dự án, kèm theo các tác vụ của từng dự án và người dùng được giao cho mỗi tác vụ — đó là một phép nối (*join*) qua `Project`, `Task`, `User`. Bạn có thể đặt prompt:

> Viết một truy vấn SQL để lấy các dự án cùng với các tác vụ của chúng và tên người dùng được giao cho từng tác vụ.

AI có thể tạo ra câu truy vấn nối SQL cho bạn. Hoặc nếu đang dùng ORM:

> Dùng Sequelize, lấy tất cả dự án kèm các tác vụ liên kết và người dùng cho mỗi tác vụ.

Bạn có thể kỳ vọng đoạn mã đi kèm phần nạp dữ liệu liên quan, chẳng hạn như:

```javascript
include: [Task, { model: User, as: 'assignedUser' }]
```

### Kiểm tra các truy vấn do AI sinh ra

Các thao tác cơ sở dữ liệu đòi hỏi phải kiểm chứng cẩn thận để bảo đảm mã do AI sinh ra khớp với lược đồ thực tế của bạn và duy trì tính toàn vẹn dữ liệu. AI không thể tự động biết chính xác tên bảng, tên trường hay các mối quan hệ cụ thể của bạn trừ khi bạn cung cấp thông tin đó một cách tường minh trong prompt. Ngay cả khi mô hình có bộ nhớ hội thoại, bạn vẫn nên đưa chi tiết lược đồ vào mỗi prompt phức tạp liên quan đến cơ sở dữ liệu để bảo đảm độ chính xác. Cách tiếp cận rõ ràng này giúp ngăn ngừa lỗi phổ biến là AI sinh ra các truy vấn tham chiếu tới những tên trường chung chung như `user_id` trong khi lược đồ của bạn thực tế lại dùng `userId` hoặc `customer_ref`.

Các cân nhắc về hiệu năng thường đòi hỏi sự giám sát của con người. Tuy các mô hình AI hiểu những khái niệm cơ sở dữ liệu cơ bản như khóa chính và phép nối, chúng có thể không tự động đề xuất các tối ưu hiệu năng như đánh chỉ mục (*index*) trên các trường thường xuyên bị truy vấn hay xem xét kế hoạch thực thi truy vấn (*query execution plan*). Hãy rà soát hiệu suất của các truy vấn được sinh ra, đặc biệt với những thao tác chạy thường xuyên hoặc trên các tập dữ liệu lớn.

Các quy tắc nhất quán dữ liệu là một khía cạnh then chốt khác cần được đặc tả tường minh. Khi triển khai các thao tác xóa, hãy xác định rõ hành vi dây chuyền (*cascading*) mà bạn kỳ vọng. Chẳng hạn, khi xóa một bản ghi `Project`, bạn phải quyết định xem cơ sở dữ liệu nên tự động xóa các bản ghi `Task` liên quan thông qua cơ chế xóa dây chuyền (*cascade delete*) hay logic ứng dụng của bạn sẽ tự xử lý phần dọn dẹp đó. Hãy truyền đạt rõ các quy tắc nghiệp vụ này cho AI:

> Khi một dự án bị xóa, hãy cấu hình cơ sở dữ liệu để xóa dây chuyền toàn bộ các tác vụ liên quan.

Hoặc theo hướng khác:

> Khi xóa một dự án, trước tiên hãy kiểm tra xem có tác vụ nào đang tồn tại không và ngăn không cho xóa nếu vẫn còn tác vụ.

AI có thể triển khai hiệu quả cả hai hướng tiếp cận khi được chỉ dẫn rõ ràng. Với xóa dây chuyền, nó có thể sinh ràng buộc khóa ngoại với `ON DELETE CASCADE`. Còn với cách xử lý ở tầng ứng dụng, nó có thể viết mã truy vấn các bản ghi liên quan trước khi cho phép xóa. Chìa khóa nằm ở việc nêu rõ các yêu cầu toàn vẹn dữ liệu của bạn thay vì mặc định rằng AI sẽ tự suy luận ra hành vi phù hợp cho lĩnh vực đặc thù của bạn.

## Tích hợp Full Stack: Kết nối Frontend và Backend

Giờ khi bạn đã xây dựng xong cả frontend lẫn backend với sự trợ giúp của AI, thách thức tiếp theo là tích hợp chúng thành một ứng dụng web liền mạch. Quá trình này đòi hỏi phải bảo đảm các endpoint API được gọi đúng cách từ frontend, dữ liệu lưu thông trôi chảy và toàn bộ hệ thống vận hành ăn khớp với nhau.

### Căn chỉnh hợp đồng giao tiếp giữa Frontend và Backend

Điều này cực kỳ quan trọng: frontend kỳ vọng nhận dữ liệu theo một hình dạng (*shape*) nhất định, nên những gì backend gửi về phải khớp với kỳ vọng đó. Nếu bạn để AI làm việc trên từng đầu một cách cô lập, những sai lệch nhỏ rất dễ phát sinh (có thể backend trả về `{ success: true, data: [...] }`, nhưng frontend lại kỳ vọng nhận trực tiếp một mảng). Để tránh điều này, bạn có thể chỉ dẫn rõ ràng cho AI về định dạng phản hồi cần dùng khi viết mã cho cả hai phía. Hoặc một cách khác, khi cả hai bên đã xong, hãy thử gọi một luồng đầu-cuối: chẳng hạn mở ứng dụng web lên xem danh sách có tải được không. Nếu không, hãy đối chiếu bảng điều khiển trình duyệt (*browser console*) với nhật ký máy chủ (*server log*). Tôi thường dùng AI để điều chỉnh một phía cho khớp với phía còn lại:

- Nếu backend trả về tên khóa JSON hơi khác so với điều frontend mong đợi và bạn phát hiện ra lỗi, bạn có thể nói với AI (ở một trong hai phía): *Chỉnh sửa mã để dùng ‘tasks’ (số nhiều) thay vì ‘taskList’ (số ít) trong JSON.*
- Nếu frontend đang gửi dữ liệu biểu mẫu ở dạng `form-encoded` nhưng backend lại kỳ vọng JSON, bạn có thể nhờ AI chuyển đổi, chẳng hạn dùng `JSON.stringify` ở frontend hoặc thêm `body-parser` ở backend.

### Cộng tác thời gian thực cùng AI

Các IDE tăng cường AI nắm giữ ngữ cảnh của toàn bộ dự án, như Cline hoặc Cursor, đặc biệt hữu ích trong giai đoạn tích hợp này. Bạn có thể mở song song các tệp frontend và backend trong công cụ IDE của mình và ra câu lệnh:

> Bảo đảm lệnh `fetch` từ `/api/to-dos` ở frontend khớp với yêu cầu và phản hồi mà route Express kỳ vọng. Sửa mọi điểm sai lệch.

AI khi đó có thể điều chỉnh nội dung cho đồng bộ (như bổ sung `await response.json()` ở frontend nếu bị thiếu hoặc chỉnh lại cấu trúc JSON).

### Quản lý trạng thái và đồng bộ hóa

Trong một ứng dụng full stack, hãy cân nhắc triển khai các yếu tố như trạng thái đang tải (*loading state*) và xử lý lỗi trên frontend cho các lời gọi API thất bại để mang lại trải nghiệm chuyên nghiệp. Bạn có thể dùng các prompt như:

> Thêm chỉ báo đang tải: khi component React đang lấy danh sách tác vụ, hiển thị dòng chữ ‘Loading...’ cho đến khi dữ liệu được tải xong.

Hoặc:

> Xử lý lỗi: nếu lời gọi API thất bại (mã phản hồi khác 200), hiển thị một thông báo lỗi lên giao diện UI.

Nó sẽ thêm trạng thái `isLoading` cùng logic hiển thị có điều kiện, hoặc bọc khối `try`/`catch` quanh `fetch` để bắt lỗi và hiển thị thông báo. Độ trau chuốt này giúp ứng dụng của bạn trông chắc chắn và hoàn thiện hơn hẳn.

### WebSocket và các tích hợp nâng cao

Nếu ứng dụng của bạn cần cập nhật theo thời gian thực (như dùng WebSocket hoặc SSE), bạn có thể viết một prompt kiểu như sau:

> Thiết lập một WebSocket bằng Socket.io. Khi một tác vụ mới được tạo trên máy chủ, phát tán (broadcast) nó tới tất cả các client đang kết nối. Chỉnh sửa frontend để lắng nghe các tác vụ mới và thêm chúng vào danh sách theo thời gian thực.

Đây là một tác vụ phức tạp, nhưng AI có thể sinh ra phần thiết lập Socket.io ở phía máy chủ (như thêm `io.on('connection', ...)` và phát ra một sự kiện ngay khi tạo tác vụ mới), cũng như mã ở phía client để kết nối và lắng nghe sự kiện đó. Bạn sẽ cần tích hợp phần này một cách cẩn thận, nhưng thật đáng kinh ngạc khi những mô tả như vậy có thể tạo ra ngay mã thời gian thực chạy được. Nếu ngay lập tức nó chưa chạy trơn tru, việc đặt prompt lặp lại kết hợp kiểm thử sẽ giúp bạn đưa nó về đích.

### Ví dụ: Luồng full stack cùng AI

Để minh họa, hãy tưởng tượng bạn đang xây dựng một ứng dụng web quản lý danh bạ đơn giản:

- Bạn dựng giàn giáo dự án cho một frontend React và một backend Node/Express, giống như cách đã làm ở đầu chương.
- Trước hết, với frontend, hãy ra prompt tạo component `ContactList` và `ContactForm`. Sau đó ra prompt bổ sung các lời gọi API: *Trong `ContactList`, lấy danh bạ từ `/api/contacts` khi mount. Trong `ContactForm`, khi gửi biểu mẫu, gửi yêu cầu `POST` tới `/api/contacts` kèm dữ liệu biểu mẫu, rồi cập nhật lại danh sách danh bạ khi thành công.*
- Với backend, bạn có thể tạm dùng một mảng trong bộ nhớ hoặc tích hợp sẵn cơ sở dữ liệu trước. Sau đó ra prompt tạo các route Express `GET /api/contacts` (để trả về danh sách) và `POST /api/contacts` (để thêm một liên hệ vào cơ sở dữ liệu hoặc bộ nhớ).
- Thử thêm một liên hệ qua giao diện UI. Nếu nó hiện ra trong danh sách, tuyệt vời. Nếu chưa, hãy gỡ lỗi. Có thể route POST đã không trả về đúng đối tượng liên hệ mới hoặc mã biểu mẫu chưa làm mới danh sách. Hãy xác định chỗ hổng và ra prompt để AI sửa: *Sau khi thêm một liên hệ, backend phải trả về đối tượng liên hệ mới trong phản hồi, và frontend cần nối thêm nó vào danh sách mà không đòi hỏi tải lại toàn trang.* Điều này có thể dẫn tới việc AI điều chỉnh phản hồi của backend và logic cập nhật state của frontend để đẩy liên hệ mới vào (chẳng hạn dùng hàm cập nhật state của React).
- Triển khai các chức năng sửa và xóa theo cách tương tự, mỗi lần như vậy đều để AI xử lý các phần việc lặp lại còn bạn tập trung đầu óc vào việc tính năng đó cần làm gì.

Làm thủ công toàn bộ chừng ấy công việc có thể dễ dàng tiêu tốn của một lập trình viên mới vào nghề từ một đến hai tuần, nhưng chỉ mất một hoặc hai ngày cùng một người đồng phát triển AI, bởi phần lớn mã mẫu và khâu đấu nối đã được tự động hóa.

### Tối ưu hóa cộng tác người–AI trong phát triển full stack

Khi làm việc xuyên suốt cả một hệ thống full stack, việc thiết lập một nhịp điệu làm việc hiệu quả với trợ lý AI là rất hữu ích. Dưới đây là một số chiến lược giúp tối ưu sự cộng tác của bạn:

#### Dùng AI cho mã khung lặp lại; tự tay viết phần logic đặc thù

Hãy nhận diện xem phần mã nào là việc vặt nhàm chán và phần nào là logic cốt lõi độc đáo. Cứ để AI sinh một CRUD API hay một component tiêu chuẩn — nhưng nếu có một đoạn logic đặc biệt hóc búa, chẳng hạn một thuật toán độc quyền hoặc một quy tắc nghiệp vụ đặc thù mà bạn tự viết thẳng sẽ dễ hơn, hãy tự tay làm phần đó, rồi sau đó nhờ AI rà soát hoặc viết kiểm thử cho nó. Hãy coi đó là việc ủy thác các tác vụ lặp đi lặp lại cho AI, còn bạn nắm giữ những phần việc mới mẻ và sáng tạo.

#### Dùng AI xử lý danh sách việc cần làm theo từng đầu mục

Trong quá trình phát triển, hãy ghi lại danh sách các đầu việc (như tính năng cần thêm và lỗi cần sửa). Sau đó giải thích từng đầu việc cho AI, từng cái một, và để nó đề xuất giải pháp. Ví dụ, giả sử bạn có một ghi chú đọc là “Triển khai băm mật khẩu khi người dùng đăng ký.” Hãy thử một prompt như sau:

> Thêm tính năng băm mật khẩu (password hashing) bằng `bcrypt` vào route `POST /api/register` trước khi lưu người dùng.

Cách tiếp cận có mục tiêu và có hệ thống này giúp bảo đảm bạn không bỏ sót bất kỳ đầu việc nào.

#### Ra prompt yêu cầu AI cải thiện chất lượng mã trong quá trình làm

Sau khi đạt được chức năng chạy được, bạn có thể ra prompt: “Tái cấu trúc đoạn mã này để dễ đọc hơn” hoặc “Tối ưu hóa hàm này.” AI thường có thể làm đoạn mã gọn gàng hơn hoặc đề xuất cải thiện hiệu năng, giống như một trợ lý đi rà lại lượt hai để trau chuốt dưới sự giám sát của bạn. Nhớ xác minh rằng mọi thay đổi đều vẫn vượt qua các bài kiểm thử của bạn.

#### Dùng AI để kiểm tra chéo

Nếu bạn đang phân vân về hướng thiết kế của mình, hãy hỏi AI:

> Dùng mảng để lưu danh bạ trong bộ nhớ có ổn không hay tôi nên dùng cơ sở dữ liệu? Ưu và nhược điểm là gì?

Dù có thể bạn đã biết câu trả lời (dùng cơ sở dữ liệu để lưu trữ bền vững), việc này giống như trao đổi ý tưởng với một đồng nghiệp. Đôi khi AI có thể nhắc đến một khía cạnh mà bạn chưa nghĩ tới: *Nếu có nhiều thực thể máy chủ (server instance) chạy song song, bộ nhớ lưu trữ nội bộ sẽ không đồng bộ giữa chúng.*

#### Dùng AI để phối hợp cùng đội ngũ của bạn

Nếu bạn làm việc trong một nhóm, có thể không phải ai cũng trực tiếp dùng AI. Trong trường hợp đó, hãy nhớ yêu cầu AI viết tài liệu cho những gì bạn vừa làm. Đồng thời, trao đổi rõ cách tiếp cận của bạn với cả nhóm cũng là một thói quen tốt: “Tôi đã dùng AI để sinh nhanh các controller này. Tôi đã kiểm tra rồi, nhưng mọi người nhớ để ý xem có mẫu mã nào khác thường không nhé.” Hãy khuyến khích một văn hóa rà soát mã nguồn (*code review*) nơi mọi người kiểm tra mã do AI viết kỹ lưỡng hệt như mã của bất kỳ ai khác để bắt kịp mọi điểm kỳ quặc. Các đội ngũ thực tế ứng dụng AI (như tại Snyk) báo cáo rằng nó giúp tăng năng suất rõ rệt, nhưng họ cũng nhấn mạnh phải luôn giữ con người trong vòng lặp giám sát (*human-in-the-loop*) để kiểm chứng. Trong một khảo sát năm 2024 của GitHub, 97% lập trình viên cho biết họ có sử dụng các công cụ lập trình AI tại nơi làm việc ở một mức độ nào đó.

## Kiểm thử và Xác thực cho các ứng dụng web do AI sinh ra

Sau khi xây dựng ứng dụng web với sự trợ giúp của AI, hãy kiểm thử kỹ lưỡng để bảo đảm mọi thứ vận hành đúng ý đồ và kịp thời phát hiện những vấn đề mà bạn hoặc AI có thể đã vô tình đưa vào. Dưới đây là cách bạn có thể tiếp cận việc kiểm thử trong bối cảnh có AI hỗ trợ này:

### Kiểm thử đơn vị (Unit tests)

Với logic backend, hãy viết các bài kiểm thử đơn vị (*unit test*) cho những hàm quan trọng (như hàm tính toán một giá trị nào đó hoặc hàm kiểm tra tính hợp lệ đầu vào). Nếu AI viết hàm đó, việc viết kiểm thử cho nó có thể phơi bày các lỗi ẩn. Bạn thậm chí có thể nhờ AI tự sinh các bài kiểm thử này như đã đề cập. Tuy vậy hãy thận trọng: các bài kiểm thử do AI sinh đôi khi khá hời hợt hoặc ngầm giả định sẵn cách triển khai của hàm, nên bạn có thể cần dẫn dắt nó kiểm tra các trường hợp biên:

> Viết các bài kiểm thử cho hàm kiểm tra độ mạnh mật khẩu, bao gồm các trường hợp biên như mật khẩu rỗng, mật khẩu rất dài, mật khẩu chứa ký tự đặc biệt, v.v.

### Kiểm thử tích hợp (Integration tests)

Kiểm thử các endpoint API bằng một công cụ như Supertest (cho Node) hoặc các lời gọi HTTP trực tiếp. Kiểm tra xem từng endpoint có trả về kết quả kỳ vọng hay không. AI có thể giúp bạn dựng giàn giáo cho các bài kiểm thử này:

> Viết các bài kiểm thử tích hợp cho các endpoint `/api/to-dos` bằng Jest và Supertest.

Nó có thể tạo ra các bài kiểm thử tự khởi chạy ứng dụng, gọi vào các endpoint và kiểm chứng (*assert*) các phản hồi trả về.

### Kiểm thử giao diện Frontend

Kiểm thử giao diện web (Web UI) có thể thực hiện bằng các công cụ như Jest (cho logic của component) và Cypress hoặc Playwright cho kiểm thử đầu-cuối trên giao diện. Bạn hoàn toàn có thể yêu cầu AI sinh ra một kịch bản kiểm thử Cypress:

> Viết một bài kiểm thử Cypress tải ứng dụng, thêm một việc cần làm mới thông qua biểu mẫu, và kiểm tra xem nó có xuất hiện trong danh sách hay không.

Bạn sẽ nhận được một kịch bản kiểm thử có thể chạy ngay. Điều này cực kỳ lợi hại — bạn nhanh chóng có được độ phủ kiểm thử đầu-cuối bằng cách tận dụng AI viết kịch bản mô phỏng tương tác người dùng.

### Kiểm thử thủ công

Dù bạn có chạy bao nhiêu bài kiểm thử tự động đi nữa, hãy luôn thực hiện thêm cả kiểm thử thăm dò thủ công (*manual exploratory testing*). Hãy tự mình bấm thử khắp ứng dụng web (hoặc nhờ bộ phận QA làm, nếu bạn làm việc trong nhóm). AI có thể không lường hết mọi tình huống thực tế: chẳng hạn, biết đâu việc bấm nút Quay lại (*Back*) của trình duyệt lại làm hỏng một trạng thái nào đó, hoặc một chuỗi thao tác đặc biệt nào đó gây ra trục trặc giao diện. Khi phát hiện lỗi, hãy tự sửa hoặc nhờ AI hỗ trợ sửa chúng. Kiểm thử thủ công cũng rất quan trọng đối với đánh giá UI/UX — ứng dụng dùng có “sướng” tay không? Có luồng thao tác nào gượng gạo không? AI không biết cách đánh giá những vấn đề UX mang tính chủ quan này, nên phản hồi của con người là yếu tố then chốt.

### Rà soát mã nguồn (Code review)

Nếu bạn làm việc cùng người khác, hãy nhờ họ rà soát phần mã do AI sinh ra. Những cặp mắt mới mẻ có thể bắt được những điểm bạn vô tình lướt qua — họ có thể phát hiện ra một sơ hở bảo mật hoặc đơn giản là đề xuất một cách viết tự nhiên, chuẩn mực hơn. Các đội ngũ sử dụng AI thường duy trì nguyên quy trình rà soát mã nguồn thông thường, chỉ là tập trung kỹ hơn vào việc dò tìm các lỗi tinh vi hoặc vấn đề bảo mật mà AI có thể vô tình đưa vào.

### Kiểm toán bảo mật (Security audit)

Chương 8 sẽ đi sâu vào bảo mật, nhưng ngay từ lúc phát triển, việc quét mã nguồn để tìm các mẫu lỗ hổng đã biết cũng rất đáng làm. Có những công cụ tự động bạn có thể chạy, như trình kiểm tra cú pháp/chuẩn mã (*linter*) và các công cụ *kiểm thử bảo mật ứng dụng tĩnh (Static Application Security Testing - SAST)*, hoặc bạn có thể ra prompt cho AI:

> Rà soát mã nguồn ứng dụng Express và liệt kê mọi lỗ hổng bảo mật tiềm ẩn hoặc các vi phạm thực hành tốt nhất.

AI có thể chỉ ra những điểm khiến bạn bất ngờ, chẳng hạn như “Bạn chưa làm sạch dữ liệu đầu vào của người dùng ở đây” hoặc “Bạn nên cấu hình CORS cho đúng chuẩn.” Hãy dùng kết quả đó như một danh sách kiểm tra để gia cố ứng dụng.

Một hệ quả thú vị của việc dùng AI là bạn có thể viết ra những bài kiểm thử mà trước kia bạn chẳng bao giờ viết, chỉ vì AI khiến việc tạo ra chúng trở nên quá dễ dàng. Điều này thực chất có thể dẫn tới mã nguồn vững chắc hơn về lâu dài. Nếu bạn tập thói quen sinh bài kiểm thử ngay sau khi sinh tính năng (về cơ bản là phát triển hướng kiểm thử có AI hỗ trợ, hoặc ít nhất là viết kiểm thử ngay sau khi code), bạn sẽ bảo đảm được rằng tốc độ phát triển nhanh không đánh đổi chất lượng. Hãy nghĩ theo hướng này: vì AI đã tiết kiệm cho bạn thời gian viết mã, hãy đầu tư một phần thời gian tiết kiệm được đó vào việc viết và chạy kiểm thử.

AI có thể gợi ý mã kém an toàn nếu người dùng không cẩn thận. Ví dụ, các phiên bản AI đời trước có thể sinh ra các câu truy vấn SQL dễ bị *tấn công tiêm mã SQL (SQL injection)* nếu không được dặn dò rõ trong prompt để tránh điều đó. Bằng cách kiểm thử và rà soát, bạn sẽ tóm được những vấn đề này. Một nghiên cứu từng chỉ ra rằng các lập trình viên dùng sự trợ giúp của AI có xu hướng tự tin thái quá vào tính bảo mật của mã nguồn họ tạo ra, ngay cả khi đoạn mã đó thực tế còn kém an toàn hơn so với lúc tự viết thủ công. Đừng bao giờ bỏ qua khâu kiểm chứng chỉ vì AI là bên viết mã. Hãy luôn giả định rằng nó có thể chứa lỗi, y hệt như bất kỳ đoạn mã nào do con người viết.

## Các ví dụ về dự án web thành công được xây dựng bằng AI

Hãy cùng điểm qua một vài ví dụ (được tổng hợp từ nhiều báo cáo khác nhau) cho thấy sự hỗ trợ của AI đã đóng vai trò quan trọng trong việc bàn giao các ứng dụng web thực thụ.

### Trang thương mại điện tử của một lập trình viên đơn độc

Một lập trình viên làm việc một mình muốn tạo một ứng dụng web thương mại điện tử nhỏ để bán áo phông thiết kế riêng nhưng lại hạn hẹp thời gian. Anh ấy đã dùng GPT, thông qua một tiện ích mở rộng trong IDE, để xây dựng toàn bộ hệ thống. Anh ra prompt cho AI sinh một frontend React với trang danh sách sản phẩm, giỏ hàng và trang thanh toán, cùng một backend Node.js với các endpoint cho sản phẩm và đơn hàng. Anh dùng Stripe để thanh toán, tích hợp nó bằng cách nhờ AI hỗ trợ làm việc với API của Stripe. Sau hai tuần làm việc tranh thủ vào các buổi tối, anh đã có một trang web hoạt động trơn tru. Lập trình viên này cho biết AI đã làm khoảng 70% khối lượng viết mã, đặc biệt là các phần giao diện lặp đi lặp lại và xử lý biểu mẫu, trong khi anh tập trung vào việc cấu hình Stripe cho chính xác và tinh chỉnh giao diện theo nhận diện thương hiệu. Kết quả là khách hàng có thể duyệt sản phẩm, thêm vào giỏ hàng và mua hàng — tất cả trong một hệ thống được xây dựng phần lớn thông qua vibe coding. Câu chuyện này cũng cho thấy việc tích hợp dịch vụ bên ngoài (như Stripe) hoàn toàn khả thi dưới sự dẫn dắt của AI, miễn là có sẵn tài liệu để mô hình tham khảo hoặc bạn tự cung cấp cho nó.

### Bảng điều khiển nội bộ của công ty

Một quản lý sản phẩm (*product manager*) có chút kỹ năng lập trình đã dùng một bạn lập trình cặp AI để tạo ra một bảng điều khiển phân tích dữ liệu nội bộ (*analytics dashboard*) cho đội ngũ của cô. Thông thường, cô sẽ phải chờ đợi nguồn lực từ đội kỹ sư, nhưng bằng cách dùng một công cụ như Ghostwriter của Replit hoặc GitHub Copilot trong một dự án web, cô đã tự xoay xở xây dựng được một ứng dụng web cơ bản. AI giúp thiết lập một backend Flask đơn giản để truy vấn cơ sở dữ liệu của họ (với thông tin đăng nhập chỉ đọc an toàn) và một frontend Vue.js để hiển thị biểu đồ (sử dụng một thư viện vẽ biểu đồ). Cô mô tả từng biểu đồ cần hiển thị những gì (“tổng số lượt đăng ký theo thời gian”, “người dùng hoạt động theo khu vực”), và AI viết ra các truy vấn SQL cùng mã vẽ biểu đồ. Toàn bộ quá trình mất vài tuần mày mò và kiểm thử, nhưng cuối cùng cô đã bàn giao được một bảng điều khiển chạy tốt. Chất lượng mã tuy không đạt chuẩn cấp doanh nghiệp (*enterprise grade*), nhưng vì là công cụ nội bộ nên hoàn toàn ổn. Quan trọng hơn cả, cô đã trao quyền cho đội ngũ của mình một công cụ hữu ích chỉ trong một phần nhỏ thời gian so với trước đây. Ví dụ này minh họa cách các công cụ AI có thể giúp những người không phải lập trình viên chuyên nghiệp tạo ra các ứng dụng web hữu dụng, khai thông những đầu việc vốn có thể nằm im mãi trong danh sách tồn đọng (*backlog*). Đây là một minh chứng cho sự “phân tách vai trò lập trình viên” (*unbundling of the programmer*) mà tôi sẽ bàn ở Chương 10 — xoay quanh việc các cá nhân giờ đây có thể tự tạo ra phần mềm cho riêng mình hoặc cho đội ngũ một cách dễ dàng hơn nhiều.

### Sản phẩm khả dụng tối thiểu (MVP) cho startup

Một startup nhỏ (chỉ gồm hai nhà đồng sáng lập: một phụ trách kinh doanh, một phụ trách kỹ thuật) cần một ứng dụng web *sản phẩm khả dụng tối thiểu (MVP)* để trình diễn cho các nhà đầu tư. Nhà đồng sáng lập kỹ thuật đã sử dụng vibe coding rất mạnh mẽ để dựng xong một bản MVP trong thời gian kỷ lục. Nhờ trợ lý AI, anh dựng giàn giáo cho một ứng dụng web hiện đại dùng Next.js cho phần frontend React kết xuất phía máy chủ (*SSR*) cùng một Node API đơn giản. Anh tận dụng AI để triển khai các tính năng như đăng nhập qua mạng xã hội (AI viết toàn bộ luồng OAuth), tải ảnh lên (AI tích hợp với một API lưu trữ đám mây) và một tính năng AI ngay bên trong sản phẩm. Họ thậm chí còn dùng AI hỗ trợ tích hợp một mô hình xử lý ngôn ngữ tự nhiên (NLP) từ API. Chỉ trong vài tháng, một lập trình viên đơn độc đã đạt được khối lượng sản phẩm mà bình thường phải cần một nhóm nhỏ mất từ bốn đến sáu tháng. Thành quả là một sản phẩm dù còn hơi chắp vá nhưng chạy được để họ đem đi trình diễn, và thậm chí họ đã có thể đón những người dùng thử nghiệm (*beta*) đầu tiên lên nền tảng. Khi hai nhà đồng sáng lập tuyển thêm lập trình viên về sau để hoàn thiện sản phẩm, các kỹ sư mới nhận thấy phần mã do AI viết nhìn chung khá dễ hiểu, dù họ vẫn phải tái cấu trúc những phần đáng kể để đáp ứng khả năng mở rộng. Điều này nhấn mạnh rằng AI có thể đưa bạn tới chặng đầu tiên cực nhanh, nhưng bạn vẫn cần đầu tư vào chất lượng khi bước sang các chặng tiếp theo.

Những câu chuyện này, dù mang tính truyền miệng, lại khớp với các xu hướng đang nổi lên trong toàn ngành. Riêng trong phát triển web — lĩnh vực thường đòi hỏi đấu nối rất nhiều thành phần lại với nhau — mức tăng năng suất là vô cùng rõ rệt. Microsoft và nhiều tổ chức khác đã công bố các nghiên cứu cho thấy những lập trình viên có AI hỗ trợ hoàn thành tác vụ nhanh hơn đáng kể so với những người không dùng. Tuy nhiên, cũng đã có những câu chuyện cảnh giác. Chẳng hạn, một lập trình viên có thể vô tình triển khai một ứng dụng web do AI sinh ra kèm theo lỗ hổng bảo mật vì họ không hiểu thấu đáo đoạn mã đó. Rủi ro này càng củng cố lý do vì sao khâu kiểm thử và rà soát là tối quan trọng.

Tóm lại, xây dựng ứng dụng web với sự trợ giúp của AI đang trở thành một hướng tiếp cận chủ lưu. Nó không xóa bỏ nhu cầu về những lập trình viên giỏi; trái lại, nó khuếch đại năng lực của họ. Các lập trình viên vẫn là người hoạch định kiến trúc, bảo đảm tính đúng đắn và xử lý những khía cạnh phức tạp hoặc mới mẻ của mã nguồn, trong khi AI gánh vác phần mã khung lặp lại giúp kết dính mọi thứ lại với nhau. Quy trình đầu-cuối mà chúng ta vừa đi qua — từ dựng giàn giáo dự án đến frontend, backend rồi kiểm thử — cho thấy gần như mọi công đoạn của phát triển web đều có thể được tăng tốc nhờ AI, miễn là bạn luôn vận dụng khả năng phán đoán và chuyên môn của con người xuyên suốt hành trình đó.

## Tóm tắt và Các bước tiếp theo

Trong chương này, bạn đã thấy cách vibe coding mở rộng sang phát triển ứng dụng web ở quy mô đầy đủ. Bằng cách xem AI như một người bạn lập trình cặp luôn túc trực, bạn có thể xử lý các tác vụ frontend và backend song song, sinh các component và API từ những mô tả tự nhiên, và từng bước tinh chỉnh một ứng dụng bản mẫu lên chuẩn chất lượng sản xuất. Chìa khóa thành công bao gồm việc truyền đạt ý định thật rõ ràng (để AI biết bạn muốn gì ở từng bước), kiểm chứng cẩn thận (để bắt lỗi trong đầu ra của AI), và tận dụng AI không chỉ để sinh mã mà còn cho những việc như động não thiết kế lược đồ cơ sở dữ liệu và viết bài kiểm thử. Chương này cũng khám phá cách một lập trình viên có thể làm việc hiệu quả như một kỹ sư full stack, được AI bổ trợ lấp đầy các khoảng trống kiến thức bằng cách gợi ý mã ở những mảng họ ít quen thuộc. Điều này rút ngắn đáng kể thời gian phát triển các tính năng phổ biến và phần nào dân chủ hóa hoạt động lập trình, cho phép mọi người tạo ra các giải pháp web tùy biến mà không cần đến những đội ngũ đông đảo (một chủ đề tôi sẽ quay lại ở Chương 10). AI không thay thế việc thấu hiểu yêu cầu hay bảo đảm chất lượng; nó chỉ tăng tốc khâu thực thi.

Giờ khi ứng dụng web của bạn đã chạy lên được, mối bận tâm tiếp theo là làm sao bảo đảm nó an toàn, đáng tin cậy và dễ bảo trì. Chương 8 sẽ đi sâu vào những thách thức về bảo mật và độ tin cậy trong các codebase do AI sinh ra, nhận diện các lỗ hổng phổ biến có thể lọt vào, cách kiểm toán và khắc phục chúng, cùng các thực hành tốt nhất (như những gì chúng ta đã bắt đầu áp dụng ở đây qua kiểm thử và rà soát mã) để bảo đảm việc tăng tốc cùng AI không làm đổ vỡ mọi thứ. Về cơ bản, chúng ta sẽ chuyển từ giai đoạn xây dựng sang gia cố — bảo đảm phần mềm vibe-coded của bạn đứng vững trước các điều kiện và mối đe dọa trong thế giới thực.

---

# Phần III. Niềm tin và Tính tự chủ
