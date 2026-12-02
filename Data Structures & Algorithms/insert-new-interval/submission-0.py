class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        res = []
        for i,p in enumerate(intervals):
            if p[1] < newInterval[0]:
                res.append([p[0],p[1]])
            elif newInterval[1] < p[0]:
                res.append(newInterval)
                return res + intervals[i:]
            else:
                newInterval = ([min(p[0],newInterval[0]),max(p[1],newInterval[1])])
                #return (res + intervals[i+1:]  if i+1<len(intervals) else res)
        res.append(newInterval)  
        return res