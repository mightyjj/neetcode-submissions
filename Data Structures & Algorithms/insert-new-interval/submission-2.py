class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        """
        no overlap
        overlap
        """
        n = len(intervals)
        for i in range(n):
            if newInterval[0] <= intervals[i][0]:
                intervals.insert(i, newInterval)
        if len(intervals) == n:
            intervals.append(newInterval)
        
        res = []
        for start, end in intervals:
            if res and res[-1][1] >= start:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])
        
        return res
