# VectasPro 🔍

VectasPro is an enterprise-grade, lightweight service reconnaissance and passive OS fingerprinting engine written in Python. By interacting with open transport-layer sockets, it extracts live application banner headers (banners) to map background service names, software versions, and underlying operating system profiles without executing intrusive exploitation vectors.

---

## ⚙️ Core Technical Architecture
The engine operates on a direct socket connection framework to intercept server application broadcasts:
* **Banner Harvesting:** Initiates a low-level standard TCP handshake across key operational endpoints. Once connected, it listens to the socket stream to capture the server's immediate plaintext greeting string.
* **Active Interrogation Payloads:** For protocols that await client-side initiation (such as HTTP web daemons on port 80/8080), VectasPro injects an inline atomic request header (`HEAD / HTTP/1.1`) to trigger a programmatic server response containing application software metadata.
* **Signature Fingerprinting Logic:** Parses intercepted text payloads through a string-matching algorithm to identify distinctive vendor and system tags (`Ubuntu`, `Debian`, `Microsoft`, etc.) to map the target's operating system environment.

---

## 🛠️ Feature Profiles
* **Zero External Dependencies:** Built completely on native Python system wrappers (`socket`, `sys`).
* **Passive Signature Mapping:** Profiles host operating systems without high-risk active vulnerability probing.
* **Stream Exception Guardrails:** Engineered with explicit timeout thresholds to avoid connection hanging on firewalled or protected network sockets.
* **Clean Formatting Output:** Truncates raw carriage returns (`\r\n`) to deliver readable, structured execution logs inside the terminal frame.

---

## 🚀 Installation & Usage

### 1. Clone the Source File
```bash
git clone [https://github.com/Mcnail23/vectaspro.git](https://github.com/Mcnail23/vectaspro.git)
cd vectaspro
2. Adjust System Rights
Bash

chmod +x vectaspro.py
3. Initialize Recon Engine
Bash

python3 vectaspro.py <Target_IP_or_Domain>
📊 Sample Execution Log
Plaintext

============================================================
 __     _______ ____ _____ _    ____  ____  ____   ___  
 \ \   / / ____/ ___|_   _/ \  / ___||  _ \|  _ \ / _ \ 
  \ \ / /|  _|| |     | |/ _ \ \___ \| |_) | |_) | | | |
   \ V / | |__| |___  | / ___ \ ___) |  __/|  _ <| |_| |
    \_/  |_____\____| |/_/   \_\____/|_|   |_| \_\\___/ 
                                                            
          VECTASPRO: CORE SERVICE RECONNAISSANCE ENGINE
          DEVELOPED BY: SUDAIS AHMAD DURANI
============================================================

[*] Target IP Traced: 45.33.32.156
[*] Extracting service banners across common active endpoints...
=================================================================
[+] Endpoint 22    | Broadcast: SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
[+] Endpoint 80    | Broadcast: HTTP/1.1 200 OK Date: Wed, 20 May 2026 Server: Apache/2.4.7 (Ubuntu
=================================================================

[+] VectasPro OS Fingerprint Signature Analysis:
-----------------------------------------------------------------
💡 Target OS Profile: LINUX (Identified via application banner headers)
-----------------------------------------------------------

👤 Project Maintainer

    Sudais Ahmad Durani — Penetration Tester & Security Researcher

    GitHub Profile: @Mcnail23

⚠️ Disclaimer

This utility is developed and distributed solely for authorized security auditing, educational purposes, and defensive network posture checking. Unauthorized scanning or mapping of external networks without formal prior written authorization is strictly prohibited.
