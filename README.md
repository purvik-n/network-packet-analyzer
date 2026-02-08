# Python Network Packet Analyzer (Educational)

A strictly ethical, educational tool to demonstrate how network packet sniffing works using Python and Scapy. This project captures **local** network traffic and displays protocol metadata (IPs, Protocol type) without inspecting or storing payloads.

**⚠️ ETHICAL & LEGAL WARNING ⚠️**
> **This tool is for EDUCATIONAL purposes ONLY.**
> - Unauthorized packet sniffing on networks you do not own or have permission to audit is ILLEGAL and unethical.
> - This program does NOT store, decrypt, or manipulate traffic.
> - The user strictly assumes all responsibility for the use of this software.

---

## 📌 Project Overview
The goal of this project is to provide a safe, legal environment to learn about:
- **TCP/IP Stack**: Observing how devices communicate.
- **Network Visibility**: Understanding what data flows through a network interface.
- **Python Scapy**: Using Python for network automation and analysis.
- **Defensive Security**: Recognizing how network monitoring tools operate.

## 🛠️ How It Works
1.  **Permission Check**: The script verifies it is running with Administrator/Root privileges (required for raw socket access).
2.  **Packet Capture**: Uses `scapy` to sniff packets on the default network interface.
3.  **Parsing**: Extracts the **Source IP**, **Destination IP**, and **Protocol** (TCP/UDP/ICMP).
4.  **Display**: Prints a real-time summary to the console.
5.  **Shutdown**: Stops gracefully when `CTRL+C` is pressed.

**Note:** No packet payloads (data) are read, stored, or displayed.

## 📂 Project Structure
```
network-packet-analyzer/
│
├── src/
│   ├── __init__.py
│   └── packet_analyzer.py    # Core sniffing logic
│
├── assets/
│   └── screenshots/          # (Placeholders for demo images)
│
├── main.py                   # Entry point (CLI, Admin check)
├── requirements.txt          # Python dependencies
├── .gitignore                # Git ignore rules
└── README.md                 # Documentation
```

## 🚀 Installation & Usage

### Prerequisites
- Python 3.x
- Administrator / Root access

### 1. Clone the Repository
```bash
git clone https://github.com/purvik-n/network-packet-analyzer.git
cd network-packet-analyzer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Analyzer
**Windows (Run as Administrator):**
```bash
python main.py
```

**Linux / macOS (Run with sudo):**
```bash
sudo python3 main.py
```

---

## 📊 Sample Output
```
    _   _      _                      _      
   | \ | |    | |                    | |     
   ... (Banner) ...
                                    | |    
      PACKET ANALYZER (EDUCATIONAL) |_|    

============================================================
⚠️  ETHICAL & LEGAL WARNING ⚠️
============================================================
...
[?] Do you accept the ethical terms? (y/n): y

[*] Starting Packet Capture...
[*] Press CTRL+C to stop.

Source IP            | Destination IP       | Protocol  
------------------------------------------------------------
192.168.1.5          | 142.250.180.14       | TCP       
142.250.180.14       | 192.168.1.5          | TCP       
192.168.1.5          | 8.8.8.8              | UDP       
```

## 🧠 Educational Concepts

### Protocols Explained
- **TCP (Transmission Control Protocol)**: Reliable, connection-oriented communication (e.g., Web browsing).
- **UDP (User Datagram Protocol)**: Fast, connectionless communication (e.g., Streaming, DNS).
- **ICMP (Internet Control Message Protocol)**: Diagnostics and error reporting (e.g., Ping).

### Safety Restrictions
This tool is deliberately limited:
- **No Payload Inspection**: Does not show what is inside the packet (passwords, messages, etc.).
- **No PCAP Storage**: Packets are processed in RAM and discarded immediately.
- **Local Only**: Does not support promiscuous mode explicitly (relies on default OS behavior).

---

## 🛡️ License & Disclaimer
This project is open-source for educational use. The author implies no liability for damages or legal issues resulting from the use of this code. **Use responsibly.**
