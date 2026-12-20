class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        maxL = height[l]
        maxR = height[r]
        output = 0
        while l < r:
            maxL = max(height[l], maxL)
            maxR = max(height[r], maxR)
            if height[l] < height[r]:
                l += 1
                output += max(0, maxL - height[l])
            else:
                r -= 1
                output += max(0, maxR - height[r])
        return output
