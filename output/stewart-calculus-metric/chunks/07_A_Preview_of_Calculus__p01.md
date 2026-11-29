# Cái nhìn tổng quan về Giải tích (A Preview of Calculus)

Khi kết thúc khóa học này, bạn sẽ có thể xác định pilot nên bắt đầu hạ cánh ở đâu để hạ cánh êm, tìm độ dài đường cong dùng để thiết kế cổng vòm Gateway ở St. Louis, tính lực lên gậy bóng chày khi nó đánh trúng bóng, dự đoán quy mô quần thể trong các loài kẻ săn–con mồi cạnh tranh, chứng minh ong xây ô tổ ong sao cho dùng ít sáp nhất, và ước lượng lượng nhiên liệu cần để đưa tên lửa vào quỹ đạo.

Giải tích (Calculus) *căn bản* khác với toán bạn đã học trước đây: giải tích ít “tĩnh” và mang tính *động* hơn. Nó xoay quanh *thay đổi* và *chuyển động*; nó xử lý các đại lượng tiến tới các đại lượng khác. Vì vậy, trước khi bắt đầu học, nên có cái nhìn tổng quan về một số ý chính và cách chúng được xây trên khái niệm *giới hạn (limit)*.

## Giải tích là gì? (What Is Calculus?)

Thế giới quanh ta không ngừng thay đổi — dân số tăng, ly cà phê nguội dần, hòn đá rơi, các chất phản ứng với nhau, tỷ giá dao động, v.v. Ta muốn phân tích các đại lượng hay quá trình đang biến đổi *liên tục*. Ví dụ, nếu hòn đá rơi 10 feet mỗi giây thì ta dễ biết tốc độ tại mọi thời điểm; thực tế không vậy — đá rơi nhanh dần, tốc độ đổi từng khoảnh khắc. Trong giải tích ta học cách *mô hình hóa* (mô tả) các quá trình đổi tức thì ấy và tìm *tác động tích lũy* của các thay đổi.

Giải tích kế thừa đại số và hình học giải tích nhưng đẩy xa các ý đó. Ứng dụng trải khắp hầu hết lĩnh vực. Trong sách này bạn sẽ gặp rất nhiều ứng dụng. Cốt lõi giải tích xoay quanh hai bài toán liên quan đồ thị hàm — *bài toán diện tích* và *bài toán tiếp tuyến* — cùng mối liên hệ bất ngờ giữa chúng. Giải hai bài toán này có ích vì diện tích dưới đồ thị và tiếp tuyến tại đồ thị có nhiều nghĩa quan trọng tùy hàm đại diện điều gì.

## Bài toán diện tích (The Area Problem)

Nguồn gốc giải tích ít nhất từ 2.500 năm trước với người Hy Lạp cổ, dùng *phương pháp cạn kiệt (method of exhaustion)*. Họ biết diện tích \(A\) của đa giác bằng cách chia thành tam giác rồi cộng diện tích các tam giác. Tìm diện tích vùng cong khó hơn nhiều. Phương pháp cạn kiệt: *nội tiếp* đa giác trong hình, *ngoại tiếp* đa giác quanh hình, rồi tăng số cạnh.

Gọi \(A_n\) là diện tích đa giác đều \(n\) cạnh nội tiếp trong đường tròn. Khi \(n\) tăng, \(A_n\) có vẻ tiến sát diện tích hình tròn. Ta nói diện tích \(A\) của đường tròn là *giới hạn* của các diện tích đa giác nội tiếp và viết:

$$A = \lim_{n \to \infty} A_n$$

Người Hy Lạp không dùng giới hạn một cách hiện đại, nhưng Eudoxus (thế kỷ V TCN) đã dùng cạn kiệt gián tiếp để chứng minh \(A = \pi r^2\). Ở Chương 5 ta dùng ý tưởng tương tự cho vùng dạng Hình 3: xấp xỉ bằng các hình chữ nhật (Hình 4). Nếu xấp xỉ diện tích \(A\) dưới đồ thị \(f\) bằng \(n\) hình chữ nhật \(R_1, R_2, \ldots, R_n\), thì diện tích xấp xỉ là \(A_n = R_1 + R_2 + \cdots + R_n\).

![Hình 3](../images/07_A_Preview_of_Calculus/fig_3.png)

*Hình 3.*

![Hình 4](../images/07_A_Preview_of_Calculus/fig_4.png)

*Hình 4.*

Hãy tưởng tượng ta tăng số hình chữ nhật (mỗi hình hẹp lại) và tính \(A\) là giới hạn của các tổng diện tích đó:

$$A = \lim_{n \to \infty} A_n$$

Chương 5 dạy cách tính các giới hạn như vậy. Bài toán diện tích là trung tâm của nhánh *giải tích tích phân (integral calculus)*; quan trọng vì diện tích dưới đồ thị có nhiều nghĩa khác nhau tùy hàm biểu diễn điều gì. Kỹ thuật tìm diện tích còn giúp tính thể tích khối solid, độ dài đường cong, lực nước lên đập, khối lượng và trọng tâm thanh, công bơm nước khỏi bể, và lượng nhiên liệu đưa tên lửa vào quỹ đạo.

## Bài toán tiếp tuyến (The Tangent Problem)

Xét tìm phương trình đường tiếp tuyến \(L\) của đường cong \(y = f(x)\) tại điểm cho trước \(P\). (Định nghĩa chính xác ở Chương 2; tạm coi tiếp tuyến là đường chạm cong tại \(P\) và theo hướng cong tại \(P\), như Hình 5.) Vì \(P\) nằm trên \(L\), biết được độ dốc \(m\) là có phương trình; nhưng tính độ dốc cần hai điểm trong khi ta chỉ biết \(P\).

![Hình 5](../images/07_A_Preview_of_Calculus/fig_5.png)

*Hình 5.*

Cách xử lý: lấy điểm \(Q\) gần \(P\) trên đường cong, tính độ dốc \(m_{PQ}\) của *đường cát* \(PQ\). Khi \(Q\) dịch dọc theo cong về \(P\) (Hình 6), đường cát quay và tiến tới tiếp tuyến \(L\) như vị trí giới hạn — độ dốc \(m_{PQ}\) tiến sát độ dốc \(m\) của tiếp tuyến:

![Hình 6](../images/07_A_Preview_of_Calculus/fig_6.png)

*Hình 6.*

$$m = \lim_{Q \to P} m_{PQ}$$

Từ Hình 7, nếu \(P = (a, f(a))\) và \(Q = (x, f(x))\) thì

![Hình 7](../images/07_A_Preview_of_Calculus/fig_7.png)

*Hình 7.*

$$m_{PQ} = \frac{f(x) - f(a)}{x - a}$$

Vì \(x \to a\) khi \(Q \to P\), một cách viết tương đương cho độ dốc tiếp tuyến là

$$m = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$

Chương 3 dạy quy tắc tính các giới hạn này. Bài toán tiếp tuyến sinh ra *giải tích vi phân (differential calculus)*; độ dốc tiếp tuyến cũng có nhiều nghĩa tùy ngữ cảnh — ví dụ tốc độ tức thì của hòn đá rơi, tốc độ phản ứng hóa học, hay hướng lực trên dây xích treo.

## Mối quan hệ giữa hai bài toán

Hai bài toán có vẻ khác nhau nhưng *rất* gắn bó: giải một thường dẫn tới giải kia. Quan hệ này được giới thiệu ở Chương 5 — phát hiện trung tâm của giải tích, gọi là *định lý cơ bản của giải tích (Fundamental Theorem of Calculus)*. Định lý đơn giản hóa đáng kể bài toán diện tích: tìm diện tích mà không cần chỉ xấp xỉ bằng hình chữ nhật rồi lấy giới hạn.

Isaac Newton (1642–1727) và Gottfried Leibniz (1646–1716) được coi là “cha đẻ” giải tích vì họ đầu tiên nhận ra tầm quan trọng của định lý cơ bản và dùng nó giải bài toán thực tiễn. Khi học giải tích bạn sẽ tự khám phá những kết quả mạnh mẽ này.

## Tóm tắt (Summary)

Khái niệm *giới hạn* xuất hiện khi tìm diện tích vùng và độ dốc tiếp tuyến — đó là điều tách giải tích khỏi các nhánh toán khác; có thể định nghĩa giải tích là phần toán học xử lý giới hạn. Diện tích dưới đường cong và độ dốc tiếp tuyến có vô số nghĩa trong nhiều ngữ cảnh; hai bài toán cũng gắn chặt với nhau.

Sau khi Newton phát triển giải tích, ông dùng nó giải thích chuyển động hành tinh quanh Mặt Trời — trả lời cho cuộc tìm kiếm mô tả Hệ Mặt Trời kéo dài hàng thế kỷ. Ngày nay giải tích áp dụng cho quỹ đạo vệ tinh, dự đoán dân số, dự báo thời tiết, đo cung lượng tim, đánh giá hiệu quả thị trường kinh tế, v.v.

Để thấy sức mạnh và tính linh hoạt của giải tích, cuối chương là danh sách một số câu hỏi bạn sẽ trả lời được nhờ giải tích — ví dụ thiết kế tàu lượn an toàn mượt, pilot nên bắt đầu hạ cánh cách sân bay bao xa, vì sao góc ngắm tới đỉnh cầu vồng luôn 42°, ước lượng công xây Đại kim tự tháp Khufu, vận tốc thoát khỏi trọng lực Trái Đất, biến động độ dày băng biển, thời gian lên đỉnh so với rơi xuống của quả bóng ném lên, ghép đường cong in chữ bằng laser, quỹ đạo elip của hành tinh và vệ tinh, phân bổ dòng nước qua tuabin để tối đa năng lượng (các Applied Project và bài tập ở các mục đã nêu trong bản gốc).
