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

        def bt(arr, i):
            if len(arr) == len(digits):
                res.append("".join(arr))
                return
            
            for c in digitToChar[digits[i]]:
                arr.append(c)
                bt(arr, i+1)
                arr.pop()
            
        bt([],0)
        return res
