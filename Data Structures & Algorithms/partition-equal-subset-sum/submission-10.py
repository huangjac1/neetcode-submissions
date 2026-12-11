class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

       
        memo = defaultdict()
        target = total //2
        def dfs(i, cur):
            if cur == 0:
                return True
            if i >= len(nums) or cur < 0:
                return False
            if (i, cur) in memo:
                return memo[i, cur]

            
            memo[i,cur] = dfs(i+1, cur) or dfs(i+1, cur - nums[i])
            return memo[i,cur]
        return dfs(0, target)