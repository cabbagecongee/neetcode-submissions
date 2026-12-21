class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = 0
        for i, r in enumerate(matrix):
            if r[0] <= target <= r[-1]:
                print("r[0]: ", r[0])
                row = i
                break

        l, r = 0, len(matrix[row]) - 1

        check = matrix[row]
        print(check)
        while l <= r:
            mid = l + ((r-l)//2)
            if target > check[mid]:
                l = mid + 1
            elif target < check[mid]:
                r = mid - 1
            else:
                return True
        return False
                