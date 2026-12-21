class Solution:
    def isValid(self, s: str) -> bool:
        tmp = s
        while '()' in tmp or '[]' in tmp or '{}' in tmp:
            if '()' in tmp:
                tmp = tmp.replace('()', '')
            elif '[]' in tmp:
                tmp = tmp.replace('[]', '')
            elif '{}' in tmp:
                tmp = tmp.replace('{}', '')
        if tmp is '':
            return True
        else:
            return False
