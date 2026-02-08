import sys
import os
import platform
import ctypes
from src.packet_analyzer import start_sniffer

def is_admin():
    """
    Checks if the script is running with Administrator/Root privileges.
    Returns:
        bool: True if admin, False otherwise.
    """
    try:
        # Windows
        if platform.system() == "Windows":
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        # Linux/macOS
        else:
            return os.geteuid() == 0
    except AttributeError:
        # Fallback for systems that might not fit the above
        return False

def print_banner():
    """
    Prints the ASCII banner and Ethical Disclaimer.
    """
    banner = r"""
    _   _      _                      _      
   | \ | |    | |                    | |     
   |  \| | ___| |_      _____  _ __ | | __  
   | . ` |/ _ \ __|    / _ \ \/ / ||_ \
   | |\  |  __/ |_    | (_) >  <| | |_) |
   |_| \_|\___|\__|    \___/_/\_\_| .__/ 
                                    | |    
      PACKET ANALYZER (EDUCATIONAL) |_|    
    """
    print(banner)
    print("=" * 60)
    print("⚠️  ETHICAL & LEGAL WARNING ⚠️")
    print("=" * 60)
    print("1. This tool is for EDUCATIONAL purposes ONLY.")
    print("2. Unauthorized packet sniffing is ILLEGAL.")
    print("3. Ensure you have permission to capture traffic on this network.")
    print("4. The author is NOT responsible for misuse of this tool.")
    print("=" * 60)
    print("\n")

def main():
    """
    Main function to run the packet analyzer.
    """
    print_banner()

    # strict permission check
    if not is_admin():
        print("[!] ERROR: Administrator privileges required.")
        print("[!] Please run this script as root or Administrator.")
        sys.exit(1)

    print("[*] Environment Check Passed: Running as Admin/Root.")

    # Confirm user consent
    try:
        consent = input("[?] Do you accept the ethical terms? (y/n): ").strip().lower()
        if consent != 'y':
            print("[!] Terms declined. Exiting.")
            sys.exit(0)
    except KeyboardInterrupt:
        sys.exit(0)

    # Start the sniffer
    start_sniffer()

if __name__ == "__main__":
    main()
