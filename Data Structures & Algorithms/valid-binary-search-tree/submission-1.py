# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(lbound,rbound,node):
            if not node:
                return True
            if not (lbound < node.val < rbound):
                return False
            
            return dfs(lbound,node.val,node.left) and dfs(node.val,rbound,node.right)
        
        return dfs(float('-inf'),float('inf'),root)
            
            