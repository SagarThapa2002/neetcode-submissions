class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False

        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
            }  # closer -> opener

        stack = []

        for c in s:
            if c in "([{":  #opener
                stack.append(c)          
            elif not stack:
                return False             
            elif stack[-1] != pairs[c]:
                return False             
            else:
                stack.pop()              

        return not stack                