class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        prev, second_prev = cost[1], cost[0]

        for i in range(2, len(cost)):
            curr = cost[i] + min(prev, second_prev)
            second_prev = prev
            prev = curr
        
        return min(second_prev, prev)