class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [(float("inf"))] * n
        prices[src] = 0 

        for _ in range(k + 1):
            prices_temp = prices.copy()

            for s, d, p in flights:
                if prices[s] + p < prices_temp[d]:
                    prices_temp[d] = prices[s] + p
                
            prices = prices_temp
        
        return prices[dst] if prices[dst] != float("inf") else -1