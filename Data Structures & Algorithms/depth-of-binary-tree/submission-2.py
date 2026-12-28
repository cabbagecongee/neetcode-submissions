# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def dfs(node, currLen):
            if not node:
                return currLen
            l1 = dfs(node.right, currLen + 1)
            l2 = dfs(node.left, currLen +1)
            return max(l1, l2)
        return dfs(root, 0)
