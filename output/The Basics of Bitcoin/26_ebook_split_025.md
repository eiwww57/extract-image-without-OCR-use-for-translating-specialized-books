Hàm băm (Hashes)

Hàm băm (hash function) là một chuỗi các bước toán học hoặc thuật toán mà bạn có thể thực hiện trên một tập dữ liệu đầu vào nào đó, tạo ra một dấu vân tay dữ liệu (fingerprint), một bản tóm lược (digest), hay nói đơn giản là một giá trị băm (hash). Có hai loại là hàm băm cơ bản (không dùng trong blockchain) và hàm băm mật mã (cryptographic hash function — được dùng trong blockchain).

Chúng ta cần hiểu về hàm băm cơ bản trước khi chuyển sang tìm hiểu hàm băm mật mã.

Hàm băm cơ bản

Một hàm băm cực kỳ cơ bản có thể là “Lấy ký tự đầu tiên của dữ liệu đầu vào”. Khi áp dụng hàm này, bạn sẽ thu được:

Hash(‘What time is it?’) => ‘W’

Đầu vào của hàm này là ‘What time is it?’ và đôi khi được gọi là tiền ảnh (preimage) hoặc thông điệp (message).

Đầu ra của hàm này là ‘W’ và được gọi là bản tóm lược, giá trị băm (hash value), hay đơn giản là mã băm.

Các hàm băm mang tính tất định (deterministic) vì đầu ra được quyết định bởi đầu vào. Nếu một hàm có tính tất định, nó sẽ luôn tạo ra cùng một đầu ra cho bất kỳ đầu vào cụ thể nào. Mọi hàm toán học đều mang tính tất định (cộng, nhân, chia, v.v.).

Hàm băm mật mã

Hàm băm mật mã là một dạng hàm đặc biệt và sở hữu những đặc tính giúp nó trở nên hữu ích trong mật mã học cũng như đối với tiền mã hóa (cryptocurrencies), như chúng ta sẽ thấy ở phần sau. Theo Wikipedia70, một hàm băm mật mã lý tưởng có năm đặc tính chính (phần trong ngoặc đơn là nhận xét của tôi):

1. Có tính tất định, do đó cùng một thông điệp sẽ luôn cho ra cùng một giá trị băm

2. Tính toán giá trị băm rất nhanh chóng đối với bất kỳ thông điệp nào (bạn có thể dễ dàng đi theo chiều “xuôi”)

3. Không khả thi để tái tạo lại thông điệp từ giá trị băm của nó ngoại trừ việc thử mọi thông điệp có thể (bạn không thể đi theo chiều “ngược”)

4. Một thay đổi nhỏ đối với thông điệp phải làm giá trị băm biến đổi mạnh mẽ đến mức giá trị băm mới trông hoàn toàn không có mối liên hệ nào với giá trị băm cũ (một thay đổi nhỏ tạo ra khác biệt lớn)

5. Không khả thi để tìm ra hai thông điệp khác nhau có cùng giá trị băm (rất khó để tạo ra hiện tượng xung đột băm (hash clash))

Điều này có nghĩa là gì? Sự kết hợp giữa đặc tính 2 (dễ dàng đi theo chiều “xuôi”) và đặc tính 3 (không thể đi theo chiều “ngược”) khiến các hàm mật mã đôi khi được gọi là “hàm cửa sập” (trapdoor function). Việc tạo ra giá trị băm từ một thông điệp rất dễ dàng, nhưng bạn không thể tái tạo lại đầu vào từ giá trị băm đó. Bạn cũng không thể đoán hay suy luận xem thông điệp ban đầu là gì chỉ bằng cách nhìn vào giá trị băm (đặc tính 4). Cách duy nhất để đi ngược lại là thử mọi tổ hợp đầu vào có thể và xem giá trị băm có khớp với giá trị bạn đang cố đảo ngược hay không. Phương pháp này được gọi là tấn công vét cạn (brute force attack).

Vậy hàm băm trước đó của chúng ta (“Lấy ký tự đầu tiên”) liệu có phải là một hàm băm mật mã tốt không? Hãy cùng kiểm tra:

1. Đạt: nó có tính tất định. Cụm ‘What time is it?’ luôn băm ra kết quả là ‘W’.

2. Đạt: việc tính toán đầu ra rất nhanh, bạn chỉ việc lấy ký tự đầu tiên.

3. Đạt: nếu chỉ biết mỗi ‘W’ thì không thể đoán được câu gốc ban đầu (nhưng hãy xem mục 5).

4. Không đạt: một thay đổi nhỏ trong thông điệp không nhất thiết làm thay đổi đầu ra. Cụm ‘What time is at?’ cũng băm về ‘W’.

5. Không đạt: chúng ta có thể dễ dàng tạo ra hàng loạt đầu vào đều băm về cùng một đầu ra. Bất kỳ chuỗi nào bắt đầu bằng chữ ‘W’ đều cho kết quả đó.

Vì vậy, hàm băm ban đầu của chúng ta không đạt yêu cầu để làm một hàm băm mật mã.

Vậy đâu là một hàm băm mật mã tốt? Hiện có một số hàm băm mật mã chuẩn công nghiệp đã được khẳng định và đáp ứng toàn bộ các tiêu chí trên. Chúng mang những cái tên như MD571 (Message Digest) hay SHA-256 (Secure Hash Algorithm), đồng thời có thêm một ưu điểm nữa là đầu ra thường có độ dài cố định. Điều này có nghĩa là bất kể bạn đưa gì vào làm đầu vào cho hàm băm — dù là một câu văn, một tệp tin, một ổ cứng, hay cả một trung tâm dữ liệu — bạn sẽ luôn nhận lại được một bản tóm lược ngắn gọn.

Dưới đây là dạng đầu ra mà bạn sẽ nhận được:

![](image/basic-139.png)

Bạn thậm chí có thể tự thử điều này trên máy tính của mình. Nếu dùng máy Mac, hãy mở ứng dụng Terminal và gõ:

md5 -s “What time is it?”

hoặc

echo “What time is it?” | shasum -a 256

Bạn sẽ thấy kết quả của mình giống hệt kết quả của tôi. Tất nhiên, đó chính là điểm mấu chốt của hàm băm mật mã — tính tất định.

Nếu bạn thay đổi đầu vào đi một chút, bạn sẽ nhận được một kết quả khác hẳn:

![](image/basic-139_2.png)

Các hàm băm có thể được dùng để chứng minh hai thứ giống hệt nhau mà không cần tiết lộ nội dung của chúng. Chẳng hạn, giả sử bạn muốn đưa ra một dự đoán và không muốn người khác biết trước nội dung dự đoán đó, nhưng lại muốn có thể công bố nó sau này. Bạn chỉ cần viết riêng dự đoán đó ra, băm nó, rồi công khai giá trị băm cho mọi người xem. Mọi người có thể thấy rằng bạn đã cam kết với một dự đoán nhưng không thể tính ngược lại xem dự đoán của bạn là gì. Sau này, bạn có thể tiết lộ dự đoán đó, và người khác chỉ việc tự tính giá trị băm rồi đối chiếu xem nó có khớp với giá trị băm bạn đã công bố trước đó hay không.

Các giá trị băm mật mã — đầu ra từ hàm băm mật mã — được sử dụng trong Bitcoin ở nhiều khâu khác nhau:

• Trong quy trình khai thác (mining)

• Làm mã định danh cho các giao dịch

• Làm mã định danh cho các khối, nhằm liên kết chúng thành một chuỗi

• Đảm bảo mọi hành vi giả mạo dữ liệu đều bị phát hiện ngay lập tức
