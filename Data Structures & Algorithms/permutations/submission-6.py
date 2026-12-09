class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        ans, sol = [], []

        def backtrack():
            if len(sol) == len(nums):
                ans.append(sol[:])
                return
            
            for num in nums:
                if num in seen:
                    continue
                
                seen.add(num)
                sol.append(num)

                backtrack()

                seen.remove(num)
                sol.pop()
        
        backtrack()
        return ans