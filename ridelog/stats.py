from ridelog.models import Ride


def speed_kmh(km: float, minutes: float) -> float:
    return km / (minutes / 60)


def pace_min_per_km(km: float, minutes: float) -> float:
    return minutes / km


def climb_per_km(climb: float, km: float) -> float:
    return climb / km


def ride_label(speed: float) -> str:
    if speed < 22:
        return "easy"
    if speed < 27:
        return "steady"
    return "hard"


def total_km(rides: list[Ride]) -> float:
    return sum(ride.km for ride in rides)


def average_speed(rides: list[Ride]) -> float:
    total = sum(speed_kmh(ride.km, ride.minutes) for ride in rides)
    return total / len(rides) if rides else 0
