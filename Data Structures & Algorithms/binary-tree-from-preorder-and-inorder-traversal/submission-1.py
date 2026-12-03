# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {val:idx for idx, val in enumerate(inorder)}

        self.pre = 0

        def dfs(l,r):
            if l > r:
                return None

            root_val = preorder[self.pre] #root of current sub tree will always be first idx of preorder as we go
            self.pre+=1 #increment so when we recursively call we take the next root in preorder
            mid = indices[root_val] #find midpoint of inorder list which will tell us left and right parts of subtree 
            root = TreeNode(root_val) #create root from value from front of preorder
            root.left = dfs(l,mid-1) #everything on the left of midpoint is left subtree
            root.right = dfs(mid+1,r) #everything on the right of midpoint is right subtree
            return root

        return dfs(0,len(preorder)-1)

        

