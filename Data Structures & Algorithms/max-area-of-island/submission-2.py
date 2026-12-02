class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        
        max_area = 0
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r, c):
            queue = collections.deque()
            queue.append((r, c))
            grid[r][c] = 2
            res = 1

            while queue:
                row, col = queue.popleft()

                for row_dir, col_dir in directions:
                    row_new, col_new = row + row_dir, col + col_dir

                    if (0 <= row_new < ROWS and
                        0 <= col_new < COLS and
                        grid[row_new][col_new] == 1):
                        res += 1
                        queue.append((row_new, col_new))
                        grid[row_new][col_new] = 2
            
            return res


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    max_area = max(max_area, bfs(r, c))
        
        return max_area