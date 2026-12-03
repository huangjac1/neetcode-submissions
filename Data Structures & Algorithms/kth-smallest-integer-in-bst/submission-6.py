# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = 0
        count = k
        def dfs(node):
            nonlocal res,count
            if not node:
                return
            dfs(node.left) #go all the way left first
            count-=1 #start decrementing
            
            if count == 0: #count == 0 means we found kth
                res = node.val 
                return
            dfs(node.right)

        dfs(root)
        return res
