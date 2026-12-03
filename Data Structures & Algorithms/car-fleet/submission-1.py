class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [(p,s) for p,s in zip(position,speed)] #create list of pairs
        pairs.sort(reverse=True) #sort descending order on position
        stack = [] # stack to store times
        for p,s in pairs:
            stack.append((target-p)/s) #append time it takes for this car to reach finish
            print(stack)
            if len(stack) >= 2 and stack[-2] >= stack[-1]:
                print(stack[-2],stack[-1])
                stack.pop()

        print(stack)
        return len(stack)