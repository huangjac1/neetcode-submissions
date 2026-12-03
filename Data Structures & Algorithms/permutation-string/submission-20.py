class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        one = [0] * 26
        two = [0] * 26
        for r in range(len(s1)):
            one[ord(s1[r]) - ord('a')] +=1
            two[ord(s2[r]) - ord('a')] +=1

        if one == two:
            return True
        l = 0 
        for j in range(len(s1),len(s2)):
            two[ord(s2[l]) - ord('a')]-=1
            two[ord(s2[j]) - ord('a')]+=1

            if one == two:
                return True
            l+=1
        
        return False