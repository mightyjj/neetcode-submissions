# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float("-inf")
        
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            
            left_max = dfs(node.left)
            right_max = dfs(node.right)

            left_val = left_max if left_max > 0 else 0
            right_val = right_max if right_max > 0 else 0

            res = max(res, left_val + node.val + right_val)
            return max(left_val + node.val, right_val + node.val)
        
        dfs(root)
        return res
            