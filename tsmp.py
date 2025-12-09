import heapq
# Sample graph represented as a distance matrix
graph = [
[0, 10, 15, 20],
[10, 0, 35, 25],
[15, 35, 0, 30],
[20, 25, 30, 0]
]
# Prim's algorithm to compute MST cost for a set of nodes
def mst_cost(graph, nodes):
    if not nodes:
        return 0
    visited = set()
    start = nodes[0]
    visited.add(start)
    edges = [(graph[start][j], start, j) for j in nodes if j != start]
    heapq.heapify(edges)
    total_cost = 0
    while edges and len(visited) < len(nodes):
        cost, u, v = heapq.heappop(edges)
        if v not in visited:
            visited.add(v)
            total_cost+=cost
            for k in nodes:
                if k not in visited:
                    heapq.heappush(edges, (graph[v][k], v, k))
    return total_cost
                # Heuristic using MST cost of unvisited cities
def heuristic(graph, current, visited, start):
    n = len(graph)
    unvisited = [i for i in range(n) if i not in visited]
    if not unvisited:
        return graph[current][start]
    mst = mst_cost(graph, unvisited)
    min_to_unvisited = min(graph[current][u] for u in unvisited)
    min_return = min(graph[u][start] for u in unvisited)
    return mst + min_to_unvisited + min_return
# A* algorithm for TSP
def tsp_a_star(graph, start):
    n = len(graph)
    pq = []
    heapq.heappush(pq, (0, start, [start], 0)) # (f, current_city, path, g)
    while pq:
        f, current, path, g = heapq.heappop(pq)
        if len(path) == n:
            return path + [start], g + graph[current][start]
        for neighbor in range(n):
            if neighbor not in path:
                new_path = path + [neighbor]
                new_g = g + graph[current][neighbor]
                h = heuristic(graph, neighbor, new_path, start)
                heapq.heappush(pq, (new_g + h, neighbor, new_path, new_g))
                # Run the algorithm
start_city = 0
optimal_path, total_cost = tsp_a_star(graph, start_city)
                # Display results
print("Optimal TSP path using A* with MST heuristic:", optimal_path)
print("Total cost:",total_cost)