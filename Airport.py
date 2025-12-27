import math
from TestData.AIRPORT_24 import AIRPORTS_24 as AIRPORTS_24
from TestData.AIRPORT_200 import AIRPORTS_200 as AIRPORTS_200
from TestData.AIRPORT_500 import AIRPORTS_500 as AIRPORTS_500
from TestData.ROUTES_170 import ROUTES_170 as ROUTES_170
from TestData.ROUTES_3000 import ROUTES_3000 as ROUTES_3000
from TestData.ROUTES_15000 import ROUTES_15000 as ROUTES_15000
from AirportClass import Airport

DATASET_MAP = {'Small': {'airports': AIRPORTS_24, 'routes': ROUTES_170, 'runs': 500}, 'Medium': {'airports': AIRPORTS_200, 'routes': ROUTES_3000, 'runs': 300},'Large': {'airports': AIRPORTS_500, 'routes': ROUTES_15000, 'runs': 100} }

def haversine_distance(airport1, airport2):
    lat1, lon1 = airport1.latitude, airport1.longitude
    lat2, lon2 = airport2.latitude, airport2.longitude
    r = 6371    
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    temp1 = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    temp2 = 2 * math.atan2(math.sqrt(temp1), math.sqrt(1 - temp1))
    distance = r * temp2
    return distance


def get_airport_data(size_name):
    #loat the dataset based on size_name
    data = DATASET_MAP[size_name]
    AIRPORTS = data['airports']
    ROUTES = data['routes']

    #process the data to create graph 
    airport_codes = list(AIRPORTS.keys())
    V = len(airport_codes)
    #code to index mean mapping the airport code to index to use in graph
    #e.g 'JFK':0, 'LAX':1,...
    code_to_index = {code: idx for idx, code in enumerate(airport_codes)}
    edges = []
    weights = []
    coords = {}
    for code, index in code_to_index.items():
        coords[index] = (AIRPORTS[code].latitude, AIRPORTS[code].longitude)
        
    for air_code, destinations in ROUTES.items():
        u = code_to_index[air_code]
        airport_u = AIRPORTS[air_code]
        
        for dest_code in destinations:
            if dest_code not in code_to_index:
                 continue 

            v = code_to_index[dest_code]
            airport_v = AIRPORTS[dest_code]
            weight = haversine_distance(airport_u, airport_v)
            # set weight to 0 if self-loop
            if u == v:
                weight = 0
            edges.append((u, v))
            weights.append(weight)
            
    return V, edges, weights, code_to_index, coords