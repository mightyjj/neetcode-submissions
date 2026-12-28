class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)

        dp = [[0] * (m + 1) for _ in range(n + 1)]

        """
            c a t
          0 0 0 0
        c 0 1 0 0
        r 0 0 0 0
        a 0 0 0 0
        b 0 0 0 0
        t 0 0 0 0
        """

        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j-1])
        
        return dp[n][m]