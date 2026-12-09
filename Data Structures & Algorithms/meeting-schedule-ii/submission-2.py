"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted([interval.start for interval in intervals])
        ends = sorted([interval.end for interval in intervals])
        start_idx, end_idx = 0, 0
        max_rooms, curr_rooms = 0, 0

        while start_idx < len(starts):
            if starts[start_idx] < ends[end_idx]:
                start_idx += 1
                curr_rooms += 1
            else:
                end_idx += 1
                curr_rooms -= 1
            
            max_rooms = max(max_rooms, curr_rooms)
        
        return max_rooms