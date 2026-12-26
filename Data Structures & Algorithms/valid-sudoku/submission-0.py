from collections import defaultdict

class Solution:

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)
        # we want to have 9 per row

        for row in range(len(board)): 
            for col in range(len(board[0])): 
                val =board[row][col]
                if val == '.': continue
                grid = row//3 + 3*(col//3)
                if val in rows[row] or val in cols[col] or val in squares[grid]:
                    return False 
                rows[row].add(val)
                cols[col].add(val)
                squares[grid].add(val)
        return True