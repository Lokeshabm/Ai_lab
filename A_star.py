import heapq 
# import networkx as nx 
# import matplotlib.pyplot as plt 
def a_star_multiple_goals(graph, start, goals, heuristic): 
    open_list = [] 
    heapq.heappush(open_list, (heuristic[start], 0, start, [start])) 
    closed_set = set() 
    best_path = None 
    best_cost = float('inf') 
    while open_list: 
        f, g, current, path = heapq.heappop(open_list) 
        if current in goals and g < best_cost: 
            best_path = path 
            best_cost = g 
            continue 
        if current in closed_set: 
            continue 
        closed_set.add(current) 
        for neighbor, cost in graph.get(current, []): 
            if neighbor not in closed_set: 
                new_g = g + cost 
                new_f = new_g + heuristic.get(neighbor, float('inf')) 
                heapq.heappush(open_list, (new_f, new_g, neighbor, path + [neighbor])) 
                return best_path 
graph = { 'S': [('A',5), ('B',9), ('D',6)], 
                         'A': [('G1',9), ('B',3)], 
                         'B': [('A',2), ('C',1)],
                         'C': [('S',6), ('G2',5), ('F',7)], 
                         'D': [('S',1), ('E',2), ('C',2)], 
                         'E': [('G3',7)], 
                         'F': [('G3',8)], 
                         'G1': [], 
                         'G2': [], 
                         'G3': [] }
heuristic = { 'A': 7, 
             'B': 3, 
             'C': 4, 
             'D': 6, 
             'E': 5, 
             'F': 6, 
             'S': 5, 
             'G1': 0, 
             'G2': 0, 
             'G3': 0 } 
start_node = 'S' 
goal_nodes = {'G1', 'G2', 'G3' }

shortest_path = a_star_multiple_goals(graph, start_node, goal_nodes, heuristic) 
print("Shortest path from", start_node, "to one of the goals", goal_nodes, "is:", shortest_path)