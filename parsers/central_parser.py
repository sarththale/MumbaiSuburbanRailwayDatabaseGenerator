import pdfplumber
import re

from models import Train, TrainStop

TIME_REGEX = re.compile(r"^\d{2}:\d{2}$")


# ==========================================================
# HELPERS
# ==========================================================

def is_valid_time(value):

    if value is None:
        return False

    return bool(TIME_REGEX.match(str(value).strip()))


# ==========================================================
# FIND HEADER
# ==========================================================

def find_header(table):

    for i, row in enumerate(table):

        if not row:
            continue

        first = ""

        if row[0]:
            first = str(row[0]).strip().upper()

        if first in ("STATION", "STATIONS"):
            return i

    return None


# ==========================================================
# EXTRACT TRAINS
# ==========================================================

def extract_trains(header_row, line, direction):

    trains = []

    for cell in header_row[1:]:

        if not cell:
            trains.append(None)
            continue

        parts = [
            p.strip()
            for p in str(cell).split("\n")
            if p.strip()
        ]

        if len(parts) < 2:
            trains.append(None)
            continue

        train_no = parts[0]

        match = re.match(r"([A-Z]+)\s+(\d+)", parts[1])

        if match:

            train_code = match.group(1)
            sequence = int(match.group(2))

        else:

            train_code = parts[1]
            sequence = 0

        trains.append(

            Train(

                train_no=train_no,

                train_code=train_code,

                sequence=sequence,

                line=line,

                direction=direction

            )

        )

    return trains


# ==========================================================
# EXTRACT STOPS
# ==========================================================

def extract_stops(
        table,
        header_index,
        trains,
        line,
        direction):

    stops = []



    # Station rows start immediately after header
    for row in table[header_index + 1:]:

        if not row:
            continue

        station = row[0]

        if not station:
            continue

        station = str(station).strip()

        if station == "":
            continue

        if station.upper() in ("STATION", "STATIONS"):
            continue

        for col in range(1, min(len(row), len(trains) + 1)):

            train = trains[col - 1]

            if train is None:
                continue

            cell = row[col]

            if not is_valid_time(cell):
                continue

            time = str(cell).strip()

            stops.append(

                TrainStop(

                    train_no=train.train_no,

                    station_name=station,

                    arrival_time=time,

                    departure_time=time,

                    stop_sequence=0,

                    line=line,

                    direction=direction

                )

            )


    return stops


# ==========================================================
# PARSE PDF
# ==========================================================

def parse_central_pdf(pdf_path, line, direction):

    trains = []
    train_stops = []

    with pdfplumber.open(pdf_path) as pdf:

        print(f"\nParsing {line} : {pdf_path.name}")

        for page in pdf.pages:

            table = page.extract_table()

            if table is None:
                continue

            header_index = find_header(table)

            if header_index is None:
                continue

            # IMPORTANT:
            # Train metadata is on the SAME ROW as STATION
            header_row = table[header_index]

            page_trains = extract_trains(
                header_row,
                line,
                direction
            )

            page_stops = extract_stops(
                table,
                header_index,
                page_trains,
                line,
                direction
            )

            trains.extend(
                [
                    t
                    for t in page_trains
                    if t is not None
                ]
            )

            train_stops.extend(page_stops)

    print(f"Trains Parsed : {len(trains)}")
    print(f"Stops Parsed  : {len(train_stops)}")

    return trains, train_stops