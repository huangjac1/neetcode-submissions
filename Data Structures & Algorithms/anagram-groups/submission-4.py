class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        words = defaultdict(list)
        for w in strs:
            count = [0] * 26
            for c in w:
                count[(ord(c) - ord('a'))] +=1
            words[tuple(count)].append(w)
        for k,v in words.items():
            res.append(v)
        return res