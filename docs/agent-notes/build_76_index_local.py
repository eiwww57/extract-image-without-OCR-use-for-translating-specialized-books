# -*- coding: utf-8 -*-
"""Format the book index locally. No network translator."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(r"C:\Users\admin\Downloads\EPUB")
SEC = ROOT / "docs/agent-notes/76_index_sections"
OUT = ROOT / "output/computer-networking-top-down-8th/76_Index.md"

# Longer phrases first.
PHRASES = [
    ("carrier sense multiple access with collision detection (CSMA/CD)", "đa truy cập cảm nhận sóng mang có phát hiện va chạm (CSMA/CD)"),
    ("carrier sense multiple access (CSMA)", "đa truy cập cảm nhận sóng mang (CSMA)"),
    ("additive-increase, multiplicative-decrease (AIMD)", "tăng cộng giảm nhân (AIMD)"),
    ("Address Resolution Protocol (ARP)", "giao thức phân giải địa chỉ (ARP)"),
    ("Application Programming Interface (API)", "giao diện lập trình ứng dụng (API)"),
    ("Classless Interdomain Routing (CIDR)", "định tuyến liên miền không phân lớp (CIDR)"),
    ("Content Distribution Networks (CDNs)", "mạng phân phối nội dung (CDN)"),
    ("cyclic redundancy check (CRC)", "kiểm tra dư thừa tuần hoàn (CRC)"),
    ("Border Gateway Protocol (BGP)", "giao thức cổng biên (BGP)"),
    ("Advanced Encryption Standard", "chuẩn mã hóa nâng cao (AES)"),
    ("Authentication Header (AH) protocol", "giao thức tiêu đề xác thực (AH)"),
    ("active queue management (AQM)", "quản lý hàng đợi chủ động (AQM)"),
    ("autonomous system number (ASN)", "số hiệu hệ thống tự trị (ASN)"),
    ("autonomous systems (ASs)", "hệ thống tự trị (AS)"),
    ("access and mobility management function (AMF)", "chức năng quản lý truy cập và di động (AMF)"),
    ("access control lists", "danh sách kiểm soát truy cập (access control list)"),
    ("access networks", "mạng truy cập (access network)"),
    ("access points (AP)", "điểm truy cập (access point)"),
    ("active optical networks", "mạng quang chủ động (AON)"),
    ("acknowledgment number", "số xác nhận (acknowledgment number)"),
    ("acknowledgments", "xác nhận (acknowledgment)"),
    ("ad hoc networks", "mạng ad hoc"),
    ("application layer", "tầng ứng dụng (application layer)"),
    ("application-layer", "tầng ứng dụng (application-layer)"),
    ("bandwidth", "băng thông (bandwidth)"),
    ("base station", "trạm gốc (base station)"),
    ("best-effort", "nỗ lực tốt nhất (best-effort)"),
    ("broadcast address", "địa chỉ quảng bá (broadcast address)"),
    ("circuit switching", "chuyển mạch kênh (circuit switching)"),
    ("client-server", "máy khách–máy chủ (client-server)"),
    ("cloud computing", "điện toán đám mây (cloud computing)"),
    ("congestion avoidance", "tránh tắc nghẽn (congestion avoidance)"),
    ("congestion control", "kiểm soát tắc nghẽn (congestion control)"),
    ("congestion window", "cửa sổ tắc nghẽn (congestion window)"),
    ("connectionless", "không kết nối (connectionless)"),
    ("connection-oriented", "hướng kết nối (connection-oriented)"),
    ("control plane", "mặt phẳng điều khiển (control plane)"),
    ("data plane", "mặt phẳng dữ liệu (data plane)"),
    ("datagram", "datagram"),
    ("demultiplexing", "phân kênh (demultiplexing)"),
    ("digital signature", "chữ ký số (digital signature)"),
    ("distance-vector", "vectơ khoảng cách (distance-vector)"),
    ("end-point authentication", "xác thực điểm cuối (end-point authentication)"),
    ("error detection", "phát hiện lỗi (error detection)"),
    ("forwarding table", "bảng chuyển tiếp (forwarding table)"),
    ("forwarding", "chuyển tiếp (forwarding)"),
    ("frequency-division multiplexing", "dồn kênh phân chia theo tần số (FDM)"),
    ("hidden terminal", "thiết bị đầu cuối ẩn (hidden terminal)"),
    ("link layer", "tầng liên kết (link layer)"),
    ("link-state", "trạng thái liên kết (link-state)"),
    ("local area network", "mạng cục bộ (LAN)"),
    ("message integrity", "tính toàn vẹn thông điệp (message integrity)"),
    ("multiplexing", "dồn kênh (multiplexing)"),
    ("network layer", "tầng mạng (network layer)"),
    ("packet loss", "mất gói tin (packet loss)"),
    ("packet switching", "chuyển mạch gói tin (packet switching)"),
    ("propagation delay", "độ trễ lan truyền (propagation delay)"),
    ("public key", "khóa công khai (public key)"),
    ("queuing delay", "độ trễ hàng đợi (queuing delay)"),
    ("round-trip time", "thời gian khứ hồi (round-trip time)"),
    ("routing algorithm", "thuật toán định tuyến (routing algorithm)"),
    ("routing", "định tuyến (routing)"),
    ("socket", "socket"),
    ("store-and-forward", "lưu-và-chuyển-tiếp (store-and-forward)"),
    ("subnet", "mạng con (subnet)"),
    ("switching fabric", "kết cấu chuyển mạch (switching fabric)"),
    ("time-division multiplexing", "dồn kênh phân chia theo thời gian (TDM)"),
    ("transmission delay", "độ trễ truyền (transmission delay)"),
    ("transport layer", "tầng vận chuyển (transport layer)"),
    ("wireless LAN", "LAN vô tuyến (wireless LAN)"),
    ("See also", "Xem thêm"),
    ("versus", "so với"),
]


def apply_phrases(text: str) -> str:
    for src, dst in sorted(PHRASES, key=lambda p: len(p[0]), reverse=True):
        text = re.sub(re.escape(src), dst, text, flags=re.IGNORECASE)
    return text


def main() -> None:
    out_lines = [
        "# Chỉ mục",
        "",
        "Mục chỉ mục giữ số trang bản gốc. Thuật ngữ chính kèm tiếng Việt; tên riêng và từ chưa có trong từ điển chương giữ nguyên.",
        "",
    ]
    count = 0
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        path = SEC / f"{letter}.txt"
        if not path.exists():
            continue
        raw = path.read_text(encoding="utf-8").strip()
        if raw.startswith(f"{letter} "):
            raw = raw[2:].strip()
        if not raw:
            continue
        count += 1
        out_lines.append(f"## {letter}")
        out_lines.append("")
        out_lines.append(apply_phrases(raw))
        out_lines.append("")
    OUT.write_text("\n".join(out_lines), encoding="utf-8")
    print(f"wrote {OUT} letters={count} bytes={OUT.stat().st_size}")


if __name__ == "__main__":
    main()
