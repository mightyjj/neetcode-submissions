class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans, sol = [], []
        visited = set()

        def backtrack(i):
            if i == len(nums):
                ans.append(sol[:])
                return
            
            for num in nums:
                if num in visited:
                    continue
                
                sol.append(num)
                visited.add(num)

                backtrack(i + 1)

                sol.pop()
                visited.remove(num)
        
        backtrack(0)
        return ans