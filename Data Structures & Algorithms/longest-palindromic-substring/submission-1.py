class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, length = None, float("-inf")
        
        for i in range(len(s)):
            # odd
            l = r = i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > length:
                    start, length = l, r - l + 1
                l -= 1
                r += 1
            
            #even
            l, r = i, i + 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > length:
                    start, length = l, r - l + 1
                l -= 1
                r += 1
        
        return s[start:start+length]
            