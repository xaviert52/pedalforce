from geopy.distance import geodesic

def deduplicate_coordinates(coords):
    seen = set()
    unique = []
    for c in coords:
        if c not in seen:
            seen.add(c)
            unique.append(c)
    return unique

def calculate_total_distance(coords):
    dist = 0
    for i in range(1, len(coords)):
        dist += geodesic(coords[i - 1], coords[i]).km
    return dist

def filter_top_pilots(data_by_pilot, min_distance_km=30):
    top_pilots = {}
    for pilot, coords in data_by_pilot.items():
        clean_coords = deduplicate_coordinates(coords)
        distance = calculate_total_distance(clean_coords)
        if distance >= min_distance_km:
            top_pilots[pilot] = clean_coords
    return top_pilots