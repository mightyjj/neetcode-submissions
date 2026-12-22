class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        ROWS, COLS = len(heights), len(heights[0])

        p_queue = collections.deque()
        p_seen = set()

        a_queue = collections.deque()
        a_seen = set()

        for i in range(COLS):
            p_queue.append((0, i))
            p_seen.add((0, i))
        
        for i in range(1, ROWS):
            p_queue.append((i, 0))
            p_seen.add((i, 0))
        
        for i in range(COLS):
            a_queue.append((ROWS - 1, i))
            a_seen.add((ROWS - 1, i))
        
        for i in range(ROWS - 1):
            a_queue.append((i, COLS - 1))
            a_seen.add((i, COLS - 1))

        def dfs(queue, seen):
            while queue:
                r, c = queue.popleft()

                for r_dir, c_dir in directions:
                    r_new, c_new = r + r_dir, c + c_dir

                    if (0 <= r_new < ROWS and
                        0 <= c_new < COLS and
                        (r_new, c_new) not in seen and
                        heights[r_new][c_new] >= heights[r][c]):
                        seen.add((r_new, c_new))
                        queue.append((r_new, c_new))

            return seen
        
        p_coords = dfs(p_queue, p_seen)
        a_coords = dfs(a_queue, a_seen)

        return list(p_coords.intersection(a_coords))