import time
import random
from Airport import Airport, get_airport_data, DATASET_MAP
from algorithms_v1 import bfs, dfs, dijkstra_weighted
from algorithms_v2 import bfs_sparse, dfs_sparse, dijkstra_sparse, dijkstra_heap_sparse, a_star_sparse
from algorithms_v3 import k_shortest_matrix, k_shortest_sparse, constrain_matrix, constrain_sparse
from graph_matrix import create_directed_weighted_graph_matrix
from graph_list import create_weighted_sparse_list 


#let user choose the start_node and end_node, if not provided, random generate
def run_benchmark(algo, graph_data, V, times, coords, is_weighted=False, start_idx=None, end_idx=None, k = 0, max = 0):
    total_time = 0
    is_astar = (algo.__name__ == 'a_star_sparse') 
    is_k_shortest = (algo.__name__ == 'k_shortest_matrix')or (algo.__name__ == 'k_shortest_sparse')
    is_constrained = (algo.__name__ == 'contrain_matrix') or algo.__name__ == ('contrain_sparse')
    for _ in range(times):
        if start_idx is not None and end_idx is not None:
            start_node = start_idx
            end_node = end_idx
        else:
            start_node = random.randint(0, V - 1)
            end_node = random.randint(0, V - 1)
        start_time = time.perf_counter()
        
        if is_astar:
            algo(graph_data, start_node, end_node, coords)
        elif is_k_shortest:
            algo(graph_data, start_node, end_node, k)
        elif is_constrained:
            algo(graph_data, start_node, max)
        elif is_weighted:
            algo(graph_data, start_node)
        else:
            algo(graph_data, start_node, end_node)
            
        end_time = time.perf_counter()
        total_time += (end_time - start_time)
        
    average_time = (total_time / times) * 1000
    return average_time

def airport_test_small_matrix():
    print("Running Small Airport Dataset TEST ")
    V, edges, weights, code_to_index, coords = get_airport_data('Small') 
    runs = DATASET_MAP['Small']['runs'] 
    dummy_weights = [1] * len(edges) 
    
    # -----------------------BFS/DFS (Unweighted Matrix)------------------------
    graph_unweighted = create_directed_weighted_graph_matrix(V, edges, dummy_weights)
    avg_bfs = run_benchmark(bfs, graph_unweighted, V, runs, coords, is_weighted=False)
    print(f"BFS: {avg_bfs:.4f} ms")
    avg_dfs = run_benchmark(dfs, graph_unweighted, V, runs, coords, is_weighted=False)
    print(f"DFS: {avg_dfs:.4f} ms")
    # -----------------------Dijkstra (Weighted Matrix)------------------------
    graph_weighted = create_directed_weighted_graph_matrix(V, edges, weights)
    avg_dijkstra = run_benchmark(dijkstra_weighted, graph_weighted, V, runs, coords, is_weighted=True)
    print(f"Dijkstra: {avg_dijkstra:.4f} ms")

def airport_test_medium_matrix():
    print("Running Medium Airport Dataset TEST")
    V, edges, weights, code_to_index, coords = get_airport_data('Medium') 
    runs = DATASET_MAP['Medium']['runs'] 
    dummy_weights = [1] * len(edges) 
    
    # -----------------------BFS/DFS (Unweighted Matrix)------------------------
    graph_unweighted = create_directed_weighted_graph_matrix(V, edges, dummy_weights)
    avg_bfs = run_benchmark(bfs, graph_unweighted, V, runs, coords, is_weighted=False)
    print(f"BFS: {avg_bfs:.4f} ms")
    avg_dfs = run_benchmark(dfs, graph_unweighted, V, runs, coords, is_weighted=False)
    print(f"DFS: {avg_dfs:.4f} ms")
    # -----------------------Dijkstra (Weighted Matrix)------------------------
    graph_weighted = create_directed_weighted_graph_matrix(V, edges, weights)
    avg_dijkstra = run_benchmark(dijkstra_weighted, graph_weighted, V, runs, coords, is_weighted=True)
    print(f"Dijkstra: {avg_dijkstra:.4f} ms")   

def airport_test_large_matrix():
    print("Running Large Airport Dataset TEST")
    V, edges, weights, code_to_index, coords = get_airport_data('Large') 
    runs = DATASET_MAP['Large']['runs'] 
    dummy_weights = [1] * len(edges) 
    # -----------------------BFS/DFS (Unweighted Matrix)------------------------
    graph_unweighted = create_directed_weighted_graph_matrix(V, edges, dummy_weights)
    avg_bfs = run_benchmark(bfs, graph_unweighted, V, runs, coords, is_weighted=False)
    print(f"BFS: {avg_bfs:.4f} ms")
    avg_dfs = run_benchmark(dfs, graph_unweighted, V, runs, coords, is_weighted=False)
    print(f"DFS: {avg_dfs:.4f} ms")
    # -----------------------Dijkstra (Weighted Matrix)------------------------
    graph_weighted = create_directed_weighted_graph_matrix(V, edges, weights)
    avg_dijkstra = run_benchmark(dijkstra_weighted, graph_weighted, V, runs, coords, is_weighted=True)
    print(f"Dijkstra: {avg_dijkstra:.4f} ms")

def airport_test_small_sparse_list():
    print("Running Small Airport Dataset TEST ")    
    V, edges, weights, code_to_index, coords = get_airport_data('Small') 
    runs = DATASET_MAP['Small']['runs'] 
    dummy_weights = [1] * len(edges) 
    graph_unweighted_sparse = create_weighted_sparse_list(V, edges, dummy_weights)
    graph_weighted_sparse = create_weighted_sparse_list(V, edges, weights)
    # -----------------------Sparse BFS/DFS------------------------
    avg_bfs = run_benchmark(bfs_sparse, graph_unweighted_sparse, V, runs, coords, is_weighted=False)
    print(f"Sparse BFS: {avg_bfs:.4f} ms")
    avg_dfs = run_benchmark(dfs_sparse, graph_unweighted_sparse, V, runs, coords, is_weighted=False)
    print(f"Sparse DFS: {avg_dfs:.4f} ms")

    # -----------------------Sparse Dijkstra------------------------
    avg_dijkstra = run_benchmark(dijkstra_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=True)
    print(f"Sparse Dijkstra: {avg_dijkstra:.4f} ms")
    
    # -----------------------Heap Dijkstra------------------------
    avg_heap_dijkstra = run_benchmark(dijkstra_heap_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=True)
    print(f"Heap Dijkstra:   {avg_heap_dijkstra:.4f} ms")

def airport_test_medium_sparse_list():
    print("Running Medium Airport Dataset TEST")    
    V, edges, weights, code_to_index, coords = get_airport_data('Medium') 
    runs = DATASET_MAP['Medium']['runs'] 
    dummy_weights = [1] * len(edges) 
    graph_unweighted_sparse = create_weighted_sparse_list(V, edges, dummy_weights)
    graph_weighted_sparse = create_weighted_sparse_list(V, edges, weights)
    # -----------------------Sparse BFS/DFS------------------------
    avg_bfs = run_benchmark(bfs_sparse, graph_unweighted_sparse, V, runs, coords, is_weighted=False)
    print(f"Sparse BFS: {avg_bfs:.4f} ms")
    avg_dfs = run_benchmark(dfs_sparse, graph_unweighted_sparse, V, runs, coords, is_weighted=False)
    print(f"Sparse DFS: {avg_dfs:.4f} ms")

    # -----------------------Sparse Dijkstra------------------------
    avg_dijkstra = run_benchmark(dijkstra_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=True)
    print(f"Sparse Dijkstra: {avg_dijkstra:.4f} ms")
    
    # -----------------------Heap Dijkstra------------------------
    avg_heap_dijkstra = run_benchmark(dijkstra_heap_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=True)
    print(f"Heap Dijkstra:   {avg_heap_dijkstra:.4f} ms")

def airport_test_large_sparse_list():
    print("Running Large Airport Dataset TEST")    
    V, edges, weights, code_to_index, coords = get_airport_data('Large') 
    runs = DATASET_MAP['Large']['runs'] 
    dummy_weights = [1] * len(edges) 
    graph_unweighted_sparse = create_weighted_sparse_list(V, edges, dummy_weights)
    graph_weighted_sparse = create_weighted_sparse_list(V, edges, weights)
    # -----------------------Sparse BFS/DFS------------------------
    avg_bfs = run_benchmark(bfs_sparse, graph_unweighted_sparse, V, runs, coords, is_weighted=False)
    print(f"Sparse BFS: {avg_bfs:.4f} ms")
    avg_dfs = run_benchmark(dfs_sparse, graph_unweighted_sparse, V, runs, coords, is_weighted=False)
    print(f"Sparse DFS: {avg_dfs:.4f} ms")

    # -----------------------Sparse Dijkstra------------------------
    avg_dijkstra = run_benchmark(dijkstra_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=True)
    print(f"Sparse Dijkstra: {avg_dijkstra:.4f} ms")
    
    # -----------------------Heap Dijkstra------------------------
    avg_heap_dijkstra = run_benchmark(dijkstra_heap_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=True)
    print(f"Heap Dijkstra: {avg_heap_dijkstra:.4f} ms")

    #----------------------------A*---------------------------------------
    avg_astar = run_benchmark(a_star_sparse, graph_weighted_sparse, V, runs, coords, is_weighted= True)
    print(f"A star: {avg_astar:.4f} ms")

def airport_optional_small():
    print("Running Small Airport Dataset TEST ")
    V, edges, weights, code_to_index, coords = get_airport_data('Small') 
    runs = DATASET_MAP['Small']['runs'] 
    graph_weighted_matrix = create_directed_weighted_graph_matrix(V, edges, weights)
    graph_weighted_sparse =  create_weighted_sparse_list(V, edges, weights)
    # -----------------------K-Shortest Matrix------------------------
    avg_k_shortest = run_benchmark(k_shortest_matrix, graph_weighted_matrix, V, runs, coords, is_weighted=False, k=5)
    print(f"K-Shortest Matrix (K={5}): {avg_k_shortest:.4f} ms")
    # -----------------------K-Shortest Sparse------------------------
    avg_k_shortest = run_benchmark(k_shortest_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=False, k=5)
    print(f"K-Shortest Sparse (K={5}): {avg_k_shortest:.4f} ms")

    # -----------------------Constrained Dijkstra Matrix------------------------
    avg_constrained = run_benchmark(constrain_matrix, graph_weighted_matrix, V, runs, coords, is_weighted=False, max=4)
    print(f"Constrained Matrix (MaxStops={4}): {avg_constrained:.4f} ms")
    # -----------------------Constrained Dijkstra Sparse------------------------
    avg_constrained = run_benchmark(constrain_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=False, max=4)
    print(f"Constrained Sparse (MaxStops={4}): {avg_constrained:.4f} ms")

def airport_optional_medium():
    print("Running Medium Airport Dataset TEST ")
    V, edges, weights, code_to_index, coords = get_airport_data('Medium') 
    runs = DATASET_MAP['Medium']['runs'] 
    graph_weighted_matrix = create_directed_weighted_graph_matrix(V, edges, weights)
    graph_weighted_sparse =  create_weighted_sparse_list(V, edges, weights)

    # -----------------------K-Shortest Matrix------------------------
    avg_k_shortest = run_benchmark(k_shortest_matrix, graph_weighted_matrix, V, runs, coords, is_weighted=False, k=5)
    print(f"K-Shortest Matrix (K={5}): {avg_k_shortest:.4f} ms")
    # -----------------------K-Shortest Sparse------------------------
    avg_k_shortest = run_benchmark(k_shortest_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=False, k=5)
    print(f"K-Shortest Sparse (K={5}): {avg_k_shortest:.4f} ms")

    # -----------------------Constrained Dijkstra Matrix------------------------
    avg_constrained = run_benchmark(constrain_matrix, graph_weighted_matrix, V, runs, coords, is_weighted=False, max=4)
    print(f"Constrained Matrix (MaxStops={4}): {avg_constrained:.4f} ms")
    # -----------------------Constrained Dijkstra Sparse------------------------
    avg_constrained = run_benchmark(constrain_sparse, graph_weighted_sparse, V, runs, coords, is_weighted=False, max=4)
    print(f"Constrained Sparse (MaxStops={4}): {avg_constrained:.4f} ms")

def airport_optional_Large():
    print("Running Large Airport Dataset TEST ")
    V, edges, weights, code_to_index, coords = get_airport_data('Large') 
    runs = DATASET_MAP['Medium']['runs'] 
    graph_weighted_matrix = create_directed_weighted_graph_matrix(V, edges, weights)
    graph_weighted_sparse =  create_weighted_sparse_list(V, edges, weights)
    
    # -----------------------K-Shortest Matrix------------------------
    avg_k_shortest = run_benchmark(k_shortest_matrix, graph_weighted_matrix, V, 1, coords, is_weighted=False, k=5)
    print(f"K-Shortest Matrix (K={5}): {avg_k_shortest:.4f} ms")
    # -----------------------K-Shortest Sparse------------------------
    avg_k_shortest = run_benchmark(k_shortest_sparse, graph_weighted_sparse, V, 1, coords, is_weighted=False, k=5)
    print(f"K-Shortest Sparse (K={5}): {avg_k_shortest:.4f} ms")
    # -----------------------Constrained Dijkstra Matrix------------------------
    avg_constrained = run_benchmark(constrain_matrix, graph_weighted_matrix, V, 1, coords, is_weighted=False, max=4)
    print(f"Constrained Matrix (MaxStops={4}): {avg_constrained:.4f} ms")
    # -----------------------Constrained Dijkstra Sparse------------------------
    avg_constrained = run_benchmark(constrain_sparse, graph_weighted_sparse, V, 1, coords, is_weighted=False, max=4)
    print(f"Constrained Sparse (MaxStops={4}): {avg_constrained:.4f} ms")

if __name__ == '__main__':
    print("-------Phase 1 Test Data Result-------")
    airport_test_small_matrix()
    airport_test_medium_matrix()
    airport_test_large_matrix()
    print("-------Phase 2 Test Data Result-------")
    airport_test_small_sparse_list()
    airport_test_medium_sparse_list()
    airport_test_large_sparse_list()
    print("-------Optional Test Data Result)-------")
    airport_optional_small()
    airport_optional_medium()
    airport_optional_Large()

    