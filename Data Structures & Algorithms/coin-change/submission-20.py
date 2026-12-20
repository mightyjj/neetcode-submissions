class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def backtrack(curr_amount):
            if curr_amount == 0:
                return 0
            
            if curr_amount < 0:
                return float("inf")
            
            if curr_amount in memo:
                return memo[curr_amount]

            res = float("inf")

            for coin in coins:
                diff = curr_amount - coin
                res = min(res, backtrack(diff) + 1)
            
            memo[curr_amount] = res
            return res
        ans = backtrack(amount)
        return ans if ans != float("inf") else -1
        