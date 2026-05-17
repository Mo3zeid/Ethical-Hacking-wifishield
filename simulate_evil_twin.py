#!/usr/bin/env python3
import time
import socket
from scapy.all import Dot11, Dot11Beacon, Dot11Elt

print("=========================================")
print("  Evil Twin Simulator (Champion Tester)")
print("=========================================")
print("This script injects simulated 802.11 frames via native loopback.")
print("It uses high-port side-channel metadata to perfectly emulate physical signal levels.\n")

bssid = "AA:BB:CC:DD:EE:11"
ssid = "Simulated_AP"
dest = ("127.0.0.1", 55555)

def send_simulated_packet(seq_num, rssi):
    """
    Sends a single simulated beacon frame with a precise physical RSSI profile
    encoded via the dynamic UDP Source Port (10000 + abs(RSSI)).
    """
    # 1. Construct native Scapy frame
    dot11_frame = Dot11(type=0, subtype=8, addr3=bssid, SC=seq_num<<4)/Dot11Beacon()/Dot11Elt(ID="SSID", info=ssid)
    
    # 2. Map physical RSSI to side-channel source port
    sport = 10000 + abs(rssi)
    
    # 3. Open UDP socket bound to target source port and send
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        sock.bind(('', sport))
        sock.sendto(bytes(dot11_frame), dest)
    finally:
        sock.close()

current_seq = 100

# --- Phase 1: Normal Baseline ---
print(f"[+] Phase 1: Simulating distant AP (-60 dBm, Sequential Traffic)...")
for i in range(10):
    current_seq += 1
    send_simulated_packet(current_seq, rssi=-60)
    time.sleep(0.2)
print("    -> AI should classify these as ~0.0% SAFE.\n")

time.sleep(1.5)

# --- Phase 2: Champion Attack Zone ---
print(f"[!] Phase 2: Simulating Aggressive Attacker Moving In (-33 dBm, Sequence Drift!)...")
for i in range(10):
    # Drifting sequence by +3 perfectly maps to the 97.6% NN peak!
    current_seq += 3
    send_simulated_packet(current_seq, rssi=-33)
    time.sleep(0.2)

print("    -> AI SHOULD IMMEDIATELY TRIGGER DYNAMIC CRITICAL ALERTS (97%+)! \n")
print("[*] Simulation Complete. Check your AI Dashboard!")
