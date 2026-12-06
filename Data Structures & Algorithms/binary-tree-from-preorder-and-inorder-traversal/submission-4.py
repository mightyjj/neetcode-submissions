# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        1) we slice preorder in a way where the first index will always be the root
        2) we use inorder as a way to determine what values are left and right
            - stop this recursion when L, R cross (like binary search)
        """
        pre_idx = 0
        def arr_to_tree(l, r):
            nonlocal pre_idx
            if l > r:
                return None
            
            root_val = preorder[pre_idx] # pre_idx is the "root value", everytime we incr when node created
            pre_idx += 1
            root = TreeNode(root_val)
            root.left = arr_to_tree(l, in_dict[root_val] - 1)
            root.right = arr_to_tree(in_dict[root_val] + 1, r)

            return root

            
        in_dict = {}

        for i, node in enumerate(inorder):
            in_dict[node] = i
        
        return arr_to_tree(0, len(preorder) - 1)
        

