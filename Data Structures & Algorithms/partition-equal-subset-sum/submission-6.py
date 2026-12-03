class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False

        dp = set([0])
        target = sum(nums)//2

        for n in nums:
            nextDp = set()

            for n2 in dp:
                if (n+n2) == target:
                    return True
                nextDp.add(n2)
                nextDp.add(n2+n)
            dp = nextDp
        return False
