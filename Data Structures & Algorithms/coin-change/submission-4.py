class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {0 : 0}
        
        def backtrack(curr_sum):
            res = float("inf")
            if curr_sum in memo:
                return memo[curr_sum]
            
            if curr_sum < 0:
                return float("inf")
            
            for coin in coins:
                diff = curr_sum - coin
                res = min(res, backtrack(diff) + 1)
            
            memo[curr_sum] = res
            return res
        
        backtrack(amount)

        return memo[amount] if memo[amount] != float("inf") else -1