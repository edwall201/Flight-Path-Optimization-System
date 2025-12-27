import random
import math

# generate small, medium, large datasets
# each dataset contains: V, edges, weighted_edges
# the data is randomly generated for banchmarking
# if u==v, weight =0 means no self loop

def calculate_distance(coord1, coord2):
    x1, y1 = coord1
    x2, y2 = coord2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
def random_data(name):
    if name == 'Small':
        V = 24
        edges = []
        weights = []
        for _ in range(24):
            u = random.randint(0, V - 1)
            v = random.randint(0, V - 1)
            edges.append((u, v))
        for edge in edges:
            u = edge[0]
            v = edge[1]
            if u == v:
                weight = 0
            else:
                weight = random.randint(100, 1000)
            weights.append(weight)
        return V, edges, weights
    
    elif name == 'Medium':
        edges = []
        weights = []
        V = 200
        for _ in range(3000):
            u = random.randint(0, V - 1)
            v = random.randint(0, V - 1)
            edges.append((u, v))
        for edge in edges:
            u = edge[0]
            v = edge[1]
            if u == v:
                weight = 0
            else:
                weight = random.randint(100, 1000)
            weights.append(weight)
        return V, edges, weights
    
    elif name == 'Large':
        V = 500
        edges = []
        weights= []
        for _ in range(15000):
            u = random.randint(0, V - 1)
            v = random.randint(0, V - 1)
            edges.append((u, v))
        for edge in edges:
            if u == v:
                weight = 0
            else:   
                weight = random.randint(100, 1000)
            weights.append (weight)
        return V, edges, weights
    
    return 0, [], [], 'NA'

def random_data_with_coords(name):
    if name == 'Small':
        V = 24
        E_count = 200
    elif name == 'Medium':
        V = 200
        E_count = 3000
    elif name == 'Large':
        V = 500
        E_count = 15000
    else:
        return 0, [], [], {}

    coordinates = {}
    for i in range(V):
        x = random.uniform(-180, 180) 
        y = random.uniform(-90, 90)   
        coordinates[i] = (x, y)
        
    edges = []
    for _ in range(E_count):
        u = random.randint(0, V - 1)
        v = random.randint(0, V - 1)
        edges.append((u, v))

    weights = []
    for u, v in edges:
        coord_u = coordinates[u]
        coord_v = coordinates[v]
        if u == v:
            weight = 0
        else:
            weight = calculate_distance(coord_u, coord_v)
        weights.append(weight)
        
    return V, edges, weights, coordinates
