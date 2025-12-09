def solve_n_queens(n):
    def is_safe(row, col, queens): 
         for r, c in queens: 
            if c == col or abs(r - row) == abs(c - col): 
                return False 
            return True 
    def backtrack(row, queens): 
        if row == n: 
            solutions.append(queens[:]) 
            return 
        for col in range(n):
             if is_safe(row, col, queens):
                 queens.append((row, col)) 
                 backtrack(row + 1, queens) 
                 queens.pop() 
    solutions = [] 
    backtrack(0, []) 
    return solutions
def print_board(solution, n): 
    board = [['.' for _ in range(n)] for _ in range(n)] 
    for row, col in solution: 
        board[row][col] = 'Q' 
    for row in board:
        print(' '.join(row))

n = 8 
solutions = solve_n_queens(n) 
if solutions:
     path_cost = len(solutions[0]) 
     print("Total path cost:", path_cost) 
     print("One solution to the N Queens problem:") 
     print_board(solutions[0], n) 
else:
     print("No solution found.")