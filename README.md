 SOC Automation Project 🚨

 📌 Overview

This project is a simple **SOC (Security Operations Center) automation tool** built using Python.
It detects brute force login attempts from logs and sends real-time alerts via Telegram.



 ⚙️ Features

* Detects brute force attacks from log files
* Counts failed login attempts per IP
* Generates structured security alerts
* Sends real-time notifications via Telegram bot
* Clean and SOC-style formatted output


## 📁 Project Structure


soc-automation/
│
├── logs.txt        # Sample log file
├── detector.py     # Main detection logic
└── alert.py        # Alert system (Telegram integration)



🚀 How It Works

1. Reads logs from `logs.txt`
2. Extracts IP addresses with failed login attempts
3. Checks if attempts exceed threshold
4. Generates a security alert
5. Sends alert via Telegram


 📦 Installation

Install required dependency:

`bash
pip install requests


 ▶️ Run the Project

`bash
python detector.py


 🔐 Alert Example


🚨 Security Alert 🚨
Time: 2026-05-28 10:30:12
Alert Type: Brute Force Attack
Severity: HIGH

IP Address: 192.168.1.10
Failed Attempts: 6



 🧠 Skills Demonstrated

* Log analysis
* Threat detection logic
* SOC automation basics
* Python scripting
* Security alerting systems


 📌 Future Improvements

* Add GeoIP tracking
* Add dashboard (SIEM-like interface)
* Support multiple attack types
* Integrate threat intelligence APIs


 👨‍💻 Author

George Botrs
  SOC / Cybersecurity Enthusiast
