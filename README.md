# Network Intrusion Detection System (NIDS)

## Project Overview
A Python-based network intrusion detection system that monitors TCP traffic and identifies suspicious network activity.

## Features
- Real-time TCP traffic monitoring.
- Source and destination IP address tracking.
- Detection of repeated connections.
- Security alerts for suspicious activity.
- Automatic security alert logging.

## Technologies
- Python
- Scapy
- Linux (Ubuntu)
- WSL2

## Project Structure
```text
network-intrusion-detection/
├── nids.py
├── security_alerts.log
├── README.md
└── venv/
How To Run
Activate the virtual environment:
source venv/bin/activate

Run the detection system:
sudo ./venv/bin/python nids.py


Testing
The system was tested using generated TCP traffic and Scapy packet capture.
Security Alerts
Suspicious activity is recorded automatically in security_alerts.log.
