class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        p_queue = collections.deque()
        p_seen = set()
        a_queue = collections.deque()
        a_seen = set()

        ROWS, COLS = len(heights), len(heights[0])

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
        
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        # return seen, which contains (r, c) that water can flow to that ocean
        def bfs(queue, seen):
            while queue:
                r, c = queue.popleft()

                # check if its in range AND value is greater
                for r_dir, c_dir in directions:
                    r_new, c_new = r + r_dir, c + c_dir

                    if (0 <= r_new < ROWS and
                        0 <= c_new < COLS and
                        heights[r_new][c_new] >= heights[r][c] and
                        (r_new, c_new) not in seen):
                        queue.append((r_new, c_new))
                        seen.add((r_new, c_new))
            
            return seen

        p_coords = bfs(p_queue, p_seen)
        a_coords = bfs(a_queue, a_seen)

        return list(p_coords.intersection(a_coords))