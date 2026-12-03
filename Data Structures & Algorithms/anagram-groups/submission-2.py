class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        

        for word in strs:
            freq = [0]*26
            for c in word:
                freq[ord(c)-ord('a')]+=1
            anagrams[tuple(freq)].append(word)
        res = []
        for anagram in anagrams.values():
            res.append(anagram)
        return res