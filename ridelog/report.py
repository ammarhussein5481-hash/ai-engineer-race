import logging
import sys
from pathlib import Path

from ridelog.errors import RideLogError
from ridelog.loader import load_rides
from ridelog.stats import ride_label, speed_kmh

logger = logging.getLogger(__name__)


def main(path: str) -> None:
    rides = load_rides(Path(path))
    for ride in rides:
        speed = speed_kmh(ride.km, ride.minutes)
        logger.debug("Ride on %s: %.1f km/h", ride.day, speed)
        print(ride.day, ride.km, "km", round(speed, 1), "km/h", ride_label(speed))


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    try:
        main(sys.argv[1])
    except RideLogError as err:
        logger.error("%s", err)
        sys.exit(1)
