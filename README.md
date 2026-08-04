# Basic Network Sniffer 🔍

A lightweight, custom Python network monitoring tool built using the `Scapy` library. This tool captures live network traffic, inspects IPv4 packet headers, identifies transport layer protocols (TCP, UDP, ICMP), and extracts raw payload data for security auditing.

> **Note:** Developed as part of the **CodeAlpha Cybersecurity Internship (Task 1)**.

---

## 🚀 Features
- **Live Packet Capture:** Sniffs real-time traffic passing through network interfaces.
- **Header Inspection:** Displays Source IP, Destination IP, and Transport Protocol.
- **Payload Extraction:** Inspects raw packet data and measures payload size in bytes.
- **Memory Efficient:** Operates with `store=False` to process packets without overloading system RAM.

---

## 🛠️ Prerequisites & Installation

- **OS:** Linux (Kali Linux recommended) or Windows
- **Language:** Python 3.x
- **Dependency:** Scapy

Install required library:
```bash``

pip install scapy

**Usage**
Network raw socket sniffing requires Root/Administrator permissions.
Run the script with sudo:   sudo python3 network_sniffer.py


👤 Author
Muhammad Hannan Mujahid

**Tryhackme:**
https://tryhackme.com/p/NightFog

