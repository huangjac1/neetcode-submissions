class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                bar_i, bar_h = stack.pop()
                maxArea = max(maxArea, bar_h * (i - bar_i), h)
                start = bar_i
            stack.append((start,h))
        
        for i, h in stack:
            maxArea = max(maxArea, (len(heights) - i) * h)
        
        return maxArea