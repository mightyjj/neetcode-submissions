class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()

        dp = [0] * (amount + 1)

        for i in range(1, amount + 1):
            smallest_count = float("inf")
            for coin in coins:
                diff = i - coin
                if diff < 0:
                    break
                smallest_count = min(smallest_count, 1 + dp[diff])
            dp[i] = smallest_count
        
        return dp[amount] if dp[amount] != float("inf") else -1
