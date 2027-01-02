from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        visited = set()

        def bfs(row, col):
            if (row, col) in visited:
                return False
            visited.add((row, col))
            grid[row][col] = 2

            options = [(row, col + 1), (row + 1, col), (row, col - 1), (row - 1, col)]
            for opt in options:
                rowN, colN = opt
                if rowN < 0 or colN < 0 or rowN >= len(grid) or colN >= len(grid[rowN]) or grid[rowN][colN] != 1:
                    continue
                q.append((rowN, colN))
            return True


        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 2:
                    q.append((row, col))
        minutes = 0
        while q:
            n = len(q)
            rotted = False
            for i in range(n):
                row, col = q.popleft()

                # print(row, col, grid[row][col], minutes)
                if bfs(row, col):
                    rotted = True
            if rotted:
                minutes += 1

        for row in grid:
            for val in row:
                if val == 1:
                    return -1
        return minutes - 1 if minutes != 0 else 0