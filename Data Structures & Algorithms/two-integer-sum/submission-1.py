class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target- num
            if (target-num) in seen:
                return [seen[complement], i]
            seen[num] = i
