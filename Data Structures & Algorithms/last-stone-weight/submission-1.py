class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while (len(stones)>1):
            stones.sort()
            print(stones)
            if (stones[-1] == stones[-2]):
                stones.pop()
                stones.pop()
                print("two biggest are the same, destroyed")
                print(stones)
            elif (stones[-2]<stones[-1]):
                tmp = stones[-1] - stones[-2]
                stones.pop()
                stones[-1] = tmp
                print("two biggest not the same")
                print(stones)
        if not stones:
            return 0
        return stones[0]
        