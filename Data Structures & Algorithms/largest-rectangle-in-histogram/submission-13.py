class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                width = i - idx
                res = max(res, height * width, h)
                start = idx
            stack.append((start,h))
        
        for i,h in stack:
            res = max(res, h * (len(heights) - i))
        
        return res