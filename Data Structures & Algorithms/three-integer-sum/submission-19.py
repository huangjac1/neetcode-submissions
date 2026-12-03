class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for r in range(len(nums)):
            if r > 0 and nums[r] == nums[r-1]:
                continue

            l = r+1
            k = len(nums)-1
            
            while l < k:
                total = nums[l] + nums[r] + nums[k]
                if total < 0:
                    l+=1
                elif total > 0:
                    k-=1
                else:
                    res.append([nums[r],nums[l],nums[k]])
                    l+=1
                    k-=1
                    while l < k and nums[l] == nums[l-1]:
                        l+=1
        
        return res