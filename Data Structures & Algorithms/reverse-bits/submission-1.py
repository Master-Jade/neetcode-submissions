class Solution:
    def reverseBits(self, n: int) -> int:
        new = 0
        ind = 1
        while ind <= 32:
            if n & 1 == 1:
                new = new << 1
                print("left shift by 1")
                new = new | 1 
                print("add 1 to the end")
            else:
                new = new << 1
                print("left shift by 1")
            n = n >> 1
            ind += 1
        return new