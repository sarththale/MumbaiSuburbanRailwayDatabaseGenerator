import pdfplumber
import re

from models import Train, TrainStop

TIME_REGEX = re.compile(r"\d{2}:\d{2}")


# ==========================================================
# CLEAN TEXT
# ==========================================================

def clean_text(text):

    if text is None:
        return ""

    text = str(text)

    text = text.replace("0 4 : 5 1", "04:51")
    text = text.replace("0 5 : 0 4", "05:04")
    text = text.replace("0 5 : 0 7", "05:07")

    return text


# ==========================================================
# TRAIN METADATA
# ==========================================================

def extract_trains(header_row, line, direction):

    trains = []

    for cell in header_row[1:]:

        if not cell:
            continue

        cell = clean_text(cell)

        lines = [
            x.strip()
            for x in cell.split("\n")
            if x.strip()
        ]

        if len(lines) < 2:
            continue

        train_code = lines[0]
        train_no = lines[1]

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
# PARSE BODY
# ==========================================================

def parse_body(body_row, trains, line, direction):

    stops = []

    station_column = clean_text(body_row[0])

    stations = [
        x.strip()
        for x in station_column.split("\n")
        if x.strip()
    ]

    ignore = {
        "NOT ON",
        "SUN",
        "ONLY",
        "AIR",
        "CONDITION",
        "Air",
        "Condition",
        "12 CAR",
        "15 CAR"
    }

    stations = [
        s
        for s in stations
        if s not in ignore
    ]

    for col in range(1, min(len(body_row), len(trains)+1)):

        train = trains[col-1]

        cell = clean_text(body_row[col])

        times = TIME_REGEX.findall(cell)

        if len(times) == 0:
            continue

        for seq, (station, time) in enumerate(zip(stations, times), start=1):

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

def parse_western_pdf(pdf_path, line, direction):

    trains = []

    train_stops = []

    with pdfplumber.open(pdf_path) as pdf:

        print(f"\nParsing {line} : {pdf_path.name}")

        for page in pdf.pages:

            table = page.extract_table()

            if table is None:
                continue

            if len(table) < 3:
                continue

            header = table[1]
            body = table[2]

            page_trains = extract_trains(
                header,
                line,
                direction
            )

            page_stops = parse_body(
                body,
                page_trains,
                line,
                direction
            )

            trains.extend(page_trains)
            train_stops.extend(page_stops)

    print(f"Trains Parsed : {len(trains)}")
    print(f"Stops Parsed  : {len(train_stops)}")

    return trains, train_stops