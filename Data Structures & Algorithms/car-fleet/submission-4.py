class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        st = 3 4.5 10 3
        '''
        
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        print(pair)
        stack = []
        for p,s in pair:
            stack.append((target-p)/s) #time that this car reaches end
            if len(stack) >= 2 and stack[-2] >= stack[-1]:
                stack.pop()

        return len(stack)