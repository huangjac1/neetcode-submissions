class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []

        res = [0] * len(temperatures)
        for day,temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                prev_day, prev_temp = stack.pop()
                res[prev_day] = day - prev_day
            stack.append((day,temp))
        
        return res