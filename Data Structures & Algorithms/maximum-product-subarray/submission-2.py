class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min_curr, max_curr = 1, 1
        res = max(nums)

        for num in nums:
            if num == 0:
                min_curr, max_curr = 1, 1

            temp = max_curr
            max_curr = max(max_curr * num, min_curr * num, num)
            min_curr = min(temp * num, min_curr * num, num)
            res = max(res, max_curr)

        return res