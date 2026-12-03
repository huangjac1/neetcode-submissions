class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures) #initial 0 bc if there is none greater its 0
        stack = [] #stack to store temps pop whenever we see bigger

        for date,temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp: #if we find greater temp
                pastDate,oldTemp = stack.pop() #we pop earlier day and its temp
                result[pastDate] = date - pastDate #we set the index of the past date in the result to be the difference in days
            else:
                stack.append((date,temp))

        return result