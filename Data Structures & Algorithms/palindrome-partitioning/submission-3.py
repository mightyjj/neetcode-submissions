class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans, sol = [], []

        def backtrack(i):
            if i == len(s):
                ans.append(sol[:])
                return
            
            for j in range(i, len(s)):
                part = s[i:j + 1]
                if s[i:j + 1] == part[::-1]:
                    sol.append(part)
                    backtrack(j + 1)
                    sol.pop()
        
        backtrack(0)
        return ans