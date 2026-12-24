class Solution:
    def climbStairs(self, n: int) -> int:
        def stairs(m, cache):
            if m <= 1:
                return 1
            if m in cache:
                return cache[m]
            cache[m] = stairs(m-1, cache) + stairs(m-2, cache)
            return cache[m]
        return stairs(n, {})
        