class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        res = []
        for s in strs:
            d1 = [0] * 26
            for c in s:
                d1[ord(c) - ord('a')]+=1
            d[tuple(d1)].append(s)
        
        for key,value in d.items():

            res.append(value)
            
        return res

