class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_min, curr_max = 1, 1
        res = float("-inf")

        for num in nums:
            if num == 0:
                curr_min, curr_max = 1, 1
            
            tmp = curr_max * num
            curr_max = max(num, tmp, curr_min * num)
            curr_min = min(num, tmp, curr_min * num)
            res = max(res, curr_max)
        
        return res