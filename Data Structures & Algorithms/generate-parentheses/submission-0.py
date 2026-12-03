class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        stack = []

        def back(op,cl):

            if op == cl == n:
                res.append("".join(stack))
                return 
            
            if op < n:
                stack.append('(')
                back(op+1,cl)
                stack.pop()
            if cl < op:
                stack.append(')')
                back(op,cl+1)
                stack.pop()

        back(0,0)
        return res