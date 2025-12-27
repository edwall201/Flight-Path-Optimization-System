from generateData import calculate_distance

def create_weighted_sparse_list(V, edges, weights):
    # design the sparse list by dictionary
    # e.g. 0: [(1, 10), (2, 5)] means from node 0 to node 1 with weight 10, to node 2 with weight 5
    sparse_list = {}
    for i in range(V):
        sparse_list[i] = []
    for i, edge in enumerate(edges):
        u = edge[0]
        v = edge[1]
        weight = weights[i]
        sparse_list[u].append((v, weight))
    return sparse_list

def create_unweighted_sparse_list_coord(V, edges, coordinates):
    sparse_list = {}
    for i in range(V):
        sparse_list[i] = []
    for edge in edges:
        u = edge[0]
        v = edge[1]
        coord_u = coordinates[u]
        coord_v = coordinates[v]
        weight = calculate_distance(coord_u, coord_v)
        sparse_list[u].append((v, weight))        
    return sparse_list