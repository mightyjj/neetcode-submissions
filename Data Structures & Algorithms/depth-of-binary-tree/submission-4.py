# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """
        have a max_depth global var
        we iterative stack (node, depth)
        if not node, max_depth update
        """
        stack = [(root, 0)]
        max_depth = 0
        while stack:
            node, depth = stack.pop()

            if not node:
                max_depth = max(max_depth, depth)
                continue
            
            stack.append((node.left, depth + 1))
            stack.append((node.right, depth + 1))
        
        return max_depth