class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        initialize result array to store 0s because if theres no higher temp
        at ith day we have it as 0

        use stack to store temperatures and the day of that temp
        whenever we find a temp thats greater than top of the stack
        we pop and update res list at index of original day with the 
        difference in days i.e day of higher temp - day of original temp
        '''
        stack = []
        res = [0] * len(temperatures)

        for day,temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                original_day, _ = stack.pop()
                res[original_day] = day - original_day
            stack.append((day,temp))

        return res



