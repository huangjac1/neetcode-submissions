class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(l,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l+=1
                r-=1
            return True
        
        res = []

        def bt(i, cur):
            if i >= len(s):
                res.append(cur[:])
                return
            
            for j in range(i,len(s)):
                if isPalindrome(i,j):
                    cur.append(s[i:j+1])
                    bt(j+1, cur)
                    cur.pop()
                    
            
        bt(0,[])
        return res











    