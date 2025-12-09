from collections import deque
def is_valid(state):
    m, c, b = state
    return (m == 0 or m >= c) and (3 - m == 0 or 3 - m >= 3 - c)
def get_next_states(state):
    m, c, b = state
    next_states = []
    if b == 1:
        if m > 0:
            next_states.append((m - 1, c, 0))
        if m > 1:
            next_states.append((m - 2, c, 0)) 
        if c > 0: 
            next_states.append((m, c - 1, 0))
        if c > 1: 
            next_states.append((m, c - 2, 0)) 
        if m > 0 and c > 0: 
            next_states.append((m - 1, c - 1, 0)) 
        else: 
            if m < 3: 
                next_states.append((m + 1, c, 1)) 
            if m < 2: 
                next_states.append((m + 2, c, 1)) 
            if c < 3: 
                next_states.append((m, c + 1, 1)) 
            if c < 2: 
                next_states.append((m, c + 2, 1)) 
            if m < 3 and c < 3: 
                next_states.append((m + 1, c + 1, 1))
        return [state for state in next_states if is_valid(state)]

def bfs(initial_state, goal_state):
    queue = deque([(initial_state, [])]) 
    visited = set() 
    while queue: 
        state, path = queue.popleft() 
        if state == goal_state: 
            return path + [state] 
        if state not in visited: 
            visited.add(state) 
            for next_state in get_next_states(state): 
                queue.append((next_state, path + [state])) 
    return None


initial_state = (3, 3, 1) 
goal_state = (0, 0, 0) 
solution = bfs(initial_state, goal_state) 
if solution: 
    for step in solution: 
        print(step) 
else: 
    print("No solution found")