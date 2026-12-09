class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        ans, sol = [], []

        def backtrack(i):
            if i == len(nums):
                ans.append(sol[:])
                return
            
            for num in nums:
                if num in seen:
                    continue
                
                seen.add(num)
                sol.append(num)

                backtrack(i + 1)

                seen.remove(num)
                sol.pop()
        
        backtrack(0)
        return ans