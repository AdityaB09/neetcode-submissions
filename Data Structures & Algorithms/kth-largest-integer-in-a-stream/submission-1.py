class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minHeap = nums

        self.k = k
        heapq.heapify(self.minHeap)

        while len(self.minHeap) > self.k:
              heapq.heappop(self.minHeap)
              
        

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap,val)
        
        while len(self.minHeap) > self.k:
              heapq.heappop(self.minHeap)
        minHeap1 = self.minHeap
        return minHeap1[0]        

        
