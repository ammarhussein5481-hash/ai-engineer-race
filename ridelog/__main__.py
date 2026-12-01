import logging
from pathlib import Path

import typer

from ridelog.errors import RideLogError
from ridelog.loader import load_rides, save_rides
from ridelog.stats import ride_label, speed_kmh

app = typer.Typer(help="Summarise a log of bike rides.")


@app.command()
def report(path: Path, min_km: float = 0.0) -> None:
    """Print one line for each ride of at least MIN_KM kilometres."""
    try:
        rides = load_rides(path)
    except RideLogError as err:
        typer.echo(f"Error: {err}")
        raise typer.Exit(1) from err
    for ride in rides:
        if ride.km < min_km:
            continue
        speed = speed_kmh(ride.km, ride.minutes)
        label = ride_label(speed)
        typer.echo(f"{ride.day} {ride.km} km {round(speed, 1)} km/h {label}")


@app.command()
def export(path: Path, out: Path) -> None:
    """Save the rides in PATH as a JSON file at OUT."""
    try:
        rides = load_rides(path)
    except RideLogError as err:
        typer.echo(f"Error: {err}")
        raise typer.Exit(1) from err
    save_rides(out, rides)
    typer.echo(f"Saved {len(rides)} rides to {out}")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    app()
