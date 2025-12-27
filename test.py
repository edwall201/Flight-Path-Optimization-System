import unittest
from graph_matrix import create_undirected_graph_matrix, create_undirected_weighted_graph_matrix, create_directed_weighted_graph_matrix
from algorithms_v1 import bfs, dfs, dijkstra_weighted
from graph_list import create_weighted_sparse_list
from algorithms_v2 import bfs_sparse, dfs_sparse, a_star_sparse
from algorithms_v3 import k_shortest_sparse, k_shortest_matrix, constrain_sparse, reconstruct_constrained_path
import sys
#construct the path by backtracking from end_node to start_node using predecessors
def reconstruct_path(predecessors, start_node, end_node):
    path = []
    current = end_node
    while current != -1:
        path.append(current)
        if current == start_node:
            break
        current = predecessors[current]
    if path and path[-1] == start_node:
        return path[::-1]
    return None

class TEST(unittest.TestCase):
    def setUp(self):
        self.edges = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 5)]
        self.V = 6       
        self.graph_matrix = create_undirected_graph_matrix(self.V, self.edges)
        self.K = 4
        self.k_edges = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)]
        self.k_weights = [1, 10, 2, 1, 5]
        
    def test_bfs_shortest(self):
        start_node = 0
        end_node = 5
        path = bfs(self.graph_matrix, start_node, end_node)
        self.assertEqual(len(path), 4)
        self.assertEqual(path[0], start_node)
        self.assertEqual(path[-1], end_node)
        print(f"\nTest 1: Path 0 -> 5 found: {path}")

    def test_bfs_direct(self):
        start_node = 0
        end_node = 1
        path = bfs(self.graph_matrix, start_node, end_node)
        self.assertEqual(path, [0, 1])

    def test_bfs_selfRoute(self):
        start_node = 3
        end_node = 3
        path = bfs(self.graph_matrix, start_node, end_node)
        self.assertEqual(path, [3])
    
    def test_bfs_noPath(self):
        V_temp = 6
        edges_temp = [(0, 1), (0, 2), (1, 3), (2, 4)]
        matrix = create_undirected_graph_matrix(V_temp, edges_temp)
        start_node = 0
        end_node = 5
        path = bfs(matrix, start_node, end_node)
        self.assertIsNone(path)

    def test_dfs_path_exists(self):
        start_node = 0
        end_node = 5
        path = dfs(self.graph_matrix, start_node, end_node)
        self.assertIsNotNone(path)
        self.assertEqual(len(path), 4)
        self.assertEqual(path, [0, 2, 4, 5])
        print(f"\nTest DFS Path 0 -> 5 found: {path}")

    def test_dfs_no_path(self):
        V_isolated = 6
        edges_isolated = [(0, 1), (0, 2), (1, 3), (2, 4)]
        isolated_matrix = create_undirected_graph_matrix(V_isolated, edges_isolated)
        start_node = 0
        end_node = 5 
        path = dfs(isolated_matrix, start_node, end_node)
        self.assertIsNone(path)

    def test_dijkstra_shortest_paths(self):
        V = 5
        edges = [ (0, 1), (0, 2), (1, 3), (2, 1), (2, 3), (2, 4), (3, 4) ]
        weights = [10, 3, 2, 4, 8, 2, 5]
        start_node = 0
        weighted_matrix = create_undirected_weighted_graph_matrix(V, edges, weights)

        distances, pre = dijkstra_weighted(weighted_matrix, start_node)
        expected = [0, 7, 3, 9, 5]
        self.assertEqual(distances, expected)
        # print(pre)
        res = reconstruct_path(pre, start_node ,3)
        self.assertEqual(res, [0, 2, 1, 3])
        print(f"\nTest Dijkstra Distances: {distances}, Path 0->3: {res}")

    def test_sparse_bfs(self):
        V = 6
        edges = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 5)]
        weights = [1, 1, 1, 1, 1, 1]
        sparse_list = create_weighted_sparse_list(V, edges, weights)
        path = bfs_sparse(sparse_list, 0, 5)
        self.assertEqual(len(path), 4)
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 5)
        print(f"\nTest Sparse BFS Path 0 to 5found: {path}")
    
    def test_sparse_dfs(self):
        V = 6
        edges = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 5)]
        weights = [1, 1, 1, 1, 1, 1]
        sparse_list = create_weighted_sparse_list(V, edges, weights)
        path = dfs_sparse(sparse_list, 0, 5)
        self.assertIsNotNone(path)
        self.assertEqual(len(path), 4)
        self.assertEqual(path, [0, 2, 4, 5])
        print(f"\nTest Sparse DFS Path 0 to 5 found: {path}")

    def test_12_astar_shortest_path(self):
        V_astar = 4
        coords_astar = {0: (0, 0), 1: (10, 0), 2: (0, 10), 3: (10, 10)}
        edges_astar = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)]
        weights_astar = [1, 10, 1, 1, 5]
        start_node = 0
        end_node = 3
        sparse_list_astar = create_weighted_sparse_list(V_astar, edges_astar, weights_astar)
        path, came_from, g_costs = a_star_sparse(sparse_list_astar, start_node, end_node, coords_astar)    
        self.assertEqual(g_costs[end_node], 2)
        expected_path = [0, 1, 3]
        self.assertEqual(path, expected_path)
        print(f"\nTest A* Path 0 to 3 found: {path}")

    def test_k_shortest_sparse(self):
        start_node = 0
        end_node = 3
        k = 3
        k_sparse = create_weighted_sparse_list(4 ,self.k_edges, self.k_weights)
        res = k_shortest_sparse(k_sparse, start_node, end_node, k)
        expected_paths = [(3, [0, 1, 3]),(7, [0, 1, 2, 3]),(11, [0, 2, 3])]
        self.assertEqual(res[0][0], 3)
        self.assertEqual(res[1][0], 7)
        self.assertEqual(res[2][0], 11)
        self.assertEqual(res[0][1], expected_paths[0][1])
        self.assertEqual(res[1][1], expected_paths[1][1])
        self.assertEqual(res[2][1], expected_paths[2][1])

    def test_k_shortest_matrix(self):
        start_node = 0
        end_node = 3
        k = 3
        k_matrix = create_directed_weighted_graph_matrix(4, self.k_edges, self.k_weights)
        res = k_shortest_matrix(k_matrix, start_node, end_node, k)
        expected_paths = [(3, [0, 1, 3]),(7, [0, 1, 2, 3]),(11, [0, 2, 3])]
        self.assertEqual(len(res), k)
        self.assertEqual(res[0][0], 3)
        self.assertEqual(res[1][0], 7)
        self.assertEqual(res[2][0], 11)
        self.assertEqual(res[0][1], expected_paths[0][1])
        self.assertEqual(res[1][1], expected_paths[1][1])
        self.assertEqual(res[2][1], expected_paths[2][1])
    
    def constrain_sparse(self):
        start_node = 0
        end_node = 3
        constrain_sparse_list = create_weighted_sparse_list(4, self.k_edges, self.k_weights)
        distances_A, pre_node_A = constrain_sparse(constrain_sparse_list, start_node, 2)
        expected_cost_A = 3
        
        key_A = (end_node, 2)
        self.assertIn(key_A, distances_A)
        self.assertEqual(distances_A[key_A], expected_cost_A)
        path_indices_A, total_distance_A = reconstruct_constrained_path(distances_A, pre_node_A, start_node, end_node, 2)
        expected_path_A = [0, 1, 3]
        self.assertEqual(path_indices_A, expected_path_A)
        self.assertEqual(total_distance_A, expected_cost_A)
        
        max_stops_B = 1
        distances_B, pre_node_B = constrain_sparse(constrain_sparse_list, start_node, max_stops_B)
        final_key_B = (end_node, max_stops_B)
        self.assertNotIn(final_key_B, distances_B)
        path_indices_B, total_distance_B = reconstruct_constrained_path(distances_B, pre_node_B, start_node, end_node, max_stops_B)
        self.assertIsNone(path_indices_B)

if __name__ == '__main__':
    unittest.main()