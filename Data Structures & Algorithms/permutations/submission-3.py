class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans, sol = [], []
        seen = set()

        def backtrack(i):
            if i == len(nums):
                ans.append(sol[:])
                return
            
            for num in nums:
                if num in seen:
                    continue
                
                sol.append(num)
                seen.add(num)
                
                backtrack(i + 1)

                sol.pop()
                seen.remove(num)
        
        backtrack(0)
        return ans