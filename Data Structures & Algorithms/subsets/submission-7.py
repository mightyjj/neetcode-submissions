class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans, sol = [], []

        def backtrack(i):
            if i >= len(nums):
                ans.append(sol[:])
                return
            
            sol.append(nums[i])
            backtrack(i + 1)
            sol.pop()

            backtrack(i + 1)

            return
        
        backtrack(0)
        return ans