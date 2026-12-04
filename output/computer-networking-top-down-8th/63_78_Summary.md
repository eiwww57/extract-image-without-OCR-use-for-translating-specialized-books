Phần còn lại của Mục 7.7 về TCP trên liên kết vô tuyến ở đây buộc phải ngắn gọn. Các khảo sát chuyên sâu về thách thức và giải pháp TCP trong mạng vô tuyến có thể tìm trong [Hanabali 2005; Leung 2006]. Chúng tôi khuyến khích bạn tra cứu các tài liệu tham khảo để biết chi tiết về lĩnh vực nghiên cứu đang tiếp diễn này. Sau khi đã xem xét các giao thức tầng chuyển giao, hãy cùng xem xét ảnh hưởng của vô tuyến và tính di động lên các giao thức tầng ứng dụng. Vì phổ vô tuyến được chia sẻ, các ứng dụng vận hành trên liên kết vô tuyến — đặc biệt trên liên kết mạng tế bào — phải coi băng thông (bandwidth) là tài nguyên khan hiếm. Ví dụ, máy chủ Web phục vụ nội dung cho trình duyệt Web chạy trên smartphone 4G có lẽ không thể cung cấp cùng nội dung giàu hình ảnh như khi phục vụ trình duyệt qua kết nối dây. Dù liên kết vô tuyến gây thách thức ở tầng ứng dụng, tính di động mà chúng cho phép cũng mở ra tập phong phú các ứng dụng nhận biết vị trí và ngữ cảnh [Baldauf 2007]. Nói rộng hơn, mạng vô tuyến và di động sẽ tiếp tục đóng vai trò then chốt trong việc hiện thực các môi trường điện toán ubiquity trong tương lai [Weiser 1991]. Có thể nói ta mới chỉ thấy chóp nút tải băng chuyền khi nói đến ảnh hưởng của mạng vô tuyến và di động lên ứng dụng mạng và giao thức của chúng!

# 7.8 Tóm tắt

Mạng vô tuyến và di động trước hết đã cách mạng hóa viễn thông và giờ cũng đang tác động ngày càng sâu sắc tới thế giới mạng máy tính. Với khả năng truy cập bất cứ lúc nào, bất cứ nơi đâu, không bị ràng buộc dây vào hạ tầng mạng toàn cầu, chúng không chỉ khiến truy cập mạng ubiquity hơn mà còn cho phép một tập dịch vụ phụ thuộc vị trí đầy hứng khởi. Trước tầm quan trọng ngày càng lớn của mạng vô tuyến và di động, chương này tập trung vào nguyên lý, công nghệ liên kết phổ biến và kiến trúc mạng hỗ trợ truyền thông vô tuyến và di động. Chúng ta bắt đầu chương bằng giới thiệu mạng vô tuyến và di động, phân biệt rõ thách thức do bản chất vô tuyến của liên kết truyền thông trong các mạng như vậy, và do tính di động mà các liên kết vô tuyến đó cho phép. Điều này giúp ta tách, nhận diện và nắm vững các khái niệm then chốt trong từng lĩnh vực. Trước hết ta tập trung vào truyền thông vô tuyến, xem xét đặc tính liên kết vô tuyến ở Mục 7.2. Ở Mục 7.3 và 7.4, ta khảo sát khía cạnh tầng liên kết của chuẩn LAN vô tuyến IEEE 802.11 (WiFi), Bluetooth và mạng tế bào 4G/5G. Sau đó ta chuyển sang vấn đề tính di động. Ở Mục 7.5, ta nhận diện nhiều dạng tính di động, với các điểm dọc phổ này đặt ra thách thức khác nhau và chấp nhận giải pháp khác nhau. Ta xem xét bài toán định vị và định tuyến tới người dùng di động, cũng như cách tiếp cận chuyển giao (handover) người dùng di động khi họ di chuyển động từ điểm gắn kết này sang điểm gắn kết khác trên mạng. Ta xem các vấn đề này được xử lý thế nào trong mạng 4G/5G và trong chuẩn Mobile IP. Cuối cùng, ta xem xét ảnh hưởng của liên kết vô tuyến và tính di động lên giao thức tầng chuyển giao và ứng dụng mạng ở Mục 7.7. Dù ta đã dành cả một chương nghiên cứu mạng vô tuyến và di động, cần cả cuốn sách (hoặc hơn) mới có thể khám phá đầy đủ lĩnh vực hấp dẫn và mở rộng nhanh này. Chúng tôi khuyến khích bạn đi sâu hơn bằng cách tham khảo nhiều tài liệu trong chương.

## Bài tập về nhà và câu hỏi

### Câu hỏi ôn tập Chương 7

#### Mục 7.1

**R1.** Một mạng vô tuyến “hoạt động ở chế độ hạ tầng” (infrastructure mode) nghĩa là gì? Nếu mạng không ở chế độ hạ tầng, nó hoạt động ở chế độ nào, và khác biệt giữa chế độ đó với chế độ hạ tầng là gì?

**R2.** Bốn loại mạng vô tuyến được nhận diện trong phân loại ở Mục 7.1 là gì? Bạn đã dùng loại nào trong số đó?

#### Mục 7.2

**R3.** Khác biệt giữa các loại suy hao kênh vô tuyến sau là gì: suy hao đường truyền (path loss), lan truyền đa đường (multipath propagation), nhiễu từ nguồn khác?

**R4.** Khi nút di động ngày càng xa trạm gốc, hai hành động mà trạm gốc có thể thực hiện để đảm bảo xác suất mất khung truyền không tăng là gì?

#### Mục 7.3

**R5.** Mô tả vai trò khung beacon trong 802.11.

**R6.** Đúng hay sai: Trước khi trạm 802.11 truyền khung dữ liệu, nó phải gửi khung RTS và nhận khung CTS tương ứng.

**R7.** Vì sao dùng xác nhận (acknowledgment) trong 802.11 nhưng không dùng trong Ethernet dây?

**R8.** Đúng hay sai: Ethernet và 802.11 dùng cùng cấu trúc khung.

**R9.** Mô tả ngưỡng RTS hoạt động thế nào.

**R10.** Giả sử khung RTS và CTS của IEEE 802.11 dài bằng khung DATA và ACK tiêu chuẩn. Có lợi thế nào khi dùng khung CTS và RTS không? Vì sao có hoặc vì sao không?

**R11.** Mục 7.3.4 bàn tính di động 802.11, khi trạm vô tuyến di chuyển từ BSS này sang BSS khác trong cùng mạng con. Khi các AP được nối bằng Switch, một AP có thể cần gửi khung với địa chỉ MAC giả mạo (spoofed) để Switch chuyển tiếp khung đúng. Vì sao?

#### Mục 7.4

**R12.** Khác biệt giữa thiết bị master trong mạng Bluetooth và trạm gốc trong mạng 802.11 là gì?

**R13.** Vai trò trạm gốc trong kiến trúc mạng tế bào 4G/5G là gì? Nó giao tiếp trực tiếp với thành phần mạng 4G/5G nào khác (thiết bị di động, MME, HSS, Serving Gateway Router, PDN Gateway Router) trên mặt phẳng điều khiển? Trên mặt phẳng dữ liệu?

**R14.** International Mobile Subscriber Identity (IMSI) là gì?

**R15.** Vai trò Home Subscriber Service (HSS) trong kiến trúc mạng tế bào 4G/5G là gì? Nó giao tiếp trực tiếp với thành phần mạng 4G/5G nào khác (thiết bị di động, trạm gốc, MME, Serving Gateway Router, PDN Gateway Router) trên mặt phẳng điều khiển? Trên mặt phẳng dữ liệu?

**R16.** Vai trò Mobility Management Entity (MME) trong kiến trúc mạng tế bào 4G/5G là gì? Nó giao tiếp trực tiếp với thành phần mạng 4G/5G nào khác (thiết bị di động, trạm gốc, HSS, Serving Gateway Router, PDN Gateway Router) trên mặt phẳng điều khiển? Trên mặt phẳng dữ liệu?

**R17.** Mô tả mục đích của hai đường hầm trên mặt phẳng dữ liệu trong kiến trúc mạng tế bào 4G/5G. Khi thiết bị di động gắn vào mạng nhà của chính nó, mỗi đầu của mỗi đường hầm kết thúc tại thành phần mạng 4G/5G nào (thiết bị di động, trạm gốc, HSS, MME, Serving Gateway Router, PDN Gateway Router)?

**R18.** Ba lớp con (sublayer) trong tầng liên kết ở ngăn xếp giao thức LTE là gì? Mô tả ngắn chức năng của chúng.

**R19.** Mạng truy nhập vô tuyến LTE dùng FDMA, TDMA, hay cả hai? Giải thích.

**R20.** Mô tả hai chế độ ngủ có thể của thiết bị di động 4G/5G. Trong mỗi chế độ ngủ này, thiết bị di động có còn liên kết với cùng trạm gốc giữa lúc vào giấc ngủ và lúc thức dậy rồi gửi/nhận datagram mới đầu tiên không?

**R21.** “Mạng visited” (visited network) và “mạng nhà” (home network) trong kiến trúc mạng tế bào 4G/5G nghĩa là gì?

**R22.** Liệt kê ba khác biệt quan trọng giữa mạng tế bào 4G và 5G.

#### Mục 7.5

**R23.** Thiết bị di động được nói là “đang chuyển vùng” (roaming) nghĩa là gì?

**R24.** “Chuyển giao” (handover) thiết bị mạng nghĩa là gì?

**R25.** Khác biệt giữa định tuyến trực tiếp và định tuyến gián tiếp datagram tới/từ host di động đang chuyển vùng là gì?

**R26.** “Định tuyến tam giác” (triangle routing) nghĩa là gì?

#### Mục 7.6

**R27.** Mô tả điểm giống và khác trong cấu hình đường hầm khi thiết bị di động cư trú trên mạng nhà, so với khi đang chuyển vùng trên mạng visited.

**R28.** Khi thiết bị di động được chuyển giao từ trạm gốc này sang trạm gốc khác trong mạng 4G/5G, thành phần mạng nào quyết định khởi tạo chuyển giao đó? Thành phần nào chọn trạm gốc đích mà thiết bị di động sẽ được chuyển giao tới?

**R29.** Mô tả cách và thời điểm đường chuyển tiếp của datagram vào mạng visited và đích tới thiết bị di động thay đổi trước, trong và sau chuyển giao.

**R30.** Xét các thành phần sau của kiến trúc Mobile IP: mạng nhà, mạng ngoài (foreign network), địa chỉ IP vĩnh viễn, home agent, foreign agent, chuyển tiếp mặt phẳng dữ liệu, Điểm truy cập (Access Point, AP) và WLAN ở biên mạng. Thành phần tương đương gần nhất trong kiến trúc mạng tế bào 4G/5G là gì?

#### Mục 7.7

**R31.** Ba hướng tiếp cận có thể dùng để tránh một liên kết vô tuyến đơn lẻ làm suy giảm hiệu năng kết nối TCP end-to-end tầng chuyển giao là gì?

### Bài tập

**P1.** Xét ví dụ CDMA một bên gửi ở Hình 7.5. Đầu ra của bên gửi (với 2 bit dữ liệu như hình) sẽ là gì nếu mã CDMA của bên gửi là (1, -1, 1, -1, 1, 1, 1, -1)?

**P2.** Xét bên gửi 2 trong Hình 7.6. Đầu ra của bên gửi lên kênh (trước khi cộng với tín hiệu từ bên gửi 1), \(Z_{2}^{i,m}\), là gì?

**P3.** Giả sử bên nhận trong Hình 7.6 muốn nhận dữ liệu bên gửi 2 đang truyền. Chứng minh (bằng tính toán) rằng bên nhận thực sự có thể khôi phục dữ liệu bên gửi 2 từ tín hiệu kênh tổng hợp bằng mã của bên gửi 2.

**P4.** Với ví dụ hai bên gửi, hai bên nhận, cho ví dụ hai mã CDMA chứa giá trị 1 và -1 sao cho hai bên nhận không thể trích bit truyền gốc từ hai bên gửi CDMA.

**P5.** Giả sử có hai ISP cung cấp truy cập WiFi trong một quán cà phê cụ thể, mỗi ISP vận hành AP riêng và có khối địa chỉ IP riêng.

a. Giả sử thêm rằng do nhầm lẫn, mỗi ISP cấu hình AP của mình hoạt động trên kênh 11. Giao thức 802.11 có hoàn toàn sụp đổ trong tình huống này không? Thảo luận điều gì xảy ra khi hai trạm, mỗi trạm liên kết với ISP khác, cố truyền đồng thời.

b. Giả sử một AP hoạt động trên kênh 1 và AP kia trên kênh 11. Câu trả lời của bạn thay đổi thế nào?

**P6.** Ở bước 4 của giao thức CSMA/CA, trạm truyền khung thành công bắt đầu giao thức CSMA/CA cho khung thứ hai ở bước 2, thay vì bước 1. Lý do mà nhà thiết kế CSMA/CA có thể đã nghĩ khi để trạm như vậy không truyền ngay khung thứ hai (nếu kênh được cảm nhận rảnh) là gì?

**P7.** Giả sử trạm 802.11b được cấu hình luôn giữ kênh bằng chuỗi RTS/CTS. Giả sử trạm này đột ngột muốn truyền 1.500 byte dữ liệu, và mọi trạm khác đang rảnh. Tính thời gian cần để truyền khung và nhận xác nhận theo hàm SIFS và DIFS, bỏ qua độ trễ lan truyền và giả sử không lỗi bit.

**P8.** Xét kịch bản Hình 7.31, có bốn nút vô tuyến A, B, C và D. Vùng phủ sóng vô tuyến của bốn nút được thể hiện bằng các elip tô bóng; mọi nút dùng chung tần số. Khi A truyền, chỉ B nghe/nhận được; khi B truyền, cả A và C nghe/nhận từ B; khi C truyền, cả B và D nghe/nhận từ C; khi D truyền, chỉ C nghe/nhận từ D. Giả sử mỗi nút có nguồn vô hạn thông điệp muốn gửi tới mọi nút khác. Nếu đích không phải láng giềng trực tiếp, thông điệp phải được chuyển tiếp. Ví dụ, nếu A muốn gửi tới D, thông điệp từ A phải gửi trước tới B, B gửi tới C, C gửi tới D. Thời gian được chia slot; thời gian truyền một thông điệp chính xác một time slot, như trong slotted Aloha. Trong một slot, nút có thể: (i) gửi thông điệp, (ii) nhận thông điệp (nếu đúng một thông điệp được gửi tới nó), (iii) im lặng. Như thường lệ, nếu nút nghe hai truyền đồng thời trở lên, xảy ra va chạm và không thông điệp nào nhận thành công. Có thể giả sử không lỗi ở mức bit, nên nếu đúng một thông điệp được gửi, nó sẽ được các nút trong bán kính truyền của bên gửi nhận đúng.

![Hình 7.31](images/fig_7_31.png)

*Hình 7.31 ♦ Kịch bản cho bài P8: A | B | C | D*

a. Giả sử bộ điều khiển toàn tri (biết trạng thái mọi nút trong mạng) có thể ra lệnh mỗi nút làm điều nó muốn: gửi, nhận hoặc im lặng. Với bộ điều khiển toàn tri này, tốc độ tối đa chuyển thông điệp dữ liệu từ C tới A là bao nhiêu, giả sử không có thông điệp khác giữa cặp nguồn/đích nào khác?

b. Giả sử A gửi thông điệp tới B, và D gửi thông điệp tới C. Tốc độ kết hợp tối đa mà thông điệp dữ liệu chảy từ A tới B và từ D tới C là bao nhiêu?

c. Giả sử A gửi thông điệp tới B, và C gửi thông điệp tới D. Tốc độ kết hợp tối đa mà thông điệp dữ liệu chảy từ A tới B và từ C tới D là bao nhiêu?

d. Giả sử liên kết vô tuyến được thay bằng liên kết dây. Lặp lại (a) đến (c) trong kịch bản dây này.

e. Giả sử ta lại ở kịch bản vô tuyến, và với mỗi thông điệp dữ liệu gửi từ nguồn tới đích, đích sẽ gửi thông điệp ACK về nguồn (như trong TCP). Giả sử mỗi thông điệp ACK chiếm một slot. Lặp lại (a)–(c) cho kịch bản này.

**P9.** Mô tả định dạng khung Bluetooth. Bạn sẽ cần đọc ngoài giáo trình để tìm thông tin này. Có điều gì trong định dạng khung vốn giới hạn số nút hoạt động trong mạng tối đa tám nút hoạt động không? Giải thích.

**P10.** Xét kịch bản LTE lý tưởng hóa sau. Kênh xuôi (xem Hình 7.22) được chia slot theo thời gian, trên \(F\) tần số. Có bốn nút A, B, C và D, trạm gốc có thể tới với tốc độ 10 Mbps, 5 Mbps, 2,5 Mbps và 1 Mbps trên kênh xuôi. Các tốc độ này giả sử trạm gốc dùng mọi time slot trên mọi tần số \(F\) để gửi chỉ tới một trạm. Trạm gốc có lượng dữ liệu vô hạn gửi tới mỗi nút, và có thể gửi tới bất kỳ nút nào trong bốn nút bằng bất kỳ tần số \(F\) nào trong bất kỳ time slot nào của sub-frame xuôi.

a. Tốc độ tối đa trạm gốc có thể gửi tới các nút là bao nhiêu, giả sử mỗi time slot có thể chọn bất kỳ nút nào? Giải pháp của bạn có công bằng không? Giải thích và định nghĩa “công bằng” theo nghĩa bạn dùng.

b. Nếu có yêu cầu công bằng mỗi nút phải nhận lượng dữ liệu bằng nhau trong mỗi khoảng một giây, tốc độ truyền trung bình của trạm gốc (tới mọi nút) trong sub-frame xuôi là bao nhiêu? Giải thích cách bạn có được đáp số.

c. Giả sử tiêu chí công bằng là bất kỳ nút nào có thể nhận nhiều nhất gấp đôi nút khác trong sub-frame. Tốc độ truyền trung bình của trạm gốc (tới mọi nút) trong sub-frame là bao nhiêu? Giải thích cách bạn có được đáp số.

**P11.** Ở Mục 7.5, một giải pháp đề xuất cho phép người dùng di động giữ địa chỉ IP khi di chuyển giữa các mạng ngoài là để mạng ngoài quảng bá tuyến rất cụ thể tới người dùng di động và dùng hạ tầng định tuyến hiện có để lan truyền thông tin này khắp mạng. Ta đã nhận diện khả năng mở rộng là một mối lo. Giả sử khi người dùng di động chuyển từ mạng này sang mạng khác, mạng ngoài mới quảng bá tuyến cụ thể tới người dùng di đó, và mạng ngoài cũ rút tuyến của nó. Xét cách thông tin định tuyến lan truyền trong thuật toán distance-vector (đặc biệt với định tuyến liên miền giữa các mạng trải toàn cầu).

a. Các Router khác có thể định tuyến datagram ngay tới mạng ngoài mới ngay khi mạng ngoài bắt đầu quảng bá tuyến không?

b. Có thể các Router khác nhau tin rằng mạng ngoài khác nhau chứa người dùng di động không?

c. Thảo luận thang thời gian mà các Router khác trong mạng cuối cùng học được đường tới người dùng di động.

**P12.** Trong mạng 4G/5G, chuyển giao (handoff) sẽ ảnh hưởng thế nào tới độ trễ end-to-end của datagram giữa nguồn và đích?

**P13.** Xét thiết bị di động bật nguồn và gắn vào mạng LTE visited A, và giả sử đang dùng định tuyến gián tiếp tới thiết bị di động từ mạng nhà H của nó. Sau đó, khi đang chuyển vùng, thiết bị ra ngoài vùng phủ của visited A và vào vùng phủ của mạng LTE visited B. Bạn sẽ thiết kế quy trình chuyển giao từ trạm gốc BS.A trong visited A sang trạm gốc BS.B trong visited B. Phác thảo chuỗi bước cần thực hiện, chỉ rõ thành phần mạng liên quan (và mạng chúng thuộc về), để hoàn tất chuyển giao này. Giả sử sau chuyển giao, đường hầm từ mạng nhà tới mạng visited sẽ kết thúc tại mạng visited B.

**P14.** Xét lại kịch bản Bài P13, nhưng giả sử đường hầm từ mạng nhà H tới visited A sẽ tiếp tục được dùng. Tức visited A sẽ đóng vai trò điểm neo (anchor) sau chuyển giao. (Ngoài lề: đây thực ra là quy trình dùng để định tuyến cuộc gọi thoại chuyển mạch tới điện thoại di động chuyển vùng trong mạng GSM 2G.) Trong trường hợp này, cần xây thêm đường hầm để tới thiết bị di động đang cư trú tại visited B. Một lần nữa, phác thảo chuỗi bước cần thực hiện, chỉ rõ thành phần mạng liên quan (và mạng chúng thuộc về), để hoàn tất chuyển giao này. Một lợi thế và một bất lợi của cách này so với giải pháp Bài P13 của bạn là gì?

## Bài lab Wireshark: WiFi

Trên trang Web của giáo trình, www.pearsonhighered.com/cs-resources, cũng được mirror trên trang giảng viên http://gaia.cs.umass.edu/kurose_ross, bạn sẽ tìm bài lab Wireshark cho chương này bắt và nghiên cứu các khung 802.11 trao đổi giữa laptop vô tuyến và điểm truy cập.

## Phỏng vấn Deborah Estrin

Deborah Estrin là Giáo sư Khoa học Máy tính và Phó Hiệu trưởng phụ trách Tác động (Impact) tại Cornell Tech ở Thành phố New York, đồng thời Giáo sư Y tế Công cộng tại Weill Cornell Medical College. Bà nhận bằng Tiến sĩ (1985) Khoa học Máy tính từ M.I.T. và bằng Cử nhân (1980) từ UC Berkeley. Nghiên cứu sớm của Estrin tập trung thiết kế giao thức mạng, gồm định tuyến multicast và liên miền. Năm 2002 Estrin thành lập Trung tâm Khoa học và Công nghệ do NSF tài trợ tại UCLA, Center for Embedded Networked Sensing (CENS http://cens.ucla.edu/). CENS mở ra các hướng nghiên cứu hệ thống máy tính đa ngành mới từ mạng cảm biến giám sát môi trường, tới cảm biến tham gia (participatory sensing) và y tế di động (mobile health). Như mô tả trong bài nói TEDMED 2013, bà khám phá cách cá nhân có thể hưởng lợi từ các sản phẩm phụ dữ liệu ubiquity của tương tác số và IoT cho quản lý sức khỏe và cuộc sống. Giáo sư Estrin là thành viên được bầu của Viện Hàn lâm Nghệ thuật và Khoa học Hoa Kỳ (2007), Viện Hàn lâm Kỹ thuật Quốc gia (2009) và Viện Hàn lâm Y học Quốc gia (2019). Bà là Fellow IEEE, ACM và AAAS. Bà được chọn là Diễn giả Athena đầu tiên của ACM-W (2006), nhận Giải Women of Vision về Đổi mới của Viện Anita Borg (2007), được đưa vào đại sảnh danh vọng WITI (2008), nhận bằng tiến sĩ danh dự từ EPFL (2008) và Đại học Uppsala (2011), và được chọn là MacArthur Fellow (2018).

**Bạn mô tả vài dự án thú vị nhất bạn đã làm trong sự nghiệp? Thách thức lớn nhất là gì?**

Vào giữa những năm 90 tại USC và ISI, tôi may mắn được làm việc với Steve Deering, Mark Handley và Van Jacobson trong thiết kế giao thức định tuyến multicast (đặc biệt là PIM). Tôi cố gắng mang nhiều bài học thiết kế kiến trúc từ multicast sang thiết kế mảng giám sát sinh thái (ecological monitoring arrays), nơi lần đầu tôi thực sự bắt đầu coi trọng ứng dụng và nghiên cứu đa ngành. Nhu cầu đổi mới chung cả không gian xã hội lẫn công nghệ là điều khiến tôi quan tâm nhiều đến lĩnh vực nghiên cứu mới nhất, y tế di động. Thách thức trong định tuyến multicast, cảm biến môi trường và y tế di động đa dạng như lĩnh vực bài toán, nhưng điểm chung là cần giữ tâm mở xem ta đã định nghĩa bài toán đúng chưa khi ta lặp giữa thiết kế và triển khai, nguyên mẫu và thí điểm. Không bài toán nào trong số này có thể giải chỉ bằng phân tích, mô phỏng hay thậm chí thí nghiệm phòng thí nghiệm kiểu xây dựng. Chúng thách thức khả năng giữ kiến trúc sạch trước bài toán và bối cảnh phức tạp, và đòi hỏi hợp tác rộng rãi.

**Bạn thấy những thay đổi và đổi mới nào sẽ diễn ra với mạng vô tuyến và tính di động trong tương lai?**

Trong ấn bản trước của cuộc phỏng vấn này tôi nói không tin nhiều vào dự đoán tương lai, nhưng tôi đã suy đoán ta có thể thấy kết thúc điện thoại tính năng (feature phone) — không lập trình được và chỉ dùng thoại và nhắn tin — khi smartphone ngày càng mạnh và trở thành điểm truy cập Internet chính của nhiều người; và giờ vài năm sau điều đó rõ ràng đã xảy ra. Tôi cũng dự đoán ta sẽ thấy SIM nhúng tiếp tục lan rộng, để đủ loại thiết bị có thể giao tiếp qua mạng tế bào ở tốc độ dữ liệu thấp. Dù điều đó đã xảy ra, ta thấy nhiều thiết bị và “Internet vạn vật” (Internet of Things) dùng WiFi nhúng và các dạng kết nối công suất thấp, tầm ngắn hơn tới hub cục bộ. Khi đó tôi chưa lường trước thị trường wearable tiêu dùng lớn hay tác nhân giọng nói tương tác như Siri và Alexa. Đến khi ấn bản tiếp theo xuất bản, tôi kỳ vọng ứng dụng cá nhân sẽ lan rộng, tận dụng dữ liệu từ IoT và dấu vết số khác.

**Bạn thấy tương lai của mạng và Internet thế nào?**

Một lần nữa tôi thấy hữu ích khi nhìn cả quá khứ lẫn tương lai. Trước đây tôi nhận xét các nỗ lực named data và mạng định nghĩa bằng phần mềm (software-defined networking) sẽ nổi lên để tạo hạ tầng dễ quản lý, tiến hóa và phong phú hơn, và nói chung đại diện cho việc đưa vai trò kiến trúc lên cao hơn trong ngăn xếp. Ở thuở đầu Internet, kiến trúc nằm ở tầng 4 trở xuống, với ứng dụng silo hơn, đơn khối, ngồi trên. Giờ dữ liệu và phân tích chi phối tầng chuyển giao. Việc áp dụng SDN (tôi rất vui khi thấy được đưa vào ấn bản thứ 7 của sách này) đã vượt xa những gì tôi từng lường. Dù vậy, thách thức mới nổi từ cao hơn trong ngăn xếp. Hệ thống và dịch vụ dựa trên học máy (Machine Learning) ưu tiên quy mô, đặc biệt khi phụ thuộc tương tác người dùng liên tục (click) để sinh lời. Hệ sinh thái thông tin kết quả trở nên đơn khối hơn nhiều so với các thập kỷ trước. Đây là thách thức cho mạng, Internet, và thẳng thắn là cho xã hội ta.

**Ai đã truyền cảm hứng cho bạn trong sự nghiệp?**

Có ba người tôi nghĩ tới. Thứ nhất, Dave Clark, “gia vị bí mật” và anh hùng thầm lặng của cộng đồng Internet. Tôi may được ở gần thuở ban đầu để thấy ông đóng vai “nguyên tắc tổ chức” của IAB và quản trị Internet; linh mục của rough consensus và running code. Thứ hai, Scott Shenker, vì trí tuệ, liêm chính và kiên trì. Tôi phấn đấu nhưng hiếm khi đạt được sự rõ ràng của ông khi định nghĩa bài toán và giải pháp. Ông luôn là người đầu tiên tôi email xin lời khuyên, việc lớn hay nhỏ. Thứ ba, chị gái Judy Estrin, người có sáng tạo và cam kết dành nửa đầu sự nghiệp đưa ý tưởng và khái niệm ra thị trường; và giờ có can đảm nghiên cứu, viết và tư vấn cách xây lại để hỗ trợ dân chủ lành mạnh hơn.

**Bạn có khuyến nghị gì cho sinh viên muốn theo đuổi sự nghiệp khoa học máy tính và mạng?**

Trước hết, xây nền tảng học thuật vững, cân bằng với mọi kinh nghiệm làm việc thực tế bạn có thể có. Khi tìm môi trường làm việc, hãy tìm cơ hội trong lĩnh vực bài toán bạn thực sự quan tâm và với đội ngũ thông minh mà bạn có thể học hỏi và cùng xây dựng thứ có ý nghĩa.