# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSame(l,r):
            if not l and not r:
                return True
            if l and r and l.val == r.val:
                return isSame(l.left,r.left) and isSame(l.right,r.right)
            else:
                return False

        if not subRoot:
            return True
        if not root:
            return False
        
        if isSame(root,subRoot):
            return True
        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)

    
