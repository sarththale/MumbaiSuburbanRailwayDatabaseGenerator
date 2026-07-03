from pathlib import Path

# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# ==========================================================
# OUTPUT FILES
# ==========================================================

STATIONS_CSV = OUTPUT_DIR / "stations.csv"
TRAINS_CSV = OUTPUT_DIR / "trains.csv"
TRAIN_STOPS_CSV = OUTPUT_DIR / "train_stops.csv"
INTERCHANGES_CSV = OUTPUT_DIR / "interchanges.csv"
EDGES_CSV = OUTPUT_DIR / "edges.csv"

EXCEL_OUTPUT = OUTPUT_DIR / "railway_database.xlsx"
JSON_OUTPUT = OUTPUT_DIR / "railway_database.json"

# ==========================================================
# PDF CONFIGURATION
# ==========================================================

PDFS = [

    {
        "file": "harbour_up.pdf",
        "parser": "harbour",
        "line": "Harbour",
        "direction": "UP"
    },

    {
        "file": "harbour_down.pdf",
        "parser": "harbour",
        "line": "Harbour",
        "direction": "DOWN"
    },

    {
        "file": "central_up.pdf",
        "parser": "central",
        "line": "Central",
        "direction": "UP"
    },

    {
        "file": "central_down.pdf",
        "parser": "central",
        "line": "Central",
        "direction": "DOWN"
    },

    {
        "file": "western_up.pdf",
        "parser": "western",
        "line": "Western",
        "direction": "UP"
    },

    {
        "file": "western_down.pdf",
        "parser": "western",
        "line": "Western",
        "direction": "DOWN"
    },

    {
        "file": "trans_harbour.pdf",
        "parser": "transharbour",
        "line": "Trans Harbour",
        "direction": "BOTH"
    },

    {
        "file": "uran.pdf",
        "parser": "uran",
        "line": "Uran",
        "direction": "BOTH"
    }

]

# ==========================================================
# STATION CODE MAPPING
# Used by Trans Harbour parser
# ==========================================================

STATION_CODES = {

    "TNA": "Thane",
    "DIGH": "Dighe",
    "AIRL": "Airoli",
    "RABE": "Rabale",
    "GNSL": "Ghansoli",
    "KPHN": "Kopar Khairane",
    "TUH": "Turbhe",
    "SNPD": "Sanpada",
    "VSH": "Vashi",
    "MNKD": "Mankhurd",
    "GV": "Govandi",
    "CHMB": "Chembur",
    "TKNG": "Tilaknagar",
    "CLA": "Kurla",
    "JNJ": "Juinagar",
    "NEU": "Nerul",
    "SWDV": "Seawoods Darave",
    "BEPR": "Belapur CBD",
    "KHAG": "Kharghar",
    "MANR": "Mansarovar",
    "KNDS": "Khandeshwar",
    "PNVL": "Panvel",
    "TRGR": "Targhar"
}

# ==========================================================
# WESTERN PARSER
# Rows to Ignore
# ==========================================================

WESTERN_IGNORE_ROWS = {

    "",
    "12 CAR",
    "15 CAR",
    "NOT ON",
    "NOT ON SUN",
    "SUN",
    "ONLY",
    "AIR CONDITION",
    "AIR",
    "CONDITION"

}

# ==========================================================
# TIME FORMAT
# ==========================================================

TIME_REGEX = r"^\d{2}:\d{2}$"

# ==========================================================
# STATION ID PREFIX
# ==========================================================

STATION_PREFIX = "ST"

# ==========================================================
# WALKING TIME FOR INTERCHANGES (minutes)
# ==========================================================

DEFAULT_INTERCHANGE_TIME = 5