# Mumbai Suburban Railway Database Generator

A Python-based data pipeline that converts official Mumbai Suburban Railway timetable PDFs into a normalized railway database.

The generated database is intended to power the **NSS Event Tracker Journey Planner**, but can also be used for route planning, railway analytics, visualization, and graph algorithms.

---

## Features

- Parses official Mumbai Suburban Railway timetable PDFs
- Supports all suburban railway lines:
  - Central
  - Harbour
  - Western
  - Trans Harbour
  - Uran
- Normalizes station names
- Builds a railway network graph
- Detects interchange stations
- Exports data to:
  - CSV
  - Excel (.xlsx)
  - JSON

---

## Project Structure

```
RailwayDatabaseGenerator/

├── builders/
│   ├── station_builder.py
│   ├── train_builder.py
│   ├── network_builder.py
│   └── interchange_detector.py
│
├── exporters/
│   ├── csv_exporter.py
│   ├── excel_exporter.py
│   └── json_exporter.py
│
├── input/
│   └── README.md
│
├── output/
│
├── parsers/
│   ├── harbour_parser.py
│   ├── central_parser.py
│   ├── western_parser.py
│   ├── transharbour_parser.py
│   └── uran_parser.py
│
├── validators/
│   ├── duplicate_checker.py
│   ├── station_normaliser.py
│   └── validator.py
│
├── config.py
├── dispatcher.py
├── models.py
├── main.py
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Architecture

```
Official Timetable PDFs
            │
            ▼
      PDF Dispatcher
            │
            ▼
    Line-specific Parsers
            │
            ▼
       Data Validation
            │
            ▼
  Station Normalisation
            │
            ▼
     Station Builder
            │
            ▼
      Train Builder
            │
            ▼
     Network Builder
            │
            ▼
  Interchange Detector
            │
            ▼
 CSV / Excel / JSON Export
```

---

## Input

Place the official timetable PDFs inside the `input/` folder.

Expected filenames:

```
central_up.pdf
central_down.pdf

harbour_up.pdf
harbour_down.pdf

western_up.pdf
western_down.pdf

trans_harbour.pdf

uran.pdf
```

---

## Output

The generator creates:

```
output/

stations.csv

trains.csv

train_stops.csv

edges.csv

interchanges.csv

railway_database.xlsx

railway_database.json
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/RailwayDatabaseGenerator.git
```

Move into the project

```bash
cd RailwayDatabaseGenerator
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Add timetable PDFs to the `input` folder.

Run

```bash
python main.py
```

---

## Current Status

Version: **v1.0**

Implemented

- PDF parsing
- Data validation
- Station normalization
- Station builder
- Train builder
- Network builder
- Interchange detection
- CSV export
- Excel export
- JSON export

---

## Future Work

- Journey Planner
- Shortest path algorithms
- Route optimization
- Platform information
- Fare calculation
- GTFS export
- Real-time train integration

---

## Author

**Sarth Thale**

B.Tech EXTC Student

Vidyalankar Institute of Technology

---

## License

This project is licensed under the MIT License.