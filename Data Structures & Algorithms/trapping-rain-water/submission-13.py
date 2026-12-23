class Solution:
    def trap(self, height: List[int]) -> int:
        maxL = height[0]
        maxR = height[-1]
        output = [0] * len(height)
        for i in range(1, len(height) - 1):
            vol = max(0, maxL - height[i])
            output[i] = vol
            maxL = max(maxL, height[i])
        for j in range(len(height) - 2, 0, -1):
            vol = max(0, maxR - height[j])
            output[j] = min(output[j], vol)
            maxR = max(maxR, height[j])
        
        return sum(output)
