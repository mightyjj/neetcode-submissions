class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = {}

        def dfs(curr_amount, i):
            if curr_amount == 0:
                return 1
            
            if i >= len(coins) or curr_amount < 0:
                return 0
            
            if (curr_amount, i) in dp:
                return dp[(curr_amount, i)]
            
            dp[(curr_amount, i)] = dfs(curr_amount - coins[i], i) + dfs(curr_amount, i + 1)
            
            return dp[(curr_amount, i)]

        return dfs(amount, 0)