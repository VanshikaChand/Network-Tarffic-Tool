# 📶 Real-Time Network Traffic Analyzer using Python

A real-time network monitoring tool built with Python, PyShark, Scapy, and Matplotlib. This project captures network packets live, logs them into a CSV file, and visually displays protocol usage via dynamic bar charts.

---

## 🚀 Features

- 🔍 **Live Packet Capture** using `pyshark`
- 📊 **Real-Time Traffic Visualization** with `matplotlib`
- 📝 **CSV Logging** of captured packet details:
  - Timestamp
  - Source IP
  - Destination IP
  - Transport Protocol
  - Application Protocol
  - Packet Length
- ⚙️ **Multi-threaded Architecture**: Sniffing and visualization run in parallel
- 🧪 Compatible with most systems (Linux/Windows with correct interface)

---

## 🛠️ Tech Stack

- Python 3.x
- PyShark
- Scapy
- Matplotlib
- CSV
- Threading & AsyncIO

---

## 📦 Installation

1. **Clone the Repository:**

```bash
git clone https://github.com/yourusername/network-traffic-analyzer.git
cd network-traffic-analyzer
```

2. **Install Dependencies:**

```bash
pip install -r requirements.txt
```

---

## 🧾 requirements.txt

```
pyshark
scapy
matplotlib
```

---

## 🧪 How to Use

1. Open `network_sniffer.py` and update the `INTERFACE` variable:

```python
INTERFACE = "Wi-Fi"  # Or eth0 / wlan0 depending on your OS
```

2. Run the script:

```bash
python network_sniffer.py
```

3. A live-updating graph window will appear showing protocol usage.
4. All packet details will be saved in `network_traffic_log.csv`.

---

## 📂 Output

### 🔍 Sample CSV Log Entry:

```
Timestamp, Source IP, Destination IP, Transport Protocol, Application Protocol, Length
2025-08-01 14:30:01, 192.168.0.5, 142.250.64.78, TCP, HTTPS, 66
```

### 📊 Live Graph:

> ![The Graph](sample.png)

---

## ⚠️ Notes

- You may need admin/root privileges to capture packets on some systems.
- Make sure Wireshark is installed properly, as PyShark depends on `tshark`.

---

## 🙋‍♀️ Author

**Vanshika Chand**  
🎓 B.Tech CSE Student | 🔐 Cybersecurity & Forensics Enthusiast  
🌐 [LinkedIn](https://www.linkedin.com/in/vanshika-chand-b1a316324/)  
📧 vanshikachnad223@gmail.com

---

## ⭐ Contributions

Want to suggest features, raise bugs, or contribute enhancements?  
Feel free to open a pull request or issue.
