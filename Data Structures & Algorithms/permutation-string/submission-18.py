class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        freq1 = [0]*26
        freq2 = [0]*26

        for r in range(len(s1)):
            freq1[ord(s1[r]) - ord('a')] +=1
            freq2[ord(s2[r]) - ord('a')] +=1

        if freq1 == freq2:
            return True
        
        l = 0
        for r in range(len(s1),len(s2)):
            freq2[ord(s2[r])-ord('a')]+=1
            freq2[ord(s2[l])-ord('a')]-=1
            if freq2 == freq1:
                return True
            l+=1

        return False
