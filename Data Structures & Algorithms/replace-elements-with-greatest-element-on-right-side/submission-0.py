class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        tmp = []
        for i in range(len(arr)-1):
            print(f'i={i}')
            res_arr = arr[(i+1):len(arr)]
            print(f'res_arr = {res_arr}')
            tmp.append(max(res_arr))
            print(f'tmp = {tmp}')
        tmp.append(-1)
        return tmp
