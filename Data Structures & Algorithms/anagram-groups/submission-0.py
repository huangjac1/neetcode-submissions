class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            count = [0] * 26 # for each letter of alpha

            for c in s:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(s) #lists cant be keys because lists change so we change to tuples because they are unchangable (immutable)
        return res.values()