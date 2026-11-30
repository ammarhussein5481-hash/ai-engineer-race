from datetime import date

from pydantic import BaseModel, Field


class Ride(BaseModel):
    day: date
    km: float = Field(gt=0)
    minutes: float = Field(gt=0, le=1440)
    elevation_m: int = Field(ge=0)
