class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        memo = {}
        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in memo:
                return memo[(i, buying)]
            
            res = float("-inf")
            if buying:
                buy = dfs(i + 1, not buying) - prices[i]
                skip = dfs(i + 1, buying)
                res = max(buy, skip)
            else:
                sell = dfs(i + 2, not buying) + prices[i]
                hold = dfs(i + 1, buying)
                res = max(sell, hold)

            memo[(i, buying)] = res

            return res
        
        return dfs(0, True)
        
