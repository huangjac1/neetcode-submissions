class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        def dfs(i, cur):
            #if current string is length of given digits then return add to result
            if len(cur) == len(digits):
                res.append(cur)
                return
            #loop through current digit's (index i) possible characters 
            for d in digitToChar[digits[i]]: 
                dfs(i+1, cur + d) # for each character we call and move to next digit in digits to see if we can add that
        
        if digits:
            dfs(0,"")

        return res