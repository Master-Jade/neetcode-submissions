class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        tmp = [0]*2*n
        for i in range(0, len(tmp)):
            if i < n:
                tmp[i] = nums[i]
            else:
                tmp[i] = nums[i-n]
        print(tmp)
        return tmp