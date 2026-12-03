class TrieNode():
    def __init__(self):
        self.children = {}
        self.end = False
class Trie():
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.end = True



class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows,cols = len(board), len(board[0])
        res,visited = set(),set()
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        trie = Trie()
        for w in words:
            trie.insert(w)
        

        def dfs(r,c,node,cur_word):
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] not in node.children or (r,c) in visited:
                return
            
            visited.add((r,c))
            node = node.children[board[r][c]]
            cur_word += board[r][c]
            if node.end:
                res.add(cur_word)
            for dr,dc in directions:
                dfs(r+dr,c+dc,node,cur_word)
            visited.remove((r,c))
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie.root.children:
                    dfs(r,c,trie.root,"")
        
        return list(res) 