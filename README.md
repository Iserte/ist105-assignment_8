# 🧪 IST105 Assignment #8 — Network Automation Web App

## Overview
This Django-based web application simulates DHCPv4 and DHCPv6 IP address assignment using user-provided MAC addresses. It applies bitwise operations to manipulate MAC values and stores all lease transactions in a MongoDB database hosted on a separate EC2 instance.

---

## 🚀 Features
- Input form for MAC address and DHCP version
- Validation of MAC format and DHCP type
- Dynamic IP assignment:
  - DHCPv4: from `192.168.1.0/24`
  - DHCPv6: via EUI-64 under `2001:db8::/64`
- Bitwise operations:
  - Toggle 7th bit of MAC (universal/local)
  - Check if MAC byte sum is odd/even
- Lease tracking with consistent IP reuse
- MongoDB integration for persistent storage
- Lease viewer page displaying all records

---

## 🛠️ Technologies
- Python 3
- Django (hosted on EC2 Amazon Linux)
- PyMongo
- MongoDB (hosted on EC2 Ubuntu)
- HTML/CSS (basic styling)