import socket
import time

target_ip = "127.0.0.1" # Localhost
ports_to_scan = [21, 22, 80, 443, 8000]

print("========================================")
print("  NETWORK SCANNING MODULE (Nmap Sim)    ")
print("========================================\n")
print(f"[*] Starting Network Scan on Target: {target_ip}")
time.sleep(1)

for port in ports_to_scan:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((target_ip, port))
    
    if result == 0:
        print(f"[+] Port {port}: OPEN (Vulnerable Service Detected)")
    else:
        print(f"[-] Port {port}: CLOSED")
    sock.close()
    time.sleep(0.5)

print("\n[*] Scan Complete. Open ports can be used to host phishing traps.")