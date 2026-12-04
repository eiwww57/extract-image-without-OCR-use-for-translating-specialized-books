## 7.4 Mạng tế bào: 4G và 5G

Ở mục trước, chúng ta đã xem xét cách một host có thể truy cập Internet khi ở gần một điểm truy cập WiFi 802.11 (access point, AP). Như đã thấy, AP có vùng phủ sóng nhỏ, và host chắc chắn không thể liên kết với mọi AP mà nó gặp. Do đó, truy cập WiFi khó có thể phủ khắp đối với người dùng đang di chuyển. Ngược lại, truy cập mạng tế bào (cellular network) 4G đã nhanh chóng trở nên phổ biến. Một nghiên cứu đo lường gần đây với hơn một triệu thuê bao mạng tế bào di động tại Mỹ cho thấy họ có thể bắt tín hiệu 4G hơn 90% thời gian, với tốc độ tải xuống từ 20 Mbps trở lên. Người dùng ba nhà mạng tế bào lớn của Hàn Quốc có thể bắt tín hiệu 4G từ 95 đến 99,5% thời gian [Open Signal 2019]. Nhờ vậy, giờ đây việc phát trực tuyến video HD hoặc tham gia hội nghị video khi di chuyển trên ô tô, xe buýt hoặc tàu cao tốc đã trở nên bình thường. Sự phủ khắp của truy cập Internet 4G cũng đã tạo điều kiện cho vô số ứng dụng IoT mới như hệ thống xe đạp và xe scooter chia sẻ kết nối Internet, cùng các ứng dụng smartphone như thanh toán di động (phổ biến tại Trung Quốc từ năm 2018) và nhắn tin qua Internet (WeChat, WhatsApp và nhiều ứng dụng khác).

Thuật ngữ *tế bào* (cellular) chỉ việc vùng được một mạng tế bào phủ sóng được chia thành nhiều vùng phủ sóng địa lý, gọi là *ô tế bào* (cells). Mỗi ô chứa một trạm gốc (base station) phát tín hiệu tới và nhận tín hiệu từ các thiết bị di động đang ở trong ô đó. Vùng phủ sóng của một ô phụ thuộc nhiều yếu tố, gồm công suất phát của trạm gốc, công suất phát của thiết bị, các tòa nhà cản trở trong ô, và chiều cao cùng loại anten của trạm gốc.

Trong mục này, chúng ta tổng quan về mạng tế bào 4G hiện hành và 5G đang hình thành. Ta sẽ xét bước nhảy vô tuyến đầu tiên giữa thiết bị di động và trạm gốc, cũng như lõi mạng all-IP của nhà mạng tế bào — nối bước nhảy vô tuyến đó vào mạng của nhà mạng, các mạng nhà mạng khác và Internet rộng lớn hơn. Có lẽ đáng ngạc nhiên (xét nguồn gốc mạng tế bào di động trong thế giới điện thoại, với kiến trúc mạng rất khác Internet), ta sẽ gặp lại nhiều nguyên tắc kiến trúc trong mạng 4G mà đã thấy trong các chương 1–6 hướng tới Internet: phân tầng giao thức, phân biệt biên/lõi, liên kết nhiều mạng nhà cung cấp thành “mạng của các mạng” toàn cầu, và tách rõ mặt phẳng dữ liệu và mặt phẳng điều khiển với điều khiển tập trung về logic. Giờ ta sẽ nhìn các nguyên tắc đó qua lăng kính mạng tế bào di động (thay vì qua lăng kính Internet) và do đó thấy chúng được hiện thực theo cách khác. Dĩ nhiên, với lõi all-IP của nhà mạng, ta cũng gặp lại nhiều giao thức Internet đã quen.

Chúng ta sẽ đề cập thêm các chủ đề 4G — quản lý tính di động ở Mục 7.6 và bảo mật 4G ở Mục 8.8 — sau khi đã có các nguyên tắc cơ bản cần cho những chủ đề đó. Thảo luận 4G và 5G ở đây tương đối ngắn. Mạng tế bào di động là lĩnh vực rộng và sâu; nhiều trường đại học mở vài học phần về chủ đề này. Bạn đọc muốn hiểu sâu hơn nên xem [Goodman 1997; Kaaranen 2001; Lin 2001; Korhonen 2003; Schiller 2003; Palat 2009; Scourias 2012; Turner 2012; Akyildiz 2010], cùng các sách đặc biệt đầy đủ [Mouly 1992; Sauter 2014]. Giống như RFC định nghĩa kiến trúc và giao thức chuẩn của Internet, mạng 4G và 5G cũng được định nghĩa bởi tài liệu chuẩn gọi là Technical Specifications. Các tài liệu này có sẵn trực tuyến tại [3GPP 2020]. Cũng như RFC, technical specification có thể đọc khá dày và chi tiết. Nhưng khi bạn có câu hỏi, chúng là nguồn đáng tin cậy nhất để tìm câu trả lời!

### 7.4.1 Mạng tế bào 4G LTE: Kiến trúc và các thành phần

Các mạng 4G phổ biến tính đến thời điểm viết (2020) triển khai chuẩn 4G Long-Term Evolution, hay gọn là 4G LTE. Trong mục này, chúng ta mô tả mạng 4G LTE. Hình 7.17 cho thấy các thành phần chính của kiến trúc mạng 4G LTE. Mạng được chia rộng thành mạng vô tuyến ở biên mạng tế bào và mạng lõi. Mọi thành phần mạng giao tiếp với nhau bằng giao thức IP đã học ở Chương 4. Cũng như mạng 2G và 3G trước đó, 4G LTE chứa đầy các từ viết tắt và tên thành phần khó hiểu. Chúng ta sẽ cố gắng làm rõ bằng cách tập trung trước vào chức năng từng thành phần và cách các thành phần 4G LTE tương tác trên cả mặt phẳng dữ liệu lẫn mặt phẳng điều khiển:

- **Thiết bị di động (mobile device).** Đây là smartphone, tablet, laptop hoặc thiết bị IoT kết nối vào mạng của nhà mạng tế bào. Đây là nơi chạy ứng dụng như trình duyệt Web, ứng dụng bản đồ, thoại và hội nghị video, thanh toán di động, v.v. Thiết bị di động thường triển khai đầy đủ ngăn xếp giao thức Internet 5 tầng, gồm tầng vận chuyển và tầng ứng dụng, như host ở biên mạng Internet. Thiết bị di động là điểm cuối mạng, có địa chỉ IP (nhận qua NAT, như sẽ thấy). Thiết bị còn có định danh 64 bit duy nhất toàn cầu gọi là International Mobile Subscriber Identity (IMSI), lưu trên thẻ SIM (Subscriber Identity Module). IMSI nhận diện thuê bao trong hệ thống mạng tế bào toàn cầu, gồm quốc gia và mạng tế bào nhà mà thuê bao thuộc về. Theo một nghĩa nào đó, IMSI tương tự địa chỉ MAC. Thẻ SIM cũng lưu thông tin về dịch vụ thuê bao được phép dùng và thông tin khóa mã hóa cho thuê bảo đó. Trong thuật ngữ 4G LTE chính thức, thiết bị di động được gọi là thiết bị người dùng (User Equipment, UE). Tuy nhiên, trong giáo trình này, ta dùng thuật ngữ thân thiện hơn “thiết bị di động” xuyên suốt. Ta cũng lưu ý: thiết bị di động không phải lúc nào cũng di chuyển; ví dụ có thể là cảm biến nhiệt độ cố định hoặc camera giám sát.

- **Trạm gốc (base station).** Trạm gốc nằm ở “biên” mạng nhà mạng, chịu trách nhiệm quản lý tài nguyên vô tuyến và các thiết bị di động trong vùng phủ sóng của nó (thể hiện bằng ô lục giác trong Hình 7.17). Như sẽ thấy, thiết bị di động tương tác với trạm gốc để gắn vào mạng nhà mạng. Trạm gốc điều phối xác thực thiết bị và cấp phát tài nguyên (truy cập kênh — channel access) trong mạng truy nhập vô tuyến (radio access network). Theo nghĩa này, chức năng trạm gốc tế bào có thể so sánh (nhưng không giống hệt) với AP trong LAN vô tuyến. Tuy nhiên, trạm gốc tế bào còn nhiều vai trò quan trọng không có trong LAN vô tuyến. Cụ thể, trạm gốc tạo các đường hầm IP riêng cho từng thiết bị từ thiết bị di động tới gateway và phối hợp với nhau để xử lý tính di động của thiết bị giữa các ô. Các trạm gốc gần nhau cũng phối hợp để quản lý phổ vô tuyến, giảm nhiễu giữa các ô. Trong thuật ngữ 4G LTE chính thức, trạm gốc được gọi là “eNode-B”, khá mơ hồ và khó mô tả. Trong giáo trình này, ta dùng “trạm gốc” xuyên suốt. Nếu bạn thấy thuật ngữ LTE hơi khó hiểu, bạn không đơn độc! Nguồn gốc “eNode-B” bắt nguồn từ thuật ngữ 3G, nơi các điểm chức năng mạng được gọi là “node”, với “B” gợi lại “Base Station (BS)” thế hệ 1G hoặc “Base Transceiver Station (BTS)” trong 2G. 4G LTE là bước “e”volution so với 3G, nên chữ “e” đứng trước “Node-B” trong thuật ngữ 4G LTE. Sự mơ hồ tên gọi này có vẻ chưa dừng lại! Trong hệ thống 5G, chức năng eNode-B giờ được gọi là “ng-eNB”; có lẽ bạn đoán được viết tắt đó nghĩa là gì!

- **Máy chủ thuê bao nhà (Home Subscriber Server, HSS).** Như Hình 7.18, HSS là thành phần mặt phẳng điều khiển. HSS là cơ sở dữ liệu, lưu thông tin về các thiết bị di động mà mạng của HSS là mạng nhà. Nó được dùng cùng MME (bàn dưới) để xác thực thiết bị.

- **Serving Gateway (S-GW), Packet Data Network Gateway (P-GW) và các bộ định tuyến mạng khác.** Như Hình 7.18, Serving Gateway và Packet Data Network Gateway là hai bộ định tuyến (thực tế thường đặt chung) nằm trên đường dữ liệu giữa thiết bị di động và Internet.

![Hình 7.17](images/fig_7_17.png)

*Hình 7.17 ♦ Các thành phần kiến trúc 4G LTE*

Nhãn trên hình: Mobility Management Entity (MME); Serving Gateway (S-GW); Home Subscriber Service (HSS); PDN gateway (P-GW); all-IP Enhanced Packet Core (EPC); radio access network; to Internet; Mobile device; Base station.

P-GW còn cấp địa chỉ IP NAT cho thiết bị di động và thực hiện chức năng NAT (xem Mục 4.3.4). PDN Gateway là thành phần LTE cuối cùng mà datagram xuất phát từ thiết bị di động gặp trước khi vào Internet rộng hơn. Với thế giới bên ngoài, P-GW trông giống mọi bộ định tuyến gateway khác; tính di động của các nút di động trong mạng LTE của nhà mạng được che khuất phía sau P-GW. Ngoài các bộ định tuyến gateway này, lõi all-IP của nhà mạng tế bào còn có thêm các bộ định tuyến với vai trò tương tự bộ định tuyến IP truyền thống — chuyển tiếp datagram IP giữa chúng theo đường thường kết thúc tại các thành phần lõi LTE.

- **Thực thể quản lý tính di động (Mobility Management Entity, MME).** MME cũng là thành phần mặt phẳng điều khiển, như Hình 7.18. Cùng HSS, MME đóng vai trò quan trọng trong xác thực thiết bị muốn kết nối vào mạng. Nó cũng thiết lập các đường hầm trên đường dữ liệu từ/đến thiết bị và bộ định tuyến gateway Internet PDN, đồng thời duy trì thông tin vị trí ô của thiết bị di động đang hoạt động trong mạng tế bào của nhà mạng. Tuy nhiên, như Hình 7.18, MME không nằm trên đường chuyển tiếp datagram của thiết bị di động gửi/nhận với Internet.

**Xác thực.** Mạng và thiết bị di động gắn vào mạng cần xác thực lẫn nhau — để mạng biết thiết bị gắn vào đúng là thiết bị gắn với IMSI cho trước, và để thiết bị biết mạng nó gắn vào cũng là mạng tế bào hợp lệ. Chúng ta sẽ đề cập xác thực ở Chương 8 và xác thực 4G ở Mục 8.8. Ở đây chỉ lưu ý MME đóng vai trò trung gian giữa thiết bị di động và Home Subscriber Service (HSS) trên mạng nhà của thiết bị. Cụ thể, sau khi nhận yêu cầu attach từ thiết bị di động, MME cục bộ liên hệ HSS trên mạng nhà của thiết bị. HSS nhà của thiết bị trả về đủ thông tin mã hóa cho MME cục bộ để chứng minh với thiết bị rằng HSS nhà đang thực hiện xác thực qua MME này, và để thiết bị chứng minh với MME rằng nó đúng là thiết bị gắn với IMSI đó. Khi thiết bị gắn vào mạng nhà, HSS được liên hệ khi xác thực nằm trong cùng mạng nhà. Tuy nhiên, khi thiết bị roaming trên mạng visited do nhà mạng tế bào khác vận hành, MME trên mạng roaming cần liên hệ HSS trên mạng nhà của thiết bị.

**Thiết lập đường đi.** Như nửa dưới Hình 7.18, đường dữ liệu từ thiết bị di động tới bộ định tuyến gateway của nhà mạng gồm bước nhảy vô tuyến đầu tiên giữa thiết bị và trạm gốc, và các đường hầm IP nối tiếp giữa trạm gốc và Serving Gateway, rồi giữa Serving Gateway và PDN Gateway. Đường hầm được thiết lập dưới điều khiển của MME và dùng để chuyển tiếp dữ liệu (thay vì chuyển tiếp trực tiếp giữa các bộ định tuyến) nhằm hỗ trợ tính di động thiết bị — khi thiết bị di chuyển, chỉ điểm cuối đường hầm tại trạm gốc cần đổi, trong khi các điểm cuối đường hầm khác và Quality of Service gắn với đường hầm không đổi.

![Hình 7.18](images/fig_7_18.png)

*Hình 7.18 ♦ Các thành phần mặt phẳng dữ liệu và mặt phẳng điều khiển LTE*

Nhãn trên hình: Control plane; User data plane; MME; HSS; Base station; P-GW; S-GW.

**Theo dõi vị trí ô.** Khi thiết bị di chuyển giữa các ô, các trạm gốc cập nhật MME về vị trí thiết bị. Nếu thiết bị ở chế độ ngủ nhưng vẫn di chuyển giữa các ô, các trạm gốc không còn theo dõi được vị trí. Khi đó, MME chịu trách nhiệm định vị thiết bị để đánh thức, qua quy trình gọi là paging.

Bảng 7.2 tóm tắt các thành phần kiến trúc LTE chính đã bàn và so sánh chức năng với những gì gặp khi học WLAN WiFi.

| Thành phần LTE | Mô tả | Chức năng WLAN tương tự |
| :--- | :--- | :--- |
| Thiết bị di động (UE: User equipment) | Thiết bị vô tuyến/di động của người dùng cuối có khả năng IP (ví dụ smartphone, tablet, laptop) | Host, hệ thống cuối |
| Trạm gốc (eNode-B) | Phía mạng của liên kết truy nhập vô tuyến vào mạng LTE | Điểm truy cập (AP), dù trạm gốc LTE làm nhiều việc không có trong WLAN |
| Thực thể quản lý tính di động (MME) | Điều phối dịch vụ thiết bị di động: xác thực, quản lý tính di động | AP, dù MME làm nhiều việc không có trong WLAN |
| Máy chủ thuê bao nhà (HSS) | Nằm trên mạng nhà của thiết bị di động, cung cấp xác thực, quyền truy cập trên mạng nhà và visited | Không có tương đương WLAN |
| Serving Gateway (S-GW), PDN-Gateway (P-GW) | Bộ định tuyến trong mạng nhà mạng tế bào, điều phối chuyển tiếp ra ngoài mạng nhà mạng | Bộ định tuyến iBGP và eBGP trong mạng ISP truy nhập |
| Mạng truy nhập vô tuyến (Radio Access Network) | Liên kết vô tuyến giữa thiết bị di động và trạm gốc | Liên kết vô tuyến 802.11 giữa thiết bị di động và AP |

*Bảng 7.2 ♦ Các thành phần LTE và chức năng WLAN (WiFi) tương tự*

**SỰ TIẾN HÓA KIẾN TRÚC TỪ 2G ĐẾN 3G ĐẾN 4G**

**LỊCH SỬ THỰC TẾ (CASE HISTORY)**

Trong khoảng 20 năm tương đối ngắn, mạng nhà mạng tế bào đã chuyển đổi đáng kinh ngạc từ gần như chỉ là mạng điện thoại chuyển mạch mạch (circuit-switched) sang mạng dữ liệu chuyển mạch gói (packet-switched) all-IP, trong đó thoại chỉ là một trong nhiều ứng dụng. Tiến hóa này diễn ra về mặt kiến trúc thế nào? Có “ngày cờ” (flag day) khi mạng hướng điện thoại cũ tắt và mạng tế bào all-IP bật không? Hay các thành phần mạng hướng điện thoại cũ bắt đầu mang cả chức năng mạch (legacy) và gói (mới), như ta thấy với chuyển đổi IPv4–IPv6 ở Mục 4.3.5?

Hình 7.19 lấy từ ấn bản thứ 7 của giáo trình, từng bao gồm cả mạng tế bào 2G và 3G. (Chúng ta đã bỏ tài liệu lịch sử này — vẫn có trên website sách — để dành chỗ cho phần 4G LTE sâu hơn trong ấn bản thứ 8). Dù mạng 2G là mạng điện thoại di động chuyển mạch mạch, so sánh Hình 7.17 và 7.19 cho thấy cấu trúc khái niệm tương tự, dù cho thoại chứ không phải dữ liệu — biên vô tuyến do trạm gốc điều khiển, gateway từ mạng nhà mạng ra thế giới ngoài, và điểm tập hợp giữa trạm gốc và gateway.

![Hình 7.19](images/fig_7_19.png)

*Hình 7.19 ♦ Các thành phần kiến trúc tế bào 2G, hỗ trợ dịch vụ thoại chuyển mạch mạch trên lõi mạng nhà mạng*

Nhãn trên hình: Base station controller; Mobile Switching Center; Gateway Mobile Switching Center; Base Station System (BSS); Public Telephone Network; G.

![Hình 7.20](images/fig_7_20.png)

*Hình 7.20 ♦ Kiến trúc hệ thống 3G: hỗ trợ riêng dịch vụ thoại chuyển mạch mạch và dịch vụ dữ liệu chuyển mạch gói trên lõi mạng nhà mạng*

Nhãn trên hình: Gateway Mobile Switching Center; G; Radio Network Controller (RNC); Gateway GPRS Support Node; Serving GPRS Support Node; Mobile Switching Center; Public Telephone Network; Public Internet.

Hình 7.20 (cũng từ ấn bản thứ 7) cho thấy các thành phần kiến trúc chính của kiến trúc tế bào 3G, hỗ trợ cả thoại chuyển mạch mạch và dịch vụ dữ liệu chuyển mạch gói. Ở đây, chuyển từ mạng chỉ thoại sang mạng kết hợp thoại và dữ liệu rõ ràng: các thành phần lõi thoại tế bào 2G hiện có được giữ nguyên. Tuy nhiên, chức năng dữ liệu tế bào bổ sung được thêm song song và hoạt động độc lập với lõi thoại hiện có lúc đó. Như Hình 7.20, điểm tách thành hai lõi thoại và dữ liệu riêng nằm ở biên mạng, tại trạm gốc trong mạng truy nhập vô tuyến. Phương án thay thế — tích hợp dịch vụ dữ liệu mới trực tiếp vào các thành phần lõi của mạng thoại tế bào hiện có — sẽ gặp cùng thách thức như tích hợp công nghệ mới (IPv6) và legacy (IPv4) trên Internet. Các nhà mạng cũng muốn tận dụng khoản đầu tư lớn vào hạ tầng (và dịch vụ sinh lời!) trong mạng thoại tế bào hiện có.

### 7.4.2 Ngăn xếp giao thức LTE

Vì kiến trúc 4G LTE là kiến trúc all-IP, ta đã rất quen với các giao thức tầng cao trong ngăn xếp giao thức LTE, đặc biệt IP, TCP, UDP và các giao thức tầng ứng dụng, từ Chương 2 đến 5. Do đó, các giao thức LTE mới ta tập trung ở đây chủ yếu ở tầng liên kết và vật lý, và trong quản lý tính di động. Hình 7.21 cho thấy ngăn xếp giao thức mặt phẳng người dùng tại nút di động LTE, trạm gốc và serving gateway. Ta sẽ chạm một số giao thức mặt phẳng điều khiển LTE sau khi học quản lý tính di động LTE (Mục 7.6) và bảo mật (Mục 8.8). Từ Hình 7.21, phần lớn hoạt động giao thức mặt phẳng người dùng mới và thú vị diễn ra trên liên kết vô tuyến giữa thiết bị di động và trạm gốc. LTE chia tầng liên kết của thiết bị di động thành ba tầng con:

- **Hội tụ dữ liệu gói (Packet Data Convergence).** Tầng con trên cùng của tầng liên kết nằm ngay dưới IP. Giao thức hội tụ dữ liệu gói (Packet Data Convergence Protocol, PDCP) [3GPP PDCP 2019] thực hiện nén tiêu đề gói tin (header)/IP để giảm số bit gửi trên liên kết vô tuyến, và mã hóa/giải mã datagram IP bằng khóa đã thiết lập qua thông điệp báo hiệu giữa thiết bị di động LTE và MME khi thiết bị lần đầu gắn vào mạng; ta sẽ đề cập bảo mật LTE ở Mục 8.8.2.

- **Điều khiển liên kết vô tuyến (Radio Link Control).** Giao thức điều khiển liên kết vô tuyến (Radio Link Control, RLC) [3GPP RLCP 2018] thực hiện hai chức năng quan trọng: (i) phân mảnh (phía gửi) và ghép lại (phía nhận) các datagram IP quá lớn so với khung tầng liên kết bên dưới, và (ii) truyền dữ liệu đáng tin cậy ở tầng liên kết bằng giao thức ARQ dựa trên ACK/NAK. Hãy nhớ ta đã học các yếu tố cơ bản của giao thức ARQ ở Mục 3.4.1.

- **Điều khiển truy cập môi trường (Medium Access Control, MAC).** Tầng MAC thực hiện lập lịch truyền, tức yêu cầu và sử dụng các khe truyền vô tuyến mô tả ở Mục 7.4.4. Tầng con MAC còn thực hiện thêm phát hiện/sửa lỗi, gồm truyền bit dư thừa như kỹ thuật sửa lỗi tiến (forward error correction). Mức dư thừa có thể thích ứng điều kiện kênh.

![Hình 7.21](images/fig_7_21.png)

*Hình 7.21 ♦ Ngăn xếp giao thức mặt phẳng dữ liệu LTE*

Nhãn trên hình: Base station; PDN Gateway (P-GW); Serving Gateway (S-GW); to/from Internet; IP; Packet Data Convergence; Radio Link; Medium Access; Link; Physical; UDP; GTP-U; Application; Transport.

Hình 7.21 cũng cho thấy việc dùng đường hầm trên đường dữ liệu người dùng. Như đã bàn, các đường hầm được thiết lập, dưới điều khiển MME, khi thiết bị di động lần đầu gắn vào mạng. Mỗi đường hầm giữa hai điểm cuối có định danh điểm cuối đường hầm (tunnel endpoint identifier, TEID) duy nhất. Khi trạm gốc nhận datagram từ thiết bị di động, nó đóng gói bằng Giao thức đường hầm GPRS (GPRS Tunneling Protocol) [3GPP GTPv1-U 2019], gồm TEID, và gửi trong phân đoạn (segment) UDP tới Serving Gateway ở đầu kia đường hầm. Ở phía nhận, trạm gốc giải đóng gói datagram UDP được đường hầm hóa, trích datagram IP đích tới thiết bị di động, và chuyển tiếp datagram IP đó qua bước nhảy vô tuyến tới thiết bị.

### 7.4.3 Mạng truy nhập vô tuyến LTE

LTE dùng kết hợp dồn kênh phân tần tần số và dồn kênh phân chia thời gian trên kênh xuôi (downstream), gọi là ghép phân chia tần số trực giao (orthogonal frequency division multiplexing, OFDM) [Hwang 2009]. (Thuật ngữ “trực giao” (orthogonal) vì các tín hiệu trên các kênh tần số khác nhau được tạo sao cho ít nhiễu lẫn nhau, kể cả khi tần số kênh sát nhau). Trong LTE, mỗi thiết bị di động đang hoạt động được cấp một hoặc nhiều khe thời gian 0,5 ms trên một hoặc nhiều tần số kênh. Hình 7.22 cho thấy phân bổ tám khe thời gian trên bốn tần số. Khi được cấp thêm khe thời gian (cùng tần số hoặc khác tần số), thiết bị di động đạt tốc độ truyền ngày càng cao. Việc (tái)phân bổ khe giữa các thiết bị có thể thực hiện tới mỗi millisecond. Các sơ đồ điều chế khác cũng có thể đổi tốc độ truyền; xem thảo luận trước về Hình 7.3 và chọn động sơ đồ điều chế trong mạng WiFi. Việc phân bổ khe cho thiết bị cụ thể không bị chuẩn LTE bắt buộc. Thay vào đó, quyết định thiết bị nào được truyền trong khe và tần số cho trước do thuật toán lập lịch của nhà cung cấp thiết bị LTE và/hoặc nhà vận hành mạng. Với lập lịch cơ hội (opportunistic scheduling) [Bender 2000; Kolding 2003; Kulkarni 2005], khớp giao thức tầng vật lý với điều kiện kênh giữa bên gửi và bên nhận và chọn bên nhận sẽ gửi gói tin dựa trên điều kiện kênh cho phép trạm gốc tận dụng tối đa môi trường vô tuyến. Ngoài ra, ưu tiên người dùng và mức dịch vụ hợp đồng (ví dụ bạc, vàng hoặc bạch kim) có thể dùng khi lập lịch truyền gói tin xuôi. Ngoài khả năng LTE đã mô tả, LTE-Advanced cho phép băng thông xuôi hàng trăm Mbps bằng cách cấp các kênh tổng hợp (aggregated channels) cho thiết bị di động [Akyildiz 2010].

### 7.4.4 Các chức năng LTE bổ sung: Gắn mạng và quản lý nguồn

Hãy kết thúc phần nghiên cứu 4G LTE ở đây bằng hai chức năng LTE quan trọng khác: (i) quy trình thiết bị di động lần đầu gắn vào mạng và (ii) kỹ thuật thiết bị di động, cùng các thành phần lõi mạng, dùng để quản lý mức tiêu thụ điện.

**Gắn mạng (Network Attachment)**

Quy trình thiết bị di động gắn vào mạng nhà mạng tế bào chia rộng thành ba giai đoạn:

- **Gắn vào trạm gốc.** Giai đoạn đầu gắn thiết bị có mục đích tương tự nhưng thực tế khá khác so với giao thức liên kết 802.11 đã học ở Mục 7.3.1. Thiết bị muốn gắn vào mạng nhà mạng tế bào sẽ bắt đầu quy trình bootstrap để tìm hiểu rồi liên kết với trạm gốc gần đó. Ban đầu thiết bị quét mọi kênh trên mọi dải tần để tìm tín hiệu đồng bộ sơ cấp được trạm gốc phát định kỳ

![Hình 7.22](images/fig_7_22.png)

*Hình 7.22 ♦ Hai mươi khe 0,5 ms được tổ chức thành khung 10 ms ở mỗi tần số. Phân bổ tám khe được tô bóng.*

Nhãn trên hình: f1; f2; f3; f4; f5; f6; 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 9.0 | 9.5 | 10.0.

mỗi 5 ms bởi trạm gốc. Sau khi bắt được tín hiệu này, thiết bị giữ trên tần số đó và định vị tín hiệu đồng bộ thứ cấp. Từ thông tin trong tín hiệu thứ hai, thiết bị có thể định vị (sau vài bước thêm) thông tin như băng thông kênh, cấu hình kênh và thông tin nhà mạng tế bào của trạm gốc đó. Với thông tin này, thiết bị có thể chọn trạm gốc để liên kết (ưu tiên gắn mạng nhà nếu có) và thiết lập kết nối báo hiệu mặt phẳng điều khiển qua bước nhảy vô tuyến với trạm gốc đó. Kênh thiết bị–trạm gốc này sẽ dùng trong phần còn lại của quy trình gắn mạng.

- **Xác thực lẫn nhau.** Trong mô tả MME trước ở Mục 7.4.1, ta đã nói trạm gốc liên hệ MME cục bộ để xác thực lẫn nhau — quy trình ta sẽ đi sâu ở Mục 8.8.2. Đây là giai đoạn thứ hai gắn mạng, cho phép mạng biết thiết bị gắn vào đúng là thiết bị gắn với IMSI cho trước, và thiết bị biết mạng gắn vào cũng là mạng tế bào hợp lệ. Sau giai đoạn thứ hai, MME và thiết bị đã xác thực lẫn nhau, và MME cũng biết danh tính trạm gốc mà thiết bị gắn vào. Với thông tin này, MME sẵn sàng cấu hình đường dữ liệu từ thiết bị di động tới PDN gateway.

- **Cấu hình đường dữ liệu thiết bị–PDN gateway.** MME liên hệ PDN gateway (cũng cấp địa chỉ NAT cho thiết bị), Serving gateway và trạm gốc để thiết lập hai đường hầm trong Hình 7.21. Sau giai đoạn này, thiết bị có thể gửi/nhận datagram IP qua trạm gốc, qua các đường hầm đó, tới/từ Internet!

**Quản lý nguồn: Chế độ ngủ (Sleep Modes)**

Hãy nhớ trong thảo luận tính năng nâng cao 802.11 (Mục 7.3.5) và Bluetooth (Mục 7.3.6): radio trong thiết bị vô tuyến có thể vào trạng thái ngủ để tiết kiệm điện khi không truyền hoặc nhận, nhằm giảm thời gian mạch thiết bị di động phải “bật” để gửi/nhận dữ liệu và để cảm nhận kênh. Trong 4G LTE, thiết bị đang ngủ có thể ở một trong hai trạng thái ngủ khác nhau. Ở trạng thái thu không liên tục (discontinuous reception), thường vào sau vài trăm millisecond không hoạt động [Sauter 2014], thiết bị và trạm gốc lên lịch trước các thời điểm định kỳ (thường cách vài trăm millisecond) mà thiết bị sẽ thức và chủ động theo dõi kênh để nhận truyền xuôi (trạm gốc tới thiết bị); ngoài các thời điểm đã lên lịch, radio thiết bị ngủ. Nếu discontinuous reception có thể coi “ngủ nhẹ”, trạng thái ngủ thứ hai — trạng thái Idle — sau thời gian không hoạt động dài hơn (5 đến 10 giây) có thể coi “ngủ sâu”. Trong giấc ngủ sâu này, radio thiết bị thức và theo dõi kênh còn ít hơn. Giấc ngủ sâu đến mức nếu thiết bị di chuyển sang ô mới trong mạng nhà mạng khi đang ngủ, nó không cần báo trạm gốc mà trước đó đã liên kết. Do đó, khi thỉnh thoảng thức dậy từ giấc ngủ sâu, thiết bị cần thiết lập lại liên kết với trạm gốc (có thể mới) để kiểm tra thông điệp paging do MME phát tới các trạm gốc gần trạm gốc mà thiết bị lần cuối liên kết. Các thông điệp paging mặt phẳng điều khiển này, do các trạm gốc phát tới mọi thiết bị trong ô, chỉ ra thiết bị nào nên thức hoàn toàn và thiết lập lại kết nối mặt phẳng dữ liệu tới trạm gốc (xem Hình 7.18) để nhận gói tin đến.

### 7.4.5 Mạng tế bào toàn cầu: Mạng của các mạng

Sau khi đã học kiến trúc mạng tế bào 4G, hãy lùi một bước và xem mạng tế bào toàn cầu — bản thân là “mạng của các mạng” như Internet — được tổ chức thế nào. Hình 7.23 cho thấy smartphone di động của người dùng kết nối qua trạm gốc 4G vào mạng nhà. Mạng di động nhà của người dùng do nhà mạng tế bào vận hành.

![Hình 7.23](images/fig_7_23.png)

*Hình 7.23 ♦ Mạng dữ liệu tế bào toàn cầu: mạng của các mạng.*

Nhãn trên hình: Home cellular carrier network; Gateway; Home Subscriber Server; Visited mobile carrier network; Public Internet and IPX.

như Verizon, AT&T, T-Mobile hoặc Sprint tại Mỹ; Orange tại Pháp; hoặc SK Telecom tại Hàn Quốc. Mạng nhà của người dùng, lượt nó, kết nối tới mạng của các nhà mạng tế bào khác và Internet toàn cầu qua một hoặc nhiều bộ định tuyến gateway trên mạng nhà, như Hình 7.23. Các mạng di động liên kết với nhau qua Internet công cộng hoặc qua Mạng trao đổi gói Internet (Internet Protocol Packet eXchange, IPX) [GSMA 2018a]. IPX là mạng được quản lý chuyên để liên kết các nhà mạng tế bào, tương tự Điểm trao đổi Internet (Internet eXchange Points) (xem Hình 1.15) để peering giữa các ISP. Từ Hình 7.23, ta thấy mạng tế bào toàn cầu thực sự là “mạng của các mạng” — cũng như Internet (hãy nhớ Hình 1.15 và Mục 5.4). Mạng 4G cũng có thể peer với mạng thoại/dữ liệu tế bào 3G và các mạng chỉ thoại trước đó. Ta sẽ quay lại sớm các chủ đề 4G LTE bổ sung — quản lý tính di động ở Mục 7.6 và bảo mật 4G ở Mục 8.8.2 — sau khi có các nguyên tắc cơ bản cần cho những chủ đề đó. Giờ hãy xem nhanh các mạng 5G đang hình thành.

### 7.4.6 Mạng tế bào 5G

Dịch vụ dữ liệu vùng rộng lý tưởng nhất sẽ có tốc độ kết nối gigabit phủ khắp, độ trễ (latency) cực thấp và không hạn chế số người dùng cũng như thiết bị được hỗ trợ trong mỗi vùng. Dịch vụ như vậy sẽ mở cửa cho vô số ứng dụng mới, gồm thực tế tăng cường và thực tế ảo phổ biến, điều khiển xe tự lái qua kết nối vô tuyến, điều khiển robot trong nhà máy qua vô tuyến, và thay thế công nghệ truy nhập residential như DSL và cáp bằng dịch vụ Internet vô tuyến cố định (tức kết nối vô tuyến từ trạm gốc tới modem trong nhà). Dự kiến 5G, với các phiên bản cải tiến dần có thể triển khai trong thập kỷ 2020, sẽ tiến một bước lớn hướ tới mục tiêu dịch vụ dữ liệu vùng rộng lý tưởng. Dự đoán 5G sẽ mang lại khoảng gấp 10 lần bitrate đỉnh, giảm độ trễ gấp 10 và tăng sức chứa lưu lượng gấp 100 so với 4G [Qualcomm 2019]. Chủ yếu, 5G chỉ “5G NR (New Radio),” chuẩn do 3GPP thông qua. Tuy nhiên vẫn có công nghệ 5G khác ngoài NR. Ví dụ mạng 5G TF độc quyền của Verizon hoạt động ở tần số 28 và 39 GHz và chỉ dùng cho dịch vụ Internet vô tuyến cố định, không trong smartphone. Chuẩn 5G chia tần số thành hai nhóm: FR1 (450 MHz–6 GHz) và FR2 (24 GHz–52 GHz). Hầu hết triển khai sớm ở dải FR1, dù đến 2020 đã có triển khai sớm ở FR2 cho truy nhập residential vô tuyến cố định như vừa nêu. Quan trọng, khía cạnh tầng vật lý (vô tuyến) của 5G không tương thích ngược với hệ thống truyền thông di động 4G như LTE: cụ thể, không thể đưa 5G tới smartphone hiện có chỉ bằng nâng cấp trạm gốc hoặc cập nhật phần mềm. Do đó, trong chuyển đổi sang 5G, nhà mạng vô tuyến cần đầu tư lớn vào hạ tầng vật lý.

Các tần số FR2 còn được gọi là tần số sóng millimeter (millimeter wave). Dù tần số millimeter cho phép tốc độ dữ liệu nhanh hơn nhiều, chúng có hai hạn chế lớn:

- Tần số millimeter có tầm xa từ trạm gốc tới bên nhận ngắn hơn nhiều. Điều này khiến công nghệ millimeter không phù hợp vùng nông thôn và đòi hỏi triển khai trạm gốc dày hơn ở đô thị.

- Truyền thông millimeter rất nhạy với nhiễu khí quyển. Cây cối gần và mưa có thể gây vấn đề khi dùng ngoài trời.

5G không phải một chuẩn thống nhất, mà gồm ba chuẩn cùng tồn tại [Dahlman 2018]:

- **eMBB (Enhanced Mobile Broadband).** Triển khai 5G NR ban đầu tập trung eMBB, cung cấp băng thông cao hơn cho tốc độ tải xuống và lên, cùng giảm độ trễ vừa phải so với 4G LTE. eMBB cho phép ứng dụng đa phương tiện phong phú như thực tế tăng cường và ảo di động, cùng phát trực tuyến video 4K và 360° trên di động.

- **URLLC (Ultra Reliable Low-Latency Communications).** URLLC hướ tới ứng dụng rất nhạy độ trễ, như tự động hóa nhà máy và lái xe tự động. URLLC nhắm độ trễ 1 ms. Tại thời điểm viết, công nghệ bật URLLC vẫn đang được chuẩn hóa.

- **mMTC (Massive Machine Type Communications).** mMTC là kiểu truy nhập băng hẹp cho ứng dụng cảm biến, đo đếm và giám sát. Một ưu tiên thiết kế mạng 5G là hạ rào cản kết nối mạng cho thiết bị IoT. Ngoài giảm độ trễ, công nghệ mới cho mạng 5G tập trung giảm yêu cầu nguồn, giúp thiết bị IoT phổ biến hơn so với 4G LTE.

**5G và tần số sóng millimeter**

Nhiều đổi mới 5G sẽ đến trực tiếp từ việc làm việc ở tần số millimeter trong dải 24 GHz–52 GHz. Ví dụ các tần số này tiềm năng đạt mức tăng sức chứa gấp 100 so với 4G. Để hiểu sơ bộ, sức chứa có thể định nghĩa là tích của ba hạng tử [Björnson 2017]:

$$\text{sức chứa} = \text{mật độ ô} \times \text{phổ khả dụng} \times \text{hiệu suất phổ}$$

trong đó mật độ ô tính theo ô/km², phổ khả dụng theo Hertz, và hiệu suất phổ đo mức hiệu quả mỗi trạm gốc giao tiếp với người dùng, theo bps/Hz/ô. Nhân các đơn vị, sức chứa có đơn vị bps/km². Với mỗi hạng tử, giá trị 5G sẽ lớn hơn 4G:

- Vì tần số millimeter có tầm xa ngắn hơn nhiều so với tần số 4G LTE, cần nhiều trạm gốc hơn, từ đó tăng mật độ ô.

- Vì 5G FR2 hoạt động trên dải tần rộng hơn nhiều (52 − 24 = 28 GHz) so với 4G LTE (tới khoảng 2 GHz), nó có phổ khả dụng lớn hơn.

- Về hiệu suất phổ, lý thuyết thông tin nói nếu muốn gấp đôi hiệu suất phổ, cần tăng công suất gấp 17 lần [Björnson 2017]. Thay vì tăng công suất, 5G dùng công nghệ MIMO (cùng công nghệ gặp khi học mạng 802.11 ở Mục 7.3), dùng nhiều anten tại mỗi trạm gốc. Thay vì phát tín hiệu mọi hướng, mỗi anten MIMO dùng beamforming và hướng tín hiệu tới người dùng. MIMO cho phép trạm gốc gửi tới 10–20 người dùng cùng lúc trên cùng dải tần.

Bằng cách tăng cả ba hạng tử trong phương trình sức chứa, 5G dự kiến tăng sức chứa gấp 100 ở đô thị. Tương tự, nhờ dải tần rộng hơn nhiều, 5G dự kiến đạt tốc độ tải xuống đỉnh 1 Gbps trở lên. Tuy nhiên tín hiệu millimeter dễ bị chặn bởi tòa nhà và cây. Cần trạm ô nhỏ (small cell) để lấp khoảng trống phủ sóng giữa trạm gốc và người dùng. Trong vùng đông dân, khoảng cách giữa hai small cell có thể từ 10 đến 100 mét [Dahlman 2018].

**Lõi mạng 5G (5G Core Network)**

Lõi mạng 5G Core là mạng dữ liệu quản lý mọi kết nối thoại, dữ liệu và Internet di động 5G. Lõi 5G Core đang được thiết kế lại để tích hợp tốt hơn với Internet và dịch vụ đám mây, đồng thời gồm máy chủ và bộ nhớ đệm (cache) phân tán trên mạng, từ đó giảm độ trễ. Ảo hóa chức năng mạng (network function virtualization) (như đã bàn ở Chương 4 và 5) và network slicing cho ứng dụng và dịch vụ khác nhau sẽ được quản lý trong lõi. Đặc tả 5G Core mới đưa vào thay đổi lớn về cách mạng di động hỗ trợ đa dạng dịch vụ với hiệu năng khác nhau. Như với lõi 4G (hãy nhớ Hình 7.17 và 7.18), lõi 5G chuyển tiếp lưu lượng dữ liệu từ thiết bị cuối, xác thực thiết bị và quản lý tính di động thiết bị. Lõi 5G cũng chứa các thành phần mạng đã gặp ở Mục 7.4.2 — thiết bị di động, các ô, trạm gốc, và Mobility Management Entity (giờ chia thành hai phần tử con, như bàn dưới), HSS, và Serving gateway cùng PDN gateway. Dù lõi 4G và 5G có chức năng tương tự, có một số khác biệt lớn trong kiến trúc lõi 5G mới. Lõi 5G được thiết kế để tách hoàn toàn mặt phẳng điều khiển và mặt phẳng người dùng (xem Chương 5). Lõi 5G gồm hoàn toàn các chức năng mạng dựa trên phần mềm được ảo hóa. Kiến trúc mới này sẽ mang lại