class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minH = []
        for x1,y1 in points:
            dist = x1**2 + y1**2
            minH.append((dist,[x1,y1]))
        heapq.heapify(minH)
        res = []
        while k>0:
            a1,b1=heapq.heappop(minH) 
            res.append(b1) 
            k-=1   
        return res