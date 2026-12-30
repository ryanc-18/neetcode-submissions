class Solution:
    def isValid(self, s: str) -> bool: 
        openbracks = "([{"
        stack = []
        for i in range(len(s)):
            char = s[i]
            # add opening brackets to stack in order
            if char in openbracks:
                stack.append(char)
                    
            # check round brackets pair
            if char == ')':
                if stack and stack[-1] == '(':
                    stack.pop()
                else:
                    return False
            # check square brackets pair
            if char == ']':
                if stack and stack[-1] == '[':
                    stack.pop()
                else:
                    return False
            # check curly brackets pair
            if char == '}':
                if stack and stack[-1] == '{':
                    stack.pop()
                else:
                    return False

        if stack:
            return False
        else:
            return True
        