class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)

        pre = 1
        for i in range(0, len(nums) - 1):
            output[i] *= pre
            pre *= nums[i]
        output[-1] *= pre
        
        post = 1
        for i in range(len(nums)-1, -1, -1):
            output[i] *= post
            post *= nums[i]

        return output     

