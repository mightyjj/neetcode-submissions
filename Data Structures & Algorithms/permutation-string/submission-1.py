class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        counts_1 = {}
        for char in s1:
            counts_1[char] = counts_1.get(char, 0) + 1
        
        window = {}
        for char in s2[:len(s1)]:
            window[char] = window.get(char, 0) + 1
        
        if window == counts_1:
            return True
        
        for i in range(len(s1), len(s2)):
            window[s2[i]] = window.get(s2[i], 0) + 1
            window[s2[i - len(s1)]] -= 1

            if window[s2[i - len(s1)]] == 0:
                window.pop(s2[i - len(s1)])
            
            if window == counts_1:
                return True
        
        return False
