class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans, sol = [], []

        def backtrack(curr_sum, i):
            if curr_sum == target:
                ans.append(sol[:])
                return
            
            if curr_sum > target or i >= len(nums):
                return
            
            sol.append(nums[i])
            backtrack(curr_sum + nums[i], i)
            sol.pop()

            backtrack(curr_sum, i + 1)

            return
        
        backtrack(0, 0)
        return ans