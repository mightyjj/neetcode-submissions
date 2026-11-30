class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []

        l = 0

        window = {}

        for r in range(len(nums)):
            window[nums[r]] = window.get(nums[r], 0) + 1
            
            if (r - l + 1) == k:  
                res.append(max(window))
                # remove the old l
                window[nums[l]] -= 1
                if window[nums[l]] == 0:
                    window.pop(nums[l])
                l += 1

        return res