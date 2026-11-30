class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # idx, height
        max_area = 0

        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][1] > height:
                prev_idx, prev_height = stack.pop()
                w = i - prev_idx
                a = w * prev_height
                max_area = max(max_area, a)
                start = prev_idx
                
            stack.append((start, height))
        
        while stack:
            prev_idx, prev_height = stack.pop()
            w = len(heights) - prev_idx
            a = prev_height * w
            max_area = max(max_area, a)
        
        return max_area