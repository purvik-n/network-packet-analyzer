import sys
import time
from scapy.all import sniff, IP, TCP, UDP, ICMP

def process_packet(packet):
    """
    Callback function to process each captured packet.
    Extracts source IP, destination IP, and Protocol.
    """
    # Check if the packet has an IP layer
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = "Other"

        # Determine Protocol
        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"

        # Print packet details in a structured format
        # Using fixed width for cleaner alignment
        print(f"{src_ip:<20} | {dst_ip:<20} | {protocol:<10}")

def start_sniffer(interface=None, count=0):
    """
    Starts the packet sniffer.
    Args:
        interface (str): Network interface to sniff on (optional).
        count (int): Number of packets to capture (0 for infinite).
    """
    print(f"\n[*] Starting Packet Capture...")
    print(f"[*] Press CTRL+C to stop.\n")
    print(f"{'Source IP':<20} | {'Destination IP':<20} | {'Protocol':<10}")
    print("-" * 60)

    try:
        # 'prn' is the callback function applied to each packet
        # 'store=False' prevents keeping packets in memory (crucial for long runs)
        if interface:
            sniff(iface=interface, prn=process_packet, store=False, count=count)
        else:
            sniff(prn=process_packet, store=False, count=count)
            
    except KeyboardInterrupt:
        print("\n\n[!] Capture stopped by user.")
    except PermissionError:
        print("\n[!] Error: Permission denied. Run as Administrator/Root.")
    except Exception as e:
        print(f"\n[!] An error occurred: {e}")
