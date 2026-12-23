class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans, sol = [], []

        def backtrack():
            if len(sol) == len(nums):
                ans.append(sol[:])
                return
            
            for num in nums:
                if num in sol:
                    continue
                
                sol.append(num)
                backtrack()
                sol.pop()
        
            return
        
        backtrack()
        return ans