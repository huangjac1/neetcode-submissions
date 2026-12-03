class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            print(stack)
            if c not in '*/+-':
                stack.append(int(c))
            else:

                if c == '+':
                    stack.append(stack.pop()+stack.pop())
                elif c == '*':
                    stack.append(stack.pop()*stack.pop())
                elif c == '/':
                    num1,num2 = stack.pop(),stack.pop()
                    stack.append(int(float(num2)/float(num1)))
                else:
                    num1,num2 = stack.pop(),stack.pop()
                    stack.append(num2-num1)
        return stack[0]