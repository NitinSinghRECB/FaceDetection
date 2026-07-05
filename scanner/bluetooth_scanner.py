# from bleak import BleakScanner
# from time import time
# from privacy.hasher import hash_identifier

# async def scan_bluetooth(duration):
#     devices = await BleakScanner.discover(timeout=duration)
#     bt_list = []
#     for d in devices:
#         bt_list.append({
#             "id": hash_identifier(d.address),
#             "rssi": d.rssi,
#             "time": time()
#         })
#     return bt_list



from bleak import BleakScanner
from time import time
from privacy.hasher import hash_identifier

bt_devices = []

def detection_callback(device, advertisement_data):
    bt_devices.append({
        "id": hash_identifier(device.address),
        "rssi": advertisement_data.rssi,
        "time": time()
    })

async def scan_bluetooth(duration):
    global bt_devices
    bt_devices = []

    scanner = BleakScanner(detection_callback)
    await scanner.start()
    await scanner.stop() if duration <= 0 else await scanner.stop()

    # Proper wait
    await BleakScanner(detection_callback).discover(timeout=duration)

    return bt_devices
