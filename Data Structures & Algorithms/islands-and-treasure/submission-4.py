class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        queue = collections.deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r, c))
        
        dist = 0
        while queue:
            dist += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for row_dir, col_dir in directions:
                    row_new, col_new = r + row_dir, c + col_dir

                    if (0 <= row_new < ROWS and
                        0 <= col_new < COLS and
                        grid[row_new][col_new] == 2147483647):
                        queue.append((row_new, col_new))
                        grid[row_new][col_new] = dist
        

