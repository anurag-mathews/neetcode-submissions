import math
class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = math.inf

    def push(self, val: int) -> None:
        if val < self.minimum:
            self.minimum = val
        self.stack.append((val, self.minimum))

    def pop(self) -> None:
        self.stack.pop()
        if not self.stack:
            self.minimum = math.inf
            return
        self.minimum = self.stack[-1][1]

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]