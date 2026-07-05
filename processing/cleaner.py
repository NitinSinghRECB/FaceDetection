def clean_signals(signals, rssi_min, rssi_max):
    cleaned = []
    for s in signals:
        if rssi_min <= s["rssi"] <= rssi_max:
            cleaned.append(s)
    return cleaned
