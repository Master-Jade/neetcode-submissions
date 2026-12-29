import heapq
from typing import List


def heap_pop(heap: List[int]) -> List[int]:
    tmp = []
    output = []
    for i in range(len(heap)):
        heapq.heappush(tmp, heap[i])
    #print(tmp)
    for i in range(len(tmp)):
        output.append(heapq.heappop(tmp))
    return output


# do not modify below this line
print(heap_pop([1, 2, 3]))
print(heap_pop([1, 3, 2]))
print(heap_pop([6, 7, 8, 12, 9, 10]))
