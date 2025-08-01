import pyshark 
import scapy.all as scapy
import matplotlib.pyplot as plt
import csv
import time
import os
import threading
import asyncio

# Configuration
INTERFACE = "Wi-Fi"  # Change this to your network interface
LOG_FILE = "network_traffic_log.csv"
UPDATE_INTERVAL = 5  # Update graph every 5 seconds

# Global variable to store protocol counts
protocol_count = {}

def sniff_packets():
    """Capture network packets continuously."""
    global protocol_count
    
    # Ensure asyncio event loop is properly set in the new thread
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    capture = pyshark.LiveCapture(interface=INTERFACE)
    print(f"[*] Capturing packets on {INTERFACE}...")
    
    for packet in capture.sniff_continuously():
        try:
            src_ip = packet.ip.src
            dst_ip = packet.ip.dst
            transport_protocol = packet.transport_layer if hasattr(packet, 'transport_layer') else 'Unknown'
            application_protocol = packet.highest_layer if hasattr(packet, 'highest_layer') else 'Unknown'
            protocol = f"{transport_protocol}/{application_protocol}"  # Combine transport & application layers
            length = int(packet.length)
            timestamp = packet.sniff_time.strftime("%Y-%m-%d %H:%M:%S")
            
            # Update protocol count
            protocol_count[protocol] = protocol_count.get(protocol, 0) + 1
            
            # Save packet data to CSV
            with open(LOG_FILE, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([timestamp, src_ip, dst_ip, transport_protocol, application_protocol, length])
        except AttributeError:
            continue

def plot_traffic():
    """Continuously update the traffic graph."""
    plt.ion()
    fig, ax = plt.subplots()
    
    while plt.fignum_exists(fig.number):  # Check if the figure window is still open
        if protocol_count:
            ax.clear()
            ax.bar(protocol_count.keys(), protocol_count.values(), color=['blue', 'green', 'red', 'orange', 'purple', 'cyan', 'magenta'])
            ax.set_xlabel("Protocol")
            ax.set_ylabel("Packet Count")
            ax.set_title("Live Network Traffic Analysis")
            plt.xticks(rotation=45, ha='right')
            plt.draw()
            plt.pause(UPDATE_INTERVAL)
    
    print("[*] Graph closed. Stopping monitoring.")
    os._exit(0)  # Ensure the program stops when the graph is closed

def start_sniffing():
    """Start packet sniffing in a separate thread."""
    sniff_thread = threading.Thread(target=sniff_packets, daemon=True)
    sniff_thread.start()
    
    plot_traffic()

# Main Execution
if __name__ == "__main__":
    # Ensure CSV has headers
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Timestamp", "Source IP", "Destination IP", "Transport Protocol", "Application Protocol", "Length"])
    
    start_sniffing()
