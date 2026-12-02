class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        islands = 0
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r, c):
            queue = collections.deque()
            queue.append((r, c))
            grid[r][c] = "#"

            while queue:
                row, col = queue.popleft()

                for row_dir, col_dir in directions:
                    row_new, col_new = row + row_dir, col + col_dir

                    if (0 <= row_new < ROWS and
                        0 <= col_new < COLS and
                        grid[row_new][col_new] == "1"):
                        grid[row_new][col_new] = "#"
                        queue.append((row_new, col_new))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    bfs(r, c)
                    islands += 1
        
        return islands