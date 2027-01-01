class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0

        def dfs(row, col, new):
            nonlocal area
            
            total = 0
            if grid[row][col] == 1:
                total += 1
                grid[row][col] = 0

                if col + 1 < len(grid[row]):
                    total += dfs(row, col + 1, False)
                if row + 1 < len(grid):
                    total += dfs(row + 1, col, False)
                if col - 1 >= 0:
                    total += dfs(row, col - 1, False)
                if row - 1 >= 0:
                    total += dfs(row - 1, col, False)

                if new:
                    area = max(area, total)

            return total

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                dfs(row, col, True)
        return area