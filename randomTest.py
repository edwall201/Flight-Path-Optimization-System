import time
import random
from graph_matrix import create_undirected_graph_matrix, create_undirected_weighted_graph_matrix, create_directed_graph_matrix 
from graph_list import create_weighted_sparse_list
from algorithms_v1 import bfs, dfs, dijkstra_weighted 
from algorithms_v2 import bfs_sparse, dfs_sparse, dijkstra_sparse, dijkstra_heap_sparse, a_star_sparse
from algorithms_v3 import k_shortest_matrix, k_shortest_sparse
from generateData import random_data, random_data_with_coords

# ------------------------------BaseCase Testing ---------------------------------------
# Testing every algorithm mutiple times and take the average time
def run_benchmark(algo, graph_data, V, times, is_weighted=False, coords =[], k_times = 0):
    is_astar = (algo.__name__ == 'a_star_sparse')
    is_kshortest = (algo.__name__ == 'k_shortest_matrix') or (algo.__name__ == 'k_shortest_sparse')
    total_time = 0
    for _ in range(times):
        start_node = random.randint(0, V - 1)
        end_node = random.randint(0, V - 1)
        start_time = time.perf_counter()
        if is_kshortest:
            algo(graph_data, start_node, end_node, k_times)
        elif is_astar:
            algo(graph_data, start_node, end_node, coords)
        elif is_weighted:
            algo(graph_data, start_node)
        else:
            algo(graph_data, start_node, end_node)
        end_time = time.perf_counter()
        total_time += (end_time - start_time)
    average_time = (total_time / times) * 1000
    return average_time
# ------------------------------------Phase1 ---------------------------------------
# ------------------------------Small Dataset Testing ---------------------------------------
#Every test function will generate random data, create graph and run benchmark
def small_bfs_matrix():
    V, edges, weights = random_data('Small')
    graph = create_undirected_graph_matrix(V, edges)
    runs = 500
    avg = run_benchmark(bfs, graph, V, runs, is_weighted=False)
    print("Small BFS: ", f"{avg:.4f} ms")

def small_dfs_matrix():
    V, edges, weights = random_data('Small')
    graph = create_undirected_graph_matrix(V, edges)
    runs = 500
    avg = run_benchmark(dfs, graph, V, runs, is_weighted=False)
    print("Small DFS: ", f"{avg:.4f} ms")

def small_dijkstra_matrix():
    V, edges, weights, coords = random_data_with_coords('Small')
    pairs = [(u, v) for u, v in edges]
    graph = create_undirected_weighted_graph_matrix(V, pairs, weights)
    runs = 500
    avg = run_benchmark(dijkstra_weighted, graph, V, runs, is_weighted=True)
    print("Small Dijkstra: ", f"{avg:.4f} ms")

def small_kth_path_martix():
    V, edges, weights = random_data('Small')
    graph = create_directed_graph_matrix(V, edges)
    runs = 500
    avg = run_benchmark(k_shortest_matrix, graph, V, runs, is_weighted=True, k_times=10)
    print("Small 10kest Shortest(Matrix): ", f"{avg:.4} ms")

# ------------------------------Medium Dataset Testing ---------------------------------------

def medium_bfs_matrix():
    V, edges, weights = random_data('Medium')
    graph = create_undirected_graph_matrix(V, edges)
    runs = 300
    avg = run_benchmark(bfs, graph, V, runs, is_weighted=False)
    print("Medium BFS: ", f"{avg:.4f} ms")

def medium_dfs_matrix():
    V, edges, weights = random_data('Medium')
    graph = create_undirected_graph_matrix(V, edges)
    runs = 300
    avg = run_benchmark(dfs, graph, V, runs, is_weighted=False)
    print("Medium DFS: ", f"{avg:.4f} ms")

def medium_dijkstra_matrix():
    V, edges, weights, coords = random_data_with_coords('Medium') 
    pairs = [(u, v) for u, v in edges]
    graph = create_undirected_weighted_graph_matrix(V, pairs, weights)
    runs = 300
    avg = run_benchmark(dijkstra_weighted, graph, V, runs, is_weighted=True)
    print("Medium Dijkstra: ", f"{avg:.4f} ms")

def medium_kth_path_martix():
    V, edges, weights = random_data('Medium')
    graph = create_directed_graph_matrix(V, edges)
    runs = 500
    avg = run_benchmark(k_shortest_matrix, graph, V, runs, is_weighted=True, k_times=10)
    print("Medium 10kest Shortest(Matrix): ", f"{avg:.4} ms")

# ------------------------------Large Dataset Testing ---------------------------------------
def large_bfs_matrix():
    V, edges, weights = random_data('Large')
    graph = create_undirected_graph_matrix(V, edges)
    runs = 200
    avg = run_benchmark(bfs, graph, V, runs, is_weighted=False)
    print("Large BFS: ", f"{avg:.4f} ms")

def large_dfs_matrix():
    V, edges, weighted_edges = random_data('Large')
    graph = create_undirected_graph_matrix(V, edges)
    runs = 200
    avg = run_benchmark(dfs, graph, V, runs, is_weighted=False)
    print("Large DFS: ", f"{avg:.4f} ms")

def large_dijkstra_matrix():
    V, edges, weights, coords = random_data_with_coords('Large')
    pairs = [(u, v) for u, v in edges]
    graph = create_undirected_weighted_graph_matrix(V, pairs, weights)
    runs = 200
    avg = run_benchmark(dijkstra_weighted, graph, V, runs, is_weighted=True)
    print("Large Dijkstra: " , f"{avg:.4f} ms")

def large_kth_path_martix():
    V, edges, weights = random_data('Large')
    graph = create_directed_graph_matrix(V, edges)
    runs = 500
    avg = run_benchmark(k_shortest_matrix, graph, V, runs, is_weighted=True, k_times=10)
    print("Large 10kest Shortest:(Matrix) ", f"{avg:.4} ms")

# ------------------------------------Phase2 ---------------------------------------
# ------------------------------Small Dataset Testing ---------------------------------------
#it will create random sparse list data by dictionary
#the bfs and dfs didn't have weights, so we set all weights to 1
#only dijkstra will use the random weights
def small_bfs_list():
    V, edges, weights = random_data('Small')
    weights= [1] * len(edges)
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 500
    avg = run_benchmark(bfs_sparse, adj, V, runs, is_weighted=False)
    print("Small BFS:", f"{avg:.4f} ms")


def small_dfs_list():
    V, edges, weights = random_data('Small')
    weights = [1] * len(edges)
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 500
    avg = run_benchmark(dfs_sparse, adj, V, runs, is_weighted=False)
    print("Small DFS:", f"{avg:.4f} ms")

def small_dijkstra_list():
    V, edges, weights = random_data('Small')
    adj = create_weighted_sparse_list(V, edges, weights)
    run = 500
    avg = run_benchmark(dijkstra_sparse, adj, V, run, is_weighted=True)
    print("Small Dijkstra:", f"{avg:.4f} ms")

def small_dijkstra_heap_list():
    V, edges, weights = random_data('Small')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 500
    avg = run_benchmark(dijkstra_heap_sparse, adj, V, runs, is_weighted=True)
    print("Small Heap Dijkstra:", f"{avg:.4f} ms")

def small_astar_list():
    V, edges, weights, coords = random_data_with_coords('Small')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(a_star_sparse, adj, V, runs, is_weighted=True, coords = coords)
    print("Small A *: ", f"{avg:.4f} ms")

# def small_k_shortest_list():
#     V, edges, weights = random_data('Small')
#     adj = create_weighted_sparse_list(V, edges, weights)
#     runs = 50
#     avg = run_benchmark(k_shortest_sparse, adj, V, runs, is_weighted=True, k_times=10)
#     print(f"Small 10kest Shortest(List): {avg:.4f} ms")


# ------------------------------Medium Dataset Testing ---------------------------------------

def medium_bfs_list():
    V, edges, weights = random_data('Medium')
    weights = [1] * len(edges)
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 300
    avg = run_benchmark(bfs_sparse, adj, V, runs, is_weighted=False)
    print("Medium BFS:", f"{avg:.4f} ms")

def medium_dfs_list():
    V, edges, weights = random_data('Medium')
    weights = [1] * len(edges)
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 300
    avg = run_benchmark(dfs_sparse, adj, V, runs, is_weighted=False)
    print("Medium DFS:", f"{avg:.4f} ms")

def medium_dijkstra_list():
    V, edges, weights = random_data('Medium')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 300
    avg = run_benchmark(dijkstra_sparse, adj, V, runs, is_weighted=True)
    print("Medium Dijkstra:", f"{avg:.4f} ms")

def medium_dijkstra_heap_list():
    V, edges, weights = random_data('Medium')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 300
    avg = run_benchmark(dijkstra_heap_sparse, adj, V, runs, is_weighted=True)
    print("Medium Heap Dijkstra:", f"{avg:.4f} ms")


def medium_astar_list():
    V, edges, weights, coords = random_data_with_coords('Medium')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(a_star_sparse, adj, V, runs, is_weighted=True, coords = coords)
    print("Medium A *: ", f"{avg:.4f} ms")

# def medium_k_shortest_list():
#     V, edges, weights = random_data('Medium')
#     adj = create_weighted_sparse_list(V, edges, weights)
#     runs = 50
#     avg = run_benchmark(k_shortest_sparse, adj, V, runs, is_weighted=True, k_times=10)
#     print(f"Mediun 10kest Shortest(List): {avg:.4f} ms")


# ------------------------------Large Dataset Testing ---------------------------------------

def large_bfs_list():
    V, edges, weights = random_data('Large')
    weights = [1] * len(edges)
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(bfs_sparse, adj, V, runs, is_weighted=False)
    print("Large BFS:", f"{avg:.4f} ms")


def large_dfs_list():
    V, edges, weights = random_data('Large')
    weights = [1] * len(edges)
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(dfs_sparse, adj, V, runs, is_weighted=False)
    print("Large DFS:", f"{avg:.4f} ms")

def large_dijkstra_list():
    V, edges, weights = random_data('Large')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(dijkstra_sparse, adj, V, runs, is_weighted=True)
    print("Large Dijkstra:", f"{avg:.4f} ms")

def large_dijkstra_heap_list():
    V, edges, weights = random_data('Large')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(dijkstra_heap_sparse, adj, V, runs, is_weighted=True)
    print("Large Heap Dijkstra:", f"{avg:.4f} ms")

def large_astar_list():
    V, edges, weights, coords = random_data_with_coords('Large')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 200
    avg = run_benchmark(a_star_sparse, adj, V, runs, is_weighted=True, coords = coords)
    print("Large A *: ", f"{avg:.4f} ms")

def large_k_shortest_list():
    V, edges, weights = random_data('Large')
    adj = create_weighted_sparse_list(V, edges, weights)
    runs = 50
    avg = run_benchmark(k_shortest_sparse, adj, V, runs, is_weighted=True, k_times=10)
    print(f"Large 10kest Shortest(List): {avg:.4f} ms")

if __name__ == '__main__':
    print("-------Phase 1: Result-------")
    small_bfs_matrix()
    small_dfs_matrix()
    small_dijkstra_matrix()
    medium_bfs_matrix()
    medium_dfs_matrix()
    medium_dijkstra_matrix()
    large_bfs_matrix()
    large_dfs_matrix()
    large_dijkstra_matrix()
    print("-------Phase 2: Result-------")
    small_bfs_list()
    small_dfs_list()
    small_dijkstra_list()
    small_dijkstra_heap_list()
    small_astar_list()
    medium_bfs_list()
    medium_dfs_list()
    medium_dijkstra_heap_list()
    medium_dijkstra_list()
    medium_astar_list()
    large_bfs_list()
    large_dfs_list()
    large_dijkstra_list()
    large_dijkstra_heap_list()
    large_astar_list()
    # print("-------Optional Algo: Result-------")
    # small_kth_path_martix()
    # medium_kth_path_martix()
    # large_kth_path_martix()
    # small_k_shortest_list()
    # medium_k_shortest_list()
    # large_k_shortest_list()