class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0
        for i,j in enumerate(heights):
            start = i
            while stack and stack[-1][1] > j:
                idx, height = stack.pop()
                width = i - idx
                maxArea = max(maxArea, width*height)
                start = idx
            stack.append((start,j))

        for i,j in stack:
            maxArea = max(maxArea, (len(heights)-i) * j)
        return maxArea