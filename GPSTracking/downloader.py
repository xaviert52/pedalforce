import requests
from datetime import datetime
from config import KML_SOURCE_URL, DATA_DIR
from logger import logger
import os

def download():
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    filename = f"live_{timestamp}.kml"
    filepath = os.path.join(DATA_DIR, filename)

    try:
        r = requests.get(KML_SOURCE_URL)
        if r.status_code == 200:
            with open(filepath, 'wb') as f:
                f.write(r.content)
            logger.info(f"KML guardado exitosamente: {filepath}")
        else:
            logger.error(f"Error al descargar el archivo: Código {r.status_code}")
    except Exception as e:
        logger.exception(f"Excepción al intentar descargar el archivo: {e}")