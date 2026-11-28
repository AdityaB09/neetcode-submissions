class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        visit = set()
        minH = [(0,k)]
        adj = defaultdict(list)
        for i,j,k1 in times:
            adj[i].append((k1,j))
        t=0
        while minH:
            w1,n1=heapq.heappop(minH)
            if n1 in visit:
                continue
            t = max(t,w1)
            visit.add(n1)
            for w2,n2 in adj[n1]:
                if n2 not in visit:
                    heapq.heappush(minH,(w1+w2,n2))
        return t if len(visit)==n else -1
                
