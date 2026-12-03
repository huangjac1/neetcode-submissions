class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        create dict for character frequency as key, list of anagrams as values
        '''
        anagrams = defaultdict(list)

        for s in strs:
            freq = [0] * 26
            for char in s:
                freq[ord(char)-ord('a')]+=1
            anagrams[tuple(freq)].append(s)

        return anagrams.values()