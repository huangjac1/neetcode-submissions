# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #helper function to check if two trees are the same
        def sameTree(node1,node2):
            if not node1 and not node2:
                return True
            if node1 and node2 and node1.val == node2.val:
                return sameTree(node1.left,node2.left) and sameTree(node1.right,node2.right)
            return False
        
        #base cases
        if not subRoot: #empty tree is a sub of everything
            return True
        if not root and subRoot: #if sub is unempty and root is, not possible 
            return False

        if sameTree(root,subRoot):
            return True
        else:
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        






