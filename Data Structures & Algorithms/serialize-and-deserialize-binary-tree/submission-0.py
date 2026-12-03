# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        res = []
        def dfs(root):
            if not root:
                res.append("N")
                return
            res.append(str(root.val))
            dfs(root.left)
            dfs(root.right)
            return ",".join(res)
        return dfs(root)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "":
            return None
        arr = data.split(',')
        self.idx = 0
        def dfs():

            if arr[self.idx] == "N":
                self.idx+=1
                return None

            root_val = int(arr[self.idx])
            self.idx+=1
            root = TreeNode(root_val)
            root.left = dfs()
            root.right = dfs()
            return root

        return dfs()
