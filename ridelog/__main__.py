import logging
from pathlib import Path

import typer

from ridelog.errors import RideLogError
from ridelog.loader import load_rides, save_rides
from ridelog.stats import (
    average_speed,
    climb_per_km,
    pace_min_per_km,
    ride_label,
    speed_kmh,
    total_km,
)

logger = logging.getLogger(__name__)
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
        if ride.km > 90:
            logger.warning("Long ride on %s: %s km", ride.day, ride.km)
        speed = speed_kmh(ride.km, ride.minutes)
        speed = speed_kmh(ride.km, ride.minutes)
        label = ride_label(speed)
        pace = pace_min_per_km(ride.km, ride.minutes)
        climb = climb_per_km(ride.elevation_m, ride.km)
        total_distance = total_km(rides)
        average_speed_value = average_speed(rides)
        typer.echo(
            f"{ride.day} {ride.km} km {round(speed, 1)} km/h {label} {round(pace, 1)} min/km {round(climb, 1)} m/km"
        )
    typer.echo(f"Total distance: {round(total_distance, 1)} km")
    typer.echo(f"Average speed: {round(average_speed_value, 1)} km/h")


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


@app.command()
def summary(path: Path) -> None:
    """Print a summary of the rides in PATH."""
    try:
        rides = load_rides(path)
    except RideLogError as err:
        typer.echo(f"Error: {err}")
        raise typer.Exit(1) from err
    if not rides:
        typer.echo("No rides found.")
        return
    number_of_rides = len(rides)
    total_distance = total_km(rides)
    average_speed_value = average_speed(rides)
    longest_ride = max(rides, key=lambda r: r.km)
    typer.echo(f"Number of rides: {number_of_rides}")
    typer.echo(f"Longest ride: {longest_ride.km} km on {longest_ride.day}")
    typer.echo(f"Total distance: {round(total_distance, 1)} km")
    typer.echo(f"Average speed: {round(average_speed_value, 1)} km/h")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    app()
