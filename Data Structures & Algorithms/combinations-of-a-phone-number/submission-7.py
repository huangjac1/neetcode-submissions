class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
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
        def bt(i,cur):
            if i == len(digits):
                res.append(''.join(cur))
                return
            
            for s in digitToChar[digits[i]]:
                cur.append(s)
                bt(i+1,cur)
                cur.pop()

        bt(0,[])

        return res