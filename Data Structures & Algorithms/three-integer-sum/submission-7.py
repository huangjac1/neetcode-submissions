class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i, n in enumerate(nums):
            #if the number > 0 there cant be an answer bc everything after cant be negative
            if n > 0:
                break
            
            if i > 0 and nums[i-1] == n: #if this number was one was a dupe we just keep going until we dont find a dupe
                continue

            l,r = i+1, len(nums)-1 #we do two sum on rest of array + n to see if we get 0

            while l < r :
                total = nums[l] + nums[r] + n #3 sum
                if total == 0:
                    res.append([n,nums[l],nums[r]]) #if its == to 0 add to res and move l and r inwards to check 
                    l+=1                            # for any other triplets that include n 
                    r-=1
                    while nums[l] == nums[l-1] and l < r: #if there are duplicates of nums[l] we move 
                        l+=1
                elif total < 0:
                    l+=1
                else:
                    r-=1
        return res