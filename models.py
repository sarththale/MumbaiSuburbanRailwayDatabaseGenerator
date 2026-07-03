from dataclasses import dataclass, field
from typing import List, Set, Optional


# ==========================================================
# TRAIN
# ==========================================================

@dataclass
class Train:

    train_no: str

    line: str                 # Harbour, Central, Western...

    direction: str            # UP / DOWN

    train_code: Optional[str] = None

    sequence: int = 0

    origin: Optional[str] = None

    destination: Optional[str] = None


# ==========================================================
# TRAIN STOP
# ==========================================================

@dataclass
class TrainStop:

    train_no: str

    station_name: str

    arrival_time: str

    departure_time: str

    line: str

    direction: str

    stop_sequence: Optional[int] = None
# ==========================================================
# STATION
# ==========================================================

@dataclass
class Station:

    station_id: str

    station_name: str

    station_code: Optional[str] = None

    lines: Set[str] = field(default_factory=set)

    is_interchange: bool = False

    latitude: Optional[float] = None

    longitude: Optional[float] = None


# ==========================================================
# EDGE
# ==========================================================

@dataclass
class Edge:

    from_station: str

    to_station: str

    train_no: str

    travel_time: int


# ==========================================================
# INTERCHANGE
# ==========================================================

@dataclass
class Interchange:

    station_id: str

    station_name: str

    connected_lines: Set[str]

    walking_time: int = 0