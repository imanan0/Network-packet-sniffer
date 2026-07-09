Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw


def process_packet(packet):
    print("=" * 70)

    # Check if the packet contains an IP layer
    if packet.haslayer(IP):
        ip = packet[IP]

        print(f"Source IP       : {ip.src}")
        print(f"Destination IP  : {ip.dst}")

        # Determine the protocol
        if packet.haslayer(TCP):
            tcp = packet[TCP]
            print("Protocol        : TCP")
            print(f"Source Port     : {tcp.sport}")
            print(f"Destination Port: {tcp.dport}")

        elif packet.haslayer(UDP):
            udp = packet[UDP]
            print("Protocol        : UDP")
            print(f"Source Port     : {udp.sport}")
...             print(f"Destination Port: {udp.dport}")
... 
...         elif packet.haslayer(ICMP):
...             print("Protocol        : ICMP")
... 
...         else:
...             print(f"Protocol Number : {ip.proto}")
... 
...         # Display payload if available
...         if packet.haslayer(Raw):
...             payload = packet[Raw].load
...             try:
...                 print("\nPayload:")
...                 print(payload.decode(errors="ignore"))
...             except Exception:
...                 print(payload)
... 
...     else:
...         print("Non-IP Packet")
... 
... 
... def main():
...     print("=" * 70)
...     print(" Python Network Packet Sniffer")
...     print("=" * 70)
...     print("Capturing packets... Press Ctrl+C to stop.\n")
... 
...     try:
...         sniff(prn=process_packet, store=False)
...     except KeyboardInterrupt:
...         print("\nPacket capture stopped.")
...     except PermissionError:
...         print("\nError: Run the program as Administrator (Windows) or with sudo (Linux/macOS).")
...     except Exception as e:
...         print(f"\nAn error occurred: {e}")
... 
... 
... if __name__ == "__main__":
