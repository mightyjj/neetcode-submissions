class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        see if target is in left or right sorted array,
        find out where the min val of array sits (we'll know where is left and right sorted)
        we then just run binary search on either side its in
        """

        # find min val
        l, r = 0, len(nums) - 1

        while l < r:
            m = (r + l) // 2
            # left sorted
            if nums[m] > nums[-1]:
                l = m + 1
            else:
                r = m
        
        min_val_idx = l
        # left sorted
        if target > nums[-1]:
            l, r = 0, min_val_idx - 1
            while l <= r:
                m = (l + r) // 2
                if nums[m] == target:
                    return m
                elif nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1
        else:
            l, r = min_val_idx, len(nums) - 1
            while l <= r:
                m = (l + r) // 2
                if nums[m] == target:
                    return m
                elif nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1

        return -1