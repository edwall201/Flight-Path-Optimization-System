from Airport import Airport, get_airport_data
from algorithms_v2 import a_star_sparse, dijkstra_heap_sparse, reconstruct_path
from algorithms_v3 import k_shortest_sparse, constrain_sparse, reconstruct_constrained_path, batch_query
from graph_list import create_weighted_sparse_list
import sys

def astar_search():
    print("--- Flight Search (A*) ---")
    size_name = 'Large'
    V, edges, weights, code_to_index, coords = get_airport_data(size_name)
    adj_list = create_weighted_sparse_list(V, edges, weights)
    index_to_code = {idx: code for code, idx in code_to_index.items()}
    while True:
        start_code = input("Enter Start Airport Code: ").upper()
        dest_code = input("Enter Destination Airport Code: ").upper()
        if (start_code not in code_to_index):
            print("Cannot find the start airport. Try again.")
            continue
        if (dest_code not in code_to_index):
            print("Cannot find the dest airport. Try again.")
            continue
        start_node = code_to_index[start_code]
        dest_node = code_to_index[dest_code]
        path_indices, came_from, g_costs = a_star_sparse(adj_list, start_node, dest_node, coords)
        if path_indices:
            path_codes = [index_to_code[i] for i in path_indices]
            total_distance = g_costs[dest_node]
            print(f"Total Distance (km): {total_distance:.2f}")
            print("Optimal Route:")
            print(" -> ".join(path_codes))
        else:
            print(f"Path not found from {start_code} to {dest_code}.")

        temp = input("\nSearch another flight? (y/n): ").lower()
        if temp != 'y':
            break

def dijkstra_search():
    print("--- Flight Search (Dijkstra) ---")
    size_name = 'Large'
    V, edges, weights, code_to_index, coords = get_airport_data(size_name)
    adj_list = create_weighted_sparse_list(V, edges, weights)
    
    # Setting (Index -> Code)
    index_to_code = {idx: code for code, idx in code_to_index.items()}
    while True:
        start_code = input("Enter Start Airport Code: ").upper()
        dest_code = input("Enter Destination Airport Code: ").upper()
        
        if (start_code not in code_to_index):
            print("Cannot find the start airport. Try again.")
            continue
        if (dest_code not in code_to_index):
            print("Cannot find the dest airport. Try again.")
            continue

        start_node = code_to_index[start_code]
        dest_node = code_to_index[dest_code]
        distances, came_from = dijkstra_heap_sparse(adj_list, start_node)
        total_distance = distances.get(dest_node)
        if total_distance is not None and total_distance != float('inf'):
            path_indices = reconstruct_path(came_from, start_node, dest_node)
            path_codes = [index_to_code[i] for i in path_indices]
            print(f"Total Distance: {total_distance:.2f}")
            print("Optimal Route:")
            print(" -> ".join(path_codes))

        else:
            print(f"Path not found from {start_code} to {dest_code}.")

        temp = input("\nRun another search? (y/n): ").lower()
        if temp != 'y':
            break

def k_shortest_search():
    print("--- Flight Search (K-Shortest Paths) ---")
    size_name = 'Large'
    V, edges, weights, code_to_index, coords = get_airport_data(size_name)
    adj_list = create_weighted_sparse_list(V, edges, weights)
    index_to_code = {idx: code for code, idx in code_to_index.items()}
    
    while True:
        start_code = input("Enter Start Airport Code: ").upper()
        dest_code = input("Enter Destination Airport Code: ").upper()
        k_input = input("Enter K: ")
        K = int(k_input)
        
        if (start_code not in code_to_index):
            print("Cannot find the start airport. Try again.")
            continue
        if (dest_code not in code_to_index):
            print("Cannot find the dest airport. Try again.")
            continue
        if K <= 0:
            print("K must be a positive integer")
            continue

        start_node = code_to_index[start_code]
        dest_node = code_to_index[dest_code]
        res = k_shortest_sparse(adj_list, start_node, dest_node, K)
        if res:
            print(f"Found {len(res)} shortest paths:")
            for i, (cost, path_indices) in enumerate(res):
                path_codes = [index_to_code[i] for i in path_indices]
                print(f"  Path {i+1} (Cost: {cost:.2f}): {' -> '.join(path_codes)}")
        else:
            print(f"Path not found from {start_code} to {dest_code}.")
        temp = input("\nRun another search? (y/n): ").lower()
        if temp != 'y':
            break

def constrain_search():
    print("--- Flight Search (Constrained Dijkstra) ---")
    size_name = 'Large'
    V, edges, weights, code_to_index, coords = get_airport_data(size_name)
    adj_list = create_weighted_sparse_list(V, edges, weights)
    index_to_code = {idx: code for code, idx in code_to_index.items()}
    while True:
        start_code = input("Enter Start Airport Code: ").upper()
        dest_code = input("Enter Destination Airport Code: ").upper()
        max_stops_input = input("Enter Maximum Stops: ")
        max_stops = int(max_stops_input)
        
        if (start_code not in code_to_index):
            print("Cannot find the start airport. Try again.")
            continue
        if (dest_code not in code_to_index):
            print("Cannot find the dest airport. Try again.")
            continue
        if max_stops < 0:
            print(" Maximum stops cannot be negative.")
            continue

        start_node = code_to_index[start_code]
        dest_node = code_to_index[dest_code]
        distances, pre_node = constrain_sparse(adj_list, start_node, max_stops)
        path_indices, total_distance = reconstruct_constrained_path(distances, pre_node, start_node, dest_node, max_stops)
        if path_indices:
            path_codes = [index_to_code[i] for i in path_indices]
            print(f"Total Distance (Max Stops={max_stops}): {total_distance:.2f}")
            print("Optimal Route:")
            print(" -> ".join(path_codes))
        else:
            print(f"Path not found from {start_code} to {dest_code}")

        temp = input("\nRun another search? (y/n): ").lower()
        if temp != 'y':
            break

def batch_query_search():
    print("--- One Airport to All Destinations) ---")
    size_name = 'Large'
    V, edges, weights, code_to_index, coords = get_airport_data(size_name)
    adj_list = create_weighted_sparse_list(V, edges, weights)
    index_to_code = {idx: code for code, idx in code_to_index.items()}
    while True:
        start_code = input("Enter Start Airport: ").upper()
        if start_code not in code_to_index:
            print("Cannot find the start airport. Try again.")
            continue

        start_node = code_to_index[start_code]
        distances, came_from = batch_query(adj_list, start_node) 
        print(f"From {start_code} to all {V} destinations.")
        reachable_codes = []
        for node_index, total_distance in distances.items():
            if node_index != start_node and total_distance != sys.maxsize:
                reachable_codes.append(index_to_code[node_index])
        print("All reachable airport: ")
        print(', '.join(reachable_codes))
        while True:
            dest_codes_input = input("Enter Destination:").upper()
            dest_codes = [code.strip() for code in dest_codes_input.split(',')]
            
            if not dest_codes:
                continue            
            for dest_code in dest_codes:
                if dest_code not in code_to_index:
                    print(f"-> {dest_code}: Airport code is wrong.")
                    continue
                
                dest_node = code_to_index[dest_code]
                total_distance = distances.get(dest_node)

                if total_distance is not None and total_distance != float('inf'):
                    path_indices = reconstruct_path(came_from, start_node, dest_node)
                    path_codes = [index_to_code[i] for i in path_indices]
                    print("---------------------------------")
                    print(f"-> {start_code} to {dest_code}:")
                    print(f"Shortest Distance: {total_distance:.2f}")
                    print(f"Route: {' -> '.join(path_codes)}")
                    print("---------------------------------")
                else:
                    print(f"-> {dest_code}: Path not found (unreachable).")
                
            temp = input("Repeat search the same start node? (y/n): ").lower()
            if temp != 'y':
                break
        temp = input("Start a new start node? (y/n): ").lower()
        if temp != 'y':
            break

if __name__ == '__main__':
    options = {1: ("A* Search", astar_search), 2: ("Dijkstra Search", dijkstra_search), 3: ("K-Shortest Search", k_shortest_search), 4: ("Constrained Search", constrain_search), 5: ("Batch Query Search", batch_query_search)}
    while True:
        print("Choose the algorithm: ")
        for key, (description, func) in options.items():
            print(f"  [{key}] {description}")
        choose = input("Please input (Exit: 0): ")
        choose = int(choose)
        if choose == 0:
            break
        if choose in options:
            fun_name = options[choose][0]
            algo = options[choose][1]
            print("----------------------------")
            algo()
        
