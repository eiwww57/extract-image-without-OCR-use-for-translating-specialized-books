# Kurose — Computer Networking: A Top-Down Approach, 8th

- Slug: `computer-networking-top-down-8th`
- Nguồn: `computer-networking-a-top-down-approach-8th-edition.pdf` (775 trang, 8 chương).
- Raw: `raw/computer-networking-top-down-8th/` — 77 file theo mục lục cấp 2. Câu thường bị cắt sang file mục kế tiếp; khi dịch phải giữ nguyên mảnh đầu/cuối để ghép lại.
- Ảnh: đủ sẵn trong `output/computer-networking-top-down-8th/images/` — **không** trích xuất thêm.
- Subagent dịch: **composer-2.5** (Gemini 3.8 và Hydrogen không nằm trong quota tuần).

## Đã dịch (local)

### Chương 1
- `02_1_Computer_Networks_and_the_Internet.md`
- `03_11_What_Is_the_Internet.md`
- `04_12_The_Network_Edge.md`
- `05_13_The_Network_Core.md` (Hình 1.10–1.15)
- `06_14_Delay_Loss_and_Throughput_in_Packet_Switched.md` (Hình 1.16–1.20)
- `07_15_Protocol_Layers_and_Their_Service_Models.md` (Hình 1.21–1.24)
- `08_16_Networks_Under_Attack.md` (Hình 1.25)
- `09_17_History_of_Computer_Networking_and_the_Intern.md` (Hình 1.26)
- `10_18_Summary.md` (1.8, R1–R28, P1–P34, Wireshark, Kleinrock; Hình 1.27–1.28)

### Chương 2 (đang)
- `11_2_Application_Layer.md`
- `12_21_Principles_of_Network_Applications.md` (Hình 2.1–2.5; câu cuối cắt sang 13)
- `13_22_The_Web_and_HTTP.md` (mục 2.2, Hình 2.6–2.13)
- `14_23_Electronic_Mail_in_the_Internet.md` (mục 2.3, Hình 2.14–2.15)
- `15_24_DNSThe_Internets_Directory_Service.md` (2.3.3 còn lại + mục 2.4, Hình 2.16–2.21)
- `16_25_Peer_to_Peer_File_Distribution.md` (đuôi DNS + mục 2.5, Hình 2.22–2.24)
- `17_26_Video_Streaming_and_Content_Distribution_Netw.md` (đuôi BitTorrent + mục 2.6, Hình 2.25–2.26)
- `18_27_Socket_Programming_Creating_Network_Applicati.md` (đuôi Netflix/YouTube + mục 2.7, Hình 2.27–2.29)

### Chương 3
- `20_3_Transport_Layer.md` (mở đầu chương)
- `21_31_Introduction_and_Transport_Layer_Services.md` (mục 3.1, Hình 3.1)
- `22_32_Multiplexing_and_Demultiplexing.md` (mục 3.2, Hình 3.2–3.5)
- `23_33_Connectionless_Transport_UDP.md` (mục 3.3, Hình 3.6–3.7)
- `24_34_Principles_of_Reliable_Data_Transfer.md` (mục 3.4, Hình 3.8–3.27)
- `25_35_Connection_Oriented_Transport_TCP.md` (mục 3.5)
- `26_36_Principles_of_Congestion_Control.md` (mục 3.6, Hình 3.43–3.49)
- `27_37_TCP_Congestion_Control.md` (mục 3.7, Hình 3.49–3.57)
- `28_38_Evolution_of_transport_layer_functionality.md` (mục 3.8, Hình 3.58)
- `29_39_Summary.md` (mục 3.9 + bài tập)
- `19_28_Summary.md` (2.8, R1–R27, P1–P32, socket, Wireshark, Berners-Lee)

### Chương 4
- `30_4_The_Network_Layer_Data_Plane.md` (mở đầu chương)
- `31_41_Overview_of_Network_Layer.md` (mục 4.1, Hình 4.1–4.3)
- `32_42_Whats_Inside_a_Router.md` (mục 4.2, Hình 4.4–4.15)
- `33_43_The_Internet_Protocol_IP_IPv4_Addressing_IPv6.md` (mục 4.3, Hình 4.16–4.27)
- `34_44_Generalized_Forwarding_and_SDN.md` (mục 4.4, Hình 4.28–4.30)
- `35_45_Middleboxes.md` (mục 4.5, Hình 4.31)
- `36_46_Summary.md` (mục 4.6 + bài tập + Cerf)

### Chương 5
- `37_5_The_Network_Layer_Control_Plane.md` (mở đầu chương)
- `38_51_Introduction.md` (mục 5.1, Hình 5.1–5.2)
- `39_52_Routing_Algorithms.md` (mục 5.2, Hình 5.3–5.7)
- `40_53_Intra_AS_Routing_in_the_Internet_OSPF.md` (mục 5.3)
- `41_54_Routing_Among_the_ISPs_BGP.md` (mục 5.4, Hình 5.8–5.13)
- `42_55_The_SDN_Control_Plane.md` (mục 5.5)
- `43_56_ICMP_The_Internet_Control_Message_Protocol.md` (mục 5.6, Hình 5.19)
- `44_57_Network_Management_SNMP_and_NETCONFYANG.md` (mục 5.7, Hình 5.20–5.22)
- `45_58_Summary.md` (mục 5.8 + bài tập + Rexford)

### Chương 6
- `46_6_The_Link_Layer_and_LANs.md` (mở đầu chương)
- `47_61_Introduction_to_the_Link_Layer.md` (mục 6.1, Hình 6.1)
- `48_62_Error_Detection_and_Correction_Techniques.md` (mục 6.2, Hình 6.2–6.7)
- `49_63_Multiple_Access_Links_and_Protocols.md` (mục 6.3, Hình 6.8–6.14)
- `50_64_Switched_Local_Area_Networks.md` (mục 6.4, Hình 6.15–6.27)
- `51_65_Link_Virtualization_A_Network_as_a_Link_Layer.md` (mục 6.5, Hình 6.28–6.29)
- `52_66_Data_Center_Networking.md` (mục 6.6, Hình 6.30–6.31)
- `53_67_Retrospective_A_Day_in_the_Life_of_a_Web_Page.md` (mục 6.7, Hình 6.32)
- `54_68_Summary.md` (mục 6.8 + bài tập + Greenberg)

### Chương 7
- `55_7_Wireless_and_Mobile_Networks.md` (mở đầu chương)
- `56_71_Introduction.md` (mục 7.1, Hình 7.1–7.2)
- `57_72_Wireless_Links_and_Network_Characteristics.md` (mục 7.2, Hình 7.3–7.6)
- `58_73_Wireless_LANs.md` (mục 7.3, Hình 7.6–7.16)
- `59_74_Cellular_Networks_4G_and_5G.md` (mục 7.4, Hình 7.17–7.23)
- `60_75_Mobility_Management_Principles.md` (đuôi 5G + mục 7.5)
- `61_76_Mobile_Management_in_Practice.md` (mục 7.6, Hình 7.28–7.30)
- `62_77_Wireless_and_Mobility_Impact_on_Higher_Layer.md` (mục 7.7)
- `63_78_Summary.md` (mục 7.8 + bài tập + Estrin)

### Chương 8
- `64_8_Security_in_Computer_Networks.md` (mở đầu chương)
- `65_81_What_Is_Network_Security.md` (mục 8.1, Hình 8.1)
- `66_82_Principles_of_Cryptography.md` (mục 8.2, Hình 8.2–8.6)
- `67_83_Message_Integrity_and_Digital_Signatures.md` (mục 8.3, Hình 8.7–8.14)
- `68_84_End_Point_Authentication.md` (mục 8.4, Hình 8.14–8.18)
- `69_85_Securing_E_Mail.md` (mục 8.5)
- `70_86_Securing_TCP_Connections_TLS.md` (mục 8.6, Hình 8.23–8.26)
- `71_87_Network_Layer_Security_IPsec_and_Virtual_Priv.md` (mục 8.7, Hình 8.27–8.29)
- `72_88_Securing_Wireless_LANs_and_4G5G_Cellular_Netw.md` (mục 8.8, Hình 8.30–8.33)
- `73_89_Operational_Security_Firewalls_and_Intrusion.md` (mục 8.9, Hình 8.34–8.37)
- `74_810_Summary.md` (mục 8.10 + bài tập + Bellovin)
- `75_References.md` (574 mục, giữ nguyên tên bài)
- `76_Index.md` (chỉ mục A–Z; thuật ngữ chính có tiếng Việt, số trang giữ nguyên)

## Đã gộp

- `output/computer-networking-top-down-8th/computer-networking-top-down-8th_VI.md` (77 chương, ảnh trỏ `images/fig_*.png`)

## Đang dịch

Không. 77/77 đã gộp.

## Tiếp theo

- Xong 29 và 31, rồi tiếp các mục 4.2 trở đi.
- Khi `book_pipeline.py status` là 77/77: gắn ảnh (postprocess, không trích ảnh mới) và merge thành `computer-networking-top-down-8th_VI.md`.
