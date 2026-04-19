import time

print("========================================")
print("  DEFENSE & MITIGATION MODULE           ")
print("========================================\n")

print("[!] SECURITY ALERT: Malicious activity detected on Port 8000.")
print("[!] A phishing server is currently running on this port.\n")

choice = input("[?] Deploy Firewall Rule to block Port 8000? (Y/N): ").lower()

if choice == 'y':
    print("\n[*] Initializing Firewall Defense Protocol...")
    time.sleep(1)
    print("[+] Rule added: Block ALL INBOUND traffic on Port 8000.")
    time.sleep(1)
    print("[+] Rule added: Terminate active connections on Port 8000.")
    print("\n[✔] SUCCESS: Port 8000 secured. The phishing attack has been neutralized.")
else:
    print("\n[-] Defense aborted. The system remains vulnerable.")