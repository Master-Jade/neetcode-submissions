class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dict_nums = defaultdict(int)
        max_count = res = 0
        for num in nums:
            dict_nums[num] += 1
            if dict_nums[num] > max_count:
                res = num
                max_count = dict_nums[num] 
        return res