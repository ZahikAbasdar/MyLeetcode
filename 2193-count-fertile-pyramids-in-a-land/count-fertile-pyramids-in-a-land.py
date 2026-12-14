class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        up = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r == 0 or c == 0 or c == n - 1:
                        up[r][c] = 1
                    else:
                        up[r][c] = 1 + min(up[r - 1][c - 1], up[r - 1][c], up[r - 1][c + 1])
                    if up[r][c] > 1:
                        ans += up[r][c] - 1

        down = [[0] * n for _ in range(m)]
        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r == m - 1 or c == 0 or c == n - 1:
                        down[r][c] = 1
                    else:
                        down[r][c] = 1 + min(down[r + 1][c - 1], down[r + 1][c], down[r + 1][c + 1])
                    if down[r][c] > 1:
                        ans += down[r][c] - 1

        return ans