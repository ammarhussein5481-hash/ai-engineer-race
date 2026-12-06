import sys
from pathlib import Path

HEADER = "day,km,minutes,elevation_m\n"
ROW = "2026-11-01,42.5,95,310\n"


def main(path: str, rows: int) -> None:
    with Path(path).open("w") as f:
        f.write(HEADER)
        f.writelines(ROW for _ in range(rows))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
