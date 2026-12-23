class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()
        min_heap = [] # (max_heigh so far, r, c)
        heapq.heappush(min_heap, (grid[0][0], 0, 0))
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        ROWS, COLS = len(grid), len(grid[0])
        visited.add((0, 0))

        while min_heap:
            time, r, c = heapq.heappop(min_heap)

            if r == len(grid) - 1 and c == len(grid[0]) - 1:
                return time
            
            for r_dir, c_dir in directions:
                r_new, c_new = r + r_dir, c + c_dir

                if (0 <= r_new < ROWS and
                    0 <= c_new < COLS and
                    (r_new, c_new) not in visited):
                    visited.add((r_new, c_new))
                    heapq.heappush(min_heap, (max(grid[r_new][c_new], time), r_new, c_new))