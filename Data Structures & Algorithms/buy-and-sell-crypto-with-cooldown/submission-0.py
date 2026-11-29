class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {} # (idx, state) where state = True == Buying
        def dfs(idx, state):
            if idx >= len(prices):
                return 0
            if (idx, state) in dp:
                return dp[(idx, state)]
            
            if state:
                buy = dfs(idx + 1, not state) - prices[idx]
                cooldown = dfs(idx + 1, state)
                dp[(idx, state)] = max(buy, cooldown)
            else:
                sell = dfs(idx + 2, not state) + prices[idx]
                cooldown = dfs(idx + 1, state)
                dp[(idx, state)] = max(sell, cooldown)
            return dp[(idx, state)]
        
        return dfs(0, True)

