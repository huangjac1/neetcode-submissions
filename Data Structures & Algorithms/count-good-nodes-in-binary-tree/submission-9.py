# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        res = 0

        def dfs(node, last):
            nonlocal res
            if not node:
                return
            
            if last <= node.val:
                res+=1
            dfs(node.left, max(last, node.val))
            dfs(node.right, max(last, node.val))
        
        dfs(root, root.val)
        return res