class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        ROWS, COLS = len(matrix), len(matrix[0])

        memo = {}
        def dfs(r, c):
            if (r, c) in memo:
                return memo[(r, c)]

            res = 1

            for r_dir, c_dir in directions:
                r_new, c_new = r + r_dir, c + c_dir

                if (0 <= r_new < ROWS and
                    0 <= c_new < COLS and
                    matrix[r][c] < matrix[r_new][c_new]):
                    res = max(res, 1 + dfs(r_new, c_new))
            
            memo[(r, c)] = res
            
            return res
        

        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                res = max(res, dfs(r, c))
            
        return res