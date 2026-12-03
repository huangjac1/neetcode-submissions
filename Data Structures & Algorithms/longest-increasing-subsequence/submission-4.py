class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        '''
        check everything to the right of i, if we find a larger number then we can 
        add the number at nums[i] to the increasing subsequence. we calculate the total
        length of the subsequence by checking the length at the number which is larger - j
        and adding 1 to it since we're adding the current index i since nums[i] < nums[j]
        '''
        dp = [1] * len(nums) #we initialize everything to 1 because 1 is the LIS of any single number

        for i in range(len(nums)-1,-1,-1): #go backwards
            for j in range(i+1,len(nums)): 
                if nums[i] < nums[j]:
                    dp[i] = max(dp[i],dp[j] + 1)
        return max(dp)
        