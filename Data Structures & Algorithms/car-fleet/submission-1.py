import math
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #iterations = (target - position) / speed
        # stack += (position, iterations)
        # (4, 3), (1, 4.5), (0, 10), (7, 3)
        # (0, 10), (1, 4.5), (4, 3), (7, 3)
        # no stack?
        fleets = 0
        stack = []
        for i in range(len(position)):
            stack.append((position[i], ((target - position[i]) / speed[i])))
        stack.sort()

        iteration = 0
        # print(stack)
        for i in range(len(stack) -1, -1 ,-1):
            if stack[i][1] > iteration:
                fleets += 1
                iteration = stack[i][1]
            # print(fleets)

        return fleets