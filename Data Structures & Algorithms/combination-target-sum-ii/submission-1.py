class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        ans, sol = [], []
        candidates.sort()

        def backtrack(curr_sum, idx):
            if curr_sum == target:
                ans.append(sol[:])
                return
            
            if curr_sum > target or idx >= len(candidates):
                return
            
            # use number and move
            sol.append(candidates[idx])
            backtrack(curr_sum + candidates[idx], idx + 1)
            sol.pop()

            while idx + 1 < len(candidates) and candidates[idx] == candidates[idx + 1]:
                idx += 1

            # skip number and move
            backtrack(curr_sum, idx + 1)

        backtrack(0, 0)

        return ans