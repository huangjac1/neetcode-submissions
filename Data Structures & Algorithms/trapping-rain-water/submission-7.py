class Solution:
    def trap(self, height: List[int]) -> int:
        
        l ,r = 0,len(height)-1
        maxh_left, maxh_right = height[l],height[r]
        total = 0
        while l != r:
            if maxh_left < maxh_right:
                l+=1
                if maxh_left > height[l]:
                    total+= maxh_left - height[l]
                    
                else:
                    maxh_left = height[l]
                
            else:
                r-=1
                if maxh_right > height[r]:
                    total+= maxh_right-height[r]

                else:
                    maxh_right = height[r]
               

        return total