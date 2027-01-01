class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0

        def dfs(row, col, new):
            nonlocal islands
            if grid[row][col] == '1':
                grid[row][col] = '0'
                if col + 1 < len(grid[row]):
                    dfs(row, col + 1, False)
                if row + 1 < len(grid):
                    dfs(row + 1, col, False)
                if col - 1 >= 0:
                    dfs(row, col - 1, False)
                if row - 1 >= 0:
                    dfs(row - 1, col, False)
                if new:
                    islands += 1

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                dfs(row, col, True)



        return islands