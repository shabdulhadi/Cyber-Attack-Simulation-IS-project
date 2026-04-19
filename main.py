import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear_screen()
    print("==================================================")
    print("  SIMULATED MULTI-STAGE CYBER ATTACK SUITE v1.0   ")
    print("  Developed by: Abdul Hadi                     ")
    print("==================================================\n")
    print("[1] Stage 1: Footprinting (OSINT Email Generation)")
    print("[2] Stage 2: Network Scanning (Find Open Ports)")
    print("[3] Stage 3: Phishing Exploitation (Launch Attack)")
    print("[4] Stage 4: Defense & Mitigation (Deploy Firewall)")
    print("[5] Exit\n")
    
    choice = input("Select a module to execute (1-5): ")
    
    if choice == '1':
        print("\n[+] Launching Reconnaissance...\n")
        os.system('python 01_Footprinting/recon.py')
        input("\nPress Enter to return to Main Menu...")
        
    elif choice == '2':
        print("\n[+] Launching Network Scanner...\n")
        os.system('python 02_Scanning/scanner.py')
        input("\nPress Enter to return to Main Menu...")
        
    elif choice == '3':
        print("\n[+] Launching Phishing Server...\n")
        print("⚠️  Note: Press Ctrl+C in the terminal to stop the server when done.")
        os.system('python 03_Phishing_Module/server.py')
        
    elif choice == '4':
        print("\n[+] Launching Defense Systems...\n")
        os.system('python 04_Defense_Mitigation/defense.py')
        input("\nPress Enter to return to Main Menu...")
        
    elif choice == '5':
        print("\n[*] Exiting Suite. Goodbye!")
        break
    else:
        print("\n[-] Invalid choice. Please select 1-5.")
        time.sleep(1)