# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pre_idx = 0
        def arr_to_tree(l, r):
            nonlocal pre_idx
            if l > r:
                return None
            
            root_val = preorder[pre_idx]
            root = TreeNode(root_val)
            pre_idx += 1
        
            root.left = arr_to_tree(l, in_idx[root_val] - 1)
            root.right = arr_to_tree(in_idx[root_val] + 1, r)

            return root
            
        
        in_idx = {}
        for i, num in enumerate(inorder):
            in_idx[num] = i
        
        return arr_to_tree(0, len(preorder) - 1)