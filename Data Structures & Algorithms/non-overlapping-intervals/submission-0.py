class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        prevEnd=intervals[0][1] 
        r = 0
        for s,e in intervals[1:]:
            if s >= prevEnd:
                prevEnd = e
            else:
                r+=1
                prevEnd = min(e,prevEnd)
        return r

        