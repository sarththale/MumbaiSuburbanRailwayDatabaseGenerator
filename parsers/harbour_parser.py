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

    value = str(value).strip()

    return bool(TIME_REGEX.match(value))


# ==========================================================
# TRAIN METADATA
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
# TRAIN STOPS
# ==========================================================

def extract_stops(table, trains, line, direction):

    stops = []

   

    for row in table[3:]:

        if not row:
            continue

        station = row[0]

        if not station:
            continue

        station = str(station).strip()

        if station == "":
            continue

        for col in range(1, len(row)):

            if col > len(trains):
                break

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

def parse_harbour_pdf(pdf_path, line, direction):

    trains = []

    train_stops = []

    with pdfplumber.open(pdf_path) as pdf:

        print(f"\nParsing {line} : {pdf_path.name}")

        for page in pdf.pages:

            table = page.extract_table()

            if table is None:
                continue

            if len(table) < 4:
                continue

            page_trains = extract_trains(
                table[1],
                line,
                direction
            )

            page_stops = extract_stops(
                table,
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