# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # to follow bst rules left must be less than root and right must be more
        # for root node given, we start with bounds being -inf and inf bc it has no parents
        # base case empty tree is a valid BST
        def dfs(node, left_bound, right_bound):
            if not node:
                return True
            if not (left_bound < node.val < right_bound):
                return False

            return dfs(node.left, left_bound, node.val) and dfs(node.right,node.val, right_bound)
        

        return dfs(root,float('-inf'),float('inf'))