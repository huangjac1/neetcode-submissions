class Solution:
    def jump(self, nums: List[int]) -> int:
        #have two pointers, l and r
        jumps = 0
        l = r = 0

        while r < len(nums)-1:
            farthest = 0

            for i in range(l,r+1): #check for highest jump number in range and make the jump
                farthest = max(farthest, nums[i])
            l = r+1
            r += farthest
            jumps+=1
        return jumps