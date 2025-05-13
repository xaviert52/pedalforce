import os
import gpxpy
import gpxpy.gpx

from config import OUTPUT_DIR
from logger import logger

def convert_to_gpx(data_by_pilot):
    logger.info(f"Generando GPX para {len(data_by_pilot)} pilotos...")
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    for pilot, coords in data_by_pilot.items():
        gpx = gpxpy.gpx.GPX()
        gpx_track = gpxpy.gpx.GPXTrack()
        gpx.tracks.append(gpx_track)
        gpx_segment = gpxpy.gpx.GPXTrackSegment()
        gpx_track.segments.append(gpx_segment)

        for coord in coords:
            gpx_segment.points.append(
                gpxpy.gpx.GPXTrackPoint(longitude=coord[1], latitude=coord[0])
            )

        filename = os.path.join(OUTPUT_DIR, f"{pilot.replace(' ', '_')}.gpx")
        with open(filename, 'w') as f:
            f.write(gpx.to_xml())

        logger.info(f"Archivo GPX generado para {pilot}: {filename}")