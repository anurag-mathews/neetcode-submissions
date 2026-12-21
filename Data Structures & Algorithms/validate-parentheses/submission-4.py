class Solution:
    def isValid(self, s: str) -> bool:
        valid = True
        stack = []
        closed = {")" : "(", "}" : "{", "]" : "["}

        for c in list(s):
            if c in closed:
                if len(stack) <= 0 or closed[c] != stack.pop():
                    return False
            else:
                stack.append(c)

        if len(stack) > 0:
            return False

        return valid