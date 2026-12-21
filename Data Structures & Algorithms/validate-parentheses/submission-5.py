class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        match = {
            '(': ')',
            '[': ']',
            '{': '}'
            }
        for i in s:
            print(i)
            if i in match:
                print('open')
                stack.append(i)
            else: 
                print('close')
                if stack and match[stack[-1]] == i:
                    stack.pop()
                else: 
                    return False
            print(stack)
        return stack == []

