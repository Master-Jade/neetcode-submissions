class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dict_nums = {}
        for num in nums:
            if num in dict_nums:
                dict_nums[num] += 1
            else:
                dict_nums[num] = 1
        for e in dict_nums:
            if dict_nums[e] >= 0.5* len(nums):
                return e