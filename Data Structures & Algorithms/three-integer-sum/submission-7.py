class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = list()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
                
            l, r = i+1, len(nums) - 1
            while l < r:
                curr_sum = nums[i] + nums[l] + nums[r]
                if curr_sum == 0:
                    output.append([nums[i],nums[l],nums[r]])
                    l += 1
                    r-=1
                    while nums[l-1] == nums[l] and l < r:
                        l+= 1
                    while nums[r+1] == nums[r] and l<r:
                        r-=1
                elif curr_sum > 0:
                    r -= 1
                elif curr_sum < 0:
                    l += 1
        return output