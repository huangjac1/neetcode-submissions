class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        [(38,1) (36,3)  (40,5)]
        [ 1 0 1 0 1 0 0]
        '''
        res = [0] * (len(temperatures))
        stack = []
        for day, temp in enumerate(temperatures):
            print(stack)
            while stack and stack[-1][1] < temp:
                prevDay, _ = stack.pop()
                res[prevDay] = day - prevDay 
            stack.append((day,temp))
        return res
