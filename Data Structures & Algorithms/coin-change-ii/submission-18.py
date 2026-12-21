class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        memo = {}

        def backtrack(curr_amount, i):
            if curr_amount == 0:
                return 1
            
            if curr_amount < 0 or i >= len(coins):
                return 0
            
            if (curr_amount, i) in memo:
                return memo[(curr_amount, i)]
            
            include = backtrack(curr_amount - coins[i], i)
            exclude = backtrack(curr_amount, i + 1)

            memo[(curr_amount, i)] = include + exclude

            return memo[(curr_amount, i)]
        
        return backtrack(amount, 0)