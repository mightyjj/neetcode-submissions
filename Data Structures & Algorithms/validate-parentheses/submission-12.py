class Solution:
    def isValid(self, s: str) -> bool:
        para = {
            "}" : "{",
            ")" : "(",
            "]" : "["
        }

        stack = []

        for c in s:
            if c in para:
                if not stack or stack.pop() != para[c]:
                    return False
            
            if c not in para:
                stack.append(c)
        
        return True if not stack else False