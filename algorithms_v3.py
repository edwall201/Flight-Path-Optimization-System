import heapq
import heapq
import sys
from algorithms_v2 import dijkstra_heap_sparse

def k_shortest_matrix(graph_matrix, start_node, end_node, k):
    V = len(graph_matrix) 
    if start_node == end_node:
        return [(0, [start_node])] * k

    count = {node: 0 for node in range(V)}
    res = []
    min_heap = [(0, start_node, ())]
    while min_heap:
        cost, curr_node, history = heapq.heappop(min_heap)
        if count[curr_node] >= k:
            continue
        count[curr_node] += 1
        if curr_node == end_node:
            current_path = list(history) + [curr_node]
            res.append((cost, current_path))
        if len(res) == k:
            break
            
        for v in range(V):
            weight = graph_matrix[curr_node][v]
            if weight != sys.maxsize and weight != 0:
                cost2 = cost + weight
                history_new = history + (curr_node, )
                heapq.heappush(min_heap, (cost2, v, history_new))
                
    return res

def k_shortest_sparse(sparse_list, start_node, end_node, k):
    count = {node: 0 for node in sparse_list}   
    res = []
    #the heap needs to store (cost, curr node, history tuple)
    min_heap = [(0, start_node, ())]

    #modify dijkstra
    while min_heap:
        cost, curr_node, history = heapq.heappop(min_heap)
        #if this node is over k-est shortest, then it may not be the shortest path in the first k path
        if count[curr_node] >= k:
            continue
        count[curr_node] +=1
        if curr_node == end_node:
            res.append((cost, list(history) + [curr_node]))
        #means it found the k's result
        if len(res) == k:
            break
        for v, weight in sparse_list.get(curr_node, []):
            cost2 = cost + weight
            history_new = history + (curr_node, )
            heapq.heappush(min_heap, (cost2, v, history_new))
    return res

def constrain_sparse(sparse_list, start_node, max_stops):
    # min heap = (cost ,max stop, start_node)
    min_heap = [(0, 0, start_node)]
    distances = {}
    distances[(start_node, 0)] = 0
    pre_node = {}
    while min_heap:
        current_distance, current_stops, u = heapq.heappop(min_heap)
        if current_distance > distances.get((u, current_stops), sys.maxsize):
            continue
        for v, weight in sparse_list.get(u, []):
            new_stops = current_stops + 1
            new_distance = current_distance + weight
            # cheking the new_stop do not exceed the max stops 
            if new_stops <= max_stops:
                state_v = (v, new_stops)
                old_distance = distances.get(state_v, sys.maxsize)
                # and only update the new distance if the distance is shoter than old one
                if new_distance < old_distance:  
                    distances[state_v] = new_distance
                    pre_node[state_v] = (u, current_stops) 
                    heapq.heappush(min_heap, (new_distance, new_stops, v))
                    
    return distances, pre_node

def constrain_matrix(graph_matrix, start_node, max_stops):
    V = len(graph_matrix)
    min_heap = [(0, 0, start_node)]
    distances = {}
    distances[(start_node, 0)] = 0
    pre_node = {}
    
    while min_heap:
        current_distance, current_stops, u = heapq.heappop(min_heap)
        if current_distance > distances.get((u, current_stops), sys.maxsize):
            continue
        
        for v in range(V):
            weight = graph_matrix[u][v]
            if weight > 0 and weight != sys.maxsize:
                new_stops = current_stops + 1
                new_distance = current_distance + weight
                # cheking the new_stop do not exceed the max stops 
                if new_stops <= max_stops:
                    state_v = (v, new_stops)
                    old_distance = distances.get(state_v, sys.maxsize)
                    
                    # and only update the new distance if the distance is shoter than old one
                    if new_distance < old_distance:  
                        distances[state_v] = new_distance
                        pre_node[state_v] = (u, current_stops) 
                        heapq.heappush(min_heap, (new_distance, new_stops, v))
    return distances, pre_node
            
def reconstruct_constrained_path(distances, pre_node, start_node, end_node, max_stops):
    optimal_stops = -1
    min_cost = sys.maxsize
    for s in range(max_stops + 1):
        cost = distances.get((end_node, s), sys.maxsize)
        if cost < min_cost:
            min_cost = cost
            optimal_stops = s

    path = []
    current_state = (end_node, optimal_stops)
    
    while current_state != (start_node, 0):
        path.insert(0, current_state[0]) 
        if current_state not in pre_node:
            if current_state[0] == start_node and current_state[1] == 0:
                break
            return None, sys.maxsize
        
        current_state = pre_node[current_state]
    path.insert(0, start_node)
    return path, min_cost


def batch_query(adj_list, start_node):
    return dijkstra_heap_sparse(adj_list, start_node)