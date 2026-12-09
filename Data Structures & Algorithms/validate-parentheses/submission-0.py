class Solution:
    def isValid(self, s: str) -> bool:
        """ odd length can never be balanced """
        if len(s) % 2 == 1:
            return False
        """closer -> opener """
        pairs = {"}":"{", ")":"(", "]":"["}
        stack = []

        for char in s:
            if char in pairs:
                if not stack or stack[-1] != pairs[char]:
                    return False

                stack.pop()

            else:
                stack.append(char)
        
        return not stack