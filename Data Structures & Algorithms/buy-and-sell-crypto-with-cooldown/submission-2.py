class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {} # (idx, buying)

        def backtrack(idx, buying): # where in prices we are, if we are buying or not bool
            if idx >= len(prices):
                return 0
            
            if (idx, buying) in dp:
                return dp[(idx, buying)]

            if buying:
                buy = backtrack(idx + 1, not buying) - prices[idx]
                cooldown = backtrack(idx + 1, buying)
                dp[(idx, buying)] = max(buy, cooldown)
            else:
                sell = backtrack(idx + 2, not buying) + prices[idx]
                cooldown = backtrack(idx + 1, buying)
                dp[(idx, buying)] = max(sell, cooldown)
        
            return dp[(idx, buying)]
        
        return backtrack(0, True)