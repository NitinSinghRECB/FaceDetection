from scapy.all import sniff, Dot11
from time import time
from privacy.hasher import hash_identifier

wifi_devices = []

def packet_handler(pkt):
    if pkt.haslayer(Dot11):
        if pkt.type == 0 and pkt.subtype == 4:  # probe request
            mac = pkt.addr2
            if mac:
                rssi = pkt.dBm_AntSignal if hasattr(pkt, 'dBm_AntSignal') else -100
                wifi_devices.append({
                    "id": hash_identifier(mac),
                    "rssi": rssi,
                    "time": time()
                })

def start_wifi_scan(interface, duration):
    sniff(iface=interface, prn=packet_handler, timeout=duration, store=0)
    return wifi_devices
