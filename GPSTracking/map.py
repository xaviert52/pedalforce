from flask import Flask, render_template_string
from lxml import etree
import folium

app = Flask(__name__)

KML_FILE = 'data/live_2025-05-17_06-30-11.kml'

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>GPSTracking Map</title>
    {{ map_html|safe }}
</head>
<body>
</body>
</html>
"""

def extract_placemark_coords(kml_path):
    with open(kml_path, 'rb') as f:
        tree = etree.parse(f)

    ns = {
        'kml': 'http://earth.google.com/kml/2.1',
        'gx': 'http://www.google.com/kml/ext/2.2'
    }

    placemarks = tree.findall('.//kml:Placemark', namespaces=ns)
    coords_data = []

    for pm in placemarks:
        name_el = pm.find('kml:name', ns)
        name = name_el.text.strip() if name_el is not None else "Sin nombre"
        coord_text = None

        # Try Point
        point = pm.find('.//kml:Point/kml:coordinates', ns)
        if point is not None:
            coord_text = point.text.strip()

        # Try LineString
        if coord_text is None:
            line = pm.find('.//kml:LineString/kml:coordinates', ns)
            if line is not None:
                coords = line.text.strip().split()
                coord_text = coords[-1]

        # Try gx:Track
        if coord_text is None:
            gx_coords = pm.findall('.//gx:Track/gx:coord', ns)
            if gx_coords:
                coord_text = gx_coords[-1].text.strip()

        if coord_text:
            try:
                lon, lat, *_ = map(float, coord_text.split(','))
                coords_data.append((name, lat, lon))
            except Exception as e:
                print(f"[WARN] Coord malformada en {name}: {coord_text}")
    
    return coords_data

@app.route('/')
def map_view():
    placemarks = extract_placemark_coords(KML_FILE)
    
    m = folium.Map(location=[0, 0], zoom_start=2)
    markers = []

    for name, lat, lon in placemarks:
        folium.Marker(
            location=[lat, lon],
            popup=f"<b>{name}</b><br>{lat:.6f}, {lon:.6f}"
        ).add_to(m)
        markers.append((lat, lon))

    if markers:
        m.fit_bounds([min(markers), max(markers)])

    return render_template_string(TEMPLATE, map_html=m._repr_html_())

if __name__ == '__main__':
    app.run(debug=True, port=5000)
