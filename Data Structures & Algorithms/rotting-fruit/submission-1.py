from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        minutes = 0
        fresh = 0
        rows = len(grid)
        cols = len(grid[0])
        grid_directions = [(0, -1), (0, 1),
                            (-1, 0), (1, 0)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        while queue and fresh > 0:
            level_size = len(queue)
            for _ in range(level_size):
                r, c = queue.popleft()
                for item in grid_directions:
                    dr, dc = item
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
                        fresh -= 1
            minutes += 1
        if fresh > 0:
            return -1
        else:
            return minutes
                
