class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            seek = target - nums[i]
            if seek in seen:
                return [seen[seek], i]
            else:
                seen[n] = i 