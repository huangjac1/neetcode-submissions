class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxA = 0
        l,r = 0, len(heights)-1

        while l < r :
            width = r - l 
            height = min(heights[l],heights[r])
            maxA = max(maxA, height * width)
            if heights[r] < heights[l]:
                r-=1
            else:
                l+=1
        return maxA