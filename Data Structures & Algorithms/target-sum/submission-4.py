class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        memo = {}
        
        def dfs(curr_sum, i):
            if i >= len(nums):
                return 1 if curr_sum == target else 0
            
            if (curr_sum, i) in memo:
                return memo[(curr_sum, i)]
            
            memo[(curr_sum, i)] = dfs(curr_sum + nums[i], i + 1) + dfs(curr_sum - nums[i], i + 1)

            return memo[(curr_sum, i)]
        
        return dfs(0, 0)