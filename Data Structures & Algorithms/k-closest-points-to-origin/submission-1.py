class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ptlist = []
        for x1,y1 in points:
            dist=((x1)**2+(y1)**2)
            ptlist.append((dist,x1,y1))
        
        heapq.heapify(ptlist)
        output = []
        while k:
            
            d,x,y=heapq.heappop(ptlist)
            output.append([x,y])
            k-=1
        return output
        
        
        