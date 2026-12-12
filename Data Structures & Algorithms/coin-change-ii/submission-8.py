class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
         
        def dfs(curr_amount, i):
            if curr_amount == 0:
                return 1
            
            if curr_amount < 0 or i >= len(coins):
                return 0
            
            if (curr_amount, i) in memo:
                return memo[(curr_amount, i)]
            
            res = 0
            
            for j in range(i, len(coins)):
                diff = curr_amount - coins[j]
                res += dfs(diff, j)
            
            memo[(curr_amount, i)] = res
            
            return res
        
        return dfs(amount, 0)
        

