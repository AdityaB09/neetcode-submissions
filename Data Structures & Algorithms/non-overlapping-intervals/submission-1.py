class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        output = [intervals[0]]
        over = 0
        for s,e in intervals[1:]:
            if s < output[-1][1]:
                output[-1][1] = min(e,output[-1][1])
                over +=1
            else:
                output.append([s,e])
        return over