class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        
        def backtrack(curr_amount, i):
            if i >= len(nums):
                return 1 if curr_amount == target else 0
            
            if (curr_amount, i) in dp:
                return dp[(curr_amount, i)]

            dp[(curr_amount, i)] = backtrack(curr_amount + nums[i], i + 1) + backtrack(curr_amount - nums[i], i + 1)

            return dp[(curr_amount, i)]
            
        return backtrack(0, 0)