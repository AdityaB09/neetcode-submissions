class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        minH = [-i for i in stones]
        heapq.heapify(minH)

        while len(minH)>1:
            a1 = heapq.heappop(minH)
            a2 = heapq.heappop(minH)

            (heapq.heappush(minH,-(abs(a1-a2))))
        
        return abs(minH[0])