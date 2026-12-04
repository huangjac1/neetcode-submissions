class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        30
        '''
        
        res = [0] * len(temperatures)

        stack = []
        for day,temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                prev, _ = stack.pop()
                res[prev] = day - prev
            stack.append((day,temp))
        
        return res