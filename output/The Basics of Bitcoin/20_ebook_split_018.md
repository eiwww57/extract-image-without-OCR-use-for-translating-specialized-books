![](image/basic-98.png)

Thanh toán liên ngân hàng qua Hệ thống thanh toán tổng thời gian thực (RTGS).

Vậy để tóm tắt lại — và hãy nhớ rằng ở đây chúng ta mới chỉ xét trên một loại tiền tệ duy nhất:

• Nếu cả hai khách hàng đều mở tài khoản tại cùng một ngân hàng, chính ngân hàng đó sẽ tự thanh toán bù trừ cho giao dịch.

• Nếu hai ngân hàng có mối quan hệ “ngân hàng đại lý (correspondent banking)”, thì ngân hàng nhận tiền sẽ thanh toán bù trừ cho giao dịch.

• Nếu có một hệ thống ngân hàng trung ương (central bank) — tức hệ thống RTGS hay Hệ thống thanh toán bù trừ ròng trả chậm (DNS) — thì ngân hàng trung ương sẽ thanh toán bù trừ cho giao dịch.

Thanh toán bù trừ (Clearing)

Đáng tiếc là thuật ngữ thanh toán bù trừ (*clearing*) được dùng với nhiều nghĩa khác nhau trong các bối cảnh khác nhau. Như chúng ta vừa thấy, thanh toán bù trừ trong hoạt động thanh toán dùng để chỉ giao dịch -$10/+$10 cuối cùng. Đừng nhầm lẫn khái niệm này với thanh toán bù trừ trong giao dịch chứng khoán, vốn mang một ý nghĩa khác.

Trong giao dịch chứng khoán (chẳng hạn như cổ phiếu), hai bên chốt một thỏa thuận, ví dụ trên sàn giao dịch chứng khoán: một bên mua từ hoặc bán cho bên kia để đổi lấy tiền điện tử. Tuy nhiên, họ không trực tiếp trao đổi tiền và cổ phiếu với nhau mà thay vào đó thực hiện tất toán thông qua một bên thanh toán bù trừ trung tâm. Vì vậy, một khi giao dịch giữa bên A và bên B được thống nhất, trên thực tế cả A và B đều tất toán với C, tức bên thanh toán bù trừ trung tâm.

C, hay đối tác bù trừ trung tâm (central clearing counterparty - CCP), đóng vai trò là đối tác giao dịch pháp lý đối với từng bên. Chẳng hạn, khi A mua cổ phiếu từ B, A sẽ chuyển tiền mặt hoặc vốn cho C56, còn B sẽ chuyển cổ phiếu cho C57. Khi C đã nhận đủ số tiền và số cổ phiếu tương ứng từ mỗi bên, C sẽ phân bổ lại tiền và cổ phiếu đó cho đúng đối tượng, tức là giao cổ phiếu cho A và giao tiền cho B. Cơ chế này loại bỏ rủi ro tín dụng (credit risk) giữa A và B: A và B không còn chịu rủi ro tín dụng đối với nhau nữa; thay vào đó, cả hai cùng chịu rủi ro tín dụng với C — bên mà cả hai đều tin tưởng cho mục đích này, ít nhất là tin tưởng hơn so với việc tin lẫn nhau.

Ngân hàng thanh toán bù trừ (Clearing Banks)

Quay trở lại với hoạt động thanh toán, ở một số quốc gia chỉ có một số ngân hàng nhất định mới được phép mở tài khoản tại ngân hàng trung ương. Những ngân hàng này được gọi là “ngân hàng thanh toán bù trừ”, bởi vì như chúng ta đã thấy ở trên, họ có thể thực hiện bù trừ các khoản thanh toán thông qua ngân hàng trung ương. Các ngân hàng nhỏ hơn, hoặc các ngân hàng nước ngoài có hiện diện tại địa phương nhưng không thể tiếp cận ngân hàng trung ương, buộc phải mở tài khoản tại một ngân hàng thanh toán bù trừ để thay thế. Nhờ vị thế đặc quyền này, các ngân hàng thanh toán bù trừ có thể thu phí dịch vụ.

Nhờ đó, hình thành nên một cấu trúc kim tự tháp — một hệ thống phân tầng các mối quan hệ — với ngân hàng trung ương nằm ở đỉnh, các ngân hàng thanh toán bù trừ nằm ở tầng ngay bên dưới, và cuối cùng là các ngân hàng nhỏ hơn, hay các tổ chức không tham gia bù trừ trực tiếp (non-clearer), vốn không có tài khoản tại ngân hàng trung ương. Họ sử dụng ngân hàng thanh toán bù trừ để thực hiện thanh toán theo cách tương tự như cách ngân hàng thanh toán bù trừ sử dụng ngân hàng trung ương, vì biết rằng ngân hàng thanh toán bù trừ có thể huy động ngân hàng trung ương để bù trừ các khoản thanh toán của chính mình khi cần thiết.

![](image/BBB_Diagram13.png)

Hệ thống phân tầng của các ngân hàng.

Mỗi khu vực tài phán (jurisdiction) lại vận hành theo một cách khác nhau. Chẳng hạn, hệ thống RTGS của Vương quốc Anh, được biết đến với tên gọi CHAPS, có mức độ phân tầng rất cao. Chỉ một số ít ngân hàng58 có tài khoản tại ngân hàng trung ương của Anh là Bank of England; trong khi tại Hồng Kông, tất cả các ngân hàng được cấp phép hoạt động trong khu vực tài phán này đều bắt buộc phải có tài khoản tại ngân hàng trung ương của mình là Hong Kong Monetary Authority59.

Mặc dù một hệ thống sổ sách tập trung do ngân hàng trung ương vận hành hiệu quả hơn nhiều so với việc từng ngân hàng phải duy trì hàng loạt tài khoản (hay các “tài khoản Nostro” — *nostro*) với mọi ngân hàng khác, hệ thống này chỉ hoạt động trong phạm vi một khu vực tài phán và với một loại tiền tệ duy nhất. Vì thế, tuy hầu hết các khu vực tài phán phát triển về kinh tế đều có một hệ thống RTGS hoặc DNS bù trừ tập trung để thanh toán các giao dịch liên ngân hàng trong nước bằng đồng nội tệ tương ứng, nhưng trên thực tế không hề có một “ngân hàng trung ương của thế giới”60 nào cả — kể cả World Bank, dù cái tên của tổ chức này nghe thật hoành tráng và đầy tham vọng.

Thanh toán quốc tế

Chúng ta hiểu thế nào là thanh toán quốc tế? Thực ra có hai loại hình chính.

Thứ nhất là việc thanh toán một loại tiền tệ duy nhất xuyên biên giới. Người nhận sẽ nhận được đúng đơn vị tiền tệ mà người gửi đã gửi đi. Ví dụ, ai đó gửi USD qua biên giới và người kia nhận được USD. Điều này có nghĩa là đồng USD đó hoặc đang rời khỏi vùng nội tệ (domestic currency zone) của nó (trong trường hợp này là Hoa Kỳ), hoặc đang quay trở lại vùng nội tệ của nó, hoặc đang luân chuyển giữa hai quốc gia nằm ngoài vùng nội tệ của nó (ví dụ: giữa Vương quốc Anh và Singapore).

Thứ hai là việc chuyển giao giá trị xuyên biên giới có kèm theo quy đổi ngoại hối (foreign exchange), trong đó người gửi và người nhận sử dụng các loại tiền tệ khác nhau. Chẳng hạn, người gửi bị trừ GBP từ tài khoản GBP của cô ấy tại Vương quốc Anh và người nhận được cộng SGD vào tài khoản SGD của cô ấy tại Singapore.

Bằng cách tìm hiểu riêng từng khái niệm này, chúng ta sẽ thấy rằng nhìn chung, tiền không hề rời khỏi vùng nội tệ của nó.

Như chúng ta đã thấy, không có ngân hàng trung ương nào của thế giới để thực hiện bù trừ cho các khoản thanh toán thương mại quốc tế, vì vậy chúng ta buộc phải quay lại dựa vào các hệ thống ngân hàng đại lý kém hiệu quả hơn, nơi các ngân hàng phải mở và duy trì tài khoản tại lẫn nhau.

Chuyển khoản một loại tiền tệ xuyên biên giới

Bạn đã bao giờ tự hỏi làm thế nào ngân hàng của bạn có thể cung cấp cho bạn một tài khoản vãng lai (current account) bằng đồng tiền của một khu vực tài phán nơi ngân hàng đó thậm chí không có giấy phép hoạt động ngân hàng chưa? Họ làm điều đó bằng cách nào? Làm sao họ có thể nhận và thực hiện các khoản thanh toán?

Câu trả lời, hẳn đến giờ bạn cũng đã đoán ra, là ngân hàng đó mở một tài khoản tại một ngân hàng đại lý được cấp phép ở quốc gia phát hành đồng tiền ấy. Ví dụ, một ngân hàng tại Singapore có thể không có giấy phép ngân hàng ở Vương quốc Anh. Nếu muốn cung cấp dịch vụ giữ tiền GBP cho khách hàng của mình, ngân hàng Singapore đó sẽ duy trì một tài khoản định danh bằng GBP (một tài khoản Nostro) tại một ngân hàng lớn ở Anh — lý tưởng nhất là một ngân hàng thanh toán bù trừ — rồi sử dụng tài khoản đó làm một siêu tài khoản — được gọi là “tài khoản tổng hợp (omnibus account)” — cho toàn bộ số tiền GBP của tất cả khách hàng của mình.

![](image/basic-103.png)

Các tài khoản ngoại tệ.

Vì thế, một khách hàng của ngân hàng Singapore tên là Alice (một Alice mới) có thể đăng nhập vào trang web ngân hàng Singapore của mình và thấy rằng cô ấy có £200 trong tài khoản GBP, nhưng thực chất số tiền £200 đó đang nằm tại một ngân hàng ở Anh dưới tên của ngân hàng Singapore, cùng với toàn bộ số GBP khác mà ngân hàng Singapore đang giữ cho các khách hàng khác của họ. Alice cứ nghĩ mình đang có £200 tại ngân hàng ở Singapore, nhưng trên thực tế số tiền ấy đang nằm trong một ngân hàng ở Anh, và ngân hàng Singapore của cô chỉ hiển thị phần sở hữu của cô trong một tài khoản lớn hơn mà họ đang nắm giữ thay mặt cho tất cả các khách hàng dùng GBP.

Gửi GBP từ Vương quốc Anh sang Singapore

Vậy hãy cùng xem điều gì xảy ra khi Bob (một Bob mới), người bạn người Anh của Alice, muốn gửi £10 vào tài khoản bảng Anh của Alice tại ngân hàng Singapore của cô ấy. Hãy giả sử Bob mở tài khoản ở Anh tại một ngân hàng khác với ngân hàng mà ngân hàng Singapore của Alice đang sử dụng làm ngân hàng đại lý của mình.

![](image/basic-104.png)

![](image/basic-105.png)

Bob gửi £10 từ tài khoản GBP tại ngân hàng Anh của mình sang tài khoản GBP tại ngân hàng Singapore (SG) của Alice.
