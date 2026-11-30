class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = {}

        for char in s:
            s_freq[char] = s_freq.get(char, 0) + 1
        
        for char in t:
            if char not in s_freq:
                return False
            
            s_freq[char] -= 1
            if s_freq[char] == 0:
                s_freq.pop(char)
        
        return True if len(s_freq) == 0 else False