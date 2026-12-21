class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def find_row():
            b, t = 0, len(matrix) - 1
            while b <= t:
                mid = ((t - b) //2) + b
                if matrix[mid][0] <= target <= matrix[mid][-1]:
                    print(f"Row: ", mid)
                    return mid
                elif target < matrix[mid][0]:
                    t = mid - 1
                else:
                    b = mid + 1
            print(f"Did not find row")
            return -1
        
        
        
        row = find_row()
        if row == -1:
            return False
        row = matrix[row]
        l, r = 0, len(row) - 1
        while l <= r:
            mid = ((r-l)//2) + l
            if target < row[mid]:
                r = mid - 1
            elif target > row[mid]:
                l = mid + 1
            else:
                return True
        return False

