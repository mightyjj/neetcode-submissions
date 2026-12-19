class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        memo = {}

        def backtrack(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in memo:
                return memo[(i, buying)]
            
            res = float("-inf")
            if buying:
                buy = backtrack(i + 1, not buying) - prices[i]
                skip = backtrack(i + 1, buying)
                res = max(buy, skip)
            else:
                sell = backtrack(i + 2, not buying) + prices[i]
                hold = backtrack(i + 1, buying)
                res = max(sell, hold)
            
            memo[(i, buying)] = res
            return res
        
        return backtrack(0, True)