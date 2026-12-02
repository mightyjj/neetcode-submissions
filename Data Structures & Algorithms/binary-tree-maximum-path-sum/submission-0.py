# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = float("-inf")
        
        def dfs(node):
            nonlocal max_sum

            if not node:
                return 0
            
            left_max = dfs(node.left)
            right_max = dfs(node.right)

            left_val = left_max if left_max > 0 else 0
            right_val = right_max if right_max > 0 else 0

            max_sum = max(max_sum, left_val + node.val + right_val)

            return max(left_val + node.val, node.val + right_val)
        
        dfs(root)
        return max_sum