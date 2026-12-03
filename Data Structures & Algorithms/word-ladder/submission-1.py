class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        
        nei = defaultdict(list)
        wordList.append(beginWord)

        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + '*' + word[j+1:]
                nei[pattern].append(word)
            
        res = 1
        visited = set()
        q = deque([beginWord])
        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word in visited:
                    continue
                visited.add(word)
                if word == endWord:
                    return res

                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i+1:]
                    for p in nei[pattern]:
                        if p not in visited:
                            q.append(p)
            res+=1
        return 0
