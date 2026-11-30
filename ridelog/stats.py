def speed_kmh(km: float, minutes: float) -> float:
    return km / (minutes / 60)


def ride_label(speed: float) -> str:
    if speed < 22:
        return "easy"
    if speed < 27:
        return "steady"
    return "hard"
