class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(goal-1, -1, -1):
            if nums[i] >= (goal - i):
                goal = i
            
        if goal == 0:
            return True
        return False

            
                    
            