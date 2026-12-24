class Solution:
    def countBits(self, n: int) -> List[int]:
        def bits(x):
            count = 0
            while x:
                if x & 1 == 1:
                    count += 1
                x = x >> 1
            return count
        return [bits(i) for i in range(n+1)]