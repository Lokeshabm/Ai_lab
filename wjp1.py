def generate_graph(jug1, jug2):
     graph = {} 
     for x in range(jug1 + 1):
         for y in range(jug2 + 1):
             state = (x, y)
             graph[state] = []
             graph[state].append((jug1, y)) 
             
             graph[state].append((x, jug2))
             
             graph[state].append((0, y)) 
             graph[state].append((x, 0)) 
             pour_to_jug2 = min(x, jug2 - y)
             graph[state].append((x - pour_to_jug2, y + pour_to_jug2))
             pour_to_jug1 = min(y, jug1 - x)
             graph[state].append((x + pour_to_jug1, y - pour_to_jug1))
     return graph
jug1 = 5
jug2 = 3
target = 4
graph = generate_graph(jug1, jug2)
def dfs_graph(graph, start, target):
    stack = [(start, [start])] 
    visited = set()
    while stack:
         current, path = stack.pop() 
         if current in visited:
            continue 
         visited.add(current) 
         if target in current: 
            return path 
         for neighbor in graph[current]:
            if neighbor not in visited: 
                stack.append((neighbor, path + [neighbor])) 
    return None
solution = dfs_graph(graph, (0, 0), target)
print("Solution path:") 
for step in solution: 
    print(step)