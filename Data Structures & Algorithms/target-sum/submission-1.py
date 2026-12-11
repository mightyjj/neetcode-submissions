class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        
        def dfs(curr_amount, i):
            if i >= len(nums):
                return 1 if curr_amount == target else 0
            
            if (curr_amount, i) in dp:
                return dp[(curr_amount, i)]
            
            add = dfs(curr_amount + nums[i], i + 1)
            sub = dfs(curr_amount - nums[i], i + 1)

            dp[(curr_amount, i)] = add + sub

            return dp[(curr_amount, i)]
        
        return dfs(0, 0)