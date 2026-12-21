class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        memo = {}

        def backtrack(curr_sum, i):
            if i >= len(nums):
                return 1 if curr_sum == target else 0
            
            if (curr_sum, i) in memo:
                return memo[(curr_sum, i)]
            
            pos = backtrack(curr_sum + nums[i], i + 1)
            neg = backtrack(curr_sum - nums[i], i + 1)

            memo[(curr_sum, i)] = pos + neg
            return memo[(curr_sum, i)]
        
        return backtrack(0, 0)