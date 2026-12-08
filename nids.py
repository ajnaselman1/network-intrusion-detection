from scapy.all import sniff, IP, TCP
from collections import defaultdict
from datetime import datetime

connection_count = defaultdict(int)

def detect_intrusion(packet):
    if IP in packet and TCP in packet:
        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        destination_port = packet[TCP].dport

        connection_count[source_ip] += 1

        print(f"[NETWORK] {source_ip} -> {destination_ip}:{destination_port}")

        if connection_count[source_ip] >= 20:
            print("\n[SECURITY ALERT]")
            print(f"Suspicious activity detected from {source_ip}")
            print("Possible port scanning activity!\n")

            with open("security_alerts.log", "a") as log:
                log.write(
                    f"{datetime.now()} - "
                    f"Suspicious activity from {source_ip}\n"
                )

print("===================================")
print(" NETWORK INTRUSION DETECTION SYSTEM")
print("===================================")
print("Monitoring network traffic...")

sniff(iface="eth0", filter="tcp", prn=detect_intrusion, store=False)
