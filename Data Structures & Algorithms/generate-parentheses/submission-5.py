class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        def bt(arr, op, cl):
            if op == cl == n:
                res.append("".join(arr))
                return
            
            if op < n:
                arr.append('(')
                bt(arr, op+1, cl)
                arr.pop()
            if op > cl:
                arr.append(')')
                bt(arr, op, cl+1)
                arr.pop()
        
        bt([],0,0)
        return res