class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        i = 2
        ways = [1, 2]
        while i <= n-1:
            tmp = ways[0]
            ways[0] = ways[1]
            ways[1] = ways[0] + tmp
            i += 1
            print(ways)
        return ways[1]
        