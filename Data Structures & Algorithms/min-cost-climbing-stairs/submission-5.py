class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if not cost: return 0
        elif len(cost) <= 2: return min(cost)
        
        res = 0
        cost.append(0)

        for i in range(2, len(cost)):
            cost[i] += min(cost[i - 2], cost[i - 1])

        return cost[-1]