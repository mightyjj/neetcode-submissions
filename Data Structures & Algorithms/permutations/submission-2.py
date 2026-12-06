class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans, sol = [], []
        seen = set()

        def backtrack():
            if len(sol) == len(nums):
                ans.append(sol[:])
                return
            
            for num in nums:
                if num in seen:
                    continue
                
                sol.append(num)
                seen.add(num)

                backtrack()

                sol.pop()
                seen.remove(num)
        
        backtrack()
        return ans