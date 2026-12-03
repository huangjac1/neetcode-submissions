class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        6 
        '''
        pairs = [(p,s) for p,s in zip(position,speed)]
        pairs.sort(reverse=True)
        print(pairs)
        stack = []

        for p,s in pairs:
            finish = (target-p) / s
            stack.append(finish)
            if len(stack) >= 2 and stack[-2] >= stack[-1]:
                stack.pop()
            

        return len(stack)
