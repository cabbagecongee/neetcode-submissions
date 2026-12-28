from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        # check = {'(':')', 
        #         '{':'}', 
        #         '[':']'}
        check = {')': '(', '}':'{', ']':'['}
        stack = deque()
        for c in s:
            if c in check: # if closing
                if not stack:
                    return False
                opening = stack.pop() 
                if check[c] != opening:
                    return False
            else:
                stack.append(c)
        if stack:
            return False
        return True
