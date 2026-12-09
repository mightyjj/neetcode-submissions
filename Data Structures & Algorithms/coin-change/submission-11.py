class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        memo = {0:0}
        
        def backtrack(curr_amount):
            if curr_amount in memo:
                return memo[curr_amount]
            
            if curr_amount < 0:
                return float("inf")
            
            res = float("inf")
            
            for coin in coins:
                diff = curr_amount - coin
                res = min(res, backtrack(diff) + 1)
                
            memo[curr_amount] = res
            
            return res

        backtrack(amount)
        return memo[amount] if memo[amount] != float("inf") else -1

        