import heapq

# ─────────────────────────────────────────────────
#  Graph Data Structure  (Adjacency List)
# ─────────────────────────────────────────────────
class Graph:
    def __init__(self):
        self.nodes = {}        # node_id -> name
        self.adjacency = {}    # node_id -> [(neighbor_id, weight), ...]

    def add_location(self, node_id, name):
        self.nodes[node_id] = name
        if node_id not in self.adjacency:
            self.adjacency[node_id] = []

    def add_road(self, from_id, to_id, distance):
        """Undirected weighted edge"""
        self.adjacency[from_id].append((to_id, distance))
        self.adjacency[to_id].append((from_id, distance))

    def get_neighbors(self, node_id):
        return self.adjacency.get(node_id, [])


# ─────────────────────────────────────────────────
#  Dijkstra's Shortest Path Algorithm
#  Time:  O((V + E) log V)
#  Space: O(V)
# ─────────────────────────────────────────────────
def dijkstra(graph, start):
    # Initialize distances to infinity
    distances = {node: float('inf') for node in graph.nodes}
    distances[start] = 0
    previous  = {node: None for node in graph.nodes}

    # Min-heap priority queue: (distance, node)
    heap = [(0, start)]

    while heap:
        cur_dist, cur_node = heapq.heappop(heap)

        # Skip if already found shorter path
        if cur_dist > distances[cur_node]:
            continue

        for neighbor, weight in graph.get_neighbors(cur_node):
            new_dist = cur_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor]  = cur_node
                heapq.heappush(heap, (new_dist, neighbor))

    return distances, previous


def get_path(previous, start, end):
    """Reconstruct path from previous-node map"""
    path, current = [], end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path if path and path[0] == start else []