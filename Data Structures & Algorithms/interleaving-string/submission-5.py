class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        
        memo = {}
        
        def dfs(i, j): # i is pos in s1, j is pos in s2
            if i == len(s1) and j == len(s2):
                return True
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            while i < len(s1) and s1[i] == s3[i + j] and dfs(i + 1, j):
                return True
            
            while j < len(s2) and s2[j] == s3[j + i] and dfs(i, j + 1):
                return True
            
            memo[(i, j)] = False
            return False
        
        return dfs(0, 0)