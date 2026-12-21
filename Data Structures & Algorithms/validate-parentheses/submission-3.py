class Solution:
    def isValid(self, s: str) -> bool:
        valid = True
        stack = []
        openSet = set(["(", "{", "["])
        closed = {")" : "(", "}" : "{", "]" : "["}

        for c in list(s):
            if c in openSet:
                stack.append(c)
            elif c in closed:
                if len(stack) <= 0 or closed[c] != stack.pop():
                    return False

        if len(stack) > 0:
            return False

        return valid