class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        min_len = min([len(strs[i]) for i in range(len(strs))])
        print(f"min len: {min_len}")
        for i in range(min_len):
            tmp = strs[0][i]
            print(f'check the {i}-th letter: {tmp}')
            for j in range(len(strs)):
                if strs[j][i] != tmp:
                    return prefix
            prefix += tmp
            print(f'current prefix: {prefix}')
        return prefix