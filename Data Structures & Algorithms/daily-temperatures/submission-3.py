class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ret = []
        stack = []
        for i in range(len(temperatures) - 1, -1, -1):
            while stack:
                if temperatures[i] >= stack[-1][0]:
                    stack.pop()
                else:
                    ret.append(stack[-1][1] - i)
                    stack.append((temperatures[i], i))
                    break
            else:
                ret.append(0)
                stack.append((temperatures[i], i))
        ret.reverse()
        return ret