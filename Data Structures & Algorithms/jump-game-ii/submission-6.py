class Solution:
    def jump(self, nums: List[int]) -> int:
        #we keep picking highest jump in the range, range being nums[0] and then updating to the index of whatever is highest
        #l is the start of the range, while r is the end
        jumps = 0
        l = r = 0

        while r < len(nums)-1:
            print(l,r)
            farthest = 0

            for i in range(l,r+1): #check for highest jump number in range
                farthest = max(farthest,i + nums[i])
            l = r+1 #update min of the range we can check for highest jump, 
            r = farthest #make the jump
            jumps+=1
        return jumps