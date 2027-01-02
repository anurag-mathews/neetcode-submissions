from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        def bfs(row, col, step):
            nonlocal q
            if step >= grid[row][col] and step != 0:
                return
            grid[row][col] = step
            
            options = [(row, col + 1), (row + 1, col), (row, col - 1), (row - 1, col)]
            for opt in options:
                rowN, colN = opt
                if rowN < 0 or colN < 0 or rowN >= len(grid) or colN >= len(grid[rowN]):
                    continue
                q.append((rowN, colN, step + 1))
            
            


        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 0:
                    q.append((row, col, 0))
        while q:
            row, col, step = q.popleft()
            bfs(row, col, step)