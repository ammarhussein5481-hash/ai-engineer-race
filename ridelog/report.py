import logging
import sys
from pathlib import Path

from ridelog.errors import RideLogError
from ridelog.loader import load_rides
from ridelog.stats import (
    average_speed,
    climb_per_km,
    pace_min_per_km,
    ride_label,
    speed_kmh,
    total_km,
)

logger = logging.getLogger(__name__)


def main(path: str) -> None:
    rides = load_rides(Path(path))
    for ride in rides:
        speed = speed_kmh(ride.km, ride.minutes)
        pace = pace_min_per_km(ride.km, ride.minutes)
        climb_K= climb_per_km(ride.elevation_m, ride.km)
        if ride.km > 90:
            logger.warning("Long ride on %s: %.1f km", ride.day, ride.km)
        logger.debug("Ride on %s: %.1f km/h", ride.day, speed)
        print(ride.day, ride.km, "km", round(speed, 1), "km/h", ride_label(speed), round(pace, 1), "min/km", round(climb_K, 1), "m/km")
    print("Total distance:", round(total_km(rides), 1), "km")
    print("Average speed:", round(average_speed(rides), 1), "km/h")
   


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    try:
        main(sys.argv[1])
    except RideLogError as err:
        logger.error("%s", err)
        sys.exit(1)
