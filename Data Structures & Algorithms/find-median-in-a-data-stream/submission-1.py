class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        heapq.heapify(self.small)
        heapq.heapify(self.large)

    def addNum(self, nums: int) -> None:
        heapq.heappush(self.small,-1*nums)
        if self.small and self.large and -1*self.small[0] > self.large[0]:
            val = heapq.heappop(self.small)
            heapq.heappush(self.large,-1*val)

        if len(self.small)> len(self.large) + 1:
            val=heapq.heappop(self.small)
            heapq.heappush(self.large,-1*val)

        if len(self.large)> len(self.small) + 1:
            val=heapq.heappop(self.large)
            heapq.heappush(self.small,-1*val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
           return float(-self.small[0])

        if len(self.large) > len(self.small):
         return float(self.large[0])
        return ((-1*self.small[0])+self.large[0])/2
        
        