class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ROWS, COLS = m, n

        dp = [[1] * (COLS + 1) for _ in range(ROWS + 1)]
        

        for r in range(ROWS - 2, -1, -1):
            for c in range(COLS - 2, -1, -1):
                dp[r][c] = dp[r+1][c] + dp[r][c+1]
        
        return dp[0][0]