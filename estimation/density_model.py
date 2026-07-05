def estimate_density(cluster_count, calibration, thresholds):
    estimated_people = int(cluster_count * calibration)

    if estimated_people <= thresholds["low"]:
        level = "LOW"
    elif estimated_people <= thresholds["medium"]:
        level = "MEDIUM"
    else:
        level = "HIGH"

    return estimated_people, level
