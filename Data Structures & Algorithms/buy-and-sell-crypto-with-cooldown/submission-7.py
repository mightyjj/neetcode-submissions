class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {} # (idx, buying)
        
        def dfs(idx, buying):
            if (idx, buying) in dp:
                return dp[(idx, buying)]

            if idx >= len(prices):
                return 0

            res = float("-inf")
            if buying:
                buy = dfs(idx + 1, not buying) - prices[idx]
                skip = dfs(idx + 1, buying)
                res = max(buy, skip)
            else:
                sell = dfs(idx + 2, not buying) + prices[idx]
                hold = dfs(idx + 1, buying)
                res = max(sell, hold)
            
            dp[(idx, buying)] = res
            return res
        
        return dfs(0, True)
            
            

            
