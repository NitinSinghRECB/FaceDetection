import yaml
import asyncio
import time
import platform

from scanner.wifi_scanner import start_wifi_scan
from scanner.bluetooth_scanner import scan_bluetooth
from processing.cleaner import clean_signals
from processing.clustering import cluster_devices
from estimation.density_model import estimate_density
from storage.local_db import init_db, log_data

with open("config.yaml") as f:
    config = yaml.safe_load(f)

conn = init_db()

print("[*] Starting CrowdSense scan...")

# wifi_data = start_wifi_scan(
#     config["wifi_interface"],
#     config["scan_duration"]
# )
if platform.system() == "Windows":
    print("[!] Windows detected: Wi-Fi sniffing disabled")
    wifi_data = []
else:
    wifi_data = start_wifi_scan(
        config["wifi_interface"],
        config["scan_duration"]
    )

bt_data = asyncio.run(
    scan_bluetooth(config["bluetooth_scan_time"])
)

signals = wifi_data + bt_data

signals = clean_signals(
    signals,
    config["rssi_min"],
    config["rssi_max"]
)

clusters = cluster_devices(
    signals,
    config["cluster_time_window"],
    config["cluster_rssi_diff"]
)

people, level = estimate_density(
    len(clusters),
    config["calibration_factor"],
    config["density_thresholds"]
)
print("Logging:", time.time(), people, level)

log_data(conn, time.time(), people, level)

print(f"[+] Estimated People: {people}")
print(f"[+] Crowd Level: {level}")
