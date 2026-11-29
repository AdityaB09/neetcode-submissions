class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        
        res = [intervals[0]]
        for s,e in intervals[1:]:
            prev = res[-1]
            if s  <= prev[1]:
                
                prev[1] = max(e,prev[1])
              
            else:
                res.append([s,e])
        return res
