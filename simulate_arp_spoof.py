#!/usr/bin/env python3
import time
import sys
from scapy.all import ARP, Ether, sendp, conf

print("=" * 60)
print("   WifiShield AI - ARP Packet Injector (LSTM Tester)")
print("=" * 60)

try:
    # Get default gateway IP automatically
    target_ip = conf.route.route("8.8.8.8")[2]
    fake_mac = "aa:bb:cc:dd:ee:ff"
    
    print(f"[+] Detected Gateway IP: {target_ip}")
    print(f"[*] Simulating rapid ARP replies from fake MAC: {fake_mac}")
    print("[*] This targets Layer 2 (AI) by generating a high-frequency, tiny-packet stream.")
    
    print("\n👉 INSTRUCTIONS:")
    print("1. Keep WifiShield Option 4 (AI Dashboard) running in your main terminal.")
    print("2. Press ENTER below to start flooding simulated attack packets.")
    
    input("\n>>> Press ENTER to launch 50-packet rapid injection...")
    
    # Construct frame
    # ARP is a layer 2 packet, total frame length is ~42-60 bytes (the exact signature of an attack!)
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff", src=fake_mac) / ARP(
        op=2,                    # Reply
        pdst="255.255.255.255",  # Broadcast to local net
        hwdst="ff:ff:ff:ff:ff:ff",
        psrc=target_ip,
        hwsrc=fake_mac
    )
    
    print("[*] Flooding raw packets...")
    # Flood with extremely small interval (0.005s = 5ms delay, frequency = 200pkt/s)
    # This exactly satisfies the low-dt, small-size, high-freq profile learned by the LSTM!
    sendp(pkt, count=60, inter=0.005, verbose=True)
    
    print("\n🎉 [SUCCESS] Packets injected successfully!")
    print("Check your WifiShield terminal! Your trained model should have successfully fired dynamic critical alerts.")

except KeyboardInterrupt:
    print("\n[*] Test stopped by user.")
except PermissionError:
    print("\n❌ ERROR: You must run this test script with 'sudo' (sudo python simulate_arp_spoof_ai.py) to inject raw network packets!")
except Exception as e:
    print(f"\n[-] Injection failed: {e}")
