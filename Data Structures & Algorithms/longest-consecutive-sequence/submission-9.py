class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup = {}

        for num in nums:
            lookup[num] = num
        
        count = 0
        max_count = 0

        for num in lookup.keys():
            if num-1 not in lookup:
                count = 1
                curr = num
                while curr + 1 in lookup:
                    count += 1
                    curr += 1
                max_count = max(count, max_count)
        
        return max_count

        
        