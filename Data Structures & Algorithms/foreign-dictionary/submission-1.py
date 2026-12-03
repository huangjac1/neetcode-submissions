class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for w in words for c in w}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visiting = set()
        finished = set()
        res = []

        def dfs(char):
            if char in visiting:
                return False
            if char in finished:
                return True

            visiting.add(char)

            for neighChar in adj[char]:
                if not dfs(neighChar):
                    return False

            visiting.remove(char)
            finished.add(char)
            res.append(char)
            return True

        for char in adj:
            if not dfs(char):
                return ""

        return "".join(res[::-1])