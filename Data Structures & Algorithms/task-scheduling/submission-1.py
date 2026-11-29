class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count =Counter(tasks)
        minH = [-c for c in count.values()]
        time = 0
        q = deque()
        heapq.heapify(minH)
        while minH or q:
            time+=1
            if minH:
                cnt = 1+ heapq.heappop(minH)
                if cnt:
                    q.append([cnt,time+n])
            
            if q and q[0][1]==time:
                heapq.heappush(minH,q.popleft()[0])
        return time


