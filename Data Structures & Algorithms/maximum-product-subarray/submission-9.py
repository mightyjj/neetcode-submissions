class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_min, curr_max = 1, 1
        res = max(nums)

        for num in nums:
            if num == 0:
                curr_min, curr_max = 1, 1
            
            temp = curr_max * num
            curr_max = max(num, temp, curr_min * num)
            curr_min = min(num, temp, curr_min * num)
            res = max(curr_max, res)

        return res