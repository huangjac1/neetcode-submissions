# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(p,q):
            if not p and not q:
                return True
            if p and q and p.val == q.val:
                left = isSameTree(p.left,q.left)
                right = isSameTree(p.right,q.right)
                return left and right
            else:
                return False
        
        if not root:
            return False
        if not subRoot:
            return True
        
        if not isSameTree(root,subRoot):
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        else:
            return True

        
