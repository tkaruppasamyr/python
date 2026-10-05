import math

def haversine(lat1, lon1, lat2, lon2):
    # convert degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])

    # differences
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # haversine formula
    a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))

    r = 6371  # Earth radius in KM
    return c * r


def validate_location(emp_lat:float, emp_lon:float, office:len(list[float])=2):
    distance = haversine(emp_lat, emp_lon, office.lat, office.lon)

    if distance <= 0.1:  # 0.1 km = 100 meters
        print("Allowed to check-in")
    else:
        print("Outside office location")
    return distance <= office.radius

if __name__ == '__main__':
    validate_location(11.01,11.02,[11.03,11.04])