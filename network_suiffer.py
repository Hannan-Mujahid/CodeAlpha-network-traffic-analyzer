#!/usr/bin/env python3
"""
===========================================================
 Project: Basic Network Sniffer
 Author: Muhammad Hannan
 Description: A Python packet capture tool built using Scapy
              to inspect IPv4, TCP, UDP, ICMP protocols and payloads.
===========================================================
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def process_network_packet(packet):
    # Sirf IP Packets ko filter aur analyze karein
    if IP in packet:
        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        protocol_type = packet[IP].proto

        # Protocol Identification
        protocol_name = "Other Protocol"
        if TCP in packet:
            protocol_name = "TCP"
        elif UDP in packet:
            protocol_name = "UDP"
        elif ICMP in packet:
            protocol_name = "ICMP"

        # Terminal Output Formatting
        print("=" * 50)
        print(f" [!] NEW PACKET DETECTED")
        print(f" [+] Source IP      : {source_ip}")
        print(f" [+] Destination IP : {destination_ip}")
        print(f" [+] Protocol       : {protocol_name}")

        # Payload Extraction
        if packet.haslayer(Raw):
            raw_payload = packet[Raw].load
            print(f" [+] Data Size      : {len(raw_payload)} bytes")
            print(f" [+] Payload Sample : {raw_payload[:40]}...")

def main():
    print("=" * 50)
    print("      CODEALPHA CYBERSECURITY INTERNSHIP TASK 1      ")
    print("            CUSTOM NETWORK PACKET SNIFFER            ")
    print("=" * 50)
    print("[*] Starting packet capture session...")
    print("[*] Press Ctrl+C at any time to stop sniffing.\n")

    # Live Traffic Capture Engine
    sniff(prn=process_network_packet, store=False)

if __name__ == "__main__":
    main()
