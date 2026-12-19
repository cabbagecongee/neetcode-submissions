class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool: 
        squares = (len(board) // 3) ** 2
        visited_squares = {}       
        rows = {}
        cols = {} 
        
        curr_x, curr_y = 0,0
        for r in range(len(board)):
            if r % 3 == 0:
                curr_y = r // 3
            for c in range(len(board)):
                if c % 3 == 0:
                    curr_x = c // 3
                if visited_squares.get((curr_x, curr_y)) is None:
                    visited_squares[(curr_x, curr_y)] = set()
                if rows.get(r) is None:
                    rows[r] = set()
                if cols.get(c) is None:
                    cols[c] = set()
                item = board[r][c]
                if item != ".":
                    if item in visited_squares[(curr_x, curr_y)] or item in rows[r] or item in cols[c]:
                        return False
                    visited_squares[(curr_x, curr_y)].add(item)
                    rows[r].add(item)
                    cols[c].add(item)
        
        return True

