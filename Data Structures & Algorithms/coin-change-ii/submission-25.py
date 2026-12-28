class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        def dfs(curr_amount, i):
            if curr_amount == 0:
                return 1
            
            if i >= len(coins) or curr_amount < 0:
                return 0
            
            if (curr_amount, i) in memo:
                return memo[(curr_amount, i)]
            
            use = dfs(curr_amount - coins[i], i)
            skip = dfs(curr_amount, i + 1)
            
            memo[(curr_amount, i)] = use + skip
            return memo[(curr_amount, i)]
        
        return dfs(amount, 0)