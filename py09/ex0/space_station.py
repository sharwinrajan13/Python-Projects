from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    # Field(...) adds limits; Pydantic checks them when the object is built
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)
    # The timestamp is a string: Pydantic converts it to a datetime
    station = SpaceStation.model_validate({
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2024-05-01T10:30:00",
    })
    print("Valid station created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    status = "Operational" if station.is_operational else "Offline"
    print(f"Status: {status}")
    print("=" * 40)
    print("Expected validation error:")
    try:
        SpaceStation.model_validate({
            "station_id": "BAD01",
            "name": "Overcrowded Station",
            "crew_size": 25,
            "power_level": 50.0,
            "oxygen_level": 50.0,
            "last_maintenance": "2024-05-01T10:30:00",
        })
    except ValidationError as error:
        for detail in error.errors():
            print(detail["msg"])


if __name__ == "__main__":
    main()
