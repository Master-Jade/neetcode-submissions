class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        tmp = [None]*len(s)
        for i in range(len(s)):
            print((i, len(s)-i-1))
            tmp[i] = s[len(s)-i-1]
        for i in range(len(s)):
            s[i] = tmp[i]
           
          