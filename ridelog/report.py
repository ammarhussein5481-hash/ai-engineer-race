import sys
from pathlib import Path

from ridelog.errors import RideLogError
from ridelog.loader import load_rides
from ridelog.stats import speed_kmh


def main(path: str) -> None:
    rides = load_rides(Path(path))
    for ride in rides:
        speed = speed_kmh(ride.km, ride.minutes)
        print(ride.day, ride.km, "km", round(speed, 1), "km/h")


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except RideLogError as err:
        print(f"Error: {err}")
        sys.exit(1)
