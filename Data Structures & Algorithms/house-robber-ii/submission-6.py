class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def search(arr):
            rob1, rob2 = 0, 0

            for num in arr:
                most = max(rob1 + num, rob2)
                rob1 = rob2
                rob2 = most
            
            return rob2
        
        return max(nums[0], search(nums[1:]), search(nums[:-1]))