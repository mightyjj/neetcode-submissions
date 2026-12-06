class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans, sol = [], []
        
        def backtrack(curr_sum, idx):
            if curr_sum == target:
                ans.append(sol[:])
                return

            if curr_sum > target or idx >= len(nums):
                return
            
            # we use curr num and stay
            sol.append(nums[idx])
            backtrack(curr_sum + nums[idx], idx)
            sol.pop()

            # we dont use curr num and move
            backtrack(curr_sum, idx + 1)

        backtrack(0, 0)
        return ans