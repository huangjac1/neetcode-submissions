class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        def isPali(word):
            l,r = 0, len(word)-1
            while l < r:
                if word[l] != word[r]:
                    return False
                l+=1
                r-=1
            
            return True

        res = []

        def bt(substr, i):
            if i >= len(s):
                res.append(substr[:])
                return
            
            for j in range(i, len(s)):
                if isPali(s[i:j+1]):
                    substr.append(s[i:j+1])
                    bt(substr, j+1)
                    substr.pop()

        bt([], 0)

        return res 
            

    


   
