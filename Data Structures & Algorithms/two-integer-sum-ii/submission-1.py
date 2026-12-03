class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = {}
        for i,num in enumerate(numbers):
            nums[num] = i +1 
        print(nums)

        for num in numbers:
            if (target-num) in nums:
                return [nums[num],nums[target-num]]
        return []