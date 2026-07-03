from collections import defaultdict

from models import Station


# ==========================================================
# BUILD STATIONS
# ==========================================================

def build_stations(train_stops):

    """
    Creates one Station object for every unique station.

    Returns:
        List[Station]
    """

    station_map = {}

    station_lines = defaultdict(set)

    # Collect all railway lines for each station
    for stop in train_stops:

        station_lines[stop.station_name].add(stop.line)

    # Create Station objects
    for index, station_name in enumerate(sorted(station_lines.keys()), start=1):

        station_id = f"ST{index:03d}"

        station = Station(

            station_id=station_id,

            station_name=station_name,

            lines=station_lines[station_name],

            is_interchange=(len(station_lines[station_name]) > 1)

        )

        station_map[station_name] = station

    return list(station_map.values())


# ==========================================================
# LOOKUP TABLE
# ==========================================================

def create_station_lookup(stations):

    """
    Returns

    {
        station_name : Station
    }

    """

    return {

        station.station_name: station

        for station in stations

    }


# ==========================================================
# STATION ID LOOKUP
# ==========================================================

def station_id_lookup(stations):

    """
    Returns

    {
        station_name : station_id
    }

    """

    return {

        station.station_name: station.station_id

        for station in stations

    }


# ==========================================================
# REPORT
# ==========================================================

def station_report(stations):

    print("\n")
    print("=" * 60)
    print("STATION BUILDER")
    print("=" * 60)

    print(f"Total Stations : {len(stations)}")

    interchanges = [

        station

        for station in stations

        if station.is_interchange

    ]

    print(f"Interchanges   : {len(interchanges)}")

    print("\nFirst 20 Stations\n")

    for station in stations[:20]:

        print(
            f"{station.station_id:<8}"
            f"{station.station_name:<30}"
            f"{', '.join(sorted(station.lines))}"
        )

    return