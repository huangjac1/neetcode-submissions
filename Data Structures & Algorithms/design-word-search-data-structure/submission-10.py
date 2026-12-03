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
            for j in range(i,len(word)):
                if word[j] == '.':
                    for c in cur.children.values():
                        if dfs(j+1,c):
                            return True
                    return False
                else:
                    if word[j] not in cur.children:
                        return False
                    cur = cur.children[word[j]]
            return cur.end
        
        return dfs(0,self.root)

