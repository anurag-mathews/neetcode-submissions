import heapq
class MedianFinder:

    def __init__(self):
        self.lheap = [] #maxheap
        self.rheap = [] #minheap

    def addNum(self, num: int) -> None:
        if not self.lheap and not self.rheap:
            heapq.heappush_max(self.lheap, num)
            return
        if self.lheap[0] < num:
            heapq.heappush(self.rheap, num)
        else:
            heapq.heappush_max(self.lheap, num)

        if len(self.lheap) - len(self.rheap) > 1:
            val = heapq.heappop_max(self.lheap)
            heapq.heappush(self.rheap, val)
        elif len(self.rheap) - len(self.lheap) > 1:
            val = heapq.heappop(self.rheap)
            heapq.heappush_max(self.lheap, val)
        return

    def findMedian(self) -> float:
        if len(self.lheap) > len(self.rheap):
            return self.lheap[0]
        elif len(self.lheap) < len(self.rheap):
            return self.rheap[0]
        else:
            return (self.lheap[0] + self.rheap[0]) / 2.0
        