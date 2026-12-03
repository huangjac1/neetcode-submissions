class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        curr = []

        for token in tokens:

            if token == "+":
                curr.append(curr.pop() + curr.pop())
            elif token == "-":
                a,b = curr.pop(), curr.pop()
                curr.append(b-a)
            elif token == "/":
                a,b = curr.pop(), curr.pop()
                curr.append(int(float(b)/a))
            elif token == "*":
                curr.append((curr.pop() * curr.pop()))
            else:
                curr.append(int(token))
        return curr[-1]