# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        #max sum, init to -inf
        res = float('-inf')

        def dfs(node):
            nonlocal res
            if not node: #base case, we go past leafs
                return 0
            
            left = dfs(node.left) #dfs down left
            right = dfs(node.right) #dfs down right

            left = max(left,0) #we only want to take left if its positive
            right = max(right,0) #we only want to take right if its positive

            #calculate potential path sum and compare with curr res
            res = max(res, left + right + node.val)
            #for each subtree we want to find path with max sum 
            #so we take which ever is bigger left or right and add to root of that tree
            return node.val + max(left,right)
        dfs(root)
        return res