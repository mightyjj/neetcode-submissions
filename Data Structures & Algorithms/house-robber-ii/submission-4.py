class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def search(arr):
            rob1, rob2 = 0, 0

            for num in arr:
                temp = max(rob1 + num, rob2)
                rob1 = rob2
                rob2 = temp
            
            return rob2
        
        return max(search(nums[1:]), search(nums[:-1]), nums[0])