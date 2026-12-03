class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res =[]
        stack = []

        def bt(openp,closedp):
            if openp == closedp == n:
                res.append(''.join(stack))
                return
            if openp < n:
                stack.append('(')
                bt(openp+1,closedp)
                stack.pop()
            if closedp < openp:
                stack.append(')')
                bt(openp,closedp+1)
                stack.pop()

        bt(0,0)
        return res