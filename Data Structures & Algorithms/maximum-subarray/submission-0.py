class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        curr_amount = 0

        for num in nums:
            if curr_amount < 0:
                curr_amount = 0
            
            curr_amount += num
            res = max(curr_amount, res)
        
        return res