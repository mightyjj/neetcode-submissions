class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = {}
        
        def backtrack(curr_amount, i):
            if curr_amount == 0:
                return 1
            
            if i >= len(coins) or curr_amount < 0:
                return 0
            
            if (curr_amount, i) in dp:
                return dp[(curr_amount, i)]
            
            res = 0
            
            for j in range(i, len(coins)):
                diff = curr_amount - coins[j]
                res += backtrack(diff, j)
            
            dp[(curr_amount, i)] = res
            return res
        
        return backtrack(amount, 0)
