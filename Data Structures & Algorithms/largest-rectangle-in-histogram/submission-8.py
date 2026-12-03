class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = []
        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][1] > height:
                idx, h = stack.pop()
                res = max(res, (i - idx) * h)
                start = idx
            stack.append((start, height))
        
        for i,h in stack:
            res = max(res, h * (len(heights) - i))
        
        return res