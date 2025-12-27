# V is an int representation of how many verticies there are
# edges is a list of edges in the graph
def create_undirected_graph_matrix(V, edges):
    matrix = [[0 for _ in range(V)] for _ in range(V)]

    for edge in edges:
        u = edge[0]
        v = edge[1]
        matrix[u][v] = 1
        matrix[v][u] = 1

    return matrix

# V is an int representation of how many verticies there are
# edge is a list of edges in the graph
def create_directed_graph_matrix(V, edges):
    matrix = [[0 for _ in range(V)] for _ in range(V)]
    for edge in edges:
        u = edge[0]
        v = edge[1]
        matrix[u][v] = 1
    return matrix

# V is an int representation of how many verticies there are
# edge is a list of edges in the graph
# weight is the weight of the edge
def create_undirected_weighted_graph_matrix(V, edges, weights):
    matrix = [[0 for _ in range(V)] for _ in range(V)]
    for i, edge in enumerate(edges):
        u = edge[0]
        v = edge[1]
        weight = weights[i]
        matrix[u][v] = weight
        matrix[v][u] = weight
    return matrix

def create_directed_weighted_graph_matrix(V, edges, weights):
    matrix = [[0 for _ in range(V)] for _ in range(V)] 
    for i, edge in enumerate(edges):
        u = edge[0]
        v = edge[1]
        weight = weights[i]
        matrix[u][v] = weight
        
    return matrix
