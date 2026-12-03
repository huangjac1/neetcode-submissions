class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num = {}
        for i, n in enumerate(nums):
            num[n] = i

        for i, n in enumerate(nums):
            if target - n in num and num[target-n] != i:
                return [i, num[target-n]]