from downloader import download
from parser import parse_all
from aggregator import filter_top_pilots
from converter import convert_to_gpx
from config import MIN_DISTANCE_KM, DATA_DIR, DOWNLOAD_INTERVAL_MINUTES
from logger import logger
import schedule
import time
import traceback

def run_pipeline():
    try:
        logger.info("GPSTracking iniciado...")
        
        # Paso 1: Descargar el archivo KML más reciente
        filepath = download()

        # Paso 2: Parsear el archivo descargado
        raw_data = parse_all(DATA_DIR)
        logger.info(f"parsed data")

        # Paso 3: Filtrar los pilotos con mejor recorrido
        top_pilots = filter_top_pilots(raw_data, min_distance_km=MIN_DISTANCE_KM)
        logger.info(f"aggregator ejecutado")

        # Paso 4: Convertir a archivos GPX
        convert_to_gpx(top_pilots)

        logger.info("Pipeline ejecutado correctamente.\n")

    except Exception as e:
        logger.error("Error en la ejecución del pipeline:")
        logger.error(traceback.format_exc())

# Ejecutar cada X minutos
schedule.every(DOWNLOAD_INTERVAL_MINUTES).minutes.do(run_pipeline)

if __name__ == "__main__":
    logger.info("Sistema de seguimiento GPS iniciado...")
    run_pipeline()  # Primera ejecución inmediata
    while True:
        schedule.run_pending()
        time.sleep(1)