class Solution:
    def jump(self, nums: List[int]) -> int:
        count = 0
        l, r = 0, 0

        while r < len(nums) - 1:
            jump = 0
            for i in range(l, r + 1):
                jump = max(jump, nums[i] + i)
            l = r + 1
            r = jump
            count += 1
        
        return count
        
        
