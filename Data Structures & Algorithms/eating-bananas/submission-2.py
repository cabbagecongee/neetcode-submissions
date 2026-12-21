class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        N = max(piles)
        X = sum(piles)
        l, r = 1, N
        while l <= r:
            mid = (r-l)//2 + l
            check = 0
            for i, p in enumerate(piles):
                check += (p + mid - 1)//mid
            
            if check > h:
                l = mid + 1
            else:
                r = mid - 1
        return l
