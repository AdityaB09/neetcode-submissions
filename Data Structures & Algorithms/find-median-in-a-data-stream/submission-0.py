class MedianFinder:

    def __init__(self):
        self.large = []
        self.small = []
        heapq.heapify(self.large)
        heapq.heapify(self.small)

    def addNum(self, num: int) -> None:
        
        heapq.heappush(self.small,-1*num)

        #uneven
        if (self.large and self.small and (-1 * self.small[0]) > self.large[0]):
            a1=heapq.heappop(self.small)
            heapq.heappush(self.large,-1*a1)
            


        #one larger
        while len(self.small)>len(self.large)+1:
            a1=heapq.heappop(self.small)
            heapq.heappush(self.large,-1*a1)

        #one smaller
        while len(self.large)>len(self.small)+1:
            a1=heapq.heappop(self.large)
            heapq.heappush(self.small,-1*a1)

    def findMedian(self) -> float:
        if len(self.small)> len(self.large):
            return (-1*self.small[0])
        if len(self.large)> len(self.small):
            return (self.large[0])
        return ((-1*self.small[0])+self.large[0])/2

        