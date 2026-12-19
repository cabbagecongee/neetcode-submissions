class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for row in board:
            visited = set()
            for r in row:
                if r != ".":
                    if r in visited:
                        return False
                    visited.add(r)
        
        # check colummns
        for column in range(len(board[0])):
            visited = set()
            for row in range(len(board)):
                item = board[row][column]
                if item != ".":
                    if item in visited:
                        return False
                    visited.add(item)
            
    
        # check squares
        squares = (len(board) // 3) ** 2
        visited_squares = {}
        
        curr_x, curr_y = 0,0
        for r in range(len(board)):
            if r % 3 == 0:
                curr_y = r // 3
            for c in range(len(board)):
                if c % 3 == 0:
                    curr_x = c // 3
                if visited_squares.get((curr_x, curr_y)) is None:
                    visited_squares[(curr_x, curr_y)] = set()
                item = board[r][c]
                if item != ".":
                    if item in visited_squares[(curr_x, curr_y)]:
                        return False
                    visited_squares[(curr_x, curr_y)].add(item)
        
        return True

