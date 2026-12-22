class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def bfs(r, c):
            visited.add((r, c))
            queue = collections.deque()
            queue.append((r, c))

            while queue:
                r, c = queue.popleft()
                for r_dir, c_dir in directions:
                    r_new, c_new = r + r_dir, c + c_dir

                    if (0 <= r_new < ROWS and
                        0 <= c_new < COLS and
                        grid[r_new][c_new] == "1" and
                        (r_new, c_new) not in visited):
                        visited.add((r_new, c_new))
                        queue.append((r_new, c_new))
        islands = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c)
                    islands += 1
        
        return islands