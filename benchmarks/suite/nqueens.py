def valid_placement(board, row, col):
    if row <= 0:
        return True
    for i in range(row):
        c = board[i]
        if c == col:
            return False
        diff = abs(c - col)
        if diff == row - i:
            return False
    return True

def solve_nqueens(board, row, n):
    if row >= n:
        return 1
    total = 0
    for col in range(n):
        if valid_placement(board, row, col):
            board[row] = col
            ways = solve_nqueens(board, row + 1, n)
            total += ways
    return total

n = 10
board = [0] * n
solutions = solve_nqueens(board, 0, n)
print(solutions)
