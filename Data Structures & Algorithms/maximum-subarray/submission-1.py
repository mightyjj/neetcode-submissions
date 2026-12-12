class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        most = nums[0]
        curr_sum = 0

        for num in nums:
            if curr_sum < 0:
                curr_sum = 0
            
            curr_sum += num
            most = max(most, curr_sum)
        
        return most