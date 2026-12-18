class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0
        temp = []

        while i < len(intervals) and intervals[i][0] < newInterval[0]:
            temp.append(intervals[i])
            i += 1
        
        temp.append(newInterval)
        
        while i < len(intervals):
            temp.append(intervals[i])
            i += 1
        
        merged = []
        for start, end in temp:
            if merged and merged[-1][1] >= start:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        
        return merged