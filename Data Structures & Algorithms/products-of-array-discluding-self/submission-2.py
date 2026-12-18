class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [0] * len(nums)
        zeros = [0] * len(nums)
        total_prod = 1
        for i in range(len(nums)):
            if nums[i] == 0:
                zeros[i] = 1
            else:
                total_prod *= nums[i]
        
        if sum(zeros) > 1:
            return output
        
        if sum(zeros) == 1:
            i = zeros.index(1)
            output[i] = int(total_prod)
            return output

        for i in range(len(nums)):
            output[i] = int(total_prod / nums[i])
        return output
            

