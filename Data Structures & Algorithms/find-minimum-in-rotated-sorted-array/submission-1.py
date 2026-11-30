class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            m = (r + l) // 2
            # left-sorted arry
            if nums[m] > nums[-1]:
                l = m + 1
            elif nums[m] < nums[-1]:
                r = m

        return nums[l]