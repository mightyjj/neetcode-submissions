class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans, sol = [], []
        candidates.sort()

        def backtrack(curr_sum, i):
            if curr_sum == target:
                ans.append(sol[:])
                return
            
            if curr_sum > target or i >= len(candidates):
                return
            
            sol.append(candidates[i])
            backtrack(curr_sum + candidates[i], i + 1)
            sol.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i +=1 
            
            backtrack(curr_sum, i + 1)
            return
        
        backtrack(0, 0)
        return ans