class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}

        def backtrack(curr_amount, idx):
            if curr_amount == 0:
                return 1

            if idx >= len(coins) or curr_amount < 0:
                return 0
            
            if (curr_amount, idx) in memo:
                return memo[(curr_amount, idx)]
            
            count = 0

            for j in range(idx, len(coins)):
                diff = curr_amount - coins[j]
                count += backtrack(diff, j)
            
            memo[(curr_amount, idx)] = count
        
            return count
        
        return backtrack(amount, 0)

