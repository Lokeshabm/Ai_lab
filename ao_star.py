# import networkx as nx 
# import matplotlib.pyplot as plt 
def ao_star(node, graph, heuristic, solved): 
    if node in solved: 
        return heuristic[node], [node] 
    if not graph[node]:
        solved.add(node) 
        return heuristic[node], [node] 
    min_cost = float('inf') 
    best_path = [] 
    for child, relation in graph[node]: 
        if relation == 'OR':
            cost, path = ao_star(child, graph, heuristic, solved)
            if cost < min_cost: 
                 min_cost = cost 
                 best_path = [node] + path
            elif relation == 'AND':
                cost1, path1 = ao_star(child, graph, heuristic, solved) 
                siblings = [s for s, r in graph[node] if r == 'AND' and s != child] 
                total_cost = cost1 
                total_path = [node] + path1 
                for sib in siblings: 
                    cost2, path2 = ao_star(sib, graph, heuristic, solved) 
                    total_cost += cost2 
                    total_path += path2 
                if total_cost < min_cost: 
                    min_cost = total_cost 
                    best_path = total_path 
    heuristic[node] = min_cost 
    solved.add(node) 
    return min_cost, best_path 
graph = { 'A' : [('B', 'OR'), ('C', 'AND'), ('D', 'AND')], 
         'B' : [('E', 'OR'), ('F', 'OR')], 
         'C' : [('G', 'OR'), ('H', 'AND'), ('I', 'AND')],
         'D' : [('J', 'OR')], 
         'E' : [],
          'F' : [],
          'G' : [], 
          'H' : [], 
          'I' : [], 
          'J' : [] } 
 
heuristic = { 'A': 0, 
              'B': 5, 
              'C': 3, 
              'D': 4, 
               'E': 10, 
               'F': 11, 
               'G': 3, 
               'H': 0, 
               'I': 0, 
               'J': 1 } 
                
solved_nodes = set() 
cost, optimal_path = ao_star('A', graph, heuristic, solved_nodes) 
print("Optimal Path:", " -> ".join(optimal_path))