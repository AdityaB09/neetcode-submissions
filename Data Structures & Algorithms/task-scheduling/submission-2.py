class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        minH = [-c for c in count.values()]
        heapq.heapify(minH)
        time = 0
        q= deque()
        while minH or q:
            time+=1
            if minH:
                count = 1 + heapq.heappop(minH) 
                if count:
                    q.append([count,time+n])
            if q and q[0][1]==time:
                    heapq.heappush(minH,q.popleft()[0])
        return time