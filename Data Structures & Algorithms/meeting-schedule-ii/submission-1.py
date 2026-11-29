"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
'''




DONT RESET THE CODE




'''

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Separate all start and end times
        starts = sorted([i.start for i in intervals])
        ends = sorted([i.end for i in intervals])
        
        rooms = 0
        end_idx = 0
        
        # For each meeting start, check if any meeting has ended
        for start in starts:
            if start < ends[end_idx]:
                # Need a new room
                rooms += 1
            else:
                # Can reuse a room (a meeting ended before this starts)
                end_idx += 1
        
        return rooms

        