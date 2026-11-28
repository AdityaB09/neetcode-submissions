class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj  = defaultdict(list)
        for i in range(len(points)):
            for j in range(i+1,len(points)):
                 x1,y1= points[j]
                 x2,y2 = points[i]
                 dist = abs(x1-x2)+abs(y1-y2)
                 adj[i].append((dist,j))
                 adj[j].append((dist,i))
        
        minH= [(0,0)]
        res = 0
        heapq.heapify(minH)
        visit = set()
        while len(visit)<len(points):
            dist, p = heapq.heappop(minH)
            if p in visit:
                continue
            res+=dist
            visit.add(p)

            for d1,p1 in adj[p]:
                if p1 not in visit:
                    heapq.heappush(minH, (d1,p1))
        return res