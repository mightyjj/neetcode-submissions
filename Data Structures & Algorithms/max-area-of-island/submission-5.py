class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def bfs(r, c):
            ans = 1
            visited.add((r, c))
            queue = collections.deque()
            queue.append((r, c))

            while queue:
                r, c = queue.popleft()

                for r_dir, c_dir in directions:
                    r_new, c_new = r + r_dir, c + c_dir

                    if (0 <= r_new < ROWS and
                        0 <= c_new < COLS and
                        (r_new, c_new) not in visited and
                        grid[r_new][c_new] == 1):
                        visited.add((r_new, c_new))
                        queue.append((r_new, c_new))
                        ans += 1
            
            return ans


        
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visited:
                    res = max(res, bfs(r, c))
        
        return res