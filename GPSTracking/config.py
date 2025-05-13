import os

# Rutas de carpetas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Asegura que existan las carpetas necesarias
for path in [DATA_DIR, OUTPUT_DIR, LOG_DIR]:
    os.makedirs(path, exist_ok=True)

# Parámetros configurables
KML_SOURCE_URL = "https://tracking.sporttraxx.com/races/dixies-challenge-2025/kml/ge/"
DOWNLOAD_INTERVAL_MINUTES = 1
MIN_DISTANCE_KM = 0