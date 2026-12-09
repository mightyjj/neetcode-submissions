class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            count = float("inf")

            for coin in coins:
                diff = i - coin
                if diff >= 0:
                    count = min(count, dp[diff] + 1)
            
            dp[i] = count
        
        return dp[amount] if dp[amount] != float("inf") else -1

        