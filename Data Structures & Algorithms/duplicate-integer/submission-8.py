class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        found = {}
        for num in nums:
            if found.get(num) is None:
                found[num] = True
            else:
                return True
        return False    