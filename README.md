# 🛡️ WiFiShield — Advanced WiFi Security Auditor

<div align="center">

[![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](#license)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D4.svg)](#requirements)
[![Ethical](https://img.shields.io/badge/purpose-Educational-orange.svg)](#-disclaimer)

A comprehensive, Python-based WiFi security auditing and **active defense system** built for ethical hacking professionals and students.

[Features](#-core-features) • [Installation](#-installation) • [Usage](#-usage) • [Testing](#-attack-simulations) • [Architecture](#-project-structure)

</div>

---

## 📖 Overview

**WiFiShield** is an advanced WiFi security assessment tool that combines passive scanning, active threat detection, and real-time mitigation capabilities. Designed for professionals conducting authorized security audits, it identifies vulnerabilities in wireless networks and provides actionable recommendations.

Built for the **CNC 421: Ethical Hacking & Penetration Testing** course, all concepts are grounded in:
- 📚 *Hands-On Ethical Hacking and Network Defense, 3rd Edition* — Chapter 11
- 🎓 Lectures on Wireless Network Security & MitM Attack Techniques

---

## ✨ Core Features & Lecture Mapping

### Security Assessment Modules

| Module | Detection Type | Lecture Reference |
|--------|---|---|
| 📡 **AP Scanner** | SSID, BSSID, channel, signal strength, encryption type | Wardriving / Network Stumbler (Ch.11) |
| 🔐 **Encryption Auditor** | WEP, TKIP, WPA2-AES classification | Ch.11: RC4 → TKIP → CCMP/AES Evolution |
| 📛 **Default SSID Detector** | Vendor default identification (Linksys, Tsunami, MSNHOME) | Table 11-1: Identifiable Networks |
| 📢 **SSID Broadcast Checker** | Broadcast status and visibility assessment | Figure 11-8: SSID Broadcast Security |
| ⚠️ **WPS Vulnerability Detector** | WPS enabled flag (Reaver attack vector) | Ch.11 p.75: Reaver PIN Brute-Force |
| 🖥️ **MAC Whitelist Advisor** | ARP table device audit & trusted device tracking | Countermeasures: Device Authentication |
| 🎭 **Evil Twin Detector** | Rogue AP identification via SSID impersonation | Evil Twin / Man-in-the-Middle Reconnaissance |
| 🚫 **Deauth Attack Detector** | DoS detection via Windows Event Log parsing | Wi-Fi Disassociation Attacks (802.11) |
| 🔀 **ARP Spoofing/MitM Detector** | ARP poisoning detection & duplicate MAC tracking | Lecture 8: Man-in-the-Middle Attacks |
| 📊 **Security Score Report** | 0–100 composite score with HTML export | Integrated Risk Assessment |

---

## 🚀 Quick Start

### System Requirements

| Requirement | Details |
|---|---|
| **OS** | Windows 10/11 |
| **Python** | 3.8 or higher |
| **Privileges** | Administrator (required) |
| **Dependencies** | `rich`, `jinja2`, `scapy`, `numpy`, `tensorflow` |
| **Network** | Active WiFi adapter |

### Installation

1. **Clone the repository**
   ```powershell
   git clone https://github.com/Mo3zeid/Ethical-Hacking-wifishield.git
   cd Ethical-Hacking-wifishield
   ```

2. **Create virtual environment (recommended)**
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run as Administrator**
   ```powershell
   python main.py
   ```

### Main Menu

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    WiFiShield Dashboard
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[1] Run Full Security Audit
[2] Manage MAC Whitelist  
[3] Generate HTML Report
[4] Exit
```

---

## 📊 Security Scoring System

Each access point receives a **0–100 security score** based on detected vulnerabilities:

| Vulnerability | Risk Level | Points Deducted | Mitigation |
|---|---|---|---|
| WEP or Open Encryption | 🔴 CRITICAL | −40 pts | Migrate to WPA2/WPA3 |
| TKIP Encryption | 🟠 HIGH | −20 pts | Update to CCMP/AES |
| Default Vendor SSID | 🟠 HIGH | −15 pts | Change default SSID |
| WPS Enabled | 🟡 MEDIUM | −15 pts | Disable WPS feature |
| SSID Broadcast Enabled | 🟡 MEDIUM | −10 pts | Hide SSID broadcast |
| Weak Signal (`<-70dBm`) | 🔵 LOW | −5 pts | Improve AP placement |

**Score Interpretation:**
- **90–100**: ✅ Excellent — Well-configured network
- **70–89**: 🟢 Good — Minor improvements recommended
- **50–69**: 🟡 Fair — Security concerns present
- **Below 50**: 🔴 Poor — Immediate action required

---

## 🧪 Attack Simulations

### For Testing & Demonstrations

WiFiShield includes simulation scripts to demonstrate detection capabilities on **your own network** (educational purposes only).

#### 1. ARP Spoofing / Man-in-the-Middle Attack

**How it works:** Simulates ARP cache poisoning to redirect traffic through a fake gateway.

**To run:**
```powershell
# Terminal 1 (Run WiFiShield normally)
python main.py

# Terminal 2 (Administrator)
python simulate_arp_spoof.py
```

**To test detection:**
- In WiFiShield, select `[1] Run Full Security Audit`
- Detection will flag: `⚠️ CRITICAL — Duplicate MAC Address Detected`
- Mitigation: Auto-flush ARP cache (with permission)

#### 2. Deauthentication (DoS) Attack

**How it works:** Forces rapid Wi-Fi disconnections to simulate denial-of-service attack.

**To run:**
```powershell
# Terminal 1 (Run WiFiShield normally)
python main.py

# Terminal 2 (Administrator)
.\simulate_deauth.ps1
```

**To test detection:**
- After script completes, reconnect to WiFi
- In WiFiShield, select `[1] Run Full Security Audit`
- Detection will flag: `⚠️ CRITICAL — Deauthentication Attack Detected`
- Event Log parsing shows rapid disconnection events (ID: 11004)

#### 3. Evil Twin (Rogue AP) Detection

**How it works:** Identifies duplicate SSIDs broadcasting from different BSSIDs.

**To test manually:**
- Create a second WiFi network with identical SSID (using USB adapter)
- Run full audit
- WiFiShield detects multiple BSSIDs with same SSID
- Flag: `🎭 Evil Twin Detected`

---

## 🗂️ Project Architecture

### Directory Structure

```
Ethical-Hacking-wifishield/
│
├── main.py                      # CLI entry point & interactive dashboard
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── AI_MODELS_DOCUMENTATION.md  # ML model specifications
├── walkthrough.md              # Detailed usage guide
│
├── run_wifishield.sh           # Linux/macOS launch script
├── simulate_arp_spoof.py       # ARP poisoning simulation
├── simulate_arp_spoof.ps1      # PowerShell ARP simulation
├── simulate_deauth.ps1         # Deauth attack simulation
├── simulate_evil_twin.py       # Evil Twin simulation
│
├── data/
│   ├── default_ssids.json      # Vendor default SSID database (Table 11-1)
│   └── mac_whitelist.json      # Trusted MAC address registry
│
├── modules/
│   ├── scanner.py              # WiFi AP discovery & enumeration
│   ├── encryption_audit.py     # WEP/TKIP/WPA2/WPA3 classification
│   ├── evil_twin_detector.py   # Rogue AP identification
│   ├── arp_spoof_detector.py   # ARP poisoning detection
│   ├── deauth_detector.py      # Event log DoS detection
│   ├── ssid_checker.py         # SSID broadcast & vendor DB matching
│   ├── wps_detector.py         # WPS vulnerability assessment
│   ├── mac_auditor.py          # ARP table & whitelist validation
│   ├── scorer.py               # 0–100 security score calculation
│   └── report_gen.py           # HTML report generation
│
├── ai_models/
│   ├── threat_classifier.h5    # TensorFlow anomaly detection model
│   └── pattern_recognizer.pkl  # Scikit-learn attack pattern ML
│
└── templates/
    └── report.html             # Dark-mode Jinja2 HTML report template
```

### Module Dependencies

```
main.py
  ├── scanner.py
  ├── encryption_audit.py
  ├── evil_twin_detector.py
  ├── arp_spoof_detector.py
  ├── deauth_detector.py
  ├── ssid_checker.py
  ├── wps_detector.py
  ├── mac_auditor.py
  ├── scorer.py
  └── report_gen.py
        └── templates/report.html
```

---

## 📦 Tech Stack

| Component | Version | Purpose |
|---|---|---|
| **Python** | 3.8+ | Core programming language |
| **Rich** | Latest | Terminal UI & colored output |
| **Jinja2** | Latest | HTML report templating |
| **Scapy** | Latest | Packet crafting & ARP analysis |
| **NumPy** | Latest | Numerical computation |
| **TensorFlow** | Latest | Machine learning threat detection |

---

## 📖 Usage Guide

### Full Security Audit Workflow

1. **Launch WiFiShield**
   ```powershell
   python main.py
   ```

2. **Select Full Audit** (Option 1)
   - Scanning WiFi networks...
   - Analyzing encryption protocols...
   - Checking for known vulnerabilities...
   - Scanning for active threats...

3. **Review Results**
   - Risk dashboard displayed in terminal
   - Individual AP scores and findings
   - Threat alerts and recommendations

4. **Generate Report** (Option 3)
   - Creates `wifishield_report_[timestamp].html`
   - Dark-mode professional report
   - Charts and detailed findings

### MAC Whitelist Management (Option 2)

1. Define trusted devices (MAC addresses)
2. Scanner will flag unfamiliar devices on network
3. Stored in `data/mac_whitelist.json`

---

## ⚠️ Important Disclaimer

**This tool is strictly for educational and authorized security testing purposes only.**

### Legal Requirements:
- ✅ Only audit networks you own or have **explicit written permission** to test
- ✅ Follow all applicable laws and regulations in your jurisdiction
- ✅ Do not use for unauthorized access or malicious purposes
- ✅ Report findings responsibly to network owners

**By using this tool, you accept full legal responsibility for your actions.**

---

## 🔬 Advanced Usage

### Custom Configuration

Edit `modules/scanner.py` to adjust:
- Scan timeout duration
- Signal strength thresholds
- Detection sensitivity

### Machine Learning Models

The `ai_models/` directory contains pre-trained models for advanced threat detection. See `AI_MODELS_DOCUMENTATION.md` for details.

### Integration

WiFiShield can be integrated into larger security frameworks via Python API:

```python
from modules.scanner import WiFiScanner
from modules.scorer import SecurityScorer

scanner = WiFiScanner()
networks = scanner.scan()
scorer = SecurityScorer()
scores = scorer.calculate_scores(networks)
```

---

## 📚 Educational Resources

| Resource | Content |
|---|---|
| **walkthrough.md** | Detailed step-by-step usage guide |
| **AI_MODELS_DOCUMENTATION.md** | ML model training & accuracy metrics |
| **simulate_*.py / .ps1** | Attack simulation code walkthroughs |

### Course References

- 📖 Simpson, M.T. & Antill, N. (2017). *Hands-On Ethical Hacking and Network Defense* (3rd ed.). Course Technology.
  - Chapter 11: Hacking Wireless Networks
  - Chapter 12: Encryption Cracking
  
- 🎓 CNC 421: Ethical Hacking & Penetration Testing
  - Lecture 7: Wireless Network Security (Based on Ch. 11)
  - Lecture 8: Gaining Access & MitM Attacks

---

## 🐛 Troubleshooting

### "Access Denied" Error
```
Solution: Run PowerShell as Administrator
  Right-click PowerShell → "Run as Administrator"
```

### "netsh command not found"
```
Solution: Ensure Windows OS (netsh is Windows-only)
  For Linux/macOS: Use alternative tools (aircrack-ng, etc.)
```

### "No WiFi networks detected"
```
Solution: Check WiFi adapter status
  1. Verify WiFi adapter is enabled
  2. Run: ipconfig /all
  3. Check adapter is in monitor mode (if needed)
```

### TensorFlow Installation Issues
```
Solution: Install pre-built wheel
  pip install --no-cache-dir tensorflow
```

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Follow PEP 8 style guidelines
4. Add docstrings to new functions
5. Commit changes (`git commit -m 'Add feature'`)
6. Push to branch (`git push origin feature/improvement`)
7. Open a Pull Request

### Code Style
- Use meaningful variable names
- Document complex algorithms
- Write unit tests for new modules
- Test on Windows admin environment

---

## 📄 License

This project is licensed under the MIT License. See LICENSE file for details.

Educational use only. See [Disclaimer](#-important-disclaimer) for legal considerations.

---

## 👥 Author & Contributors

- **Original Developer**: WiFiShield Development Team
- **Course**: CNC 421 — Ethical Hacking & Penetration Testing
- **Institution**: EJUST (Egyptian Japanese University of Science and Technology)

---

## 📞 Support & Contact

- 📧 For issues: Open a GitHub issue
- 📚 For questions: Check `walkthrough.md`
- 🐛 Report bugs with detailed system info & error logs
- 💡 Feature requests welcome

---

## 🔗 Related Resources

- [Scapy Documentation](https://scapy.readthedocs.io/) — Packet crafting
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) — Security best practices
- [WiFi Protected Access (WPA)](https://en.wikipedia.org/wiki/Wi-Fi_Protected_Access) — Encryption standards

---

<div align="center">

### Made with ❤️ for cybersecurity education

⭐ If this project helped you learn ethical hacking, please consider starring it!

</div>
