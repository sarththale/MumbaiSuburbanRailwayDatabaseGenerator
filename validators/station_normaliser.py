from copy import deepcopy


# ==========================================================
# CANONICAL STATION NAMES
# ==========================================================

STATION_ALIASES = {

    # ======================================================
    # CENTRAL
    # ======================================================

    "CSMT": "Mumbai CSMT",
    "C.S.M.T.": "Mumbai CSMT",
    "MUMBAI CSMT": "Mumbai CSMT",

    "M'BAI CENTRAL (L)": "Mumbai Central",
    "Mumbai Central (L)": "Mumbai Central",

    "Mahim Jn": "Mahim Junction",
    "Mahim Jn.": "Mahim Junction",

    "Currey road": "Currey Road",
    "Currey ROAD": "Currey Road",

    "Bhivpuri road": "Bhivpuri Road",

    "King's Circle": "King's Circle",

    "DADAR": "Dadar",
    "KURLA": "Kurla",

    # ======================================================
    # HARBOUR
    # ======================================================

    "Belapur CBD": "CBD Belapur",

    "Seawood Darave Karave": "Seawoods–Darave",
    "Seawoods Darave": "Seawoods–Darave",
    "Seawood Darave": "Seawoods–Darave",

    # ======================================================
    # WESTERN
    # ======================================================

    "CHURCHGATE": "Churchgate",

    "BANDRA": "Bandra",

    "ANDHERI": "Andheri",

    "BORIVALI": "Borivali",

    "BHAYANDAR": "Bhayandar",

    "VIRAR": "Virar",

    "RAM MANDIR": "Ram Mandir",

    "KHAR ROAD": "Khar Road",

    "SANTA CRUZ": "Santa Cruz",

    "VILE PARLE": "Vile Parle",

    # ======================================================
    # TRANS HARBOUR
    # ======================================================

    "BELAPUR": "Belapur",

    # ======================================================
    # URAN
    # ======================================================

    "BAMANDONGRI": "Bamandongri",

    "DRONAGIRI": "Dronagiri",

    "KHARKOPAR": "Kharkopar",

    "TARGHAR": "Targhar",

    "NHAVA-SHEVA": "Nhava Sheva",

    # ======================================================
    # CASE FIXES
    # ======================================================

    "MASJID": "Masjid",

    "SANDHURST ROAD": "Sandhurst Road",

    "BYCULLA": "Byculla",

    "PAREL": "Parel",

    "MATUNGA": "Matunga",

    "SION": "Sion",

    "GHATKOPAR": "Ghatkopar",

    "THANE": "Thane",

    "VASHI": "Vashi",

    "NERUL": "Nerul",

    "PANVEL": "Panvel",

    "KHARGHAR": "Kharghar",

    "JUINAGAR": "Juinagar",

    "CHEMBUR": "Chembur",

    "MANKHURD": "Mankhurd",

    "SANPADA": "Sanpada",

    "KHANDESHWAR": "Khandeshwar",

    "MANSAROVAR": "Mansarovar",

    "TILAKNAGAR": "Tilaknagar",

    "CHUNABHATTI": "Chunabhatti",

    "GTB NAGAR": "GTB Nagar",

    "GOREGAON": "Goregaon",

}


# ==========================================================
# NORMALISE ONE NAME
# ==========================================================

def normalise_station_name(name):

    if name is None:
        return None

    name = str(name).strip()

    # Remove duplicate spaces
    name = " ".join(name.split())

    # Apply alias first
    if name in STATION_ALIASES:
        return STATION_ALIASES[name]

    # Standard title case
    name = name.title()

    # Preserve abbreviations
    name = name.replace("Csmt", "CSMT")
    name = name.replace("Gtb", "GTB")
    name = name.replace("Jn", "Junction")

    return name

# ==========================================================
# NORMALISE TRAIN STOPS
# ==========================================================

def normalise_train_stops(train_stops):

    stops = deepcopy(train_stops)

    for stop in stops:

        stop.station_name = normalise_station_name(
            stop.station_name
        )

    return stops


# ==========================================================
# UNIQUE STATIONS
# ==========================================================

def get_unique_station_names(train_stops):

    stations = sorted({

        normalise_station_name(
            stop.station_name
        )

        for stop in train_stops

        if stop.station_name

    })

    return stations


# ==========================================================
# REPORT
# ==========================================================

def station_report(train_stops):

    stations = get_unique_station_names(train_stops)

    print("\n" + "=" * 70)
    print("STATION NORMALISER")
    print("=" * 70)

    print(f"Unique Stations : {len(stations)}")

    print("\nFirst 30 Stations\n")

    for station in stations[:30]:

        print(station)

    return stations