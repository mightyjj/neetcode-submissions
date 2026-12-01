# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def find_lca(node):
            if not node or node is p or node is q:
                return node
            
            left = find_lca(node.left)
            right = find_lca(node.right)

            if left and right:
                return node
            elif left:
                return left
            else:
                return right
            
        
        return find_lca(root)