from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # Write your solution here
        grid_directions = [(0, -1), (0, 1),
                            (-1, 0), (1, 0)]
        queue = deque()
        minutes = 0
        fresh = 0
        rows = len(grid)
        cols = len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        # how many rotten in the queue
        while queue and fresh > 0:
            # process each rotten one
            level_size = len(queue)
            for _ in range(level_size):
                r, c = queue.popleft()
                # get the correct coords
                for items in grid_directions:
                    dr, dc = items
                    # get the adjacent coords
                    nr = dr + r
                    nc = dc + c
                    # check if within the boundary and fresh
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

            minutes += 1

        if fresh > 0:
            return -1
        else:
            return minutes
                