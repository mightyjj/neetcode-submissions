import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = []

        for num in nums:
            l, r = 0, len(res)

            while l < r:
                m = (r + l) // 2

                if res[m] < num:
                    l = m + 1
                else:
                    r = m
                
            if l == len(res):
                res.append(num)
            else:
                res[l] = num
        
        return len(res)