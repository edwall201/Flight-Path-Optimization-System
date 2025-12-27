from collections import deque
import sys

# graph is an adjacency matrix representation of the graph
# start_node is the starting airport
# end_node is the destination airport
def bfs(graph, start_node, end_node):
    # use for unweighted route
    airport_num = len(graph)
    queue = deque([[start_node]])
    visited = {start_node}
    # checking the start and the end is the same airport or not
    if start_node == end_node:
        return [start_node]
    while queue:
        current_route = queue.popleft()
        current_air = current_route[-1]
        # traverse all of the adjacent node
        for v in range(airport_num):
            if (graph[current_air][v] == 1):
                if v not in visited:
                    if v == end_node:
                        return current_route + [v]
                    # if destination node is not found, keep adding and searching
                    visited.add(v)
                    new_path = current_route + [v]
                    queue.append(new_path)
    # if cannot find the node
    return None

# graph is an adjacency matrix representation of the graph
# start_node is the starting airport
# end_node is the destination airport
def dfs(graph, start_node, end_node):
    airport_num = len(graph)
    stack = [[start_node]]
    visited = {start_node}
    # checking if the start and the end is the same airport or not
    if start_node == end_node:
        return [start_node]
    while stack:
        current_route = stack.pop()
        current_air = current_route[-1]
        # traverse the end of the current path first
        for v in range(airport_num):
            if (graph[current_air][v] == 1):
                if v not in visited:
                    if v == end_node:
                        return current_route + [v]
                    # if destination node is not found, keeping adding and searching
                    visited.add(v)
                    new_path = current_route + [v]
                    stack.append(new_path)
    # if cannot find the node
    return None

# graph is an adjacency matrix representation of the graph
# start_node is the starting airport
#dijkstra for weighted graph
#start_node is the starting airport

def dijkstra_weighted(graph, start_node):
    airport_num = len(graph)
    # initialize the distances array to infinity
    distances = [sys.maxsize] * airport_num
    distances[start_node] = 0
    # to reconstrucct the shortest path
    # which measn if u want to reach v, we need to go through pre_node[v]
    pre_node = [-1] * airport_num
    # set up the minium set of traversed nodes
    shortest_path_set = [False] * airport_num

    for i in range(0, airport_num):
        # find the minimum distance node from the unvisited nodes
        temp = sys.maxsize
        index = -1
        for v in range(airport_num):
            #if the node is not visited and the distance is smaller than current temp
            #update the distance and index
            if (distances[v] < temp) and (not shortest_path_set[v]):
                temp = distances[v]
                index = v
        # mark the node as visited
        shortest_path_set[index] = True
        # update the distance of the adjacent nodes
        # checking if there has less distance to reach the node by other adjacent nodes
        for v in range(airport_num):
            if (graph[index][v] > 0) and (not shortest_path_set[v]):
                if (distances[index] + graph[index][v] < distances[v]):
                    distances[v] = distances[index] + graph[index][v]
                    pre_node[v] = index
        
    return distances, pre_node