import re
from collections import defaultdict

from validators.duplicate_checker import (
    find_duplicate_trains,
    find_duplicate_train_stops,
)

TIME_REGEX = re.compile(r"^\d{2}:\d{2}$")


# ==========================================================
# INVALID TIMES
# ==========================================================

def find_invalid_times(train_stops):

    invalid = []

    for stop in train_stops:

        if not TIME_REGEX.match(stop.arrival_time):
            invalid.append(stop)
            continue

        if not TIME_REGEX.match(stop.departure_time):
            invalid.append(stop)

    return invalid


# ==========================================================
# BLANK STATIONS
# ==========================================================

def find_blank_stations(train_stops):

    blank = []

    for stop in train_stops:

        if stop.station_name is None:
            blank.append(stop)
            continue

        if stop.station_name.strip() == "":
            blank.append(stop)

    return blank


# ==========================================================
# STOP SEQUENCE VALIDATION
# ==========================================================

def validate_stop_sequences(train_stops):

    grouped = defaultdict(list)

    for stop in train_stops:

        grouped[stop.train_no].append(stop)

    errors = []

    for train_no, stops in grouped.items():

        stops.sort(key=lambda s: s.stop_sequence)

        expected = 1

        for stop in stops:

            if stop.stop_sequence != expected:

                errors.append(
                    (
                        train_no,
                        expected,
                        stop.stop_sequence,
                        stop.station_name
                    )
                )

            expected += 1

    return errors


# ==========================================================
# MINIMUM STOPS
# ==========================================================

def validate_train_length(train_stops):

    grouped = defaultdict(int)

    for stop in train_stops:

        grouped[stop.train_no] += 1

    short_trains = {}

    for train_no, count in grouped.items():

        if count < 2:
            short_trains[train_no] = count

    return short_trains


# ==========================================================
# UNIQUE STATIONS
# ==========================================================

def unique_station_count(train_stops):

    stations = {

        stop.station_name.strip()

        for stop in train_stops

        if stop.station_name

    }

    return len(stations)


# ==========================================================
# MASTER VALIDATOR
# ==========================================================

def validate_database(trains, train_stops):

    duplicate_trains = find_duplicate_trains(trains)

    duplicate_train_stops = find_duplicate_train_stops(train_stops)

    invalid_times = find_invalid_times(train_stops)

    blank_stations = find_blank_stations(train_stops)

    sequence_errors = validate_stop_sequences(train_stops)

    short_trains = validate_train_length(train_stops)

    station_count = unique_station_count(train_stops)

    print("\n")
    print("=" * 70)
    print("DATABASE VALIDATION")
    print("=" * 70)

    print(f"Total Trains            : {len(trains)}")
    print(f"Total Train Stops       : {len(train_stops)}")
    print(f"Unique Stations         : {station_count}")

    print()

    print(f"Duplicate Train Numbers : {len(duplicate_trains)}")
    print(f"Duplicate Train Stops   : {len(duplicate_train_stops)}")
    print(f"Invalid Times           : {len(invalid_times)}")
    print(f"Blank Stations          : {len(blank_stations)}")
    print(f"Sequence Errors         : {len(sequence_errors)}")
    print(f"Short Trains            : {len(short_trains)}")

    if duplicate_trains:

        print("\nSample Duplicate Train Numbers")

        for train_no, count in list(duplicate_trains.items())[:10]:

            print(f"{train_no} ({count})")

    if invalid_times:

        print("\nSample Invalid Times")

        for stop in invalid_times[:10]:

            print(
                stop.train_no,
                stop.station_name,
                stop.arrival_time
            )

    if sequence_errors:

        print("\nSample Sequence Errors")

        for err in sequence_errors[:10]:

            print(err)

    if short_trains:

        print("\nSample Short Trains")

        for train_no, count in list(short_trains.items())[:10]:

            print(train_no, count)

    return {

        "duplicate_trains": duplicate_trains,

        "duplicate_train_stops": duplicate_train_stops,

        "invalid_times": invalid_times,

        "blank_stations": blank_stations,

        "sequence_errors": sequence_errors,

        "short_trains": short_trains,

        "station_count": station_count

    }