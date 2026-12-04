class Solution:
    def numDistinctIslands(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])
        distinct = set()

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                return
            grid[r][c] = 0
            shape.append((r - start_r, c - start_c))
            dfs(r, c+1)
            dfs(r, c-1)
            dfs(r+1, c)
            dfs(r-1, c)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    shape = []
                    start_r, start_c = r, c
                    dfs(r, c)
                    distinct.add(tuple(shape))
        return len(distinct)
