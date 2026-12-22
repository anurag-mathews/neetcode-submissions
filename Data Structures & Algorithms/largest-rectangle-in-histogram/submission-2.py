import math
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0
        # print(stack)
        for i, height in enumerate(heights):
            index = i
            while stack:
                # print(stack)
                if height < stack[-1][0]:
                    h, j = stack.pop()
                    # print(j, i, maxArea, h * (i - j))
                    maxArea = max(maxArea, h * (i - j))
                    index = j
                elif height > stack[-1][0]:
                    stack.append((height, index))
                    break
                else:
                    break
            else:
                stack.append((height, index))

        while stack:
            h, index = stack.pop()
            maxArea = max(maxArea, h * (len(heights) - index))

                    

        return maxArea