Việc hiểu cách tiền kỹ thuật số hiện đang được sử dụng để thanh toán các khoản nợ là rất đáng giá. Trong sự nghiệp của mình, tôi đã làm việc với nhiều người có kinh nghiệm đa dạng, từ những sinh viên mới ra trường cho đến các chuyên gia kỳ cựu thắt cà vạt làm việc tại các ngân hàng và công ty tư vấn quản trị, thế nhưng tôi hiếm khi gặp được người thực sự hiểu một giao dịch thanh toán được thực hiện như thế nào, cũng như có thể diễn đạt rõ ràng cách tiền luân chuyển trong hệ thống tài chính.

Các khoản thanh toán liên ngân hàng được thực hiện như thế nào?

Các ngân hàng phải thanh toán cho nhau mọi lúc, đôi khi do khách hàng chỉ thị cho ngân hàng thực hiện khoản thanh toán thay mặt họ, đôi khi do chính ngân hàng cần trả tiền cho một ngân hàng khác từ hoạt động giao dịch hoặc cho vay của mình. Ở đây, chúng ta sẽ xem xét khoản thanh toán từ ngân hàng đến ngân hàng phát sinh khi một khách hàng muốn trả tiền cho một người khác có tài khoản tại một ngân hàng khác.

Chúng ta dễ dàng hiểu được các khoản thanh toán vật lý được thực hiện trực tiếp khi bạn trả tiền mặt để mua thứ gì đó mà không cần bên trung gian thứ ba. Hình thức này có thể được mô tả là “ngang hàng” (peer-to-peer), vì bạn chỉ đơn giản là trao tiền mặt trực tiếp cho người kia. Không có ai đứng giữa, bạn không cần phải chỉ thị hay trả phí cho bên thứ ba, và cũng không ai có thể ngăn cản giao dịch thanh toán đó. Thanh toán bằng tiền mặt cũng có khả năng chống kiểm duyệt (censorship resistance). Nếu bạn là người nhận, sau khi kiểm tra, bạn có thể tin tưởng ở mức hợp lý rằng tờ tiền giấy hoặc đồng xu đó là độc nhất (tức là không phải bản sao tiền giả); nếu không, bạn sẽ không chấp nhận chúng và giao dịch sẽ không diễn ra. Điều hiển nhiên nữa là người trả tiền chưa từng chi tiêu số tiền mặt đó trước đây (nếu đã tiêu thì họ đã không còn tiền để đưa cho bạn), và hơn thế nữa, họ không thể dùng cùng một khoản tiền mặt đó để thanh toán đồng thời cho bạn và cho một người khác (vì tiền mặt vật lý không thể tồn tại ở hai nơi cùng một lúc). Tất nhiên—mọi thứ đều hết sức trực quan.

Ngay khi bạn bước vào thế giới kỹ thuật số, mọi việc trở nên phức tạp hơn một chút. Tài sản kỹ thuật số rất dễ bị sao chép. Không giống như tiền mặt vật lý, bạn không thể đưa một tài sản kỹ thuật số (chẳng hạn như một tệp tin) cho ai đó như một khoản thanh toán tiền tệ. À, nói đúng hơn là bạn có thể đưa, nhưng họ sẽ không coi trọng giá trị của nó vì họ không thể biết liệu nó có phải là duy nhất hay không. Họ không thể chắc chắn rằng bạn sẽ xóa tệp đó sau khi đã gửi cho họ, và họ cũng không thể biết liệu bạn đã gửi, hay sẽ gửi, một bản sao của tệp đó cho một người khác53 hay không. Vấn đề này đối với tài sản kỹ thuật số được gọi là vấn đề “chi tiêu gấp đôi” (double-spending).

Wikipedia54 mô tả hành vi chi tiêu gấp đôi như sau:

…một lỗ hổng tiềm ẩn trong một hệ thống tiền kỹ thuật số, trong đó cùng một đồng tiền kỹ thuật số đơn lẻ có thể được chi tiêu nhiều hơn một lần. Điều này có thể xảy ra vì một đồng tiền kỹ thuật số bao gồm một tệp kỹ thuật số có thể bị nhân bản hoặc làm giả.

Thế giới tiền kỹ thuật số giải quyết vấn đề này bằng cách sử dụng một bên giữ sổ sách đóng vai trò là bên thứ ba độc lập; nhờ chịu sự quản lý của cơ quan chức năng, bên này có thể được tin cậy sẽ duy trì sổ sách, hồ sơ chính xác và tuân thủ những quy tắc nhất định. Chẳng hạn, bạn tin rằng PayPal không tự tạo ra đồng đô la PayPal từ hư không vì mỗi số dư trên PayPal phải được bảo chứng bằng một số dư tương đương trong ngân hàng của họ, và bạn tin rằng các cơ quan quản lý sẽ làm đúng nhiệm vụ của mình và đóng cửa PayPal nếu họ hành xử sai trái. Bạn cũng tin rằng khi bạn chỉ thị cho ngân hàng của mình thực hiện một khoản thanh toán, số tiền rời khỏi tài khoản của bạn sẽ bằng với số tiền đi vào tài khoản của người nhận (tất nhiên là sau khi đã trừ đi phí).

Vì vậy, với bất kỳ hình thức tài sản kỹ thuật số nào, bạn đều cần một bên giữ sổ sách đáng tin cậy để duy trì danh sách ai sở hữu thứ gì và ai đang chơi theo những quy tắc được hiểu rõ và đáng tin cậy. Họ thường có giấy phép từ một cơ quan có thẩm quyền nhằm tạo dựng uy tín và gia tăng sự tin tưởng của bạn rằng họ đang tiến hành hoạt động theo những tiêu chuẩn nhất định.

Bây giờ, hãy đi sâu vào tìm hiểu cách thức mà sự dịch chuyển của các bit và byte, cùng các bút toán ghi nợ và ghi có, tạo ra hiệu ứng tiền di chuyển tức thì từ người này sang người khác.

Các khoản thanh toán được thực hiện như thế nào?

Tiền kỹ thuật số di chuyển từ tài khoản ngân hàng này sang tài khoản ngân hàng khác bằng cách nào? Khi Alice muốn trả $10 cho Bob, liệu ngân hàng của Alice chỉ đơn giản trừ $10 khỏi tài khoản của cô ấy rồi bảo ngân hàng của Bob cộng $10 đó vào tài khoản của Bob hay không? Và sau đó, các ngân hàng quyết toán khoản $10 đó với nhau như thế nào?

Quá trình này có thể khá phức tạp. Hãy cùng từng bước làm rõ vấn đề bằng cách xem xét các kịch bản sau:

1. Cùng ngân hàng

2. Khác ngân hàng

3. Xuyên biên giới (cùng loại tiền tệ)

4. Ngoại hối

Cùng ngân hàng

Nếu Alice đang muốn trả $10 cho Bob và cả hai đều có tài khoản tại cùng một ngân hàng, mọi việc tương đối đơn giản. Alice chỉ thị cho ngân hàng của mình thực hiện khoản thanh toán, và ngân hàng đó sau đó điều chỉnh hồ sơ của họ bằng cách trừ $10 khỏi tài khoản của Alice và cộng $10 vào tài khoản của Bob. Trong thuật ngữ ngành ngân hàng, một số ngân hàng gọi đây là “chuyển khoản ghi sổ nội bộ” (book transfer) vì đó chỉ là việc chuyển tiền từ tài khoản này sang tài khoản khác mà không có đồng tiền nào đi vào hay đi ra khỏi ngân hàng.

Nếu bạn hình dung một ngân hàng giống như đang quản lý một bảng tính khổng lồ với danh sách chủ tài khoản ở cột thứ nhất và danh sách số dư ở một cột khác, thì ngân hàng chỉ việc trừ mười đơn vị ở hàng của Alice và cộng mười đơn vị vào hàng của Bob. Tôi gọi giao dịch chuyển khoản ghi sổ nội bộ này là giao dịch “-10/+10”. Vì bút toán kế toán này diễn ra hoàn toàn nội bộ trong phạm vi ngân hàng, chúng ta có thể nói rằng giao dịch “được quyết toán trên sổ sách của ngân hàng” hoặc “được thanh toán bù trừ bởi ngân hàng”.

![](image/basic-86.png)

Một giao dịch chuyển khoản ghi sổ nội bộ.

Điều quan trọng cần hiểu là số tiền nằm trong tài khoản của khách hàng chính là một nghĩa vụ nợ (liability) của ngân hàng: khi bạn đăng nhập vào dịch vụ ngân hàng trực tuyến và thấy $100 trong tài khoản của mình, điều này có nghĩa là ngân hàng đang nợ bạn $100 và phải chi trả cho bạn số tiền đó theo yêu cầu (thông qua giao dịch viên hoặc máy rút tiền mặt), hoặc họ phải thanh toán cho một người khác (một quán cà phê, một siêu thị, hay bạn của bạn) khi bạn chỉ thị và ủy quyền cho họ làm điều đó.

Vì vậy, trong khi dưới góc nhìn của bạn, số tiền trong tài khoản của bạn là một tài sản (asset), thì dưới góc nhìn của ngân hàng, số tiền trong tài khoản của bạn là một nghĩa vụ nợ chưa thanh toán. Do đó, giao dịch trên bảng cân đối kế toán (balance sheet) của ngân hàng (nơi ghi nhận các tài sản và nghĩa vụ nợ) trông giống như thế này hơn:

![](image/basic-87.png)

Các ngân hàng ghi nhận tài khoản của khách hàng là các nghĩa vụ nợ.

Mặc dù chúng ta không đụng đến phía tài sản của bảng cân đối kế toán đối với các giao dịch chuyển khoản giữa các khách hàng của cùng một ngân hàng, nhưng chúng ta sẽ cần đến nó ở phần sau.

Khác ngân hàng

Bây giờ hãy xem xét trường hợp Alice muốn trả $10 cho Bob, nhưng họ mở tài khoản tại các ngân hàng khác nhau, dù vẫn ở trong cùng một quốc gia và dùng cùng một loại tiền tệ. Alice chỉ thị cho ngân hàng của mình là Bank A rút $10 khỏi tài khoản của cô ấy và trả vào tài khoản của Bob tại Bank B. Trong thuật ngữ ngân hàng, Alice là người trả tiền (payer) và Bob là người thụ hưởng (beneficiary).

Do đó, Bank A giảm số dư của Alice, còn Bank B tăng số dư của Bob.

![](image/basic-88.png)

Alice trả tiền cho Bob.

Vấn đề

Trong khi các khách hàng đều hài lòng, bạn có nhận ra vấn đề dưới góc độ của các ngân hàng không?

Bank A lúc này nợ Alice ít hơn $10 so với trước đây nên ở vị thế có lợi hơn, nhưng Bank B lúc này lại nợ Bob nhiều hơn $10 nên ở vị thế bất lợi hơn. Vì vậy, đó không thể là toàn bộ câu chuyện. Bank B sẽ nổi đóa mất!

Giải pháp

Chỉ thị thanh toán này phải được cân bằng bằng một khoản chuyển tiền từ ngân hàng đến ngân hàng: Bank A cần trả cho Bank B $10 để cân đối lại các biến động trên tài khoản khách hàng và hoàn tất giao dịch thanh toán từ đầu đến cuối.

Một khoản thanh toán liên ngân hàng diễn ra như thế nào? Bank A có thể chất một xấp tiền giấy lên xe tải và chở đến Bank B. Làm như vậy sẽ khiến cả hai ngân hàng hòa sổ với nhau:

• Bank A nợ Alice ít hơn $10 nhưng trả $10 tiền giấy cho Bank B

• Bank B nợ Bob nhiều hơn $10 nhưng nhận $10 tiền giấy từ Bank A

![](image/8.png)

![](image/9.png)

Giải pháp “tiền giấy trên xe tải”.

Nhưng ở hầu hết các quốc gia, khi các ngân hàng muốn chuyển tiền cho nhau, họ không chất từng bó tiền giấy lên xe tải—họ thanh toán cho nhau bằng phương thức kỹ thuật số.

Các giải pháp kỹ thuật số

Có hai cách chính để một ngân hàng thanh toán kỹ thuật số cho một ngân hàng khác: sử dụng các tài khoản ngân hàng đại lý (correspondent bank); hoặc sử dụng hệ thống thanh toán của ngân hàng trung ương (central bank).

Tài khoản ngân hàng đại lý

Nếu bạn thành lập một doanh nghiệp mới, việc đầu tiên bạn muốn làm là mở một tài khoản ngân hàng để có thể nhận và thực hiện các khoản thanh toán.

Các ngân hàng cũng không khác gì. Nếu bạn thành lập một ngân hàng mới, bạn vẫn cần các tài khoản ngân hàng để tham gia vào hệ thống thanh toán kỹ thuật số.

Tài khoản ngân hàng đại lý là thuật ngữ chuyên ngành chỉ các tài khoản ngân hàng mà các ngân hàng mở tại những ngân hàng khác. Chúng còn được gọi là tài khoản “nostro” (nostro trong tiếng Latin có nghĩa là “của chúng tôi”, tức “tài khoản của chúng tôi”). Nghiệp vụ ngân hàng đại lý mô tả các hoạt động liên quan đến việc sử dụng những tài khoản này.

Trên bảng cân đối kế toán của ngân hàng mới thành lập của bạn, các khoản tiền gửi mà bạn nắm giữ trong các tài khoản Nostro của mình sẽ xuất hiện dưới dạng tài sản, tương tự như cách bạn (với tư cách là một cá nhân) coi các khoản tiền gửi bạn nắm giữ tại ngân hàng của mình là tài sản của bạn. Ngân hàng nơi bạn mở tài khoản—tức ngân hàng đại lý của bạn—lại thể hiện số tiền đó là nghĩa vụ nợ của họ, tương tự như cách ngân hàng bán lẻ của chính bạn coi các khoản tiền gửi cá nhân của bạn là nghĩa vụ nợ của họ.

![](image/10.png)

Nghiệp vụ ngân hàng đại lý đơn giản là việc các ngân hàng mở và nắm giữ tài khoản tại nhau.

Nếu bạn tìm kiếm trên Google tên ngân hàng của mình kèm cụm từ “correspondent banks”, bạn có thể tìm thấy danh sách các tài khoản nơi họ nắm giữ ngoại tệ của mình. Dưới đây là một ví dụ từ Commonwealth Bank of Australia (CBA)55:

![](image/Image10313.jpg)

Bạn có thể thấy rằng CBA đã mở một tài khoản đô la Mỹ tại Bank of New York Mellon và một tài khoản Euro tại Societe Generale. Các mã SWIFT là mã định danh cho những ngân hàng cụ thể đó.

Vậy, hãy quay lại ví dụ của chúng ta. Nếu Bank A có một tài khoản tại Bank B, nó có thể chỉ thị cho Bank B chuyển $10 từ tài khoản của mình sang tài khoản của Bob:

![](image/11.png)

![](image/12.png)

Bank A thanh toán từ tài khoản Nostro của mình.

Theo cách này, sổ sách của hai ngân hàng được cân bằng gọn gàng:

• Bank A nợ Alice ít hơn $10 nhưng có ít hơn $10 trong tài khoản của mình mở tại Bank B

• Bank B nợ Bob nhiều hơn $10 nhưng nợ Bank A ít hơn $10

Vấn đề với các tài khoản ngân hàng đại lý

Mặc dù các tài khoản ngân hàng đại lý cho phép dòng thanh toán lưu thông, chúng cũng có thể gây ra những khó khăn cho chính các ngân hàng. Hãy tưởng tượng bạn đang điều hành một ngân hàng và phải duy trì tài khoản tại từng ngân hàng khác mà khách hàng của bạn có thể muốn chuyển tiền tới. Bạn sẽ phải mở tài khoản tại mọi ngân hàng trên thế giới, chỉ để phòng trường hợp bạn có một khách hàng muốn chuyển tiền cho ai đó có tài khoản tại ngân hàng đó. Đây sẽ là một cơn ác mộng về mặt vận hành.
