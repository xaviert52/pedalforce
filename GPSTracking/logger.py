import logging
import os
from config import LOG_DIR

# Asegurar ruta de logs
log_path = os.path.join(LOG_DIR, "gpstracking.log")

logger = logging.getLogger("GPSTracking")
logger.setLevel(logging.INFO)

# Formato del log
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

# Handler de consola
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Handler de archivo
file_handler = logging.FileHandler(log_path)
file_handler.setFormatter(formatter)

# Evita duplicados en handlers al recargar módulos
if not logger.handlers:
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)