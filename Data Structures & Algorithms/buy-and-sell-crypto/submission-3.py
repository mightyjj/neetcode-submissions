class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        smallest, profit = float("inf"), 0

        for price in prices:
            if price < smallest:
                smallest = price
            if price - smallest > profit:
                profit = price - smallest
        
        return profit