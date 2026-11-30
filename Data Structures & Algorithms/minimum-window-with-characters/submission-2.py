class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_counts = {}
        for c in t:
            t_counts[c] = t_counts.get(c, 0) + 1
        
        window = {}

        l = 0
        res = [-1, -1]
        res_len = float("inf")
        have, need = 0, len(t_counts)

        for r in range(len(s)):
            # add the new char to window
            c = s[r]
            window[c] = window.get(c, 0) + 1

            if c in t_counts and window[c] == t_counts[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < res_len:
                    res_len = r - l + 1
                    res = [l, r]
                
                window[s[l]] -= 1
                if s[l] in t_counts and window[s[l]] < t_counts[s[l]]:
                    have -= 1
                
                l += 1

        left, right = res
        return s[left:right + 1] if res_len != float("inf") else ""
        
        