class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) * len(matrix[0]) - 1

        while l <= r:
            mid = (l + r) // 2
            col = mid // len(matrix[0])
            row = mid % len(matrix[0])
            if target < matrix[col][row]:
                r = mid - 1
            elif target > matrix[col][row]:
                l = mid + 1
            else:
                return True
        return False