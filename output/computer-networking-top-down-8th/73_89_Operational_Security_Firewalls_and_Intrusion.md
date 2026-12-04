# 8.9 An ninh vận hành: Tường lửa và hệ thống phát hiện xâm nhập (IDS)

của 4G AKA. Giao thức 5G thứ hai dành cho môi trường IoT và không yêu cầu khóa bí mật được chia sẻ trước.

- Một thay đổi bổ sung trong 5G là dùng các kỹ thuật mật mã khóa công khai để mã hóa danh tính vĩnh viễn của thiết bị (tức IMSI của nó) sao cho không bao giờ truyền ở dạng rõ.

Trong mục này, chúng ta chỉ lướt qua tổng quan ngắn gọn về xác thực lẫn nhau và thỏa thuận khóa trong mạng 4G/5G. Như đã thấy, chúng tận dụng rộng rãi các kỹ thuật an ninh đã học trước đó trong chương này. Chi tiết hơn về an ninh 4G/5G có thể tìm trong [3GPP SAE 2019; Cable Labs 2019; Cichonski 2017].

Suốt chương này, ta thấy Internet không phải nơi an toàn — bọn xấu đầy rẫy ngoài kia, gây đủ loại thiệt hại. Giờ hãy xét mạng của một tổ chức và quản trị viên mạng điều hành nó. Từ góc nhìn quản trị viên mạng, thế giới chia khá gọn thành hai phe — phe tốt (thuộc mạng tổ chức, được truy cập tương đối tự do tài nguyên trong mạng) và phe xấu (mọi người còn lại, mọi truy cập tài nguyên mạng phải được kiểm tra chặt chẽ). Ở nhiều tổ chức, từ lâu đài thời trung cổ đến tòa văn phòng hiện đại, có một điểm ra/vào duy nhất nơi cả người tốt lẫn kẻ xấu đều bị kiểm tra an ninh khi vào hoặc rời tổ chức. Trong lâu đài, việc này ở cổng một đầu cầu kéo; trong tòa văn phòng công ty, ở quầy an ninh. Trong mạng máy tính, khi lưu lượng vào/ra mạng được kiểm tra an ninh, ghi nhật ký, loại bỏ hoặc chuyển tiếp, việc đó do các thiết bị vận hành gọi là tường lửa (firewall), hệ thống phát hiện xâm nhập (intrusion detection system, IDS) và hệ thống ngăn chặn xâm nhập (intrusion prevention system, IPS) đảm nhiệm.

## 8.9.1 Tường lửa

Tường lửa là sự kết hợp phần cứng và phần mềm cách ly mạng nội bộ tổ chức khỏi Internet rộng lớn, cho một số gói tin đi qua và chặn số khác. Tường lửa cho phép quản trị viên mạng kiểm soát truy cập giữa thế giới bên ngoài và tài nguyên trong mạng được quản trị bằng cách điều phối luồng lưu lượng tới và từ các tài nguyên đó. Tường lửa có ba mục tiêu:

- Mọi lưu lượng từ ngoài vào trong và ngược lại đều đi qua tường lửa. Hình 8.34 cho thấy tường lửa đặt ngay tại ranh giới giữa mạng được quản trị và phần còn lại của Internet. Dù tổ chức lớn có thể dùng

nhiều tầng tường lửa hoặc tường lửa phân tán [Skoudis 2006], đặt tường lửa tại một điểm truy cập duy nhất vào mạng như Hình 8.34 giúp quản lý và thi hành chính sách truy cập an ninh dễ hơn.

- Chỉ lưu lượng được ủy quyền, theo chính sách an ninh cục bộ, mới được phép đi qua. Với mọi lưu lượng vào và ra mạng tổ chức đi qua tường lửa, tường lửa có thể hạn chế truy cập ở mức lưu lượng được phép.

- Bản thân tường lửa chống được xâm nhập. Tường lửa là thiết bị nối vào mạng. Nếu thiết kế hoặc cài đặt không đúng, nó có thể bị xâm phạm, khi đó chỉ tạo cảm giác an toàn sai lầm (còn tệ hơn không có tường lửa!).

Cisco và Check Point là hai nhà cung cấp tường lửa hàng đầu hiện nay. Bạn cũng dễ dàng tạo tường lửa (bộ lọc gói tin) từ máy Linux bằng iptables (phần mềm miền công cộng thường đi kèm Linux). Hơn nữa, như đã thảo luận ở Chương 4 và 5, tường lửa ngày nay thường triển khai trong bộ định tuyến và điều khiển từ xa qua mạng định nghĩa bằng phần mềm (SDN). Tường lửa có thể phân thành ba loại: bộ lọc gói tin truyền thống, bộ lọc có trạng thái và cổng ứng dụng. Ta lần lượt xem từng loại trong các tiểu mục sau. Hình 8.34 minh họa vị trí tường lửa giữa mạng được quản trị và thế giới bên ngoài.

![Hình 8.34](images/fig_8_34.png)

*Hình 8.34 ♦ Vị trí tường lửa giữa mạng được quản trị và thế giới bên ngoài*

Nhãn trên hình: Mạng được quản trị; Tường lửa; Internet công cộng.

### Bộ lọc gói tin truyền thống

Như Hình 8.34, tổ chức thường có bộ định tuyến cổng nối mạng nội bộ với ISP (và tới Internet công cộng rộng hơn). Mọi lưu lượng ra vào mạng nội bộ đi qua bộ định tuyến này, và tại đây diễn ra lọc gói tin. Bộ lọc gói tin xem xét từng datagram độc lập, quyết định datagram được phép đi qua hay phải bỏ dựa trên quy tắc do quản trị viên đặt. Quyết định lọc thường dựa trên:

- Địa chỉ IP nguồn hoặc đích

- Kiểu giao thức trong trường datagram IP: TCP, UDP, ICMP, OSPF, v.v.

- Cổng nguồn và cổng đích TCP hoặc UDP

- Các bit cờ TCP: SYN, ACK, v.v.

- Kiểu thông điệp ICMP

- Quy tắc khác nhau cho datagram ra và datagram vào mạng

- Quy tắc khác nhau cho các giao diện bộ định tuyến khác nhau

Quản trị viên mạng cấu hình tường lửa theo chính sách tổ chức. Chính sách có thể cân nhắc năng suất người dùng và mức dùng băng thông (bandwidth) cùng mối quan tâm an ninh của tổ chức. Bảng 8.5 liệt kê một số chính sách tổ chức có thể áp dụng và cách xử lý bằng bộ lọc gói tin. Ví dụ, nếu tổ chức không muốn bất kỳ kết nối TCP đến nào trừ máy chủ Web công cộng, nó có thể chặn mọi phân đoạn SYN TCP đến trừ các phân đoạn SYN TCP có cổng đích 80 và địa chỉ IP đích tương ứng máy chủ Web. Nếu tổ chức không muốn người dùng chiếm hết băng thông truy cập bằng ứng dụng radio Internet, nó có thể chặn mọi lưu lượng không quan trọng

**Bảng 8.5 ♦ Chính sách và quy tắc lọc tương ứng cho mạng tổ chức 130.207/16 với máy chủ Web tại 130.207.244.203**

| Chính sách | Cấu hình tường lửa |
| :--- | :--- |
| Không truy cập Web ra ngoài. | Bỏ mọi gói tin ra có địa chỉ IP bất kỳ, cổng 80. |
| Không kết nối TCP đến, trừ chỉ cho máy chủ Web công cộng của tổ chức. | Bỏ mọi gói SYN TCP đến trừ 130.207.244.203, cổng 80. |
| Ngăn Web-radio ăn hết băng thông khả dụng. | Bỏ mọi gói UDP đến — trừ gói DNS. |
| Ngăn mạng bị dùng cho tấn công từ chối dịch vụ smurf. | Bỏ mọi gói ping ICMP tới địa chỉ «broadcast» (ví dụ 130.207.255.255). |
| Ngăn mạng bị traceroute từ bên ngoài. | Bỏ mọi lưu lượng ICMP TTL hết hạn ra ngoài. |

UDP (vì radio Internet thường gửi qua UDP). Nếu tổ chức không muốn mạng nội bộ bị vẽ bản đồ (traceroute) từ bên ngoài, nó có thể chặn mọi thông điệp ICMP TTL hết hạn rời mạng tổ chức. Chính sách lọc có thể kết hợp địa chỉ và số cổng. Ví dụ, bộ định tuyến lọc có thể chuyển tiếp mọi datagram Telnet (cổng 23) trừ những datagram tới và từ danh sách địa chỉ IP cụ thể. Chính sách này cho phép kết nối Telnet tới và từ các máy chủ trong danh sách cho phép. Tiếc là, chính sách dựa trên địa chỉ bên ngoài không bảo vệ khỏi datagram bị giả mạo địa chỉ nguồn. Lọc cũng có thể dựa trên bit ACK TCP có được đặt hay không. Mẹo này rất hữu ích nếu tổ chức muốn máy chủ nội bộ kết nối tới máy chủ bên ngoài nhưng muốn ngăn máy chủ bên ngoài kết nối vào máy chủ nội bộ. Nhớ lại từ Mục 3.5, phân đoạn đầu tiên trong mọi kết nối TCP có bit ACK bằng 0, còn mọi phân đoạn khác trong kết nối có bit ACK bằng 1. Vì vậy, nếu tổ chức muốn ngăn máy khách bên ngoài khởi tạo kết nối tới máy chủ nội bộ, nó chỉ cần lọc mọi phân đoạn đến có bit ACK bằng 0. Chính sách này triệt tiêu mọi kết nối TCP bắt nguồn từ bên ngoài nhưng vẫn cho phép kết nối bắt nguồn từ trong. Quy tắc tường lửa được triển khai trong bộ định tuyến bằng danh sách kiểm soát truy cập (access control list), mỗi giao diện bộ định tuyến có danh sách riêng. Ví dụ danh sách kiểm soát truy cập cho tổ chức 222.22/16 cho ở Bảng 8.6. Danh sách này dành cho giao diện nối bộ định tuyến với ISP bên ngoài của tổ chức. Quy tắc áp dụng cho từng datagram đi qua giao diện từ trên xuống. Hai quy tắc đầu cùng cho phép người dùng nội bộ lướt Web: quy tắc đầu cho phép mọi gói TCP có cổng đích 80 ra khỏi mạng tổ chức; quy tắc thứ hai cho phép mọi gói TCP có cổng nguồn 80 và bit ACK được đặt vào mạng tổ chức. Lưu ý nếu nguồn bên ngoài cố thiết lập kết nối TCP với máy chủ nội bộ, kết nối sẽ bị chặn, kể cả khi cổng nguồn hoặc cổng đích là 80. Hai quy tắc sau cùng cho phép gói DNS ra và vào mạng tổ chức. Tóm lại, danh sách kiểm soát truy cập khá hạn chế này chặn mọi lưu lượng trừ lưu lượng Web do người trong tổ chức khởi tạo và lưu lượng DNS. [CERT Filtering 2012] cung cấp danh sách khuyến nghị lọc cổng/giao thức gói tin để tránh nhiều lỗ hổng an ninh đã biết trong ứng dụng mạng hiện có. Độc giả nhớ tốt có thể nhớ ta đã gặp danh sách kiểm soát truy cập tương tự Bảng 8.6 khi học chuyển tiếp khái quát ở Mục 4.4.3 Chương 4. Quả thật, ta đã cho ví dụ ở đó về cách quy tắc chuyển tiếp khái quát có thể dùng để xây tường lửa lọc gói tin.

**Bảng 8.6 ♦ Danh sách kiểm soát truy cập cho giao diện bộ định tuyến**

| hành động | địa chỉ nguồn | địa chỉ đích | giao thức | cổng nguồn | cổng đích | bit cờ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| allow | 222.22/16 | ngoài 222.22/16 | TCP | > 1023 | 80 | any |
| allow | ngoài 222.22/16 | 222.22/16 | TCP | 80 | > 1023 | ACK |
| allow | 222.22/16 | ngoài 222.22/16 | UDP | > 1023 | 53 | — |
| allow | ngoài 222.22/16 | 222.22/16 | UDP | 53 | > 1023 | — |
| deny | all | all | all | all | all | all |

### Bộ lọc gói tin có trạng thái

Trong bộ lọc gói tin truyền thống, quyết định lọc đưa ra trên từng gói độc lập. Bộ lọc có trạng thái thực sự theo dõi kết nối TCP và dùng kiến thức đó để quyết định lọc. Để hiểu bộ lọc có trạng thái, hãy xem lại danh sách kiểm soát truy cập ở Bảng 8.6. Dù khá hạn chế, danh sách ở Bảng 8.6 vẫn cho phép mọi gói đến từ bên ngoài có ACK = 1 và cổng nguồn 80 đi qua bộ lọc. Kẻ tấn công có thể dùng các gói như vậy để cố làm sập hệ thống nội bộ bằng gói sai dạng, thực hiện tấn công từ chối dịch vụ, hoặc vẽ bản đồ mạng nội bộ. Giải pháp ngây thơ là chặn luôn gói TCP ACK, nhưng cách đó sẽ ngăn người dùng nội bộ lướt Web. Bộ lọc có trạng thái giải quyết vấn đề này bằng cách theo dõi mọi kết nối TCP đang diễn ra trong bảng kết nối. Điều này khả thi vì tường lửa có thể quan sát đầu kết nối mới qua bắt tay ba bước (three-way handshake) (SYN, SYNACK và ACK); và nó có thể quan sát kết thúc kết nối khi thấy gói FIN cho kết nối đó. Tường lửa cũng có thể (theo hướng bảo thủ) coi kết nối đã kết thúc khi không thấy hoạt động nào trên kết nối trong, chẳng hạn, 60 giây. Ví dụ bảng kết nối cho tường lửa cho ở Bảng 8.7. Bảng này cho thấy hiện có ba kết nối TCP đang diễn ra, đều được khởi tạo từ trong tổ chức. Ngoài ra, bộ lọc có trạng thái thêm cột mới, «kiểm tra kết nối», vào danh sách kiểm soát truy cập, như

**Bảng 8.7 ♦ Bảng kết nối cho bộ lọc có trạng thái**

| địa chỉ nguồn | địa chỉ đích | cổng nguồn | cổng đích |
| :--- | :--- | :--- | :--- |
| 222.22.1.7 | 37.96.87.123 | 12699 | 80 |
| 222.22.93.2 | 199.1.205.23 | 37654 | 80 |
| 222.22.65.143 | 203.77.240.43 | 48712 | 80 |

cho ở Bảng 8.8. Lưu ý Bảng 8.8 giống hệt danh sách kiểm soát truy cập ở Bảng 8.6, chỉ khác là giờ nó chỉ ra phải kiểm tra kết nối cho hai quy tắc. Hãy đi qua vài ví dụ để thấy bảng kết nối và danh sách kiểm soát truy cập mở rộng phối hợp thế nào. Giả sử kẻ tấn công cố gửi gói sai dạng vào mạng tổ chức bằng datagram có cổng nguồn TCP 80 và cờ ACK được đặt. Giả thêm gói này có cổng nguồn 12543 và địa chỉ IP nguồn 150.23.23.155. Khi gói tới tường lửa, tường lửa kiểm tra danh sách kiểm soát truy cập ở Bảng 8.7, cho biết cũng phải kiểm tra bảng kết nối trước khi cho gói vào mạng tổ chức. Tường lửa kiểm tra bảng kết nối, thấy gói không thuộc kết nối TCP đang diễn ra, và từ chối gói. Ví dụ thứ hai: giả sử người dùng nội bộ muốn lướt một trang Web bên ngoài. Vì người dùng gửi phân đoạn TCP SYN trước, kết nối TCP của họ được ghi vào bảng kết nối. Khi máy chủ Web gửi gói trả lại (với bit ACK bắt buộc được đặt), tường lửa kiểm tra bảng và thấy có kết nối tương ứng đang diễn ra. Tường lửa do đó cho các gói đi qua, không cản trở hoạt động lướt Web của người dùng nội bộ.

### Cổng ứng dụng

Trong các ví dụ trên, ta thấy lọc ở mức gói cho phép tổ chức lọc thô dựa trên nội dung tiêu đề IP và TCP/UDP, gồm địa chỉ IP, số cổng và bit xác nhận. Nhưng nếu tổ chức muốn cung cấp dịch vụ Telnet cho tập hạn chế người dùng nội bộ

**Bảng 8.8 ♦ Danh sách kiểm soát truy cập cho bộ lọc có trạng thái**

| hành động | địa chỉ nguồn | địa chỉ đích | giao thức | cổng nguồn | cổng đích | bit cờ | kiểm tra kết nối |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| allow | 222.22/16 | ngoài 222.22/16 | TCP | > 1023 | 80 | any | |
| allow | ngoài 222.22/16 | 222.22/16 | TCP | 80 | > 1023 | ACK | X |
| allow | 222.22/16 | ngoài 222.22/16 | UDP | > 1023 | 53 | — | |
| allow | ngoài 222.22/16 | 222.22/16 | UDP | 53 | > 1023 | — | X |
| deny | all | all | all | all | all | all | |

(không phải theo địa chỉ IP)? Và nếu tổ chức muốn những người dùng đặc quyền như vậy tự xác thực trước khi được phép tạo phiên Telnet ra thế giới bên ngoài? Nhiệm vụ như vậy vượt khả năng bộ lọc truyền thống và có trạng thái. Thực tế, thông tin về danh tính người dùng nội bộ là dữ liệu tầng ứng dụng và không nằm trong tiêu đề IP/TCP/UDP. Để có an ninh tinh hơn, tường lửa phải kết hợp bộ lọc gói với cổng ứng dụng. Cổng ứng dụng nhìn xa hơn tiêu đề IP/TCP/UDP và đưa ra quyết định chính sách dựa trên dữ liệu ứng dụng. Cổng ứng dụng là máy chủ đặc thù ứng dụng mà mọi dữ liệu ứng dụng (vào và ra) phải đi qua. Nhiều cổng ứng dụng có thể chạy trên cùng một máy chủ, nhưng mỗi cổng là máy chủ riêng với tiến trình riêng. Để hiểu cổng ứng dụng, hãy thiết kế tường lửa chỉ cho phép tập hạn chế người dùng nội bộ Telnet ra ngoài và ngăn mọi máy khách bên ngoài Telnet vào trong. Chính sách như vậy có thể đạt bằng kết hợp bộ lọc gói tin (trong bộ định tuyến) và cổng ứng dụng Telnet, như Hình 8.35. Bộ lọc của bộ định tuyến được cấu hình chặn mọi kết nối Telnet trừ những kết nối bắt nguồn từ địa chỉ IP của cổng ứng dụng. Cấu hình lọc như vậy buộc mọi kết nối Telnet ra ngoài phải đi qua cổng ứng dụng. Xét người dùng nội bộ muốn Telnet ra thế giới bên ngoài. Người dùng trước hết phải thiết lập phiên Telnet với cổng ứng dụng. Ứng dụng chạy trên cổng, lắng nghe phiên Telnet đến, nhắc

![Hình 8.35](images/fig_8_35.png)

*Hình 8.35 ♦ Tường lửa gồm cổng ứng dụng và bộ lọc*

Nhãn trên hình: Cổng ứng dụng; Phiên Telnet máy chủ–cổng; Phiên Telnet cổng–máy chủ từ xa; Bộ định tuyến và bộ lọc.

người dùng nhập ID người dùng và mật khẩu. Khi người dùng cung cấp thông tin, cổng ứng dụng kiểm tra xem người dùng có quyền Telnet ra ngoài hay không. Nếu không, cổng chấm dứt kết nối Telnet từ người dùng nội bộ tới cổng. Nếu có quyền, cổng (1) nhắc người dùng tên máy chủ bên ngoài muốn kết nối, (2) thiết lập phiên Telnet giữa cổng và máy chủ bên ngoài, và (3) chuyển tiếp tới máy chủ bên ngoài mọi dữ liệu từ người dùng, và chuyển tiếp tới người dùng mọi dữ liệu từ máy chủ bên ngoài. Vậy cổng ứng dụng Telnet không chỉ ủy quyền người dùng mà còn đóng vai máy chủ Telnet và máy khách Telnet, chuyển tiếp thông tin giữa người dùng và máy chủ Telnet từ xa. Lưu ý bộ lọc sẽ cho phép bước 2 vì cổng khởi tạo kết nối Telnet ra ngoài.

**ẨN DANH VÀ QUYỀN RIÊNG TƯ**

Giả sử bạn muốn truy cập một trang Web gây tranh cãi (ví dụ trang nhà hoạt động chính trị) và bạn (1) không muốn lộ địa chỉ IP cho trang Web, (2) không muốn ISP cục bộ (có thể là ISP nhà hoặc văn phòng) biết bạn vào trang đó, và (3) không muốn ISP cục bộ thấy dữ liệu bạn trao đổi với trang. Nếu bạn dùng cách truyền thống kết nối thẳng tới trang Web không mã hóa, bạn thất bại cả ba mục tiêu. Dù dùng SSL, bạn vẫn thất bại hai mục đầu: địa chỉ IP nguồn của bạn có trong mọi datagram bạn gửi; và địa chỉ đích mọi gói bạn gửi dễ bị ISP cục bộ nghe lén (sniff). Để có quyền riêng tư và ẩn danh, bạn có thể dùng kết hợp máy chủ proxy (proxy server) đáng tin và SSL, như Hình 8.36. Với cách này, bạn trước hết tạo kết nối SSL tới proxy đáng tin. Sau đó bạn gửi, qua kết nối SSL này,

**LƯỢC SỬ TÌNH HUỐNG**

![Hình 8.36](images/fig_8_36.png)

*Hình 8.36 ♦ Cung cấp ẩn danh và quyền riêng tư bằng proxy*

Nhãn trên hình: Alice; Proxy ẩn danh hóa; SSL; Cleartext.

một yêu cầu HTTP cho trang tại site mong muốn. Khi proxy nhận yêu cầu HTTP được mã hóa SSL, nó giải mã yêu cầu và chuyển tiếp yêu cầu HTTP dạng rõ tới trang Web. Trang Web phản hồi proxy, proxy lại chuyển phản hồi cho bạn qua SSL. Vì trang Web chỉ thấy địa chỉ IP của proxy, không phải địa chỉ máy khách của bạn, bạn thực sự truy cập ẩn danh trang Web. Và vì mọi lưu lượng giữa bạn và proxy được mã hóa, ISP cục bộ không thể xâm phạm quyền riêng tư bằng cách ghi log site bạn vào hoặc ghi dữ liệu bạn trao đổi. Nhiều công ty hiện nay (ví dụ proxify.com) cung cấp dịch vụ proxy như vậy. Tất nhiên, trong giải pháp này proxy biết mọi thứ: biết địa chỉ IP của bạn và địa chỉ IP site bạn lướt; và nó thấy toàn bộ lưu lượng dạng rõ giữa bạn và trang Web. Giải pháp do đó chỉ tốt bằng độ đáng tin của proxy. Cách mạnh hơn, do dịch vụ ẩn danh và quyền riêng tư TOR thực hiện, là định tuyến lưu lượng qua chuỗi các máy chủ proxy không thông đồng [TOR 2020]. Cụ thể, TOR cho phép cá nhân độc lập đóng góp proxy vào pool proxy của TOR. Khi người dùng kết nối tới máy chủ bằng TOR, TOR chọn ngẫu nhiên (từ pool proxy) một chuỗi ba proxy và định tuyến mọi lưu lượng giữa máy khách và máy chủ qua chuỗi. Theo cách này, giả sử các proxy không thông đồng, không ai biết đã có giao tiếp giữa địa chỉ IP của bạn và trang Web đích. Hơn nữa, dù dạng rõ gửi giữa proxy cuối và máy chủ, proxy cuối không biết địa chỉ IP nào đang gửi và nhận dạng rõ.

Mạng nội bộ thường có nhiều cổng ứng dụng, ví dụ cổng cho Telnet, HTTP, FTP và thư điện tử. Thực tế, máy chủ thư của tổ chức (xem Mục 2.3) và bộ nhớ đệm Web là cổng ứng dụng. Cổng ứng dụng không phải không có nhược điểm. Thứ nhất, cần một cổng ứng dụng riêng cho mỗi ứng dụng. Thứ hai, phải trả giá hiệu năng vì mọi dữ liệu đều chuyển tiếp qua cổng. Điều này đặc biệt đáng lo khi nhiều người dùng hoặc ứng dụng dùng chung một máy cổng. Cuối cùng, phần mềm máy khách phải biết cách liên hệ cổng khi người dùng gửi yêu cầu, và phải biết cách báo cho cổng ứng dụng kết nối tới máy chủ bên ngoài nào.

## 8.9.2 Hệ thống phát hiện xâm nhập (IDS)

Ta vừa thấy bộ lọc gói tin (truyền thống và có trạng thái) kiểm tra các trường tiêu đề IP, TCP, UDP và ICMP khi quyết định gói nào được đi qua tường lửa. Tuy nhiên, để phát hiện nhiều kiểu tấn công, ta cần kiểm tra gói tin sâu (deep packet inspection), tức nhìn xa hơn trường tiêu đề vào dữ liệu ứng dụng thực tế mà gói mang. Như đã thấy ở Mục 8.9.1, cổng ứng dụng thường thực hiện kiểm tra gói tin sâu. Nhưng cổng ứng dụng chỉ làm điều đó cho một ứng dụng cụ thể.

Rõ ràng còn chỗ cho một thiết bị khác — thiết bị không chỉ xem tiêu đề mọi gói đi qua (như bộ lọc gói tin) mà còn thực hiện kiểm tra gói tin sâu (khác bộ lọc gói tin). Khi thiết bị quan sát gói đáng ngờ, hoặc chuỗi gói đáng ngờ, nó có thể ngăn các gói đó vào mạng tổ chức. Hoặc, vì hoạt động chỉ bị coi là đáng ngờ, thiết bị có thể vẫn cho gói đi qua nhưng gửi cảnh báo tới quản trị viên mạng, người có thể xem kỹ lưu lượng và hành động phù hợp. Thiết bị phát cảnh báo khi quan sát lưu lượng có khả năng độc hại gọi là hệ thống phát hiện xâm nhập (IDS). Thiết bị lọc bỏ lưu lượng đáng ngờ gọi là hệ thống ngăn chặn xâm nhập (IPS). Trong mục này ta học cả hai — IDS và IPS — vì khía cạnh kỹ thuật thú vị nhất của các hệ thống này là cách chúng phát hiện lưu lượng đáng ngờ (chứ không phải chúng gửi cảnh báo hay bỏ gói). Từ đây ta gọi chung hệ thống IDS và hệ thống IPS là hệ thống IDS. Một IDS có thể dùng để phát hiện nhiều kiểu tấn công, gồm vẽ bản đồ mạng (phát ra, ví dụ, từ nmap), quét cổng, quét ngăn xếp TCP, tấn công tràn băng thông từ chối dịch vụ, sâu và virus, tấn công lỗ hổng hệ điều hành và tấn công lỗ hổng ứng dụng. (Xem Mục 1.6 để khảo sát tấn công mạng.) Ngày nay, hàng nghìn tổ chức triển khai hệ thống IDS. Nhiều hệ thống triển khai là độc quyền, do Cisco, Check Point và nhà cung cấp thiết bị an ninh khác bán. Nhưng nhiều hệ thống IDS triển khai là hệ thống miền công cộng, như hệ thống IDS Snort rất phổ biến (ta sẽ thảo luận ngay). Một tổ chức có thể triển khai một hoặc nhiều cảm biến IDS trong mạng. Hình 8.37 cho thấy tổ chức có ba cảm biến IDS. Khi triển khai nhiều cảm biến, chúng thường phối hợp, gửi thông tin về hoạt động lưu lượng đáng ngờ tới bộ xử lý IDS trung tâm, thu thập và tích hợp thông tin và gửi báo động tới quản trị viên mạng khi thích hợp. Trong Hình 8.37, tổ chức chia mạng thành hai vùng: vùng an ninh cao, được bảo vệ bởi bộ lọc gói tin và cổng ứng dụng và được cảm biến IDS giám sát; và vùng an ninh thấp hơn — gọi là vùng phi quân sự hóa (demilitarized zone, DMZ) — chỉ được bảo vệ bởi bộ lọc gói tin nhưng cũng được cảm biến IDS giám sát. Lưu ý DMZ gồm máy chủ tổ chức cần giao tiếp với bên ngoài, như máy chủ Web công cộng và máy chủ DNS có thẩm quyền. Bạn có thể đang thắc mắc: tại sao nhiều cảm biến IDS? Sao không chỉ đặt một cảm biến IDS ngay sau bộ lọc gói tin (hoặc thậm chí tích hợp với bộ lọc) trong Hình 8.37? Ta sẽ thấy IDS không chỉ cần kiểm tra gói tin sâu mà còn phải so sánh từng gói đi qua với hàng chục nghìn «chữ ký»; đây có thể là lượng xử lý đáng kể, đặc biệt nếu tổ chức nhận gigabit/giây lưu lượng từ Internet. Đặt cảm biến IDS xa hơn về hạ nguồn, mỗi cảm biến chỉ thấy một phần lưu lượng tổ chức và dễ theo kịp hơn. Dù vậy, hệ thống IDS và IPS hiệu năng cao hiện có, và nhiều tổ chức thực tế chỉ cần một cảm biến gần bộ định tuyến truy cập.

Hệ thống IDS được phân rộng thành hệ thống dựa trên chữ ký (signature-based) hoặc dựa trên bất thường (anomaly-based). Hệ thống IDS dựa trên chữ ký duy trì cơ sở dữ liệu chữ ký tấn công rộng. Mỗi chữ ký là tập quy tắc liên quan hoạt động xâm nhập. Chữ ký có thể đơn giản là danh sách đặc trưng về một gói (ví dụ cổng nguồn và đích, kiểu giao thức và chuỗi bit cụ thể trong tải trọng gói), hoặc liên quan chuỗi gói. Chữ ký thường do kỹ sư an ninh mạng có kỹ năng nghiên cứu tấn công đã biết tạo. Quản trị viên mạng tổ chức có thể tùy chỉnh chữ ký hoặc thêm chữ ký riêng vào cơ sở dữ liệu. Vận hành, IDS dựa trên chữ ký ngửi (sniff) mọi gói đi qua, so sánh từng gói ngửi được với chữ ký trong cơ sở dữ liệu. Nếu gói (hoặc chuỗi gói) khớp chữ ký trong cơ sở dữ liệu, IDS phát cảnh báo. Cảnh báo có thể gửi qua e-mail tới quản trị viên mạng, gửi tới hệ thống quản lý mạng, hoặc chỉ ghi log để xem sau. Hình 8.37 minh họa tổ chức triển khai bộ lọc, cổng ứng dụng và cảm biến IDS.

![Hình 8.37](images/fig_8_37.png)

*Hình 8.37 ♦ Tổ chức triển khai bộ lọc, cổng ứng dụng và cảm biến IDS*

Nhãn trên hình: Internet; Máy chủ Web; Máy chủ FTP; Máy chủ DNS; Mạng nội bộ; Cổng ứng dụng; Vùng phi quân sự hóa; Bộ lọc; Chú thích: = cảm biến IDS.

Hệ thống IDS dựa trên chữ ký, dù triển khai rộng, có một số hạn chế. Quan trọng nhất, chúng cần kiến thức trước về tấn công để tạo chữ ký chính xác. Nói cách khác, IDS dựa trên chữ ký hoàn toàn mù với tấn công mới chưa được ghi nhận. Nhược điểm khác là dù khớp chữ ký, kết quả có thể không phải tấn công, dẫn tới báo động giả. Cuối cùng, vì mọi gói phải so với tập chữ ký rộng lớn, IDS có thể quá tải xử lý và thực tế không phát hiện nhiều gói độc hại. Hệ thống IDS dựa trên bất thường tạo hồ sơ lưu lượng khi quan sát lưu lượng vận hành bình thường. Sau đó nó tìm luồng gói bất thường về mặt thống kê, ví dụ tỷ lệ gói ICMP quá cao hoặc tăng theo cấp số nhân đột ngột của quét cổng và quét ping. Điểm hay của IDS dựa trên bất thường là không phụ thuộc kiến thức trước về tấn công đã có — tức có thể phát hiện tấn công mới, chưa được ghi chép. Mặt khác, phân biệt lưu lượng bình thường và lưu lượng bất thường về thống kê là bài toán cực khó. Đến nay, hầu hết triển khai IDS chủ yếu dựa trên chữ ký, dù một số có tính năng dựa trên bất thường.

### Snort

Snort là IDS miền công cộng, mã nguồn mở với hàng trăm nghìn triển khai hiện có [Snort 2012; Koziol 2003]. Nó chạy trên nền Linux, UNIX và Windows. Nó dùng giao diện ngửi chung libpcap, cũng được Wireshark và nhiều công cụ ngửi gói khác dùng. Nó dễ xử lý 100 Mbps lưu lượng; với tốc độ gigabit/giây, có thể cần nhiều cảm biến Snort. Để hiểu Snort, hãy xem ví dụ chữ ký Snort:

```
alert icmp $EXTERNAL_NET any -> $HOME_NET any (msg:"ICMP PING NMAP"; dsize: 0; itype: 8;)
```

Chữ ký này khớp mọi gói ICMP vào mạng tổ chức ($HOME_NET) từ bên ngoài ($EXTERNAL_NET), kiểu 8 (ping ICMP), và có tải trọng rỗng (dsize = 0). Vì nmap (xem Mục 1.6) tạo gói ping với đặc trưng cụ thể này, chữ ký được thiết kế để phát hiện quét ping nmap. Khi gói khớp chữ ký, Snort phát cảnh báo gồm thông điệp «ICMP PING NMAP». Có lẽ ấn tượng nhất về Snort là cộng đồng rộng lớn người dùng và chuyên gia an ninh duy trì cơ sở dữ liệu chữ ký. Thường chỉ vài giờ sau tấn công mới, cộng đồng Snort viết và phát hành chữ ký tấn công, rồi được tải bởi hàng trăm nghìn triển khai Snort rải khắp thế giới. Hơn nữa, dùng cú pháp chữ ký Snort, quản trị viên mạng có thể điều chỉnh chữ ký cho nhu cầu tổ chức bằng cách sửa chữ ký hiện có hoặc tạo chữ ký hoàn toàn mới.