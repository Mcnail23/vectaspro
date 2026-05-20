#!/usr/bin/env python3
import socket
import sys
from datetime import datetime

def print_banner():
    banner = r"""
============================================================
 __     _______ ____ _____ _    ____  ____  ____   ___  
 \ \   / / ____/ ___|_   _/ \  / ___||  _ \|  _ \ / _ \ 
  \ \ / /|  _|| |     | |/ _ \ \___ \| |_) | |_) | | | |
   \ V / | |__| |___  | / ___ \ ___) |  __/|  _ <| |_| |
    \_/  |_____\____| |/_/   \_\____/|_|   |_| \_\\___/ 
                                                            
          VECTASPRO: CORE SERVICE RECONNAISSANCE ENGINE
          DEVELOPED BY: SUDAIS AHMAD DURANI
============================================================
    """
    print(banner)

def grab_banner(target_ip, port):
    try:
        # Initialize standard Layer 4 TCP Stream socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2.5) # Protection window for firewalled or protected endpoints
        
        # Execute low-level network connection handshake
        s.connect((target_ip, port))
        
        # Inject standard application layer payload for web services requiring client push
        if port == 80 or port == 8080 or port == 443:
            s.sendall(b"HEAD / HTTP/1.1\r\nHost: target\r\n\r\n")
        
        # Extract up to 1024 bytes from the incoming streaming buffer
        banner = s.recv(1024)
        s.close()
        
        cleaned_banner = banner.decode('utf-8', errors='ignore').strip()
        return cleaned_banner if cleaned_banner else "Connection active, service banner masked."
        
    except socket.timeout:
        return "Connection timed out (Socket protected)."
    except Exception:
        return "Connection dropped."

def finger_os(banners):
    linux_sigs = ['ubuntu', 'debian', 'linux', 'centos', 'redhat']
    windows_sigs = ['microsoft', 'iis', 'win32', 'windows']
    
    combined = "".join(banners).lower()
    
    print("\n[+] VectasPro OS Fingerprint Signature Analysis:")
    print("-" * 65)
    if any(sig in combined for sig in linux_sigs):
        print("💡 Target OS Profile: LINUX (Identified via application banner headers)")
    elif any(sig in combined for sig in windows_sigs):
        print("💡 Target OS Profile: WINDOWS (Identified via application banner headers)")
    else:
        print("💡 Target OS Profile: UNKNOWN (Insufficient metadata to fingerprint environment)")
    print("-" * 65)

def main():
    print_banner()
    
    if len(sys.argv) < 2:
        print("[-] Operational Error: Missing tracking parameter.")
        print("Usage: python3 vectaspro.py <Target_IP_or_Domain>")
        sys.exit(1)
        
    target_host = sys.argv[1]
    
    try:
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print("\n[-] Resolution Error: Unable to trace network host mapping.")
        sys.exit(1)

    # Core service port targeting array
    ports = [21, 22, 23, 25, 80, 110, 143, 443, 8080]
    captured = []
    
    print(f"[*] Target IP Traced: {target_ip}")
    print(f"[*] Extracting service banners across common active endpoints...")
    print("=" * 65)

    for port in ports:
        banner = grab_banner(target_ip, port)
        if "dropped" not in banner.lower() and "timed out" not in banner.lower():
            # Clean layout by merging line breaks into flat text lines
            flat_banner = banner.replace('\r\n', ' ').replace('\n', ' ')
            print(f"[+] Endpoint {port:<5} | Broadcast: {flat_banner[:80]}")
            captured.append(banner)
            
    print("=" * 65)
    
    if captured:
        finger_os(captured)
    else:
        print("[-] No banner signatures intercepted. Fingerprint routine aborted.")

if __name__ == "__main__":
    main()
