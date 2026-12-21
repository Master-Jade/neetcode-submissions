class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique_value = set(nums)
        if len(unique_value) == len(nums):
            return False
        else:
            return True