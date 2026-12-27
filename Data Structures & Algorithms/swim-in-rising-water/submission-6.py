class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        min_heap = []
        heapq.heappush(min_heap, (grid[0][0], 0, 0))
        visited = set()
        visited.add((0, 0))

        while min_heap:
            highest, r, c = heapq.heappop(min_heap)

            if r == ROWS - 1 and c == COLS - 1:
                return highest

            for r_dir, c_dir in directions:
                r_new, c_new = r + r_dir, c + c_dir

                if (0 <= r_new < ROWS and
                    0 <= c_new < COLS and
                    (r_new, c_new) not in visited):
                    heapq.heappush(min_heap, (max(highest, grid[r_new][c_new]), r_new, c_new))
                    visited.add((r_new, c_new))
        
