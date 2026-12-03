class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.end = True
        

    def search(self, word: str) -> bool:
        
        def dfs(i, root):
            cur = root

            for j in range(i, len(word)):
                char = word[j]
                if char == '.':
                    for c in cur.children.values():
                        if dfs(j+1, c):
                            return True
                    return False
                else:
                    if char not in cur.children:
                        return False
                    cur = cur.children[char]
            
            return cur.end
        return dfs(0,self.root)
