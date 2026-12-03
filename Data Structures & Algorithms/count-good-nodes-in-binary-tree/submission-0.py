# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, highest):
            if not node:
                return 0
            res = 0
            if node.val >= highest:
                res +=1
            left = dfs(node.left,max(highest,node.val))
            right = dfs(node.right,max(highest,node.val))
            return res +left + right
        return dfs(root,root.val)

            