class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digitsToChar = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz",
        }

        ans, sol = [], []

        def backtrack(i):
            if i >= len(digits):
                ans.append("".join(sol))
                return
            
            chars = digitsToChar[digits[i]]

            for char in chars:
                sol.append(char)
                backtrack(i + 1)
                sol.pop()
        
        if digits:
            backtrack(0)
            
        return ans