# Array and Hashing

# You are given a 9 x 9 Sudoku  board. A Sudoku board is valid if the following rules are followed:
# Each row must contain the digits 1-9 without duplicates  ;  Each column must contain the digits 1-9 without duplicates. ; Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without duplicates.
# Return true if the Sudoku board is valid, otherwise return false

# BruteForce
def is_valid(board : list[list[int]]) -> bool:
    for row in range(9):
        seen = set()
        for i in range(9):
            if board[row][i] == ".":
                continue
            if board[row][i] in seen:
                return False
            seen.add(board[row][i])
    for col in range(9):
            seen = set()
            for i in range(9):
                if board[i][col] == ".":
                    continue
                if board[i][col] in seen:
                    return False
                seen.add(board[i][col])
    for square in range(9):
        seen = set()
        for i in range(3):
            for j in range(3):
                row = (square//3) *3 + i
                col = (square//3) *3 + j
            if board[row][col] == "i":
                continue
            if board[row][col] in seen:
                return False
            seen.add(board[row][col])
        return True
    

# One pass O(n^2) time, O(n^2) space
from collections import defaultdict

def is_valid_op(board : list[list[int]]) -> int:
    rows = defaultdict(set)
    cols = defaultdict(set)
    squares = defaultdict(set)
    for r in range(9):
        for c in range(9):
            if board[r][c] ==".":
                continue
            if (board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r//3, c//3)]):
                return False

            cols[c].add(board[r][c])
            rows[r].add(board[r][c])
            squares[(r//3, c//3)].add(cols[c].add(board[r][c]))
    return True