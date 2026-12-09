class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        temp = []
        i = 0

        while i < len(intervals) and intervals[i][0] <= newInterval[0]:
            temp.append(intervals[i])
            i += 1
        
        temp.append(newInterval)

        while i < len(intervals):
            temp.append(intervals[i])
            i += 1
        
        res = []
        for start, end in temp:
            if res and res[-1][1] >= start:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])
        
        return res

