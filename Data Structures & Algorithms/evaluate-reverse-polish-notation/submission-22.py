class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t == '+':
                first,second = stack.pop(), stack.pop()
                stack.append(first+second)
            elif t == '/':
                first,second = stack.pop(), stack.pop()
                stack.append(int(float(second) / first))
            elif t == '-':
                first,second = stack.pop(), stack.pop()
                stack.append(second-first)
            elif t == '*':
                first,second = stack.pop(), stack.pop()
                stack.append(second*first)
            else:
                stack.append(int(t))
        
        return stack[-1]