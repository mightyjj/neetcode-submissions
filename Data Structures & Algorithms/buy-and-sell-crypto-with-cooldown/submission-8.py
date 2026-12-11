class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {} # (i, buying)
        
        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp:
                return dp[(i, buying)]

            res = float("-inf")
            if buying:
                buy = dfs(i + 1, not buying) - prices[i]
                skip = dfs(i + 1, buying)
                res = max(buy, skip)
            else:
                sell = dfs(i + 2, not buying) + prices[i]
                hold = dfs(i + 1, buying)
                res = max(sell, hold)
            
            dp[(i, buying)] = res
            
            return res
        
        return dfs(0, True)