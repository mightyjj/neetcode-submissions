class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for coin in coins:
                diff = a - coin

                if diff >= 0:
                    dp[a] = min(dp[a], dp[diff] + 1)
        
        return dp[amount] if dp[amount] != float("inf") else -1
            