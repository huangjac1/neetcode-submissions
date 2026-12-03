class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        string1 = [0] * 26
        string2 = [0] * 26
        for i in range(len(s1)):
            string1[ord(s1[i]) - ord('a')]+=1
            string2[ord(s2[i]) - ord('a')]+=1
        if string1 == string2:
                return True
        l = 0
        for r in range(len(s1),len(s2)):
            string2[ord(s2[r]) - ord('a')]+=1
            string2[ord(s2[l]) - ord('a')]-=1
            if string1 == string2:
                return True
            l+=1
        return False
            