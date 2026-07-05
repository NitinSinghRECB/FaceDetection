def cluster_devices(signals, time_window, rssi_diff):
    clusters = []

    for s in signals:
        placed = False
        for c in clusters:
            if abs(c["rssi"] - s["rssi"]) <= rssi_diff and abs(c["time"] - s["time"]) <= time_window:
                placed = True
                break
        if not placed:
            clusters.append(s)

    return clusters
