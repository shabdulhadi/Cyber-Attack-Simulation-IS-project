import time

print("========================================")
print("  OSINT FOOTPRINTING & RECONNAISSANCE   ")
print("========================================\n")

first_name = input("[?] Enter Target's First Name: ").lower().strip()
last_name = input("[?] Enter Target's Last Name: ").lower().strip()
# Humne yahan Roll Number ka input add kar diya hy
roll_no = input("[?] Enter Target's Roll Number (e.g., BITF24M015): ").lower().strip()
uni_name = input("[?] Enter University Name (e.g., pucit, nust, uet): ").lower().strip()
domain = f"{uni_name}.edu.pk"

print("\n[*] Initializing OSINT Scan...")
time.sleep(1)
print(f"[*] Extracting email naming conventions for: {domain}\n")
time.sleep(1)

print("[+] Possible Target Email Addresses Generated:")
print("---------------------------------------------")
print("--- [ Faculty / Staff Patterns ] ---")
print(f" 1. {first_name}.{last_name}@{domain}")
print(f" 2. {first_name[0]}{last_name}@{domain}")
print("\n--- [ Student Patterns (Customized) ] ---")
# Yahan apka real uni pattern generate hoga
print(f" 3. {roll_no}@{domain}")
print(f" 4. {first_name}.{roll_no}@{domain}")
print("---------------------------------------------")

print("\n[*] Reconnaissance Complete.")
print("[*] Target Email Identified. Proceeding to Stage 2 (Network Scan).")