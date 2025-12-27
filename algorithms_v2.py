import math
from collections import deque
import sys
import heapq
from Airport import haversine_distance

def reconstruct_path(came_from, start_node, dest_node):
    total_path = [dest_node]
    current = dest_node
    while current != start_node:
        current = came_from.get(current)
        if current is None:
            return None
        total_path.append(current)
    total_path.reverse()
    return total_path

def bfs_sparse(sparse_list, start_node, end_node):
    queue = deque([start_node])
    visited = {start_node}
    came_from = {}
    if start_node == end_node:
        return [start_node]
    while queue:
        current_node = queue.popleft()
        # the sparse_list is like {0: [(1,1),(2,1)], 1:[(3,1)]...}
        for v, weight in sparse_list.get(current_node, []):
            if v in visited:
                continue
            visited.add(v);
            came_from[v] = current_node
            
            if v == end_node:
                return reconstruct_path(came_from, start_node, end_node)
            
            queue.append(v)
    return None

def dfs_sparse(sparse_list, start_node, end_node):
    stack = [start_node]
    visited = {start_node}
    came_from = {}
    if start_node == end_node:
        return [start_node]
    while stack:
        current_node = stack.pop()
        for v, weight in sparse_list.get(current_node, []):
            if v in visited:
                continue
            visited.add(v)
            came_from[v] = current_node
            if v == end_node:
                return reconstruct_path(came_from, start_node, end_node)
            stack.append(v)
    return None

def dijkstra_sparse(sparse_list, start_node):
    airport_num = len(sparse_list)
    distances = {i: sys.maxsize for i in range(airport_num)}
    pre_node = {i: -1 for i in range(airport_num)}
    shortest_path_set = {i: False for i in range(airport_num)}
    
    distances[start_node] = 0
    for _ in range(airport_num):
        min_distance = sys.maxsize
        u = -1 
        for v in range(airport_num):
            if not shortest_path_set[v] and distances[v] < min_distance:
                min_distance = distances[v]
                u = v
        if u == -1:
            break
        shortest_path_set[u] = True
        for v, weight in sparse_list.get(u, []):
            if not shortest_path_set[v]:
                new_distance = distances[u] + weight
                if new_distance < distances[v]:
                    distances[v] = new_distance
                    pre_node[v] = u
        
    return distances, pre_node

def dijkstra_heap_sparse(sparse_list, start_node):
    airport_num = len(sparse_list)
    distances = {i: sys.maxsize for i in range(airport_num)}
    pre_node = {i: -1 for i in range(airport_num)}
    distances[start_node] = 0
    min_heap = [(0, start_node)]  # (distance, node)
    
    while min_heap:
        current_distance, u = heapq.heappop(min_heap)
        if current_distance > distances[u]:
            continue
        for v, weight in sparse_list.get(u, []):
            new_distance = distances[u] + weight
            if new_distance < distances[v]:
                distances[v] = new_distance
                pre_node[v] = u
                heapq.heappush(min_heap, (new_distance, v))
    
    return distances, pre_node


def heurisitc_func(start_node, dest_node, coordinates):
    lat1, lon1 = coordinates[start_node]    
    lat2, lon2 = coordinates[dest_node]
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    temp1 = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    temp2 = 2 * math.atan2(math.sqrt(temp1), math.sqrt(1 - temp1))
    distance = 6371 * temp2
    return distance

def a_star_sparse(sparse_list, start_node, dest_node, coordinates):
    if start_node == dest_node:
        return [start_node]
    h_start = heurisitc_func(start_node, dest_node, coordinates)
    came_from = {}

    #setting every g() to infinite
    g = {node: float('inf') for node in sparse_list}
    g[start_node] = 0

    open_list = [] # f(n), node
    heapq.heappush(open_list, (h_start, start_node))

    while open_list:
        f_cost, q = heapq.heappop(open_list)
        if q == dest_node:
            path =  reconstruct_path(came_from, start_node, q)
            return path, came_from, g
        
        if f_cost > g[q] + heurisitc_func(q, dest_node, coordinates):
            continue

        for v, weight in sparse_list.get(q,[]):
            temp_g_n = g[q] + weight

            if temp_g_n < g[v]:
                came_from[v] = q
                g[v] = temp_g_n
                h_n = heurisitc_func(v, dest_node, coordinates)
                f_n = temp_g_n + h_n
                heapq.heappush(open_list, (f_n, v))
    return None, None, g
    # while Open List is not empty:
    #   pop node with lowest f(n) from Open List (call it q)
    #   generate a list of sucessors of node
    #.  for each successor:
    #       if successor is goal:
    #           return the path
    #       compute g(n), h(n), and f(n):
    #       g(n) = heuristic(q, successor, coordinates) + g(n) of q
    #       h(n) = heuristic(successor, goal, coordinates)
    #       f(n) = g(n) + h(n)
    #       if successor is in Open List with higher f(n):
    #           skip to next successor
    #       if successor is in Close List with higher f(n):
    #           skip to next successor
    #       add successor + q path to Open List
    #   add node to Close List
    # return None
