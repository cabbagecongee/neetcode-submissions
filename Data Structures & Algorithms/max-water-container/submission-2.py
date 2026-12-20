class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        max_vol = 0
        cur_vol = 0

        while l < r:
            min_h = min(heights[r], heights[l])
            cur_vol = min_h * (r - l)
            max_vol = max(cur_vol, max_vol)
            if heights[r] < heights[l]:
                r -= 1
            else:
                l+= 1
        return max_vol