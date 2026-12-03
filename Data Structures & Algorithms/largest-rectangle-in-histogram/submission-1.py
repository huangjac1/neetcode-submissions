class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                bar_idx, bar_height = stack.pop()
                maxArea = max(maxArea, h, bar_height * (i - bar_idx))
                start = bar_idx
            stack.append((start,h))

        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights)-i))
        
        return maxArea