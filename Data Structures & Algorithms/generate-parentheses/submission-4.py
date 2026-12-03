class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        stack = []

        def bt(op, cl):
            if op == cl == n:
                res.append("".join(stack))
                return
            
            if op < n:
                stack.append('(')
                bt(op+1,cl)
                stack.pop()
            if op > cl:
                stack.append(')')
                bt(op, cl+1)
                stack.pop()
        bt(0,0)
        return res