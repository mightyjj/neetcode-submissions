class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        
        fresh = 0
        queue = collections.deque()
        ROWS, COLS = len(grid), len(grid[0])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r, c))
        
        minutes = 0
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        
        while queue and fresh > 0:
            for _  in range(len(queue)):
                r, c = queue.popleft()

                for r_dir, c_dir in directions:
                    r_new, c_new = r + r_dir, c + c_dir

                    if (0 <= r_new < ROWS and
                        0 <= c_new < COLS and
                        grid[r_new][c_new] == 1):
                        grid[r_new][c_new] = 2
                        queue.append((r_new, c_new))
                        fresh -= 1
        
            minutes += 1
        
        return minutes if fresh == 0 else -1