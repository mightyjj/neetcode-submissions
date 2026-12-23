class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans, sol = [], []

        def backtrack(i):
            if i >= len(nums):
                ans.append(sol[:])
                return
            
            sol.append(nums[i])
            backtrack(i + 1)
            sol.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            
            backtrack(i + 1)
            return
        
        backtrack(0)
        return ans