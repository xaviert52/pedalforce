import os
from fastkml import kml

def parse_kml_file(file_path):
    pilot_data = {}

    with open(file_path, 'rb') as f:
        content = f.read()

    k_doc = kml.KML()
    k_doc.from_string(content)

    for f1 in k_doc.features:
        for f2 in getattr(f1, 'features', []):
            for placemark in getattr(f2, 'features', []):
                name = placemark.name or "Unknown"
                coords = list(placemark.geometry.coords) if placemark.geometry else []
                if name not in pilot_data:
                    pilot_data[name] = []
                pilot_data[name].extend(coords)
    return pilot_data

def parse_all(data_folder="data"):
    all_data = {}
    for file in os.listdir(data_folder):
        if file.endswith(".kml"):
            path = os.path.join(data_folder, file)
            kml_data = parse_kml_file(path)
            for pilot, coords in kml_data.items():
                all_data.setdefault(pilot, []).extend(coords)
    return all_data