class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup = {}

        for i in range(len(nums)):
            lookup[nums[i]] = i
        
        for i, num in enumerate(nums):
            difference = target - num
            if lookup.get(difference) is not None:
                j = lookup[difference]
                if j != i:
                    return [min(i, j), max(i, j)]